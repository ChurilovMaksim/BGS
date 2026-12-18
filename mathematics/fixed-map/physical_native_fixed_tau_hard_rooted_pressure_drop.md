# Hard one-clock shrinking-seam event: strict signed pressure drop in a fixed geometric register

**BGS-TRACE-842.**
For the original fixed quantizer in a specified proper folded background, the hard rooted event \(|q_0|\le N^{-2}\) has the full background absolute-pressure exponent but a strictly smaller signed upper exponent. This is relative exponential cancellation, not absolute exponential smallness or the unmarked hard union over dates.

Use the centered five-digit language \(d\in\{-2,\ldots,2\}\) with no consecutive triples all \(-2\) or all \(2\); its proper cut is at q=1/2, well away from the tiny q=0 seam. The same proof applies to any fixed high-pressure recurrent component satisfying the displayed pressure gap below. Let \(T\) be the physical two-sided trapped set, \(W_m(T)=\sum_{x\in\mathrm{Fix}(\Psi^m)\cap T} e^{S_m\varphi(x)}\), with actual \(\varphi=-\tfrac12\log J^u_\Psi\), and
\[
         P_T=\limsup_m m^{-1}\log W_m(T),\qquad
         \kappa_T=\frac{2(P_T-\sup_T\varphi)}{\ell_+}-1 ,
                 \quad \ell_+=\log(5.85).
\]
The exact Gaussian amplitude comparison makes \(|\beta_{N,m}(x)|\asymp e^{S_m\varphi(x)}\), uniformly in the canonical band, with in fact \(1+O(mh^2)+O(e^{-c m})\) relative error. The literal centered five-digit entropy lower \(4.9\) and actual \(5.8\)–\(5.85\) rates give conservatively \(P_T>.693\), \(\sup_T\varphi<-.878\), so \(\kappa_T>.7\). All pressure quantities include the true Jacobian, not a constant-cat weight.

## 1. Weighted cylinder bound at exponential radii, purely finite-register combinatorics

On the coded \(T\), any two orbits with the same actual register word through a length-n contiguous block have
\[
                  |S_n\varphi(x)-S_n\varphi(y)|\le C_T            \tag{H1}
\]
with a single constant, independently of n or of the word. Indeed the nonlinear Dirichlet comparison gives q and p difference \(C(.2)^{\operatorname{dist}(\text{date},\text{block ends})-O(1)}\) on such a matched block. The same image labels are used in all interior generating equations; bounded endpoints come from the fixed compact trap. Sum the Hölder powers of these geometric distances for the actual Hölder potential. This works on any joint edge-label state window, even a trajectory with a nonperiodic continuation.

Restrict the finite state graph to recurrent strongly connected components, since any actual periodic orbit lies entirely in one of them. Let \(Z_T(n)\) sum the weights \(\exp(\sup_{\text{cylinder}} S_n\varphi)\) of all length-n edge words in such components, with finite two-sided continuations in their component. For each such path select a deterministic return connector from its last to its first vertex; the length is at most one fixed \(C_0\) because the graph is finite and strongly connected within that component. The result is a genuine closed register walk, and the original path is read in its first n edges, so for fixed added length the map on words is injective. Its actual original torus point is unique by the exact code/fold result; there is no extra winding multiplicity. Equation (H1) and the bounded connector weight imply
\[
       Z_T(n)\le C\sum_{j=0}^{C_0}W_{n+j}(T)
                   \le C_{\epsilon'}e^{(P_T+\epsilon')n}
                 \quad \text{for every fixed }\epsilon'>0.       \tag{H2}
\]
The finitely many small n can be included in the constant. No uniform recurrence of weighted periodic measures on exponentially fine cylinders is assumed.

