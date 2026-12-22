#!/usr/bin/env bash
# Deletes the donor repositories strattester and meta_analyse after re-checking that every branch
# head is still an ancestor of the Grid / Terminan archive branch. Needs git and gh with the
# delete_repo scope:  gh auth refresh -h github.com -s delete_repo
# A deleted repository can be restored by its owner for 90 days (GitHub Settings -> Repositories -> Deleted).
set -euo pipefail
O=YehorBabenko88; W=$(mktemp -d)
check() { # donor archive_repo archive_branch
  git clone -q --bare "https://github.com/$O/$2.git" "$W/$2.git"
  git -C "$W/$2.git" fetch -q origin "+refs/heads/$3:refs/heads/$3"
  while read -r sha ref; do
    git -C "$W/$2.git" cat-file -e "$sha" 2>/dev/null && git -C "$W/$2.git" merge-base --is-ancestor "$sha" "$3" \
      || { echo "NOT ARCHIVED: $1 ${ref#refs/heads/} $sha"; exit 1; }
  done < <(git ls-remote --heads "https://github.com/$O/$1.git")
  echo "$1: every branch head is in $2 $3"
}
check strattester bybit-cluster-grid claude/archive-grid-branches-20261218
check meta_analyse Terminan claude/archive-terminan-branches-20261218
for r in strattester meta_analyse; do gh api -X DELETE "repos/$O/$r" && echo "deleted $O/$r"; done
