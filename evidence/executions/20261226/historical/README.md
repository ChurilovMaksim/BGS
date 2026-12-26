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

## Supplemental replay

- replays.tsv lists 752 distinct top-level Python entry points with
  verifier links from proved, pending or conditional rows. The final
  associations cover 696 IDs. The selection used a conservative text
  filter on imports, file operations and argument handling for a batch
  of 750, then the two newly registered historical bridge and cyclotomic
  programs. Each command was `python -B PROGRAM` from the repository root,
  with assertions on, no stdin, a 420-second timeout and merged stderr
  and stdout. Four workers ran the batch with one BLAS/OpenMP thread each.
  Every source and output digest was checked against the local run.
  Ten programs emitted no bytes. Status zero records process completion.
  It cannot certify coverage or equivalence to the claim. Output digests
  identify this execution and may depend on elapsed time and environment.
- In formalization run `lake build Bgs.HistoricalQuartic Bgs.HistoricalWitnessBounds Bgs.CriticalHardBoxColor`.
  Individual builds completed with 971, 1867 and 893 jobs respectively.
  The seventeen reports in supplement.log include ten new lemmas and
  seven declarations in the color module, two converted from native
  decision to kernel reduction. Only propext, Classical.choice and
  Quot.sound occur. The analytic hypotheses are described in the review.
- `python -B computations/verification/replay_quartic_coefficients.py`
  gives quartic.log. Each row gives order, number of tuples and the exact
  integral. The program compares polynomials before integration for
  all 929 tuples grouped by order. Neither computation derives the
  actual channel polynomials from the graphs.

### Pell matrices

Set P to computations/verification/bgs_f_november/research and H to this
evidence directory. In a separate temporary directory T copy P including
data. Run `python -B T/coefficients.py` and compare bounds.json, digits.json
and error_budget.json with P/data. All three were identical. Run
`python -B computations/verification/replay_h209_margins.py T/data`
for pell-margins.json. The file pins all four regenerated matrix hashes
and archived diagonal hashes. It uses exact rational inequalities on the
recorded center. It does not itself run the powering loop.

The guarded build uses the same sparse multiplication, product tree,
dyadic rounding and threshold as the original engine. From the root run

```sh
patch -s -o - "$P/trace.cpp" < "$H/power-guard.patch" > "$T/guarded.cpp"
g++ -O3 -std=c++17 "$T/guarded.cpp" -o "$T/guarded"
for sector in 00 01 10 11; do
    "$T/guarded" "$T/data/H$sector.txt" > "$T/new$sector.txt" || exit 1
    cmp "$T/new$sector.txt" "$P/data/diag$sector.txt" || exit 1
done
```

Leave assertions enabled. The precheck requires each input component
to have magnitude at most 2Q. Each squared-norm update starts at most
4Q² and adds at most 8Q², so it fits in signed 128 bits. The completed
row and column squared norms are at most 4Q². There are no duplicate
coordinates in the matrices, by the reverse input check and by construction
after each multiplication. Cauchy–Schwarz bounds the sum of magnitudes
of the products in each dot product by 4Q². This covers partial sums and
rounding, since 4Q²+Q/2 is below 2^127. The guards give a separate
integer overflow check without changing the multiply loop.

power.log records the ten matrix products in each sector with the number
of Gaussian integer product terms. All four outputs matched byte for
byte. The unmodified engine with -ftrapv also matched sector 00. The
complete four-sector result here uses the guarded build. The original
default November run above is a distinct, narrower check.

For early.log run `python -B computations/verification/replay_early_marked_pell.py`.
This certifies exact period checks and rational estimates for TRACE-1066
at five dimensions. For the other three rows it recomputes consequences
of the given trace and angle inputs at the first three dimensions.

## Late modules and build boundaries

late.tsv fixes the 30 existing modules linked from TRACE-1469 through
TRACE-1525 before adding the TRACE-1471 supplement. For the twelve
rows marked lake, the named module targets built individually or as
part of a multi-target Lake invocation. CriticalHardBoxColor uses the
subsequent build with kernel reduction. For the eighteen batch rows the
proof bodies were checked together using Lean 4.33.1. This checks
elaboration and kernel acceptance under the union of imports. It does
not certify the sufficiency of each file's individual import list.

To reproduce the batch, take the batch rows in table order, mapping
module dots to slashes under formalization and appending .lean. Collect
the lines beginning with "import " from those files, deduplicate and
sort them. After these lines put each file's remaining lines inside
its own anonymous section, preserving their order, including empty
lines, using LF and a single empty line between sections. End with
one LF after the last end. The generated source had SHA-256
d3be8438698c2eeac32f170f398c99f7df96d668056f02d4b2ea57ac69db90b9.
Run lake build Bgs.AnalyticLabelPartition Bgs.Mathlib.FlatPerturb
first, then lake env lean -j2 on the generated source. The run used
the corresponding local package paths. No new import was added to
the repository's individual source files for this check.

late-axioms.log normalizes the 147 existing printed axiom reports.
One theorem uses no axioms, the others use only subsets of propext,
Classical.choice and Quot.sound. LineL3Quadrature built but does not
print reports. The reports refer only to the listed declarations.

The sixteen registry, rendering, repository and manuscript checks
in gates.tsv returned zero. Tectonic built BGS_unified.tex in a
temporary output directory (2053 pages), with typesetting warnings.
This is source validation. The published PDF snapshot was not replaced.
