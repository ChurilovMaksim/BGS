# Sparse sampling of the intrinsic sine secular color: a growing fair-bit law and a tight target

**Reference theorem and physical readout.** For the unit-intensity Sine$_2$ point process define the same fair bit $A(t)={\bf1}_{\{|C(t)|<1\}}$ from its canonical real cotangent field, with unit residue $1/\pi$. At the physical test lag $H=41^5/5$, the true two-ones probability, without changing the threshold, satisfies the two-sided certificate
\[
        \boxed{\quad .24997586 < p_*(H) < .25002414 .\quad}                                      \tag{1}
\]
The same interval holds at any real separation at least $H$. This is an error certificate, not an asserted exact value $1/4$. For **any** $q$ ordered sample positions with adjacent spacing $\ge h$, the whole vector approaches independent fair bits in total variation as $h\to\infty$ whenever $q=o((h\log\log h/\log h)^{2/3})$. At $h=H$ the eight-bit distance from iid is below $.000409$. The large-distance bound on this nonlocal nonlinear observable uses both the two-point determinantal repulsion of distant *local* statistics and a concentration estimate for its signed remote Hilbert tail; neither replaces the intrinsic bit by a truncated one without an explicit error. Combining with separate actual fixed-physical estimates raises the eight-, four-, and three-bit physical/sine total variation gaps respectively above $.9884,.5294,.2050$ at the stated finite levels below, not on an infinite native subsequence.

## 1. Sub-Poisson concentration for the centered far field

Let $P$ be the sine-kernel projection on $L^2(\mathbb R)$, $\chi(u)=1$ on $|u|\le1$, $2-|u|$ on $1<|u|<2$, and zero otherwise. The difference between the true field at zero and the local window field is the symmetrically centered linear statistic of $f_R(x)=-(1-\chi(x/R))/(\pi x)$. Its mean is zero, $\operatorname{osc}f_R=1/(\pi R)$ and its variance is at most $v/R^2$, $v=\sqrt{8(1-\log2)/3}/(2\pi^3)<.015$, by the sine structure-factor calculation and the canonical symmetric pin of the preceding literal binary-return theorem. In particular no moment of $1/x$ near a sine pole is being estimated.

For completeness here is the required Laplace bound rather than a Gaussian-tail assumption. For any compactly supported bounded real $f$, write $L(f)$ for its point sum. The sine projection Fredholm determinant gives the logarithmic generating function of $L(f)$ as $\ell(t)=\log\det_{\mathrm{ran}P}(P e^{tf} P)$. The operator in this determinant is on $\mathrm{ran}P$ and differs from its identity by trace class: factor each localized multiplier into two Hilbert--Schmidt restrictions of $P$. It is bounded below by the minimum of $e^{tf}$, so differentiation is legitimate. Let $A_t=e^{tf/2}|_{\mathrm{ran}P}$ and $P_t=A_t(A_t^*A_t)^{-1}A_t^*$, the orthogonal projection onto its closed image. Differentiating the determinant twice and using cyclicity for the localized trace-class factors yields
\[
 \ell''(t)=\mathrm{Tr}(P_t f^2 P_t - P_t f P_t f P_t)
      =\|(I-P_t) f P_t\|_{HS}^2 .                                                       \tag{2}
\]
For $y\in\mathrm{ran}P_t$ write $y=A_tx$. The part $e^{tf/2}Pfx$ belongs to $\mathrm{ran}P_t$; hence
\[
 (I-P_t)fP_t=(I-P_t)e^{tf/2}(I-P)fP\,A_t^{-1}P_t,
 \qquad \ell''(t)\le e^{|t|\operatorname{osc} f}\ell''(0),
\]
where $A_t^{-1}$ is only the inverse between the two indicated ranges. Indeed $\|e^{tf/2}\|\|A_t^{-1}\|\le\exp(|t|\operatorname{osc} f/2)$. Integrate twice. If $a\ge\operatorname{osc} f$, $a>0$, then for either sign of $t$,
\[
 \log\mathbb E e^{t(L(f)-\mathbb E L(f))}
        \le \frac{\mathrm{Var}\,L(f)}{a^2}\left(e^{a|t|}-1-a|t|\right).                  \tag{3}
\]
For $f_R$ use the compact odd $f_R\chi(x/L)$, $L>2R$, whose oscillation stays $\le1/(\pi R)$. They converge to $f_R$ in $L^2$ and in $H^1$ (the additional derivative on $L<|x|<2L$ is $O(L^{-2})$). The sine structure factor then gives convergence in $L^2$ of the symmetric point sums and convergence of their variances. On an almost surely converging subsequence Fatou transfers the upper exponential-moment bounds, not a differentiation of an uncentered improper determinant. By symmetric centering this is the canonical tail. Thus for $Y=\pi R L(f_R)$, $V=\pi^2v<.15$,
\[
                   \log\mathbb E e^{tY}\le V(e^{|t|}-1-|t|).                             \tag{4}
\]
At an arbitrary center all statements remain valid by stationarity with the cutoff centered **there**. For $z>0$ the two-sided error $|Y|\ge z$ has probability at most
\[
 E(z)=2\exp\{z-(z+V)\log(1+z/V)\},                                                     \tag{5}
\]
by optimizing Chernoff, or one may insert any specific positive $t$ in (4). Since the real true field is standard Cauchy, for $0<u<1$ its $\pm1$ buffer probability is exactly
\[
 (2/\pi)\arctan(2u/(2-u^2))\ \le\ 4u/[\pi(2-u^2)].                                    \tag{6}
\]
Consequently the probability that truncation mislabels the bit at a given location is at most $b=4u/[\pi(2-u^2)]+E(z)$ with $u=z/(\pi R)$. There is no independence between the far field and this buffer event.

