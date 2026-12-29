# A fixed nonnegative full pair deficit on the first 33 literal levels, with mesoscopic number-variance control for the nested arithmetic crystal

Write e(t)=exp(2πit), N=41^n, D=41/5, T=N/D, and use unfolded turns on the length-N circle. Let X=(x_i) be the complete eigenangle multiset of the actual zero-characteristic U_N=exp(iN10^-80 A_N)M_N. For L>0 set
$$
 \Phi_L(x)=L^{-1}(1-|x|/L)_+ [1-\cos(2\pi x/D)],\qquad
 C_N(L)=N^{-1}\sum_{i\ne j}\sum_{h\in\mathbb Z}\Phi_L(x_i-x_j+hN).
$$
This is a fixed compact continuous **nonnegative** ordered-pair test, with no thinning, single-tooth mask, phase reweighting, signed remainder, or synthetic perturbation. On every one of the first **33 literal native dimensions**,
$$
 C_N(41)<.45,\qquad C_{\rm Sine}(41),\ \mathbb E_{\rm Haar\ U(N)}C_N(41)>.95 .
$$
For each 2≤n≤33, a second fixed compact probe gives
$$
 C_N(41D)<.16,\qquad C_{\rm Sine}(41D),\ \mathbb E_{\rm Haar\ U(N)}C_N(41D)>.994 .
$$
These are deficits, not positive excesses consistent with a vanishing fraction of large exceptional clusters. Weak single-origin Sine alone (no quadratic uniform integrability) would force a liminf at least the limiting reference for each of these fixed positive tests. The finite 33-dimensional list does not give a contradiction on an infinite subsequence. The necessary coherent linear trace of TRACE390 and the earlier finite returns of TRACE825 do not by themselves imply an upper bound on this full pair test. A small dual-cluster counterexample below isolates the difference.

**1. General mesoscopic transport estimate.** Start from the exact complete bare multiset Y (eight tracks of spacing Δ_r=D41^r at depths 0≤r<n, plus one singleton) and any matching to any N-label target. Let δ_i be the shortest unfolded displacements, W=N⁻¹∑δ_i. For any 0<L≤N let Q_X,Q_Y be their counts in the *same* interval I=[u,u+L) with a uniform origin, and set
$$
 G(L)=N^{-1}\sum_i\delta_i\min(\delta_i,L),\qquad
 p_r=\{L/\Delta_r\},\qquad v=L/N .
$$
For 0≤R≤n define
$$
 \begin{split}
 B(L)&=8\sum_{r<n}\sqrt{p_r(1-p_r)}+\sqrt{v(1-v)},\\
 A_R(L)&=2\sqrt{G(L)}+4\sqrt{RW}
      +8\sum_{R\le r<n}\sqrt{2L/\Delta_r}+\sqrt{L/N}.
 \end{split}
$$
Then the full count satisfies
$$
 [\operatorname{Var}Q_X]^{1/2}\le B(L)+\sqrt2\,A_R(L).               \tag{1}
