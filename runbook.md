# Release Runbook

## Common failures
### 1) Tag push rejected
- Verify permissions
- Ensure tag format `vX.Y.Z`
- Try `git push --tags`

### 2) GitHub release not created
- Ensure workflow has `contents: write`
- Ensure `GITHUB_TOKEN` exists (default)
- Verify `GITHUB_REPOSITORY` env present

### 3) Version bump unexpected
- Check commit messages follow Conventional Commits
- Major bump triggers:
  - `feat!: ...`
  - `BREAKING CHANGE: ...`
