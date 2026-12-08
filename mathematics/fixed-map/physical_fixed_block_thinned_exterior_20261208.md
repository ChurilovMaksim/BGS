# An exponential signed split at constant matching length

For the fixed-coupling kicked cat in odd dimension, we specify a deterministic subset of the original ordered Weyl-pair expansion of the squared trace. For (1.9N≤m<2N) its positive real signed contribution is at least (exp(c_τ N)). None of these pairs has a near-common forward or backward stretch of length at least (C_τ), with the original near-match threshold; (C_τ) does not depend on dimension. The complement in the full dihedral exterior has opposite leading signed mass. This proof neither changes the operator nor averages it. The deterministic per-block selection described below is part of the positive set, and is not an assertion about the unselected constant-block family. The net signed exterior and the microscopic pair law remain open.

## 1. A fixed-size Weyl block can be selected almost uniformly, without using phases

Write (F_w=W_wM) and $p_w=|\alpha_w|^2$ as in the [exact Weyl ramp](physical_weyl_dihedral_ramp_20261208.md). In a shared (H)-letter block, under the pure equality weight, the labels are independent with law (p). The block word product is a scalar times (W_v M^H), with its modular displacement (v) the sum of the cat-evolved labels. Let (P_H) denote the exact displacement probability on the (N^2) Weyl labels. A symplectic Fourier coefficient $\widehat P_H(w)$ is a product of the one-kick multipliers (s) along (H) bare Weyl clocks (the direction is immaterial here). For the nonzero part the clock maps are bijections, including at composite odd (N).

The [complete Weyl matrix](physical_full_deck_weyl_matrix_20261208.md), Theorem 1(2), gives
```text
pmax ≤ C_τ N^(−1/21),    |s_w| ≤ C_τ(1+d(w))^(−1/21),
sup_(w≠0) |s_w| ≤ q_τ<1.
```
For a fixed integer (H_0>42) the deck lattice count gives $\sum_{w\ne0}|s_w|^{H_0}\le C_\tau$. Hölder at the first (H_0) bijective clocks and the strict gap at the rest give
```text
Σ_(w≠0) |P̂_H(w)| ≤ q_τ^(H−H₀) Σ_(w≠0)|s_w|^H₀.
```
Choose one integer (H≥100000), depending on the fixed coupling, large enough to put this bound below (.01) for large (N). Fourier inversion then gives (P_H(v)≥.99/N^2) on each displacement fibre.

In each fibre put the (H)-words in lexicographic order of centered Weyl indices and retain the longest initial segment of total product probability at most (.9/N^2). The segment is well-defined and cannot exhaust the fibre. Since a single word weighs at most (p_{max}^H), its retained mass (a_v) satisfies (.9/N^2-p_{max}^H≤a_v≤.9/N^2). Set (a_N=sum_v a_v=.9+O(N^2p_{max}^H)). The retained and normalized displacement law (a_v/a_N) differs in $\ell^1$ from uniform by at most (2(.9-a_N)/a_N), by subtracting the common cap before normalizing.

When a retained block is shared, its scalar word phase cancels in $X\otimes\overline X$. Under normalization its adjoint moment is therefore (J+R), $\|R\|=O(N^2p_{\max}^H)$: averaging Weyl conjugations with the uniform law gives exactly (J), unchanged by composition with the bare (M^H). This is only an identity about the coefficient sum over a selected set of words. Each retained word keeps its exact original amplitude.

## 2. Robust hard exclusions at fixed H

Use the [sublogarithmic dihedral construction](physical_robust_logarithmic_switched_20261208.md), Sections 1–3 and 5, with new (k) the largest odd integer at most (m/(4H)). Put (T=m-kH), $D_0=\lfloor .15H\rfloor$, and $L=\lceil .36H\rceil$. Source anchors occur in one triplet and otherwise doublets, with intervening free clocks spread evenly. Keep the oriented source dictionary, the ban on any additional forward or reverse approximate target occurrence, disjoint exact designated forward target occurrences, and the single-cycle relative successor. Impose also the retention rule of §1 on every designated source anchor. This defines the positive Boolean set (E) without overcounting.

For a pure tuple, retention on the (k) named source words multiplies its original coefficient probability by (a_N^k). Conditional on retention, these **words**, though not the letters within each word, are independent. If a distinct source word is held fixed arbitrarily, the near-collision probability upon integrating the other word is at most (epsilon/a_N), where
```text
ε = 4H² 2^L pmax^((L−2D₀−1)/2).
```
The same bound holds for self-badness; both follow by bounding the numerator in the unconditioned word law and dividing by (a_N). This is exactly the uniform frozen-parent input required by the grouped tree proof. The conditional self-good block moment differs from (J) in norm by (e=O(N^2p_{max}^H)+epsilon/a_N).

