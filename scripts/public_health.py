"""Read-only public GitHub workflow sample. No authentication or writes."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

OWNER = "Vivekp088"


def fetch(path):
    with urlopen("https://api.github.com/repos/" + OWNER + "/" + path, timeout=7) as response:
        return json.load(response)


def row(name, get=fetch):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name):
        raise ValueError("Invalid repository name")
    url = f"https://github.com/{OWNER}/{name}"
    repo = get(name)
    if repo["private"] or repo["archived"] or repo["fork"] or repo["full_name"].lower() != f"{OWNER}/{name}".lower():
        return None
    query = urlencode({"branch": repo["default_branch"], "per_page": 1})
    runs = get(name + "/actions/runs?" + query)["workflow_runs"]
    state = "No runs"
    if runs:
        run = runs[0]
        result = run["conclusion"] or run["status"]
        if not re.fullmatch("[a-z_]+", result):
            raise ValueError("Unexpected state")
        state = f"[{result}]({url}/actions/runs/{int(run['id'])})"
    return f"| [{name}]({url}) | {state} | [Issues]({url}/issues) · [PRs]({url}/pulls) · [Releases]({url}/releases) |"


def test():
    repo = dict(private=False, archived=False, fork=False, full_name=OWNER+"/lab", default_branch="feature/a")
    runs = []
    def fixture(path):
        if path == "lab":
            return repo
        assert "branch=feature%2Fa" in path
        return {"workflow_runs": runs}
    assert "No runs" in row("lab", fixture)
    runs.append(dict(conclusion=None, status="queued", id=123))
    assert "[queued]" in row("lab", fixture)
    runs[0]["conclusion"] = "failure"
    assert "failure" in row("lab", fixture)
    for flag in ("private", "archived", "fork"):
        assert row("lab", lambda _: dict(repo, **{flag: True})) is None
    assert row("lab", lambda _: dict(repo, full_name="other/lab")) is None


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
        sys.exit()
    projects = json.loads(Path("docs/project-catalog.json").read_text())["projects"]
    print("## Latest default-branch workflow per public project\n")
    print("| Repository | Latest run | Explore |\n| --- | --- | --- |")
    missing = 0
    for name in sorted({p["name"] for p in projects} | {"vivekp088.github.io"}):
        try:
            line = row(name)
            if line:
                print(line)
        except (OSError, ValueError, TypeError, KeyError):
            missing += 1
    if missing:
        print(f"\nUnavailable readings: {missing}. Check API availability and rate limits.")
        sys.exit(1)
