# The coherent short-return field at the logarithmic half-clock seam: an exact unperturbed comparator

**Scope.** This is the **linear** cat $L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)$, $\tau=0$, with the same centered half-open square, native odd-comb lift and tower $N=41^n$. It is *not* the literal nonzero physical coupling. We consider the two prescribed **maximal** hard flags on all rooted $G_m=\ker(L^m-I)$, not an unrestricted unmarked pair, not a primitive/two-only projection, and not arbitrary base-dependent tests. On the full canonical band we prove power cancellation for the original two-flag product with **arbitrary fixed** logarithmic balance coefficient, not just a small one. The example below identifies exactly why midpoint recentering plus local oscillation with absolute short-orbit weights cannot suffice in a nonempty critical subregion. We need the signs of the short orbit. This does not posit that the perturbed short-orbit field has the same arithmetic cancellation.

## Theorem and coordinates

Reroot the two clocks independently so the first flag starts at date 0 on both rails, the second at $k$ on the source and $k+d$ on the target. For every fixed $C$, assume $|k-m/2|,|d|,|\ell_i-m/2|\le C\log(3N)$, $d\ne0$, $\ell_i\ge\lceil m/2\rceil$. We can interchange the two named flags to have $d>0$. Put
$$
 o_1=\ell_1-k,\quad o_0=k+\ell_2-m,\quad E=o_0+o_1\ge0,\quad
 D_d=|\det(L^d-I)|,\quad \lambda=3+2\sqrt2.
$$
The $o_i$ are signed; one can be negative even though the total is nonnegative. Let $\mathcal B$ be the sum of $\beta^0_x\overline{\beta^0_y}$ on this product of two prescribed original flag events, where the bare metaplectic full-root weights are a common unit scalar times $D_m^{-1/2}\exp(2\pi iN A_m(x))$. Then, uniformly in the schedule,
$$
 |\mathcal B|\le C_0(1+d)^2 N^{-2}+O_{C,M}(N^{-M})\quad\text{for every }M>0.                 \tag{1}
$$
After $m^2$ placements, all $O_C((1+\log N)^4)$ relative choices, bounded coefficients on these labels, and the canonical $N^{-2}\sum_{5N/4\le m\le7N/4}$, this is $O_C((1+\log N)^6/N)$. This is a linear combination of **pair flag products**; no assertion here about a nondecomposable choice of pairs based on additional flags.

Use a positively oriented Darboux eigenframe $e_u,e_s$ for the bare area, with expansion $\lambda,\lambda^{-1}$. Write $Q=[-1/2,1/2)^2$. Define fixed sets, each two intervals separated from zero,
$$
 U=\{a:-a e_u\in Q,\ -\lambda a e_u\notin Q\},\qquad
 V=\{b:b e_s\in Q,\ \lambda b e_s\notin Q\}.
$$
At a switch take a lift of the old reference $p$, new reference $q=L^e p+n$, $e=d$ at $k$, $e=-d$ at 0, and let $h=p-q$. The unperturbed crossing $z$ is given by $z=p-P_u h=q+P_s h$. New-rail maximality at its first date means $h_s\in V$ by the new stable tail. Old-rail maximality at its last date (old displacement continued without switching reference through $o_i$ dates) means $\lambda^{o_i} h_u\in U$. Both conditions hold whether $o_i$ is positive or negative. There is no independent cube restriction on the incoming precontinued branch outside its clean interval. Conversely these four tests give that flag: its two endpoint vectors in $Q$ imply all intermediates lie in $Q$ by the positive sinh interpolation of the linear difference equation; failures one edge before and after impose maximality. Values at limiting equality faces are unimportant for the estimates by the collar argument below.

## Exact isolated endpoint and coherent telescoping of deck translates

As in ec72fcc2 with its normalization guard cafca502, each permitted pair of integer lifts and target $y\in G_m$ specifies the unique actual periodic two-jump Green solution. At the two switches and their ends its response differs from the isolated tails above by $O(\exp(O_C(\log N)-c m))$. The recovered displacement at each rail midpoint is exponentially small, so the centered-branch rule selects exactly one lift there; hence no double count. The continued branch offsets, number of integer lifts intersecting a fixed fundamental square, lengths of the cut lines, and all linear coefficients and reciprocals of nonzero normals in these tests are at most a fixed power of $N$. The product of lifted seam phases gives the finite original pair action to $O(N\exp(O_C(\log N)-c m))$, as follows either by the two actual connection transports in ec72fcc2 §§1,3 or by the purely quadratic Green calculation. No branch scalars have been dropped.