$$
This holds for arbitrary tail dependence, crossings and multiplicities of matched labels. In particular with bounded mean W the mesoscopic number variance is O(1+L) for every 1≤L≤N. If the first displacement moments are uniformly integrable over the spectra, the variance is o(L) on every joint mesoscopic sequence L→∞, L≤N. This is an upper fluctuation control, not a local random-matrix limit. In the stationary single-lattice model the preservation of hyperuniformity under integrable dependent displacements is already known, see [Dereudre, Flimmel, Huesmann and Leblé, arXiv:2405.19881](https://arxiv.org/abs/2405.19881). Here the finite triangular arrays have an explicitly unbounded hierarchy of bare multiplicities and a quantitative boundary-crossing bound used in the literal spectral estimate.

Proof: on an individual reference track the count in I is floor(L/Δ) plus Bernoulli({L/Δ}); the singleton contributes Bernoulli(v). The sum has mean L regardless of dependence, and the triangle inequality for centered L² norms yields ||Q_Y−L||₂≤B(L). For a track and given u, let q⁺ be the number of labels entering I (bare outside, target inside), q⁻ the number leaving I. Consider the increasing displacement list d_j among either class. The j original sites must lie on the appropriate side within d_j of one of the two ends of I: for entry these are the two exterior end-arcs of length d_j; for exit they are the analogous interior arcs. Their union has at most 2+2d_j/Δ lattice sites, including overlaps or a saturated circle side. Thus d_j≥(j−2)Δ/2 for j≥3 and
$$
             ((q^\pm-2)_+)^2\le(4/\Delta)\sum_{i\ {\rm in\ class}}\delta_i .
$$
For one matched pair the set of uniform origins giving the specified direction has length at most min(δ_i,L): for two circular shifts of a length-L interval, their one-sided difference has measure bounded by either the magnitude of the shift or L. This also covers both arcs near a seam. It follows that the sum of L² norms of the track excesses is at most 2√G(L), by Cauchy over tracks using ∑_tracks1/Δ≤1. For the ordinary first two labels of a track, E min(q,2)²≤2E q. For each of the 8R shallow tracks E q≤W_t, its own normalized transport. Their sum of norms is ≤4√(RW). For each deeper track E q≤L/Δ: in the entry direction charge its actual arrival in I, in the exit direction its bare start in I. The singleton has L² norm at most √(L/N). The aggregate entering and leaving counts P,M thus separately have norms ≤A_R. Since (P−M)²≤P²+M², ||Q_X−Q_Y||₂≤√2 A_R, proving (1). For the general asymptotic statements choose the first depth with Δ_R≥L, or truncate R at n if no such depth exists. Then R=O(log(2+L)), the deep geometric sum is O(1), B(L)=O(log(2+L)), and G(L)≤LW. Uniform integrability of the first displacement moment gives G(L)/L→0 by splitting at a fixed displacement cutoff before sending L→∞. No fixed nonzero quantum coupling is asserted to supply this matching along the infinite tower.

**2. A one-sided two-point consequence not implied by a trace alone.** Let z_i=e(x_i/D) and t=N⁻¹∑z_i, which is exactly the normalized true Tth trace. This is a genuine circle harmonic since N/D=T is integral. Write Z(u)=∑_{i:x_i∈I}z_i. Integrating the triangular overlap of two L-intervals on the periodic lift gives the exact identity
$$
 C_N(L)=L^{-2}\mathbb E[Q_X^2-|Z|^2]
        \le 1+L^{-2}\operatorname{Var}Q_X-|t|^2 .                  \tag{2}
$$
Indeed E Z=L t, and all diagonal terms vanish in the positive notch. The Haar and Sine comparators are the integrals of Φ_L(x) against respectively 1−[sin(πx)/(N sin(πx/N))]² and 1−sinc²(πx) on the real line, with the finite kernel periodic. If L/D is a positive integer, ∫Φ_L=1 by the Fourier transform of the triangle. The nonnegative sine-kernel squared integrates to one on the line and the finite kernel squared to one on one period. The periodized unnormalized triangle (1−|x|/L)_+ is ≤1 for L≤N: if two shortest lifts contribute, their sum is 2−N/L≤1. Consequently both reference values are ≥1−2/L, including L=N. For weak local Sine alone the truncated positive factorial functional with a compact nonnegative unit-mass anchor gives the stated liminf by stationarity and Portmanteau; no assertion of equality without extra integrability is used.

A nonvanishing trace is not enough for this upper deficit: in the unperturbed split bare comb remove q=floor(N^{2/3}) labels and place them in two equalish clusters at distance D/2. Then the Tth normalized trace still tends in modulus to one since q=o(N), but the cross-cluster contribution to this nonnegative Φ_L diverges as q²/N for either displayed fixed L. The actual all-label transport and (1) prevent precisely this substitution.

**3. True literal guards.** Use the actual signed-Cayley spectral-flow transport theorem through n=32: W<.000039 for n≤31 and W<.043 for n≤32. At n=33 TRACE1600 §3, using the common onsite comparison, supplies a single matching with W<.24914. Use W<1/4 everywhere. Through n=32, since e(y_i/D) is the same bare scalar, |t|≥1−(2π/D)W>.96. At n=33 TRACE825 §5 gives Re(conj(ω)t)>1−.0751, so uniformly |t|>.9249. No unsupported extension of any individual estimate to another dimension is used.

For L=41=5D and n≥2 use R=1 and G(L)≤L/4. The shallow bare count is constant and the deep fraction for each track is at most 5·41^{-r}. Thus
$$
 B(L)\le 8\sqrt{5/41}/(1-41^{-1/2})+\sqrt{41/N}<3.48,
 \quad A_1\le \sqrt{41}+2+8\sqrt{10/41}/(1-41^{-1/2})+\sqrt{41/N}<13.29 .
$$
Formula (1) gives Var Q_X/L²<.30, and (2) gives C_N<.45. For n=1 this window is the whole circle and (2) gives directly C_N=1−|t|²<.15. For L=41D=1681/5, n≥2, use R=2. The first two depths have exactly integral bare counts, N≥1681, and
$$
 B(L)\le 8/(\sqrt{41}-1)+1/\sqrt5<1.94,
 \quad A_2\le\sqrt{1681/5}+2\sqrt2+8\sqrt2/(\sqrt{41}-1)+1/\sqrt5<23.73 .
$$
Now Var Q_X/L²<.012; (2) gives C_N<.16. Conversely the two sine and finite-Haar lower bounds 1−2/L are respectively >.95 and >.994. The estimates use the unaltered spectral labels and include every pair, even a pair between two exceptional transport endpoints.
