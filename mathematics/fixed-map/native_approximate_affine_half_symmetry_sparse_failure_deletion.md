# Actual unweighted half-orbit amplitude deletion under approximate affine symmetry and unknown sparse failures

**Companion to BGS-TRACE-1951.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion actual W6 sector theorem** to `native_affine_symmetric_half_orbit_absolute_trace_deletion.md`, exact base SHA `11d15c5f66f8a527871872c0b1158b01c7db33d36b626026b0bc4fbc6c9f466a`. That theorem removes exact affine self-reversals and affine commuting half-orbit screws at the level of single trace amplitude. This strengthens the result to roots satisfying an approximate half-time affine relation at all but a small fixed positive fraction of half-period dates, with the bad dates completely unknown. Every amplitude in this selected root family is summed in absolute value, in the true unweighted scalar trace. No additional marked ensemble or random phase is introduced.

## 1. Statement and native inputs

Keep the literal native odd-dimensional U_N, τ=10^-80, bare structural torus L, root group G_m, h=floor(m/2), true cyclic W6 amplitude β_{N,m}(x), classical Hölder pressure-zero potential p_0 and its invariant equilibrium μ as in the base theorem. We use its uniform single-root modulus upper bound
\[
        |\beta_{N,m}(x)|\le C \exp\{\tfrac12 S_m p_0(x)+C m/N^2\}.             \tag{1}
\]
Take either of the following fixed finite matrix families, with no N-dependent growth of their norms: (R) the finite reversing normalizer representatives ±R,±LR,±CR,±LCR of the base proof, or any finite additional reversing normalizer matrices; (C) a fixed finite collection of commuting normalizer members outside <L>, e.g. −I,±C and bounded prescribed L-powers. Every selected matrix B has both Lip B and Lip B^-1 bounded by a fixed constant for torus distance. The literal affine-normalizer Fourier separation from the base theorem (2) applies with uniform constants on this finite family, including reversed lists. All frequencies and their B^T transforms therefore lie in one fixed finite set.

For arbitrary prescribed torus shift v, define the approximate reversal family X_rev(B,v) of roots x∈G_m such that
\[
       d_{\mathbb T^2}(L^{-j}x, B L^j x+L^{-j}v)\le\varepsilon
                                                              \tag{2a}
\]
holds for all but at most ηh dates j∈{0,...,h−1}. In the commuting case define X_half(B,v) by
\[
       d_{\mathbb T^2}(L^{h+j}x, B L^j x+L^jv)\le\varepsilon
                                                              \tag{2b}
\]
for all but at most ηh such dates. Here ε>0 and η>0 are fixed sufficiently small constants depending on the literal map and fixed matrix family, not N,m,v. No predetermined bad-date set and no assumption on rational order of v is made. Approximate reversal with unbounded matrix B is not asserted in its unreduced coordinates; the exact theorem's conjugacy normalization does not automatically preserve a fixed metric tolerance for such a matrix.

**Theorem.** There are ε,η,c,C>0, with η<1/2, such that uniformly for all positive m, sufficiently large odd N, every selected B and arbitrary v∈T²,
\[
     \boxed{\sum_{x\in X_{\rm rev}(B,v)}|\beta_{N,m}(x)|\le Ce^{-cm},\qquad
       \sum_{x\in X_{\rm half}(B,v)}|\beta_{N,m}(x)|\le Ce^{-cm}.}              \tag{3}
\]
Each inequality uses its corresponding family of B. This permits any bounded selector inside one such prescribed family, root saturation at polynomial cost, and arbitrary unions of ≤exp(cm/2) prescribed shifts/matrices/relative rootings (reduce c after polynomial saturation). It does not assert the union over all torus shifts, or a shift chosen freely for each root without controlling its complexity.

## 2. Bounded multiplicity half-Gibbs packing without half-separation

Write X for either family and partition it by exact bad-date set E⊂{0,...,h−1}, consisting of the dates where (2a) or (2b) fails. Fix one such E with k=|E|≤ηh and write X_E. The two half-weights w_+,w_- are exactly the pressure-zero weights of the base proof: w_+=exp(S_h p0(x)); w_-=exp(sum_{j=0}^{h−1}p0(L^{-j}x)) in reversal case, or exp(S_h p0(L^h x)) in the commuting case. Parity and duplicate-date bookkeeping show from (1)
\[
                 |\beta_{N,m}(x)|\le C e^{Cm/N^2}\sqrt{w_+(x)w_-(x)}.         \tag{4}
\]
In both cases each half is of length h in physical time; the reversed half can be viewed forward from L^{-(h−1)}x. There is only a bounded number (at most two) of cyclic dates not represented by either half, and in the reversal case date zero is duplicated.

