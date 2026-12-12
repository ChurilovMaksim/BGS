# Raw response to a doubly stochastic coupling of the two clocks

Registry: **BGS-TRACE-663**. Independently checked internally; no external refereeing.

12 December 2026. Proof for independent audit. R = **raw_synchronized_analytic**, D = **raw_synchronized_diagonal**, C = **raw_synchronized_critical**, J = **raw_angular_rank_frontier**; references to them use their original equation and section labels. Use the actual rooted coefficients and conventions of R, at the fixed physical coupling on the odd-dimensional Heisenberg band \(m\asymp N\). There is no average over the map, time, dimension, roots' relative shift or coupling. The auxiliary Poisson variables below give exact identities for deterministic weights.

## 1. Statement

Let \(B=(b_{jk})_{0\le j,k<m}\) be **any** doubly stochastic matrix, \(\Pi=\mathbf1\mathbf1^T/m\), \(\sigma=\|B-\Pi\|_{2\to2}\), \(\eta=1-\sigma\). Set
\[
 S_B(x,y)=\sum_{j,k}b_{jk}V_0(x_j,y_k),\qquad
 L_B(t;D)=\sum_{X,Y}\beta(x)\overline{\beta(y)}D(X,Y)e^{-t S_B(x,y)},
 \qquad s=mt .
\]
Here \(V_0=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\), \(x=HX,\ y=HY\), \(x_j=F^j x,\ y_k=F^k y\). All statements are uniform in B, in \(0\le t\le1\) and in the full finite-group Wiener ball \(\|D\|_{\mathcal A_m}\le1\), unless specified otherwise. With constants allowed to depend on the band,
\[
 \boxed{\quad |L_B(t;D)|
 \le C e^{-c\min(\eta s,s/\log N)}
                   (1+N^2 e^{-c\sqrt{s}}).\quad}                \tag{A1}
\]
In particular at fixed \(t>0\), the raw sum is \(o(1)\) whenever \(\eta m\to\infty\); at a uniform singular gap it is \(O(e^{-cm/\log N})\). Both conclusions hold also on distinct primitive orbits in rooted convention. The example \(B=\Pi\) involves every one of the \(m^2\) comparisons. For small fixed \(t>0\) the total **absolute** mass is at least \(\exp((2P-2t)m+o(m))\) by \(0\le S_B\le2m\) and I (1) as cited in R; the same lower rate holds on distinct primitive orbits.

With \(L_0(D)=L_B(0;D)\), one also has
\[
 \boxed{\quad 2\int_0^1 t L_B(t;D)\,dt
       =\frac{2 L_0(D)}{m^2}
          +O\!\left(\frac1{\log N}+\frac1{(1+\eta m)^2}\right).\quad}   \tag{A2}
\]
The same formula holds on distinct primitive orbits with either complete or restricted \(L_0\). In particular if \(\eta m\to\infty\) the additive error is \(o(1)\), **without the synchronized diagonal integral**. For \(D=1\) the principal term is \(2|\operatorname{Tr} U_N^m|^2/m^2\). Thus vanishing at such a prescribed sequence of clocks is equivalent to absence of a macroscopic trace peak, not a proof of it. A general permutation has \(\eta=0\); (A1) gives a useful uniform cap but does not assert decay then. Indeed the synchronized identity matrix has leading term one at fixed \(t>0,\ D=1\) by D.

## 2. Poissonization and comparison by the second singular value

