"""Fetch JSONL snapshots from GitHub.com at a single reproducible revision."""

import os
import re
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

MAX_BYTES = 32 * 1024 * 1024


def _get(url: str, accept: str, limit: int) -> str:
    request = Request(url, headers={"Accept": accept, "User-Agent": "NovelsContext"})
    token = os.getenv("GITHUB_TOKEN")
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        with urlopen(request, timeout=30) as response:
            data = response.read(limit + 1)
            length = response.headers.get("Content-Length")
    except HTTPError as exc:
        exc.close()
        raise ValueError(
            f"GitHub HTTP {exc.code}. Check repository, ref, path, access and rate limit."
        ) from None
    except (OSError, HTTPException, ValueError):
        raise ValueError("GitHub request failed. Check connection and token format.") from None
    if len(data) > limit:
        raise ValueError(f"GitHub response exceeds {limit} bytes. Use a local checkout.")
    if length is not None and len(data) != int(length):
        raise ValueError("Incomplete GitHub response. Retry the query.")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("GitHub response is not UTF-8.") from None


def _relative(value: str) -> bool:
    return (isinstance(value, str) and not re.search(r"[\x00-\x1f\x7f\\]", value)
            and all(part not in {"", ".", ".."} for part in value.split("/")))


def _base(repo: str, path: str) -> str:
    if (not isinstance(repo, str) or not re.fullmatch(r"[\w-]+/[\w.-]+", repo, re.ASCII)
            or repo.split("/")[1] in {".", ".."}):
        raise ValueError("Expected an owner/repository name on GitHub.com.")
    if not _relative(path) or not path.endswith(".jsonl"):
        raise ValueError("Expected a repository-relative .jsonl file path.")
    return f"https://api.github.com/repos/{repo}"


def read_github_at(repo: str, revision: str, path: str) -> str:
    """Read one graph at an already resolved commit without looking up a ref."""
    base = _base(repo, path)
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected a full GitHub commit SHA.")
    return _get(f"{base}/contents/{quote(path)}?ref={revision}",
                "application/vnd.github.raw+json", MAX_BYTES)


def read_github(repo: str, ref: str, path: str) -> tuple[str, str]:
    """Resolve a branch, tag or SHA once and return (commit SHA, UTF-8 text)."""
    base = _base(repo, path)
    if not _relative(ref) or any(c.isspace() for c in ref):
        raise ValueError("Expected a Git ref without spaces.")
    sha = _get(f"{base}/commits/{quote(ref, safe='')}", "application/vnd.github.sha", 128).strip()
    return sha, read_github_at(repo, sha, path)
