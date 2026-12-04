#!/usr/bin/env bash
# Place the PX test repositories on the Linux filesystem (WSL or native Linux).
#
# Usage: setup.sh [parent-dir]     (default: $HOME/px-test-repos)
#
# Keep parent-dir on the Linux filesystem, not under /mnt/c: symlinks, file
# modes and file-watching behave differently on the Windows mount, and the
# fixture's symlink cases would not be reproduced.
#
# Re-running is safe: the representative repository is re-checked against the
# pinned SHA and the adversarial fixture is regenerated from scratch.
set -euo pipefail

REPRESENTATIVE_URL="https://github.com/pallets-eco/flask-sqlalchemy.git"
REPRESENTATIVE_SHA="b9821789edfafbf7d29d0df7da2b167168dd89cd"  # tag 3.1.1
# Changes whenever make_adversarial_fixture.py changes the fixture content.
# Update it here and in the 00e task file together.
EXPECTED_FIXTURE_SHA="e50049e717ca9b81da62e0033eddab2964e888e2"

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
parent="$(realpath -m "${1:-$HOME/px-test-repos}")"
case "$parent" in
  /mnt/*) echo "error: $parent is on a Windows mount; use a Linux path" >&2; exit 1 ;;
esac
mkdir -p "$parent"

representative="$parent/flask-sqlalchemy"
if [ ! -d "$representative/.git" ]; then
  git clone --quiet "$REPRESENTATIVE_URL" "$representative"
fi
git -C "$representative" -c advice.detachedHead=false checkout --quiet "$REPRESENTATIVE_SHA"
actual_sha="$(git -C "$representative" rev-parse HEAD)"
if [ "$actual_sha" != "$REPRESENTATIVE_SHA" ]; then
  echo "error: flask-sqlalchemy is at $actual_sha, expected $REPRESENTATIVE_SHA" >&2
  exit 1
fi
if [ -n "$(git -C "$representative" status --porcelain)" ]; then
  echo "error: $representative has local changes; remove it and rerun" >&2
  exit 1
fi
echo "flask-sqlalchemy $actual_sha"

fixture_line="$(python3 "$script_dir/make_adversarial_fixture.py" "$parent")"
echo "$fixture_line"
fixture_sha="${fixture_line##* }"
if [ -n "$EXPECTED_FIXTURE_SHA" ] && [ "$fixture_sha" != "$EXPECTED_FIXTURE_SHA" ]; then
  echo "error: adversarial-fixture is $fixture_sha, expected $EXPECTED_FIXTURE_SHA" >&2
  exit 1
fi
