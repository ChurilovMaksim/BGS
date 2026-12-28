#!/bin/bash
set -euo pipefail
cd /workspace/shared/bgs-editor-lean-cycle12/project
export LEAN_PATH="$PWD:$LEAN_PATH"
L=/workspace/shared/bgs-lean-toolchain-4331/lean-4.33.1-linux/bin/lean
for f in Bgs/Mathlib/CueReference Bgs/Mathlib/AbelPoisson Bgs/Mathlib/TwoClock Bgs/Mathlib/TraceMobius Bgs/TraceStatement Bgs/TracePartitionBridge; do
  echo START "$f" "$(date -u +%FT%TZ)"
  set +e
  timeout 220 "$L" -M 3000 -j 1 -o "$f.olean" "$f.lean" >"../$(basename "$f").compile.log" 2>&1
  rc=$?
  set -e
  echo "$f RC=$rc $(date -u +%FT%TZ)"
  tail -15 "../$(basename "$f").compile.log"
  test "$rc" = 0 || exit "$rc"
done
