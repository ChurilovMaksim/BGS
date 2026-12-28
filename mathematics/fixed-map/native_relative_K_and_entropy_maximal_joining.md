# Relative K of additive Gibbs extensions and unique entropy-maximal native balanced joinings

**Registry:** BGS-TRACE-1889. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective TRACE1889, third wave, exact classical result plus a quantitative entropy-deficit transfer.** Keep the two-dimensional hyperbolic linear cat \(L\), the native full-support Hölder Gibbs probability \(\mu=h_*m\), pressure and entropy notation of TRACE1882. More generally the proof works for every hyperbolic two-dimensional integral toral automorphism and full-support Hölder Gibbs probability with the two-sided fixed-radius Gibbs Bowen bounds used there. Let \(X=(\mathbb T^2)^k\), \(\beta=\mu^k\), \(T=L^{\times k}\), \(k\ge2\), with additive factor \(s:X\to\mathbb T^2\), \(\sigma=s_*\beta\). Let \(\mathcal B\) denote the factor sigma algebra *completed in \(\beta\)*. Write \(\chi=h_\mu(L)\), \(s_k=h_\sigma(L)\), \(b_0=k\chi-s_k=h_\beta(T\mid\mathcal B)\). All entropy rates use natural logarithms. Relative K here means that the relative Pinsker sigma algebra equals \(\mathcal B\) modulo \(\beta\), equivalently both completed relative remote generator tails are precisely \(\mathcal B\).

**Theorem 1 (relative completely positive entropy).** The additive extension \(s:(X,\beta,T)\to(\mathbb T^2,\sigma,L)\) is relative K for every fixed \(k\ge2\).

**Theorem 2 (all invariant balanced joinings).** For any fixed \(r\ge2\), let \(J\) be *any* synchronous-\(L\)-invariant probability on \(X^r\) with all \(r\) shore marginals \(\beta\) and equal toral sums on every shore, almost surely. Its entropy obeys
\[
 h_J\le h_*:=rk\chi-(r-1)s_k.
\]
Equality holds **if and only if** \(J=\Xi_{k,r}=\int\kappa_t^{\otimes r}\,d\sigma(t)\), including when a candidate \(J\) is singular to this reference. Ergodicity of a competitor is not assumed. Thus the canonical diffuse joining (whose total ergodicity was proved in TRACE1882) is the unique maximum-entropy joining under the exact additive and full-product marginal constraints.

**Quantitative form.** For a fixed finite generator \(\mathcal P\) selected below, a bounded real shore observable \(f\), \(|f|\le1\), measurable with respect to the \([-l,l]\) generator dates, write
\[
 a_f(M)=
 \big\|\mathbb E_\beta(f\mid\mathcal B\vee\bigvee_{j<-M}\mathcal P_j)
              -\mathbb E_\beta(f\mid\mathcal B)\big\|_{L^1(\beta)}
       \ \longrightarrow0,\quad M\longrightarrow\infty .
\]
Here \(\mathcal P_j=T^{-j}\mathcal P\) is the measurement partition at date \(j\). Put \(D_J=h_*-h_J\ge0\). For any shore \(i\) of any \(J\) as in Theorem 2, and all \(M\ge l\),
\[
 \left\|\mathbb E_J(f(y_i)\mid\text{all other shores})
                    -\mathbb E_\beta(f\mid\mathcal B)(s(y_i))\right\|_{L^1(J)}
       \le a_f(M)+\sqrt{2(M+l+1)D_J}.                                    \tag{Q}
\]
The rightmost notation means the base function evaluated at common sum (chosen representative of the conditional expectation). This gives a modulus of uniqueness in all fixed finite cylinder tests; no rate \(a_f(M)\) is assumed. By approximation it applies to bounded continuous shore tests with a further arbitrarily small uniform error.

## 1. Elementary relative bilateral-tail identity

