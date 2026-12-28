# The literal physical force Poisson intensity is strictly ordered by circular distance

Keep the original odd dimensions, true physical coupling $\tau=10^{-80}$, and the smooth signed microscopic force-hit intensity $q_\tau$ of *Negative force hit process and microscopic rotation intensity*. No phase/gauge/time average is added. For the stationary three-site curvature $c=6x-a-b$ in that proof let $g_\ell$ denote its limiting characteristic function with sign $e(+\ell c)$, $e(x)=e^{2\pi i x}$. Then
$$q_\tau(u)=1+2\sum_{\ell\ge1}|g_\ell|^2\cos(2\pi\ell u).$$
This is not the constant one. In fact for the literal fixed coupling
$$\boxed{\quad q_\tau'(u)<0\quad (0<u<1/2),\qquad
 |g_1-\tau^8K|<10^{28}\tau^9,\qquad |K|>10^{-12}.\quad} \tag{1}$$
The leading constant is explicit (conjugate it if the opposite characteristic convention is used):
$$ K=\frac{(2\pi)^8}{(4!)^2 200^8}\left[\frac{37515625}{1024}+\frac{85766121}{16384}e^{-8i\alpha}\right],\qquad e^{i\alpha}=(-3+4i)/5.\tag{2}$$
Consequently there is exactly one maximum (0) and one minimum ($1/2$) on the circle. At any two distinct circular distances in the admitted far region the full time-colored physical Poisson limit gives **strictly different** rates. The limiting signed canonical subtotal of all unfiltered nonrotation pairs hitting the chosen residue somewhere is strictly more negative at the nearer distance. This is a fixed-$\tau$ distinction in the actual native quantities, not a rule for individual pair signs, a uniform-in-$N$ error bound at this tiny scale or a computation of the full unfiltered canonical statistic.

## Exact physical transfer, including its orientation

Use $e_{k,l}(q,p)=e(kq+lp)$, $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$, and $P_0$ for integration in $p$ **on symbols**. For functions of $q$ write $T=P_0\mathcal E_\tau S^*$ and $T^{\mathrm t}=P_0(S^{-1})^*\mathcal E_{-\tau}$, with pullback $S^* f=f\circ S$ and $\mathcal E_t f=f\circ\Phi_g^{t/(2\pi)}$. Introduce $v_\ell=T e_{-\ell,0}$ and $u_\ell=T^{\mathrm t} e_{-\ell,0}$. Then, exactly for the continuum intensity selected by the native microscopic limit,
$$g_\ell=\int_0^1 e(6\ell x)u_\ell(x)v_\ell(x)\,dx.\tag{3}$$
Indeed the actual discrete analog has the two vectors $P^{\mathrm t} e_N(-\ell x), P e_N(-\ell x)$, $P_{ab}=|U_{ab}|^2$. They are the diagonals of $U^*D^{-\ell}U,UD^{-\ell}U^*$ respectively for $D_{xx}=e_N(x)$. In the ordinary Weyl convention of *Fixed model and normalization*, bare conjugation acts on integer frequencies by $S^{\mathrm t}$, with inverse for $M^*(\cdot)M$ (the off-diagonal entries of S are even, so the ordinary Weyl parity factor is preserved). For a generator mode $(a,b)$ of coefficient $c_{a,b}$ a quantum kick commutator $iN[A_N,\cdot]$ on $(k,l)$ gives a mode $(k+a,l+b)$ with coefficient $2N\sin(\pi(la-kb)/N)c_{a,b}$, converging for every fixed index to $2\pi(la-kb)c_{a,b}$. Thus the classical infinitesimal pullback is
$$D_g e_{k,l}=2\pi\sum_{a,b}(la-kb)c_{a,b}e_{k+a,l+b}.\tag{4}$$
Taking one diagonal projects onto final momentum zero (modulo $N$ in finite dimension); for each fixed commutator order and fixed initial mode, all lifted frequencies are bounded so this is eventually ordinary equality. At each order coefficient convergence is therefore a finite calculation and trigonometric-polynomial Riemann summation applies. The absolutely summable bounds just below hold also at finite $N$ by $N|\sin(\pi z/N)|\le\pi |z|$. They justify the limits in (3) and identify the same $g_\ell$ as the previous actual hit theorem. Equivalently (3) is the Haar classical position conditional kernel composed with its transpose; independent triple samples are used only to describe the already justified limit.

For clarity, let $A$ denote the sum of absolute Fourier coefficients. The physical symbol obeys $\sum |c_{a,b}|\le79/50$, $|a|+|b|\le9$, $|b|\le1$. For any input with $|k|+|l|\le 9L$, $L\ge1$ integer, the order $j$ term in $\mathcal E_t e_{k,l}$ has $A$-norm at most
$$ (1000|t|)^j {j+L-1\choose j}.\tag{5}$$
Indeed its consecutive multipliers before dividing by $j!$ are bounded by $2\pi(79/50)81(L+i)$, $0\le i<j$. Bare frequency substitution and projection do not increase $A$-norm. The real flow series gives its actual value, since its Taylor integral remainder is bounded by the supremum of the next iterated derivative times $|t|^{j+1}/(j+1)!$, and the right side tends to zero here. The finite matrix series has the same normalized bound at every order (without using small $N\tau$).

