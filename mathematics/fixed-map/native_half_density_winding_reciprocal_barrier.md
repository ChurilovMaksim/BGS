# Actual half-density winding decoder and the reciprocal-weight obstruction

**Registry:** BGS-TRACE-1921. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Tenth-wave actual theorem.** The previous normalized squared-energy decoder can be extended to the actual normalized absolute half-density law, by proving that every nonzero-temperature classical equilibrium of the literal structural unstable potential has trivial torus translation stabilizer, and transferring the actual mixed-denominator affinity argument to that equilibrium. In particular for generic clocks the full complex W6 winding coefficient array loses only a superpolynomial fraction of its raw absolute mass through within-fibre interference. Its counting ell¹ norm has the native positive half-density pressure exponent, and reciprocal square-root energy weights cannot be approximated in absolutely summable Fourier norm below that exponent, even on any restriction capturing a positive fraction of the raw absolute mass. This is an actual phase-preserving amplitude law and an actual obstruction to a specific deannealing strategy, not an alternative artificial phase assignment or a proof concerning the unweighted fixed pin.

## 1. The native temperature equilibria have trivial translation stabilizer

Use the actual fixed structural cat \(L=S^{-1}\), \(H_*=\log(3+2\sqrt2)\), its true pressure-zero classical Hölder log modulus potential \(p_0\) of TRACE1249 in the structural coordinates, with periodic sums equal the negative unstable log multipliers of the literal map. This potential is not cohomologous to a constant: actual protected fixed point multipliers differ, as in the maintained strict physical pressure gap (FM-006, TRACE1307 and native_holonomy_subcritical_multiplicativity_and_critical_curvature.md §2). For any fixed nonzero real q let \(\mu_q\) be the unique Hölder Gibbs equilibrium of \((q/2)p_0\) for L. In particular \(\mu_2\) is the pullback of physical area and \(\mu_1\) the physical half-density equilibrium. The actual area equilibrium has nonzero Fourier coefficients at the two independent integer basis modes e_1,e_2 (physical_affine_normalizer_partner_suppression_20261202.md §1); thus its torus translation stabilizer is trivial.

We claim \(\mu_q\) has trivial translation stabilizer for **every** fixed \(q\ne0\). Here is an argument avoiding any perturbation derivative of the temperature. Let \(S_q=\{v\in\mathbb T^2:(T_v)_*\mu_q=\mu_q\}\), with \(T_v(x)=x+v\). It is a closed subgroup by weak continuity of translations, and invariant in both directions under L since \(\mu_q\) is L-invariant. A closed subgroup of the two-torus has identity component a subtorus (equivalently, it is the annihilator of its integer annihilator lattice, by torus character duality). A one-dimensional identity component would have a rational tangent line invariant under L, which is impossible since L has irreducible characteristic polynomial \(t^2-6t+1\). If the component is the whole torus then \(\mu_q\) is Haar. That is impossible: Haar is the equilibrium for zero potential on the mixing linear cat, and a common Gibbs equilibrium for zero and the nonzero scalar multiple of p_0 would imply equal periodic sums up to pressure on every fixed orbit, by comparing Gibbs cylinder masses along repeated copies of that orbit. The unequal protected multipliers forbid this. Thus S_q is finite.

For any v∈S_q choose k≥1 with \(L^k v=v\), since L permutes the finite subgroup. The toral map \(T_v\) commutes with \(L^k\), which is mixing. On this map, \(\mu_q\) is the equilibrium of \((q/2)S_kp_0\), and by translation invariance also of its translated potential (with the same pressure, by the commuting conjugacy). To verify the implication between different temperatures rigorously, use one fixed Markov coding of the mixing map \(L^k\) for both Hölder potentials. Their common geometric equilibrium has the same lifted Gibbs equilibrium (the Markov coding is almost-everywhere an isomorphism for Gibbs measures, as in the maintained weighted-periodic theorem §3). Comparing the two Gibbs estimates along any common cylinder shows that their periodic/base pressure-normalized Birkhoff sums differ by a uniformly bounded quantity **for all word lengths and coded points**; the constants may depend on q,k,v. The pressures agree exactly, so dividing by q/2 proves that the Birkhoff sums of \(S_k p_0\) and \((S_k p_0)\circ T_v\) differ only by a bounded amount for all words. The two latter potentials also have equal pressures (again the commuting conjugacy). Hence the Gibbs measure for \(S_k p_0\) satisfies the Gibbs cylinder estimates for its translated potential; uniqueness on the fixed mixing coding yields the same measure. Equivalently a common Gibbs law implies cohomology by periodic comparison and Livšic, after which division by the nonzero temperature gives the same conclusion. Its geometric pushforward is \(\mu_2\); the equilibrium for the translated potential is its transported law (sign of v immaterial). Thus \(T_v\) preserves \(\mu_2\), forcing v=0 by the actual nonzero basis Fourier anchors. This proves the claim without requiring explicit first-order Fourier response of \(\mu_1\).

