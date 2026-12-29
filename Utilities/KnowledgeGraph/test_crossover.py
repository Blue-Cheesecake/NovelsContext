"""Two canon graphs, one divergent story, and a later canon disclosure."""

import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import call, patch

import kg
from canon import Catalog
from graph import Graph, Sources, encode, parse

ROOT = Path("Utilities/KnowledgeGraph/example/crossover")
STORY = ROOT / "story/graph.jsonl"


class CrossoverTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.graph, _ = kg.checked(STORY, Sources())

    def find(self, **options):
        return self.graph.query("Crossing", "demo", **options)["matches"]

    def test_reproduce_without_copying_nodes(self):
        for folder in ("sea", "sky", "story"):
            source = ROOT / folder
            output = self.tmp / folder / "graph.jsonl"
            kg.update(output, sorted(source.glob("0*.jsonl")))
            self.assertEqual(output.read_bytes(), (source / "graph.jsonl").read_bytes())
        rows = parse(STORY.read_text(encoding="utf-8"))
        self.assertEqual([r["type"] for r in rows], ["save", "edge", "edge", "edge"])
        self.assertFalse(any(r.get("layer") == "canon" for r in rows))

    def test_separate_canon_and_story(self):
        canon = self.find(layer="canon")
        self.assertCountEqual([r["id"] for r in canon], ["sea:post", "sky:post"])
        self.assertCountEqual([r["id"] for r in self.find()], ["arrival", "greeting"])
        greeting, = self.find(predicate="greeted")
        self.assertEqual((greeting["subject"], greeting["object"]), ("sea:keeper", "sky:keeper"))

    def test_override_precedes_location_filter(self):
        rows = self.find(layer="effective", predicate="at")
        self.assertCountEqual([r["id"] for r in rows], ["arrival", "sky:post"])
        self.assertTrue(all(r["object"] == "sky:observatory" for r in rows))
        self.assertEqual(self.find(layer="effective", entity="sea:pier"), [])
        original, = self.find(layer="canon", entity="sea:pier")
        self.assertEqual(original["subject"], "sea:keeper")

    def test_inherited_characters_have_independent_knowledge(self):
        claim, = self.find(pov="sky:keeper")
        self.assertEqual((claim["id"], claim["stance"]), ("ticket", "suspects"))
        self.assertEqual(self.find(pov="sea:keeper"), [])

    def test_ambiguous_alias_requires_a_scope(self):
        with self.assertRaises(ValueError):
            self.find(layer="canon", entity="Keeper")
        claim, = self.find(canon="sea", entity="Keeper")
        self.assertEqual(claim["id"], "sea:post")

    def test_advancing_one_cutoff_preserves_earlier_snapshot(self):
        first = STORY.with_name("01.jsonl")
        header = parse(first.read_text(encoding="utf-8"))[0]
        header["save"] = 2
        header["inherits"][0]["at"] = 2
        second = self.tmp / "02.jsonl"
        second.write_text(encode([header]), encoding="utf-8")
        self.graph, _ = kg.update(self.tmp / "graph.jsonl", [first, second])
        with self.assertRaises(ValueError):
            self.find(layer="canon", entity="sea:hatch", at=1)
        self.assertEqual(self.find(layer="canon", predicate="found", at=1), [])
        discovery, = self.find(layer="canon", entity="sea:hatch", at=2)
        self.assertEqual(discovery["id"], "sea:discovery")
        self.assertEqual(self.find(canon="sky", at=1), self.find(canon="sky", at=2))

    @patch("kg.read_github_at")
    @patch("kg.read_github")
    def test_remote_reads_share_one_revision(self, story, parents):
        sha = "a" * 40
        story.return_value = (sha, STORY.read_text(encoding="utf-8"))
        parents.side_effect = lambda repo, revision, path: Path(path).read_text(encoding="utf-8")
        with patch.object(sys, "argv", ["kg", "query", str(STORY), "--repo", "a/b",
                                       "--project", "Crossing", "--run", "demo", "--layer", "canon"]):
            result = kg.cli()
        story.assert_called_once_with("a/b", "main", str(STORY))
        self.assertCountEqual(parents.call_args_list, [
            call("a/b", sha, str(ROOT / folder / "graph.jsonl")) for folder in ("sea", "sky")
        ])
        self.assertCountEqual([r["url"] for r in result["matches"]], [
            f"https://github.com/a/b/blob/{sha}/{ROOT}/{folder}/source.md#L3-L3"
            for folder in ("sea", "sky")
        ])

    def test_invalid_imports_do_not_change_an_existing_story(self):
        path = self.tmp / "graph.jsonl"
        path.write_bytes(STORY.read_bytes())
        rows = parse(STORY.with_name("01.jsonl").read_text(encoding="utf-8"))
        header = dict(rows[0], save=2)
        sea, sky = header["inherits"]
        for invalid in [
            [dict(sea, at=True)], [dict(sea, at=3)], [dict(sea, at=0)],
            [dict(sea, run="wrong")], [dict(sea, project="wrong")],
            [dict(sea, path="../other.jsonl")], [dict(sea, path="Projects/A/graph.jsonl")],
            [dict(sea, **{"as": "extra"})], [sea, sea], [dict(sky, **{"as": "sea"})],
        ]:
            change = self.tmp / "bad.jsonl"
            change.write_text(encode([dict(header, inherits=invalid)]), encoding="utf-8")
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                kg.update(path, [change])
            self.assertEqual(path.read_bytes(), STORY.read_bytes())

    def test_rejects_changed_prefix_noncanon_and_nested_imports(self):
        story = parse(STORY.read_text(encoding="utf-8"))
        sea = parse((ROOT / "sea/graph.jsonl").read_text(encoding="utf-8"))
        for index, change, reason in [
            (1, {"name": "Renamed"}, "changed canon"),
            (3, {"layer": "story"}, "only canon"),
            (0, {"inherits": story[0]["inherits"]}, "nested"),
        ]:
            bad = sea.copy()
            bad[index] = {**bad[index], **change}
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, reason):
                Graph(story, Catalog(fetch=lambda path: encode(bad)))

    def test_pin_survives_append_and_prevents_future_references(self):
        rows = parse(STORY.read_text(encoding="utf-8"))
        sea = parse((ROOT / "sea/graph.jsonl").read_text(encoding="utf-8"))

        def before_append(path):
            return encode(sea[:4]) if path.endswith("sea/graph.jsonl") else Path(path).read_text(encoding="utf-8")

        earlier = Graph(rows, Catalog(fetch=before_append))
        self.assertEqual(earlier.query("Crossing", "demo", layer="canon")["matches"],
                         self.find(layer="canon"))
        rows[1]["object"] = "sea:hatch"
        with self.assertRaisesRegex(ValueError, "unknown object"):
            Graph(rows, Catalog(sources=Sources()))

    def test_explicit_multivalued_override_is_reversible(self):
        rows = parse(STORY.with_name("01.jsonl").read_text(encoding="utf-8"))
        rows[0]["inherits"][0]["at"] = 2
        rows.append(dict(rows[1], id="alternate", predicate="found", object="sea:pier",
                         overrides="sea:discovery"))
        first, second = self.tmp / "first.jsonl", self.tmp / "second.jsonl"
        first.write_text(encode(rows), encoding="utf-8")
        header = dict(rows[0], save=2)
        del header["inherits"]
        closure = {"type": "end", "reason": "corrected", "target": "alternate", "lines": [4, 4]}
        second.write_text(encode([header, closure]), encoding="utf-8")
        self.graph, _ = kg.update(self.tmp / "graph.jsonl", [first, second])
        self.assertEqual(self.find(layer="effective", predicate="found", at=1)[0]["id"], "alternate")
        self.assertEqual(self.find(layer="canon", predicate="found", at=1)[0]["id"], "sea:discovery")
        self.assertEqual(self.find(layer="effective", predicate="found", at=2)[0]["id"], "sea:discovery")
        rows[-1]["overrides"] = "sky:post"
        first.write_text(encode(rows), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "match subject and predicate"):
            kg.update(self.tmp / "invalid.jsonl", [first])

    def test_parent_history_respects_the_story_cutoff(self):
        # Simulate an end recorded in the second Sea chapter, past the initial pin.
        sea = parse((ROOT / "sea/graph.jsonl").read_text(encoding="utf-8"))
        evidence = {k: sea[-1][k] for k in ("path", "lines", "sha256")}
        sea.append(dict(evidence, type="end", target="post", reason="changed"))

        def fetch(path):
            if path.endswith("sea/graph.jsonl"):
                return encode(sea)
            return Path(path).read_text(encoding="utf-8")

        catalog = Catalog(fetch=fetch)
        rows = parse(STORY.read_text(encoding="utf-8"))
        ref = dict(rows[0]["inherits"][0], at=2)
        del ref["sha256"]
        _, pin = catalog.resolve(ref, compiling=True)
        rows.append(dict(rows[0], save=2, inherits=[pin]))
        self.graph = Graph(rows, catalog)
        early, = self.find(canon="sea", at=1, history=True)
        self.assertNotIn("ended", early)
        self.assertEqual(self.find(canon="sea", at=2, predicate="at"), [])
        later, = self.find(canon="sea", at=2, predicate="at", history=True)
        self.assertEqual(later["ended"]["target"], "sea:post")
        self.assertEqual(later["ended"]["save"], 2)

    def test_canon_evidence_cannot_link_into_a_project(self):
        private = self.tmp / "Projects" / "Other"
        private.mkdir(parents=True)
        (private / "source.md").write_text("secret", encoding="utf-8")
        (self.tmp / "source.md").symlink_to(private / "source.md")
        sources = Sources()
        sources.root = self.tmp.resolve()
        sea = parse((ROOT / "sea/graph.jsonl").read_text(encoding="utf-8"))
        sea[0]["path"] = "source.md"
        catalog = Catalog(sources=sources, fetch=lambda path: encode(sea))
        ref = parse(STORY.with_name("01.jsonl").read_text(encoding="utf-8"))[0]["inherits"][0]
        with self.assertRaisesRegex(ValueError, "private canon evidence"):
            catalog.resolve(ref, compiling=True)