Let \(\mathcal H=\{\pm e_1,\pm e_2\}\), \(e(u)=e^{2\pi i u}\). Draw \(r\) Poisson of mean s. For each of its r impulses draw independently a uniform \(n_a\in\mathcal H\) and dates \((j_a,k_a)\) of joint law \(b_{jk}/m\). For a character \(\chi\) of the bare group define
\[
 Z_\chi(\mathbf n,\mathbf j)
   =\sum_X\beta(x)\chi(X)\prod_{a=1}^r e(n_a\cdot x_{j_a}).
\]
The Poisson generating function gives exactly
\[
 L_B(t;\chi\otimes\bar\psi)
       =\mathbf E Z_\chi(\mathbf n,\mathbf j)
                           \overline{Z_\psi(\mathbf n,\mathbf k)},\qquad
 \mathbf E|Z_\chi(\mathbf n,\mathbf j)|^2=L_I(t;\chi\otimes\bar\chi).
                                                                    \tag{A3}
\]
Indeed \(1-V_0(x,y)=\frac14\sum_{\mathcal H}e(n\cdot(x-y))\). Both marginal date lists are iid uniform conditional on r and the harmonics.

Write \(B_\sigma=\sigma I+\eta\Pi\). On the constants let Q be the identity and on their orthogonal complement take \(Q=B/\sigma\) (zero there if \(\sigma=0\)). Then \(B=B_\sigma^{1/2} Q B_\sigma^{1/2}\) with Q a contraction. Apply the tensor power of this factorization for the conditional date correlation at fixed r and harmonics, including \(r=0\), then Cauchy over these variables:
\[
 |L_B(t;\chi\otimes\bar\psi)|^2\le M_\chi M_\psi,\qquad
 M_\chi=L_{B_\sigma}(t;\chi\otimes\bar\chi)\ge0.                    \tag{A4}
\]
In addition \(M_\chi\le L_I(t;\chi\otimes\bar\chi)\) by contraction. In particular J9 gives \(M_\chi\le C(1+N^2e^{-c\sqrt s})\). No cyclic invariance of the marked coefficients is needed here.

## 3. Localized paired products have no exceptional line

We give the needed strengthening of J. Suppose \(a_j(x,y)\) have the common strip bound of R and, for arbitrary real centers \(z_j\), satisfy
\[
 |a_j(x,y)|\le1,\qquad
 1-|a_j(x,y)|^2\ \ge\ c_0 t\,[V_0(x,y)+\eta d(x,z_j)^2].            \tag{A5}
\]
The distance is any fixed equivalent flat metric. The signed paired sum with these synchronized masks and a unit-Wiener mark is bounded by the right side of (A1). There is no hypothesis on the values or phases on the diagonal.

To see this take \(t>0\) and the anti-Wick inserted contractions of R. J4–J8 require just the strip bound, contraction and the \(V_0\) term in (A5). In particular J7 on a retained window of \(2J_*+1\) dates centered at i gives
\[
 \|P_{r\ge K}v_i\|^2
 \le C t^{-1}\!\sum_{|j-i|\le J_*} b_j(v_j)+C e^{-c K},
 \qquad J_*=1+\lfloor\log_5(N/(100K))\rfloor,
\]
where \(r\) is the chord radius in J, K is a sufficiently large **fixed** constant and \(b_j\) is the squared norm loss. Each normalized cross-character Weyl matrix is \(N^{-1/2}\) times a unitary between the two fibres. For a vector u supported on \(r<K\), identified with a matrix under the Hilbert–Schmidt norm,
\(\|u\|_{\rm op}\le 4K\|u\|_{\rm HS}/\sqrt N\) by the \(16K^2\) count in J7. Its first frame marginal on a ball of radius a is at most
\[
   \operatorname{Tr}(M(\operatorname{Ball})uu^*)
      \le \|u\|_{\rm op}^2 \operatorname{Tr} M(\operatorname{Ball})
      \le C K^2 a^2\|u\|_{\rm HS}^2 .
\]
Here the trace density of the one-copy frame is \(O(N)\) by R4 (equivalently the R5 Gaussian series leaves in trace only frequencies in \(N\mathbb Z^2\)). The estimate is uniform in the fibre and the center. Choose a small after K. For a vector v of norm \(\ge .9\) and \(\le1\) whose high projection has norm \(<.1\), the square root of the frame mass on that ball is at most \(C K a+.1\), by positivity and contraction of the frame. Its outside mass is then bounded below by a fixed positive constant. Consequently its loss under that date's mask is at least \(c\eta t\) by (A5) and frame compression.