It follows that the set of integer frequencies with nonzero \(\widehat\mu_q(k)\) generates the entire integer lattice: otherwise the subgroup of the torus annihilating the generated proper subgroup would contain a nonzero translation preserving all Fourier moments, hence the measure. For each fixed q≠0, choose a finite list of such frequencies generating \(\mathbb Z^2\) (subgroups of the finitely generated lattice are finitely generated). In particular there is a strictly positive constant, depending on q and the fixed pin, such that
\[
 \max_{\ell}|\widehat\mu_q(k_\ell)(1-e^{-2\pi i k_\ell\cdot v})|\ge c_q
                    \quad\text{whenever }d_\infty(v,0)\ge1/8.\tag{1}
\]
Indeed simultaneous vanishing forces v=0, and the indicated closed set is compact. This step requires q≠0; the uniform counting temperature q=0 has Haar equilibrium and cannot share this positive Hellinger mechanism.

## 2. Positive half-density affinity at arbitrary small-denominator shifts

Now take q=1 only. Put \(\psi=p_0/2\), \(P=P_L(\psi)>0\), true physical half-density weights
\[
        p_{1,m}(x)=|b_m(x)|/Z_{1,m},\qquad
        Z_{1,m}=\sum_{x\in G_m}|b_m(x)|.
\]
The actual literal W6 relative modulus formula in TRACE1249 §1 gives \(|b_m(x)|=e^{S_m\psi(x)}(1+O(m/N^2+e^{-cm}))\) uniformly on every compact positive Heisenberg band (use the pressure potential difference p_h−p_0=O(N^-2) and the exponentially small relative complement). The maintained half-density pressure normalization of TRACE625 (W7) and its cited global assignment gives \(Z_{1,m}=e^{Pm}(1+O(1/N))\). In particular this exact positive probability is uniformly comparable to the classical half-density periodic Gibbs law \(\pi_{1,m}(x)\propto e^{S_m\psi(x)}\). The true primitive restriction removes a vanishing exponential proportion of this absolute mass, since the total absolute imprimitive mass is O(1) from TRACE1132. Conjugation and character multiplication preserve this positive law.

For v∈G_m let \(\sigma_m(v)\) count nonzero centered-carry digits of its linear orbit, as in the maintained physical_arithmetic_radical_suppression_20261204.md. Each nonzero digit forces at least one of its two neighboring centered positions to have norm ≥1/8, so at least \(\sigma_m(v)/2\) dates have this property. By (1), at each such date some fixed member of the finite anchor list for \(\mu_1\) gives a definite Fourier-center discrepancy between the original and v-translated distributions. Pigeonhole to one fixed anchor on a definite fraction of these dates, then greedily thin the dates to the fixed Gibbs separation (also around the cyclic seam). The total retained count is \(\gg\sigma_m(v)\). For this list the real statistic of the shifted and unshifted orbit uses coefficients
\[
 d_j=\widehat\mu_1(k)(1-e^{-2\pi i k\cdot L^jv}),\qquad
 T(y)=\operatorname{Re}\sum_j\overline{d_j}e(-k\cdot L^j y)
\]
with the Fourier sign fixed by \(\widehat\mu_1(k)=\int e(-k\cdot y)d\mu_1(y)\) and e(t)=exp(2πit). The reference centers differ by the sum of |d_j|², proportional to the retained count, as in the original support-sensitive proof.

For precision about changing the Gibbs equilibrium: the separated-time concentration lemma used in [affine normalizer partner-suppression proof, §3](physical_affine_normalizer_partner_suppression_20261202.md) applies verbatim to the fixed Hölder potential \(\psi-P\) with its fixed equilibrium \(\mu_1\). Its proof uses normalized one-sided transfer, uniform relative cylinder mixing for separated finite windows, and padded disjoint cylinders dominating periodic weights at pressure zero; subtracting P supplies that pressure-zero normalization. All three are the same fixed mixing code and Hölder Gibbs arguments from the maintained weighted-periodic theorem, with constants now depending on \(\mu_1\). The classical periodic normalization is comparable to e^{Pm}, as above. The bounded Fourier observables and deterministic coefficients remain uniformly Lipschitz. Thus the original proof of opposite wrong tails for T at the midpoint applies to this equilibrium with its own constants; Cauchy--Schwarz on the two halves gives the **normalized half-density Hellinger bound**
\[
    W^{(1)}_m(v):=\sum_{x\in G_m}\sqrt{p_{1,m}(x)p_{1,m}(x+v)}
                    \le C e^{-c\sigma_m(v)} .               \tag{2}
\]
For bounded retained counts increase C. The comparison of exact W6 positive weights to their classical law has uniformly bounded relative factors on the band, including actual primitive normalization, so (2) also holds when p_1 is the genuine primitive probability set zero elsewhere. No use of area Fourier coefficients as if they were half-density Fourier coefficients has occurred.