Here the measure is an arbitrary probability-preserving invertible standard-space system \((X,\beta,T)\) with invariant factor algebra \(\mathcal B\), finite generating partition \(\mathcal P\), and finite entropy. Let
\[
 \mathcal F^-_j=\mathcal B\vee\bigvee_{i\le j}\mathcal P_i,\qquad
 \mathcal R^-=\bigcap_{j\in\mathbb Z}\mathcal F^-_j .
\]
Use completed algebras throughout (equalities are modulo null sets). The tail \(\mathcal R^-\) is invariant under \(T\) and contains the factor. The relative finite-generator entropy formula is
\[
  h_\beta(T\mid\mathcal C)
      =H_\beta(\mathcal P_0\mid\mathcal C\vee\bigvee_{i<0}\mathcal P_i)     \tag{1}
\]
for any invariant algebra \(\mathcal C\); this follows by the conditional entropy chain rule on length-\(n\) words, stationarity, and the monotone conditional-entropy limit for increasing pasts. Since \(\mathcal R^-\subset\mathcal F^-_{-1}\), (1) gives \(h_\beta(T\mid\mathcal R^-)=h_\beta(T\mid\mathcal B)\). The entropy addition formula for invariant factors gives zero entropy of \(\mathcal R^-\) relative to \(\mathcal B\).

Conversely, let \(\mathcal C\supset\mathcal B\) be invariant with zero relative entropy over \(\mathcal B\). By the same addition, (1) gives
\[
 H_\beta(\mathcal P_0\mid\mathcal F^-_{-1}\vee\mathcal C)
     =H_\beta(\mathcal P_0\mid\mathcal F^-_{-1}).
\]
Equality in conditional Shannon entropy means equality of the two conditional distributions (their difference is the mean conditional KL divergence, nonnegative and zero only at equality). At every shifted date the same equality holds. By the chain rule, for each finite future word \(\mathcal W_m=\bigvee_{j=0}^m\mathcal P_j\),
\[
 H_\beta(\mathcal W_m\mid\mathcal F^-_{-1}\vee\mathcal C)
     =H_\beta(\mathcal W_m\mid\mathcal F^-_{-1}),
\]
since its summands condition on the complete past at their respective dates. Thus the word's conditional probability given \(\mathcal F^-_{-1}\vee\mathcal C\) equals that given \(\mathcal F^-_{-1}\). Multiplying by indicators in \(\mathcal F^-_{-1}\) and extending by monotone class, the same equality of conditional expectations holds for every bounded full-space function, because \(\mathcal P\) generates and its past and finite futures together generate. Taking an indicator in \(\mathcal C\) shows \(\mathcal C\subset\mathcal F^-_{-1}\). Invariance implies containment in all its shifts, hence in \(\mathcal R^-\).

Therefore \(\mathcal R^-\) is exactly the maximal invariant extension of \(\mathcal B\) of zero relative entropy (the relative Pinsker algebra). The identical proof for \(T^{-1}\), whose factor entropy and system entropy agree with those of \(T\), shows that the remote future \(\mathcal R^+=\bigcap_j(\mathcal B\vee\bigvee_{i\ge j}\mathcal P_i)\) is the same algebra. This proof includes the entire invariant base in every conditional sigma algebra; it is not the generally invalid assertion that a relative tail is the join of an unconditioned tail with the base.

## 2. A generator whose tails are geometrically constant along the respective leaves

The source torus \(X\) is a compact smooth torus with the linear hyperbolic \(T\). Choose a sufficiently fine cubic partition by a fixed small side length (take an integral equal mesh) and a single translation \(v\) of the grid. Every such partition is a two-sided generator: if two points have identical names at all integer dates, their orbit distances are below a fixed expansivity radius, hence they coincide. Its countable name map is Borel and injective (half-open cells fix all ties), and therefore generates the Borel sigma algebra, also modulo \(\beta\).