Let α>0 be strictly smaller than an expansivity radius for L in torus distance. Fix a finite Borel partition of the torus into K cells of diameter <α/2 (e.g. a sufficiently fine square grid). Take δ>0 so small relative to α and the finite matrix Lipschitz bounds, and then ε>0 so small, that
\[
          \operatorname{Lip}(B)\delta+2\varepsilon<\alpha,\qquad
          \operatorname{Lip}(B^{-1})(\delta+2\varepsilon)<\alpha               \tag{5}
\]
for all B in the specified family; also δ<α. Choose the fixed Markov coding padding R so that sharing the length-h padded cylinder forces physical distance ≤δ at every date in that half. This is possible uniformly by coding continuity, and is exactly the base theorem packing setup. We no longer assume that different roots choose different padded cylinders. Instead we prove that the multiplicity in any such cylinder is at most K^{k+2}.

For the forward half, choose one code lift of each x; if two roots in X_E have the same padded cylinder, their forward distances at all h dates are ≤δ. On every complementary-half date corresponding to a good j∉E, (2a) or (2b) and (5) imply their physical distance <α, since the *same* prescribed translation cancels under subtraction. To handle the k complementary bad dates and the at most two cyclic dates not covered by the two halves, label each root by the K-cell containing each of those physical points. Two roots in the same cylinder with the same cell tuple would have all their m periodic-orbit dates within α: forward by cylinder, other good dates by approximate relation, bad/missing dates by cell labels. Periodicity and expansivity then force equality of their roots. Thus each cylinder contains at most K^{k+2} roots. For the other half, choose code lifts of the relevant starting points L^{-(h−1)}x or L^h x, and use the inverse relation in (5) to force good forward dates close, labeling the k bad forward dates and at most two missing ones. The same multiplicity bound follows. This argument uses a fixed physical net and expansivity, not a presumed bound on symbolic names near Markov boundaries or on how many completions a code admits.

Every chosen padded cylinder still has Gibbs mass ≥c_R w_±(x), by the pressure-zero Gibbs lower bound of the base theorem. Distinct padded cylinders are disjoint symbolic atoms. Since each occurs at most K^{k+2} times, summation yields
\[
                  \sum_{X_E}w_\pm\le C K^{k+2}.                             \tag{6}
\]
Furthermore for any fixed-threshold separated-time deviation of a real statistic built from the uniformly bounded finite Fourier family on that half, increase the fixed padding R (uniformly) so its value varies by at most half the threshold on the full cylinder. Then, if at least one root assigned to a cylinder satisfies the deviation, its entire cylinder belongs to a weaker stationary Gibbs deviation event. Use the same multiplicity bound and the stationary Gibbs separated-time exponential tail of the base theorem to get, for q selected separated dates,
\[
       \sum_{\substack{x\in X_E:\text{specified half statistic deviates}\ge\zeta q}}
                w_\pm(x)\le C_\zeta K^{k+2}e^{-c_\zeta q}.                 \tag{7}
\]
The proof only sums the root weights of deviating representatives; all their disjoint selected cylinders lie in the same weaker Gibbs deviation event. No approximate product over unknown bad date labels is used. The padding increase depends solely on the fixed threshold, Fourier family and coefficient bound, not on h,k,v or the selected dates. The multiplicity proof with (5) remains valid after this increase.

## 3. Uniform half-law mismatch with sparse failures

As in the exact base proof, apply the maintained affine-normalizer Fourier separation to the h prescribed centers L^{-j}v in reversal case or L^j v in commuting case. Independently of x there is one k_* from a fixed finite family and a list J of q_0≥c_0 h dates separated by a sufficiently large fixed gap M, on each of which
\[
       |D_j|=|z_{k_*}-e(-k_*\cdot v_j)z_{B^T k_*}|\ge c_1>0,                \tag{8}
\]
where v_j is the appropriate shifted v and z is the true invariant-area Fourier coefficient. These are the literal gap constants from the normalizer theorem, possibly extremely small but fixed. For fixed bad set E remove its dates from J. If η<c_0/2 then remaining J' has q≥c_0 h/2 and the same spacings. Its centers are still separated by at least c_1²q.

