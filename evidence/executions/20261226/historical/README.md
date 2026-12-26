# Historical checks, 26 December 2026

Initial checkout c608951d77b3bfdc82133adc748bc0b515b8d03f.
In formalization run `lake build Bgs.HistoricalProofKernels`.
Lean 4.33.1, with local path overrides to unpacked dependencies at the
manifest revisions, completed the module build (1851 jobs). proofs.log
records the fifteen printed axiom reports. No aggregate build is asserted.
For FM-011 the formal part is the weight of the centered row. For RES-015
it is the dominant exponent inequality and the reduced product estimate.
For RES-021 it is growth from the trace recurrence. The surrounding
analytic arguments appear in the respective proofs.

## Reproduction from the repository root

Use Python 3.12.16 with the project scientific dependencies, assertions
enabled, one OpenBLAS and one OpenMP thread. Use a fresh temporary
directory T outside the checkout for generated outputs.

- Run `python -B computations/verification/historical_coverage.py` against
  the initial claims.json for before.tsv. Reachability includes contextual
  citations and does not imply a proof depends on an unproved assertion.
- Run `python -B computations/verification/replay_historical_bridges.py`
  for bridges.log. Tests use the integral group ring before specialization,
  labelled repetitions on half-unit grids, exact matrix powers and finite
  overlap graphs. These do not imply convergence of actual spectra.
- Run `python -B computations/verification/bgs_20260921_regression.py`
  for sept.json and `python -B computations/verification/wiener_resonance_audit.py`
  for wiener.json. These check finite consequences only.
- Compile `computations/cpp/cayley_direct_energy_verifier.cpp` with
  `g++ -O2 -std=c++17` and run without arguments for cayley.log.
  The reviewed [Theorem 2](https://arxiv.org/pdf/1504.01354v2) PDF had SHA-256
  `100a1c37bf9793219fae5a425b0ca515e88d4d95d9277243c8d71b5c4d7a36fb`.
- Compile `computations/cpp/resonance_complex_replay.cpp` with
  `g++ -O2 -std=c++17` and Boost 1.83 headers to T/res.
  Copy [the original input](../../20261006/corpus-revision/final/checks/certificates-mpuvq_28/resonance_nondegeneracy_radius8.json)
  to T under the same name. Run
  `python -B computations/verification/check_resonance_certificate.py T/resonance_nondegeneracy_radius8.json --cpp T/res --output T/res.json`.
  The emitted proof stays outside the checkout. The receipt pins the proof,
  certificate and exact equations.
- october.json stores each program, source digest, output digest and
  parsed result. Copy its enclosing archived packet directory, change
  into the copy and run `python -B NAME.py ABSOLUTE_OUTPUT.json` with
  a fresh external output per program. All 15 returned a passing status.
  This selection includes floating-point and exact tests. It leaves the
  adverse historical aggregate intact.
- Run `python -B computations/verification/bgs_f_november/verify_all.py`
  for november.log. The default 35 checks passed after validation of
  147 file digests. The expensive separate full matrix powering for h209
  was outside this run. Times and floating-point residuals depend on the platform.
- Run `python -B computations/verification/replay_line_d_cyclotomic.py`
  for lined.log. The finite-field map is used only in the direction
  unequal images imply unequal elements. Equal sums have a separate
  antipodal pairing proof. The code checks reduced polynomials and
  multiplicities for all units modulo the exponent, m from 3 to 7.

For TRACE-147 compile the adjacent C++ engine in
`computations/verification/lineC/independent_replay` using
`g++ -O3 -std=c++17 -pthread -o engine engine.cpp`. Run
`python -B replay_inrepo.py` and `python -B historical_replay.py`
for linec.log and characters.log. The former compares fresh and archived
raw tables. The latter checks signed coefficient maps using the archived
tables and independently calls the field engine through 257 for m=3 to 8.
A mismatch in the latter finite scan must belong to the exact expected
exception set. The m=11 and m=12 cutoff is through exponent -5/2.

Run the inventory again for after.tsv. [Decisions and limits](../../../../record/audits/historical_20261226.md)
apply to the dated rows only.
