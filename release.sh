#!/usr/bin/env bash
set -euo pipefail

CURRENT_VERSION="${1:-}"
COMMITS_FILE="${2:-}"

if [[ -z "$CURRENT_VERSION" || -z "$COMMITS_FILE" ]]; then
  echo "Usage: bash scripts/release.sh <current_version> <commits_file>"
  exit 1
fi

echo "==> Computing next version..."
NEXT=$(releaseops bump --current "$CURRENT_VERSION" --commits "$COMMITS_FILE" | grep "^next=" | cut -d= -f2)
TAG="v${NEXT}"

echo "==> Generating changelog..."
releaseops changelog --commits "$COMMITS_FILE" --out CHANGELOG.md

echo "==> Creating git tag: $TAG"
git tag "$TAG" || true

echo "Done. Next steps:"
echo "  git push origin $TAG"
