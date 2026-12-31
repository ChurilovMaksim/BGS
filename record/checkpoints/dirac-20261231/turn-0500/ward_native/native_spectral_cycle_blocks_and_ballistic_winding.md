# A cyclic spectral gauge: complete positive-contrast graph deletion, absolute Heisenberg winding concentration, and the remaining near-level pin

## Statement and scope

Take the literal fixed native unitary of TRACE-113, at its original fixed parameter and through all sufficiently large odd dimensions. No averaging of kicks, eigenvalues, bases or couplings is introduced. Put \(p_m=\operatorname{Tr}U_N^m\) and fix \(0<a<b\), \(A=e^{-(b+a)/N}\), \(C=e^{-(b-a)/N}\), \(F_Q(z)=\det(I-CzQ)/\det(I-AzQ)\), \(Z_N=e^{-2a}|F_U|^2\), as in TRACE-2466. We prove the following results for the same, unheated observables.

* For any \(0<\eta<2/3\) set \(K=\max(2,\lfloor(\log N)^\eta\rfloor)\). There is an explicit, spectrum-dependent unitary basis with blocks of order \(K\) or \(K+1\). In the complete Eulerian edge-graph expansion of the determinant ratio in this basis, discard every graph having even one connected component that does not span its entire block. The discarded part has supremum norm \(O_a(K^{3/2}/\log N)\) on the *physical closed unit disk*. Coefficients of all retained labelled graphs are unchanged. This permits any fixed products, angular translates and fixed signed combinations of the bounded positive probes. The number of blocks is of order \(N/K\), not bounded.
* For \(m\in[c_0N,c_1N]\), in the full two-shore path expansion of \(|p_m|^2\), paths outside a forward-winding window of relative width \(O(K^{3/2}/\log N)\), or not spanning their blocks, can be removed with an **absolute** discarded pair weight \(O(N^2e^{-cN\sqrt K/\log N})\), before computing any complex cancellation. There is also a signed convolution formula using only the first \(O(m/\log N)\) defect powers at exponentially small signed error.
* There is a separate, *uniform at every origin* positive-contrast formula: retain only the nearest actual eigenlevel of each block, with its exact scalar pin. The resulting product brackets the entire positive pin within a multiplicative factor \(\exp(O_{a,b}(K/N))\), independent of how coherently the blocks align. The remaining convolution/near-level product is in general indispensable. Two simple comparison sequences of discrepancy \(o(1/\log N)\) have separated positive pins and radically different canonical scalar.
* This is a deterministic representation of the actual map in an **eigenangle-dependent non-position basis**, not the removal of any prescribed native position graph, primitive history or original matched/unmatched individual summand. It gives no new numerical limiting value for the distinguished pin, no cancellation estimate for the original unmatched observable, and no proof of BGS. In particular these conclusions by themselves cannot distinguish the literal map from the counterexamples below.

## 1. Balanced clocks for arbitrary dimension; the exact conjugacy

