# Fixed-map continuation review, 29 November 2026

Base: [main after PR #97](https://github.com/ChurilovMaksim/BGS/commit/000c2e241dd377b9d5c6cb802088b06bb49b68f1).
The object is the unchanged odd-\(N\) family with \(\tau=10^{-80}\).
There is no new solution or refutation of BGS-BGS-001 or BGS-TRACE-005.

**Later finite follow-up.** The [u207 certificate](../../../mathematics/fixed-map/pell_u207_spherical_certificate_20261129.md)
now verifies both numerical inputs for that one dimension. The original
review table below describes the state of its own packet.

## Maintained outcomes

| Item | Checked boundary |
|---|---|
| [Periodic multiplier jets](../../../mathematics/fixed-map/periodic_pressure_jet_20261129.md) | Classical family criterion and a geometric corollary of the existing TRACE-113 bound; a specified stronger quantum exponent and a numerical onset are not promoted. |
| [Second-return displacement excision](../../../mathematics/fixed-map/pell_half_displacement_excision_20261129.md) | Exact grouping on the bare torus plus a Gibbs weight bound after conjugacy. The signed leading sum changes by at most the stated error; the quantum remainder and retained sum are distinct. |
| [CUE-band obstruction](../../../mathematics/fixed-map/cue_bands_without_local_limit_20261129.md) | Abstract deterministic simple spectra matching the whole compactly supported, positive-time CUE pair profile. They need not lose mass in the same way as the physical operator. |
| [Spherical transfer](../../../mathematics/fixed-map/pell_two_return_spherical_transfer_20261129.md) | Exact geometric inequality and arithmetic output conditional on the finite Weyl and ordered-product inputs; not a second-return theorem. |
| [Signed deck phase information](../../../mathematics/fixed-map/signed_deck_phase_information_20261129.md) | A phase comparison preserves unsigned masses and quantitative error bounds; exact mixed ratios determine an invariant deck phase up to its scalar and parities. No approximation theorem for the physical action follows. |

## What is not promoted

- **Literal asymptotic pressure constant:** keep the strict bound in [TRACE-113](../../../mathematics/fixed-map/fixed_kick_uniform_trace_bound.md). A positive classical variance does not on its own certify a numerical pressure enclosure at the pin or the sharper quantum remainder.
- **Second logarithmic return:** finite Weyl moments, half-displacement amplitude variance, the bounded-frequency half-fiber Gaussian approximation, and an operator commutator test are different from signed cancellation at the physical frequency. The frequency of the latter grows with \(N\); no central-limit approximation at bounded argument proves the required estimate.
- **CRT and deck reductions:** the same-fiber square subtotal is not the full signed sum. Unit-deck increment bounds and individual two-seam estimates may coexist with a sizeable signed total. The exact Gauss phase and the coherent combination across surviving blocks still matter.
- **Signed carry and pilot representations:** periodic integer/half-integer sectors, the growing CRT modulus, and local endpoint pilots give promising reductions. A factorization conditional on shared pilots is not independence. The audit still needs a single verified public derivation of the physical action, determinant amplitude, and all nonzero aliases at the required uniform precision.
- **Algebraic and finite-spectrum routes:** exact absence of scalar powers is distinct from exclusion of near-perfect returns. Bounds on clock-sector multiplicity and infinite-time return density must not be interpreted as a finite-time estimate at \(2r\) or at \(m\asymp N\).
- **Microscopic zero-frequency route:** resolvent tests, Fejér smoothing, compactness and intensity control are useful reductions; no proof is claimed of the needed near-zero-time control for the literal operator.

## Reproduction

From the repository root:

    python computations/verification/pell_half_displacement_replay.py
    node --max-old-space-size=3072 computations/verification/pell_u207_weyl_replay.cjs

The Python run used exact integers and rational log enclosures; it checked
the 11-carry alphabet, 1,633,664 elementary carries and all lag-kernel
counts for \(r=1,3,5,7\), plus the spherical-transfer inequalities.
The optional Node run took about 40 seconds here, generated 19,108,999
output labels and repeated the integer Bernstein test exactly.
Trigonometric evaluation and moment accumulation in that replay use
binary64; the displayed decimals are midpoints, not independent interval
certificates. Its [stdout](u207_weyl_stdout.txt) is retained. The verifier
does not generate a dense \(u_{207}\)-dimensional matrix.
