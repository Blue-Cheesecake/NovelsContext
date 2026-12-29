"""Novel graph v1. One project's ordered record of one run."""

import hashlib
import json
import re
import unicodedata
from pathlib import Path

ID = re.compile(r"[a-z][a-z0-9_.-]*")
STANCES = {"knows", "suspects", "believes", "unaware", "thought"}
SINGLE = {"at", "mode", "next_turn"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate key {key!r}")
        result[key] = value
    return result


def parse(text):
    require(text, "empty JSONL")
    rows = []
    for i, line in enumerate(text.removesuffix("\n").split("\n"), 1):
        try:
            row = json.loads(line, object_pairs_hook=unique_keys)
            require(isinstance(row, dict), "expected one object")
            rows.append(row)
        except ValueError as exc:
            raise ValueError(f"JSONL line {i}: {exc}") from exc
    return rows


def encode(rows):
    return "".join(json.dumps(row, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":"), allow_nan=False) + "\n" for row in rows)


def string(value):
    return isinstance(value, str) and bool(value.strip())


def path_parts(path):
    require(string(path) and path.lower().endswith(".md") and "\\" not in path,
            "expected a repository-relative Markdown path")
    parts = path.split("/")
    require(all(part not in ("", ".", "..") for part in parts), "invalid source path")
    return parts


def evidence(row):
    lines = row.get("lines")
    require(isinstance(lines, list) and len(lines) == 2 and
            all(type(n) is int for n in lines) and 1 <= lines[0] <= lines[1],
            "expected inclusive lines [start,end], counting from 1")
    return lines


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class Sources:
    """Read each Markdown file once, relative to the repository root."""

    def __init__(self):
        self.root = Path.cwd().resolve()
        self.cache = {}

    def read(self, path):
        parts = path_parts(path)
        if path not in self.cache:
            source = self.root.joinpath(*parts).resolve()
            require(source.is_relative_to(self.root), "source leaves repository")
            text = source.read_text(encoding="utf-8-sig").removesuffix("\n")
            self.cache[path] = text.split("\n")
        return self.cache[path]

    def excerpt(self, row):
        start, end = evidence(row)
        lines = self.read(row.get("path"))
        require(end <= len(lines), f"{row['path']} ends before line {end}")
        excerpt = "\n".join(lines[start - 1:end])
        require(excerpt.strip(), "empty evidence")
        return excerpt

    def verify(self, rows):
        for row in rows:
            require(digest(self.excerpt(row)) == row["sha256"],
                    f"stale evidence in {row['path']} at {row['lines']}")


def compile_save(rows, sources):
    """Bind reviewed rows to passages. No claims are inferred from prose."""
    header = rows[0]
    require(header.get("type") == "save" and
            all(r.get("type") != "save" for r in rows[1:]), "expected one save per change file")
    result = []
    for row in rows:
        require("sha256" not in row, "change files must omit generated sha256")
        item = {"path": header.get("path"), **row}
        excerpt = sources.excerpt(item)
        item["sha256"] = digest(excerpt)
        if "extract" in item:
            require(item.pop("extract") is True and item.get("type") == "edge"
                    and "object" not in item and "value" not in item,
                    "extract requires an edge without object or value")
            item["value"] = excerpt
        result.append(item)
    return result


def fields(row, required, optional=()):
    required = set(required) | {"type", "path", "lines", "sha256"}
    missing = required - row.keys()
    extra = row.keys() - required - set(optional)
    require(not missing and not extra, f"missing fields {sorted(missing)}, extra fields {sorted(extra)}")
    for key in row.keys() - {"lines", "save", "v", "aliases"}:
        require(string(row[key]), f"invalid {key}")
    for key in row.keys() & {"id", "kind", "predicate"}:
        require(ID.fullmatch(row[key]), f"invalid {key} {row[key]!r}")


def folded(text):
    return unicodedata.normalize("NFC", text).casefold()