## 2. Transfer of local negative dependence to a nonlocal fair vector

We apply [Poinas, Delyon and Lavancier, *Bernoulli* 25 (2019), 1724–1754, DOI 10.3150/18-BEJ1033](https://doi.org/10.3150/18-BEJ1033), Theorem 2.5 (2.7), using Theorem 4.1 (Hermitian determinantal negative association) of the same article. These are one precise new direct reference application here, not part of the proof of the earlier Slater bound. For real bounded functions $f,g$ on configurations in disjoint bounded sets $I,J$ the result gives
\[
  |\operatorname{Cov}(f,g)|\le L_f L_g\iint_{I\times J}|P(x,y)|^2\,dx\,dy,              \tag{7}
\]
$L_f,L_g$ being their largest absolute change upon inserting one point. The sine kernel is a measurable Hermitian locally trace-class orthogonal projection, so Condition H holds. In particular $f,g$ **need not be monotone**. In the cited negative-association argument the four choices $L_f\#I\pm f,L_g\#J\pm g$ are increasing; summing the appropriate inequalities cancels the mixed terms and leaves the count covariance $-\iint|P|^2$. No negative sign for the bit covariance itself is claimed.

Take $I_i=[t_i-2R,t_i+2R]$, $t_1<\cdots<t_q$, $t_{i+1}-t_i\ge h>4R$. Suppose $4R$ is a positive integer. The mean of $\sin^2\pi(x-y)$ on either such interval is exactly $1/2$ for every fixed point in the other one. Since $|x-y|\ge(j-i)(h-4R)$ on $I_i\times I_j$, (7) uses the bound
\[
      \iint_{I_i\times I_j}|P(x,y)|^2\le g/(j-i)^2,
      \qquad g=\frac{(4R)^2}{2\pi^2(h-4R)^2}.                                          \tag{8}
\]
This remains true for irregular spacings. The discarded sign oscillation was not used for a pointwise kernel bound: the denominator is bounded first and only the positive squared sine is then averaged.

Let $B_i$ be the *local* truncated bits. For any event of their vector, split off the last bit: its indicator is $F(x,0)+y[F(x,1)-F(x,0)]$. The bracket is a function of $x$ on the union of the preceding windows, valued in $[-1,1]$; one insertion changes it by at most two. The last bit has add-one range at most one. Replacing the last bit by an independent copy of the same marginal therefore costs at most $2\sum_{i<q}\iint_{I_i\times I_q}|P|^2$ in event probability by (7). Repeating the splitting (or using TV contraction for tensoring with the removed marginal) gives a joint-law bound against **the product** of the $q$ local marginals without multiplying by $2^q$. Local-to-true coupling costs at most $qb$; the product of the local marginals costs at most another $qb$ to couple to independent *fair* bits. Hence
\[
 d_{TV}\bigl(\mathcal L(A(t_i):1\le i\le q),\mathrm{Bern}(1/2)^{\otimes q}\bigr)
       \le 2qb+2g\sum_{k=1}^{q-1}(q-k)/k^2 .                                             \tag{9}
\]
For the two-ones probability one can do better. $|\mathbb E B_i-1/2|\le b$. By bilinearity the difference between the true covariance and local covariance is $\operatorname{Cov}(A_1-B_1,A_2)+\operatorname{Cov}(B_1,A_2-B_2)$. These have absolute values at most $b/2$ and $(1/2+b)b$ using the sup norm of the **centered second or first indicator** respectively. The local covariance in absolute value is at most $g$ by (7). Therefore
\[
                  |p_*(t_2-t_1)-1/4|\le b(1+b)+g.                                      \tag{10}
\]
For large $h$, take an integer $R\asymp(h^2\log h/\log\log h)^{1/3}$ and $z=4\log R/\log\log R$. Formula (5) is $R^{-4+o(1)}$, so $b=O(\log R/(R\log\log R))$. Bound the sum in (9) by $2q$. It follows that (9) is $O(q(\log h/(h\log\log h))^{2/3})$, uniformly over the actual locations. This is a quantitative growing-sampling result for the **infinite sine** color, not a mixing assumption or a mixing result for the native physical tower.

## 3. Directed finite parameters and physical comparisons

Choose $R=70000$, $z=11/2$, and $t=18/5$ directly in (4). Since $V<.15$, $e^{18/5}<36.60$ and $(11/2)(18/5)=19.8$, the summed two-sided tail is at most $2e^{-15}<.000000625$. Formula (6) at $u=5.5/(\pi R)$ then gives $b<.00001655$. At the lower allowed $h=41^5/5$ one has $g<.00000758$, using $\pi>3.14159$ in both guards. By (10), $b(1+b)+g<.00002414$, proving (1). The harmonic sums in (9) at $q=8,4,3$ are $419017/44100,65/18,9/4$, respectively. Adding the corresponding iid all-equal probabilities gives genuine sine all-equal upper bounds $.008222$, $.125188$, $.250134$, respectively.

For the unchanged native map the prior finite template results gave all-equal probabilities $>1-q d$, with $d=.000418$ throughout $5\le n\le31$, $d=.08634$ at $n=32$, $d=.181591$ at $n=33$. Thus the full native/sine vector TV distances satisfy, in the same order, $>.9884$, $>.5294$, $>.2050$; at $n=33$ the complete pair-probability gap is $>.3184-.25002414>.06837$. At each dimension the physical and sine **one-point distributions coincide exactly**. At the low levels the stipulated physical circle can wrap, as previously; this does not change the stated fixed-lag tests. No other native dimensions and no infinite-subsequence separation are asserted by these readouts.

**Dependencies.** Direct: the intrinsic Cauchy normalization and actual weak-limit pin for the sine field, the preceding native binary-return theorem's centered tail variance identity and compact Fredholm calibration of the sine projection, and the published real-functional covariance bound/negative association above. The finite physical readouts additionally use the already independently verified multi-lag and level-33 template results. The sole new external identity is Poinas–Delyon–Lavancier 2019, DOI `10.3150/18-BEJ1033`, Theorems 2.5 and 4.1; the quantitative color estimates and tilted-variance derivation are given here. This is not a claim that negative association, a determinantal Laplace transform, or a new general DPP concentration principle was first discovered here.
