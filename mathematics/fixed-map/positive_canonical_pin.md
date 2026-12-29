# Positive exterior upper ceiling suffices for the actual canonical pin, without count UI

**Companion to BGS-TRACE-1877.** Independent scoped mathematical review and finite controls are separate. Mandatory integrated-head checks remain required.


**Scope.** Conditional corollary of the rank-one Clark pin theorem and exact H² covariance. This supplies a direct positive criterion for the original signed cancellation represented by its canonical energy. It does not evaluate either open native input. It is not a consequence of one annealed periodogram scalar alone.

Let h(t)=√w(t)=4(1−4|t−3/2|)_+, nonnegative on [5/4,7/4], and
\[
 \phi(x)=\int h(t)e^{2\pi ixt}\,dt
 = e^{3\pi ix}\left(\frac{\sin(\pi x/4)}{\pi x/4}\right)^2 .
\]
Then φ and φ' are continuous and integrable, h(0)=0. For every one-body rank-one port and phase, with the same common-origin process as before, put X(ξ)=∫φ dξ. Its first absolute moment is at most ||φ||₁ by unit intensity. For a finite periodic configuration the periodization is absolutely convergent, and Fourier Parseval in T gives exactly
\[
 V_N(a)=\mathbb E_{T}|X(\xi_{N,a,T})|^2
       =N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}U_a^m|^2.           \tag{C1}
\]
Indeed the mth coefficient in T has modulus N^{-1}|h(m/N)Tr U_a^m|, with harmless conjugation/frequency reversal. No independence over spectral points or pair-count upper bound is assumed.

**Lower semicontinuity under weak convergence at fixed unit intensity.** If the stationary diagonal-inclusive point laws ν_j have unit intensity and tend weakly to the unit-intensity Sine₂ law S, then X(ξ_j) ⇒ X(ξ_S). For a smooth compact cutoff φ_R this is the continuous mapping theorem, and the approximation error is at most ||φ−φ_R||₁ in L¹, uniformly across all these laws. Therefore, by truncated squares and monotone convergence,
\[
 \liminf_j \nu_j(|X|^2)\ \ge\ S(|X|^2)=8/3 .
\]
For the last equality insert the Sine₂ first and second intensities: S(|X|²)=|h(0)|²+∫|h(t)|²[1−(1−|t|)_+]dt=∫w=8/3. This also follows from the sine structure factor. Absolute integration is justified by φ∈L¹∩L². Weak convergence alone supplies a lower bound, NOT the upper bound or equality.

**Pinning from a single annealed upper bound.** For deterministic (possibly N-dependent) cyclic ports suppose that (i) the uniformly phase-averaged one-body law converges weakly to Sine₂, and (ii) limsup_N \bar V_N≤8/3, where \bar V_N=∫ V_N(a) da. Then uniformly for every moving phase a_N, V_N(a_N)→8/3, including the original unperturbed a=1.

Indeed (i) and the weak-law pin theorem give weak convergence at every moving phase. The preceding lower bound therefore implies liminf_N inf_a V_N(a)≥8/3. On the other hand the all-clock H² isometry gives, for cyclic phase distance d(s,t)∈[0,1/2],
\[
 |\sqrt{V_N(e^{2\pi is})}-\sqrt{V_N(e^{2\pi it})}|
 \le 6\pi\sqrt{2d(s,t)(1-d(s,t))}\le C\sqrt{d(s,t)},\quad C=6\pi\sqrt2 .
\]
Hence a fixed positive excess of the maximum above its lower limit persists on a phase arc of length bounded below independently of N. More explicitly write q=inf_a V_N(a), M=sup_a√V_N(a)−√q. On the arc of radius (M/(2C))² about a maximizer one has √V_N≥√q+M/2. Since M≤C/√2 the stated radius is ≤1/8. On this arc the excess in the squared norm is at least M²/4, and the arc has length M²/(2C²); integration gives
\[
 M^4 \le 8C^2(\bar V_N-q)=576\pi^2(\bar V_N-q).                      \tag{C2}
\]
The right side tends to zero by (ii) and the uniform lower bound. This proves an all-phase limit without assuming any local count UI, any pair-process convergence, or any separate upper bound for the pin.

**Exact positive exterior criterion with uniform finite-reflection tail.** Fourier orthogonality in a in the trace formula gives
\[
 \bar V_N=\sum_{m\ge1}\frac{w(m/N)}{N^2}
 \left[|\operatorname{Tr}A^m|^2+m^2\sum_{k=1}^m
          \frac{|[z^m]B(z)^k|^2}{k^2}\right].                          \tag{C3}
\]
Tr truncation is NOT performed on A. If the inner sum stops at min(m,K), the error is nonnegative and ≤36 Σ_{k>K}k^{-2}≤36/K, uniformly in N and the unitary: sup_t t²w(t)=36 and Σ_m |[z^m]B^k|²=1. In particular proving limsup of the positive truncated sum ≤8/3 for every fixed K, followed by K→∞, suffices for (ii). The reverse implication to those truncated upper bounds is immediate. One must still estimate the whole native exterior and the finite-return powers at Heisenberg clocks. Equations (6) (bounded union-arc void tests) and (C3) thus give a pair of entirely nonnegative exterior inputs sufficient for BOTH the original full weak law AND the original 8/3 canonical scalar. This does not claim uniform integrability of local counts or all two-point moments outside the tested window.

**Random apertures.** For the common-pin random-port family, (i) and (ii) for the full mixture imply V_N(1)→8/3, even if e depends on s. There is only one distinguished physical pin in this generality. For the upper bound, if its excess is fixed, the same Hölder bound from (1,e) to each (s,e) guarantees a fixed excess for every port in a fixed arc about s=0. The stationary submixtures on any fixed phase arc of mass p∈(0,1) and on its complement still converge weakly to Sine₂: by tightness any subsequential limits give a convex decomposition of Sine₂ into stationary laws, and it is extreme by translation ergodicity. Alternatively, in the spatial-average proof the conditional expectations of nonnegative squared deviations are at most 1/min(p,1−p) times the mixture expectation. Consequently their lower energy limits are each ≥8/3; combining the strict excess on the arc and the lower bound on its complement contradicts (ii). Weak common-pin de-averaging itself gives the lower bound at the pin. For e independent of s the positive formula (C3) can also be averaged in e; arbitrary s-dependent choices do not have that orthogonality.

**Canonical-only bounded probes (optional).** The whole weak law in (i) is not necessary if only this scalar is wanted. For each integer H≥1 put G_H(ξ)=min(|X(ξ)|²,H), c_H=S(G_H), and A_L for common-origin spatial averaging. It suffices that, for every H,
\[
 \lim_{L\to\infty}\limsup_N \bar\mu_N[(A_LG_H-c_H)^2]=0 ,
\]
together with (ii). The clipped square is globally 2√H-Lipschitz in X, so by the transport calculation μ_{N,s}(G_H) is phase-Lipschitz with constant 2√H||φ'||₁. Divide G_H by H to obtain a [0,1] observable. Apply the phase-arc variance bound (1) with this observable and its target mean: the displayed hypothesis implies uniform convergence of its means. Thus liminf inf_a V_N(a)≥c_H for each H; c_H↑8/3 and (C2) finish. The nonnegative spatial variance uses only means and two translated products of THIS scalar bounded probe. No claim asserts those variances are controlled on the actual map. This restricted-probe criterion does not itself give the full point-process law.
