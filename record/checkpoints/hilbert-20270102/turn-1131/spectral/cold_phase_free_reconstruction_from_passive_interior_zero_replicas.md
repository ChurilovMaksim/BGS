# Phase-free reconstruction of the entire cold spectrum, multiplicities and nonvacuum escaped tag from passive interior resonances

**Theorem.** In any genuine common-origin cold subsequential experiment, use arbitrarily many independent true Haar ports on the *same* prescribed unheated unitary, with the *same* common origin. Observe from each port only the point measure of its strictly interior complex resonances; do not observe the multiplicative Schur phase, the first-return field, residues, or closed eigenangles. The joint law of these arrays for all finite numbers of ports determines the full limiting unmarked point-process law, including atom multiplicities, even after possible loss of local mean density. On every nonempty underlying configuration it also determines the entire augmented unmarked meromorphic field, in particular its additive real Hilbert tag in any fixed regularization. A vacuum's additive constant is observationally invisible (all interior arrays are empty), and no hidden mass that escaped local weak convergence is claimed recovered.

This is an identification from *replica laws*, not an inference from the one-port marginal or from a sign test on a single port. The reconstruction has an explicit local small-depth statistic. Throughout work in the upper half-plane with radian-unfolded $\Re z$, inward depth $\Im z$. Take dimension limits first, then boundary depth $d\downarrow0$. This order is not exchanged with differentiation of a finite resonance density.

## 1. Conditional model actually supplied by the cold experiment

Use the true marked compactification/Schur-field representation of Neumann d67a6082 (true resonance depth census), 63e45eb4 (frozen port with escaped scalar), and the centered exponential series in turn-0008 (quenched depth extremum, §2). Write the original locally finite unmarked limit as $X=\sum_{t\in S}m_t\delta_t$ with positive finite integer multiplicities. One has $\sum_t m_t/(1+t^2)<\infty$ almost surely by stationarity and mean intensity at most $1/(2\pi)$. Conditional on this configuration and its escaped scalar, the true one-port Herglotz field is
\[
 H(z)=H^0(z)+2i\sum_{t\in S}\frac{G_t-m_t}{z-t},\qquad
 H^0(z)=i c + 2i\sum_{t\in S}m_t
       \left[\frac1{z-t}+\frac{t}{1+t^2}\right],                       \tag{1}
\]
where $c$ is real in this regularization and $G_t\sim\Gamma(m_t,1)$ are independent. In particular removing a pole from $H$ does NOT introduce an independent random imaginary constant. The centered series is conditionally $L^2$ off the sites, its derivative has absolutely summable local tails almost surely, and (1) gives a meromorphic extension across the finite real line. These statements also follow directly by summability just noted; the sole unmarked ambiguity is the imaginary additive constant supplied by the compactification, not a linear term. The observed points are the zeros of $H-1$ in the open upper half-plane, equivalently the zeros of $(H-1)/(H+1)$. Their multiplicity is their analytic order. No boundary zeros are observed.

With $r$ independent Haar ports at each finite $N$ these are $r$ independent mark arrays conditional on the SAME augmented closed data in the limit. To check rather than assume this extension, restrict first to a bounded list of closed labels in a common compact window. Each row has the genuine normalized independent-exponential representation throughout this window; its normalizing full-dimension variance is $1/N$, and rows are independent conditional on the actual finite input and origin. Truncation by label number costs arbitrarily little by exact common-origin first intensity. The existing one-row centered Hilbert-tail comparison with the *unmarked* anchor extends by a union bound for fixed $r$, not by independently sampling an escaped tag. Pass to the tagged base sublimit and then let the cutoff grow. Local field convergence gives interior zero convergence by Hurwitz on interior continuity compacts; a nonempty field is not identically 1 and a vacuum field is a purely imaginary constant. This verifies the actual annealed finite-replica statement. Countably many limiting rows are specified by these consistent finite-dimensional laws; no claim that one finite row equals the replica ensemble.

