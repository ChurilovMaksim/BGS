# The entire zero-force native record reduces to the positive diagonal, and every force has at most one unresolved offset

**Literal fixed map; raw positions at every date.** Let $U=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on every large odd $N$, with $aN\le m\le bN$. For true paired cyclic position words $x,y$ put $d=y-x$, $r=L_m d=(6I-S-S^{-1})d$, and $f(x)=\prod_jU_{x_j,x_{j+1}}$. Use the homogeneous positive observation $B_L$ of the preceding full-record theorem (one lazy symmetric lattice walk of length $L$ per position), retaining every exact $d_j$ and reporting $z_j$ for $x_j$ and $z_j+d_j$ for $y_j$. Equivalently this is the explicitly defined sum
\[
 M_d(z)=\sum_x f(x)\overline{f(x+d)}\prod_j B_L(z_j-x_j),\qquad
 B_L=\bigl(\tfrac14\delta_{-1}+\tfrac12\delta_0+\tfrac14\delta_1\bigr)^{*L}.
\]
It is not a random modification of the map. Every possible reported coordinate in both words is within $L$ **lattice sites** of its true coordinate. No bare-force lower bound is assumed here.

There are fixed $C,c>0$ and $L=\lceil C\log N\rceil$ such that, uniformly over *every single* exact force $r$, all but at most one offset in its complete fibre satisfy the joint signed total-variation bound
\[
       \sum_{\substack{d:\ L_md=r\\d\ \mathrm{not\ exceptional}}}
              \sum_z |M_d(z)|\le e^{-c m/\log N}.                         \tag{1}
\]
The possible exception is specified deterministically by the geometry of $d$, not by deleting the largest a posteriori signed coefficient. In particular at the exact force $r=0$ the unique possible exception is $d=0$, and $M_0$ is precisely the blurred **positive actual** Markov loop $\prod |U_{x_j,x_{j+1}}|^2$. The entire zero-force record is thus within the error in (1) of this diagonal loop, even with full differences and positions of both words observed everywhere to $C\log N/N$ in physical torus units. Its unobserved signed scalar is $\operatorname{Tr}P^m+O(e^{-c m/\log N})=1+O(e^{-c' m/\log N})$, $P_{uv}=|U_{uv}|^2$. At any fixed library of $\exp(o(m/\log N))$ force profiles the errors still sum to $o(1)$. No uniform summation over all $N^m$ forces is claimed.

The key new mechanism is nonstationarity of the **actual four-image one-step generating function** on most microscopic raw records at any macroscopic displacement; it also works for homogeneous difference trajectories with $r_i=0$ at every date. The earlier threshold $|r_i|\gg N\tau$ and its four-kick Taylor-frequency exclusion alone have no information at those offsets.

## Two exact nonzero Fourier coefficients of the physical one-step phase

We use the exact one-step plane amplitude theorem of *research_continuation_2026_10_20/exact_amplitude*, §§1–3 and (25), and the actual torus comb periodization of *fixed_power_plane_comb_flatness*, §3 (not an iterated semiclassical parametrix). With $h=(2\pi N)^{-1}$ and $t_*=\tau/(2\pi)$, the native entries are a scalar of modulus one times
\[
 \frac{1}{2\sqrt N}\sum_{\ell=0}^3
        e^{2\pi iN F(Q,q+\ell)} b_h(Q,q+\ell),\qquad Q=u/N,\quad q=v/N,        \tag{2}
\]
on the usual representatives. The harmless constant phase in the plane prefactor is included in the unit scalar. Here $F=F(t_*)$ is real analytic, $F_0=-(3Q^2-2Qq+3q^2)/8$, and $\partial_t F=g(Q,\partial_Q F)$ for the literal trigonometric symbol. The amplitudes $b_h$ are bounded uniformly on a fixed complex strip, so all their fixed orders of *spatial* derivatives on the real axis are uniformly bounded. This argument does not differentiate in $h$ or use long-time Egorov. We also use the previous rigorously proved physical $P_{uv}\le C_0/N$, $C_0=40000$, and its bistochasticity.

Write $G=F-F_0$. This bounded correction is 4-periodic in each argument: shifting $Q$ or $q$ by four shifts $Q$ by an integer and $\partial_Q F_0=(-3Q+q)/4$ by an integer, leaving the equation for $G$ and its zero initial value invariant; uniqueness of the analytic characteristic solution applies. In the $(Q,q)$ Fourier convention on the side-four torus, the exact coefficients of $\partial_QG$ at modes $(4k-3,1)$ for $k=0,1$ are nonzero. Here are explicit robustness estimates. The first-order coefficients of $t_*\partial_Q[g(Q,\partial_Q F_0)]$ at these modes are $2\pi i(k-3/4)t_* g_{k,1}$. In the actual symbol, $|g_{0,1}|=1/200$, $|g_{1,1}|=1/400$ by expanding $r(Q+1/2)\cos(2\pi p-\alpha)/100$. Both leading magnitudes are at least $\tau/1600$. From the exact phase strip estimate (5), for $0\le t\le t_*$ on the real axes one has $|G_Q|\le10^4t$, $|G_{QQ}|\le2\cdot10^7t$. Differentiate the Hamilton–Jacobi equation once in $Q$ and compare at $p_0=\partial_QF_0$:
\[
 |\partial_Q\partial_tG-\partial_Q[g(Q,p_0)]|
 \le(\|g_{Qp}\|_\infty+\tfrac34\|g_{pp}\|_\infty)|G_Q|+
                      \|g_p\|_\infty |G_{QQ}|\le 3\cdot10^{16}t.
\]
We used only the physical derivative bounds $\le10^9$ of *fixed_map_path_model*. After integration the Fourier coefficient error is $\le3\cdot10^{16}t_*^2<\tau/3200$. The exact nonzero coefficients thus proved will be translated **exactly**, not replaced by a linear approximation to the orbit.

Fix two neighboring dimensionless displacements $(a,b)=(d_i/N,d_{i+1}/N)$ not both zero modulo one. On an ordinary real sheet of the three raw local positions $(Q_-,Q,q)=(x_{i-1}/N,x_i/N,x_{i+1}/N)$, expand the four incident native entries in (2). For any choices of their four image labels, let $\Psi$ be the sum of the two first-path phases minus the two second-path phases. Then the common-central-coordinate derivative $\partial_Q\Psi$ is **not constant** on any open three-box. Indeed the incoming-edge terms are independent of $q$. The outgoing bare phase gradients contribute constants after taking the two-path difference. The two outgoing correction coefficients above acquire unit factors times
\[
     1-\exp\{2\pi i[(k-3/4)\tilde a+(\tilde b+\Delta\ell)/4]\},
                  \qquad k=0,1,                                         \tag{3}
\]
where $\tilde a,\tilde b$ are the sheet's lifts of the displacements and $\Delta\ell$ is an integer image-label difference. If both factors vanished, division forces $\tilde a\in\mathbb Z$, then $\tilde b\in\mathbb Z$. This is excluded. These modes have *nonzero* terminal $q$ frequency, so the incoming edge cannot cancel them. Analytic uniqueness from the real sheet to its full real lift proves the claim on each open box. This excludes every branch combination individually, including all accidentally resonant bare phases; a preferred stationary branch has not been assumed.

## A uniform good triple and a conditional local readout bound

Fix $\delta>0$ small. If the torus sup norm of $(a,b)$ is at least $\delta$, then, uniformly in all three displacements, under three independent uniform position letters the following bad event has probability as small as desired for all large $N$ by choosing a fixed $\eta>0$ sufficiently small:
- any of the three raw torus positions of either word lies within $\eta$ of its representative seam; or
- for at least one of the $4^4$ image combinations the distance of $\partial_Q\Psi$ to an integer is less than $2\eta$.

For justification, on the bounded cube there are finitely many lifts/sheet jumps of the three offsets and finitely many relevant integers. For each fixed limiting displacement all these real analytic level sets have Lebesgue measure zero by (3). A contrary sequence has convergent displacements (with fixed lift subsequences); uniform continuity on the compact cube and outer regularity then contradict convergence of the uniform lattice triple to Haar. One can equivalently overcount all finitely many lifted expressions everywhere and their finite seam slabs. No uniform Diophantine derivative bound or time-dependent analytic complexity is used; $\eta$ is fixed independently of $N$. Call a reported local triple outside these bad sets good.

With a good reported triple fixed, freeze all the true neighboring inputs consistent with the two reported neighbors. Their distances from the reported values are at most $L/N$, and the same is true of the central variable $u$ relative to $v=z_i/N$. For $L=C\log N$ the actual sheets stay unchanged, and the common-coordinate derivative of each phase at $v$ remains at distance $\eta$ or more from the integers (uniform bounded second derivatives on these local sheets). For any desired fixed $p>0$, increasing $C=C(p,\eta)$ gives
\[
 \left|\sum_w B_L(z_i-w)\,
         U_{x_{i-1},w}U_{w,x_{i+1}}\,
         \overline{U_{y_{i-1},w+d_i}U_{w+d_i,y_{i+1}}}\right|
                 \ \le N^{-2-p} .                                      \tag{4}
\]
Here is a local lattice proof. One of the $4^4$ terms has overall prefactor $O(N^{-2})$ and, after setting $w=z_i+s$, central phase $e^{2\pi i\omega s}$ times the smooth residual
\[
   b(v+s/N)\exp\{2\pi iN[\Psi(v+s/N)-\Psi(v)-\omega s/N]\},
               \qquad \omega=\Psi'(v),\quad |s|\le L .
\]
The product amplitude $b$ has all fixed spatial derivatives uniformly bounded. For each fixed $j$, the $j$th $s$ derivative of the residual is bounded by $C_j(1+L)^j N^{-j/2}$: the first derivative of the nonlinear phase remainder is $O(L/N)$ and its higher derivatives of order $l\ge2$ are $O_l(N^{1-l})$, then use the product/chain rules. Taylor to degree $2J-1$ gives an error $C_J(1+L)^{4J}N^{-J}$. Every Taylor monomial times the linear phase integrates against $B_L$ as a constant times a derivative of $\cos^{2L}(\pi\omega)$. For $\operatorname{dist}(\omega,\mathbb Z)\ge\eta$ and fixed derivative order $j$, its modulus is at most $C_j(1+L)^j[\cos^2(\pi\eta)]^{L-j}$, by differentiating the $L$ factors. Choose $J>p+2$, then $C$ sufficiently large. Constants and the finite $4^4$ sum are absorbed for all sufficiently large $N$. No long-trajectory WKB substitution is made.

## Most records conditional on a displacement; expense only per tested triple

For a fixed $d$ take any $K$ disjoint macro centers, meaning their $(d_i,d_{i+1})/N$ has norm $\ge\delta$ and their cyclic distances are at least four. A good record has at least $K/2$ good reported triples among those $K$. Condition on such $z$ and the raw coordinates outside the selected good centers. The incident edge sets are disjoint, so (4) multiplies even though the centers used depend on $z$. Integrate the remaining probability kernels (each sums to one) and bound each remaining raw matrix factor by $(C_0/N)^{1/2}$. Over all $N^m$ values of $z$ at this *fixed* $d$ the sum of absolute contributions from good records is at most $C_0^m N^{-p K/2}$.

The complementary bound must **not** pay $C_0^m$ for the rare records if $K\asymp m/\log N$. For any prescribed nonempty $J$ of the separated centers, the stochastic cyclic path weight $\prod P$ induces a generally unnormalized marginal on its $3|J|$ raw coordinates: there are $2|J|$ adjacent transitions and $|J|$ bridging transitions $P^\ell$ with $\ell\ge1$. Each entry is $\le C_0/N$ even for $\ell>1$, by stochasticity. Thus this raw marginal has density at most $C_0^{3|J|}$ relative to the independent uniform lattice triples. Passing through $B_L$ preserves that domination by uniform measure, as does shifting all reported coordinates by the fixed $d$. Cauchy–Schwarz on the *true paths and their readout* gives the same bound on the positive variation $\sum |f(x)f(x+d)|$ with this event: use the two stochastic weights $|f(x)|^2$ and $|f(x+d)|^2$ and the same positive Markov observation. Consequently if the uniform bad-triple probability is at most $q$, the absolute mass with all of $J$ bad is at most $(C_0^3q)^{|J|}$. Summing subsets shows that all records with at least half the centers bad have total absolute mass at most $2^K(C_0^3q)^{K/2}$. Choose $q$ small enough to make this $\le e^{-2K}$, uniformly in $d$. Combining,
\[
                 \sum_z |M_d(z)|\le C_0^m N^{-p K/2}+e^{-2K}.             \tag{5}
\]
In particular every $d$ having at least $\gamma m/\log N$ macro dates satisfies the required $e^{-c_\gamma m/\log N}$ bound after taking a separated subfamily of at least a seventh as many, and choosing $p$ large enough depending on $\gamma,C_0$. Neither $K$ nor the source word has to be typical in the unconditioned native dynamics. Formula (5) controls the full $z$-measure for each such $d$, not only a selected bad/good scalar.

## Exact elimination of every nonzero homogeneous offset, and a single offset per force

Choose $\delta=1/200$. For a nonzero homogeneous difference $w$ with $L_m w=0$, put $v_i=(w_i,w_{i+1})/N$ on the ordinary two-torus. These states evolve by the exact integer hyperbolic matrix $B=\left(\begin{smallmatrix}0&1\\-1&6\end{smallmatrix}\right)$. None is zero, since two consecutive zero coordinates force the entire homogeneous solution to vanish. If all $v_i$ in a symmetric interval of $2T+1$ consecutive dates have torus sup norm $<2\delta$, their small centered lifts obey the same recursion in real coordinates: the integer ambiguity has sup norm $<(1+\|B\|_\infty)2\delta<1$. The stable/unstable projections at its midpoint both have norm $O(\delta(3+2\sqrt2)^{-T})$, by using the future and past endpoints. A nonzero lattice state has some centered coordinate of magnitude at least $1/N$. Hence for $T=\lceil C_1\log N\rceil$ with a fixed sufficiently large $C_1$, every such interval contains a date with $\|v_i\|_\infty\ge2\delta$. Disjoint intervals along the cycle imply at least $c_H m/\log N$ such dates for some fixed $c_H>0$.

For any $d$ define $M_\delta(d)=\#\{i:\|(d_i,d_{i+1})/N\|_{\mathbb T^2,\infty}\ge\delta\}$. In any given (possibly empty) force fibre let an offset be exceptional **only if** $M_\delta(d)<c_Hm/(3\log N)$. Two different such offsets would differ by a nonzero homogeneous word $w$, but $M_{2\delta}(w)\le M_\delta(d)+M_\delta(d')$, contradicting the preceding count. Thus there is at most one exception. There are at most $N^2$ offsets in any one fibre because the forced recurrence is determined by the first two letters; periodic closure only reduces this number. Apply (5) with fixed $\gamma=c_H/3$ to the others; $m\ge aN$ absorbs the polynomial count and gives (1). For $r=0$, $d=0$ is exceptional and every other homogeneous offset is deleted. The diagonal is positive, and the actual FM021 stochastic mixing gives $\operatorname{Tr}P^m=1+O(e^{-c'm})$ on the stated time band. This proves the claimed total-variation identification. It does not assert equality with the diagonal on a general nonzero-force fibre.

**Scientific boundary.** The nontrivial change is that raw trajectory positions are retained with deterministic $O(\log N)$ lattice uncertainty at every date, including on the entire actual zero-force fibre. Unobserved complete-coefficient or deck deletion bounds alone do not imply this. A counting statement about most triples is also insufficient by itself; the per-tested-triple physical positive-cycle estimate above is needed to control the rest. The result does not select the value of an exceptional offset on each of the exponentially many other fibres, remove genuine microscopic position fluctuations, or prove the full fixed-$\tau$ BGS/Sine$_2$ conjecture.