On X_E define the real statistic S(x) using the actual other-half points y_j=L^{-j}x or L^{h+j}x:
\[
              S(x)=\operatorname{Re}\sum_{j\in J'}\overline{D_j}e(-k_*\cdot y_j).          \tag{9}
\]
The other-half stationary reference mean is \(A_-=\Re\sum_j\overline{D_j}z_{k_*}\). The forward comparison statistic \(\widetilde S(x)=\operatorname{Re}\sum_{j\in J'}\overline{D_j} e(-k_*\cdot v_j)e(-B^Tk_*\cdot L^j x)\) has stationary reference mean \(A_+=\Re\sum_j\overline{D_j}e(-k_*\cdot v_j)z_{B^T k_*}\). Their exact center gap is Σ|D_j|²≥c_1²q. The finite family of Fourier characters is Lipschitz, with bounded coefficients |D_j|≤2. On the good dates the approximation error gives
\[
                         |S(x)-\widetilde S(x)|\le C_*\varepsilon q.        \tag{10}
\]
Decrease ε in (5) so C_* ε≤c_1²/8. This fixed tolerance is essential at the literal tiny coupling; no error is treated as small merely because it is independent of N. On the event A={S≥(A_-+A_+)/2}, the forward comparison statistic deviates above its reference center by ≥(3c_1²/8)q, while on A^c the other-half statistic deviates below its center by ≥c_1² q/2. Invoke (7) for the corresponding half (with reversed index list in reversal case) at the common smaller fixed threshold ζ=c_1²/4. This yields
\[
                \sum_{x\in A}w_+(x),\quad\sum_{x\notin A}w_-(x)
                          \le C K^{k+2} e^{-c h}.                            \tag{11}
\]
Combine (6),(11) by Cauchy on A and A^c, then (4):
\[
               \sum_{x\in X_E}|\beta_{N,m}(x)|
                      \le C e^{Cm/N^2} K^{k+2}e^{-c' h}.                    \tag{12}
\]
All constants independent of E and v. There is no assumption of random true half phases, and no global code rank bound enters the estimate.

## 4. Unknown sparse failure union and scalar consequence

Sum (12) over all possible E of size ≤ηh. For 0<η<1/2 the binomial entropy bound gives
\[
 \sum_{k≤\eta h}\binom hk K^k\le(h+1)\exp\{h[H_2(\eta)+\eta\log K]\},
           \qquad H_2(t)=-t\log t-(1-t)\log(1-t),                           \tag{13}
\]
by monotonicity of H_2 on this interval. Having fixed ε,δ,K and all Fourier/separated-time constants, take η sufficiently small also to make H_2(η)+η log K<c'/2. No dependence of K on η is needed; the constants in (11) use only q≥c_0 h/2 and fixed threshold. Polynomial h+1 is absorbed by reducing exponent. Then for fixed τ and large enough odd N the factor e^{Cm/N²} is absorbed, since h∼m/2. Bounded m handled by enlarging prefactor. This proves (3). Since the estimate sums absolute amplitudes, polynomial rerooting factors and the stated bounded-size unions retain exponential decay.

In particular omitting these actual approximate-symmetry sectors from the original unweighted scalar trace changes it by O(e^-cm), and omitting them on both shores from the full equal-clock squared modulus costs O(N e^-cm) by unitarity, exactly as base eq(14). This is stronger than a single prescribed exact pair graph or signed overlap bound, and allows a fixed positive density of *unknown sparse failures* chosen differently for every root. It does not evaluate arbitrary pairs of generic asymmetric orbits, approximate constraints with error not small relative to the actual normalizer Fourier gap, shifts selected from an uncontrolled continuum depending on each root, or broad monitored raw coordinate histories. The native sign-distinct raw reduction and this root-amplitude sector deletion are two distinct exact representations; no mask-by-mask equivalence is inferred. The full fixed-pin scalar bound at all primitive roots, canonical V_N=8/3, and weak Sine₂ remain open. Dependencies are the two maintained actual affine/separated-time Gibbs and half-weight theorems; finite tests and Lean verify constituent multiplicity and bad-set arithmetic only.
