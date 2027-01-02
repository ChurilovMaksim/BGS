# The genuine open-width census quantitatively controls cold point-count tails

Use the actual finite two-sided square-gap law of [spectral shallow-port census](../spectral/native_shallow_port_square_gap_census.md), exact d55dee8b7fcf37127e9bfa6d2608c2c32b4a2c0969cc70e50dc64289baba975a, with its independent review 59a05536. This is a result about an arbitrary deterministic unitary, in particular the exact fixed-strength native matrix, with one genuine independent complex Haar opening. The opening is not a new randomization of the original spectrum. Count dark multiplicities and the extra infinitely deep central zero exactly as in that source. Put
$$
 g_j=N(\theta_{j+1}-\theta_j)_{\rm cyc}\quad\text{(radians)},\qquad
 b_\ell=-N\log|a_\ell|,\quad
 F_N(s)=N^{-1}\#\{g_j\le s\},\quad
 D_N(d)=N^{-1}\mathbb E_v\#\{b_\ell\le d\}.
$$
Write $C_{N,I}$ for the actual CLOSED original number of labels in a fixed unfolded interval $I$ of length $L$ (unfolding in turns, intensity one), with the original single uniform common origin.

**Theorem.** In all sufficiently large finite dimensions relative to $L$ the following statements hold uniformly over all deterministic inputs.

(i) There are absolute constants $s_0>0$, $A>1$ such that
$$
 F_N(s)\le2D_N(A s^2)\quad(0<s\le s_0),\qquad
 \mathbb E[C_{N,I}1_{C_{N,I}\ge K}]\le4L D_N(A s^2)
 \quad\big(K\ge2(1+2\pi L/s)\big).                              \tag{1}
$$
This explicit finite UI test uses the actual shallow widths; it does not depend on comparing a limiting analytic field or on a second-count moment hypothesis.

(ii) For every $p>0$, define extended inverse moments with $0^{-q}=+\infty$, $\infty^{-q}=0$:
$$
 M_g(p)=N^{-1}\sum_j g_j^{-p},\qquad M_b(q)=N^{-1}\mathbb E_v\sum_\ell b_\ell^{-q}.
$$
Then
$$
 M_g(p)\le C_p(1+M_b(p/2)),\qquad
 \mathbb E C_{N,I}^{p+1}\le
 C_p[1+L^{p+1}(1+M_b(p/2))].                                   \tag{2}
$$
Conversely if $M_g(p)$ is uniformly bounded in a family, then
$$
 D_N(d)\le C_p d^{p/(3p+2)}\quad(0<d\le1),\qquad
 \sup_N M_b(q)<\infty\quad\text{for }0<q<p/(3p+2).               \tag{3}
$$
No optimality of the converse moment exponent is claimed, and a count moment bound alone does not force inverse gaps to have a finite moment.

(iii) In the asymptotic weak common-origin setting, exclusion of a positive fraction of arbitrarily shallow true resonances,
$$
 \lim_{d\downarrow0}\limsup_N D_N(d)=0,
$$
is equivalent to ALL original subsequential weak local laws being simple with exactly total intensity one. In particular it gives uniformly integrable first local counts. This does not by itself give component density one (a nonergodic mixture can have different positive component densities); that distinction is essential in the bead/weak law criteria. The earlier Neumann true_resonance_depth_census_and_last_passive_phase.md d67a6082 explained the same absence-of-loss boundary using expected winding speed and open pole limit; (1) and the elementary equivalence below recover its simple/intensity content directly at moving finite scales, with no passage through the analytic field. The moment bound (2) is a stronger quantitative consequence.

For the literal BGS application, a uniformly bounded actual Haar-port inverse width moment of order $q>1/2$ gives the original local squared-count UI. If the original weak Sine-two law is established independently (e.g. by the genuine odd-phase mechanism or the retrospective bead test), this UI yields the canonical statistic $V_N\to8/3$, hence the original signed residual $J_2\to-4/3$ by the maintained decomposition. Neither the bounded inverse width moment nor the original weak Sine-two premise has been proved here.

## Proof

The lower direction of the finite square-gap census is
$$
 F_N(s)[1-Cm(s+s^2/d)]\le D_N(d),\qquad
 m(x)=\min(1,x(1+\log_+(1/x))).
$$
Choose a fixed large $A$ and then sufficiently small fixed $s_0$ so $C m(s_0+1/A)\le1/2$. This gives the first inequality of (1). When $I$ contains $m$ old labels, the $m-1$ adjacent gaps between them have total radian-unfolded length at most $2\pi L$. At most $2\pi L/s$ of those gaps can have length greater than $s$; thus for $m\ge2(1+2\pi L/s)$ at least $m/2$ are short. Mark each old label whose next cyclic gap is short. The expected number of marked old labels in $I$ is exactly $L F_N(s)$ by the single uniform common origin. Therefore the original actual count on the tail event is at most twice the number of short-marked old labels in $I$. Taking averages proves the second inequality of (1). This works with repeated labels and zero gaps too.

