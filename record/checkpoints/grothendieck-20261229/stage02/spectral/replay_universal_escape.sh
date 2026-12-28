#!/bin/sh
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
lean=${LEAN_BIN:-lean}
py=${PYTHON_BIN:-python3}
hash() { sha256sum "$dir/$1" | cut -d' ' -f1; }
test "$(hash verify_universal_escape_heisenberg_countermodel.py)" = a858a1100481a7e675fc3cd3e703d9c5101cee0d8843db06ee32494ee034b190
test "$(hash UniversalEscapeHeisenbergCountermodelFinite.lean)" = 75947a3a1ac983f310f2cdc04988861937b80e8d0b7c116e532b7c4c4830733f
"$py" "$dir/verify_universal_escape_heisenberg_countermodel.py"
for mode in -O -OO; do if "$py" "$mode" "$dir/verify_universal_escape_heisenberg_countermodel.py"; then exit 1; fi; done
if PYTHONOPTIMIZE=1 "$py" "$dir/verify_universal_escape_heisenberg_countermodel.py"; then exit 1; fi
"$lean" --version | grep 'version 4.33.1'
tmp=$(mktemp -d)
trap 'rm -fr "$tmp"' EXIT INT TERM
cp "$dir/UniversalEscapeHeisenbergCountermodelFinite.lean" "$tmp/Kernel.lean"
sed -n 's/^theorem \([[:alnum:]_]*\) .*/#print axioms Bgs.UniversalEscapeHeisenbergCountermodelFinite.\1/p' "$dir/UniversalEscapeHeisenbergCountermodelFinite.lean" >> "$tmp/Kernel.lean"
"$lean" "$tmp/Kernel.lean" > "$tmp/ax.log"
cat "$tmp/ax.log"
! grep -E 'sorryAx|warning:|error:' "$tmp/ax.log" || exit 1
test "$(grep -c "^'Bgs" "$tmp/ax.log")" = 11
echo 'PASS: 11 explicit axiom reports and optimize negatives'
