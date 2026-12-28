# Diffuse-limit rigidity and atomicity for deterministic normalized reciprocal-Gamma weights

**Registry:** BGS-TRACE-2070. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**BGS-TRACE-2070 candidate, companion to TRACE-2069.** The law of auxiliary random cyclic-vector weights can be considered for any positive shape parameter, including the real, complex and quaternionic Dirichlet shapes \(1/2,1,2\). This result classifies the possibility of diffuse subsequential laws before making any claim about spectral universality. It extends TRACE-2069's critical shape \(a=1\) dichotomy to the finite-mean shapes \(a>1\) and to the strictly heavy-tailed shapes \(0<a<1\), where all subsequential limits are purely atomic. These are general deterministic-array results; no new microscopic BGS claim is made.

For each array let \(p_i>0\), \(\sum_i p_i=1\), and \(z_i\in\mathbb S^1\) be deterministic. Let \(G_i\) be independent rate-one Gamma variables of a fixed shape \(a>0\), with density \(x^{a-1}e^{-x}/\Gamma(a)\) on \(x>0\). Set
\[
 Y_i=G_i^{-1},\quad S=\sum_i p_iY_i,\quad
 \sigma=\frac{\sum_i p_iY_i\,\delta_{z_i}}{S},\quad
 \widetilde\sigma=R_\xi\sigma ,
\]
where \(R_\xi\) rotates all locations by a common independent uniform unit scalar (or take \(\xi=1\) for the unrotated version). Array sizes and labels are arbitrary; the sites need not be distinct. Put \(\eta=\max_i p_i\) and \(H=\sum_i p_i\log(1/p_i)\).

**Theorem.**

1. If \(a>1\), then any subsequential weak distributional limit of \(\widetilde\sigma\) that is non-atomic almost surely must be the uniform-rotation law of one deterministic non-atomic measure (a point mass at that measure without rotation). Along the convergent subsequence necessarily \(\eta\to0\). If along a subsequence \(\eta\ge\eta_0>0\), every distributional limit has an atom almost surely.
2. If \(a=1\), the same assertion holds with the diffuse necessity \(H\to\infty\) and the complementary atomic criterion \(H\le H_0\) along a subsequence, by TRACE-2069. Its deterministic concentration measure is the entropy-weighted measure, not necessarily \(\sum_i p_i\delta_{z_i}\).
3. If \(0<a<1\), every subsequential weak distributional limit of \(\widetilde\sigma\) is purely atomic almost surely, **without any condition at all** on the \(p_i\), the entropy, or the site array.

For each fixed shape \(a>0\), and each fixed reference law \(\mathcal L_*\) of circle probability measures that is almost surely non-atomic and satisfies \(\operatorname{Var}_{\mathcal L_*} |\int z\,d\mu|^2>0\), there exists a positive uniform separation in a fixed finite set of bounded continuous rotation-invariant observables:
\[
 X=|m_1|^2,\quad X^2,\quad
 B_r=\frac{r+2\sum_{j=1}^{r-1}(r-j)|m_j|^2}{r^2},
 \qquad m_j=\int z^j\,d\mu .
 \tag{1}
\]
Here \(r\) is one fixed integer depending only on the reference and the shape. Specifically the maximum among the three absolute expectation discrepancies is bounded below by \(c>0\), uniformly over all finite deterministic arrays. For \(0<a<1\) it suffices to use the single \(B_r\) observable, and the reference need only be almost surely non-atomic, without the variance hypothesis.

## 1. Finite-mean regime \(a>1\)