## 2. Boundary detector: empty intervals cost faster than any power, a true site has its multiplicity as its exact power

All following probabilities are conditional on $(X,c)$ (fixed for this proof). For a compact nondegenerate interval $I$ disjoint from the support, the positive random variable
\[
 A_I=2\sum_t G_t/\operatorname{dist}(I,t)^2
\]
has a finite exponential moment for some positive parameter depending on the configuration and interval. Indeed the coefficients are bounded, their multiplicity-weighted sum is finite, and the product of Gamma mgfs converges for sufficiently small parameter by the logarithm series. Since $\Re H(u+ib)=2b\sum_tG_t/[(u-t)^2+b^2]$, an interior zero over $I$ with $0<b\le d$ requires $A_I\ge1/d$. Its probability is $\le C_{I,X}e^{-c_{I,X}/d}$ (zero on vacuum). No uniformity of these constants in $X$ is needed.

Now suppose $I$ has exactly one site $t$ in its interior and no endpoints in $S$, with multiplicity $m$. Let
\[
 E(z)=H(z)-\frac{2iG_t}{z-t},\qquad E(t)=iK .
\]
This exterior field is independent of $G_t$ conditional on $(X,c)$, including its value at $t$. Use $A_I$ defined as above summing **only exterior** sites. On the rectangle $\Re z\in I$, $0\le\Im z\le1$, we have $\Re E(z)\le(\Im z)A_I$, $|E'(z)|\le A_I$. Also $K$ has all polynomial moments: its centered random term is $\sum_{x\ne t}2(G_x-m_x)/(t-x)$ with bounded coefficients and summable multiplicity-weighted squares, so its two-sided exponential mgf is finite near zero by the centered Gamma product. Its conditional mean is the finite-part imaginary value of $H^0$ at $t$. Therefore $B=1+|K|+C_I A_I$ has all moments and bounds $|1-E(z)|$ on this rectangle.

A solution $H(z)=1$ in the rectangle with $0<b=\Im z\le d$ obeys the exact two identities
\[
    (z-t)(1-E(z))=2iG_t,\qquad
    G_t=\frac{b\,|1-E(z)|^2}{2(1-\Re E(z))}.                            \tag{2}
\]
The second follows by taking the imaginary part of $z-t=2iG_t/(1-E(z))$. On $dA_I\le1/2$ existence forces $G_t\le d B^2$. Thus the conditional-on-exterior probability of any such zero is bounded by $C_m d^m B^{2m}$ there, by the near-zero Gamma CDF. The complementary $dA_I>1/2$ has probability $O_{I,X}(e^{-c/d})$.

For a fixed exterior realization, as $g=G_t\downarrow0$ there is exactly one nearby root, by the analytic implicit function theorem at $z=t$, since $1-E(t)=1-iK\ne0$. It satisfies
\[
 z=t+2i g/(1-iK)+O_E(g^2),\quad
 b=2g/(1+K^2)+O_E(g^2),\quad
 (\Re z-t)/b=-K+O_E(g).                                                 \tag{3}
\]
For small $d$ the cutoff enforces $g=O_E(d)$ by (2), and **every** qualifying root is actually in this unique disk: $|1-E(z)|\ge1-\Re E(z)\ge1/2$ gives $|z-t|\le4g$. The positive linear derivative in (3) makes the small-$g$ depth cutoff monotone. These are pathwise arguments before integrating over the unbounded exterior.