A fixed shift can be selected so that for \(\beta\)-a.e. \(y\),
\[
 \operatorname{dist}(T^j y,\partial\mathcal P)>e^{-H|j|/2}
 \quad\text{for all sufficiently large } |j|,\qquad H=\log\lambda .
                                                                            \tag{2}
\]
Indeed average over uniform shifts in one fundamental grid cell. For each point, the probability of distance \(\le\epsilon\) to any shifted grid boundary is at most \(C\epsilon\) (increase constant for the finitely many larger radii), by one-dimensional coordinate strips and a finite union. Integrating over \(\beta\) and summing the exponential radii in both signed clock directions gives a finite integral of this series. Thus some single shift has summable exceptional \(\beta\)-measure; Borel–Cantelli proves (2). The same averaging gives zero \(\beta\)-measure to its exact boundary (select both properties simultaneously). No product density of \(\beta\) relative to Haar is assumed.

Let \(f\) be a bounded relative Pinsker-measurable function. By §1 it is measurable in both remote tails. For every integer \(n\), choose Borel factorized representatives as functions of the common sum and the one-sided sequence of partition labels at dates \(j\ge n\), and similarly at dates \(j\le -n\); this is the measurable-function factorization for a countably generated Borel factor map on standard Borel spaces, with completion handled by equality a.e. There is a common full-\(\beta\)-measure set on which all these countably many representations agree with one chosen version of \(f\) and (2) holds.

Two projected points in this set having the same additive value and real lifts with identical unstable coordinate array have exponentially contracting forward differences (constant may depend on the pair), so by (2) their fine partition names agree at all sufficiently large positive dates. Their common sum and these eventual names agree exactly, hence their values of \(f\) agree by the corresponding remote future representative. Similarly identical stable real coordinate arrays and the same sum force equality of \(f\) from the remote past. This argument compares *lifts*, so noncompact stable leaves or winding do not cause any ambiguity: toral distance is bounded by the contracted real difference. The exceptional set is not claimed to be saturated by such leaves; we only compare two points already in its complement.

## 3. Fibrewise Fubini with exact real winding classes

