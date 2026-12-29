"""Local round trips and continuity invariants. Run from the repository root."""

import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import kg
from graph import Graph, Sources, compile_save, encode, parse

ROOT = Path("Utilities/KnowledgeGraph")
EXAMPLE = ROOT / "example"
CHANGES = [EXAMPLE / "01.jsonl", EXAMPLE / "02.jsonl"]
SNAPSHOT = EXAMPLE / "graph.jsonl"


def read(path):
    return parse(path.read_text(encoding="utf-8"))


class StoryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "graph.jsonl"
        self.graph, _ = kg.update(self.out, CHANGES)

    def find(self, **options):
        return self.graph.query("Lantern", "demo", **options)["matches"]

    def test_rebuild_and_retry(self):
        self.assertEqual(self.out.read_bytes(), SNAPSHOT.read_bytes())
        kg.checked(self.out, Sources())
        self.assertEqual(kg.update(self.out, CHANGES)[1], 0)
        self.assertEqual(self.out.read_bytes(), SNAPSHOT.read_bytes())

    def test_save_time_and_history(self):
        early = self.find(at=1, entity="Signal lantern", predicate="at", history=True)
        self.assertEqual(early[0]["object"], "pier")
        self.assertNotIn("ended", early[0])
        self.assertEqual(self.find(predicate="at")[0]["object"], "boathouse")
        self.assertEqual(self.find(entity="pier"), [])
        self.assertEqual(self.find(entity="pier", history=True)[0]["ended"]["save"], 2)
        self.assertEqual(self.find(at=1, layer="narrator"), [])

    def test_observers_and_layers(self):
        self.assertEqual([m["id"] for m in self.find()], ["in_boathouse", "full_tank"])
        self.assertEqual(self.find(layer="narrator")[0]["id"], "next_turn")
        self.assertEqual(self.find(layer="canon")[0]["id"], "midnight")
        self.assertEqual(self.find(pov="มะลิ")[0]["stance"], "suspects")
        self.assertEqual([m["value"] for m in self.find(pov="MALI")], ["empty"])
        self.assertEqual([m["value"] for m in self.find(pov="kit")], ["full"])
        self.assertEqual(self.find(pov="kit", at=1), [])

    def test_fail_closed(self):
        for filters in [{"at": 0}, {"at": 3}, {"pov": "pier"}, {"pov": "nobody"},
                        {"pov": "mali", "layer": "canon"}, {"layer": "pov"}]:
            with self.subTest(filters=filters), self.assertRaises(ValueError):
                self.find(**filters)
        with self.assertRaises(ValueError):
            self.graph.query("Lantern", "another-run")

    def test_dry_run_and_invalid_updates_leave_graph_unchanged(self):
        path = self.out.parent / "step.jsonl"
        kg.update(path, CHANGES, dry_run=True)
        self.assertFalse(path.exists())
        kg.update(path, CHANGES[:1])
        original = path.read_bytes()
        change = self.out.parent / "change.jsonl"
        for edit in [{"save": 1}, {"save": 3}, {"run": "elsewhere"}, {"project": "Other"},
                     {"v": 2}, {"lines": [1, 900]}, {"path": "../outside.md"}]:
            rows = read(CHANGES[1])
            rows[0].update(edit)
            change.write_text(encode(rows), encoding="utf-8")
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                kg.update(path, [change])
            self.assertEqual(path.read_bytes(), original)
        kg.update(path, CHANGES[1:])
        self.assertEqual(path.read_bytes(), self.out.read_bytes())

    def test_replay_is_type_sensitive(self):
        rows = read(CHANGES[0])
        rows[0]["v"] = True
        change = self.out.parent / "wrong-version.jsonl"
        change.write_text(encode(rows), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "conflicting replay"):
            kg.update(self.out, [change])

    def test_bad_links_duplicates_and_hidden_fields(self):
        for key, edit in [("kit", {"id": "mali"}), ("kit_check", {"holder": "pier"}),
                          ("in_boathouse", {"object": "moon"}), ("on_pier", {"value": "also"}),
                          ("empty_guess", {"stance": "fact"}), ("next_turn", {"hidden": "oops"}),
                          ("mali", {"path": "Projects/Other/notes.md"})]:
            rows = read(SNAPSHOT)
            next(r for r in rows if r.get("id") == key).update(edit)
            with self.subTest(key=key), self.assertRaises(ValueError):
                Graph(rows)
        with self.assertRaisesRegex(ValueError, "end active"):
            Graph([r for r in read(SNAPSHOT) if r["type"] != "end"])

    def test_stale_evidence_and_extract(self):
        rows = read(SNAPSHOT)
        rows[1]["sha256"] = "a" * 64
        with self.assertRaisesRegex(ValueError, "stale evidence"):
            Sources().verify(rows)
        changes = read(CHANGES[1])
        del changes[-1]["value"]
        changes[-1]["extract"] = True
        edge = compile_save(changes, Sources())[-1]
        self.assertTrue(edge["value"].startswith("Kit calls,"))

    def test_invalid_jsonl(self):
        for text in ["", "[]", "{}\n\n", '{"type":"save","type":"node"}', "{oops}"]:
            with self.assertRaises(ValueError):
                parse(text)

    def test_scan_command(self):
        output = subprocess.check_output(
            [sys.executable, str(ROOT / "kg.py"), "scan", str(EXAMPLE / "01.md"),
             "--find", "มะลิ", "--end", "4"], encoding="utf-8")
        self.assertEqual(json.loads(output)["lines"], [3, 3])

    @patch("kg.read_github")
    def test_pinned_links_include_closure(self, remote):
        sha = "a" * 40
        remote.return_value = (sha, SNAPSHOT.read_text(encoding="utf-8"))
        with patch.object(sys, "argv", ["kg", "query", str(SNAPSHOT), "--repo", "a/b",
                                       "--project", "Lantern", "--run", "demo", "--history"]):
            result = kg.cli()
        self.assertEqual(result["revision"], sha)
        first = result["matches"][0]
        self.assertIn(f"/blob/{sha}/", first["url"])
        self.assertTrue(first["ended"]["url"].endswith("/02.md#L3-L3"))