For completeness, the three relative error controls of the previous tree and wire proof are
```text
kN^6 e = o(1),
(k+2)^4 N^6 sqrt(k ε/a_N) = o(1),
2km·N^18·3^H pmax^((H−2L−D₀)/2) = o(1).
```
Here (H) is fixed, (k=O(N)), and (p_{max}≤C_τN^{-1/21}), so all three follow by the explicit choice (H≥100000). The last expression concerns private target letters, not conditional source letters: after the seeds are frozen, those letters still cost the actual unselected factor $|\alpha_w|$. The relative estimates therefore apply to the retained tuple, with no error multiplied unduly by the number of placements. Constants may depend on the very large fixed (H) and on the fixed coupling.

Every pair in (E) has at least (D_0) mismatches in each full source group at any forward or reverse relative lag. In a long interval of length (h≥40m/k) the same group-cell count gives mismatch fraction greater than (1/88), since (D_0k/m) is asymptotic to (D_0/(4H)). For large (N), (40m/k<200H). This proves the claimed finite forbidden length and places (E) in the literal dihedral (F^c).

## 3. Exact leading count and scope of the cancellation

The leading depolarizing contraction is (N^{1-k}) for each one-cycle order, and all errors are relative to that number times the same base probability (a_N^k). The finite count of target choices and the two-full-cycle order identity consequently give
```text
ν(E) = (1+o(1)) a_N^k m [2(k−1)!/(k+1)]
                     · binom(T+k−1,k−1) N^(1−k),
```
where the error is in complex modulus relative to the positive real leading term. In particular that term is at least ((2m/(k+1))(N/T)[a_N(T/N)]^k). Uniformly for (1.9N≤m<2N) the base is eventually at least (1.28), so the real signed mass is at least (exp(.1N/H)). More precisely along (m/N→σ) set $\kappa=\sigma/(4H)$. The logarithm of the signed mass divided by (N) tends to
```text
κ log(.9) + ∫₀^κ log(3σ/4+x) dx  > 0,
```
by the exact rising product and a Riemann sum. No approximation requiring (k^2/T=o(1)) is made.

The full signed dihedral exterior is $|\operatorname{Tr}U^m|^2-\nu(F)$, of magnitude at most (N^2+O(m)). Hence its true set-theoretic complement to (E) has mass $-\nu(E)+O(N^2)$. The large signed terms therefore cancel at their leading scale, unconditionally. Only (E), not every term of the negative complement, is asserted to avoid the same finite near-matching windows.

## 4. Fixed nonzero couplings and other post-Heisenberg bands

The proof needs only the polynomial full-deck bound, not a sharp (1/N) peak. The analytic input in the [complete Weyl matrix](physical_full_deck_weyl_matrix_20261208.md), §§2–4, holds by the same estimates for each **fixed** (0<|τ|≤10^{-80}): the characteristics are explicitly constructed on (|t|≤10^{-80}), the normalized symbol difference $\Phi_t/t-g$ stays below the same bound, and the two fundamental modes and derivative nondegeneracy are therefore preserved at every such nonzero (t). The fixed-label strict gap uses that same nonconstancy, followed by the uniform polynomial tail in the labels at the chosen coupling. The constants and finite threshold may depend on (τ); the argument does not include zero or cover general larger couplings. For each such (τ) use the ordinary small dihedral threshold from the ramp proof. This extension never sends (τ) to zero with dimension.

For any fixed (0<ε<1), one can instead work throughout (1+ε≤m/N<2) after choosing a smaller fixed ramp threshold. Use source coverage (θ=ε/[4(1+ε)]), so (k) is the largest odd integer at most (θ m/H). Replace the per-fibre retention cap (.9/N^2) by ((1-θ)/N^2), choosing (H) sufficiently large that the uniform fibre discrepancy is below (θ/2). Use a fixed published ramp threshold reduced if necessary to at most (.15θ/8); reducing the threshold preserves its entropy bound and mass. The full-cell estimate stays uniform, with (D_0k/m) approaching (D_0θ/H), and the forbidden length is a fixed constant of order (H/θ). The base in the positive leading term is eventually greater than one, because ((1-θ)^2(1+ε)≥1+ε/2). This yields an exponential split on every such fixed band with constants depending on it. It is not a uniform assertion down to (m/N=1).

The [exact replay](../../computations/verification/fixed_block_thinning_replay.py) checks fibre sums, lexicographic retention, the scalar phase cancellation, and finite Fourier Hölder bounds. It is not an arithmetic simulation of the asymptotic fixed-coupling spectrum or a Lean certificate.
