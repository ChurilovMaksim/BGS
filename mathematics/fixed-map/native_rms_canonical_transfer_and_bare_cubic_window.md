# Sharp cubic count-moment threshold for deterministic RMS canonical spectral transfer, and a larger actual bare vanishing-coupling window

**Registry:** BGS-TRACE-1977. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Theorem (general deterministic transport, sharp exponent).** For any matched pair of N-point spectra on the circle, allowing all multiplicities, write the first spectrum angles θ_i and the second θ_i+Δ_i, with any real lifts of matched displacements, and
\[
 e=N\left(N^{-1}\sum_i\Delta_i^2\right)^{1/2}.
\]
Partition the angular circle into N equal half-open bins (one unfolded unit), and let s_j be the original counts, j∈Z/N. Suppose the **cubic** count moment is bounded:
\[
                          \sum_{j=0}^{N-1}s_j^3\le C_3 N.     \tag{1}
\]
For the actual canonical clock weight w (or any fixed continuous weight compactly supported in (0,∞), sampled pointwise in its continuous representative, with w and xw having distributional second derivatives of finite total variation), let V_N(θ)=N^-2∑_m w(m/N)|∑_i e^{imθ_i}|². Then the following deterministic estimate, without a maximum displacement or perturbed crowding assumption, holds:
\[
 \boxed{\quad |V_N(\theta+\Delta)-V_N(\theta)|
                 \le C_{C_3,w}(\sqrt e+e).\quad}             \tag{2}
\]
Thus RMS angular displacement o(1/N) alone transfers the canonical squared trace value when the original spectrum obeys (1). The exponent 3 is **sharp as a source local count-moment assumption**: for every fixed 1≤p<3 there are matched spectra with ∑s_j^p=O(N) and e→0, yet actual canonical limits 0 and 8/3 for the literal w. The counterexamples can have simple spectra. This is a general finite matched-spectrum theorem, unlike merely weak point-process transfer; its assumption (1) is not established for the literal fixed-coupling native spectrum.

**Actual application:** the exact bare N=41^n comb satisfies (1). The independently reviewed arithmetic long-averaging and simultaneous matched RMS bound in [native bare super planck canonical stability](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_bare_super_planck_canonical_stability.md) §§1–2 then yields
\[
 \boxed{\quad \sup_{|t|\le a_N/N^2}
       |V_N(e^{iNtA_N}M_N)-V_N(M_N)|\to0
                  \qquad(a_N=o(N^{1/3})).\quad}              \tag{3}
\]
In particular the actual bare non-CUE limit persists uniformly for |t|=o(N^-5/3), a polynomial super-Planck kick-phase regime. The broader fixed literal τ=10^-80 remains outside this vanishing-coupling window, asymptotically. This proof sharpens only the good/bad matching argument of the preceding independently reviewed theorem and does not change that archived source.

## 1. Exact kernel bounds and good-good pairs

Here and below, samples of each weight are taken from its continuous representative. For $g=w$ or $g(x)=xw(x)$, write $\mu_g=D^2g$ for its finite distributional second-derivative measure and $h=N^{-1}$. For the continuous representative,
\[
g((m+1)h)-2g(mh)+g((m-1)h)
=\int_{\mathbb R}(h-|mh-t|)_+\,d\mu_g(t).
\]
Since $\sum_{m\in\mathbb Z}(h-|mh-t|)_+=h$ pointwise, the sum of the absolute sampled second differences is at most $h\|\mu_g\|_{\rm TV}$. This justifies the summation by parts; distributional regularity alone does not constrain arbitrary changes of point values on the sampling grid.

