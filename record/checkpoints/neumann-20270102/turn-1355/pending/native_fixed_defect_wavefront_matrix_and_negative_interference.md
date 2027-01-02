# The full fixed-defect physical two-flag wavefront, with persistent destructive interference at a prescribed pair of calendars

Fix the original nonlinear strength $\tau=10^{-80}$, the odd levels $N=41^n$, and any fixed integer slip $d\ge1$. There is no auxiliary noise, parameter averaging, twist, orbit-dependent phase adjustment or parity projection. For all actual $5N/4\le m\le7N/4$, let $k=\lfloor m/2\rfloor$. Define $B_m(d;r,s)$ to be the original signed full-root coefficient for two prescribed maximal hard flags starting at $(0,0),(k,k+d)$ with lengths $k+r,m-k+s-d$, **before** the $m^2$ common placements. Put $H=\log(3+2\sqrt 2)$, $\mathcal I_N=[\log N/(2H),2\log N/H]\cap\mathbb Z$. All these lengths exceed $\lceil m/2\rceil$ for $N$ sufficiently large. Constants can depend on fixed $d$ and the physical map. We do not assume they are uniform as $\tau\to0$.

For each actual short root $F^dX=X$ write $R_j(X)=J^uF^j(X)$ in the original normalized frame, $v_{X,t}=N/R_t(X)$, $A_X(N)=a_{d,X}(N)^{-1}$ for its actual level-$N$ inverse prequantum holonomy. Use the true fixed-size hard coordinates of 11f97d1f (7), with the original common orientation $\epsilon=\pm1$ and bare endpoint factor $c_d=(1-e^{-dH})^{-1}$. They give the calibrated pulse
$$
 J_{X,i}(v)=\int_{I_u(F^iX;c_d)\times I_s(X;c_d)}
 e\!\left(\epsilon (1-R_d(X)^{-1})v a b\right)\,da\,db,\qquad
 W_N(t)=\sum_{F^dX=X}\frac{A_X(N)}{\sqrt{R_d(X)}}v_{X,t}J_{X,t\bmod d}(v_{X,t}).
 \tag{1}
$$
Here $e(x)=\exp(2\pi i x)$; both separated sign intervals on each axis are retained. The locations, not just their lengths, enter (1). In particular $W_N$ is *not* an unmarked short trace, and $d$ is fixed, not a surrogate for the separate growing-slip $d=2t$ problem.

**Matrix theorem.** Uniformly in the physical band clock, with the original one-endpoint field $G_{d,h}$, $h=N^{-1}$,
$$
 \sum_{t\in\mathcal I_N}|N G_{d,h}(t)-W_N(t)|=O_d(N^{-.24}),\qquad
 \sum_{r,s\in\mathcal I_N}\left|N^2 B_m(d;r,s)-W_N(r)\overline{W_N(s)}\right|
       =O_d(N^{-.24}).                                                     \tag{2}
$$
The fields have bounded $\ell^1(\mathcal I_N)$ norm. Thus (2) includes *every* bounded test on this growing matrix, including tests depending on $N,m,r,s$, not only a fixed diagonal or a weak average. The second assertion still holds when restricted to distinct primitive long geometries. An individual pulse is localized about $\log N/H_X$, where $H_X=(\log R_d(X))/d$. The entire signed overlap, including all relative phases and possible cancellations at equal exponent, is retained.

**Opposite-sign original physical flags.** For $d=1$ use $X_{00}=(0,0), X_{01}=(0,1/2), X_{10}=(1/2,0), X_{11}=(1/2,1/2)$. Put $\Lambda_X=R_1(X)$, $t_X=\lceil \log N/\log\Lambda_X\rceil+1$, $\kappa_X=N\Lambda_X^{-t_X}$, $p_X=\Lambda_X^{-1/2}\kappa_X J_{X,0}(\kappa_X)$. At these four prescribed calendars,
$$
 N^2B_m(1;t_X,t_Y)= A_X(N)\overline{A_Y(N)}\,p_X\overline{p_Y}+o(1)
 \quad\text{for all } X,Y.                                                \tag{3}
$$
The $p_X$ are uniformly bounded away from zero. At **every sufficiently large physical level and every band clock**,
$$
 \Re\{m^2 B_m(1;t_{00},t_{01})\}<-.00023,\qquad
 \Re\{m^2 B_m(1;t_{10},t_{11})\}> .00023.                                \tag{4}
$$
There is an actual negative off-diagonal entry, not a negative proxy, a tuned external character, or a deduction of its sign from a positive diagonal. The coordinates $t_{00},t_{01}$ eventually separate despite their tiny classical exponent difference. All 16 calibrated entries $N^2B_m/(p_X\overline{p_Y})$ recover their *true physical* relative holonomy up to $o(1)$. Both inequalities are for prescribed original signed two-flag subtotals, not for the once-counted unmarked union or $J_2$.

## 1. Why both temporal tails of the *native* field are controlled

