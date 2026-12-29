"""Read-only, repository-scoped canon dependencies for a single CLI operation."""

import hashlib
import re

from graph import Graph, ID, encode, parse, require, string


class Catalog:
    """Cache each canon once and verify pins independently of later appends."""

    def __init__(self, *, sources=None, fetch=None):
        self.sources = sources
        self.fetch = fetch
        self.graphs = {}
        self.hashes = {}
        self.verified = {}
        self.shared_paths = set()

    def _load(self, path):
        if self.fetch is None:
            root = self.sources.root
            file = (root / path).resolve()
            require(file != root and file.is_relative_to(root) and
                    file.relative_to(root).parts[0].casefold() != "projects",
                    "canon must be a shared repository file")
            text = file.read_text(encoding="utf-8")
        else:
            text = self.fetch(path)
        rows = parse(text)
        require(all("inherits" not in row for row in rows), "nested canon imports are forbidden")
        graph = Graph(rows)
        require(all(row.get("layer", "canon") == "canon" and
                    not row["path"].casefold().startswith("projects/") for row in rows),
                "shared graphs must contain only canon and shared evidence")
        h = hashlib.sha256()
        for number, block in graph.saves.items():
            h.update(encode(block).encode("utf-8"))
            self.hashes[path, number] = h.hexdigest()
        self.graphs[path] = graph

    def resolve(self, ref, *, compiling=False):
        keys = {"as", "path", "project", "run", "at"}
        if not compiling:
            keys.add("sha256")
        require(isinstance(ref, dict) and ref.keys() == keys, "invalid canon reference fields")
        require(all(string(ref[k]) for k in ("as", "path", "project", "run"))
                and ID.fullmatch(ref["as"]), "invalid canon identity or alias")
        path, at = ref["path"], ref["at"]
        require(type(at) is int and at >= 0, "invalid canon cutoff")
        require(path.endswith(".jsonl") and not path.casefold().startswith("projects/") and
                not re.search(r"[\x00-\x1f\x7f\\]", path) and
                all(part not in ("", ".", "..") for part in path.split("/")),
                "expected a shared repository-relative canon graph path")
        if path not in self.graphs:
            self._load(path)
        graph = self.graphs[path]
        require((graph.project, graph.run) == (ref["project"], ref["run"]),
                f"wrong canon project or run for {path}")
        require(at in graph.saves, f"canon cutoff {at} unavailable in {path}")
        pin = self.hashes[path, at]
        require(compiling or ref["sha256"] == pin, f"changed canon through {at} in {path}")
        if self.sources is not None:
            start = self.verified.get(path, min(graph.saves) - 1) + 1
            for number in range(start, at + 1):
                for row in graph.saves[number]:
                    source = row["path"]
                    if source not in self.shared_paths:
                        resolved = self.sources.source_path(source).relative_to(self.sources.root)
                        require(resolved.parts[0].casefold() != "projects", "private canon evidence")
                        self.shared_paths.add(source)
                self.sources.verify(graph.saves[number])
                self.verified[path] = number
        return graph, {**ref, "sha256": pin}