Direct integration and the elementary Gamma recursion from integration by parts give \(\mu_a=\mathbb E Y=\Gamma(a-1)/\Gamma(a)=1/(a-1)\). For arbitrary bounded deterministic tests \(|b_i|\le1\) and cutoff \(T\ge1\), write \(Y_i^0=Y_i\mathbf1_{Y_i\le T}\). Independence gives the centered complex mean-square bound
\[
 \mathbb E\left|\sum_i p_i b_i(Y_i^0-\mathbb EY^0)\right|^2
 \le \sum_i p_i^2\,T\mu_a
 \le \eta T\mu_a .
 \tag{2}
\]
The mean \(\mu_a\sum_i p_i b_i\) differs from the truncated mean by at most
\(\epsilon_T=\mathbb E[Y\mathbf1_{Y>T}]\to0\), by integrability. Also the expected absolute difference between the truncated and original sums is at most \(\epsilon_T\), irrespective of the array and the test. Consequently
\[
 \mathbb E\left|\sum_i p_i b_iY_i-\mu_a\sum_i p_i b_i\right|
 \le (\eta T\mu_a)^{1/2}+2\epsilon_T .
 \tag{3}
\]
This follows from Cauchy--Schwarz on the centered truncated sum. For example take \(T=\eta^{-1/2}\) when \(\eta\to0\); the bound tends to zero uniformly. In particular with \(b_i=1\), \(S\to\mu_a>0\) in probability, and division gives
\[
 \frac{\sum_i p_i b_iY_i}{S}-\sum_i p_i b_i\longrightarrow0
 \quad\text{in probability as }\eta\to0 ,
 \tag{4}
\]
with a uniform probability bound for all \(|b_i|\le1\). To see the uniformity of the quotient step, on \(S\ge\mu_a/2\) it is bounded by \(2/\mu_a\) times the sum of the two errors in (3) for the relevant test and for \(1\), while \(\mathbb P(S<\mu_a/2)\to0\) uniformly.

Thus on any subsequence with \(\eta\to0\), the weighted measure is asymptotically deterministic with reference \(\nu=\sum_i p_i\delta_{z_i}\). By compactness, pass to a further subsequence where these deterministic measures converge weakly to a deterministic \(\nu_*\). Formula (4) on finitely many trigonometric tests, followed by a summable Fourier-moment metric tail, gives convergence in probability to \(\nu_*\) without rotation. After uniform rotation the distance to \(R_\xi\nu_*\) still tends to zero in probability, because the Fourier-moment metric is invariant under a common rotation. Its limiting law is therefore exactly the common-rotation law of \(\nu_*\).

In the alternative regime \(\eta\ge\eta_0>0\), choose a deterministic maximizing label \(i_*\). Since \(\mathbb E S=\mu_a\), Markov gives, for any \(L,K>0\),
\[
 \mathbb P\!\left(\max_z \widetilde\sigma\{z\}
                 \ge \eta_0/(LK)\right)
 \ge 1-\mu_a/L-\mathbb P(G>K).
 \tag{5}
\]
Indeed the events \(S\le L\), \(G_{i_*}\le K\) imply that atom bound; use a union bound, not independence of these events. By choosing finite \(L,K\) large, the right side is arbitrarily close to one uniformly in the array. For each fixed positive threshold \(\delta\), the set \(F_\delta=\{\nu:\sup_z\nu\{z\}\ge\delta\}\) is weakly closed: choose a convergent subsequence of mass-\(\delta\) atom locations on the compact circle, apply Portmanteau to each closed neighborhood of their limit, then shrink. A positive supremum of atom masses is attained since their sum is at most one. Portmanteau for laws on the measure space and a countable union of positive atom thresholds now imply that every limit of measures with \(\eta\ge\eta_0\) has an atom almost surely, as in TRACE-2069. If a convergent subsequence has an almost surely non-atomic limit, it therefore must have \(\eta\to0\); otherwise a further subsequence with \(\eta\ge\eta_0\) contradicts that limit. The preceding concentration proof gives its deterministic-shape conclusion.

## 2. Infinite-mean regime \(0<a<1\): uniform atom survival

