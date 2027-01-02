# Sharp-scale Bernstein concentration for signed two-point energies and the actual cold completion fibre

For the unmodified post-Heisenberg CUE statistic of this project, with mean
\(v_N=\mathbb E_{\rm CUE}V_N\), there are constants independent of both \(N\) and the tolerance such that
\[
 \log \mathbb E e^{t(V_N-v_N)}\le C t^2/N\quad (|t|\le cN),\qquad
 \Pr(|V_N-v_N|>u)\le 2e^{-c' N\min(u^2,u)}.                 \tag{1}
\]
In particular no logarithm of the tolerance, clipping of the statistic, small-displacement hypothesis, or asymptotic limiting point process is needed. The mechanism also treats nontranslation-invariant signed pair interactions with a bounded weighted degree. The statement concerns genuine finite CUE, and the resulting pathwise certificate below does not prove that the fixed native BGS input satisfies it.

## 1. Weighted matching concentration

Partition a random locally finite configuration into \(b\) disjoint cells, with occupancies \(n_i\), such that for constants \(s>0,M<\infty\)
\[
               \sup_i\mathbb E e^{s n_i^2}\le M .
\]
Assume the restrictions of the configurations to disjoint unions of cells are negatively associated: bounded increasing functions on two disjoint supports have nonpositive covariance, with the point-addition order. For every unordered cell pair \(e=\{i,j\}\), including loops, prescribe a real measurable kernel with absolute bound \(a_e\ge0\). Let \(H_e\) be its sum over all actual ordered point pairs in the corresponding two cells (one orientation for \(i<j\), all ordered pairs in the same cell for loops, optionally omitting the same particle). The two orientations of a global interaction on distinct cells can always be combined in its one kernel. Put
\[
         Z=b^{-1}\sum_e H_e,\qquad \Gamma=\max_i\sum_{e\ni i}a_e .
\]
A loop is counted once in this maximum. For \(\Gamma>0\),
\[
       \log\mathbb E e^{t(Z-\mathbb EZ)}
        \le C_{s,M}\,t^2\Gamma^2/b
        \quad\text{whenever } |t|\le c_{s,M} b/\Gamma .                 \tag{2}
\]
The zero-degree case is constant. A corresponding tail and moment estimate
\(\|Z-\mathbb EZ\|_q\le C_{s,M}\Gamma(\sqrt{q/b}+q/b)\) hold for every \(q\ge1\), by Chernoff and integration of the two regimes (or the Gamma integral).

To prove the assertion, split each kernel into its positive and negative parts before summing. Temporarily fix one sign and ignore its overall sign. For \(a_e>0\) the nonnegative normalized pair sum \(Y_e=H_e^{\pm}/a_e\) is increasing in restriction to its two cells and is at most \(n_i n_j\) (at most \(n_i^2\) for a loop). By the arithmetic-geometric mean inequality followed by Cauchy–Schwarz, \(\mathbb E e^{sY_e}\le M\), even without any independence between its two cells. Therefore for universal-in-e constants \(c,C>0\) depending only on \(s,M\),
\[
                  \log\mathbb E e^{u(Y_e-\mathbb E Y_e)}\le C u^2
                         \quad(|u|\le c).
\]
Indeed the exponential moment bounds every absolute centered moment by \(k!A^k\); the first-order Taylor term vanishes and the remaining series sums geometrically.

For a matching \(\mathcal M\) of unordered cell pairs, loops occupying one vertex, the \(Y_e\) depend on disjoint spatial supports. The jointly increasing exponentials have expectation of the product at most the product of their expectations by repeated negative association. The same holds for positive jointly decreasing factors: for a pair negate both decreasing functions, and induct using that the product of positive decreasing functions is decreasing. Truncation then monotone convergence covers unbounded exponentials, and centering constants factor out. Thus, for
\(S_{\mathcal M}=b^{-1}\sum_{e\in\mathcal M}(Y_e-\mathbb EY_e)\),
\[
           \log\mathbb E e^{uS_{\mathcal M}}\le C u^2/b
                     \qquad(|u|\le cb),                                   \tag{3}
\]
since a matching has at most \(b\) edges. This argument needs association for configurations on disjoint supports, not only pairwise negative covariances of counts. The original signed scores need not themselves be monotone.

For integer \(Q\ge1\), make \(\lfloor Qa_e\rfloor\) parallel copies of each edge, and let \(\Delta\) be the largest number of incident copies at a vertex (loops counted once). Greedy coloring of the copies uses at most \(2\Delta\le2Q\Gamma\) colors: when coloring a copy at most \(2(\Delta-1)\) previous copies meet either endpoint, and at most \(\Delta-1\) meet a loop. A color class is a genuine matching; identical parallel edges cannot share a color. For \(m_Q\) nonempty colors, the positive-sign sum with weights \(\lfloor Qa_e\rfloor/Q\), centered and divided by \(b\), is \(Q^{-1}\sum_{j=1}^{m_Q} S_j\). Hölder with all exponents \(m_Q\) and (3) give a log-MGF bound \(C t^2(m_Q/Q)^2/b\) as long as \(|t|m_Q/Q\le cb\). No independence of different colors is asserted, and an empty graph contributes zero. As \(Q\to\infty\) the finite weighted sum and its mean converge, and Fatou preserves the upper bound. Combine the two global signs by Cauchy–Schwarz at \(2t\) and \(-2t\). This proves (2). In the translation-invariant case there is also a shorter decomposition: each fixed nonzero cyclic displacement graph has degree at most two, and one may use disjoint matchings per displacement followed by weighted Hölder with its summable envelope.

## 2. Unmodified CUE spectrum and genuine band

Use the circle of unfolded circumference \(N\) with its \(N\) half-open unit cells. The genuine rank-\(N\) Fourier projection process obeys the dimension-uniform local tail
\(\Pr(n_i\ge h)\le C e^{-c h^2\log(2h)}\), proved by the Fourier feature Taylor approximation and restricted count determinant in 7f212e56 §1; in particular the required square-exponential moment is uniform. Negative association for the complete restrictions used in (3) follows from Russell Lyons, *Determinantal probability measures*, [Publ. Math. IHÉS 98 (2003), §6, (6.6)–(6.7), Corollary 6.6 with empty conditioning](https://pmihes.centre-mersenne.org/articles/10.1007/s10240-003-0016-0/), on the true finite equally spaced Fourier projection grid. For each fixed \(N\), the determinant probability of each ordered list on that grid is the usual squared Vandermonde times its Riemann weight and a constant. For our continuous pair kernel, the exponentials on any finite collection of cells are bounded for fixed \(N\), and only bin endpoints are discontinuities of positive codimension. Riemann passage from grid to circle proves precisely the required product comparisons, now for the actual pair functionals built from the positions, not just for cell counts. If one uses merely the abstract version, negative association is an explicit hypothesis, not a consequence of a tail bound.

For the prescribed real compact continuous weight \(w\), use the real part of
\(J_N(x)=N^{-1}\sum_m w(m/N)e^{2\pi i m x/N}\). Its pair sum, divided by \(N\), is exactly \(V_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2\), including self-pairs. The finite-tower cusp in the canonical tent-square creates no problem: \(\operatorname{TV}(w')<\infty\), and two finite summations by parts give \(|J_N(x)|\le C_w/(1+\operatorname{dist}_N(x,0)^2)\) as in 7f212e56 §2. Hence for distinct cells choose \(a_{ij}=2C_w'/(1+\operatorname{dist}_N(i,j)^2)\) to cover the two orientations, and a constant for the diagonal cells. The weighted degree is bounded independently of \(N\); substituting into (2) proves (1). The same holds for any such fixed signed weight (and uniformly under uniform kernel/envelope and bandwidth assumptions where relevant). The reference centering is the real finite mean, not the limiting number in place of its finite correction.

## 3. Complete physical aperture, with no small-tolerance or ambient-size log penalty

Observe one identified full matrix compression with \(r\ge1\) missing dimensions as in c3c9e9a0. All spectral completions arise from \(h_W U=(W\oplus I)U\), \(W\in U(r)\). Let \(g=V_N-v_N\) and \(p_0=\max(1,\lceil D\log(2D)\rceil)\), where \(D\le3r^2\) is the fixed ray-phase word length used there. For every integer \(p\ge p_0\) we have
\[
 \left\|\max_{W\in U(r)} |g(h_WU)|\right\|_{2p}
          \le C_w\bigl(\sqrt{p/N}+p/N\bigr).                              \tag{4}
\]
Specifically 7a9c27b8 §2, equation (5), bounds the \(2p\)-th moment on the left by
\(\exp[C_wD\log(2(p+1)D)]\,\mathbb E_{\rm CUE}|g|^{2p}\).
That transfer uses Schur orthogonality for the single Haar matrix and a mixed-derivative Sobolev estimate for \(g^p\) on the true phase word. It holds for arbitrary finite spectral weights of fixed bandwidth \(AN\) and real bounded coefficients; it does not assume the parameter values are independent. The \(2p\)-th root of the factor is uniformly bounded for \(p\ge p_0\). Inserting the moments of (1) gives (4). In particular
\[
       \mathbb E\sup_W |V_N(h_WU)-v_N|^2
         \le C_w\left[\frac{r^2\log(2r)}{N}
                  +\left(\frac{r^2\log(2r)}{N}\right)^2\right].          \tag{5}
\]
With probability at least \(1-2e^{-x}\), \(x\ge1\), the supremum is at most
\(C_w[\sqrt{(p_0+x)/N}+(p_0+x)/N]\): use (4) at \(p=\lceil p_0+x\rceil\) and Markov. It vanishes almost surely along all distinct increasing dimensions under any coupling for \(r^2\log(2r)=o(N)\) by the same estimate with \(x=3\log(2N)\). These bounds apply also to any determinant-calibrated subset of the fibre. The preexisting local weak-envelope theorem then gives joint weak/band certification in this same growth regime: for \(r\le N^{1/4}\), \(r^2\log(2N)=o(N)\) trivially; for larger \(r\), \(\log N\le4\log r\), so the prior hypotheses hold. The remaining \(\log(2r)\) relative to the sharp rank-\(\sqrt N\) obstruction is not eliminated; (5) does remove the extraneous ambient \(\log N\) at fixed/slow rank and every small-deviation logarithm in the band concentration.

**Priority and boundary.** The earlier root fixed-tolerance clipping argument 7f212e56, the fractional cap refinement and the polynomial growing-aperture Sobolev source 7a9c27b8 are direct predecessors. Equation (1) controls the actual signed spatial interaction through a monotone disjoint-support decomposition, rather than centering a crude bound on the clipped remainder. This is a finite CUE reference, not a claim that the deterministic native common-origin spectrum is negatively associated or is distributed as a unitary ensemble. The critical same-block ambiguity at \(r\asymp\sqrt N\), 7c619494, remains.
