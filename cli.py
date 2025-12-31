import argparse
from releaseops.semver import next_version_from_commits
from releaseops.changelog import generate_changelog
from releaseops.github_release import create_github_release_optional

def main():
    parser = argparse.ArgumentParser(prog="releaseops", description="ReleaseOps Toolkit CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    bump = sub.add_parser("bump", help="Compute next semver version from commits")
    bump.add_argument("--current", required=True, help="Current version like 1.2.3")
    bump.add_argument("--commits", required=True, help="Path to commit messages text file")

    ch = sub.add_parser("changelog", help="Generate changelog from commits")
    ch.add_argument("--commits", required=True, help="Path to commit messages text file")
    ch.add_argument("--out", default="CHANGELOG.md", help="Output file path")

    rel = sub.add_parser("gh-release", help="(Optional) Create GitHub release (needs env vars)")
    rel.add_argument("--tag", required=True, help="Tag name e.g. v1.2.4")
    rel.add_argument("--title", required=True, help="Release title")
    rel.add_argument("--notes", required=True, help="Release notes body text")

    args = parser.parse_args()

    if args.cmd == "bump":
        with open(args.commits, "r", encoding="utf-8") as f:
            commits = [line.strip() for line in f if line.strip()]
        nxt, bump_type = next_version_from_commits(args.current, commits)
        print(f"current={args.current}")
        print(f"bump={bump_type}")
        print(f"next={nxt}")

    elif args.cmd == "changelog":
        with open(args.commits, "r", encoding="utf-8") as f:
            commits = [line.strip() for line in f if line.strip()]
        text = generate_changelog(commits)
        with open(args.out, "w", encoding="utf-8") as out:
            out.write(text)
        print(f"Wrote {args.out}")

    elif args.cmd == "gh-release":
        create_github_release_optional(args.tag, args.title, args.notes)

if __name__ == "__main__":
    main()
