"""Fetch one JSONL snapshot from GitHub.com at a reproducible revision."""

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


def read_github(repo: str, ref: str, path: str) -> tuple[str, str]:
    """Resolve a branch, tag or SHA once and return (commit SHA, UTF-8 text)."""
    if not re.fullmatch(r"[\w-]+/[\w.-]+", repo, re.ASCII) or repo.split("/")[1] in {".", ".."}:
        raise ValueError("Expected an owner/repository name on GitHub.com.")
    for value in (ref, path):
        if any(part in {"", ".", ".."} for part in value.split("/")) or re.search(
            r"[\x00-\x1f\x7f\\]", value
        ):
            raise ValueError("Expected a Git ref and a repository-relative file path.")
    if not path.endswith(".jsonl") or any(c.isspace() for c in ref):
        raise ValueError("Expected a .jsonl file and a ref without spaces.")

    base = f"https://api.github.com/repos/{repo}"
    sha = _get(f"{base}/commits/{quote(ref, safe='')}", "application/vnd.github.sha", 128).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("GitHub did not return a full commit SHA.")
    text = _get(f"{base}/contents/{quote(path)}?ref={sha}", "application/vnd.github.raw+json", MAX_BYTES)
    return sha, text
