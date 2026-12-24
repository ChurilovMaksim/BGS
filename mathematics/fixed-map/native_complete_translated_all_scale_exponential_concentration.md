# Complete translated trace-window concentration at every diverging scale

**Stable claim:** BGS-TRACE-1238

**Scope.** Literal fixed zero-character U_N on N=41^n with fixed τ=10^-80. The existing TRACE-826 proves the translated canonical mean and variance O(1/log N) using bounded-support phase relations. Here full exact projective phase independence (TRACE-1005) permits an exponential concentration estimate for *every* diverging consecutive-clock window scale, all bounded-variation weights, and finite simultaneous families. It is a strengthening of that existing late-time theorem, not a replacement for the original M=0 pin. The order of limits remains natural-density/Cesàro in M at fixed N first, then N→∞. No finite onset or bound at physical M~N is asserted.

## 1. Exact late random-phase reduction and the short-pressure arc bound

Write p_j=Tr U_N^j, λ_a=e^{iθ_a}, and let E_N denote Cesàro in integer origin M≥0. TRACE-1005 gives nonresonance of λ_a/λ_N, so their phase vector at M is equidistributed on T^{N−1}. Every common-rotation-invariant function of the N phases is thus evaluated by N independent uniform phases z_a; for upper densities of threshold events use continuous majorants, then a threshold tending to its prescribed value from below.

In particular for an arbitrary integer center b (may depend on N) and a real compactly supported bounded-variation weight w, put H≥1 and
\[
 X_{N,H,w,b}(M)=\frac1{NH}\sum_{m\in\mathbb Z}
       w(m/H)|p_{M+b+m}|^2,\qquad
 \mu=\frac1H\sum_m w(m/H).
\]
At fixed N,H,b,w its late law is the Steinhaus quadratic form
\[
 X-\mu=\sum_{a\ne c} B_{ac}z_a\overline{z_c},\quad
 B_{ac}=\frac{e^{ib(\theta_a-\theta_c)}}{NH}
             \sum_m w(m/H)e^{im(\theta_a-\theta_c)},\quad B_{aa}=0.
 \tag{1}
\]
B is Hermitian. Its exact late mean is μ for X and 0 for the centered form; exact variance is \(\sum_{a\ne c}|B_{ac}|^2\) by character orthogonality. The law is independent of b because it merely multiplies the independent phases by deterministic circle phases.

TRACE-632 (C4) gives \(|p_j|\le C e^{Pj}\) for \(1\le j<q=\lfloor\log N/P\rfloor\). Choose \(K=\lfloor(\log N)/(3P)\rfloor\) for N large. For the probability \(\nu=N^{-1}\sum\delta_{\theta_a}\), the translated Fejér kernel \(F_K(t)=K^{-1}|\sum_{j=0}^{K-1}e^{ijt}|^2\) has integral against ν bounded by \(1+2N^{-1}\sum_{j<K}|p_j|\le2\) uniformly in its translate. On shortest angle |t|≤1/K its value is ≥cK by the standard sine formula. Covering any arc I by intervals of length 2/K gives
\[
                  \sup_I\nu(I)\le C(|I|+K^{-1}).                 \tag{2}
\]
Here and below absolute arc lengths use radians, with shortest angular distances in [0,π]. Equation (2) controls the measure centered at each eigenangle separately; no microscopic pair-gap assumption.

For real w from a uniformly bounded family with common compact support and bounded sup norm and total variation, discrete summation by parts gives
\[
 H^{-1}\left|\sum_m w(m/H)e^{imt}\right|
      \le C_w\min(1,(H\,\operatorname{dist}(t,2\pi\mathbb Z))^{-1}).
 \tag{3}
\]
(The sampled total variation is at most that of w; choosing values at finitely many jumps as any BV representative does not affect the estimate.) Using (2) at each source and dyadic annuli from 1/H through π, one obtains, for the nonnegative symmetric entrywise absolute matrix C=(|B_ac|), zero diagonal,
\[
 \|C\|_{\rm HS}^2=\operatorname{Var}_{E_N}X
        \le C_w(H^{-1}+K^{-1})=:V,
 \quad
 \|C\|_{\rm op}\le\max_a\sum_c C_{ac}
        \le C_w((1+\log(2H))/H+K^{-1})=:A.                      \tag{4}
\]
Indeed (3) squared on shell radius 2^j/H has factor O(2^-2j), whose integral is at most \(C2^{-2j}(2^j/H+K^{-1})\). For the absolute row sum the factor is O(2^-j), giving the log/H term from the same bound. The first ball radius 1/H contributes O(1/H+1/K) in both cases. Constants include the compact support of w; this remains true when H≫N or H≪log N.

