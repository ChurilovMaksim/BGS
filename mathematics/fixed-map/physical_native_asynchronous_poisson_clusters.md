# Asynchronous close encounters at inverse dimension: a marked Poisson approximation

12 December 2026. **BGS-TRACE-623.** Two independent rooted samples from the **actual normalized absolute** periodic weights at fixed \(\tau=10^{-80}\), \(m\asymp N\), odd \(N\to\infty\), in the physical eigenbasis quotient sup norm. Not a signed orbit theorem, not an eigenphase or Sine₂ law. Both date indices range independently modulo \(m\); there are \(m^2\) comparisons.

## 1. Statement

Use global assignment I and IV and [sparse matching](physical_native_sparse_assignment_pressure.md) (S). Let \(x_i=F^i x,\ y_j=F^j y\), \(E_{ij}=1_{\{d(x_i,y_j)\le\delta\}}\) for \(i,j\in\mathbb Z/m\). A start of length \(k\ge1\) at \((i,j)\) means
\[
  E_{i-1,j-1}=0,\qquad E_{i+a,j+a}=1\ (0\le a<k),\qquad E_{i+k,j+k}=0.
\]
Let \(X_{ijk}\) be its indicator, with a fully occupied cyclic diagonal having no start. Write \(\mu=\mu_{1/2}\) for the fixed stationary Gibbs law on the torus. Define, for two independent stationary centers \(z,w\),
\[
 \Gamma_k=(\mu\otimes\mu)\{d(F^a z,F^a w)\le\delta,\ 0\le a<k\},\quad
 \Pi_k=\Gamma_k-2\Gamma_{k+1}+\Gamma_{k+2},\qquad
 \Pi=\Gamma_1-\Gamma_2 .
\]
Thus \(\Pi_k\) is the stationary probability of an exact \(k\)-start, by inclusion-exclusion and stationarity.

**Marked process.** Uniformly for \(m^{-1.005}\le\delta\le m^{-.995}\),
\[
 d_{\rm TV}\!\left(\mathcal L((X_{ijk})_{i,j,k\ge1}),
              \bigotimes_{i,j,k\ge1}{\rm Poi}(\Pi_k)\right)
       =O(m^{-.02}).
 \tag{P1}
\]
In this indexing \(i,j\) range over the two full cyclic date sets; only \(k\) is a positive integer. With exception \(O(m^{-.02})\), all the close clock pairs themselves form an injective partial match: no source or target date appears twice, and there is no fully occupied cyclic diagonal. Hence the optimal injective cardinality, each one-sided count of dates with at least one partner, and \(Z=\sum_{i,j} E_{ij}\) all equal \(\sum_{i,j,k} k X_{ijk}\) on this event. Their common law up to \(O(m^{-.02})\) in total variation is that of
\[
 \sum_{k\ge1} k\,{\rm Poi}(m^2\Pi_k)
 \quad\text{with independent summands.}
\]
For \(r_{\min}=\min_{i,j} d(x_i,y_j)\),
\[
 \Pr\{r_{\min}>\delta\}=\exp(-m^2\Pi)+O(m^{-.02}).
 \tag{P2}
\]
The assertions persist under conditioning on distinct primitive orbits.

Put \(t_\sharp\) for the unique root \(p(t_\sharp)=2P\), \(d_2=2-2t_\sharp\). Then
\[
  \Gamma_1\asymp\delta^{d_2},\qquad c\Gamma_1\le\Pi\le(1-c)\Gamma_1.
 \tag{P3}
\]
In particular at \(\delta\asymp m^{-2/d_2}\) the intensity stays bounded above and below by positive constants. Formula (P2) is in terms of **the actual scale-dependent** \(\Pi\); it does not assert that \(\Pi/\delta^{d_2}\) tends to a limit. At the fixed inverse-dimension scale \(\delta\asymp N^{-1}\), \(m^2\Pi\asymp m^{2t_\sharp}\to\infty\), although the power is tiny. Thus
\[
 \frac{Z-m^2\Gamma_1}
      {m\sqrt{\Gamma_1+2\sum_{k\ge2}\Gamma_k}}
       \ \Longrightarrow\ \mathcal N(0,1).
 \tag{P4}
\]
The same holds for the three matched cardinalities. The centering and scaling in (P4) are parameters of the approximating law; no inference on high moments of the original random variables from small TV error is needed.

