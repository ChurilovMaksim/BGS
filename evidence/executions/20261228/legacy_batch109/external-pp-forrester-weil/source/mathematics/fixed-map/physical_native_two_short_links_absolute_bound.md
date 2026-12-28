# Two short links of an interleaved reconnection: an absolute Heisenberg bound

**BGS-TRACE-594 (scoped).** Based on [the classical two-encounter theorem](physical_native_two_encounter_gibbs_bound.md). Scope: an upper bound for a subset of the original rooted geometric trace-pair expansion. It uses no cancellation. It is not a form-factor asymptotic or a Sine₂ result.

## 1. Claim and multiplicity convention

Use the fixed physical \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), \(\tau=10^{-80}\), and eigenbasis quotient sup norm of that note. Take odd \(N\to\infty\), \(a_*N\le m\le b_*N\) with \(0<a_*<b_*<\infty\). Write \(\beta(p)\) for the actual odd geometric sector indexed by a **root** \(p\in{\rm Fix}F^m\), not by an unrooted orbit; a common phase is irrelevant. Set \(\delta=R N^{-1/2}\) with \(0<R<\infty\) fixed. Fix \(K<\infty\).

Take cyclic cuts \(A<B<C<D<A+m\), and set
\[
 k=B-A,\qquad \ell=D-C,\qquad 1\le k,\ell\le K\log N .
\]
Assume the two exterior gaps \(C-B,A+m-D\) are each at least \(\epsilon m\) for a fixed \(\epsilon>0\). In fact a sufficiently large multiple of \(\log N\) suffices, as shown below. Let \(p_i=F^i p\). Keep schedules and roots satisfying
\[
 d(p_A,p_C)\le\delta,\qquad d(p_B,p_D)\le\delta,
 \tag{1}
\]
and, only when \(k=\ell\), impose
\[
 \max_{0\le i\le k} d(p_{A+i},p_{C+i})>2\delta.
 \tag{2}
\]
Any larger excluded close-pass tolerance is allowed. In another fixed metric insert the fixed norm-equivalence factors in (2). The removed equal-length same-shadow contribution has no estimate here.

Write \(W=[A,B),\ X=[B,C),\ W'=[C,D),\ Z=[D,A+m)\) for the four strings of points of \(p\). The double swap \((AC)(BD)\) produces the cyclic pseudoword \(W Z W' X\), considered up to choice of root. Let \(q=q(p,A,B,C,D)\) be its unique nearby true periodic shadow, rooted for example at the beginning of \(W\). All rotations \(F^j q\) with \(0\le j<m\) are allowed, even if some are duplicates.

For fixed \(k,\ell\), one has
\[
 \sum_{\mathrm{schedules\ with\ } k,\ell}
 \ \sum_{\substack{p\in{\rm Fix}F^m\\(1),(2)}}
 \ \sum_{j=0}^{m-1}
      |\beta(p)\overline{\beta(F^jq)}|
  \ \le C m^3\delta^4 = O_{a_*,b_*,R}(N).
 \tag{3}
\]
The inner restriction (2) is understood only for equal lengths. Summing over the \(O_K((\log N)^2)\) ordered lag pairs gives \(O(N(\log N)^2)\). The same bounds hold if one requires both endpoints primitive and on distinct orbits, or keeps only selected schedules or ordered pairs. If each pair is counted once rather than with all the displayed descriptions, its absolute subtotal cannot increase. Moreover, in the distinct-orbit version no separate check of (2) is needed: when the two lengths agree and the short pieces stay within twice the endpoint radius throughout, the shadow of the swapped pseudoword is exactly a rotation of the source. The argument is given in Section 5.

For fixed \(k,\ell,A,C\), an intermediate assertion is
\[
 \sum_{p:\,(1),(2)}|\beta(p)|^2\le C\delta^4.
 \tag{4}
\]
This is a genuine positive bound on the unaveraged sector coefficients. Total variation error merely \(O(N^{-1})\) against arbitrary bounded tests would **not** justify (4); we use a relative comparison and a cylinder enlargement.

## 2. Source inputs and their exact strength

