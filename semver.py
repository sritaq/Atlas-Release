import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Version:
    major: int
    minor: int
    patch: int

    @staticmethod
    def parse(s: str) -> "Version":
        m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", s.strip())
        if not m:
            raise ValueError(f"Invalid version: {s}")
        return Version(int(m.group(1)), int(m.group(2)), int(m.group(3)))

    def bump_major(self) -> "Version":
        return Version(self.major + 1, 0, 0)

    def bump_minor(self) -> "Version":
        return Version(self.major, self.minor + 1, 0)

    def bump_patch(self) -> "Version":
        return Version(self.major, self.minor, self.patch + 1)

def classify_bump(commits: list[str]) -> str:
    """
    Conventional commit bump rules:
    - BREAKING CHANGE / feat! -> major
    - feat -> minor
    - fix / perf -> patch
    - otherwise -> patch (safe default)
    """
    text = "\n".join(commits)

    if "BREAKING CHANGE" in text or any(re.match(r".+!:", c) for c in commits):
        return "major"
    if any(c.startswith("feat:") or c.startswith("feat(") for c in commits):
        return "minor"
    if any(c.startswith("fix:") or c.startswith("fix(") or c.startswith("perf:") for c in commits):
        return "patch"
    return "patch"

def next_version_from_commits(current: str, commits: list[str]) -> tuple[str, str]:
    v = Version.parse(current)
    bump_type = classify_bump(commits)
    if bump_type == "major":
        nv = v.bump_major()
    elif bump_type == "minor":
        nv = v.bump_minor()
    else:
        nv = v.bump_patch()
    return f"{nv.major}.{nv.minor}.{nv.patch}", bump_type
