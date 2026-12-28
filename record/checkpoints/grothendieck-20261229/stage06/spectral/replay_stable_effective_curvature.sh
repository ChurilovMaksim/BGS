#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean="${LEAN_BIN:-../verify-new/tools/lean-4.33.1-linux/bin/lean}"
"$lean" --version
python3 verify_stable_effective_curvature.py >/dev/null
for mode in "-O" "-OO" "env"; do
 set +e
 if [[ "$mode" == env ]]; then out=$(PYTHONOPTIMIZE=1 python3 verify_stable_effective_curvature.py 2>&1); else out=$(python3 "$mode" verify_stable_effective_curvature.py 2>&1); fi
 st=$?; set -e
 if [[ "$st" == 0 || "$out" != *"fail closed: run without -O"* ]]; then echo "failed negative $mode"; exit 1; fi
 printf 'optimizer negative %s: PASS\n' "$mode"
done
if grep -E '(^|[^[:alnum:]_])(sorry|admit|axiom)([^[:alnum:]_]|$)' NativeStableEffectiveCurvatureFinite.lean; then exit 1; fi
tmp=$(mktemp -d)
trap 'rm -f "$tmp/check.lean"; rmdir "$tmp"' EXIT
cat NativeStableEffectiveCurvatureFinite.lean > "$tmp/check.lean"
while read -r name; do printf '#print axioms Bgs.NativeStableEffectiveCurvatureFinite.%s\n' "$name" >> "$tmp/check.lean"; done < <(awk '/^theorem /{print $2}' NativeStableEffectiveCurvatureFinite.lean)
proofout=$("$lean" "$tmp/check.lean")
printf '%s\n' "$proofout"
if [[ "$proofout" == *sorryAx* || "$proofout" == *"warning:"* ]]; then exit 1; fi
printf 'Finite numerical, negative and Lean gates PASS (analytic limits not machine formalized)\n'