The tail of \(Y=1/G\) satisfies two-sided elementary bounds
\[
 c_a\min(1,u^{-a})\ \le\ \mathbb P(Y>u)\
 \le\ C_a\min(1,u^{-a})\qquad(u>0),
 \tag{6}
\]
for constants \(0<c_a\le C_a<\infty\) depending only on \(a\). Indeed integrate the Gamma density over \(0<x<1/u\). For \(u\ge1\), \(e^{-1}\le e^{-x}\le1\) there, giving constants \(e^{-1}/(a\Gamma(a))\), \(1/(a\Gamma(a))\) multiplying \(u^{-a}\); for \(u<1\), the probability is at least the integral up to 1 and at most one. This proves (6).

In this regime replace the ordinary entropy or mean denominator scale by
\[
 A=(\sum_i p_i^a)^{1/a},\qquad q_i=p_i/A,
 \qquad \sum_i q_i^a=1,\quad 0<q_i\le1 .
\]
Let \(Q=\sum_i q_iY_i=S/A\) and \(M=\max_i q_iY_i\). The claim is that \(Q\) is uniformly tight and \(M\) is uniformly bounded away from zero in probability as the lower threshold tends to zero. Precisely, for \(L\ge1\), \(0<t<1\),
\[
 \begin{split}
 \mathbb P(Q>L)&\le C_a\left(1+\frac1{1-a}\right)L^{-a},\\
 \mathbb P(M\le t)&\le
 \max\left\{\mathbb P(Y\le\sqrt t),
                  \exp(-c_a t^{-a/2})\right\}.
 \end{split}
 \tag{7}
\]

For the first line truncate each \(q_iY_i\) at \(L\). By (6), the probability that any exceeds \(L\) is at most
\(C_a L^{-a}\sum_i q_i^a=C_a L^{-a}\). The expected sum of the truncated terms is at most
\[
 \sum_i\int_0^L \mathbb P(q_iY_i>s)\,ds
 \le C_a\sum_i q_i^a\int_0^L s^{-a}\,ds
 = C_a L^{1-a}/(1-a).
\]
Here \(a<1\) makes the integral at zero finite. Markov at threshold \(L\), plus the truncation union, proves the first line in (7).

For the second line, if \(\max_i q_i\ge\sqrt t\), at the maximizing label
\[
 \mathbb P(M\le t)\le\mathbb P(Y\le t/q_{i_*})
                    \le\mathbb P(Y\le\sqrt t).
\]
If instead all \(q_i<\sqrt t\), then
\[
 \min\{1,(q_i/t)^a\}\ge(q_i/\sqrt t)^a .
\]
For \(q_i\ge t\) this uses \(q_i/\sqrt t<1\); for \(q_i<t\) it uses \(t<\sqrt t\). Summing and applying (6) gives
\(\sum_i\mathbb P(q_iY_i>t)\ge c_a t^{-a/2}\). Independence and the elementary bound \(1-x\le e^{-x}\) then give
\(\mathbb P(M\le t)=\prod_i[1-\mathbb P(q_iY_i>t)]\le e^{-c_a t^{-a/2}}\). This completes (7).

The right side of the second line tends to zero as \(t\downarrow0\) because \(Y>0\) almost surely; all bounds are uniform over the array. Since the largest label weight equals \(M/Q\), the largest atom of \(\widetilde\sigma\) is at least \(M/Q\) (possibly larger if locations repeat). Given any \(\epsilon>0\), choose finite \(L\) large and \(t>0\) small so that the two errors in (7) sum to less than \(\epsilon\). The union bound yields
\[
 \mathbb P\left(\sup_z\widetilde\sigma\{z\}\ge t/L\right)\ge1-\epsilon .
 \tag{8}
\]
The same closed-atom-set and Portmanteau argument as in section 1 proves almost sure atomic survival in every distributional limit. In fact one obtains the strictly stronger **pure atomicity** of every limit, by controlling the mass carried by finitely many labels uniformly.

