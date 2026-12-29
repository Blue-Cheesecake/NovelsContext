"""Offline tests for the GitHub reader."""

import io
import os
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from github_source import read_github, read_github_at

SHA = "12ab" * 10
REPO = "Blue-Cheesecake/NovelsContext"
PATH = "Projects/A #1/graph.jsonl"


def response(data):
    stream = io.BytesIO(data)
    stream.headers = {"Content-Length": str(len(data))}
    return stream


@patch("github_source.urlopen")
class GitHubTests(unittest.TestCase):
    @patch.dict(os.environ, {"GITHUB_TOKEN": "test-token"})
    def test_resolves_once_and_pins_raw_file(self, get):
        text = '{"name":"อรุณ"}\n'
        get.side_effect = [response((SHA + "\n").encode()), response(text.encode())]
        self.assertEqual(read_github(REPO, "draft/run", PATH), (SHA, text))
        commit, graph = [c.args[0] for c in get.call_args_list]
        base = f"https://api.github.com/repos/{REPO}"
        self.assertEqual(commit.full_url, base + "/commits/draft%2Frun")
        self.assertEqual(commit.get_header("Accept"), "application/vnd.github.sha")
        self.assertEqual(graph.full_url, base + "/contents/Projects/A%20%231/graph.jsonl?ref=" + SHA)
        self.assertEqual(graph.get_header("Accept"), "application/vnd.github.raw+json")
        for req in (commit, graph):
            self.assertEqual(req.unredirected_hdrs["Authorization"], "Bearer test-token")

    def test_invalid_parameters_do_not_make_requests(self, get):
        for args in [("user/repo?foo", "main", PATH), (REPO, "", PATH),
                     (REPO, "main", "../one.jsonl"), (REPO, "main", "one.md")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                read_github(*args)
        get.assert_not_called()

    def test_pinned_graph_needs_only_one_contents_request(self, get):
        text = '{"name":"อรุณ"}\n'
        get.return_value = response(text.encode())
        self.assertEqual(read_github_at(REPO, SHA, "Canon #1/graph.jsonl"), text)
        get.assert_called_once()
        request = get.call_args.args[0]
        self.assertEqual(request.full_url,
                         f"https://api.github.com/repos/{REPO}/contents/Canon%20%231/graph.jsonl?ref={SHA}")
        self.assertEqual(request.get_header("Accept"), "application/vnd.github.raw+json")

    def test_pinned_graph_requires_safe_path_and_full_sha_before_request(self, get):
        for args in [(REPO, "main", PATH), (REPO, SHA[:7], PATH), (REPO, SHA + "?x", PATH),
                     ("user/repo/other", SHA, PATH), (REPO, SHA, "/root.jsonl"),
                     (REPO, SHA, "a/../graph.jsonl"), (REPO, SHA, "x.md"),
                     (REPO, SHA, "a\\b.jsonl"), (REPO, SHA, None)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                read_github_at(*args)
        get.assert_not_called()

    @patch.dict(os.environ, {"GITHUB_TOKEN": ""})
    def test_http_error_without_auth_or_server_detail(self, get):
        get.side_effect = HTTPError("url", 404, "private details", {}, None)
        with self.assertRaisesRegex(ValueError, "HTTP 404") as error:
            read_github(REPO, "main", PATH)
        self.assertNotIn("private details", str(error.exception))
        self.assertFalse(get.call_args.args[0].has_header("Authorization"))

    def test_refuses_invalid_sha(self, get):
        get.return_value = response(b"short")
        with self.assertRaisesRegex(ValueError, "commit SHA"):
            read_github(REPO, "main", PATH)
        self.assertEqual(get.call_count, 1)

    @patch("github_source.MAX_BYTES", 4)
    def test_refuses_unusable_snapshots(self, get):
        partial = response(b"{}")
        partial.headers["Content-Length"] = "3"
        for data, reason in [(partial, "Incomplete"), (response(b"12345"), "exceeds"),
                             (response(b"\xff"), "UTF-8"), (TimeoutError(), "request failed")]:
            get.side_effect = [response(SHA.encode()), data]
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                read_github(REPO, "main", PATH)
