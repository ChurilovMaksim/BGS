# Exact arithmetic nonvanishing of the literal W6 radical autocorrelations and retained distinct-geometric signed cross sector

**Registry:** BGS-TRACE-1958. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Retain the literal odd tower \(N=41^n\), original zero characteristic, actual algebraic coupling \(\tau=10^{-80}\), the exact all-character physical W6 coefficients, and any fixed positive macroscopic clock band \(aN\le m\le bN\) (\(b\le5\) suffices for the stated maintained macro inputs). For all sufficiently large \(N\), the actual autocorrelations at nonzero arithmetic-radical displacements, which are exponentially suppressed in absolute value, are **not exactly zero**; each is transcendental, including its real part. More importantly the actual remaining distinct-geometric-orbit, nonradical displacement sector is nonzero at every such clock and in every nonzero nonnegative algebraic-weighted finite clock sum. The latter is exactly the signed residual after removing the geometric diagonal and the exponentially small arithmetic radical. The proof uses the algebraic all-twist exact Fourier identity, a bare signed witness, and qualitative Lindemann–Weierstrass. It neither evaluates the signed residual nor bounds its magnitude from below and does not prove a sign or limit at the literal coupling.

## 1. Exact finite exponential-polynomial extension, not formal variation of a semiclassical amplitude

Write \(L=S^{-1}\), \(\lambda=3+2\sqrt{2}\), \(H=\log\lambda\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), and \(D_m=|G_m|=\lambda^m+\lambda^{-m}-2\). Use the actual physical group-labelled coefficient \(b_{N,m}(x;\tau)\) in the forward-conjugacy convention of [physical arithmetic radical suppression](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md). Restore the common physical normalization so its Fourier transform is the true return trace in each invariant rational Bloch twist; any common unit scalar cancels in every score below. A simultaneous inverse convention or reindexing x↦−x does not change the stated sectors.

For a real parameter t, define b_{N,m}(x;t) by inverse finite Fourier transform on this SAME fixed group of the exact rational-twist return traces for the plane propagator with kick parameter t. This definition does not need continuation of geometric fixed roots at arbitrary t. At t=τ and t=0 it agrees with the exact native W6 physical coefficient (literal and linear maps respectively), by the all-character identity. At zero characteristic its sum is the trace of the actual finite U_N(t), up to a common unit scalar. In particular for actual real t define
\[
 C_m(v;t)=\sum_{x\in G_m} b_{N,m}(x+v;t)\overline{b_{N,m}(x;t)},\qquad
 |p_m(t)|^2=\left|\sum_x b_{N,m}(x;t)\right|^2=\sum_{v\in G_m}C_m(v;t).
                                                               \tag{1}
\]
TRACE1242, native_auxiliary_algebraic_frequency_and_cyclotomic_conductor.md §1, proves more than a formal WKB Taylor expansion: every rational-twist finite matrix of the generator and bare propagator is algebraic; its spectral decomposition makes each finite return trace a finite sum of exp(i t ω) with real algebraic frequencies ω and algebraic coefficients (including the N factor in ω). All character matrix entries and its inverse are algebraic. Each \(b_{N,m}(x;t)\) is therefore a finite exponential polynomial of this class. For its conjugate on the real line use the algebraic coefficient conjugation and negate all real frequencies, giving an entire exponential-polynomial extension as well. Every fixed algebraic-linear combination of ordered pair products \(b(y;t)\overline{b(x;t)}\) and finitely many clock sums thus belongs to the same class. No frequency distinctness before grouping, algebraicity of the nonlinear stationary actions, nor extension of W6 stationary expansions to large parameter t is asserted.