Write \(e(x)=e^{2\pi i x}\). With sorted phase turns \(\theta_j\in[0,1)\) (\(0\le j<N\), including multiplicity), let \(D\) be the supremum of the absolute difference of the anchored normalized counting function and \(x\), including both one-sided limits. TRACE-113 gives \(|p_h|\le C_0\beta^h,\ \beta>1\) for all sufficiently large odd \(N\). The Erdős--Turán inequality with \(H=\lfloor\log N/(2\log\beta)\rfloor\) gives \(D=O(1/\log N)\): the Fourier sum is at most \(O(N^{-1/2}\log(H+1))\), with the cutoff term \(O(1/H)\). This input, including order matching with ties, is also documented in section 2 of native_order_shift_bott_qualitative_egorov_obstruction.md; an original source is P. Erdős and P. Turán, “On a problem in the theory of uniform distribution. I”, [1948 paper](https://users.renyi.hu/~p_erdos/1948-02.pdf). The rest is finite algebra and elementary estimates.

Write \(N=BK+r,\ 0\le r<K\); for large \(N\), \(B\ge r\). Use \(B-r\) blocks of size \(K\) and \(r\) of size \(K+1\). Within a group of \(n>0\) size-\(k\) blocks mark block \(s\) by \(\phi_s=s/(nk)\) and give it templates \(\phi_s+j/k\), \(0\le j<k\). Across a size group these templates constitute exactly the \(nk\)-clock. The merged list has counting error at most two labels on each anchored initial arc. Match sorted actual phases to the sorted template list, breaking ties arbitrarily. A sorted rank differs from its empirical quantile by at most \(D+1/N\) in turns (bound the counts strictly below and at the rank); the template analogue is at most \(3/N\). Thus every actual eigenvalue differs from its assigned complex template by at most
\[
 \delta=2\pi(D+4/N).
\tag{1}
\]
This construction avoids a long-block \(1/K\) phase seam from naively interleaving ranks modulo \(\lfloor N/K\rfloor\). Any orthonormal basis of a repeated eigenspace can be used.

For each assigned ordered block transform its eigenbasis by the finite Fourier matrix. In this basis \(W=\bigoplus W_s\) is exactly conjugate to \(U\), \(W_{xy}=u_{x-y}\) with
\[
 u_d=k^{-1}\sum_{j=0}^{k-1}\lambda_j e(-jd/k),\quad
 \alpha=u_1,\quad W_s=\alpha S+R,\quad S_{xy}=\mathbf1_{x-y=1\ (k)}.
\tag{2}
\]
The two circulants commute. With \(l=K+1\), \(|\alpha|\le1\), \(|\alpha-e(\phi_s)|\le\delta\), \(\|R\|_{\rm op}\le2\delta\). By Parseval and least squares about the constant phase, \(\sum_{d\ne1}|u_d|^2=1-|\alpha|^2\le\delta^2\). Thus \(q_s=\sum_{d\ne1}|u_d|\le\sqrt l\,\delta\); put \(q=\max_s q_s\).

## 2. Absolute proper-support activities, with the factor of k saved by closure

Read a path in the direction in which a step is \(d=x_{\rm next}-x_{\rm old}\) modulo \(k\); the trace orientation may always be indexed this way. For a closed path of length \(m\ge1\) supported on a strict subset of its block let \(h\) be the number of steps other than \(1\), counting multiplicity. There must be a defect, since a nonempty closed pure-forward path visits every vertex. Between consecutive defects *cyclically* there are at most \(k-1\) forward steps; otherwise all vertices are visited. Hence \(m\le kh\). For any ordered list \(d_1,\ldots,d_h\) of the defects, closure gives the further condition
\[
                       m-h+\sum_i d_i\equiv0\pmod k.
\tag{3}
\]
At most \(h+1\) integers \(m\in[h,kh]\) satisfy this congruence. For each there are at most \(\binom{kh}h\le(ek)^h\) choices of defect slots. Dropping every other support restriction and using \(|\alpha|\le1\), the total absolute weight of all proper rooted closed paths of *all lengths* out of one fixed site is at most
\[
              \sum_{h\ge1}(h+1)(ekq)^h=O(kq)
                    \quad(ekq\le1/2).
\tag{4}
\]
Without (3), a factor of order \(k\) is lost. For fixed \(N\) this also converges on a neighborhood of \(|z|\le1\): in the proof weight length \(m\) by \(t^m\), \(t>1\) sufficiently close to 1, using \(m\le kh\).

Give every edge an independent formal variable. The logarithm of the full ratio is a sum of rooted closed walks, each carrying the factor \((A^m-C^m)z^m/m\). Its absolute value per weight is at most \(C-A\le2a/N\) for \(|z|\le1\). In every monomial decomposition of a *connected* proper-support graph into this exponential of walks, every constituent walk is proper. Therefore the sum of absolute coefficients evaluated in edge moduli over such connected graphs is at most \(\exp(L)-1\), where \(L\le(2a/N)\sum_x O(lq)=O_a(lq)\) by (4). The exponential majorant overcounts disconnected graphs and disconnected choices whose union spans a block; that is harmless. In particular if \(B_I\) is the true signed sum of bad connected components of support exactly \(I\), \(\epsilon=\sum_{I\ne\varnothing}\sup_{|z|\le1}|B_I(z)|=O_a(lq)\). The neighborhood convergence just established applies to all of these activities. Cross-block graph monomials vanish.

Now use the exact disjoint-component inclusion--exclusion of TRACE-2466 in this basis:
\[
 F_{\rm trim}=\sum_{\mathcal I\ {\rm disjoint}}(-1)^{|\mathcal I|}
        \prod_{I\in\mathcal I}B_I\,F_{W_{\widehat{\cup\mathcal I}}}.
\tag{5}
\]
Families of sets are unordered and the empty family is \(F_W\). A graph with \(t\) bad components is counted with net weight \((1-1)^t\), and the compression in (5) completes with **all** other possible components. Every such compression has eigenvalues in the unit disk, and the scalar maximum \((1+C)/(1+A)\le\sqrt{C/A}\) shows \(|F_Q|\le e^a\). Hence
\[
 \sup_{|z|\le1}|F_W-F_{\rm trim}|\le e^a(e^\epsilon-1)
              =O_a(l^{3/2}\delta)=o(1).
\tag{6}
\]
The uniform contrast \(2a/N\), not a one-block error multiplied blindly by \(N/K\), is essential. The remaining full graphs factor blockwise: their formal series is the product over blocks of one plus the activity of one connected spanning graph. Each factor is defined analytically by (5) in its own block, without absolute convergence of the unrestricted full graph series on the unit circle. Fixed products of \(Z_N\) or shifted probes, and their fixed finite signed combinations, are stable by the telescoping product identity and (6). Accuracy-dependent coefficients in TRACE-2446 are fixed before the limit, not uniform in the simultaneous accuracy limit.

## 3. Absolute ballistic winding and an exact signed resummation

Choose a positive constant \(\Gamma\) so (1) is at most \(\Delta=\Gamma/\log N\) for large \(N\); use this upper envelope even for exact clocks. Put \(Q=\sqrt l\,\Delta,\ d_m=\lceil6mQ\rceil\). With nonnegative step representatives \(0,\ldots,k-1\), winding \(w\) of a closed path is defined by \(kw=\sum d_i\). A path with \(h\) defects satisfies
\[
                       |kw-m|\le k h.
\tag{7}
\]
The total absolute weight of closed paths, out of a fixed root, with \(h>d_m\), after even dropping closure, is at most
\[
 2^{-d_m}(1+2q)^m\le \exp[-(6\log2-2)mQ].
\tag{8}
\]
Every other root has total unrestricted path mass at most \(e^{mQ}\). For \(m\in[c_0N,c_1N]\), eventually \(k d_m<m\) (uniformly), so every \(h\le d_m\) closed path spans its block by (3)'s length premise. Thus both shores of the full trace product may be restricted either to \(h\le d_m\), or to spanning and \(|kw-m|\le k d_m\); the total absolute pair weight lost is at most \(2N^2\exp[-(6\log2-3)mQ]\). The conjugate shore is indexed in the original forward orientation before conjugation; an orientation reversal would reverse its winding. Relative width is \(O(lQ)=o(1)\). For the native canonical bounded \(w_0(t)=16(1-4|t-3/2|)_+^2\), the \(N^{-2}\)-normalized weighted sum therefore changes by at most \(O(N e^{-cNQ})\). For any fixed number \(s\) of shores with clocks in the same proportional band, the same argument uses a larger cutoff constant depending on \(s,c_1/c_0\), paying the absolute masses of every other shore. There is no assertion about the individual original W6 position/primitive classes.

Writing \(r_d=u_d\) for \(d\ne1\), \(r_1=0\), residue convolution \(*\) on \(\mathbb Z/k\) gives the exact signed trace
\[
 p_m=\sum_s k_s\sum_{h=0}^m {m\choose h}\alpha_s^{m-h}
                 (r_s^{*h})_{-(m-h)\bmod k_s}.
\tag{9}
\]
In particular with \(h>\lceil10m\Delta\rceil\) deleted the *signed* trace error is at most \(N\exp[-(10\log2-4)m\Delta]\): after convolution use \(\|R\|\le2\Delta\), tilt by 2 as in (8). This stronger small defect order bound is not an absolute individual-path estimate. The two-shore pin has not been evaluated by (8) or (9).

## 4. A uniform positive-pin bracket leaving exactly one level per block

On \(|z|=1\), let \(u\in[-1/2,1/2]\) be signed distance in turns from the testing origin to a level (so \(\cos(2\pi u)=\Re(z\lambda)\)). Define
\[
 f_N(u)=\frac{\cosh((b-a)/N)-\cos(2\pi u)}
              {\cosh((b+a)/N)-\cos(2\pi u)}\in(0,1].
\]
The external factor \(e^{-2a}\) cancels *exactly* over all \(N\) levels, hence \(Z_N=\prod_j f_N(u_j)\). The numerator's unscaled raw constant must not be used in place of \(f_N\). For a block of size \(k\), angular separations between consecutive levels, including the seam, are at least \(1/k-2(D+4/N)\ge1/(2k)\). Rank its levels by absolute distance to the origin and retain the first one (any in a tie). The \(j\)-th nearest, \(j\ge2\), has \(|u_j|\ge(j-1)/(4k)\) by packing on a circular arc of length \(2|u_j|\). Since \(\cosh((b+a)/N)-\cosh((b-a)/N)=O_{a,b}(N^{-2})\) and \(1-\cos(2\pi u)\ge 8u^2\) for \(|u|\le1/2\),
\[
 0\le-\log f_N(u_j)
 \le {O_{a,b}(N^{-2})\over1-\cos(2\pi u_j)}
 \le O_{a,b}\bigl(k^2/[N^2(j-1)^2]\bigr).
\]
Summing across blocks uses \(\sum_s k_s^2\le lN\). For every common origin, simultaneously,
\[
 e^{-C_{a,b}l/N}\prod_s f_N(u_{s,\mathrm{near}})
       \le Z_N \le \prod_s f_N(u_{s,\mathrm{near}}).
\tag{10}
\]
The same estimate holds for the ideal clock blocks separately, hence the log ratio actual/template differs from the sum of the nearest-level log ratios by \(O_{a,b}(l/N)\), uniformly even at an eigenlevel. One can bound one-sided changes of the pin from ordered nearest-level offsets since \(f_N\) increases with \(|u|\). No assertion that offsets are close on the required \(1/N\) angular scale follows from (1). Equation (10) is independent of the graph proof and sharpens the statement of which data survive: all nonnearest levels are uniformly negligible after the correct positive normalization.

## 5. Countermodels: the remaining nearest-level and winding terms matter at leading order

On \(N=41^n\) compare the simple \(N\)-clock and a \(G=41^{\lfloor n/2\rfloor}\)-clock repeated \(s=N/G\) times. Rotation does not change any average or modulus. Both have anchored discrepancy \(O(1/G)\), and zero nonconstant prefix below \(G\); the elementary exponential trace majorant of TRACE-113's shape holds for each for every \(m\) and sufficiently large \(N\). These are not assertions of matching the native short trace *values*. On the \(N\)-clock the canonical statistic is 0, as its window misses all multiples of \(N\), and
\[
 \int Z_N=e^{-2a}\bigl(1+(C^N-A^N)^2/(1-A^{2N})\bigr)<1 .
\tag{11}
\]
The identity integrates the Fourier series of \((1-C^Nz^N)/(1-A^Nz^N)\); strict inequality follows also from \(f_N(u)<1\) together with the \(N\)-independence of the displayed formula. For the repeated clock the canonical statistic is \(\sum_{j\ge1}w_0(j/s)\sim (8/3)s\). Its pin is \(f_s(v)^s\) after \(z^G=e(v)\), with \(f_s\) as in section 4 with denominator dimension \(s\); this follows by factorizing each complete \(G\)-clock. For fixed \(v\ne0\bmod1\), \(-\log f_s(v)=O_{a,b,v}(s^{-2})\); bounded convergence gives \(\int Z_N\to1\).

If simplicity is required, split each repeated cluster by symmetric distinct phase offsets \(|t|<N^{-4}\), identical across all \(G\) clusters. Total determinant is unchanged. Every trace with \(G\nmid m\) is still exactly zero, and \(|p_m-p_m^{\rm rep}|\le 2\pi NmN^{-4}\); on the canonical band this changes the normalized scalar by \(O(N^{-2})\). The log derivative of each \(f_N\) in turns is \(O_{a,b}(N)\) uniformly (bound each term \(|\sin(2\pi u)|/(\cosh(t/N)-\cos(2\pi u))\) by \(C_t N\)), so the entire pin log changes by \(O(N^{-2})\) uniformly. Both odd clocks can have determinant exactly one; a common rotation can prescribe another determinant without affecting the stated observables. The remaining coherent term in (9) or (10) cannot in general be replaced by a bare forward shift using just an operator-norm \(o(1)\) block approximation or the stated prefix bound. The original signed canonical target \(V_N\to8/3\), the bounded marked Ward test and positive pin remain open for the literal fixed map.