The rest of the mixed-denominator proof in [arithmetic radical-suppression proof, §2](physical_arithmetic_radical_suppression_20261204.md) is pure arithmetic. For all v with order at most R, a block of t=2J centered digits, with 5^J>3R², uniquely determines the point; none of the nonzero points has the zero block. When \(Q_0=\lfloor m/t\rfloor\ge1\), split into that many disjoint blocks and use generalized Hölder and the bounded alphabet of 80 nonzero digits. By (2) this gives
\[
    \sum_{\substack{v\in G_m\setminus0\\\operatorname{ord}(v)\le R}}
       W^{(1)}_m(v)
          \le C[(1+80e^{-cQ_0})^t-1].                       \tag{3}
\]
If \(\log R=O(N/\log^2(2N))\), uniformly for m∼N, then \(Q_0\gg\log^2N\) and (3) is O_D(N^{-D}) for every D. This is the half-density counterpart of the actual squared-energy affinity input, not a phase cancellation assumption.

## 3. Absolute-weight decoder for generic winding coefficients

Use any fixed r,s, fixed generic independent Heisenberg tuple of the seventh-wave theorem (pairwise gcd≤N/log²N), its arbitrary nonzero bounded monomial columns C_j, common finite carrier and addition map A, root product X and actual signed arrays f_j. Write \(w_j=|f_j|\), \(Z_j=\sum w_j\), \(p_1(x)=\prod_j w_j(x_j)/Z_j\) and \(\zeta(x)=\prod_j f_j(x_j)/w_j(x_j)\) on its positive support. The exact subgroup containment \(K=\ker A\subset\prod_jK_j\), with each |K_j| and the orders of its elements at most exp(O(N/log²N)), follows from the same gcd annihilators in that theorem. Applying (3) and normalizing the product, we obtain
\[
    E_N^{(1)}=\sum_{v\in K\setminus0}\sum_x
                  \sqrt{p_1(x)p_1(x+v)}
       \le\prod_j(1+\sum_{v\in K_j\setminus0}W^{(1)}_{m_j}(v))-1
       =O_D(N^{-D})                                         \tag{4}
\]
for every fixed D. Here (2)–(3) apply to the law chosen at each slot, full or genuine primitive. Choose the maximum-p_1 representative d_1(eta) in each attained fibre. By the same ordered-pair inequality as for the energy decoder, the product probability outside the chosen representatives is at most E_N^{(1)}/2. The actual W6 winding coefficient is
\[
 S_\eta=(\prod_jZ_j)\sum_{Ax=\eta}p_1(x)\zeta(x).
\]
Consequently the **complex counting-ell¹** relative decoding error satisfies
\[
 \boxed{\quad
   \sum_\eta\left|\frac{S_\eta}{\prod_j Z_j}
                 -p_1(d_1(\eta))\zeta(d_1(\eta))\right|
                    \le E_N^{(1)}/2.\quad}                 \tag{5}
\]
At zero denominator points choose any phase since its weight is zero. This phase-preserving estimate is stronger in its norm than the energy decoder but explicitly relative to the exponentially large original absolute half-density product. Applying the triangle inequality and the decoder's lost mass gives
\[
        1-E_N^{(1)}\le\frac{\sum_\eta|S_\eta|}{\prod_j Z_j}\le1.
                                                                  \tag{6}
\]
Thus at generic clocks essentially *none of the available absolute amplitude mass is lost inside the winding fibres*. The physical coherent interference responsible for small unmarked traces must instead occur between distinct winding offsets. This is not a reconstruction of the raw signed pin from the decoder: multiplying the small relative decoding error by the huge half-density factor is not controlled absolutely here.

All statements remain true for the growing distinct nearby-calendar blocks of the ninth growing-calendar theorem, with its exact bound on the cross-period gcd sum O(N^{1−epsilon/2}), order ceiling exp(O(N^{1−epsilon/2})) and the stretched-exponential error C exp(−cN^{epsilon/2}) in (3). The product factor has s≤N+1 terms so all such growing factors are absorbed as in that proof. For the entropy scale of the next section we state fixed s; this growing extension is only of relative (5)–(6).

