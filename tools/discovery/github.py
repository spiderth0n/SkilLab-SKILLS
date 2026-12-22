"""Minimal GitHub REST client for discovery and the nightly issues/PR.

Authentication: the per-run GITHUB_TOKEN only (env GITHUB_TOKEN or GH_TOKEN). No PAT, no stored key, no other secret.
Without a token, read-only public requests still work locally, at GitHub's lower anonymous rate limit.
Tests replace `GitHub.request` with a fake, so no network is used there.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"


class GitHubError(RuntimeError):
    def __init__(self, status: int, message: str) -> None:
        super().__init__("GitHub API %d: %s" % (status, message))
        self.status = status


class GitHub:
    def __init__(self, repo: str | None = None, token: str | None = None) -> None:
        self.repo = repo or os.environ.get("GITHUB_REPOSITORY") or "spiderth0n/SkilLab-SKILLS"
        self.token = token if token is not None else (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "")

    # ------------------------------------------------------------------ transport
    def request(self, method: str, path: str, params: dict | None = None, body: dict | None = None):
        url = path if path.startswith("http") else API + path
        if params:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
        data = json.dumps(body).encode("utf-8") if body is not None else None
        for attempt in range(4):
            req = urllib.request.Request(url, data=data, method=method)
            req.add_header("Accept", "application/vnd.github+json")
            req.add_header("X-GitHub-Api-Version", "2022-11-28")
            req.add_header("User-Agent", "skillab-discovery")
            if data is not None:
                req.add_header("Content-Type", "application/json")
            if self.token:
                req.add_header("Authorization", "Bearer " + self.token)
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    raw = resp.read()
                    return json.loads(raw) if raw else None
            except urllib.error.HTTPError as exc:
                text = exc.read().decode("utf-8", "replace")[:300]
                if exc.code in (403, 429) and attempt < 3 and ("rate limit" in text.lower() or exc.headers.get("Retry-After")):
                    wait = exc.headers.get("Retry-After")
                    time.sleep(min(90, int(wait) if wait and wait.isdigit() else 20 * (attempt + 1)))
                    continue
                raise GitHubError(exc.code, text) from None
            except urllib.error.URLError:
                if attempt < 3:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise
        raise GitHubError(429, "rate limited")

    def paged(self, path: str, params: dict | None = None, limit: int = 1000) -> list:
        out, page = [], 1
        while len(out) < limit:
            chunk = self.request("GET", path, {**(params or {}), "per_page": 100, "page": page})
            if not chunk:
                break
            out += chunk
            if len(chunk) < 100:
                break
            page += 1
        return out[:limit]

    # ------------------------------------------------------------------ reads
    def search_code(self, q: str, pages: int = 3) -> list[dict]:
        out = []
        for page in range(1, pages + 1):
            res = self.request("GET", "/search/code", {"q": q, "per_page": 100, "page": page}) or {}
            items = res.get("items") or []
            out += items
            if len(items) < 100:
                break
        return out

    def search_repos(self, q: str, pages: int = 1) -> list[dict]:
        out = []
        for page in range(1, pages + 1):
            res = self.request("GET", "/search/repositories", {"q": q, "per_page": 100, "page": page,
                                                              "sort": "updated"}) or {}
            items = res.get("items") or []
            out += items
            if len(items) < 100:
                break
        return out

    def repo_info(self, full_name: str) -> dict:
        return self.request("GET", "/repos/" + full_name) or {}

    def tree(self, full_name: str, ref: str) -> list[dict]:
        res = self.request("GET", "/repos/%s/git/trees/%s" % (full_name, urllib.parse.quote(ref, safe="")),
                           {"recursive": "1"}) or {}
        return res.get("tree") or []

    def open_issues(self) -> list[dict]:
        """Open issues (pull requests excluded)."""
        return [i for i in self.paged("/repos/%s/issues" % self.repo, {"state": "open"}) if "pull_request" not in i]

    def open_pulls(self, head_branch: str) -> list[dict]:
        owner = self.repo.split("/")[0]
        return self.request("GET", "/repos/%s/pulls" % self.repo,
                            {"state": "open", "head": "%s:%s" % (owner, head_branch)}) or []

    # ------------------------------------------------------------------ writes (nightly only, never in dry-run)
    def create_issue(self, title: str, body: str, labels: list[str] | None = None) -> dict:
        return self.request("POST", "/repos/%s/issues" % self.repo,
                            body={"title": title, "body": body, "labels": labels or []}) or {}

    def comment(self, number: int, body: str) -> dict:
        return self.request("POST", "/repos/%s/issues/%d/comments" % (self.repo, number), body={"body": body}) or {}

    def assign(self, number: int, assignees: list[str]) -> None:
        try:
            self.request("POST", "/repos/%s/issues/%d/assignees" % (self.repo, number), body={"assignees": assignees})
        except GitHubError as exc:  # assignment is best effort; the @mention still notifies
            print("could not assign #%d: %s" % (number, exc))

    def create_pull(self, title: str, head: str, base: str, body: str) -> dict:
        return self.request("POST", "/repos/%s/pulls" % self.repo,
                            body={"title": title, "head": head, "base": base, "body": body}) or {}

    def update_pull(self, number: int, title: str, body: str) -> dict:
        return self.request("PATCH", "/repos/%s/pulls/%d" % (self.repo, number), body={"title": title, "body": body}) or {}
