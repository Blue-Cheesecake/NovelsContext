"""Scan, compile, check or query a novel graph. Run from the repository root."""

import argparse
import json
import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote

from canon import Catalog
from github_source import read_github, read_github_at
from graph import Graph, Sources, compile_save, encode, folded, parse, require


def scan(args):
    lines = Sources().read(args.path)
    end = len(lines) if args.end is None else args.end
    require(1 <= args.start <= end <= len(lines), "invalid scan range")
    needle = folded(args.find)
    for number in range(args.start, end + 1):
        line = lines[number - 1]
        if line.strip() and needle in folded(line):
            print(json.dumps({"path": args.path, "lines": [number, number], "text": line},
                             ensure_ascii=False))


def checked(path, sources, catalog=None):
    rows = parse(path.read_text(encoding="utf-8"))
    graph = Graph(rows, catalog or Catalog(sources=sources))
    sources.verify(rows)
    return graph, rows


def write_atomic(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = encode(rows).encode("utf-8")
    tmp = NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(data)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def update(path, changes, dry_run=False):
    require(path.suffix == ".jsonl", "output must be a .jsonl file")
    sources = Sources()
    catalog = Catalog(sources=sources)
    rows, saves = [], {}
    if path.exists():
        graph, rows = checked(path, sources, catalog)
        saves = graph.saves.copy()
    before = len(rows)
    for change in changes:
        try:
            block = compile_save(parse(change.read_text(encoding="utf-8")), sources, catalog)
            n = block[0].get("save")
            require(type(n) is int, "invalid save number")
            if n in saves:
                require(encode(saves[n]) == encode(block), f"conflicting replay of save {n}")
                continue
            rows.extend(block)
            saves[n] = block
        except ValueError as exc:
            raise ValueError(f"{change}: {exc}") from exc
    graph = Graph(rows, catalog)
    if len(rows) != before and not dry_run:
        write_atomic(path, rows)
    return graph, len(rows) - before


def query(args):
    if args.repo:
        revision, text = read_github(args.repo, args.ref or "main", args.path)
        catalog = Catalog(fetch=lambda path: read_github_at(args.repo, revision, path))
        graph = Graph(parse(text), catalog)
    else:
        require(args.ref is None, "--ref requires --repo")
        graph, _ = checked(Path(args.path), Sources())
    result = graph.query(args.project, args.run, at=args.at, layer=args.layer, pov=args.pov,
                         canon=args.canon, entity=args.entity, predicate=args.predicate,
                         history=args.history)
    result["evidence"] = "unverified" if args.repo else "verified"
    if args.repo:
        result.update(repository=args.repo, revision=revision)
        for match in result["matches"]:
            for row in (match, match.get("ended")):
                if row is None:
                    continue
                start, end = row["lines"]
                row["url"] = (f"https://github.com/{args.repo}/blob/{revision}/"
                              f"{quote(row['path'])}#L{start}-L{end}")
    return result


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    source = commands.add_parser("scan", help="print nonblank Markdown lines for review")
    source.add_argument("path")
    source.add_argument("--find", default="", help="literal substring, ignoring case")
    source.add_argument("--start", type=int, default=1)
    source.add_argument("--end", type=int)
    for name, help_text in [("update", "create or extend a graph with reviewed changes"),
                            ("check", "validate graph and local Markdown evidence")]:
        command = commands.add_parser(name, help=help_text)
        command.add_argument("path", type=Path)
        if name == "update":
            command.add_argument("changes", type=Path, nargs="+")
            command.add_argument("--dry-run", action="store_true")
    lookup = commands.add_parser("query", help="read one local or GitHub graph")
    lookup.add_argument("path")
    lookup.add_argument("--project", required=True)
    lookup.add_argument("--run", required=True)
    lookup.add_argument("--repo", help="GitHub owner/repository")
    lookup.add_argument("--ref", help="branch, tag or commit (default main)")
    lookup.add_argument("--at", type=int, help="save number, default latest indexed")
    lookup.add_argument("--entity", help="incident edges by ID, name or alias")
    lookup.add_argument("--predicate")
    lookup.add_argument("--history", action="store_true", help="include ended edges")
    view = lookup.add_mutually_exclusive_group()
    view.add_argument("--pov", help="character ID, name or alias")
    view.add_argument("--canon", help="select one inherited canon by alias")
    view.add_argument("--layer", choices=["story", "canon", "narrator", "effective"])
    args = parser.parse_args()
    if args.command == "scan":
        return scan(args)
    if args.command == "query":
        return query(args)
    if args.command == "check":
        graph, _ = checked(args.path, Sources())
        extra = {"evidence": "verified"}
    else:
        graph, count = update(args.path, args.changes, args.dry_run)
        extra = {"new_rows": count, "dry_run": args.dry_run}
    inherited = sum(":" in key for key in graph.nodes)
    if graph.parents:
        extra["inherited_nodes"] = inherited
        extra["canon_cutoffs"] = {key: ref["at"] for key, ref in graph.scopes[graph.latest].items()}
    return {"project": graph.project, "run": graph.run, "latest": graph.latest,
            "nodes": len(graph.nodes) - inherited, "active_edges": len(graph.active), **extra}


if __name__ == "__main__":
    try:
        output = cli()
        if output is not None:
            print(json.dumps(output, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        sys.exit(f"kg: {error}")
