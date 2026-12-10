# Fixed-coupling Pell Abel calculations

These checks accompany the [first-variation proof](../../../../mathematics/fixed-map/pinned_abel_note.md) and [second-order proof](../../../../mathematics/fixed-map/pinned_abel_second_order.md).

From the repository root, reproduce the checked two-sided loss intervals by running:

```sh
python3 computations/verification/pinned_abel_20261210/pinned_abel_loss_enclosure.py > /tmp/pinned-abel-loss.jsonl
diff -u evidence/executions/20261210/pinned-abel-pell/loss.jsonl /tmp/pinned-abel-loss.jsonl
python3 computations/verification/pinned_abel_20261210/pinned_abel_hessian_replay.py
```

The loss enclosure uses rational arithmetic and explicitly bounds the derivative terms and the Taylor remainder; the independent small-matrix Hessian comparison is numerical. With Lean 4.33.1, the [arithmetic module](../../../../formalization/Bgs/PinnedAbelPellWindow.lean) checks a coarser sufficient 28-index window by kernel reduction. It does not formalize the analytic bounds or the stronger rational enclosure. The fixed-coupling window is finite, and the separate weak-coupling asymptotic is not a fixed-coupling conclusion.

The separate [varying-coupling crossover](../../../../mathematics/fixed-map/pinned_abel_crossover.md) is supported by two floating diagnostics, run with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

```sh
python3 computations/verification/pinned_abel_20261210/pinned_abel_crossover_replay.py
python3 computations/verification/pinned_abel_20261210/abel_resolvent_comparison.py
```

In the first replay, `crossover.jsonl` records full, clock-only, and off-clock Abel observables at nine combinations of dimension and scaled coupling. These use a varying coupling and should not be confused with the fixed-coupling exact loss ledger. Repeated floating results may differ with linear algebra libraries; exact proof of the crossover is separate. The second replay compares adjoint resolvents with eigenphase Poisson sums and checks the multiplicative stability bound, including scalar and near-clustered spectra.
