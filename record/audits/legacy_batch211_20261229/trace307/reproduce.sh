#!/usr/bin/env bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd); R=$(cd -- "$1" && pwd); W=$(realpath -m "$2"); S=$W/regenerated; O=$W/outputs
[[ ! -e "$W" && "$W/" != "$R/"* && "$W/" != "$D/"* ]] || { echo 'Use a fresh scratch path outside repo and package' >&2; exit 1; }
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1; unset PYTHONOPTIMIZE
(cd "$R" && sha256sum -c "$D/SOURCES.sha256")
mkdir -p "$O"
for n in 6 12 13 14 15; do
 mkdir -p "$S/N$n/code" "$S/N$n/logs"
 case $n in
  6) fs='cert_core';;
  12) fs='a_ops f_adapted';;
  13) fs='c_replay';;
  14) fs='digits c2_mid';;
  15) fs='c3_mid rig';;
 esac
 for f in $fs; do sed "s|/workspace/bgs-lineN|$S|g" "$R/computations/verification/lineN$n/code/$f.py" > "$S/N$n/code/$f.py"; done
done
cp "$R/computations/verification/lineN6/logs/n_cert.json" "$S/N6/logs/"
cp "$R/computations/verification/lineN15/logs/nh_table_rig_2048.json" "$S/N15/logs/"
python "$S/N12/code/f_adapted.py" 0.45 1.0 0.0 > "$O/regeneration.log"
(cd "$S/N12/logs" && printf '%s\n' 'a382df3a0733749d9aee4666226a43b891cb3fcf160feda5e7f13e7e27d54df7  a_ops.npz' '56946112b01b589f7327975a506f9ee0c91ba5f0e27f6d0b940ab5cc3dd55f3a  adapted_norm_t0.0_k0.45.npz' | sha256sum -c -)
A=$R/computations/verification/lineN15/logs/c3_mid.jsonl
if python "$D/digit_original_check.py" --scratch "$S" --archive "$A" > "$O/digits_original.log"; then echo 'Expected relative-error counterexample' >&2; exit 1; fi
python "$D/digit_additive_check.py" --scratch "$S" --archive "$A" > "$O/digits_additive.log"
python -O "$D/digit_additive_check.py" --scratch "$S" --archive "$A" > "$O/digits_additiveO.log"
cmp "$O/digits_additive.log" "$O/digits_additiveO.log"
if python "$D/digit_additive_check.py" --scratch "$S" --archive "$A" --extra 1e-24 > "$O/digits_too_tight_negative.log" 2>&1; then echo 'Expected tighter-budget failure' >&2; exit 1; fi
J=$R/evidence/executions/20261227/legacy_batch98/trace326/full_replay.jsonl
for mode in '' -O; do python $mode "$D/fraction_tolerance_frontier.py" --repo "$R" --fresh-jsonl "$J" --adapted-npz "$S/N12/logs/adapted_norm_t0.0_k0.45.npz" --aops-npz "$S/N12/logs/a_ops.npz" > "$O/tolerance_frontier${mode#-}.json"; done
cmp "$O/tolerance_frontier.json" "$O/tolerance_frontierO.json"
for i in 0 1 2; do python "$D/direct_driver.py" --scratch "$S" --start "$((520*i))" --end "$((520*(i+1)))" --out "$O/direct_part$i.jsonl" > "$O/direct_part$i.log" & p[$i]=$!; done
for i in 0 1 2; do wait "${p[$i]}"; done
python "$D/assemble_direct.py" --repo "$R" --work "$W" --assembled "$O/direct_full.jsonl" --terms "$O/direct_terms.jsonl" > "$O/direct_assembly.json"
python "$S/N13/code/c_replay.py" 830 833 > "$O/arb_relative_failure_rows.log"
python "$D/compare_arb_samples.py" --work "$W" > "$O/arb_sample_compare.json"
python "$D/full_exp_accuracy.py" --scratch "$S" --archive "$A" --digit-log "$O/digits_additive.log" --full > "$O/full_exp_accuracy.json"
if command -v lean >/dev/null; then lean "$D/Trace307FreshSlackFinite.lean" > "$O/fresh_slack_lean.log"; fi