For any \(s>0\), the same elementary tail integration as above gives
\[
 \mathbb E\sum_i q_iY_i\mathbf1_{q_iY_i\le s}
       \le C_a s^{1-a}/(1-a),\qquad
 \mathbb E\,\#\{i:q_iY_i>s\}\le C_a s^{-a}.
 \tag{9}
\]
Given \(\epsilon,\rho>0\), first choose \(t>0\) so small that
\(\mathbb P(Q<t)\le\mathbb P(M\le t)<\rho/3\), uniformly by (7). Next choose \(s>0\) small enough that the first bound of (9), divided by \(\epsilon t\), is less than \(\rho/3\). Finally choose a finite positive integer \(K\) with \(C_a s^{-a}/K<\rho/3\). Markov's inequality and the union bound show that with probability at least \(1-\rho\), simultaneously \(Q\ge t\), the small-label sum is at most \(\epsilon t\), and at most \(K\) labels exceed \(s\). The total normalized mass of those at most \(K\) large labels is at least \(1-\epsilon\). Repeated locations do not hurt the conclusion. Thus
\[
 \mathbb P\bigl(\exists x_1,\ldots,x_K:
          \widetilde\sigma\{x_1,\ldots,x_K\}\ge1-\epsilon\bigr)
 \ge1-\rho
 \tag{10}
\]
uniformly over all arrays.

For clarity, the event in (10) is a weakly closed subset of the probability-measure space for fixed \(K,\epsilon\). If a sequence of measures satisfies it and converges, pass to a subsequence of their \(K\)-tuples of locations converging coordinatewise on the compact circle, permitting repetitions. Every closed positive-radius neighborhood of the finite set of limiting locations contains all their tuple locations eventually. Portmanteau puts mass at least \(1-\epsilon\) on each such neighborhood of this finite set; shrink to the set itself. This gives the same event for the limit. The earlier one-atom argument is the special case \(K=1\).

Consequently every distributional limit of our random measures has, for each fixed \(\epsilon>0\), a finite set carrying mass at least \(1-\epsilon\) with probability one: for every \(\rho>0\) the fixed \(K=K(\epsilon,\rho,a)\) closed event inherits probability at least \(1-\rho\), and the increasing union over \(K\) has probability one. Intersect these events for a sequence \(\epsilon_j\downarrow0\). For each measure in that full-probability intersection, the union of its chosen finite sets is countable and has full measure. This proves pure atomicity almost surely, not merely survival of one atom. The theorem is unconditional and does not assume any regularity or diffuseness of the deterministic base locations.

## 3. Fixed observables separating every nondegenerate diffuse reference

The elementary expansion
\[
 B_r(\nu)=\iint \frac1{r^2}
       \left|\sum_{j=0}^{r-1}(z\bar w)^j\right|^2d\nu(z)d\nu(w)
 \tag{11}
\]
proves (1), bounds this continuous observable between zero and one and gives \(B_r\ge(\sup_z\nu\{z\})^2\). Its nonnegative integrand tends to zero off the diagonal, so \(B_r\to0\) for every non-atomic \(\nu\); hence \(\mathbb E_*B_r\to0\) for any almost surely non-atomic reference.

For \(a>1\) let \(v=\operatorname{Var}_*X>0\). Equations (3)--(4) for \(b_i=z_i\) imply, uniformly as \(\eta\to0\), that \(X\) differs in probability from the deterministic number \(|\sum_i p_i z_i|^2\) by a quantity tending to zero. As \(0\le X\le1\), the mean-square difference tends to zero uniformly as well (bound it by the square of a fixed error threshold plus the exceptional probability). Therefore choose \(\eta_0>0\) such that \(\operatorname{Var}X<v/2\) whenever \(\eta<\eta_0\). In that case at least one of the \(X,X^2\) expectation gaps is at least \(v/6\), since the variance difference is at most the second-moment difference plus twice the first-moment difference. When \(\eta\ge\eta_0\), choose \(L,K\) in (5) such that the right side is at least \(1/2\). Put \(\delta=\eta_0/(LK)>0\). Then \(\mathbb E B_r\ge\delta^2/2\) for every \(r\). Fix \(r\) large enough for \(\mathbb E_* B_r<\delta^2/4\). The minimum of \(v/6,\delta^2/4\) is the uniform gap claimed.

