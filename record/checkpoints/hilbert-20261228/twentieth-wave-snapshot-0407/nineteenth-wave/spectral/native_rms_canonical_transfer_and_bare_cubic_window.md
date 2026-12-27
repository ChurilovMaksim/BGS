# General deterministic RMS-to-canonical transfer under a p>4 local count moment, and a larger actual bare vanishing-coupling window

**Theorem.** For any matched pair of N-point spectra on the circle, allowing all multiplicities, write the first spectrum angles θ_i and the second θ_i+Δ_i, with any real lifts of matched displacements, and
\[
 e=N\left(N^{-1}\sum_i\Delta_i^2\right)^{1/2}.
\]
Partition the angular circle into N equal half-open bins (one unfolded unit), and let s_j be the original counts, j∈Z/N. Suppose that for some fixed p>4,
\[
                          \sum_{j=0}^{N-1}s_j^p\le C_p N.     \tag{1}
\]
For the actual canonical clock weight w (or any fixed bounded compactly supported weight with w and xw having distributional second derivatives of finite total variation), let V_N(θ)=N^-2∑_m w(m/N)|∑_i e^{imθ_i}|². Then the following deterministic estimate, without a maximum displacement or perturbed crowding assumption, holds:
\[
 \boxed{\quad |V_N(\theta+\Delta)-V_N(\theta)|
      \le C_{p,w}\left[e+e^{\gamma_p}+e^{2\gamma_p}\right],
       \qquad \gamma_p=\frac{p-2}{p-1}.\quad}                  \tag{2}
\]
Thus RMS angular displacement o(1/N) alone transfers the canonical squared trace value when the original spectrum obeys (1). This is a general finite matched-spectrum result, unlike the usual weak common-origin transfer; its assumption is a higher local count bound, not known for the literal fixed-coupling native spectrum.

**Actual application:** the exact bare N=41^n comb satisfies (1) for every fixed p. The independently reviewed arithmetic long-averaging and simultaneous matched RMS bound in native_bare_super_planck_canonical_stability.md §§1–2 then yields
\[
 \boxed{\quad \sup_{|t|\le a_N/N^2}
       |V_N(e^{iNtA_N}M_N)-V_N(M_N)|\to0
                  \qquad(a_N=o(N^{1/3})).\quad}              \tag{3}
\]
In particular the actual bare non-CUE limit persists uniformly for |t|=o(N^-5/3), a polynomial super-Planck kick-phase regime. The broader fixed literal τ=10^-80 remains outside this vanishing-coupling window, asymptotically. This proof sharpens only the good/bad matching argument of the preceding independently reviewed theorem and does not change that archived source.

## 1. Exact kernel bounds and good-good pairs

Define F_N(φ)=∑_m w(m/N)e^{imφ}; its real or complex weighted pair score is V_N=N^-2∑_{i,j}F_N(θ_i−θ_j). Twice summation by parts for the sampled compact weight w and the weight xw (triangle convolution of their distributional second derivatives), combined with trivial absolute bounds, yields
\[
 |F_N(\phi)|\le \frac{C_w N}{1+(N\operatorname{dist}(\phi,2\pi\mathbb Z))^2},
 \quad
 |F_N'(\phi)|\le \frac{C_w N^2}{1+(N\operatorname{dist}(\phi,2\pi\mathbb Z))^2}.
                                                               \tag{4}
\]
Any two points with bin labels j,k have N times circular distance at least 2π(d_N(j,k)−1)_+, where d_N is the centered circular counting distance. Consequently there is a positive symmetric kernel K on Z/N, with counting ℓ¹ norm bounded independently of N, such that |F_N|≤CN K(j−k) for any such positions. For example take a fixed constant times [1+(d_N(j,k)−1)_+²]^-1. When both points move by at most 1/N radians, at every intermediate pair angle the distance can decrease by at most 2/N; the derivative bound admits an envelope CN² K'(j−k) with again uniformly summable K' (increase the fixed offset in the denominator). These elementary kernels do not require the eigenangle be centered in the bin.

