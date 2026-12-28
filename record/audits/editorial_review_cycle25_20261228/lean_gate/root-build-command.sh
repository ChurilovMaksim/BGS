#!/usr/bin/env bash
set -euo pipefail
cd /workspace/shared/bgs-cycle25-root-pair-lean
lean=/workspace/shared/bgs-lean-toolchain-4331/lean-4.33.1-linux/bin/lean
export LEAN_PATH=$PWD
mkdir -p logs
for s in Bgs/FourCutKernelCore.lean Bgs/FourCutKernelPairCert*.lean Bgs/FourCutKernel.lean; do
  name=$(basename "$s" .lean)
  "$lean" -t 0 -M 3500 -j1 -o "${s%.lean}.olean" "$s" > "logs/$name.log" 2>&1 || { cat "logs/$name.log";exit 1; }
  if grep -Eq '^error:|^warning:|sorryAx|_native\.native_decide' "logs/$name.log"; then cat "logs/$name.log";exit 1;fi
  printf '%s RC0\n' "$name"
done