For \(a=1\) precisely the same finite-observable conclusion follows from TRACE-2069's entropy thresholds. For \(0<a<1\) choose a single \(\delta=t/L\) in (8) with probability lower bound \(1/2\), valid for *all* arrays. Apply the same \(B_r\) argument to obtain a positive one-observable gap, with no variance assumption. These are quantitative separations at a finite but potentially very large reference-dependent moment index; no effective estimate of \(r\) is needed.

## 4. Scope for deterministic spectra and circular ensembles

For a fixed simple unitary spectrum \(z_i\) with \(P(z)=\prod_i(z-z_i)\), let the auxiliary cyclic weights be Dirichlet with all shapes \(a\), i.e. \(w_i=G_i/\sum_jG_j\). TRACE-2068's finite interpolation and mirror identity are valid for *any* positive \(w_i\). They give dual mirror weights proportional to \((w_i |P'(z_i)|^2)^{-1}\), exactly the measure studied here with \(p_i=|P'(z_i)|^{-2}/\sum_j|P'(z_j)|^{-2}\). In particular original eigenphase spacings are unchanged. The complex Haar-vector case of the actual native map is \(a=1\), exactly TRACE-2069; other shapes are auxiliary mathematical choices and are not an assertion of a real or quaternionic antiunitary symmetry of the literal map.

For the circular beta reference, use Chhaibi--Najnudel, arXiv:1904.00578v3 (20 February 2025), doi:10.4171/JEMS/1700, section 1.2 and Theorem 2.1, Corollaries 2.3--2.5. Their reversed probability measure at \(\beta\ge2\) is normalized GMC with parameter \(\sqrt{2/\beta}\) and is almost surely non-atomic; its first Fourier coefficient squared modulus has \(\operatorname{Beta}(1,\beta/2)\) law, which has strictly positive variance. For the subcritical non-atomic assertion, a direct independent standard moment reference is Federico Bertacco, arXiv:2206.06982v2, Proposition 2.4 (printed p. 7), DOI:10.1214/22-EJP893: on finitely many local angular charts the Chhaibi--Najnudel field divided by \(\sqrt2\) has logarithmic covariance coefficient one, and its parameter is \(g=\sqrt{4/\beta}<\sqrt2\). For some \(q>1\) close to one the exponent \(\xi(q)=(1+g^2/2)q-g^2q^2/2>1\); a dyadic union bound and Markov/Borel--Cantelli show the maximal small-arc mass tends to zero almost surely. Normalization by its positive total mass preserves non-atomicity. In the critical case Chhaibi--Najnudel Corollary 2.4 explicitly gives non-atomicity. These properties of the reference (not a theorem about deterministic spectra) meet the hypotheses of section 3 for \(a=\beta/2\ge1\). Therefore no deterministic simple support sequence with only auxiliary symmetric Dirichlet shape \(\beta/2\) weights and a common uniform rotation can reproduce this entire macroscopic reversed circular beta law, and a finite fixed set of moment observables uniformly separates it. By the finite CMV moment correspondence, the same statement applies to suitably many fixed initial mirror coefficients jointly, with the exact terminal phase adjustment.

For \(\beta<2\), Corollary 2.4 of that paper states that the reversed circular beta limit is atomic. The unconditional pure-atomicity result above is thus compatible with it and does **not** exclude that reference or identify the atomic limit. The paper's GMC identification is only asserted for \(\beta\ge2\) and no supercritical equality is used. Neither the general reciprocal-Gamma results nor these contextual comparisons claim the local spacing law of a deterministic spectrum, microscopic Sine-beta universality, the native weighted form factor or actual fixed-coupling BGS. All probabilistic estimates in sections 1--3 use only elementary Gamma density integrals, independent summation/truncation, the compactness of the circle and the usual weak convergence of probability measures.