On a fully retained block of \(4J_*+2\) dates start with a unit vector. If total squared loss is \(<c_1 t\) with \(c_1\) sufficiently small, J7 implies precisely the preceding low-projection condition at **every** central date whose window fits. There are at least \(2J_*\) such dates. Otherwise the lower bound \(c_1t\) already holds. Thus the first singular value is at most \(1-c_2 t\min(1,\eta\log N)\) on such a block. In any long word with at most \(m/(C_0\log N)\) omissions, take \(C_0\) sufficiently large. Apply this block estimate in the first half to obtain operator norm at most \(C e^{-c\min(\eta s,s/\log N)}\). In the second half use J8 in trace norm, including its \(O(1)\) exceptional rank, at cost \(C(1+N^2e^{-c\sqrt s})\). The product trace obeys the claimed bound. R10–R11 with weight two transfer to the actual coefficients; larger omission sets cost \(C N^2 e^{-c m/\log N}\), absorbed after decreasing constants. The statements are uniform also at \(t=0\) by contraction.

For later use a one-copy mask with \(1-|a_j(x)|^2\ge c t d(x,z_j)^2\) and the same strip bounds gives
\[
       \left|\sum_X\beta(x)D(X)\prod_j a_j(x_j)\right|
                       \le C N e^{-c s/\log N}\|D\|_{\mathcal A_m}.     \tag{A6}
\]
Indeed double the comb operator with its conjugate: the paired symbol \(a_j(x)\overline{a_j(y)}\) satisfies (A5) with a fixed positive \(\eta\), by the triangle inequality (use Schwarz continuation). The preceding **operator-norm** block estimate squares the one-copy operator norm. Apply R10–R11 directly in one copy. No square root of a physical paired sum is needed.

## 4. The four free harmonic counts

For \(B_\sigma\) split impulses into a common list (mean \(\sigma s\), same date on the two roots) and a free list (mean \(\mu=\eta s\), independent dates). Let \(\mathbf r=(r_n)_{n\in\mathcal H}\) count the free harmonics; its law \(p_{\mathbf r}\) is a product of four Poisson laws of mean \(\mu/4\). In the probability space of the common list write
\[
 f_{\mathbf r}=\sum_X\beta(x)\chi(X)
   \prod_{a\ \mathrm{common}} e(n_a\cdot x_{j_a})
   \prod_{n\in\mathcal H}\left(m^{-1}\sum_{j<m}e(n\cdot x_j)\right)^{r_n}.
\]
Conditional independence gives \(M_\chi=\sum p_{\mathbf r}\|f_{\mathbf r}\|_2^2\). With four unit complex numbers \(z_n\), put \(g_z(x)=\frac14\sum z_n e(n\cdot x)\). Parseval in z gives
\[
 \sum p_{\mathbf r}^2\|f_{\mathbf r}\|_2^2
   =\int\left\|\sum p_{\mathbf r} f_{\mathbf r} z^{\mathbf r}\right\|_2^2 dz
   \le C e^{-cG}(1+N^2e^{-c\sqrt{s}}),
 \qquad G=\min(\mu,s/\log N).                                      \tag{A7}
\]
Indeed the norm squared in the integral, after averaging the common list, is the signed paired sum with mark \(\chi\otimes\bar\chi\) and mask
\[
 a_z(x,y)=\exp\{-t[\sigma V_0(x,y)+\eta(2-g_z(x)-\overline{g_z(y)})]\}.
\]
For each coordinate the corresponding pair of phases has real part of the form \(2\alpha\cos(2\pi(x_i-a_i))\), \(0\le\alpha\le1\). Since \(1-\alpha\cos\theta\ge(1-\cos\theta)/2\), we have \(1-\operatorname{Re}g_z(x)\ge V_0(x,a)/2\). The same a works on the other root. Thus (A5) holds uniformly by the triangle inequality and \(\sigma+\eta=1\). All expansions at finite N are absolutely convergent before using the uniform estimates.