Define F_N(φ)=∑_m w(m/N)e^{imφ}; its exact weighted pair score is V_N=N^-2∑_{i,j}F_N(θ_i−θ_j). Twice summation by parts for the sampled compact weight w and the weight xw (triangle convolution of their distributional second derivatives), combined with trivial absolute bounds, yields
\[
 |F_N(\phi)|\le \frac{C_w N}{1+(N\operatorname{dist}(\phi,2\pi\mathbb Z))^2},
 \quad
 |F_N'(\phi)|\le \frac{C_w N^2}{1+(N\operatorname{dist}(\phi,2\pi\mathbb Z))^2}.
                                                               \tag{4}
\]
Any two points with bin labels j,k have N times circular distance at least 2π(d_N(j,k)−1)_+, where d_N is the centered circular counting distance. Consequently there is a positive symmetric kernel K on Z/N, with counting ℓ¹ norm bounded independently of N, such that |F_N|≤CN K(j−k) for any such positions. For example take a fixed constant times [1+(d_N(j,k)−1)_+²]^-1. When both points move by at most 1/N radians, at every intermediate pair angle the distance can decrease by at most 2/N; the derivative bound admits an envelope CN² K'(j−k) with again uniformly summable K' (increase the fixed offset in the denominator). These elementary kernels do not require the eigenangle be centered in the bin.

