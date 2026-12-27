# Adjacent-genus Weingarten coefficient bound and individual coefficient recovery

**Registry:** BGS-TRACE-1752. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**New short consequence of the registered Nissim input.** The positive first-upward-step factorization in Nissim's proof, not an additional external estimate, sharpens the previously used leading-relative tail to a relative bound at the last retained genus. In the actual exponentially accurate conditional moment window, this recovers individual positive path-count coefficients after removal of all lower genera, uniformly even for growing genus.

## 1. Fixed positive first-upward-step operator

Fix r and let \(\mathscr S_r=\bigsqcup_{n=0}^r S_n\). For any \(\sigma\in S_n\), write \(|\sigma|=n-\#\mathrm{cycles}(\sigma)\), and let \(p_g(\sigma)\) count the directed paths from \(\sigma\) to the empty permutation with \(n\) dashed deletions and \(|\sigma|+2g\) solid arrows in the unitary Weingarten graph. This is precisely [Nissim, *Sharp estimates for large N Weingarten functions*, arXiv:2502.15892v2, §2.2 (printed p.4), eqs. (1.4),(2.1)](https://arxiv.org/pdf/2502.15892v2): a solid step is \(\sigma\mapsto(i\,n)\sigma\), \(1\le i<n\), and a dashed step deletes \(n\) only when \(n\) is fixed. Each solid step either decreases or increases \(|\sigma|\) by exactly one, each deletion leaves it unchanged.

Define a matrix \(K\) of nonnegative integers on this finite disjoint-union state space: \(K_{\sigma,\eta}\) counts all partial paths starting at \(\sigma\) with only downward solid steps and dashed steps until their **last** step, a single upward solid step whose endpoint is \(\eta\). This count is finite: the length before the last step is at most \(|\sigma|+n\), since a downward solid step decreases the nonnegative norm by one and each dashed step decreases the nonnegative level by one. In particular K depends on the state space (maximum r), not on g.

For every \(g\ge1\), every path counted by \(p_g(\sigma)\) has at least one upward step: the total solid count is \(|\sigma|+2g\) while the net decrease is \(|\sigma|\), so exactly g of its solid steps are upward. Split the path at the first upward step. If its prefix has a downward solid steps before the one upward, then the endpoint \(\eta\) has \(|\eta|=|\sigma|-a+1\), and the number of remaining solid steps is
\[
  |\sigma|+2g-a-1=|\eta|+2(g-1).
\]
The remaining dashed steps are exactly the level of \(\eta\). Therefore the remaining path is counted by \(p_{g-1}(\eta)\). Conversely, concatenating any such first-upward prefix with any such suffix yields one path counted by \(p_g(\sigma)\); its first upward step is uniquely the cut. This proves the exact finite-state recurrence
\[
   p_g=K p_{g-1},\qquad g\ge1 .
\tag{A}
\]
It is the matrix form of the first-step factorization used in the source §3.4, eq. (3.4) (printed pp.9–10), and in the proof of Lemma 3.18 (printed p.12). Rows for levels 0 and 1 vanish, consistent with \(p_g=0\) there for g≥1.

By Nissim Corollary 3.17 (printed p.12), \(p_1(\sigma)\le C_{\rm W} n^3 p_0(\sigma)\), \(C_{\rm W}=6\sqrt8\cdot10^6\), valid over all levels n≤r. Thus on the full finite state space \(Kp_0\le C_{\rm W}r^3p_0\) componentwise. Since K is nonnegative, applying \(K^g\) to this inequality, with (A), proves the **adjacent-genus bound**
\[
        0\le p_{g+1}(\sigma)\le C_{\rm W}r^3 p_g(\sigma)
                          \quad(g\ge0,\ \sigma\in\mathscr S_r).
\tag{B}
\]
We do not attribute (B) as a literally separately stated theorem in Nissim; it is this immediate positive-operator consequence of his own exact first-upward decomposition and leading-to-first bound. It is stronger than using solely his displayed Lemma 3.18 estimate \(p_g\le (C_{\rm W}r^3)^g p_0\).

For every level \(n\ge2\), \(p_g(\sigma)\ge p_0(\sigma)\ge1\): take any prescribed \(p_0\)-path and prepend g repetitions of the two solid arrows \(\sigma\mapsto(1\,n)\sigma\mapsto(1\,n)^2\sigma=\sigma\). Both arrows are always allowed at the same level n (irrespective of whether a dashed deletion is available there); this adds exactly 2g solid edges, then follows the original path. Distinct p0 paths give distinct extended paths. The source §2.3 Lemma 2.3 gives \(p_0(\sigma)=\prod_C\mathrm{Cat}(|C|-1)\ge1\). This also explicitly checks positivity for every growing G, except the admitted trivial level r=1 where all g>0 counts vanish.

## 2. Last-genus relative Haar tail and actual conditional coefficient

Let \(x_N=C_{\rm W}r^3/N^2<1\). By (B), for every \(\pi\in S_r\), \(G\ge0\),
\[
 \sum_{g>G}p_g(\pi)N^{-2g}
 \le p_G(\pi)N^{-2G}\,\frac{x_N}{1-x_N}.
\tag{C}
\]
No lower bound beyond positivity of p_G and no fixed-genus asymptotic is needed.

Now assume the actual Heisenberg exponential operator estimate established in heisenberg-strong-growing-genus.md, under \(X=N\beta^2\to\infty\), \(Xr^4=o(N^{1/4})\): uniformly all h and m≥aN,
\[
 \|\mathcal M_{h,m}^{(r)}-P_{N,r}\|_{2\to2}\le\epsilon_N=C_a e^{-c_aX}.
\]
It acts on normalized-HS superoperator, hence for a matched distinct-index balanced entry monomial \(F_\pi\) (for r≤N) its actual expectation \(w_{\pi,h,m}\) differs from \(\operatorname{Wg}_N(\pi)\) by at most \(\epsilon_N\). Indeed the entry is the matrix coefficient between the two normalized unit matrix elements \(N^{r/2}E_{i,i'}\) and \(N^{r/2}E_{k,k'}\), so no dimension factor enters the unnormalized scalar Wg. The chosen distinct row/column tuples isolate a unique Haar permutation pair, with the corresponding \(\pi\).

For r≥2, define the residual after removing the exact earlier terms, in coefficient units:
\[
 A_{G,\pi,h,m}
 =\frac{N^{2G}}{p_G(\pi)}
    \left[
       (-1)^{|\pi|} N^{r+|\pi|}w_{\pi,h,m}
         -\sum_{g=0}^{G-1}p_g(\pi)N^{-2g}
    \right].
\]
The empty sum for G=0 is zero. The exact signed path expansion plus (C) yields the uniform relative **individual coefficient** recovery
\[
 \boxed{
 |A_{G,\pi,h,m}-1|
 \le \frac{x_N}{1-x_N}
       +\frac{\epsilon_N N^{r+|\pi|+2G}}{p_G(\pi)}
 \le \frac{x_N}{1-x_N}+\epsilon_N N^{2r-1+2G}.}
\tag{D}
\]
Under the same condition \((r+G)\log N=o(X)\) as the prior leading-relative law, the right side is \(o(1)\), since (1) forces r=o(N^{1/16}), in particular x_N→0. This now resolves the **G-th contribution itself** after subtraction of all earlier, exactly known path-count contributions, uniformly even for G growing polynomially with N in the stated sufficient corridor. It does not merely compare the native error to the bare power \(N^{-2G}\) while leaving the Haar tail uncontrolled at the true coefficient scale. It does not imply recovering unknown lower terms from noisy data without that subtraction, or topology of unrelated trace-formula diagrams.

For arbitrary signed insertion contraction, the same argument controls the Haar tail relative to the absolute sum of actual genus-G weights rather than to leading weights:
\[
 {\rm tail}\le \frac{x_N}{1-x_N}\sum_{\sigma,\tau}
       |a_{\sigma,\tau}|\,N^{-|\sigma^{-1}\tau|-2G}
                            p_G(\sigma^{-1}\tau),
\]
with precisely the \(a_{\sigma,\tau}\) of the audited normalized-HS Gram formula; the raw error still \(\epsilon_N\|C_{\rm ins}\|_1\). A signed total may cancel, so no relative signed contraction claim is made.

## 3. Verification boundary

The independent exact small-degree replay audit-nissim-adjacent-genus-replay.py computes p_g by a direct solid-step counting recursion, and K by a separate recursion stopping at the first upward step. At maximum r=2,…,6, all states and g=1,…,7 give 7,532 exact checks of (A), adjacent inequality with the actual finite first-ratio maximum, and positivity p_g≥p0 at level ≥2. Observed exact maxima of p1/p0 over all levels ≤r are 1,5,20,42,85 respectively. They are small finite sanity checks, not a proof of the global source bound. The proof of (B) is the general positivity argument above.

Nissim is already registered for BGS-TRACE-1730, and the precise §2.2, §3.4 eq.(3.4), Cor.3.17 and Lemma3.18 proof are used here; no new paper/source is needed. This is an elementary additional consequence of the registered external result, not an assertion of priority. The native exponential transfer, not the combinatorial genus counts themselves, is the load-bearing new model-specific input.