One must recover a **single** probability weight in (A7). For real \(|u_n|\le1\), Jensen in the free dates and the Poisson law give
\[
 \begin{split}
 \sum p_{\mathbf r} e^{u\cdot\mathbf r}\|f_{\mathbf r}\|_2^2
   &\le \mathbf E\, e^{u\cdot\mathbf r}|Z_\chi|^2\\
   &\le C(1+N^2 e^{-c\sqrt s})
       \exp\!\left\{\frac\mu4\sum_n(e^{u_n}-1)\right\}.
 \end{split}                                                       \tag{A8}
\]
Here \(Z_\chi\) uses the common list followed by the free **row** dates. Factoring out the exponential on the right leaves a synchronized paired mask \(e^{-t W_u}\) with
\[
 W_u(x,y)=\sigma V_0(x,y)+\frac{\eta}{4}
                   \sum_n e^{u_n}(1-e(n\cdot(x-y))).
\]
Its real part dominates \(e^{-1}V_0\), and the bounds of J9 are uniform in u. This proves (A8) even though the tilted harmonics need not be symmetric.

For \(s\ge\log^2 N\), \(G\ge\min(\mu,\sqrt s)\). Values \(G\le1\) need just (A4) and J9. Otherwise declare a vector typical if every count is within \(a\sqrt{\mu G}\) of \(\mu/4\), with \(0<a<1/16\) fixed sufficiently small. Apply (A8) to one coordinate at a time with \(u_n=\pm a\sqrt{G/\mu}\) and the others zero. The total atypical contribution to \(M_\chi\) is at most \(C e^{-c a^2G}(1+N^2 e^{-c\sqrt s})\) by \(e^v-1-v\le v^2\) for \(|v|\le1\). For typical counts Stirling's bounds give
\[
    p_{\mathbf r}^{-1}\le C(1+\mu)^2 e^{C a^2 G},
\]
since \(x\log(x/y)-x+y\le (x-y)^2/y\) for positive x,y. Apply (A7) and choose \(C a^2\) smaller than half its G exponent. The polynomial is absorbed since \(\mu\le s\) and \(G\ge\min(\mu,\sqrt s)\). For \(s<\log^2 N\) we have \(G\le\sqrt s\), so J9 via (A4) suffices after decreasing the constants in (A1): even its constant term is absorbed by \(N^2e^{-c\sqrt s-cG}\) for small c. This proves (A1) by (A4) and Fourier expansion.

## 5. Critical response

On the event \(r=0\) in (A3) the contribution is exactly \(e^{-s}L_0(\chi\otimes\bar\psi)\). On \(r>0\) Cauchy bounds the remainder by the geometric mean for \(\xi=\chi,\psi\) of the **nonnegative** quantities
\[
 L_I(t;\xi\otimes\bar\xi)-e^{-s}L_0(\xi\otimes\bar\xi).
\]
These are bounded by (C9) uniformly in the characters for \(t\le t_0=A\log^2N/N\). Consequently C6, or direct integration of (C9) with \(s=mt\), gives
\[
 2\int_0^{t_0} t L_B(t;D)\,dt
                  =2m^{-2}L_0(D)+O(1/\log N).
\]
The omitted scalar tail is negligible since \(L_0=O(N^2)\) by R. Choose A sufficiently large depending on the band and the constants of (A1). From \(t_0\) to one the part \(N^2 e^{-c\sqrt s}\) is then \(O(N^{-2})\); and
\[
 \int_0^1 t e^{-c\min(\eta m,m/\log N)t}\,dt
                \le C\big[(1+\eta m)^{-2}+(\log N/m)^2\big].
\]
This proves the complete (A2).

## 6. Removing the nonprimitive sectors and the rotations