**Evaluation lemma.** For a finite exponential polynomial \(F(t)=\sum_\omega a_\omega e^{it\omega}\), with distinct collected real algebraic frequencies \(\omega\) and algebraic coefficients \(a_\omega\), if \(F(t_*)=c\) is algebraic at a nonzero real algebraic \(t_*\), then \(F\) is the constant polynomial \(c\). Indeed, subtracting c and combining the possible frequency zero gives a linear relation over the algebraic numbers of exponentials of distinct algebraic numbers \(it_*\omega\). The qualitative Lindemann–Weierstrass theorem rules it out unless all coefficients vanish. Primary maintained source **EXT-POPESCU-2023**: Sever Angel Popescu, *A simple and self-contained proof for the Lindemann-Weierstrass theorem*, arXiv:2306.14352v2 (17 September 2023), Theorem 3.2 at end of printed p.14/start p.15, [primary PDF](https://arxiv.org/pdf/2306.14352). The exact statement has been rechecked, not just Corollary 3.2. The preceding lemma means in particular that F(0)≠0 forces F(τ)≠0, and F(0)≠F(τ) forces F(τ) transcendental. It gives no effective lower bound whatsoever.

## 2. Bare arithmetic radical: direct exact phase and covariance

Let \(K_N=G_m[N]=\{v\in G_m:Nv=0\}\) (the radical of the linear trace identity). At the bare point every coefficient has exactly
\[
                 |b_{N,m}(x;0)|=D_m^{-1/2}.                    \tag{2}
\]
This is the exact Gaussian/Fresnel translated-metaplectic sector trace, [odd trace and algebraic rigidity](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) §§7–8, specifically (8.2)–(8.3), with the parity sign of the physical integer deck R_n. There is also the exact bare radical identity C_m(v;0)=1 for v∈K_N stated in [physical arithmetic radical suppression](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md). We verify its phase invariance directly, so no ambiguity of a bare quadratic half-shift arises.

Use the physical Weyl displacement \(\mathcal T_u\) with multiplication
\[
 \mathcal T_u\mathcal T_v
    =e^{i\sigma(u,v)/(2h)}\mathcal T_{u+v},\quad
 \sigma(u,v)=u_p v_q-u_q v_p,\quad h=(2\pi N)^{-1}.
\]
Write \(R_n=(-1)^{n_q n_p}\mathcal T_n\) and \(G=L^m\). A bare root x with winding n=(G−I)x∈Z² contributes the coherent trace of R_{−n} μ_G. The exact metaplectic covariance \(\mu_G\mathcal T_{-v}=\mathcal T_{-Gv}\mu_G\) and Weyl product give
\[
 \mathcal T_v(R_{-n}\mu_G)\mathcal T_{-v}
 =(-1)^{n_qn_p}
     e^{-i[2\sigma(v,n)+\sigma(w,n)+\sigma(v,w)]/(2h)}
       \mathcal T_{-n-w}\mu_G,\quad w=(G-I)v.                 \tag{3}
\]
For v∈K_N choose a rational lift with Nv∈Z²; w∈Z² since v∈G_m. Since G≡I mod 2 and N odd, Nw=(G−I)Nv is even in both coordinates, hence w is even in both coordinates. The exponent in (3) is −iπ times N[2σ(v,n)+σ(w,n)+σ(v,w)], an even integer multiple of iπ: 2Nσ(v,n) is even integral; Nσ(w,n) is even integral; Nσ(v,w)=σ(Nv,w) even integral. The parity signs n_q n_p and (n_q+w_q)(n_p+w_p) also agree. Thus (3) is exactly R_{−(n+w)} μ_G, with no residual phase. The coherent trace integral for a bare translated metaplectic is absolutely defined (odd trace source §7) and invariant under Weyl conjugation by translation of its coherent-state integration variable. Consequently b(x+v;0)=b(x;0); a shift in the winding representative or common normalization affects neither this comparison nor (1). From (2),
\[
             C_m(v;0)=1\qquad(v\in K_N).                     \tag{4}
\]

The maintained actual arithmetic radical suppression theorem ([physical arithmetic radical suppression](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md) (1), with positive Hellinger overlap) gives
\[
 \sum_{v\in K_N\setminus\{0\}}\sum_{x\in G_m}
 |b(x+v;\tau)b(x;\tau)|
      \le C N^2 e^{-c_\tau m/\log(2N)}=:\epsilon_N(m)        \tag{5}
\]
uniformly on the fixed positive macro band. This tends to zero faster than any power of N. In particular every \(v\in K_N\setminus\{0\}\) has |C_m(v;τ)|≤ε_N(m)<1 for all sufficiently large N. Comparison with (4) and the evaluation lemma shows C_m(v;τ) is transcendental (and nonzero). The same holds for Re C_m(v;τ), since the real part on the real line is also an algebraic-coefficient exponential polynomial, equals 1 at bare, and has absolute bound ε_N(m). Thus the signed suppression is not an exact cancellation, even at the level of real part. No assertion about its imaginary part is made.

More generally let w_v≥0 be arbitrary real algebraic weights, not all zero, on any nonempty selected subset of \(K_N\setminus\{0\}\). The polynomial F(t)=∑w_v C_m(v;t) has F(0)=∑w_v>0, while |F(τ)|≤(max w_v) ε_N(m)<∑w_v. Hence F(τ) is transcendental; so is its real part by the same strict inequality. This permits N-dependent weights, no bound on algebraic degree/height. The full radical union is a special case. For arbitrary complex algebraic weights the weaker assertion F(τ)≠0 holds whenever their bare sum is nonzero; a transcendence conclusion then requires comparison of actual and bare value (not automatic for signed cancellations).

## 3. The actual retained distinct-geometric, nonradical signed sector

Let d(x) be the least L-period of x (a divisor of m). Let x∼y mean they lie on the same geometric orbit under L; at τ it is precisely the corresponding actual physical geometric orbit via the maintained structural conjugacy. Define the following finite exact algebraic-coefficient exponential polynomials, with ordered pair multiplicity and no independent phase average:
\[
 \begin{split}
 D_{\rm geo}(t)&=\sum_{x\sim y} b(y;t)\overline{b(x;t)},\\
 D_{\rm geo,K}(t)&=\sum_{x\sim y,\;y-x\in K_N}
                                    b(y;t)\overline{b(x;t)},\\
 R_{\rm rem}(t)&=\sum_{x\not\sim y,\;y-x\notin K_N}
                                    b(y;t)\overline{b(x;t)}.
 \end{split}                                                   \tag{6}
\]
There is no accidental root-vs-orbit normalization: at bare and actual τ, exact cyclic invariance of the W6 coefficient gives D_geo=∑_x d(x)|b(x)|², not merely ∑_x |b(x)|². This can be seen by grouping the exactly d(x) rooted partners on its geometric orbit, with the same amplitude by cyclicity. For other real t the definitions in (6) themselves suffice, without invoking geometric stationary representations.

Bare adjoint trace in the finite Weyl basis, using exact Egorov (odd trace source (10.1)), is the trace of the permutation induced by S^m on (Z/N)^2. Thus |p_m(0)|²=#ker(S^m−I mod N)=|K_N|: inverse L and S have the same fixed grid. By (1),(4) the complete outside-radical bare signed subtotal is exactly zero,
\[
              \sum_{v\notin K_N} C_m(v;0)=0.                  \tag{7}
\]
This equality does not assume each individual outside-radical autocorrelation vanishes. We need only the total.

At bare, (2) and cyclic invariance imply D_geo(0)=D_m^{-1}∑_x d(x). Proper period d divides m with d≤m/2, and D_d≪λ^d, so
\[
 0\le m-D_{\rm geo}(0)
       \le \frac{m\sum_{d\mid m,\ d<m}D_d}{D_m}
       \le C m^2\lambda^{-m/2}.                              \tag{8}
\]
For each lag 1≤j<m, a same-geometric pair y=L^j x with displacement in K_N satisfies (L^j−I)x=v for a prescribed v∈K_N. Each nonempty fiber of this homomorphism on G_m has cardinal |ker(L^j−I|_{G_m})|=D_gcd(j,m). Indeed the common fixed group of L^j and L^m is exactly that of L^gcd by integer Bézout and invertibility of L; gcd(j,m)≤m/2. Union over j and at most N² choices of v bounds the number of ordered same-orbit **distinct-root** pairs with displacement in K_N by C m N² λ^{m/2}. Repeated representations of a pair by several j only enlarge this upper bound. Each such pair at bare has amplitude 1/D_m by cyclic invariance (or (4)), and the diagonal contains exactly D_m pairs. Consequently
\[
          1\le D_{\rm geo,K}(0)\le1+C m N^2\lambda^{-m/2}.    \tag{9}
\]
The disjoint partition of the outside-K subtotal into same and different geometric orbits, combined with (7), gives the exact and asymptotic bare witness
\[
 \boxed{\ R_{\rm rem}(0)=-(D_{\rm geo}(0)-D_{\rm geo,K}(0))
         =-(m-1)+O((m^2+mN^2)\lambda^{-m/2}).\ }             \tag{10}
\]
In particular it is strictly negative on every clock of every fixed positive macroscopic band for all sufficiently large N, irrespective of bare resonances. This witness survives removing BOTH the entire arithmetic radical and the entire geometric diagonal, unlike merely comparing a bare large scalar revival with the full intensity. From §1, R_rem(τ)≠0 at every such clock; indeed if its value is algebraic it must equal the exact bare value R_rem(0). For every finite family of clocks on this band and nonnegative real algebraic weights not all zero, the weighted sum of R_rem(τ) is likewise nonzero, and if algebraic equals its strictly negative weighted bare value. The sign of the actual sum is NOT determined by this qualitative implication. Analytic extension to any other real coupling is only the exponential-polynomial definition; we apply the actual physical conclusion specifically at τ.

For completeness even the distinct-geometric cross before deleting the radical is nonzero at every canonical-band clock by the same witness argument. TRACE1458 gives the exact split cat scaling and 41-adic order ord(λ_+ mod41^s)=5·41^{s−1}; consequently |K_N| is 1 if 5 does not divide m, and otherwise 41^{2r}, r=min(n,1+v_41(m/5)), by the identical valuations of reciprocal eigenvalues minus 1. This follows from λ_+^5=1+2·41 mod41² and the odd-prime binomial lift; powers with unit exponent preserve valuation. For 5N/4≤m≤7N/4, every such 41^{2r} is either ≤N or ≥41N, and D_geo(0)=m+o(1) lies strictly between. Thus |p_m(0)|²−D_geo(0) is separated from zero by at least N/4−o(1), implying nonvanishing of |p_m(τ)|²−D_geo(τ) by §1. This bare separation is NOT an actual magnitude separation; (10) is the stronger relevant retained-sector statement.

## 4. Canonical relevance and exact finite nonattainment, not the limiting value

At actual τ the exact quantum modulus pressure TRACE1249 §§1,7 gives ∑|b(x;τ)|²=1+O(e^{-cm}) on the fixed macro band. The actual uniform pointwise amplitude and imprimitive deletion input maintained in TRACE1910 §1 gives ∑_{d(x)<m}|b(x;τ)|²=O(e^{-c'm}); alternatively bound count by ∑_{d|m,d<m}D_d and square amplitude by C exp[−(H−κ)m] with κ=3·10^10 τ<H/2. Hence
\[
 D_{\rm geo}(\tau)=m+O(m e^{-c''m}).
\]
The remaining arithmetic-radical distinct-geometric score has absolute bound (5) since it is a subset of nonzero radical pairs. The exact partition thus gives, for the literal w(t)=16(1−4|t−3/2|)_+²,
\[
 \boxed{\quad V_N=4+N^{-2}\sum_m w(m/N)R_{\rm rem}(\tau)+o(1) .\quad}       \tag{11}
\]
The 4 is the Riemann integral ∫t w(t)dt by symmetry and ∫w=8/3, and deleted errors are superpolynomial apart from the harmless Riemann error. Exactly this retained signed interference must tend to −4/3 for the canonical target. No replacement by a twist average has occurred: (6) is the ordered root subtotal at the actual zero characteristic.

On the other hand, at bare t=0, (10) gives
\[
             N^{-2}\sum_m w(m/N)R_{\rm rem}(0)\longrightarrow -4.
\]
The weights are rational at integer m,N. Therefore the ACTUAL normalized retained signed sum cannot be zero for sufficiently large N, nor exactly equal the algebraic number −4/3 at such finite N (more generally it cannot equal any algebraic value different from the exact bare weighted witness). If it converges to −4/3 it is eventually different from the bare weighted witness and hence transcendental for every sufficiently large dimension. This provides a rigorous necessary noncancellation of the genuine unmarked residual, not evidence against convergence to an algebraic limit. Qualitative transcendence supplies no uniform Euclidean lower bound, no sign transfer, no asymptotic value, and no full BGS/Sine₂ theorem.

Dependencies: exact odd native trace and deck formula ([odd trace and algebraic rigidity](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) §§7–10, 8.3; exact all-twist TRACE1242 §1); [physical arithmetic radical suppression](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md) (1); TRACE1458 41-adic bare spectrum; TRACE1249 and TRACE1910 §1; registered external EXT-POPESCU-2023 Theorem 3.2. Numerical and Lean controls below concern constituent finite algebra, bare integer counts and phase parity only, not Lindemann–Weierstrass formalization or the native macroscopic signed limit.