## 2. Self-contained exponential tail for the phase quadratic form

For any finite Hermitian zero-diagonal B and independent uniform phases z, set Y=∑ B_ac z_a bar z_c, real, and C=entrywise |B|. Write v=Tr C² and a=||C||_op. For each integer n≥1, a surviving product in E Y^n must have balanced outgoing and incoming label multisets. Hence it admits a bijection connecting each incoming index to a matching outgoing index, a permutation π of the n numbered edge slots. Because B has zero diagonal no such π can fix an edge. The sum of absolute products over every particular π is \(\prod_{c\in\operatorname{cycles}(\pi)}\operatorname{Tr}C^{|c|}\): the slots in each cycle impose precisely the required index equalities and unrestrained index summation. Overcounting all admissible connections is an upper bound, even when a balanced multigraph admits multiple matchings. Thus
\[
 |\mathbb E Y^n|\le
 \sum_{\pi\in S_n:\,\pi\text{ no fixed points}}
                       \prod_{c\in\operatorname{cycles}(\pi)}
                                   \operatorname{Tr}C^{|c|}.
\]
Every cycle trace here is nonnegative by entrywise nonnegativity, and for length l≥2 it is bounded by \(v a^{l-2}\) using the real symmetric eigenvalues and sum of squared eigenvalues. Counting permutations by cycle multiplicities (n! divided by \(\prod_l l^{m_l}m_l!\)) yields, for \(0\le t<1/a\),
\[
 \mathbb E e^{\pm tY}
 \le\exp\left(\sum_{l\ge2}(\operatorname{Tr}C^l)t^l/l\right)
 \le \exp\big(v t^2/[2(1-at)]\big).
\]
If a=0 then Y=0. Otherwise exponential Markov with \(t=\epsilon/(v+a\epsilon)\) (v>0) gives the rigorous two-sided estimate
\[
         \Pr(|Y|\ge\epsilon)\le
        2\exp\big[-\epsilon^2/(2(v+a\epsilon))\big].              \tag{5}
\]
No independence of the individual clock traces is assumed; this proof keeps their exact shared phase correlations. The entrywise absolute op norm in (5), unlike an unsupported arbitrary sign matrix bound, is the one controlled in (4).

By (1)–(5), for every ε>0 the upper natural density of M with \(|X_{N,H,w,b}(M)-\mu|\ge\epsilon\) obeys
\[
 2\exp\left[-\frac{\epsilon^2}
  {C_w\{H^{-1}+K^{-1}+
            \epsilon[(1+\log(2H))/H+K^{-1}]\}}\right],           \tag{6}
\]
with a harmless adjustment of constants, or take continuous threshold approximation to ε from below. All constants independent of b. The exact distribution at fixed N is not replaced by ensemble dynamics; (6) is a natural-density limit for the actual matrix.

## 3. Consequences and precise limitations

For every sequence H=H_N→∞, every fixed compact BV w, and arbitrary deterministic integer centers b_N, the full translated intensity window \(X_{N,H_N,w,b_N}\) converges in late-origin probability to \(\int w\). Here \(\mu\to\int w\) by BV Riemann integrability. For nonnegative indicator windows this means the same result for every diverging clock length, even H_N=o(log N), not just the canonical Heisenberg length. For macroscopic H_N asymptotic to N, (6) implies for fixed ε>0 a bound \(2N^{-c_w\epsilon^2/(1+\epsilon)}\). For any fixed B and at most \((\log N)^B\) shifts and BV weights in the above uniform class at such scales, the union of the exceptional origin sets has vanishing density with error \(D\sqrt{\log\log N/\log N}\) if the constant D is chosen sufficiently large depending on B and the class. This is a simultaneous late natural-density statement, not independent choices of M for each window.

Equivalently the random locally finite measures \( (NH_N)^{-1}\sum_m |p_{M+b_N+m}|^2\delta_{m/H_N}\) converge in probability to Lebesgue measure in the vague topology in the same iterated limit. One may prove this directly with a finite mesh of bounded interval indicators on each fixed compact set, positivity of the measures and uniform continuity of any continuous compact test; the total compact mass is tight from the indicator mean/variance. The original canonical w at H=N has integral 8/3 and \(\mu=8/3+O(1/N)\). Thus the previous actual full late-band theorem TRACE-826 is upgraded in deviation rate and scale, but its qualitative canonical concentration is not new. For b=0, the late law is still the M→∞ Cesàro law. Neither (5) nor exact phase independence controls the physical initial phase z_a=1 or any onset range for M; approximate multiplicative spectral relations remain completely unconstrained by this argument. The original unshifted canonical \(V_N=X_{N,N,w,0}(0)\) therefore remains open.
