#!/usr/bin/env bash
# Deletes the work branches of 2026-12-18 and 2026-12-21 that are already merged into main.
# Needs GitHub CLI (gh) signed in with write access. For each branch it checks that the tip is
# still the SHA below and that main contains it (compare: ahead_by == 0); otherwise it skips.
# Run AFTER YehorBabenko88/unified-system#195 is merged (its branch is listed last).
set -euo pipefail
O=YehorBabenko88
while read -r repo branch sha; do
  [ -z "$repo" ] && continue
  tip=$(gh api "repos/$O/$repo/branches/$branch" --jq .commit.sha 2>/dev/null || true)
  if [ "$tip" != "$sha" ]; then echo "skip (moved or gone): $repo $branch"; continue; fi
  ahead=$(gh api "repos/$O/$repo/compare/main...$sha" --jq .ahead_by)
  if [ "$ahead" != "0" ]; then echo "skip (not in main, ahead_by=$ahead): $repo $branch"; continue; fi
  gh api -X DELETE "repos/$O/$repo/git/refs/heads/$branch" && echo "deleted: $repo $branch"
done <<'LIST'
bybit-cluster-grid claude/grid-main-consolidation-20261218 4dc82bcc6b07b81a74a0fe8d0729ecb981592b3d
bybit-cluster-grid claude/grid-math-0.1.2-20261221 8acb194b25692e52b9022d9a5992d0b6595386a6
Terminan claude/terminan-main-consolidation-20261218 1fa25241216bb31341732e4ca2deb6609e93fd29
Terminan claude/terminan-pins-20261221 67a17da9e3863ef8fe5bcb0b006d8f4d2fc90629
math claude/math-main-consolidation-20261218 2a8ffb34e2d0a9c7852c21fd838568ed4556e035
math claude/math-version-0.1.2-20261221 537e6079b91ecb377f6c00dbd31215a1d10491e1
unified-system claude/uni-kit-math-0.1.2-20261221 253baa44c610f30c25e8d7459d2ecab575eac292
LIST
