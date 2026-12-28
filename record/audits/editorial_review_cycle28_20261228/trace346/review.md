# TRACE346 — independent fresh finite multidisc section and one-step tail correction

Exact public source baseline 6ccc2bd194f5b5dacb330150811df50066db1a85, local 70f5fff553e8060860334a31bf4a0f080dff1491, identical tree c84d2b59594547dffeb071337322cea5855aa6cb. Twelve exact source files bound by source-scope-hashes.json. No source changes in the shared checkout; original archive source and logs copied as reference. Scope: one eigenvalue of each finite 280-dimensional vertex-section period product (|c|≤3, K=40, |n|≤16, eta=2, rho=1.2), original ordered twists and sectors only. Not an upper spectral-radius bound, not a trace-dominance or full untruncated product certificate, not an aggregate H7 estimate, not native BGS.

## Correct one-step factorial tail
In computations/verification/h7_scope/code/h7_multidisc_cert.py, helper _fact_tail(z,m) used m..m+40 positive terms as an upper bound for the infinite factorial tail. This is a real directed-enclosure omission, although very small in the final sum. For the exact original nonnegative z values, the first omitted term is t*z/(m+41) where t=z^(m+40)/(m+40)!. All further consecutive ratios ≤z/(m+42)<1. Add first omitted term / (1−z/(m+42)). The exact minimal patch tail_fix.patch, independently tested on an isolated original code copy, leaves all matrix/eigenvalue algorithms unchanged.

Independent Arb640 evaluates each of the 680 tails (640 positive), and separately computes exp(z) minus the first m terms, proving the historical finite sum is strictly deficient for every positive z. The corrected bound strictly contains the independent actual tail. It verifies 231 center/letter nearest branches and no exit from |c|≤3; nearest gap >0.0147186. All comparisons fail closed without Python assertions. Normal/-O outputs agree byte-for-byte, negative control deliberately omitting the positive remainder rejects both.

Corrected one-step upper bounds:
- exit modes <4.473205177369845e−5;
- missing correction to prior finite-sum exit bound <6.557858719497e−17;
- back modes <2.322766365197e−7;
- omitted letters <5.150339373955e−5;
- total <9.646772214976243e−5, strictly below registered rounded 9.65e−5.

The actual patched source tail command also passed exit 0 and returned eps_hi=9.646772214976243e−5; logs/h7_multidisc_tail.json is the separate corrected receipt. The old archived exact receipt is not rewritten. The three finite section spectral enclosures never used this invariant tail as a monodromy estimate, so their scope survives independently.

## Fresh independent matrix proof
Build 231 blocks using exact rational alternating Taylor series for J_n(1.8), additionally compare each with FLINT Arb special function; use direct binomial powers for composition (not original near-zero-dividing recurrence), independent exact phase and Taylor coefficient matrices on all 7 discs. Check nearest-center branch individually in Arb. Assemble actual ordered period factors, finite matrix only, Arb352; scaling by exact powers of two chosen from midpoint magnitudes cannot affect correctness. Full actual product with fresh factors, no archived matrices or eigenpair candidates used.

Find candidate midpoint eigenpair using NumPy (untrusted starting point). Fix pivot coordinate 1, put eigenvalue variable in the omitted vector coordinate's column. For exact product Q inside the actual complex ball, at candidate x0=(v0,mu0) use exact binary64 preconditioner R from midpoint inverse. Residual e0≥||R F(x0)||∞, defect q≥||I−RJ(x0)||∞, and c≥||R||∞ via Arb directed row sums. Map x↦x−RF(x) on complex polydisc radius r. Exact quadratic term −dmu·dv gives self-map when e0+qr+cr²<r and contraction q+2cr<1. Strict defect q<1 also makes R invertible, hence fixed point solves eigen-equation. No floating eigen-solver accuracy or condition estimate assumed. Per-step rate lower and upper are the eigenvalue disc modulus bounds to power 1/period, multiplied by exact power-of-two scaling factor. These are intervals for **one eigenvalue only**.

Independent scalar replay recalculates certified Krawczyk inequalities from directed scalars, exact ordered twists in Z[sqrt2]/d, primitive beta and included level divisibility/norm inequalities. For three original orbit levels it also verifies the standing explicit F3 inclusion arithmetic using the registered mu lower and subtraction constant, and proves lower rate >1.42785 directly by integer-power comparison, without relying on rounded root displays. Exact level7 2:1 calibration against TRACE223 lower/upper and 1:3/0:1 registered rounded upper checks included. Normal/-O positive, deliberately too-small r negative. The original much narrower archived spectral intervals are not replaced by our fresh wider witness intervals; fresh witness lower bounds independently establish the strict obstruction.

## Reproduce
Python3.12 with NumPy, SciPy and python-flint==0.8.0. Run from this directory:
  python verify_sources.py --repo /exact/BGS
  python tail_exact.py
  OPENBLAS_NUM_THREADS=1 python independent_h7.py --out fresh.jsonl
  python redecide_h7.py --journal fresh.jsonl
Use python -O for exact scalar stages, and --negative to fail closed. The raw independent builder uses explicit exception guards and may be run with -O, but only the normal raw full run is claimed. The actual original patched installed source was rerun only for tail, not relied on for the new spectral product. No dense oversized matrices or raw data required; one 280D product per step, one thread.

## Complete fresh result
All 6 finite products completed, including original three long-period witnesses and three level7 calibrations, exit0. Three long periods 57,57,87 respectively; actual Krawczyk independent outward enclosures (rounded further OUT):
- d=3437426497: [1.4587724663, 1.4587724665];
- d=24061985479: [1.5119805974, 1.5119805976];
- d=2735635252619983: [1.4686852947, 1.4686852951].
All exceed 1.42785. These are fresh independent wider one-eigenvalue interval witnesses, not global radius upper bounds. Exact 3 level7 calibration intervals satisfy registered thresholds. Actual per-orbit time 130.28,136.89,222.61s; total raw with calibration/build approximately 530s, complete. All scalar normal/-O redecision outputs byte-identical, both negative controls rejected. Source checker normal/-O exact 12 paths.
