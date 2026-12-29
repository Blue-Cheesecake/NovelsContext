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

    def source_path(self, path):
        source = self.root.joinpath(*path_parts(path)).resolve()
        require(source != self.root and source.is_relative_to(self.root), "source leaves repository")
        return source

    def read(self, path):
        if path not in self.cache:
            source = self.source_path(path)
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


def compile_save(rows, sources, catalog=None):
    """Bind reviewed rows to passages. No claims are inferred from prose."""
    header = rows[0]
    require(header.get("type") == "save" and
            all(r.get("type") != "save" for r in rows[1:]), "expected one save per change file")
    result = []
    for row in rows:
        require("sha256" not in row, "change files must omit generated sha256")
        item = {"path": header.get("path"), **row}
        if "inherits" in item:
            require(row is header and catalog is not None and
                    isinstance(row["inherits"], list) and row["inherits"],
                    "inherits requires a nonempty list on a save header")
            item["inherits"] = [catalog.resolve(ref, compiling=True)[1] for ref in item["inherits"]]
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
    for key in row.keys() - {"lines", "save", "v", "aliases", "inherits"}:
        require(string(row[key]), f"invalid {key}")
    for key in row.keys() & {"id", "kind", "predicate"}:
        require(ID.fullmatch(row[key]), f"invalid {key} {row[key]!r}")


def folded(text):
    return unicodedata.normalize("NFC", text).casefold()


class Graph:
    def __init__(self, rows, catalog=None):
        self.catalog = catalog
        self.parents = {}
        self.scopes = {}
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

    def inherit(self, refs, scope):
        require(self.catalog is not None and isinstance(refs, list) and refs,
                "inherits requires a catalog and a nonempty list")
        seen = set()
        for entry in refs:
            parent, ref = self.catalog.resolve(entry)
            alias = ref["as"]
            require(alias not in seen, f"duplicate canon alias {alias}")
            seen.add(alias)
            old = scope.get(alias)
            if old:
                require(ref["path"] == old["path"] and ref["at"] >= old["at"],
                        f"cannot rebind {alias} or decrease its cutoff")
            else:
                identities = {(r["project"], r["run"]) for r in scope.values()}
                require((parent.project, parent.run) not in identities | {(self.project, self.run)},
                        "duplicate canon or self-reference")
            start = old["at"] + 1 if old else min(parent.saves)
            for n in range(start, ref["at"] + 1):
                for node in parent.saves[n]:
                    if node["type"] == "node":
                        self.nodes[f"{alias}:{node['id']}"] = (self.latest, node)
            self.parents[alias] = parent
            scope[alias] = ref

    def add(self, row):
        kind = row.get("type")
        if kind == "save":
            fields(row, ("project", "run", "save", "v"), ("inherits",))
            n = row["save"]
            require(type(row["v"]) is int and row["v"] == 1, "unsupported version")
            require(type(n) is int and n >= 0, "invalid save number")
            if self.latest is None:
                self.project, self.run = row["project"], row["run"]
            require((row["project"], row["run"]) == (self.project, self.run), "wrong project or run")
            require(self.latest is None or n == self.latest + 1, "saves must be consecutive")
            scope = self.scopes.get(self.latest, {}).copy()
            self.latest = n
            self.saves[n] = []
            if "inherits" in row:
                self.inherit(row["inherits"], scope)
            self.scopes[n] = scope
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
        optional = ["object", "value"]
        if row.get("layer") == "story":
            optional.append("overrides")
        fields(row, required, optional)
        require(row["layer"] in ("story", "canon", "narrator", "pov"), "unknown layer")
        require(("object" in row) != ("value" in row), "supply exactly one object or value")
        for field in ("subject", "object", "holder"):
            if field in row:
                require(row[field] in self.nodes, f"unknown {field} {row[field]}")
        if row["layer"] == "canon":
            require(":" not in row["subject"], "edit shared canon at its source")
        if "overrides" in row:
            alias, _, edge_id = row["overrides"].partition(":")
            require(alias in self.parents, "override requires a qualified canon edge ID")
            parent = self.parents[alias]
            cutoff = self.scopes[self.latest][alias]["at"]
            require(edge_id in parent.edges and parent.edges[edge_id][0] <= cutoff and
                    (edge_id not in parent.ends or parent.ends[edge_id][0] > cutoff),
                    "override requires an active canon edge")
            original = parent.edges[edge_id][1]
            require(row["subject"] == f"{alias}:{original['subject']}" and
                    row["predicate"] == original["predicate"], "override must match subject and predicate")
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

    def _matches(self, at, layer, holder, history):
        for key, (since, row) in self.edges.items():
            if since > at or row["layer"] != layer or row.get("holder") != holder:
                continue
            item = {"since": since, **row}
            if key in self.ends and self.ends[key][0] <= at:
                if not history:
                    continue
                end, closure = self.ends[key]
                item["ended"] = {"save": end, **closure}
            yield item

    def _canon(self, at, scope, history, selected):
        if selected is None:
            yield from self._matches(at, "canon", None, history)
        for alias, ref in scope.items():
            parent = self.parents[alias]
            for item in parent._matches(ref["at"], "canon", None, history):
                item["canon"] = alias
                for field in ("id", "subject", "object"):
                    if field in item:
                        item[field] = f"{alias}:{item[field]}"
                if "ended" in item:
                    item["ended"]["target"] = item["id"]
                yield item

    def _effective(self, at, scope):
        # Apply story changes before filtering by endpoint, including the old location.
        story = list(self._matches(at, "story", None, False))
        yield from story
        overrides = {row.get("overrides") for row in story}
        slots = {self.slot(row)[1:] for row in story}
        for item in self._canon(at, scope, False, None):
            if item["id"] not in overrides and self.slot(item)[1:] not in slots:
                yield item

    def query(self, project, run, *, at=None, layer=None, pov=None, canon=None,
              entity=None, predicate=None, history=False):
        require((project, run) == (self.project, self.run), "wrong project or run")
        at = self.latest if at is None else at
        require(at in self.saves, "save outside graph coverage")
        require(layer in (None, "story", "canon", "narrator", "effective") and
                sum(v is not None for v in (layer, pov, canon)) <= 1,
                "choose one layer, canon source or character")
        scope = self.scopes[at]
        if canon is not None:
            require(canon in scope, "canon source unavailable at this save")
            layer = "canon"
            scope = {canon: scope[canon]}
        elif pov is not None:
            layer = "pov"
            pov = self.resolve(pov, at)
            require(self.nodes[pov][1]["kind"] == "character", "POV must be a character")
        layer = layer or "story"
        if entity is not None:
            if canon is None:
                entity = self.resolve(entity, at)
            else:
                key = self.parents[canon].resolve(entity.removeprefix(canon + ":"), scope[canon]["at"])
                entity = f"{canon}:{key}"
        result = {"project": project, "run": run, "at": at, "layer": layer, "holder": pov}
        if layer in ("canon", "effective") and scope:
            result["inherits"] = list(scope.values())
        if layer == "canon":
            rows = self._canon(at, scope, history, canon)
        elif layer == "effective":
            require(not history, "effective is a snapshot, use history on story or canon separately")
            rows = self._effective(at, scope)
        else:
            rows = self._matches(at, layer, pov, history)
        result["matches"] = [row for row in rows
                             if (entity is None or entity in (row["subject"], row.get("object")))
                             and (predicate is None or row["predicate"] == predicate)]
        return result