Now let a physical torus ball have radius \(s\), and take any periodic point of T in that ball as center for comparison (empty intersections give zero). For all points of T in the same ball, the actual \(\Psi^{\pm k}\) distances are at most \(2s e^{|k|\ell_+}\). Choose a fixed small comparison radius less than the background's q-cut margin and the disjoint projected state-chart margin (both fixed since this is one fixed register). For every
\[
 |k|\le \left\lfloor \frac{\log(c_*/s)}{\ell_+}\right\rfloor
\]
those distances are below it. Then the actual real q lifts do not jump the fixed cut; the integer winding digit, nearest to \(6q_i-q_{i-1}-q_{i+1}\) up to the known tiny derivative error, is unchanged at interior dates, and the unique image/register state is the same (alternatively use the compact pairwise disjoint projected states). After discarding the fixed end memory and neighbor dates, the ball therefore fixes a **single centered full digit/image cylinder** of length
\[
                    L\ge (2/\ell_+)\log(1/s)-C .
\]
If \(L<m\), for each candidate period-m orbit in that cylinder its remaining \(m-L\) edges form a finite word in a recurrent component. The predetermined cylinder and remaining edge word identify the original root injectively. Its first block weighs at most \(e^{L\sup_T\varphi}\); apply (H2) to the remaining block. Combining with the uniform \(|\beta|\) equivalence above proves
\[
 \sum_{\substack{x\in T\cap\operatorname{Fix}\Psi^m\\ x\in B(s)}}|\beta_{N,m}(x)|
    \le C_{\epsilon'}e^{(P_T+\epsilon')m}\,
                       s^{\,2(P_T-\sup_T\varphi)/\ell_+}.         \tag{H3}