Recall the proved measure-class construction in TRACE1882: choose a probability \(\rho_s\otimes\rho_u\) on the real eigen-coordinate plane equivalent to the periodic lift of \(\mu\), and its product over \(k\) coordinates. Its projection \(\beta'\) to the source torus is equivalent to \(\beta\). The real sum \(S\) has disintegration \(\widetilde\kappa_x=\widetilde\kappa^s_{x_s}\otimes\widetilde\kappa^u_{x_u}\) for almost every real \(x=(x_s,x_u)\), after grouping axes. The projected \(\widetilde\kappa_{x(t)+\gamma}\) on each integer lattice winding branch over toral sum \(t\) is equivalent to \(\kappa_t\) for almost every \(t\) simultaneously all lattice translates \(\gamma\). The exact proof there uses the countable branch weights and quasi-invariance of the lifted product under adding any lattice vector to its first coordinate. We use both facts, not an assumption of stable/unstable independence directly in an arbitrary torus representative of \(\kappa_t\).

Pull the full-\(\beta\)-measure set of §2 back to the real product; it has full measure by \(\beta'\sim\beta\). Disintegrating over the real sum, it has full \(\widetilde\kappa_x\)-measure for almost every real \(x\). In each such fibre the two coordinate arrays have a genuine independent product law. By §2 and Fubini, the pullback of \(f\) is almost everywhere a function only of its unstable array, and also a function only of its stable array. It is therefore constant on this real conditional probability: if a measurable function of two independent groups equals a function of each separately then their shared value is almost surely constant, since every sublevel event is independent of itself. On almost every toral sum the projected real conditional branch (indeed every good branch) is equivalent to \(\kappa_t\); hence \(f\) is \(\kappa_t\)-almost surely constant there. Its representative as a function of \(t\) may be chosen via \(\int f\,d\kappa_t\), measurable by disintegration. Thus \(f\) is \(\mathcal B\)-measurable. All bounded relative Pinsker-measurable functions obey this, proving Theorem 1. The proof does not replace equality conditioned on a factor by unconditional equality or assume the conditional probabilities have any density relative to Haar.

## 4. Entropy deficit and independence for arbitrary joinings

For \(J\) satisfying the stated constraints, let \(\mathcal O_i\) be the full measurable algebra of every other shore, including all their time coordinates and the common base; this is invariant. For the other shores their relative entropy over the sum is at most \((r-1)b_0\): condition their finite joint words on the full base and use subadditivity of finite conditional entropies; divide by word length and use the same generator formula. Thus relative entropy addition at this factor gives
\[
 \begin{split}
 h_J&\le s_k+r b_0=h_*,\\
 d_i&:=b_0-h_J(T^{\times r}\mid\mathcal O_i)\ge0,\qquad
 d_i\le D_J=h_*-h_J.                                                       \tag{3}
 \end{split}
\]
The nonnegativity follows because the full joined system has no further information beyond the other shores and the chosen shore's generating process; conditioning its present on its own complete past and \(\mathcal O_i\) gives the conditional entropy rate, at most its same expression using only the base. This does not require ergodicity of \(J\).

Let \(W=\bigvee_{j=-M}^{l} \mathcal P^{(i)}_j\), a finite word, and let \(\mathcal F=\mathcal B\vee\bigvee_{j<-M}\mathcal P^{(i)}_j\). Chain and stationarity give exactly
\[
 H_J(W\mid\mathcal F)-H_J(W\mid\mathcal F\vee\mathcal O_i)
    =(M+l+1)d_i .
\]
Here the first conditional law is the native shore conditional law, by the fixed marginal, and the second is arbitrary. Their average conditional relative entropy is the displayed difference, by the Shannon/KL chain identity. Pinsker's finite-distribution inequality and Cauchy–Schwarz therefore bound, for \(|f|\le1\) measurable in \(W\),
\[
 \|\mathbb E_J(f\mid\mathcal F\vee\mathcal O_i)-\mathbb E_J(f\mid\mathcal F)\|_1
 \le\sqrt{2(M+l+1)d_i}.
\]
Condition both sides further on \(\mathcal O_i\), use \(L^1\)-contraction and the fixed shore marginal, and insert its base conditional expectation. This proves (Q) from (3).

When \(D_J=0\), let \(M\to\infty\). The reverse martingale convergence theorem and Theorem 1 (remote past equals the base) yield \(a_f(M)\to0\). Hence for every such finite word test \(f\), its conditional expectation given all other shores is exactly its conditional expectation under \(\kappa_t\). By a countable generating class and monotone class this holds for all bounded measurable shore tests. Iterating conditional expectations of products of shore tests then shows that the full \(r\)-shore conditional probability over \(t\) is \(\kappa_t^{\otimes r}\). Thus \(J=\Xi_{k,r}\). Conversely the explicit fibrewise independence gives conditional word entropy \(r\) times the one-shore value at every length, so \(h_J=h_*\). This proves Theorem 2.

For fixed bounded continuous product tests, telescope their expectation differences against \(\Xi_{k,r}\), one shore at a time (the factors already replaced are bounded base functions); (Q) bounds each term. Approximate a continuous shore test uniformly by a function on a sufficiently large *finite bilateral generator word*: all atoms of that join have diameter tending uniformly to zero by the linear expansion/contraction and small coherent lifts. Finite products uniformly span a dense subspace of continuous functions on the compact product. Therefore \(D_J\to0\) implies \(J\to\Xi_{k,r}\) weakly, uniformly across all admissible \(J\). In particular for any prescribed weak neighborhood of \(\Xi_{k,r}\), there is a strictly positive entropy gap for every admissible joining outside it. One could independently deduce this qualitative stability from compactness and upper semicontinuity of the entropy of an expansive map; (Q) instead exhibits the actual source-tail modulus and the finite-word KL cost.

## 5. Native dimension and genuine quantum limit implications (scope fixed)

The exact-dimension result saved separately applies in particular to the canonical case. For any *ergodic* admissible native \(J\), the same Ledrappier–Young and Barreira–Pesin–Schmeling arguments (smooth ambient products and area exponents \(\pm\chi\) on all physical legs) give its linear measure dimension \(2h_J/H\) and its physical measure dimension \(2h_J/\chi\). Theorem 2 consequently makes the canonical joining the unique maximizer of the exact measure dimension among ergodic admissible joinings. In particular every other ergodic admissible joining, even singular, has a strictly smaller dimension; any uniform weak separation gives a positive dimension deficit via (Q). For nonergodic admissible probabilities, ergodic components retain source marginals by ergodicity of the source and preserve the equal-sum constraint, so this statement applies componentwise, not an unwarranted single constant dimension for a nonergodic mixture. No uniform quantitative entropy gap from mere inequality of measures is asserted: mixtures with an arbitrarily small noncanonical component have arbitrarily small deficit.

For the literal two-copy *unitary Choi* near-modes of TRACE1812, exact same-sign quantum product marginal and fixed-test Egorov guarantee that every Husimi subsequential limit has both full product physical area marginals and is synchronous-invariant; the two fixed anchor phases from TRACE1878 force equality of nonlinear sums (or use all fixed holonomies as in TRACE1812). So its linear pushforward \(J\) is admissible. If every such limit has entropy \(h_*\), then every limit must in fact be the canonical \(\Xi_{2,2}\), without assuming absolute continuity of the limit. TRACE1812's independent-clock separation, or the new TRACE1882 uniform projected-charge bounds at fixed dates, then give for any fixed noncommon date tuple \(n\),
\[
 \langle X_N,S_n X_N\rangle\longrightarrow0.
\]
Indeed a continuous positive effect localizing a fixed small neighborhood of the zero nonlinear charge, and its complement, split the inner product by Cauchy–Schwarz. The original Husimi limit has all mass there while the independently shifted canonical limit gives mass tending to zero as that neighborhood shrinks; then take the neighborhood limit after dimension. For a common date the common projective clock phase controls the Fourier coefficient exactly as in TRACE1812 (phase one for a near-\(Q\)-stationary sequence). In the latter case the actual four-eigenangle coefficient law tends to Haar of the equal-signed-angle-sum torus. This is a sufficient entropy-maximality criterion, not a proof that actual near-modes satisfy it.

More generally if a fixed noncommon clock Fourier coefficient has magnitude bounded below by \(c_0>0\) along a subsequence, every corresponding classical limit on that subsequence must lie a fixed weak distance from the canonical joining: choose a fixed sufficiently narrow continuous nonlinear-charge cutoff using the canonical (shifted) tube estimate, then use the same positive-effect Cauchy–Schwarz on the hypothesized overlap. Equation (Q) consequently gives a positive entropy deficit \(h_*-h_J\ge\varepsilon(c_0,n)>0\) for every such limit. This identifies a necessary quantitative entropy penalty for noncanonical phase correlation. It does not bound the number or rank of such states, enforce high entropy for a quantum eigenvector, or make (Q) uniform at growing \(N\)-dependent tests.

**Limits and negative controls.** A disconnected-kernel factor, even the elementary finite two-to-one map of a Bernoulli shift, can give a nontrivial relative zero-entropy tail; the actual real-sum branch equivalence and exact independent stable/unstable conditional class are essential. Equal marginal entropy alone does not force any joining to be independent (e.g. diagonally coupled identical sources); the entropy maximization hypothesis is essential. Theorem 2 rules out even a singular *maximizing* competitor, not the previously constructed singular or diagonal lower-entropy competitors. No convergence rate of the source-tail modulus or native quantum entropy lower bound approaching \(h_*\) is supplied. Therefore no full tensor gap, pinned scalar \(8/3\), or Sine\(_2\) theorem is claimed.