Put \(\phi=\log\|DF|_{E^u}\|\) in the eigenbasis metric. The classical coding is the genuine mixing Markov code to the physical torus, with Gibbs state for \(-\phi\) and pressure zero, projecting to normalized area. See [weighted periodic equidistribution](weighted_periodic_equidistribution.md), §§3–5, and [Parry and Pollicott](https://www.numdam.org/item/AST_1990__187-188__1_0/), chapters 1–3 and Appendix III. The cited repository proof (5.5) gives an absolute \(O(e^{-c m})\) difference between the geometric and symbolic \(e^{-S_m\phi}\)-weighted periodic sums for any bounded mark of sup norm at most one. A mark may depend on many dates: regard it as a bounded function of the root. This correction includes geometric periodic points all of whose symbolic lifts have larger period. The source written for the forward map also applies to the inverse by using the reversed coding and the identical full-period unstable products in dimension two. Equivalent Hölder gauge changes do not affect a periodic sum. No boundary multiplicity is silently ignored.

For all roots in the above band the actual geometric amplitude obeys
\[
 |\beta(p)|^2=e^{-S_m\phi(p)}(1+O(m/N^2+e^{-cm}))
             =e^{-S_m\phi(p)}(1+O(N^{-1}))
 \tag{5}
\]
**pointwise relatively**, including nonprimitive roots. This follows from [the physical primitive-diagonal expansion](physical_primitive_diagonal_phase_modulus_joint_20261208.md), §1 and its [Gaussian source](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md) (4.8), (5.11), (6.1), (8.6)–(8.7), (9.5). In detail the rank-one product is \(\lambda^{-m/2}\prod_i\gamma_h(p_i)\) up to a phase, \(h=(2\pi N)^{-1}\); the transverse trace is exponentially small relative to this product since \(|\gamma_h|\ge1-0.0002\). The pointwise log squared modulus differs from its \(h=0\) value by \(O(h^2)\); the sum of the \(h=0\) terms, including \(-m\log\lambda\), is \(-S_m\phi(p)\). These all-time source estimates apply on any fixed compact Heisenberg band, not just the illustrative \(N<m<2N\) band. No stronger exact assertion about quantum pressure is needed.

## 3. A relative cyclic block lemma

For clarity the proof uses the true real transfer potential, not a growing finite approximation of the potential itself. On the primitive finite-alphabet code pass from the two-sided Hölder \(-\phi\circ\pi\) to a cohomologous future potential \(f\), and normalize with the positive eigenfunction. Thus \(\mathcal L1=1\), \(\mathcal L^*\nu=\nu\) for the future Gibbs measure, periodic sums are unchanged, and
\[
 \mathcal L v(x)=\sum_{\sigma y=x}e^{f(y)}v(y),\qquad
 \|\mathcal L^n v-\nu(v)1\|_\infty\le C q^n\|v\|_\theta
\]
for a fixed symbolic Hölder norm and \(0<q,\theta<1\). This is the ordinary spectral gap of the normalized mixing Ruelle operator. For a length-\(u\) word \(P\),
\[
 \|\mathcal L^u 1_{[P]}\|_\theta\le C\nu[P].
 \tag{6}
\]
In fact its value is \(1_{\rm adm}(Px)e^{S_u f(Px)}\). On allowable tails its log oscillation is bounded, and for tails sharing \(j\) initial symbols the log difference is \(O(\theta^j)\) by summing \(u\) geometric variations, after taking \(\theta\) sufficiently weak. Allowable tails form a union of one-symbol cylinders of mass uniformly bounded below. Integrating gives (6), including the cross-boundary estimate when the tails have no common first symbol. Summing (6) by positivity, for each nonnegative length-\(u\) cylinder function \(h\) and \(n\ge u\) we get
\[
 \mathcal L^n h(x)=\nu(h)(1+O(q^{n-u}))
 \quad\text{uniformly in }x.
 \tag{7}
\]
There is no dimension factor or inverse word probability.

Take two blocks of lengths \(u_1,u_2\) occupying disjoint intervals of the cyclic word of length \(m\), with at least \(d\) unspecified symbols between them in each direction. Rotate their starts to \(0,n_1\) and write \(n_2=m-n_1\). Thus \(n_i-u_i\ge d\). For any pair of specified cylinder indicators \(h_1,h_2\), let \(j=\lfloor d/2\rfloor\ge1\). Pick one admissible future \(z_w\in[w]\) for each length-\(j\) word. Consider
\[
 \sum_{|w|=j}
 [\mathcal L^{n_2} M_{h_2}\mathcal L^{n_1}
       (h_1 1_{[w]})](z_w).
 \tag{8}
\]
Each predecessor starts with \(w\) and, after \(m\) symbols, continues with \(z_w\); the initial \(m\) symbols close uniquely to a rooted periodic future. Conversely each rooted periodic code chooses exactly its own \(w\) and exactly one predecessor. The two futures agree through \(m+j\) symbols, so marks are exact and weights agree to a multiplicative factor \(\exp O(\theta^j)\), not \(1+O(m\theta^j)\): sum the geometric distortion over the \(m\) clocks. In (7) the first length is \(\max(u_1,j)\), leaving at least \(d-j\) free symbols. The second application of (7) is legitimate by positivity: sandwich the first output between constants times \(\nu(h_1 1_{[w]})\), multiply by \(h_2\), and propagate. Summing over \(w\) proves
\[
 \sum_{\sigma^mz=z} e^{S_m f(z)}h_1(z)h_2(\sigma^{n_1}z)
 =\nu(h_1)\nu(h_2)(1+O(q^{d-j}+\theta^j)).
 \tag{9}
\]
For an arbitrary union of block pairs the same relative comparison follows by summing atom estimates, regardless of how many atoms there are. For \(s\) cyclically separated blocks the identical argument has multiplicative factor \(\exp O(\theta^j+s q^{d-j})\) for large \(d\).

## 4. Coupling of the entire short pieces and the equal-lag buffer

Choose an integer \(b\asymp\log N\) so agreement on \([-b,b]\) in the two-sided code forces distance at most \(\delta/8\) in physical coordinates. This follows from Hölder coding, or (5) of the classical note applied to a sufficiently fine Markov partition. Pad the intervals \([A,B]\), \([C,D]\), **both endpoints included**, by \(b\) symbols on each side. The lengths are \(k+2b+1,\ell+2b+1\), and the free gaps are \(C-B-2b-1\) and \(A+m-D-2b-1\). They tend to infinity under the macroscopic hypothesis; it suffices to have both gaps bounded below by a sufficiently large constant, since only a relative upper bound is needed. Thus the original exterior gaps need only be at least \(2b+1+d_0\) for a fixed large \(d_0\).

Take the union of all padded word pairs which are realized by at least one symbolic periodic point meeting (1) and, where required, (2). Under independent stationary two-sided code samples on those two blocks, take the physical projections \(x,y\) at their first marked dates. They are independent with law \(m_0\otimes m_0\) before imposing the word restrictions. For samples in the union, the whole pieces \(x_i\) and \(y_i\) are within \(\delta/8\) of the two corresponding pieces of a realizing root at every date, including the endpoints. Hence
\[
 d(x,y),d(x_k,y_\ell)\le5\delta/4.
\]
If \(k=\ell\), then \(\max_{0\le i\le k} d(x_i,y_i)>7\delta/4\). This is strictly larger than the enlarged endpoint radius \(5\delta/4\), so the excluded case of the classical note cannot occur. Its theorem gives \(O(\delta^4)\) for the independent probability. Apply (9), then the absolute coding-boundary correction \(O(e^{-c m})\), and the pointwise relative upper bound (5). This proves (4). It would be insufficient to approximate only the four endpoints to infer the equal-lag exception.

## 5. True reordered sector size and counting

Let \(z_i\) be the cyclically reordered sequence \(WZ W'X\). At the four joins its errors \(Fz_i-z_{i+1}\) have norm at most \(\delta\) in small lifts by (1); all other errors vanish. On an \(m\)-cycle the inverse of \(\xi_{i+1}-L\xi_i\) in the sup norm costs at most \((1-\lambda^{-1})^{-1}\), by the two geometric series in the eigenbasis. The nonlinear remainder \(F(z_i+w_i)-F(z_i)-Lw_i\) on lifts has Lipschitz constant below \(10^{-70}\). Applying the cyclic inverse to the defect plus this remainder gives a contraction and the unique nearby shadow \(q_i=z_i+w_i\), with \(\sup_i|w_i|\le2\delta\). This argument works at every length, even when some of the strings have a single site.

On each of the four unbroken strings of length \(h\), the two point sequences follow \(F\) from its first point to its last. The cone estimate (5) of the classical note gives
\[
 |w_{i+j}|\le2\delta\max(5^{-j},5^{-(h-1-j)})\qquad (0\le j<h).
\]
Thus for any fixed Hölder exponent \(\gamma>0\) of \(\phi\),
\(\sum_i |w_i|^\gamma=O_\gamma(\delta^\gamma)\). Each site of \(p\) occurs exactly once in the reordered sequence. Consequently
\[
 |S_m\phi(q)-S_m\phi(p)|\le C\delta^\gamma,\qquad
 \frac{|\beta(F^j q)|}{|\beta(p)|}=1+O(\delta^\gamma+N^{-1})
 \tag{10}
\]
uniformly over the rotations. This uses (5) at both roots and the cyclic invariance of the classical sum, not a comparison of their phases.

When the two short pieces have equal length and (2) fails, the reordered sequence \(W Z W' X\) is pointwise within \(2\delta\) of the source cycle rooted at \(C\), whose word is \(W' Z W X\). Its true shadow lies within \(2\delta\) of the reordered sequence. The two exact cycles therefore remain within \(4\delta\) for the full period, hence at all integer times. Expansivity identifies them exactly for large \(N\). Therefore restricting to pairs on distinct orbits automatically removes the synchronous equal-lag pass, with no change to the stated upper bound.

For fixed \(k,\ell\) there are at most \(m^2\) schedules: choose \(A\bmod m\) and the position of \(C\) in that cycle, with \(B,D\) determined. For each such schedule the sum over rooted \(p\) is already present in (4). The target has at most \(m\) rotations. Equations (4) and (10) therefore give \(C m^2 m\delta^4\), as claimed. Do not multiply by another \(m\) for source rotations. The proof deliberately permits duplicate descriptions; it does not produce a signed coefficient by counting them.

## 6. Limits

The estimate reaches the order of the unnormalized CUE ramp per fixed lag pair, not a little-o bound at that scale. Its aggregate over both short lags has two logarithms. A larger cutoff \(R=O(\sqrt{\log N})\) applied as a hard indicator adds the \(R^4\) loss; a Gaussian integral can instead be bounded by dyadic or layer-cake summation if the same equal-lag exclusion buffer is maintained at each relevant radius. The equal-length near-shadow sector is absent for distinct orbits by expansivity; its marked multiplicities, the signs of the surviving products and the total coherent form factor are separate questions. No Lean formalization of the analytic comparison or spectral asymptotic is supplied.