## Calculate the first surviving microscopic harmonic

For $\ell=1$, the outgoing source before the kick is $e_{-3,-4}$. It requires at least four terms with $b=+1$ to project onto momentum zero. The incoming source has frequency $(-1,0)$ and evolves with time $-\tau$. Under $(S^{-1})^*$ its frequencies $(k,l)$ become $(3k-2l,-4k+3l)$, so only $(k,l)=(3h,4h)$ survive, producing spatial frequency $h$. The term $h=0$ vanishes at every order: the contribution to zero spatial–momentum frequency after a final bracket in (4) has $la-kb=0$, and the initial mode is nonconstant. All $h\ne0$ require at least four insertions; at order four only $h=\pm1$ can contribute, and all four momentum increments are $h$. The incoming minus time has positive fourth power. Thus in (3) order eight requires exactly four insertions on each side, with the outgoing frequency $-6-h$.

The only actual modes needed to evaluate this leading term are
$$ c_{a,b}=200^{-1}e^{-i b\alpha}R_a,\quad b=\pm1,\qquad
 R_0=1,\quad R_{\pm1}=-1/2,\quad R_{\pm7}=1/2,\quad R_{\pm6}=R_{\pm8}=-1/4.$$ 
These follow from $(1+\cos14\pi q)(1-\cos2\pi q)=r(q+1/2)$. With common factors stripped, start at $B_0(k_0)=1$. For a fixed sign $b$ iterate
$$ B_{j+1}(k+a)\mathrel{+}=B_j(k)R_a\big((l_0+jb)a-kb\big).\tag{6}$$
The four needed ordinary rational coefficients are:

| $h$ | incoming $(-1,0)$ to $(3h,4h)$, $b=h$ | outgoing $(-3,-4)$ to $(-6-h,0)$, $b=1$ |
| --- | ---: | ---: |
| $-1$ | $245/32$ | $153125/32$ |
| $+1$ | $-189/128$ | $-453789/128$ |

Multiplying the two column entries gives (2). The possible phase in (2) cannot cancel its larger summand: $37515625/1024-85766121/16384>30000$, and $(2\pi)^8\,30000/[(4!)^2 200^8]>10^{-12}$. For $\ell=1$, (5) with $L=1$ bounds every post-projection order by $(1000\tau)^j$ for both factors. As both start at order four, the product tail from total order nine is at most $\sum_{j\ge9}(j-7)(1000\tau)^j<10^{28}\tau^9$. This proves (1)'s coefficient bound and in particular $|g_1|>\frac12 10^{-12}\tau^8$.

## All spatial harmonics simultaneously; strict order to the endpoints

For arbitrary $\ell\ge1$ the outgoing bare source has momentum $-4\ell$, so it must accumulate at least $4\ell$ insertions. The incoming nonconstant frequencies still need at least four, since $l=4h$ and the zero Fourier coefficient vanishes identically. Use $L=\ell$ in (5) on both sides, $\binom{j+L-1}{j}\le 2^{j+L}$, and (3); writing $s=2000\tau$ gives the explicit bound
$$|g_\ell|\le 4^\ell s^{4(\ell+1)}/(1-s)^2.\tag{7}$$
In particular $\sum_{\ell\ge2}\ell^2|g_\ell|^2 \le 10^{86}\tau^{24}<|g_1|^2/2$: use $(1-s)^{-4}<2$ and $\sum_{\ell\ge2}\ell^2(16s^8)^{\ell-2}<5$ since $16s^8<1/100$; the remainder is at most $2560(2000\tau)^{24}$. Thus termwise differentiation is legitimate. In $0<u<1/2$, $|\sin(2\pi\ell u)|\le\ell\sin(2\pi u)$, so
$$-q_\tau'(u)\ge 4\pi\sin(2\pi u)\big[|g_1|^2-\sum_{\ell\ge2}\ell^2|g_\ell|^2\big]>0.\tag{8}$$
One obtains $q_\tau(u)=1+2|g_1|^2\cos(2\pi u)+R(u)$ with $\|R\|_\infty\le2\cdot10^{86}\tau^{24}$. The canonical signed limit of the preceding theorem equals $-\int t w(t)(1-e^{-tq_\tau(u)})\,dt$ for any far individual residue sequence converging to u. As a function of $q_\tau(u)$ it is strictly decreasing by positivity of the original window on an interval, giving the last conclusion. All inequalities compare **limiting** intensities at this physical pin; observability of the extremely small distinction at accessible N is not claimed. Neither total clean signed interference nor BGS/Sine2 is closed.