Use the single-rectangle identities (1)–(5) of 11f97d1f, derived from the exact exchange of bd53b09d and the normalized chart of bb7a85f5. The final symmetric theorem of 11f97d1f, its unrelated upper transfer restricted to $t\le d$, and the special smallest fixed-point diagonal of bdfc585e are **not** replacements for the following argument. Slide the switch by $j=\lfloor t/2\rfloor$. In its middle coordinates $V=R_{t-j}(F^jX)^{-1}$, $U=R_j(X)^{-1}$, with $VU=l=R_t(X)^{-1}$. The normalized density pulls back exactly to $a_{F^jX}(Vw,Uy)=a_X(lw,y)$. This pullback does not require $t\le d$. The hard widths along the middle incoming/outgoing bare axes are $O_d(e^{H(-t+j)}),O_d(e^{-Hj})$: before passing to the middle and on the continued axes the bare coordinates remain bounded. The $d$-step flux pullback also stays in a bounded lifted box: $R_b(X)/R_d(X)\le 5^{-(d-b)}$ for $0\le b\le d$. These bounded lifts and the finite middle transport give exactly the same hard rectangles when $t>d$. The endpoint $F^tX$ need not be $X$; it explains the residue mark in (1). At each root the true coefficient contributing to $G_{d,h}$ is
$$
 A_X(N) R_d(X)^{-1/2} l\,D_{X,t},\quad
 D_{X,t}=\int A(a,b)e(\epsilon v\phi(a,b))\,da\,db+O_d((1+\log N)/N),
 \quad v=Nl.                                                               \tag{5}
$$
In (5) $t\in\mathcal I_N$; the discarded imaginary W6 insertion has this cost *relative to the one-endpoint positive prefactor*, by bd53b09d §§2–3. The real two-endpoint correction will be retained. Here
$$
 A(a,b)=\sqrt{a_X(la/R_d,b)a_X(la,b)},\qquad
 \phi(a,b)=\int_0^a\int_{b/R_d}^b a_X(lw,y)\,dy\,dw.
$$
With $\alpha=.99$, the density is one on the stable axis and is $C^\alpha$ on these boxes. Consequently
$$
 |D_{X,t}-J_{X,t\bmod d}(v)|\le C_d\{(1+v)l^\alpha+(1+\log N)/N\}.        \tag{6}
$$
Crucially we also have the *native high-frequency* bound
$$
 |D_{X,t}|\le C_d\{(1+v)^{-1-\alpha}+N^{-\alpha}+(1+\log N)/N\}.           \tag{7}
$$
For clarity, at each fixed nonzero $b$ change $a$ to $\phi/b$. Its derivative is positive and differs from $1-R_d^{-1}$ by $O(l^\alpha)$ in $C^\alpha_a$; the transformed amplitude is a constant plus $O_{C^\alpha}(l^\alpha)$. The latter gives $O(l^\alpha(1+v)^{-\alpha})\le C N^{-\alpha}$ by a half-wavelength difference, including the two hard endpoints. Integrate the constant exactly: two faces each have factor $O(1/(v b))$. The exact period-$d$ area identity gives $\partial_b\phi(a_*,b)=\int_{a_*/R_d}^{a_*}a_X(lw,b)dw$, bounded away from zero in magnitude on each face, with bounded $C^\alpha_b$ norm. Changing $b$ to that phase and taking its Hölder difference gives the extra $v^{-\alpha}$. Use a constant for $v<1$. This retains a second edge gain even for roots at which $v$ grows; discarding their oscillation would make (3) at the faster roots inaccessible. For the calibrated bilinear $J$, a first exact integration in $a$ followed by integration by parts in $b$ on each sign interval (all $a_*,b$ separated from zero) gives $|J(v)|\le C_d\min(1,v^{-2})$.

The $v_{X,t}$ decrease by a factor at least $5$ at every step. The genuine one-step bound $|\log J^u F-H|<10^{-5}$ implies $\sup_{t\in\mathcal I_N}v_{X,t}\le N^{.501}$ for all large $N$. For $v\le N^{1/4}$, summing $v$ times (6) by a geometric series gives
$$
 C_d\{N^{-.99}[(N^{1/4})^{1+.99}+(N^{1/4})^{2+.99}]
       +N^{-3/4}(1+\log N)\}=O_d(N^{-.2425}).
$$
For $v>N^{1/4}$, sum $v$ times (7) and the separate bilinear bound for $J$. The sum of $v^{-\alpha}$ is $O(N^{-.2475})$, that of $v^{-1}$ is $O(N^{-.25})$; the remaining cost is $O_d(N^{.501}(N^{-.99}+(1+\log N)/N))$. Taking the finite sum over $X$ proves the first assertion of (2) with the stated margin. In particular no prelimit moment bound or cancellation of distinct short roots is needed. The bound $|vJ(v)|\le C_d\min(v,v^{-1})$ has bounded sum. Writing $t=qd+i$, $0\le i<d$, we have $R_t=R_d^qR_i$. Thus $v_{X,t}=(\exp(iH_X)/R_i)\exp[-H_X(t-\log N/H_X)]$, with $i$ an integer residue in this real exponential. The total calibrated mass outside distance $M$ of the corresponding root's center is $O_d(e^{-c_d M})$.