Write $L_I(d)$ for the event of at least one such observed zero. On it select any one of the finite points in this strip measurably (e.g. the deepest, then the leftmost). Finiteness down to the real boundary holds on compact intervals by the meromorphic extension, with poles of $H$ not zeros of $H-1$. Then for every bounded continuous $h$,
\[
 \lim_{d\downarrow0} d^{-m}\mathbb E\!\left[
 {\bf1}_{L_I(d)}\,h\!\left(b/d,(\Re z-t)/b\right)\mid X,c\right]
 =
 \frac1{2^m(m-1)!}\,
 \mathbb E\!\left[(1+K^2)^m\int_0^1 u^{m-1}h(u,-K)\,du\mid X,c\right].
                                                                         \tag{4}
\]
For fixed exterior, change variables using (3) in the Gamma density $g^{m-1}e^{-g}/(m-1)!$ at zero. The uniform integrable domination after dividing by $d^m$ on the retained exterior is $C_m\|h\|_\infty B^{2m}$; the rejected probability is superpolynomial. This proves (4), with no unconditional local moment premise. In particular
\[
 \Pr(L_I(d)\mid X,c)\sim
        d^m\,\mathbb E[(1+K^2)^m\mid X,c]/(2^m m!)>0 .
\]
A raw union of the supports of infinitely many weakly constrained port fields could falsely see empty intervals through rare huge exterior marks. The distinction between exponential and polynomial here is essential.

## 3. Reconstruction from only the replicated interior zeros

The empirical probability law of the countably many conditionally iid interior zero measures determines almost surely their conditional probability measure $\Lambda=\mathcal L(\mathcal Z\mid X,c)$: apply the bounded iid strong law to a countable convergence-determining class on the space of locally finite point measures on the open half-plane. In particular $\Lambda(L_I(d))$ is known for rational $I,d$; these events are Borel via increasing compact tests away from the boundary. The reconstructed conditional measure is available for further Borel tests chosen from itself, not just for a new independent scalar observation.

Almost surely no deterministic rational endpoint is a site, by stationarity. Disjoint rational compact intervals have superpolynomial probabilities by §2; any rational interval containing a site has at least polynomial probability, by a smaller compact isolating interval and (4). The complement of the union of interiors of empty rational intervals therefore reconstructs the closed locally finite support $S$. In any rational interval isolating one recovered $t$, its integer weight is the observable limit
\[
              m_t=\lim_{d\downarrow0}\frac{\log\Lambda(L_I(d))}{\log d},
\]
for example along $d=2^{-j}$. Hence $\Lambda$ determines ALL of $X$ measurably; local enumeration/isolation of the reconstructed set is possible with a countable rational grid. Vacuum is recognized exactly by empty support.

On each nonempty configuration (4) also gives the law of $-K$ at one recovered site. Indeed the selector's tilted tangential distribution is proportional to $(1+K^2)^m$ times the original law; multiply by $(1+v^2)^{-m}$ and normalize to undo this strictly positive bias. The resulting signed first moment is finite by §2. Thus $\Im\operatorname{FP}_t H^0=\mathbb E K$ is determined. Formula (1) gives the imaginary constant $c$ by subtracting
\[
    2m_t\,t/(1+t^2)
      +2\sum_{x\ne t}m_x[1/(t-x)+x/(1+x^2)]
\]
from this value. Both regularized sums converge absolutely and no phase reconstruction on one individual row has been asserted. When $X$ is empty no $K$ can be read; any purely imaginary constant yields identical empty zero arrays. This proves the claimed information boundary.

**Unheated implication.** For any prescribed simple physical family, including the actual BGS tower, if for every fixed $r$ the jointly rooted passive interior zero-array law of $r$ independent genuine openings tends to that of a reference augmented cold spectrum with iid true ports, then the original unheated rooted weak law tends to that reference's unmarked law. Indeed extract any augmented base sublimit using the existing scalar-tag compactification; the shared-tag representation above gives its consistent infinite-replica law. This law equals the reference one by equality of all finite marginals; the measurable reconstruction gives equality of the original unmarked laws. In particular a genuine CUE/Sine reference supplies a strictly phase-free sufficient test; it requires jointly correct open replicas, NOT merely the one-port radial law, equal one-port interior correlations, or stationarity. Neither native joint agreement nor uniform pair integrability follows here. Compared with prior conditional-odd-phase criteria, the new result is recovery from zero arrays alone for arbitrary non-Sine/multiple/lost-density inputs and explicit boundary exponents, not a proof of universal local statistics for the actual map.