For any finite multiset, the layer-cake identity gives
$$
 g^{-p}=p\int_g^\infty s^{-p-1}\,ds
$$
for $g\in[0,\infty]$ with the specified conventions. The first inequality of (1) and Tonelli therefore bound
$$
 M_g(p)\le s_0^{-p}+2p\int_0^{s_0}s^{-p-1}D_N(A s^2)\,ds
 \le C_p(1+M_b(p/2)).
$$
The last step is the exact substitution $d=As^2$ followed by the layer-cake integral for $b^{-p/2}$. There is no assumption of independence between neighboring ports. On a window containing $m\ge2$ labels, Jensen for the positive convex function $x^{-p}$ gives
$$
 \sum_{j\,:\,\text{both consecutive labels in }I}g_j^{-p}
 \ge \frac{(m-1)^{p+1}}{(2\pi L)^p}.
$$
If a gap vanishes interpret the inequality as extended-valued. Bound $m^{p+1}\le 2^p(1+(m-1)^{p+1})$ and average over the one common origin. The expected sum of $g_j^{-p}$ over all left endpoints in $I$ is exactly $L M_g(p)$, again also as an extended nonnegative identity. This proves (2). For (3), Markov gives $F_N(s)\le s^p M_g(p)$. Use the upper square-gap bound $D_N(d)\le F_N(s)+C(d/s^2)^{1/3}$ with $s=d^{1/(3p+2)}$. Both terms then have order $d^{p/(3p+2)}$, and $d\le s^2$ for $p>0,d\le1$. Integrate the positive-layer formula at zero, using $D_N(d)\le1$ at $d\ge1$. The inverse moment is uniformly finite for every stated $q$.

For (iii), the two-sided finite census implies no shallow mass if and only if $\lim_{s\downarrow0}\limsup_N F_N(s)=0$: use (1) in one direction, and fix $s$ then send $d\downarrow0$ in the upper bound in the other. If this condition holds, (1) proves uniform integrability of local counts (finitely many initial dimensions do not affect the limit and can be absorbed). Every weak subsequential limit is stationary and finite-intensity, and its deterministic endpoints are almost surely nonatoms. Thus convergence of interval counts plus UI gives intensity one. Simplicity follows directly too: on any compact interval a pair of finite labels at distance $\le s/(2\pi)$ forces a short-marked left endpoint in a slightly larger fixed interval. Its probability is bounded by the expected number of such labels, at most $(L+2)F_N(s)$ if the interval is enlarged by one each way. If the limiting process had a double atom in the interior, local vague convergence on a representation would force arbitrarily small such finite spacings in a slightly larger compact interval. Sending $s\downarrow0$ proves simplicity.

Conversely, on any subsequence whose rooted weak limit is simple with total intensity one, interval counts in every fixed compact window are UI by convergence in distribution and equality of their means. On a bounded window a short-marked label requires a pair within distance $s/(2\pi)$ in the window enlarged by one each way. Under a coupling of the weak point laws and local count UI, as $s\downarrow0$ after $N\to\infty$ the expected count of such labels tends to zero: a simple locally finite limiting configuration has strictly positive minimum spacing between its finitely many distinct points in the larger bounded interval. On a compact with no limiting endpoint atoms, its finite approximants eventually have the same counts with each point close to its corresponding limiting point. To justify expectations, first restrict counts to $\le K$, then use UI. The marked-label expected count is exactly $L F_N(s)$, so the double limit is zero on that subsequence. If every weak sublimit is simple of intensity one, the same statement holds on the full sequence by subsequence extraction; tightness is supplied by the exact original finite mean count $L$.

### Scope of the canonical pair consequence

The moment conclusion of (2) at $p=2q>1$ is a uniform bound of order $p+1>2$ on the unheated local counts. For any stationary common-origin weak Sine₂ sequence this provides uniform integrability of squared counts on fixed windows. The canonical windowed form-factor test has an integrable inverse Fourier weight with polynomially decaying tails (the given compactly supported piecewise-quadratic $w$ has finite signed measure as its second distributional derivative, so the inverse Fourier decay is O(|x|^{-2})). Fixed local factorial two-point measures then converge by UI, and their translated unit-interval mass bounds give the tail summability of the kernel; equivalently use the maintained weak-plus-count-UI transfer theorem for $V_N$. One recovers $8/3$ and the exact native decomposition gives the corresponding signed residual only under the two precise premises stated. No implication from total intensity one alone to density-one ergodic components, or from mere shallow mass exclusion to second-count UI, is made.