## 2. Stationary geometry and parameters

Use \(H=\log(3+2\sqrt2)\), \(L=\log m\), \(B=5.829\), \(c_0=P+\inf\phi/2>1.76\), from I. Strict curvature gives \(0<t_\sharp<1/2\) by S §1, and \(t_\sharp<10^{-55}\) by \(|2P-H|<10^{-58}\) and \(-p'(t)\ge\log5\). Thus \(1.999<d_2\le2\). The exponent \(d_-\) of IV (28) is also \(>1.999\). In this window
\[
 m^2\Gamma_1\le C m^{.012}
\]
by S (S3)–(S4), which give \(\Gamma_1\asymp\delta^{d_2}\) uniformly. A pair within \(\delta/B\) stays within \(\delta\) for one step, with mass at least \(c\Gamma_1\) by doubling. On the other hand, for each first point \(z\), take a ball of radius \(\delta/20\) centered at displacement \((.6\delta,0)\) from \(z\) in stable–unstable coordinates. These points are within \(\delta\) and separate from \(z\) by more than \(\delta\) under \(F^{-1}\), by the stable cone and the absence of a lattice jump. Their mass is at least \(c\mu(B_d(z,\delta))\) by doubling. Integration and stationarity prove (P3).

There is a uniform exponential estimate
\[
 \Gamma_k\le C\Gamma_1 e^{-c(k-1)}\qquad(k\ge1).
 \tag{P5}
\]
Condition on \(z\). The second point tracks its orbit throughout the fragment. By first exit at the endpoints extend the coarse tracking interval backwards by \(T_-(z,\delta)-C\), and forwards after \(k-1\) by \(T_+(F^{k-1}z,\delta)-C\), in IV notation. Apply IV (26). The two outer sums of \(\phi\) are \(\log(1/\delta)+O(1)\) each and the core contributes \(S_{k-1}^+\phi(z)\ge(k-1)\log5\). The final forward endpoint is at least \(T_+(z,\delta)-C\) by positivity. Comparison with IV (25) gives \(C e^{-(k-1)\log5/2}\mu(B_d(z,\delta))\), sufficient. Consequently the nonnegative \(\Pi_k\) sum to \(\Pi\), and telescoping gives
\[
 \sum_{k\ge1} k\Pi_k=\Gamma_1,\qquad
 \sum_{k\ge1} k^2\Pi_k=\Gamma_1+2\sum_{k\ge2}\Gamma_k,\qquad
 \sum_{k\ge1} k^3\Pi_k\le C\Gamma_1.
 \tag{P6}
\]

The following annulus bound is useful for replacing indicators by finite words. For \(0<\eta<\delta/10\),
\[
 (\mu\otimes\mu)\{|d(z,w)-\delta|\le\eta\}
        \le C\Gamma_1(\eta/\delta)^{d_--1}.
 \tag{P7}
\]
In the fixed sup norm the shell at \(z\) is covered by \(O(\delta/\eta)\) balls of radius \(C\eta\) centered within \(2\delta\). Each has mass at most \(C(\eta/\delta)^{d_-}\mu(B_d(z,\delta))\) by IV (28) and doubling. Integrate the result.

## 3. Work under the symbolic periodic law

By I §1 the normalized real symbolic periodic law for \(-\phi/2-P\), projected to the torus, differs in total variation from \(w\) by \(O(N^{-1})+O(e^{-cm})\). This use of total variation is **once on the entire process**, not a per-cell error summed over many comparisons. It follows directly from the pointwise relative weights and the exponentially small code-boundary correction. Work with two independent symbolic periodic samples until the end.

For any fixed number of specified cyclic blocks in one list with all free gaps at least \(g=C_g L\), their joint probabilities differ from products of stationary block probabilities by a multiplicative \(1+O(m^{-10})\) if \(C_g\) is fixed sufficiently large. This follows from **physical_native_two_short_links_absolute_bound.md** §3 (6)–(9) applied to the half potential as in I §4, including periodic normalization. The relative error applies to every union of block tuples by summing atoms. **Block lengths may be large**, even \(m-O(L)\), provided the gaps hold: (7) there depends on free gap, not block length. One block with its complementary gap of length \(m-O(L)\) has exponentially small relative error. The two independent lists may be compared together by the same atom summation. We use near-unit relative errors only in this symbolic formulation.

Set
\[
 K=\lfloor .04 L\rfloor,\quad n=\lfloor .56 L\rfloor,\quad
 h=\lceil 6 L\rceil,\quad \eta=m^{-8}.
\]
Window words of radius \(h\) about a date fix the projected positions at every shift \(-1,\ldots,K\) up to \(O(5^{-(h-K-1)})=o(\eta)\) by the secant bound I §1. For \(1\le k\le K\) let \(I_{ijk}\) be the indicator of the inner union of pairs of such windows for which **all extensions** realize that \(k\)-start. Distinct \(k\) at the same clock pair are mutually exclusive. Any difference from the true indicator requires some tested separation within \(\eta\) of \(\delta\). Enclose that annulus by an outer union of the same words, with stationary probability bounded by (P7) at \(2\eta\), using stationarity. By the one-block comparison, over all dates and lengths
\[
 \Pr\{\exists i,j,k\le K:I_{ijk}\ne X_{ijk}\}
   +\sum_{i,j,k\le K}|\mathbb E I_{ijk}-\Pi_k|
       =O(m^{-5}).
 \tag{P8}
\]
Indeed \(m^2 O(L^2)\Gamma_1(\eta/\delta)^{d_--1}=O(m^{-5})\), and the one-block normalization errors are exponentially small. The notation again restricts only the length to \(1\le k\le K\), not the dates.

## 4. Simultaneous short-lag estimates

Put \(G=\lceil C_G L\rceil\) with \(C_G\) large enough for \(G-2h-3\ge g\) and \(G>K\). For two different clock positions \((i,j)\), \((i+a,j+b)\) use signed shortest cyclic offsets \(a,b\). We estimate the sum of probabilities of two distinct starts when \(|a|\le G\) **or** \(|b|\le G\). In upper bounds one may ignore the predecessor and terminal conditions except in the small equal-lag case below. The sum over all lengths at fixed positions costs no factor since the indicators are disjoint at each position.

*Only one coordinate close.* Suppose \(|a|\le G\), \(|b|>G\). Condition on the first orbit. For each of the two second-orbit dates the allowed \(\delta\)-ball is covered by outer radius-\(h\) words, of stationary probability at most \(C\delta^{d_-}\) by IV (28). The relative two-block comparison applies on the second orbit because the two cyclic gaps are large. There are \(O(m^3 L)\) such choices, hence total \(O(m^3 L\delta^{2d_-})=O(m^{-.9})\). Interchange the lists if needed.

*Both coordinates close, one lag at least \(K\).* Without loss \(|b|\ge K\), \(|a|,|b|\le G\). Again fix the first orbit. At each of the two close comparisons the second point must track the corresponding first-orbit segment at small fixed coarse tolerance throughout the interval of dates \([-n,n)\) around that comparison, by \(B^n\delta=o(1)\), since \(.56\log B<.995\). The union of the two second-orbit intervals has length
\[
 2n+\min(2n,|b|)\ge 1.16 L-O(1).
\]
Keep the first interval and only the nonoverlapping part of the second, giving at most two disjoint intervals with prescribed coarse centers and no sign restriction on either lag. Their joint probability is at most \(C\exp[-c_0(2n+\min(2n,|b|))]\). To see this, enclose each Bowen event by all words whose projections meet it. Choose the Markov partition and coarse tolerance sufficiently small that these unions still project within the fixed tolerance of I (4). Their stationary probabilities are \(\le C e^{-c_0\ell}\) at lengths \(\ell\). For a fixed number of disjoint word intervals under the stationary Gibbs law their joint probability is at most a constant times the product **even with zero free gap**: concatenate the specified words and filling words, apply the Gibbs comparison at a common extension, and sum over fillings. Finally treat this entire union over one span \(O(G+n)\) by the periodic one-block comparison. Thus each choice costs \(O(m^{-2.0416})\) since \(c_0>1.76\). Summing over \(O(m^2 L^2)\) choices costs \(O(m^{-.03})\). This estimate also holds for two stationary lists.

*Both lags smaller than \(K\).* If \(a=b\ne0\), two starts are impossible. Indeed the endpoints of the diagonal fragment are within \(\delta\); the whole fragment has coarse closeness by \(B^K\delta=o(1)\), so the cone estimate forces distance \(\le\delta\) throughout, contradicting the later start's predecessor condition. If \(a\ne b\), the two encounters imply for the first orbit
\[
 d(F^a x_i,F^b x_i)\le(1+B^{|b|})\delta\le m^{-.91}
\]
for large \(m\). Thus \(z=F^{\min(a,b)}x_i\) has an approximate return of length \(u=|a-b|\), \(1\le u\le .08 L\). Its probability is \(O(m^{-.70})\): set \(v=\lfloor .25 L\rfloor\). For every \(|s|\le v\),
\[
 d(F^{s+u}z,F^s z)\le B^v m^{-.91}.
\]
Consequently on \([-v,v]\) each point stays within \(O(L B^v m^{-.91})=o(1)\) of the date in \([0,u)\) congruent to it modulo \(u\), by telescoping in either time direction. For a fixed central length-\(u\) word, all points satisfying this return are therefore in one coarse Bowen tube over \([-v,v]\): choose any realizing orbit and compare the two central words first, taking partition diameter small. The number of such words is at most \(C e^{Hu}\) by the zero-potential Gibbs lower bound. Use I (4), valid for the symbolic periodic projection up to an exponentially small total error by the **real** periodic comparison before the quantum weight correction. The same bound follows directly by enclosing the tube by a single span of outer words and using the stationary I (4). This gives \(C\exp(Hu-2c_0 v)=O(m^{-.70})\). The independent second point must also lie in a \(\delta\)-ball about \(x_i\), costing \(O(\delta^{d_-})\). Summing over \(O(m^2 L^2)\) choices is \(O(m^{-.6})\).

In particular, writing \(p=(i,j,k)\) as an index and \(\mathcal N_p\) for all indices whose positions satisfy the indicated **or** neighborhood of its position, including \(p\),
\[
 \sum_p\sum_{q\in\mathcal N_p\setminus\{p\}} \mathbb E(I_p I_q)
          =O(m^{-.03}).
 \tag{P9}
\]
No independence assumption is made at overlapping lags.

The second case also rules out any occupied diagonal fragment longer than \(K\), by considering the two positions at lag exactly \(K\) **without** a start condition, and summing over \(m^2\) choices. Its probability is \(O(m^{-.03})\), including fully occupied cyclic diagonals. Likewise \(m^2\sum_{k>K}\Pi_k\le m^2\Gamma_{K+1}=O(m^{-.03})\). These estimates are stronger here than needed.

## 5. A finite marked Poisson bound and its application

For a finite indicator vector \(I=(I_p)\), let \(\lambda_p=\mathbb E I_p\), and \(I^{(p)}\) be the vector keeping only indices outside \(\mathcal N_p\) and replacing the rest by zero. The total variation distance from independent Poisson variables of means \(\lambda_p\) is at most
\[
 2\sum_p\sum_{q\in\mathcal N_p}\lambda_p\lambda_q
 +2\sum_p\sum_{q\in\mathcal N_p\setminus\{p\}}\mathbb E(I_p I_q)
 +\sum_p \mathbb E\big|\mathbb E[I_p\mid I^{(p)}]-\lambda_p\big|.
 \tag{P10}
\]
For completeness, use the standard immigration–death Stein argument. For an indicator test \(H_0\) on count vectors let \(T_sH_0(z)\) be its mean after thinning each existing point independently with survival \(e^{-s}\) and adding independent Poisson immigrants of means \((1-e^{-s})\lambda_p\). These kernels form a semigroup by binomial thinning and Poisson addition, with product Poisson equilibrium \(Q\). Set
\[
 f(z)=-\int_0^\infty(T_sH_0(z)-QH_0)\,ds.
\]
The integrand is bounded by \(e^{-s}(\sum z_p+\sum\lambda_p)\) by coupling to equilibrium. Coupling an extra point gives \(|\Delta_p f|\le1\), where \(\Delta_p f(z)=f(z+e_p)-f(z)\); in particular changing one other point alters this difference by at most 2. The generator is
\[
 \mathcal A f(z)=\sum_p\lambda_p\Delta_p f(z)
                  -\sum_p z_p\Delta_p f(z-e_p)
\]
with zero-count terms omitted. This follows by the first-order thinning law at zero (the first-difference bound controls multiple changes). Integrating the semigroup identity yields \(\mathcal A f=H_0-QH_0\). Evaluate at \(I\) and replace both differences in each indexed term by \(\Delta_p f(I^{(p)})\), the death term only when \(I_p=1\). This costs the first two terms of (P10); conditioning bounds the remainder by the last. Taking the supremum proves the inequality.

Here the first term of (P10) is \(O(m^3 L \Gamma_1^2)=O(m^{-.9})\), since the total probability over lengths at each position is \(O(\Gamma_1)\). The second is bounded by (P9). For the last, all outside indicators are functions of one **far contiguous complementary interval** in each of the two cyclic lists: positions outside are farther than \(G\) in **both** coordinates, and their windows have radius \(h\). The far interval on each circle leaves two gaps of at least \(G-2h-3\) between it and the local window. The two-block comparison of §3 in both lists, summed over all local/far word combinations for the given events, therefore gives for every event \(A\) in the outside indicators
\[
 \Pr(I_p=1,\ A)=\lambda_p \Pr(A)(1+O(m^{-10})).
\]
Indeed the local and far law separately have the same relative comparison to the corresponding stationary block products; even the far block has a free complementary gap \(>g\). This identity is uniform in \(A\). Conditioning on atoms gives a last term \(O(m^{-10}\sum_p\lambda_p)=O(m^{-9})\). The finite vector \(I\) therefore obeys the required approximation, with error \(O(m^{-.03})\).

By (P8), replacing \(I\) by the true starts through length \(K\), and replacing its mean vector by the corresponding \(\Pi_k\), costs \(O(m^{-5})\). For the latter use independent Poisson increments of the absolute parameter differences to couple products. Longer lengths cost \(O(m^{-.03})\) on both sides by §4, as does a fully occupied diagonal. Finally return once to the actual law by §3. These bounds prove (P1), with the weaker exponent stated there allowing all rounding and harmless constants.

Outside the same exceptional event, any two distinct starts are farther than \(G\) in each date coordinate, by (P9) and the true indicator comparison. Each start gives one occupied fragment of length at most \(K<G\), and every occupied comparison belongs to exactly one fragment because the diagonals are cyclic and not fully occupied. No two fragments thus reuse any date in either list. This proves the matching assertion and (P2) by testing the empty process. Equation (P6) gives the mean and variance of the approximating compound Poisson law. Whenever \(m^2\Gamma_1\to\infty\), its centered, standardized characteristic function tends to \(e^{-s^2/2}\): the cubic remainder in the exponent is \(O(|s|^3/\sqrt{m^2\Gamma_1})\) by (P6). Total variation transfers convergence in law, proving (P4).

## 6. Calibration and limits

For the unperturbed cat in this same metric and stationary area, let \(a_0=4|\det E|=8\sqrt2\), with \(E\) the stable–unstable coordinate matrix from I. For sufficiently small \(\delta\), all tested consecutive close displacements propagate without a lattice jump. The initial stable coordinate lies in \([-\delta,\delta]\) and the unstable coordinate must have modulus at most \(\delta(3+2\sqrt2)^{-(k-1)}\). Thus
\[
 \Gamma_k^{(0)}=a_0\delta^2(3+2\sqrt2)^{-(k-1)}.
\]
At \(\delta=C/m\) the unperturbed marked process approximation consequently has total start intensity \(a_0 C^2(1-(3+2\sqrt2)^{-1})\) and geometric marks, in contrast to the diverging intensity for the fixed nonzero kick. The proof of (P1) applies to that classical periodic law with \(d_2=d_-=2\) and \(t_\sharp=0\) as well. This does not assert an effective crossover dimension.

The log exponent \(2/d_2\) for shortest distance of stationary rapidly mixing orbit segments is a classical comparison, not claimed as new; see Barros, Liao and Rousseau, [Advances in Mathematics 344 (2019), 311–339](https://arxiv.org/abs/1808.00078). The recent Aimino, Caby, Freitas and Pinho [preprint](https://arxiv.org/pdf/2606.30998), introduction and (2.6)–(2.7), studies simultaneous-time synchronization; our indicator array here uses all \(m^2\) asynchronous clock pairs of two actual finite-period root lists. No priority claim is made for marked Poisson approximation as a general idea. The result above in particular does not evaluate phases of any matched or unmatched geometric coefficients.