## 4. A rigorous actual reciprocal-weight lower bound for pin reconstruction

For the squared winding intensity R of the seventh-wave theorem, R(eta)=|S_eta|²/T, \(T=\sum_\eta |S_\eta|^2=1+O_D(N^{-D})\). Define \(G(\eta)=R(\eta)^{-1/2}\) where R>0 and arbitrary zero value elsewhere. Let \(m_\Sigma=\sum_j m_j\). By (6), the actual half-density pressure normalization (also after primitive restriction) and fixed s,
\[
  \boxed{\quad \mathbb E_R G
       =\sum_\eta\sqrt{R(\eta)}
       =\frac{\sum_\eta|S_\eta|}{\sqrt{T}}
       =e^{P m_\Sigma}(1+O(1/N)).\quad}                     \tag{7}
\]
The physical stochastic angle phase law at q=2 uses this R, whereas the unweighted coherent signed value is exactly \(\sqrt{T}\,\mathbb E_R[G\,z_s]\). For every mask or approximate reciprocal D with finite character Fourier norm bounded by \(e^{(P-\delta)m_\Sigma}\), fixed δ>0, the elementary Wiener evaluation inequality \(\|D\|_\infty\le\|D\|_{\mathcal A}\) and (7) imply
\[
       \mathbb E_R|G-D|
              \ge\mathbb E_R G-\|D\|_\infty
              \ge (1-o(1)) e^{P m_\Sigma}.                 \tag{8}
\]
This even applies after restricting the proposed approximation to any winding set Ω (data dependent if desired) capturing a fixed fraction α>0 of actual absolute amplitude mass, meaning \(\sum_{\eta\in\Omega}|S_\eta|\ge\alpha\sum|S_\eta|\); its lower bound for \(\mathbb E_R 1_\Omega|G-D|\) is \((\alpha-o(1))e^{P m_\Sigma}\). In this sense a restriction omitting only negligible raw absolute weight cannot make the necessary reciprocal test a low-Wiener-norm approximation. This follows for the literal positive amplitude law, not for artificial arrays.

The exact half-pressure P is strictly between \(\chi/2\) and \(H_*/2\), by the variational principle and strict nonconstant-potential pressure convexity: \(\mu_2\) is a trial law giving χ/2 at p0/2; equality would force it to be the equilibrium both at p0 and at p0/2, hence p0 cohomologous to constant by the same Gibbs comparison of periodic sums, impossible. Strict upper bound is the midpoint pressure inequality between 0 and p0. Moreover the actual Wiener modulus lower bound of TRACE625 W4–W6 used in the ninth result yields \(P\ge H_*/2-.00021\), simply by counting all roots of uniform modulus at least exp(−(H_*/2+.00021)m). Thus the absolute q=2 harmonic Fourier estimate of the ninth result for a fixed phase harmonic, on a generic product before the small decoder error, has exponential margin \(H_*/2-3(.00021)<P\); its available suppression by itself cannot pay the norm scale needed in (8). This does **not** preclude a stronger actual oscillatory estimate at those large Wiener norms, or a method exploiting signed errors rather than their raw absolute size.

Consequently normalized energy phase equidistribution, even with its arbitrary bounded low-complexity winding masks, cannot simply be turned into the original coherent value by approximating the reciprocal intensity in absolutely summable Fourier norm below the actual half-pressure exponent. Formula (7) is the sharpened actual required scale; no unweighted fixed-pin estimate follows from it. The entire signed sum across distinct offsets remains unresolved. In particular the equal-clock opposite-sign canonical pair is outside the distinct/generic clock hypothesis, and neither its 8/3 limit nor weak Sine₂ is claimed.

**Dependency boundary.** Maintained native ingredients: exact periodic modulus/pressure TRACE1249, half-density normalization TRACE625 and primitive absolute repeat control TRACE1132; physical nonconstant geometric pressure and entropy FM-006/TRACE1307; explicit physical area e_1,e_2 Fourier anchors, separated-time Gibbs proof and support-sensitive mixed-order arithmetic proof from the affine-normalizer and arithmetic-radical sources; exact generic/growing clock kernel containment from the seventh/ninth waves. Triviality of nonzero-temperature translation stabilizers, the transfer of that physical affinity to the half-density law, (5)–(8) and the actual reciprocal norm obstruction are proved here. No new external mathematical source is relied upon.
