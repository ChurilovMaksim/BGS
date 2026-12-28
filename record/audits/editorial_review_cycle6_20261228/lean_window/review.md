# Cycle 6: TRACE307 robust vector-window bridge

Baseline 5c0c76d42f563e32f05784f3ae1c9e4cdb0a881f, tree
3403cb003468684789ede4a7957fc35e0f9de41d. Isolated draft with one new module
and root import; no shared changes. Lean/lake/elan absent from PATH and
searched available directories /opt, /usr/local, local cache, shared;
no heavy installs or duplicate builds. All new theorem scripts remain
UNCOMPILED pending exact remote CI.

## Historical exact compiled facts
historical_receipt.json and historical_receipt.py compare existing source
bytes to #602 immutable head and its archived source SHA, plus exact module
build and actual per-name print. 7 module/claim rows, 33 named declarations,
all 33 have matching individual prints. In particular Trace307ScalarStability
(7 named theorem statements), LineN15Arith epsc_bound, kapd_bound, kap_slack,
dint_round; direct dependencies TRACE309 and TRACE311; downstream TRACE335
and TRACE326 named scalar margins. Existing Trace307ScalarStability module
is byte-identical to #602 tested source. These are not full numerical
H2/H4 computations. TRACE309 gas coding, TRACE311 adapted
operator-norm certificate, TRACE335 two-sided full conversion and TRACE326
all-chain cap need separately audited mathematical/numerical premises.
LineN12.n_types counts 1550 (=1350 coded pairs +200 excluded short rows),
consistent with 1560 actual original rows after adding 10 singles.
Root's existing #602 receipt applies to old files only, not the new module.

Direct dependencies of TRACE307 are TRACE309 (gas coding) and TRACE311
(adapted norm). Direct consumer IDs are recorded exactly in the JSON:
299,301,302,318,321,322,325,326,331,335. Historical archival status note
legacy_batch102 separates fresh invariant exact core upper and
old coordinate conditional upper. TRACE326/335 rely on fresh regenerated
operator/coordinates, not unavailable old H2 witness data; TRACE302/322
follow stronger independent H4 result; TRACE318 arithmetic with assumed
cap; conditional 299/325 remain conditional, 301 open. No new downstream
contradiction detected. No fabricated historical arrays or inferred scope.

## Substantive missing proof constituents addressed
Source: record/audits/legacy_batch99_20261227/trace307-robust.md Section 2.

Existing quotient_error assumes scalar numerator, denominator and fresh
quotient magnitude bounds. The new module derives them from the actual
abstract continuous-linear vector/dual-row data, not a disconnected
numerical inequality. In finite complex Euclidean vector space, the
continuous-linear functional corresponds to the old/fresh dual row.
It does NOT identify the row with the column's adjoint.

1. window_numerator_error:
   P:E→L[ℂ]E, wf,wo:E→L[ℂ]ℂ, vf,vo∈E. Aligned witness errors
   ‖vo-vf‖≤a, ‖wo-wf‖≤b; ‖P vf‖≤F, ‖wf(P v)‖≤B‖v‖,
   ‖P v‖≤G‖v‖. Exact algebra gives
     wo(Pvo)-wf(Pvf) = (wo-wf)(Pvf)+wf(P(vo-vf))+(wo-wf)(P(vo-vf)).
   Triangle and operator norms bound it by bF+aB+abG. The mixed term
   is retained (dropping it is unjustified).
2. window_overlap_error:
   With ‖vo‖=‖wf‖=1, decompose
     wo(vo)-wf(vf)=(wo-wf)(vo)+wf(vo-vf).
   This gives a+b, not a guessed denominator slack.
3. window_quotient_error:
   Apply actual existing Bgs.Trace307ScalarStability.quotient_error
   to the just-established bounds. Additional assumptions: fresh
   denominator nonzero, old overlap ≥ L > 0, fresh quotient norm≤C.
   Result (bF+aB+abG+C(a+b))/L. This matches robust §2 formula with
   L=.153, C=|c|+R from fresh certified disk.
4. normalization_power_error and normalization_quotient_error:
   For any complex q with ‖q−1‖≤e, e≥0, inductively bound
   ‖q^n−1‖≤(1+e)^n−1. Proof uses q^(n+1)−1=q(q^n−1)+(q−1),
   norm bound ‖q‖≤1+e, not the inapplicable assumption |q|≤1.
   Multiplying by quotient r gives the actual normalization-change
   modulus correction used in §2 after ordered product scaling
   P(s_old)=(s_new/s_old)^n P(s_new) is supplied.

Unclosed: projector-based normalization and independent phase alignment
of old/fresh directions, actual window operator norm/input certificates,
whole historical old witness identity, exact ordered-chain scaling
identification, numerical summation and tails. New lemmas do not
upgrade historical raw replay PARTIAL to PASS or prove full H2/H4.

## Independent sanity replay
replay_window_bounds.py uses exact rational arithmetic: 4158 valid
real-rational vector cases with two-dimensional unit Pythagorean directions
and independently chosen dual rows; l1 bounds dominate stated Euclidean
norm bounds. 6655 complex Gaussian-rational normalization powers through
n=54 with l1 upper of norm q−1. Both normal and optimized mode passed;
checks use explicit error rather than assertions removed by -O.
These tests are adversarial finite sanity checks, not formal theorem
proofs or empirical replays of actual historical vectors.

Potential compilation adjustments only concern tactic/API details on
continuous linear maps; theorem statements and explicit hypotheses must
not be weakened to achieve CI. Do not add native_decide or sorry.