## 2. From one-root pulses to the actual signed growing matrix

In bd53b09d (2) use $o_1=r,o_0=s-d$. For all sufficiently large $N$ these are positive, $E=r+s-d$, $Q_*=d$, $B_*=r+s$. Its real common scalar $b_{m,h}=1+O(N^{-1})$ is not an arbitrary time phase. Its absolute remainder after $N^2$ rescaling is
$$
 O_d(\lambda^{-[1-2(1-\beta)](r+s)}(1+\log N)^2)+O_M(N^{2-M}),
 \quad\lambda=e^H,\quad \beta>1-10^{-7}.
$$
Summing even the entrywise supremum over $O((1+\log N)^2)$ entries gives $o(N^{-.24})$ since $r+s\ge\log N/H$. The outer product is Lipschitz for bounded $\ell^1$ factors in the entrywise sum norm, by expanding the two terms in its difference. Together with the one-endpoint estimate and the real scalar bound this proves (2). For distinct primitive geometries the same two individual original polynomial-Wiener masks and the W17 proper-root and macroscopic nonzero-self-flight bounds used for bdfc585e §2 apply uniformly here: $d$ is fixed nonzero, both flag lengths are $m/2+O(\log N)$, and the two distinct lags differ by $d\bmod m$. Removing the proper or coincident geometries therefore costs at most $\operatorname{poly}(m)e^{-cm}$ per entry. This remains negligible after both summations and all placements.

## 3. Four isolated returns read the odd holonomy, including its negative sign

The true fixed-point derivative calculation 09fac7ff gives four distinct traces $6-(2\pi\tau/125)c_X$, $c_X=(-19606,-19594,24306,24894)$. All exceed 2, the positive expanding multipliers are $(T_X+\sqrt{T_X^2-4})/2$, and the four roots are exhaustive by conjugacy. Thus for $t=t_X$, $v_{X,t}=\kappa_X\in[\Lambda_X^{-2},\Lambda_X^{-1}]$, whereas each $v_{Y,t}$ for $Y\ne X$ tends either to zero or to infinity. Both tails of its calibrated pulse vanish. Applying (2) first to each of the four physical calendars and then to every pair proves (3). One must not replace the tiny fixed gap by an $N$-uniform perturbative comparison with the bare multiplier. The rate $.24$ in (2) applies with *all* terms retained; it is not the possibly much slower rate of separation between these actual four roots.

The odd W6 action can be checked in its own line bundle, not inferred from a sign of an unweighted trace. At zero kick, c505c550 (2) gives $Q(X)=(w_qw_p+\sigma(w,X))/2\bmod1$ with $w=(L-I)X$, $L=(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix})$, giving $(0,1/2,3/4,3/4)$ in the displayed order. The true field uses its inverse $e(-NQ)$. For the exact kick these points stay equilibria for the entire parameter path; each closed-orbit variation contributes the genuine Hamiltonian value $\pm N a(X)$ to the angular derivative, with the same global orientation. This follows by cancellation of the successive endpoint-connection terms, including the deck derivative, as in 179051c3 §2; at these stationary points there is *no* Taylor remainder. The values of $a$ are respectively $(9/10,9/10,-11/10,-11/10)$ (also independently checked in 6e123dff). Hence
$$
 A_{00}(N)\overline{A_{01}(N)}=-1,\qquad
 A_{10}(N)\overline{A_{11}(N)}=+1
$$
for every odd $N$, with either consistent overall orientation. No Maslov phase can be selected independently by root in (1).

In the original unit-unstable, dual-stable gauge, the fixed endpoint estimate of 179051c3 §1 applies to every root in the same fixed-size chart at $d=1$, not to the evolving long multiplier. In particular $5.82<\Lambda_X<5.84$, $J_{X,0}(0)>1.41$, $|a|<.75, |b|<.71$ on the hard rectangle, and $2\pi(1-\Lambda_X^{-1})\kappa_X|ab|<.48$ as in bdfc585e §4. In the double integral $J_{X,0}(\kappa_X)\overline{J_{Y,0}(\kappa_Y)}$ the difference phase therefore has magnitude below $.96$. Its real part exceeds $1.41^2(1-.96^2/2)$, regardless of any tiny nonsymmetry of the actual sign intervals. This also bounds each $|p_X|$ away from zero. Since $\kappa_X,\kappa_Y\ge 5.84^{-2}$,
$$
 \Re(p_X\overline{p_Y})>\frac{1.41^2(1-.96^2/2)}{5.84^5}>.00015 .
$$
Multiplying by the exact locked signs, using the strict margin in this bound, $(m/N)^2\ge25/16$ and the uniform $o(1)$ proves (4). Positions $t_X$ are selected by actual classical expansion; even at those positions all short roots have contributed to the measured quantity before their two tails were estimated. This sign phenomenon disappears if one replaces all genuine orbit phases by positive moduli. Neither this measured pair of prescribed flags nor the whole fixed-$d$ matrix includes the other slips, the once-counted unmarked critical front, the unheated canonical band, or the local eigenphase law.
