#!/usr/bin/env bash
# Four-module real-machine smoke on the module mains, with PUBLIC Bybit data (no keys, no orders).
# Linux or macOS, ordinary (non-root) user. Needs: git, python3.13, PostgreSQL 16+ binaries.
# Windows: see docs/REAL_MACHINE_TEST_KIT.md in unified-system (same arguments, PowerShell).
# Usage: bash local-real-machine-smoke-20261221.sh /path/to/postgresql/bin [workdir]
set -euo pipefail
PG_BIN=${1:?give the PostgreSQL bin folder, e.g. /usr/lib/postgresql/16/bin}
W=${2:-$HOME/smoke-20261221}
O=https://github.com/YehorBabenko88
GRID=212afc3741355a60bbe69a8b8f11efc2f07dc55c
MATH=4b488cebc5e899aabb74d33457a446c32c0a4263
TERM=49d56f98688bc067e7a8ccad6d193f170c4ac4a8
UNI=main
mkdir -p "$W" && cd "$W"
for r in unified-system bybit-cluster-grid math Terminan; do [ -d "$r" ] || git clone -q "$O/$r.git"; git -C "$r" fetch -q origin; done
git -C unified-system checkout -q origin/$UNI
git -C bybit-cluster-grid checkout -q $GRID
git -C math checkout -q $MATH
git -C Terminan checkout -q $TERM
python3.13 -m venv bv && bv/bin/pip install -q setuptools wheel
rm -rf wheels && SOURCE_DATE_EPOCH=315532800 bv/bin/pip wheel -q --no-deps --no-build-isolation -w wheels ./math ./Terminan
sha256sum wheels/*.whl   # the run logs these hashes; they depend on the local setuptools version
python3.13 unified-system/scripts/real_machine_smoke.py run --root "$W/run" \
  --grid-src "$W/bybit-cluster-grid" \
  --math-wheel "$W"/wheels/math_sdk-0.1.2-py3-none-any.whl \
  --terminan-wheel "$W"/wheels/unified_terminan-0.1.0-py3-none-any.whl \
  --pg-bin "$PG_BIN" --synthetic --collect-public-data --keep-running 600
echo "Exit code 0 = every stage passed. Logs: $W/run/logs (summary.json). Afterwards:"
echo "python3.13 $W/unified-system/scripts/real_machine_smoke.py uninstall --root $W/run"