class Graph:
    def __init__(self, rows):
        self.saves = {}
        self.nodes = {}
        self.edges = {}
        self.ends = {}
        self.active = {}
        self.latest = None
        for line, row in enumerate(rows, 1):
            try:
                self.add(row)
            except ValueError as exc:
                raise ValueError(f"graph line {line}: {exc}") from exc
        require(self.saves, "missing save header")

    def add(self, row):
        kind = row.get("type")
        if kind == "save":
            fields(row, ("project", "run", "save", "v"))
            n = row["save"]
            require(type(row["v"]) is int and row["v"] == 1, "unsupported version")
            require(type(n) is int and n >= 0, "invalid save number")
            if self.latest is None:
                self.project, self.run = row["project"], row["run"]
            require((row["project"], row["run"]) == (self.project, self.run), "wrong project or run")
            require(self.latest is None or n == self.latest + 1, "saves must be consecutive")
            self.latest = n
            self.saves[n] = []
        require(self.latest is not None, "missing save header")
        parts = path_parts(row.get("path"))
        if parts[0] == "Projects":
            require(len(parts) >= 3 and parts[1] == self.project, "cross-project source")
        evidence(row)
        require(isinstance(row.get("sha256"), str) and re.fullmatch("[0-9a-f]{64}", row["sha256"]),
                "invalid evidence digest")
        if kind in ("node", "edge"):
            key = row.get("id")
            require(string(key) and key not in self.nodes and key not in self.edges,
                    f"missing or duplicate id {key!r}")
        if kind == "node":
            fields(row, ("id", "kind", "name"), ("aliases",))
            aliases = row.get("aliases", [])
            require(isinstance(aliases, list) and all(map(string, aliases)), "invalid aliases")
            self.nodes[key] = (self.latest, row)
        elif kind == "edge":
            self.add_edge(row)
        elif kind == "end":
            fields(row, ("target", "reason"))
            require(row["reason"] in ("changed", "resolved", "corrected", "withdrawn"),
                    "invalid end reason")
            target = row["target"]
            require(target in self.edges and target not in self.ends, f"inactive edge {target}")
            self.ends[target] = (self.latest, row)
            del self.active[self.slot(self.edges[target][1])]
        elif kind != "save":
            raise ValueError(f"unknown record type {kind!r}")
        self.saves[self.latest].append(row)

    @staticmethod
    def slot(row):
        key = (row["layer"], row.get("holder"), row["subject"], row["predicate"])
        if row["predicate"] in SINGLE:
            return key
        return key + (row.get("object"), row.get("value"))

    def add_edge(self, row):
        required = ["id", "layer", "subject", "predicate"]
        if row.get("layer") == "pov":
            required.extend(["holder", "stance", "basis"])
        fields(row, required, ("object", "value"))
        require(row["layer"] in ("story", "canon", "narrator", "pov"), "unknown layer")
        require(("object" in row) != ("value" in row), "supply exactly one object or value")
        for field in ("subject", "object", "holder"):
            if field in row:
                require(row[field] in self.nodes, f"unknown {field} {row[field]}")
        if row["layer"] == "pov":
            require(self.nodes[row["holder"]][1]["kind"] == "character", "holder must be a character")
            require(row["stance"] in STANCES, "invalid stance")
        slot = self.slot(row)
        require(slot not in self.active, f"end active edge {self.active.get(slot)} first")
        self.active[slot] = row["id"]
        self.edges[row["id"]] = (self.latest, row)

    def resolve(self, name, at):
        if name in self.nodes and self.nodes[name][0] <= at:
            return name
        matches = [key for key, (since, row) in self.nodes.items()
                   if since <= at and any(folded(name) == folded(label)
                                          for label in [row["name"], *row.get("aliases", [])])]
        require(len(matches) == 1, "unknown or ambiguous entity, use a unique ID")
        return matches[0]

    def query(self, project, run, *, at=None, layer=None, pov=None,
              entity=None, predicate=None, history=False):
        require((project, run) == (self.project, self.run), "wrong project or run")
        at = self.latest if at is None else at
        require(at in self.saves, "save outside graph coverage")
        require(layer in (None, "story", "canon", "narrator") and not (pov is not None and layer),
                "choose one layer or one character")
        layer = "pov" if pov is not None else layer or "story"
        if pov is not None:
            pov = self.resolve(pov, at)
            require(self.nodes[pov][1]["kind"] == "character", "POV must be a character")
        if entity is not None:
            entity = self.resolve(entity, at)
        matches = []
        for key, (since, row) in self.edges.items():
            if since > at or row["layer"] != layer or row.get("holder") != pov:
                continue
            if entity is not None and entity not in (row["subject"], row.get("object")):
                continue
            if predicate is not None and row["predicate"] != predicate:
                continue
            item = {"since": since, **row}
            if key in self.ends and self.ends[key][0] <= at:
                if not history:
                    continue
                end, closure = self.ends[key]
                item["ended"] = {"save": end, **closure}
            matches.append(item)
        return {"project": project, "run": run, "at": at, "layer": layer,
                "holder": pov, "matches": matches}