For an endpoint put $P=(I-L^e)^{-1}n$. Its class $\xi$ modulo the integer plane belongs to $G_d$. In the centered eigenframe at $P$ let $p=P+ue_u+se_s$; the translated lift acts as $(u,s)\mapsto(\lambda^e u,\lambda^{-e}s)$. The level-one closed seam is
$$
 b_e(p)=(T^e_p)^{-1}\Pi^s_{z\to q}\Pi^u_{p\to z}
       =\exp(-2\pi i A_e(\xi))\exp(\pm2\pi i(\lambda^e-1)us).
$$
Indeed, comparison along an unstable variation sweeps the exact symplectic rectangle with width $\lambda^e\Delta u$ and signed height $s-\lambda^{-e}s$. At $u=0$ the curve from $p$ to $q$ is a stable leaf connection and moving its input along that same leaf gives zero additional curvature, by connection invariance. The constant is determined at $p=P$ by the true closed orbit. Its value in the symmetric odd-comb gauge is
$$
 A_e(\xi)=(w_qw_p+\sigma(w,P))/2\pmod1,\qquad w=(L^e-I)P,\quad
 \sigma(v,z)=v_qz_p-v_pz_q.                                             \tag{2}
$$
This is obtained by the zero linear edge primitive and the deck multiplier $(-1)^{w_q w_p}\exp(-i\pi\sigma(w,P))$ in the symmetric convention for the line. Equivalently evaluate the original lifted edge transport of ec72fcc2 at $p=q=P$. Complex-conjugating the entire convention changes no bound; a branch-dependent half sign would change the field and is forbidden. Formula (2) is independent mod 1 of the representative of $P$: translating it by an integer vector changes the lift by conjugation by the true deck map, and $L\equiv I\pmod2$ preserves its parity refinement. In particular $A_{-d}(\xi)=-A_d(\xi)\pmod1$.

All $P$ lifting one $\xi$ are $P_0+j$, $j\in\mathbb Z^2$. As the input $p$ ranges over a fundamental square, $p-P$ over these lifts tiles the whole plane exactly modulo boundaries. This is the point at which one must sum **coherently**, not apply an absolute bound independently at each short return. In variables $h_u=(1-\lambda^e)u$, $h_s=(1-\lambda^{-e})s$ the Jacobian is $D_d^{-1}$. The torus-integrated signed endpoint therefore equals
$$
 I_e(o)=\frac{\lambda^{-o}S_{e,N}}{D_d}\,
       J_{\pm}\left(\frac{N\lambda^{-o}}{1-\lambda^{-e}}\right),\quad
 S_{e,N}=\sum_{\xi\in G_d}e^{-2\pi iN A_e(\xi)},\quad
 J_{\pm}(t)=\int_{U\times V}e^{\pm2\pi i t a b}\,da\,db.                 \tag{3}
$$
A possible orientation sign is fixed for the full eigenframe and is not chosen by the anchor. For either sign, $|J_\pm(t)|\le C/(1+|t|)$ by elementary integration in $a$ on the two intervals and the positive lower bound on $|b|$. Also $J_\pm(t)\to|U||V|>0$ as $t\to0$.

## Finite original target versus the two independent integrals

Uniform average on $G_m$ is the *exact* bare squared weight. For $B=L^T$ the character indexed by $(v_0,v_k)\in(\mathbb Z^2)^2$ of $(y,L^ky)$ has zero average unless $v_0+B^k v_k=(B^m-I)w$ for some integer $w$. If $|v_0|,|v_k|\le R=N^K$ for any fixed $K$, the stable and unstable projections give $|w|\le C R$ and $|(w)_u|\le C R\lambda^{-(m-k)}$. Every nonzero integer vector $v$ obeys $|(v)_u|\ge c/(1+|v|)$: in the fixed eigenbasis the coefficient is a nonzero constant times an integral linear form in $1,\sqrt2$ and multiplying by its conjugate gives a nonzero rational integer up to a fixed factor. It follows $w=0$, then $|(v_k)_u|\le CR\lambda^{-k}$ forces $v_k=v_0=0$. Thus positive periodic quadrature is *exact* product Haar for all trigonometric polynomials in the two coordinates of degree $N^K$. The input $L^d y$ at the negative switch is absorbed into the first test and only increases required frequencies by a power of $N$.

There are polynomially many branch rectangles and box pieces, their face complexity is polynomial for the fixed $C$; piecewise seam phases $b_e^N$ have polynomially bounded derivatives of each fixed order since the unperturbed lift is quadratic. In bare normalized face distance take collars of width $N^{-K_1}$ with $K_1$ sufficiently large. Their total Haar mass (including all branch multiplicities) is $O(N^{-M-3})$; after target reparametrization the normal widths are adjusted by at most another power of $N$. Positive smooth majorants of these collars with slightly wider support have polynomial $C^j$ norms at each fixed $j$. Replacing hard factors by smooth factors there and approximating both the majorants and the tests uniformly by finite Fourier truncations of degree $N^{K_2}$ gives errors $O(N^{-M-2})$ after summing all branches; choose $K_2$ large by repeated integration by parts. The exact low-frequency statement also bounds their mass on the finite periodic target. This controls the genuine half-open boundaries and the exponentially small errors in passing from the finite response to the limiting tests, even when some actual points are exactly on a boundary. We conclude, with no free clock-placement factors yet,
$$
 \mathcal B=I_d(o_1)I_{-d}(o_0)+O_{C,M}(N^{-M}).                         \tag{4}
