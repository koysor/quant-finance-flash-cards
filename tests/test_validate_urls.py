"""The URL validator can be limited to one card (no network is used)."""

import json
import subprocess

import pytest

from scripts import validate_urls


@pytest.fixture
def checked(tmp_path, monkeypatch):
    """Two cards' resources, and the list of URLs the validator checks."""
    resources = {
        name: {"websites": [{"title": name, "url": f"https://example.com/{name}"}]}
        for name in ("risk/a", "risk/b")
    }
    path = tmp_path / "resources.json"
    path.write_text(json.dumps(resources), encoding="utf-8")
    monkeypatch.setattr(validate_urls, "RESOURCES_PATH", path)
    urls = []

    async def check_url(session, semaphore, card_id, category, entry):
        urls.append(entry["url"])
        return card_id, category, entry["title"], entry["url"], True

    monkeypatch.setattr(validate_urls, "check_url", check_url)
    return urls


def test_card_checks_only_that_card(checked):
    assert validate_urls.cli(["--card", "risk/b"]) == 0
    assert checked == ["https://example.com/risk/b"]


def test_force_checks_every_card(checked):
    assert validate_urls.cli(["--force"]) == 0
    assert len(checked) == 2


def test_unknown_card_fails(checked):
    assert validate_urls.cli(["--card", "risk/missing"]) == 1
    assert checked == []


def test_changed_checks_only_staged_changes(checked):
    path = validate_urls.RESOURCES_PATH

    def git(*arguments):
        identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
        subprocess.run(
            ["git", *identity, *arguments],
            cwd=path.parent,
            check=True,
            capture_output=True,
        )

    git("init")
    git("add", path.name)
    git("commit", "--no-verify", "-m", "first")
    resources = json.loads(path.read_text(encoding="utf-8"))
    resources["risk/c"] = {"websites": [{"title": "c", "url": "https://c.test"}]}
    path.write_text(json.dumps(resources), encoding="utf-8")
    git("add", path.name)
    # An unstaged edit is not part of the commit, so it is not checked.
    resources["risk/a"] = {"websites": [{"title": "a", "url": "https://a.test"}]}
    path.write_text(json.dumps(resources), encoding="utf-8")

    assert validate_urls.cli(["--changed"]) == 0
    assert checked == ["https://c.test"]