A fixed root in either position leaves on the other root a product of masks
\(\exp[-t\sum_j w_{j,k}V_0(x_j,y)]\) at dates k, with nonnegative weights summing to one at each k. The two coordinate resultants have moduli at most one, so the elementary cosine inequality of §4 again gives localization at a possibly different center at each k. By (A6) and the \(O(1)\) absolute imprimitive mass of I §1, pairs with a prescribed side imprimitive and the other unrestricted cost \(C N e^{-c s/\log N}\) in signed total. This is exponentially small in \(m/\log N\) at fixed \(t>0\) and costs \(O(\log^2N/N)\) in (A2).

For the intersection use D7's domination of the imprimitive absolute measure by a constant times the area-Gibbs periodic measure of period \(m/2\) plus an exponentially small remainder (only the latter at odd m). With one root fixed, the preceding centers are arbitrary but deterministic. Among the first \(m/2\) dates choose a fixed positive fraction with disjoint centered word windows avoiding the seam. A small ball about each center has enlarged stationary area as small as desired, by choosing its radius small and the fixed word window sufficiently long. The product upper estimate of R7 for disjoint windows and the subset union bound show that a fixed fraction of these dates are outside their balls except on mass \(C e^{-c m}\), uniformly in all centers. Thus the overlap costs \(C e^{-c s}\) in **absolute** mass. Inclusion–exclusion is now legitimate.

For a primitive rotation \(y=F^\ell x\), let
\[
 h_\ell=\sum_{j\ne k+\ell\bmod m}b_{jk}
       =m-\sum_j b_{j,j-\ell}.
\]
With the squared positive law \(d\rho(X)=|\beta(x)|^2/\sum|\beta|^2\),
\[
      \int e^{-t S_B(x,F^\ell x)}\,d\rho(X)
                                 \le C e^{-c t h_\ell}.          \tag{A9}
\]
Here is a proof allowing very nonuniform weights. Drop the zero edges and relabel columns by \(k+\ell\). For \(h_\ell\ge1\) scale the remaining matrix down to total \(d=\lfloor h_\ell\rfloor\); this only increases the exponential. It is a convex combination of matchings of size d using only off-diagonal edges. Indeed put a unit-capacity source arc into each row, the allowed row-to-column arcs of capacity one, and a unit-capacity arc out of each column to the sink. With integral net flow d any nonintegral flow has a cycle of fractional edges in the underlying undirected graph, since no vertex has just one fractional incident edge. Add and subtract a circulating flow on such a cycle up to the first integral boundary on each side, writing the flow as a convex combination and reducing the number of fractional edges. Iterate. For \(h_\ell<1\) the bound is trivial.

By convexity it remains to prove the estimate for one such matching. R7's disjoint-window test applies verbatim with varying nonzero lags: both endpoints are distinct within each edge; for long lags choose two disjoint windows, and for the finitely many short lags a single window as in R7. Each date is used at most twice, so only a bounded number of edges meet the seam and every selected edge rules out at most a fixed number of other windows. For d larger than a fixed constant, greedily retain at least \(c d\) disjoint tests. By the same Gibbs tuple bound and subset union bound as in R7, except on mass \(C e^{-c d}\) a positive fraction of these pairs have \(V_0\) bounded below. This proves (A9) with adjusted constants, including bounded d.

At most one lag has \(h_\ell<m/2\) because \(\sum_\ell(m-h_\ell)=m\). Every lag has \(h_\ell\ge(m-1)\eta\): the trace of B times the corresponding permutation is at most \(1+(m-1)\sigma\) by the orthogonal splitting into constants and their complement. Hence all primitive rotations together cost at most
\[
 C e^{-ct (m-1)\eta}+C m e^{-c tm}
\]
in absolute mass by cyclicity. This is \(o(1)\) for fixed \(t>0\) and \(\eta m\to\infty\), exponentially small for a uniform gap, and integrates against \(2t\,dt\) at cost \(O((1+\eta m)^{-2}+1/m)\). At \(t=0\) removing all nonprimitive sectors and rotations costs \(O(N+m)\) by (A6), the imprimitive bound and the total squared mass. These estimates finish the stated restrictions. They also show why a diffuse coupling removes, rather than merely shifts, the synchronized diagonal.
