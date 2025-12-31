from datetime import date

def generate_changelog(commits: list[str]) -> str:
    feats, fixes, other = [], [], []

    for c in commits:
        if c.startswith("feat"):
            feats.append(c)
        elif c.startswith("fix") or c.startswith("perf"):
            fixes.append(c)
        else:
            other.append(c)

    lines = []
    lines.append("# Changelog\n\n")
    lines.append(f"## Unreleased ({date.today().isoformat()})\n\n")

    if feats:
        lines.append("### Features\n\n")
        lines += [f"- {x}\n" for x in feats]
        lines.append("\n")

    if fixes:
        lines.append("### Fixes\n\n")
        lines += [f"- {x}\n" for x in fixes]
        lines.append("\n")

    if other:
        lines.append("### Other\n\n")
        lines += [f"- {x}\n" for x in other]
        lines.append("\n")

    return "".join(lines)
