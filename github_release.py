import os
import json
import urllib.request

def create_github_release_optional(tag: str, title: str, notes: str) -> None:
    """
    Requires:
      - GITHUB_TOKEN
      - GITHUB_REPOSITORY (owner/repo), automatically present in GitHub Actions.
    """
    token = os.getenv("GITHUB_TOKEN")
    repo = os.getenv("GITHUB_REPOSITORY")

    if not token or not repo:
        print("Skipping GitHub Release: missing GITHUB_TOKEN or GITHUB_REPOSITORY env vars.")
        return

    url = f"https://api.github.com/repos/{repo}/releases"
    payload = {
        "tag_name": tag,
        "name": title,
        "body": notes,
        "draft": False,
        "prerelease": False
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Content-Type", "application/json")

    try:
        with urllib.request.urlopen(req) as resp:
            print(f"GitHub release created: HTTP {resp.status}")
    except Exception as e:
        print(f"Failed to create GitHub release: {e}")
