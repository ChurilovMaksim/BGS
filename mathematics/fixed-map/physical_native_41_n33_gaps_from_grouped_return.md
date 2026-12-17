# Stronger finite small-gap and two-point witnesses from the grouped first return

**Claim ID:** `BGS-TRACE-833`.

For the original fixed-strength zero-character map at literal `N=41^33`, let `T=5N/41` and let `q_j=conj(ω)^j tr_N(U^{jT})`. The [grouped first-return bound](physical_native_41_n33_grouped_first_return.md) gives `Re q_1>.96415`. These statements are at this one dimension; no infinite subsequence or original full form-factor limit is claimed.

## Consecutive gaps and bounded local tests

In unfolded units (mean spacing 1), let `G_N(R)` be the fraction of labelled consecutive gaps strictly shorter than `R`. Multiplicity and cyclic closure have the same convention as [TRACE-830](physical_native_41_n33_sharp_cartan_small_gaps.md). The actual fractions have the following strict lower bounds:

| Radius R | Actual fraction > | Finite CUE expectation < | Bounded local expectation gap > |
| --- | ---: | ---: | ---: |
| 1/6 | 0.07254 | 0.00500 | 0.0112566 |
| 0.25 | 0.2884 | 0.01632 | 0.06802 |
| 0.5 | 0.54879 | 0.11317 | 0.21781 |
| 0.7 | 0.63018 | 0.26130 | 1/6 | 0.07254 | 0.00500 | 0.0112566 |
| 0.258216 |

The last column compares the bounded binary gap indicator from TRACE-830 to the finite CUE expectation and also to the Sine₂ expectation. It does not assert that a random CUE realization cannot exhibit a deviation. In particular **more than half of the actual consecutive gaps at this dimension are less than half the mean spacing**.

For the proof use the unfolded Cartan cells of width `D=N/T=41/5`. Remove labels whose forward gap is shorter than `R`; the remaining points have spacing at least `R` in each cell. With `h=2π R/D`, the packing cost in a cell with `m` remaining points is bounded below by the centred arithmetic progression value `F_R(m)=m−sin(mh/2)/sin(h/2)` for `0≤m≤floor(D/R)`. At the last feasible count the lower bound is the count itself, as established in TRACE-830. The increasing integer-supporting secant through `(j,F_R(j)),(j+1,F_R(j+1))` therefore bounds every cell. Sum over the full spectrum to get `1−Re q_1≥ℓ_j(D(1−G_N(R)))/D`. For the four radii choose `j=7,5,3,3`. If the corresponding proposed lower gap bound in the table were false, the exact guarded secant bounds on `1−Re q_1` would respectively exceed .03585011, .03585012, .03585099, .03585273, contradicting .03585. Rounded decimal displays are not used in the guards.

Use the same finite CUE and Sine₂ intensity upper bound `1−(sin(πx)/(πx))²` as TRACE-830. The rational Taylor lower bound on `sin(πx)/(πx)` for these radii supplies the stated integral caps. The binary observable's expectation under a common uniform circular origin is `R(1−G_N(R))` and its reference expectation is at least `R(1−I_R)`, where `I_R` is the intensity cap. This proves the final column without any unbounded local statistic.

## Conditional whole-band sign from the twelfth return

The stronger first return also lowers a phase-free sufficient threshold for the complete canonical form factor. If an independent full actual calculation yields **`|q_12|≥.396`**, then `V_N≥119273089761/44546500000>8/3`. No value for `q_12` is asserted here.

Choose a powered eigenphase θ of `conj(ω) U^T` with uniform label, and let `φ=arg q_12`. The pointwise inequality
`(1−cos θ)(1−cos(12θ−φ))≥0`
implies `|q_11|+|q_13|≥2(.96415+.396−1)` under the premise. With `w_11=3600/1681, w_12=19600/1681, w_13=11664/1681`, weighted Cauchy gives
`V_N≥w_12(.396)^2+4(.96415+.396−1)^2/(1/w_11+1/w_13)`.
Only nonnegative squares are discarded. This is an alternative to [TRACE-831](physical_native_41_n33_two_return_canonical_sign_certificate.md), which used the full 13th return with a different threshold.

The [exact replay](../../computations/verification/replay_native_n33_gap_packing_and_q12_from_q1_96415.cjs) evaluates rational secants, all intensity caps and the weighted inequality. It does not evaluate eigenvalues, compute the twelfth return or prove a weak Sine₂ statement.