$$

## Short arithmetic field and cancellation at both scales

For $z,w\in G_d$ put $A=L^d$, $n=(A-I)z$, $j=(A-I)w$, using arbitrary lifts. Expansion of (2) and the symplectic identity $\sigma(n,j)+\sigma(n,w)+\sigma(z,j)=0$ show
$$
 A_d(z+w)-A_d(z)-A_d(w)=\sigma(n,w)+n_q j_p\equiv\sigma(n,w)\pmod1.
$$
This bilinear pairing on $G_d$ is perfect. For clarity write $J$ for the usual integral symplectic matrix. If $\sigma(n,(A-I)^{-1}k)$ is an integer for every integer $k$, then $J^T n\in(A-I)^T\mathbb Z^2$, hence $n\in (A^{-1}-I)\mathbb Z^2=(A-I)\mathbb Z^2$ by $A^T J=J A^{-1}$ and unimodularity. The converse follows directly, and $z$ is then zero on the torus. Squaring the Gauss sum and summing the differences using finite-character orthogonality yields
$$
 |S_{d,N}|^2\le D_d\,|G_d[N]|,\qquad |S_{-d,N}|=|S_{d,N}|.               \tag{5}
$$
For this specific tower $|G_d[41^n]|=1$ if $5\nmid d$, and otherwise $41^{2\min(n,1+v_{41}(d/5))}\le(41d/5)^2$. Directly, $\det(L^j-I)\bmod 41$ for $j=1,2,3,4$ gives $37,9,9,37$, and $L^5=I+41\left(\begin{smallmatrix}82&-116\\-58&82\end{smallmatrix}\right)$ with the latter matrix of determinant $-4$. In the fifth-power case the binomial expansion at an exponent coprime to 41 preserves invertibility of its first coefficient modulo 41, and each raising to the 41st power raises its valuation by exactly one and preserves that invertible leading residue. This elementary fixed-matrix count is independent of the physics of the perturbed map.

Put $x=\lambda^{-o_1}$, $y=\lambda^{-o_0-d}$. Since $1-\lambda^{-d}\asymp1$, $|1-\lambda^{d}|\asymp\lambda^d$, $D_d\asymp\lambda^d$, equations (3) and (5) imply
$$
 |I_d(o_1) I_{-d}(o_0)|\le C |G_d[N]|\frac{xy}{(1+Nx)(1+Ny)}
                         \le C |G_d[N]|N^{-2}.
$$
This proves (1), including small and large local frequencies simultaneously. The exact linear-cat periodic-orbit formula and its arithmetic Gauss sums are classical, not a priority claim: [J. P. Keating, Nonlinearity 4 (1991), 309–341](https://doi.org/10.1088/0951-7715/4/2/006). The specific all-log maximal-flag endpoint factorization (3)–(4) and the following phase-blind obstruction are the points of the calculation. Also credit the maintained TRACE1534 time-slip/periodic-anchor rectangle; it did not supply this entire-calendar normalization.

## Actual limitation of any phase-blind local-strip estimate

Take an even canonical $m$, $\ell_1=\ell_2=m/2$, $t=\lceil\log_\lambda N\rceil+B$ with a fixed sufficiently large integer $B$, $k=m/2-t$ and $d=2t$. Then $o_1=t$, $o_0=-t$, $E=0$, $x=y=\lambda^{-t}$. The two true rectangle frequencies in (3) are of absolute value $\le2\lambda^{-B}$; choosing $B$ large makes each $|J_\pm|\ge |U||V|/2$. Replacing both $S_{e,N}$ in (3) by $D_d$ (discarding **only** the short-orbit phases, keeping both oscillatory strip integrals) gives a product bounded below by the fixed constant $(|U||V|/2)^2$, since $\lambda^{-o_1-o_0}=1$. Meanwhile the exact coherent bare product satisfies (1). This is an obstruction to those **local/phase-blind arguments**, not an obstruction to signed cancellation in the physical problem. At this scale $D_d\asymp_B N^2$. In the perturbed problem the field consists of *physical* short-period actions and **anchor-dependent** amplitudes and strip phases; the common-factor separation in (3), its arithmetic pairing (5), and cancellation for the full logarithmic annulus are not consequences at $\tau\ne0$. No unmarked $J_2$ or Sine law follows here.