Call an index good if N|Δ_i|≤1, bad otherwise. Along the straight angular interpolation for good-good pairs, (4) shows that the normalized pair change is bounded by C(|Δ_i|+|Δ_j|)K'(j_i−j_j). Let y=K'*s, and note (1) and finite-count Hölder imply ∑s_j³≤C'_p N, and ∥s∥₂≤C''_p√N. Summing and applying Cauchy--Schwarz over i and Hölder ℓ³ / ℓ^{3/2} over source bins gives
\[
 \sum_{i,j\ \mathrm{good}} (|\Delta_i|+|\Delta_j|)K'(j_i-j_j)
 \le 2\sqrt N(e/N)\left(\sum_j s_j y_j^2\right)^{1/2}
 \le C_{p,w} e ,
\]
since \(\sum_j s_j y_j^2\le\|s\|_3\|K'*s\|_3^2\le C N\) by counting Young (triangle inequality for translated copies of s). Good-good controls the exact kernel difference, not changes of bin occupancy which may happen even for tiny shifts across a bin seam.

## 2. Dyadic transport of rare bad indices

Let ε_i=NΔ_i. Split bad indices into dyadic groups q≤|ε_i|<2q, q=2^k, k=0,1,…. The boundary |ε_i|=1 can be assigned either way without affecting any estimate. Write b^{(q)}_j for the number of these indices arriving in target bin j. Each arrived index originated within at most Cq source bin steps of that target, because its circular angle changes by at most 2q/N, regardless of multiple wraps of the chosen real lift. Thus pointwise
\[
 b^{(q)}\le\mathbf1_{\{d_N(j,0)\le Cq\}}*s,quad
 \|b^{(q)}\|_p\le C q\|s\|_p\le C_p q N^{1/p},\quad
 \|b^{(q)}\|_1\le Ne^2/q^2.                                 \tag{5}
\]
The modular window length is at most C'q even for q≥N (when it saturates); no assumption of a uniform bound on the shifts is used. Interpolating counting ℓ² between ℓ¹ and ℓ^p gives
\[
 \begin{split}
 \|b^{(q)}\|_2^2
  &\le \|b^{(q)}\|_1^{(p-2)/(p-1)}\|b^{(q)}\|_p^{p/(p-1)}\\
  &\le C_p N e^{2(p-2)/(p-1)}q^{-(p-4)/(p-1)} .
 \end{split}                                                    \tag{6}
\]
This interpolation is the ordinary Hölder inequality on the finite nonnegative count array (write b_j² as a product of the appropriate powers of b_j and b_j^p). Its q exponent is strictly negative precisely for p>4. The triangle inequality and convergence of the geometrically decreasing dyadic sum therefore give total bad destination occupancy b' with
\[
                    \|b'\|_2\le C_p\sqrt N e^{\gamma_p}.    \tag{7}
\]
This is a deterministic occupancy bound on arbitrary arrived bad clusters; counting only the bad indices without their arrival concentrations would not suffice. The original bad occupancy b obeys the same bound directly by ||b||_1≤Ne² and b≤s. Original and arrived good occupancy g,g' have ℓ² norms ≤C√N, because g≤s and g'≤indicator of a fixed-radius bin window convolved with s (good moves ≤1/N).

For any two bins and any angle choices therein the derivative-free summable K envelope in (4) bounds absolute pair score. Thus for occupancy vectors b,g the absolute normalized total pair contribution is at most
\[
 C_wN^{-1}\langle b,K*g\rangle\le C_wN^{-1}\|b\|_2\|g\|_2.
                                                               \tag{8}
\]
Apply (8) to both original and arrived bad-good (including both orientations) and bad-bad pairs, taking the sum of their absolute scores to bound their changes. Equations (7),(8) give O(e^γ_p) and O(e^{2γ_p}), respectively. Combined with good-good this proves (2). All operations allow arbitrary exact multiplicities and arbitrary association of matched labels; no postperturbation occupancy assumption and no probability or microscopic phase randomness is used.

## 3. Application to the true native bare comb and exact one-parameter family

At N=41^n the true bare M_N spectrum is an overall shift of T=5N/41 equally spaced phases with multiplicity list r_l: eight cyclic dilation orbits at each depth T_s=5·41^{s−1}, plus one fixed position, by TRACE1458 exact bare split arithmetic. A grid phase first appearing at depth s has r_l=8(n−s+1)+1_{l=0}. Distinct bare gridpoints are separated by angular distance 2π/T>2π/N, so each unit unfolded bin contains at most one bare gridpoint. The count p moment is therefore ∑r_l^p, bounded by
\(CT\sum_{j≥1}(8j+1)^p41^{-(j-1)}\le C_p N\)
for every fixed finite p. This uses the actual arithmetic depth multiplicity, not a bounded worst multiplicity.

For U_N(t)=exp(iNtA_N)M_N with physical parameter t, set u=N²|t| and δ=Nt. The preceding independently reviewed native arithmetic bare stability theorem establishes its exact long-orbit finite averaging and Hermitian coboundary A=A_H+B_H−AdM B_H for every 1≤H≤5N/41, using primitive support orbit lengths T. It gives simultaneous matched displacement RMS
\[
 \sigma\le C(|\delta|/\sqrt H+\delta^2\sqrt H).
\]
This is its equation (6), from the Hilbert--Schmidt commutator comparison and finite-dimensional eigenangle velocity matching including all bare degeneracies. Select H=floor(cN/(1+u)) with fixed 0<c<5/41 for u=o(N). Then \(e=N\sigma\le C u\sqrt{1+u}/\sqrt N\). For u=o(N^{1/3}) this tends to zero uniformly. Apply (2), for example with p=5, γ=3/4, to obtain (3). The bare limiting canonical constant is the explicit finite positive series in that theorem (10), strictly greater than 8/3 already from the scalar revival at clock 60N/41. Thus the original exact physical one-parameter family retains a true non-CUE canonical limit throughout this polynomial super-Planck **vanishing** parameter regime. No claim is made for τ fixed.

Conditional relevance to the fixed literal problem: the earlier actual generator-phase RMS weak-law rigidity (TRACE1953) would additionally transfer canonical V by (2) if a uniform p>4 original microscopic-bin count moment were proved; such a bound is not established by that rigidity or by pair tightness alone. This is a precise new deterministic stability bridge, not an evaluation of the literal scalar. All full BGS claims remain open.

Dependencies: exact arithmetic long-orbit bare stability source d7f42b4dd4f9f6e2120bccd9fdf4a6a0eb51df83a9831722c717302d75e8c1a3 §§1–2 and bare series (10), TRACE1458, TRACE1953; elementary finite Hölder, Young, dyadic counts and scalar second differences. Finite tests/Lean kernels concerned with counting and interpolation arithmetic only, separate from the maintained native averaging and matching inputs.