Call an index good if N|Δ_i|≤1, bad otherwise. Along the straight angular interpolation for good-good pairs, (4) shows that the normalized pair change is bounded by C(|Δ_i|+|Δ_j|)K'(j_i−j_j). Let y=K'*s, and note (1) yields ∥s∥₂≤C√N by Hölder. Summing and applying Cauchy--Schwarz over i and Hölder ℓ³ / ℓ^{3/2} over source bins gives
\[
 \sum_{i,j\ \mathrm{good}} (|\Delta_i|+|\Delta_j|)K'(j_i-j_j)
 \le 2\sqrt N(e/N)\left(\sum_j s_j y_j^2\right)^{1/2}
 \le C_{C_3,w} e ,
\]
since \(\sum_j s_j y_j^2\le\|s\|_3\|K'*s\|_3^2\le C N\) by counting Young (triangle inequality for translated copies of s). Good-good controls the exact kernel difference, not changes of bin occupancy which may happen even for tiny shifts across a bin seam.

## 2. Sharp cubic transport occupation estimate

Write ε_i=NΔ_i. Let x_{lj} be the number of bad indices originally in source bin l and arriving in bin j. This is an integral nonnegative transport array with **row** sums at most s_l. For each target bin j define
\[
 b'_j=\sum_l x_{lj},\qquad S_j=\sum_l x_{lj}^3,\qquad
 E_j=\sum_{\substack{i\ \mathrm{bad}\\i\ \mathrm{arrives\ in}\ j}}\epsilon_i^2
                      \quad\text{so } E_j\ge b'_j .        \tag{5}
\]
The last inequality is the exact definition of bad (|ε_i|>1), including angular units; it is not derived from discrete bin change. Fix any target j with b'_j>0, so S_j,E_j>0. For every real q≥1, split its original source bins l according to d_N(l,j)≤2q or >2q. At most 4q+1≤5q bins lie in the first part, also valid if the circular list saturates for q>N/2. Their incoming mass is ≤(5q)^{2/3}S_j^{1/3} by Hölder. For a point from a far bin its shortest circular angle change is at least (2π/N)(d_N(l,j)−1) > 2π q/N. Its given real lifted displacement has at least that magnitude (multiple wraps only enlarge its absolute value). Consequently its squared ε_i is at least 4π²q². Summing the far mass by its true transport energy gives
\[
              b'_j\le (5q)^{2/3}S_j^{1/3}
                                +E_j/(4\pi^2 q^2).            \tag{6}
\]
Since \(S_j\le(b'_j)^3\le E_j^3\), take \(q=(E_j/S_j^{1/3})^{3/8}\ge1\), obtaining
\[
                       (b'_j)^2\le C\sqrt{S_j E_j}.          \tag{7}
\]
An empty arrival bin has both sides zero. There is no upper cap needed on q: if q exceeds the circular length the far mass is empty, the near count bound still valid. This proves an exact per-target occupation estimate even when arrivals create a large cluster.

The source conservation identity is crucial:
\[
       \sum_j S_j=\sum_l\sum_j x_{lj}^3
               \le\sum_l\left(\sum_jx_{lj}\right)^3
               \le\sum_l s_l^3\le C_3 N,
       \qquad \sum_j E_j\le N e^2.
\]
Sum (7), apply Cauchy--Schwarz over the target bins and conclude
\[
                      \|b'\|_2^2\le C\,N e.                 \tag{8}
\]
Unlike estimates by maximum shift or independent covering of the source neighborhoods of each target, this proof pays each transported source label and each displacement energy only once. The original bad occupancy b similarly satisfies ∑ b_j≤Ne² (each bad index costs >1 energy), b≤s; hence ∑b_j²≤√(∑b_j·∑b_j³)≤CNe by Cauchy--Schwarz. The original and arrived good occupancy g,g' have ℓ² norms ≤C√N, since g≤s and g'≤indicator of a fixed-radius bin window convolved with s (good moves ≤1/N radians).

For any two bins and any angle choices therein the derivative-free summable K envelope in (4) bounds absolute pair score. Thus for occupancy vectors b,g the absolute normalized total pair contribution is at most
\[
 C_wN^{-1}\langle b,K*g\rangle\le C_wN^{-1}\|b\|_2\|g\|_2.
                                                               \tag{9}
\]
Apply (9) to both original and arrived bad-good (including both orientations) and bad-bad pairs, taking the sum of their absolute scores to bound their changes. Equations (8),(9) give O(√e) and O(e), respectively. Combined with good-good this proves (2). All operations allow arbitrary exact multiplicities and arbitrary association of matched labels; no postperturbation occupancy assumption and no probability or microscopic phase randomness is used.

## 3. Sharpness: bounded source p moments for p<3 do not suffice

Use the literal w(t)=16(1−4|t−3/2|)_+², supported in [5/4,7/4]. Fix any 1≤p<3. Choose 0<α<1/4 also satisfying p/2−(p−1)α≤1. Such a choice exists for 1≤p≤2 with any sufficiently small positive α; for 2<p<3 choose α strictly between (p−2)/(2(p−1)) and 1/4. Let q=floor(N^α), r=floor(√N/q), M=qr, so M/√N→1. For all sufficiently large N, N−M is positive.

First spectrum: the uniform (N−M)-clock angles 2π k/(N−M), k=0,…,N−M−1, together with r copies at each of the q adjacent unit-bin-center angles 2π j/N+π/N, j=0,…,q−1. Second spectrum: keep the entire uniform background unchanged and move all M added cluster points to π/N. This explicit matching, with real displacements −2π j/N for the added points, gives
\[
 e^2=\frac rN\sum_{j=0}^{q-1}(2\pi j)^2
                  \le C\frac{q^2}{\sqrt N}\longrightarrow0.
\]
There is at most one background point per unit bin because its spacing exceeds 2π/N. Thus the original count p moment is at most N+q(r+1)^p≤C_pN by the chosen α. For 0<p<1 if desired the same examples automatically obey the count bound since k^p≤k for integer k≥1; the sharpness statement is framed for the usual p≥1 count-moment condition.

For any positive integer clock with nonzero w(m/N), its ratio m/(N−M) lies strictly between 1 and 2 for all sufficiently large N, so the exact uniform background trace is zero. The first spectrum's cluster trace is
\[
 r e^{i\pi m/N}\sum_{j=0}^{q-1}e^{2\pi i m j/N},
\]
whose absolute value is ≤Cr, since m/N∈[5/4,7/4] stays uniformly separated from every integer, and the geometric sum numerator has modulus≤2. Its canonical scalar is therefore O(r²/N)=O(q^-2)→0. The second spectrum has trace of modulus M at every clock on the band, hence
\[
       V_N(\mathrm{second})
          =\frac{M^2}{N^2}\sum_m w(m/N)\longrightarrow 8/3.
\]
This is a genuine pair-trace counterexample to RMS transfer under merely any p<3 source-moment bound, not a purported native counterexample.

The examples may be made simple, if required: perturb each angle in both spectra by at most N^-3 radians, choosing the finitely many offsets to avoid all coincidences and keeping the same matching. The added cluster centers are strictly inside their bins, so for large N their original bin counts do not change. The uniform background spacing exceeds a bin width by order M/N², much larger than N^-3; even allowing each point to move with opposite signs leaves at most one background point per source bin. The matching RMS in unfolded units changes by at most 2N^-2. Finally the direct Lipschitz bound |p_m'-p_m|≤m N·N^-3 and |p_m|,|p_m'|≤N show that the entire compact-band normalized squared-trace sum changes by O(N^-1). Thus the limiting difference survives with both spectra simple, using no exact degeneracy in the counterexample. Since the examples already have bounded p moment for every p below the chosen threshold and e→0, the exponent 3 in (1) is sharp as a general count-moment assumption.

## 4. Application to the true native bare comb and exact one-parameter family

At N=41^n the true bare M_N spectrum is an overall shift of T=5N/41 equally spaced phases with multiplicity list r_l: eight cyclic dilation orbits at each depth T_s=5·41^{s−1}, plus one fixed position, by TRACE1458 exact bare split arithmetic. A grid phase first appearing at depth s has r_l=8(n−s+1)+1_{l=0}. Distinct bare gridpoints are separated by angular distance 2π/T>2π/N, so each unit unfolded bin contains at most one bare gridpoint up to the half-open convention. The count cube is therefore ∑r_l³≤CT∑_{j≥1}(8j+1)^3 41^{-(j-1)}≤C N. This uses the actual arithmetic depth multiplicity, not a bounded worst multiplicity.

For U_N(t)=exp(iNtA_N)M_N with physical parameter t, set u=N²|t| and δ=Nt. The preceding independently reviewed native arithmetic bare stability theorem establishes its exact long-orbit finite averaging and Hermitian coboundary A=A_H+B_H−AdM B_H for every 1≤H≤5N/41, using primitive support orbit lengths T. It gives simultaneous matched displacement RMS
\[
 \sigma\le C(|\delta|/\sqrt H+\delta^2\sqrt H).
\]
This is its equation (6), from the Hilbert--Schmidt commutator comparison and finite-dimensional eigenangle velocity matching including all bare degeneracies. Select H=floor(cN/(1+u)) with fixed 0<c<5/41 for u=o(N). Then e=Nσ≤C u√(1+u)/√N. For u=o(N^{1/3}) this tends to zero uniformly. Apply (2) to obtain (3). The bare limiting canonical constant is the explicit finite positive series in that theorem (10), strictly greater than 8/3 already from the scalar revival at clock 60N/41. Thus the original exact physical one-parameter family retains a true non-CUE canonical limit throughout this polynomial super-Planck **vanishing** parameter regime. No claim is made for τ fixed.

Conditional relevance to the fixed literal problem: the earlier actual generator-phase RMS weak-law rigidity (TRACE1953) would additionally transfer canonical V by (2) if a uniform cubic original microscopic-bin count moment were proved; such a bound is not established by that rigidity or by pair tightness alone. The sharp counterexample above explains why this missing quantitative occupancy information cannot be omitted from a general RMS deannealing argument. This is a precise new deterministic stability bridge, not an evaluation of the literal scalar. All full BGS claims remain open.

Dependencies: exact arithmetic long-orbit bare stability TRACE1973 (original archival SHA-256 `d7f42b4dd4f9f6e2120bccd9fdf4a6a0eb51df83a9831722c717302d75e8c1a3`) §§1–2 and bare series (10), TRACE1458, TRACE1953; elementary finite Hölder, Cauchy--Schwarz, Young, transport-energy split, scalar second differences and geometric sum only. Finite tests/Lean kernels concerned with counting and interpolation arithmetic only, separate from the maintained native averaging and matching inputs.
