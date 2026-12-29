"""Verify the WH incremental Markdown chain and reproduce its graph without writing to the project."""

import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
RUN = "WH14-70F85184"
GRAPH = PROJECT / "Graph" / "main"
SAVES = PROJECT / "Saves"
BASELINE = PROJECT / "wh_eunjang_class_1_4_initial_state.md"


def check(condition, path, message):
    if not condition:
        raise ValueError(f"{path.name}: {message}")


def read_save(path, number, previous, first_event, anchors):
    text = path.read_text(encoding="utf-8-sig")
    # Ignore quoted dialogue when checking the document's own headings and links.
    fence = r"(?ms)^```[^\n]*\n(.*?)^```[ \t]*$"
    prose = re.sub(fence, "", text)
    headings = re.findall(r"(?m)^## (\d+)\b", prose)
    check(headings == list(map(str, range(1, 11))), path, "expected sections 1–10 in order")
    sections = re.split(r"(?m)^## \d+\b", prose)
    header = sections[0]
    check(re.search(rf"^# .*Save Point {number:02d}\b", header), path, "wrong title or number")
    check(RUN in header and "incremental save" in header.lower(), path, "wrong run or edition")
    ids = re.findall(r"""<a\s+id=["']([^"']+)["']""", prose)
    check(len(set(ids) - anchors) == len(ids), path, "repeated anchor")
    anchors.update(ids)
    missing = set(re.findall(r"\]\(#([^)]+)\)", prose)) - set(ids)
    check(not missing, path, f"unknown anchors {sorted(missing)}")

    stop = re.split(r"(?m)^## [89]\b", text, maxsplit=2)[1]
    blocks = re.findall(fence, stop)
    linked = re.search(r"wh_aurora_save_point_\d+\.md#", stop)
    check(len(blocks) >= (1 if linked else 2) and all(b.strip() for b in blocks),
          path, "missing or empty §8 exchange")
    events = re.findall(r"(?m)^(?:#+ +|[-*] +)?(?:\*\*)?E(\d+)\b", sections[2])
    expected = [f"{i:02d}" for i in range(first_event, first_event + len(events))]
    check(events and events == expected, path, f"expected consecutive events from E{first_event:02d}")
    interval = rf"\bE{events[0]}\b"
    if len(events) > 1:
        interval += rf"\s*[-–—]\s*E{events[-1]}\b"
    check(re.search(interval, header), path, "header does not match §2 event range")

    # Restore records are optional. Check only the scalar fields used for identity and linkage.
    metadata = {"id": RUN, "save_number": f"{number:02d}", "processed_through": f"E{events[-1]}",
                "previous_story_save": previous.name if previous else "null"}
    if previous:
        predecessor = re.search(r"(?im)^\|\s*Direct predecessor\s*\|(.+)", prose)
        dependency = predecessor[1] if predecessor else prose
        check(previous.name in dependency, path, f"missing dependency {previous.name}")
        metadata["previous_save_sha256"] = hashlib.sha256(previous.read_bytes()).hexdigest()
    for block in re.findall(r"(?ms)^```ya?ml\s*\n(.*?)^```", text):
        if not re.search(r"(?m)^run:", block):
            continue
        for key, value in metadata.items():
            field = re.search(rf"(?m)^[ \t]+{key}:[ \t]*(.*)$", block)
            if field:
                check(field[1].strip().strip("'\"") == value, path, f"wrong {key}")
    return {f"e{event}" for event in events}


def main():
    anchors, expected = set(), {}
    paths = sorted(SAVES.glob("wh_aurora_save_point_*.md"), key=lambda p: (len(p.name), p.name))
    check(paths, SAVES, "no increments")
    previous = None
    for number, path in enumerate(paths, 1):
        check(path.name == f"wh_aurora_save_point_{number:02d}.md", path, f"expected save {number:02d}")
        events = read_save(path, number, previous, len(expected) + 1, anchors)
        expected.update({event: number for event in events})
        previous = path

    sources = [p.relative_to(ROOT).as_posix() for p in [BASELINE, *paths]]
    changes = [GRAPH / "changes" / f"{i:04d}.jsonl" for i in range(len(sources))]
    check(set(changes) == set((GRAPH / "changes").glob("*.jsonl")), GRAPH, "graph/save coverage differs")
    graph = GRAPH / "graph.jsonl"
    kg = [sys.executable, "-B", "Utilities/KnowledgeGraph/kg.py"]
    with TemporaryDirectory() as directory:
        rebuilt = Path(directory) / graph.name
        subprocess.run([*kg, "update", rebuilt, *changes], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        check(graph.read_bytes() == rebuilt.read_bytes(), graph, "rebuild differs from committed graph")

    nodes, summaries = {}, Counter()
    save = -1
    for line in graph.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        check("archive" not in row["path"].casefold().split("/"), graph,
              f"archived evidence in {row['path']}")
        if row["type"] == "save":
            save += 1
            check((row["project"], row["run"], row["save"]) == (PROJECT.name, RUN, save),
                  graph, f"wrong identity or order at block {save}")
            check(row["path"] == sources[save], graph, f"block {save} must cite {sources[save]}")
        elif row["type"] == "node" and re.fullmatch(r"e\d+", row["id"]):
            nodes[row["id"]] = save
        elif (row.get("layer") == "story" and row["predicate"] == "summary"
              and re.fullmatch(r"e\d+", row["subject"])):
            summaries[row["subject"], save] += 1
    check(save == len(paths) and nodes == expected, graph, "event nodes do not match their saves")
    check(summaries == Counter(expected.items()), graph, "expected one story summary per event in its save")
    print(f"Verified {len(paths)} increments, {len(expected)} events and the compiled graph.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