\]
The fixed \(O(1)\) end loss is absorbed in \(C_{\epsilon'}\). This is valid uniformly **at** \(s=e^{-bN}\) with a fixed sufficiently small \(b>0\): then \(L\simeq (2b/\ell_+)N<m/2\) in the band if, for example, \(b<.1\). Thus no periodic-Gibbs approximation at an uncontrolled scale is needed. Cover a physical q strip of width \(O(s)\) by \(O(s^{-1})\) such balls to get
\[
 \sum_{\substack{x\in T\cap\operatorname{Fix}\Psi^m\\
                  |q_0-a|_{\mathbb T}\le Cs}}|\beta_{N,m}(x)|
      \le C_{\epsilon'}e^{(P_T+\epsilon')m}s^{\kappa_T},           \tag{H4}
\]
uniformly in the strip center \(a\). The weighted comparison is to the **same fixed register pressure**, not the full unconstrained pressure. Optionally (H4) also holds for strips of the physical p coordinate and q after \(\Psi^{\pm1}\), by covering their smooth inverse images with \(O(s^{-1})\) balls using the fixed map's Lipschitz constants.

## 2. Shrinking hard interval and choice of the explicit pressure leverage

The proven smooth-mark input in the [validated smooth physical marks proof](physical_native_fixed_tau_smooth_physical_register_marks.md) gives constants \(c>0,B\ge1\) such that the signed physical q Fourier sum on the entire same T is \(\le C(1+|t|)^B e^{-cN}\), uniformly in t and all band clocks. Keep the exact hard rooted event
\[
               I_N=\{|q_0|_{\mathbb T}\le N^{-2}\}.
\]
Set \(s=e^{-bN}\) for any fixed \(0<b<\min(.1,c/(2B))\) further small enough that \(P_T-2b\kappa_T/7>0\). Convolve its interval indicator in the centered real lift with a fixed nonnegative, unit-mass \(C^\infty_c\) mollifier scaled to support \([-s,s]\). Its difference from the hard indicator is supported on the two boundary strips of width \(O(s)\), and has magnitude at most one. The sign estimate for the smoothed indicator is \(\le C s^{-B}e^{-cN}\): its Fourier transform is \(\widehat{\mathbf1}_{I_N}(t)\widehat\rho(st)\), \(|\widehat{\mathbf1}_{I_N}(t)|\le C\min(N^{-2},|t|^{-1})\), and \(\widehat\rho\) is Schwartz. Integrate the polynomial frequency bound directly; \(B\ge1\) and the \(1/|t|\) factor give \(O(s^{-B})\). The cap is therefore \(\le Ce^{-cN/2}\), though the boundary error need not be absolutely small.

Apply (H4) to the two true boundary strips, taking \(0<\epsilon'<2b\kappa_T/7\). Since \(m\le7N/4\), the resulting absolute boundary error is bounded by \(C e^{(P_T-2b\kappa_T/7)m}\). This proves the strict signed bound with explicit leverage
\[
 \left|\sum_{\substack{x\in T\cap\operatorname{Fix}\Psi^m\\|q_0|_{\mathbb T}\le N^{-2}}}
                 \beta_{N,m}(x)\right|
       \le C e^{(P_T-2b\kappa_T/7)m}+Ce^{-cN/2}.                 \tag{H5}
\]
The fixed number \(b\kappa_T>0\) is the gain from the actual periodic cylinder weight at exponential resolution. Do not replace the first term of (H5), generally still exponentially large in absolute terms, by an absolutely vanishing estimate. Smoothing at an even finer boundary would forfeit the Fourier schedule exponent unless the polynomial cost is improved.

## 3. For the centered five-digit background, the anchored hard event actually has full background absolute exponent

This checks that (H5) drops an exponent compared to the same hard event's absolute size, not just a worst-case upper envelope. Its exact 100-state digit/image graph is strongly connected with a self-loop at seed \((0,0,0)\). From a state, after its forced j update choose two middle digits \(a,b\in\{-1,0,1\}\); their image difference \(b-a\) covers every residue, so then two zeros reach the seed in four edges. Conversely from the seed two middle digits followed by the desired last two digits reach any target \((d_{\rm prev},d,j)\), by selecting the same image difference; the intervening middle breaks all forbidden extreme triples. Thus all connectors can have exactly four edges and the seed self-loop permits arbitrary additional length.

It follows directly that \(m^{-1}\log W_m(T)\) converges to its limsup. For clarity, choose one large \(m_0\) near the limsup, and one rooted starting state holding at least \(1/100\) of its weighted cycles. Concatenate arbitrary such \(m_0\)-cycles at that state; each block loses only the fixed (H1) amount of log weight. Close any remaining length between 8 and \(m_0+7\) by eight steps from/to the seed and extra seed self-loops. Distinct concatenated code blocks are distinct rooted points. Taking \(m_0\) arbitrarily large and close to the limsup gives the lower for every large m, with arbitrarily small fixed error in its exponent. All weights here are the actual Hölder potential.

Now prescribe at the rooted date a centered all-zero fixed-point guard of \(r=O(\log N)\) edges with image \(j=0\), long enough that the center is within \(N^{-2}\) of q=0 by the actual nonlinear Dirichlet barrier. It starts and ends at the seed. For every closed background word of length \(n=m-r-8\) and its rooted initial state, extend it to a closed length-m word by this guard and the two four-edge connectors. Such extension is injective, reading the n block at its fixed location, and the first n phases of the original periodic code change by only a bounded log-weight distortion (H1); the guard and connectors cost at most \(O(\log N)\) in log weight. The weighted absolute mass of these rooted hard-seam hits is thus \(\ge e^{-O(\log N)}W_n(T)\), up to the uniform exact amplitude factor. Since \(n=m-O(\log N)\), the whole rooted hard event in (H5) has true exponent \(P_T\) at all band clocks, upper by the background mass and lower as just shown. No positivity of the signed sum is assumed: (H5) gives exponential cancellation *relative* to this actual absolute event mass.

With additional fixed isolated-neighbor/p cutoffs one can use the real nonprotected true reference guard instead of the zero guard and fixed finite connectors, provided that independent thickness witness is used. The base statement above has no such dependency. The absolute exp-small **unmarked selective** classes from the alternating/nonprotected guard notes are separate; (H5) is a weaker per-clock signed upper on a much broader genuinely hard rooted event.
