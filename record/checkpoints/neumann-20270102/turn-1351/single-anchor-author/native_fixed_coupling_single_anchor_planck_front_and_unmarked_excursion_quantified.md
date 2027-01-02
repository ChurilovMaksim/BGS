# Fixed coupling selects one physical Planck-scale short anchor, with a nondegenerate all-level law and a signed excursion of the genuine unmarked flight front

Here the original FM001 kick is fixed at $\tau=10^{-80}$, $N=41^n\to\infty$. There are **no** variable-strength, auxiliary-heat, phase-randomization or torsion-pinning experiments. Use the genuine W6 pair at its two trivial Bloch pins. The physical selector is the exact splitting of unstable multipliers of the four fixed points, however small their separation at this single nonzero coupling. Comparing the separated multipliers *after* raising them to the growing calendar time is decisive; a uniform absolute $O(\tau)$ comparison of the exponents is not sufficient.

Let $F$ be the physical kick-after-cat map, $X_*=(1/2,1/2)$ and $\Lambda_*=J^u F(X_*)$ in the unit-unstable frame. Put $c_1=(1-\lambda^{-1})^{-1}$ for the *bare* $\lambda=3+2\sqrt2$, as required by the original hard labels. In the actual normalized chart at $X_*$ let
$$
 J_*(v)=\int_{I_u(X_*;c_1)\times I_s(X_*;c_1)}
    e\big(\pm(1-\Lambda_*^{-1})v a b\big)\,da\,db,\qquad e(y)=e^{2\pi i y}.       \tag{1}
$$
Keep both true hard sign intervals on each axis with their actual positions. The sign in (1) is the original common orientation; its conjugation cannot change the measured squared modulus. The area $J_*(0)>0$ is the product of those two positive total widths.

For any integer shift $K$ take $t_n=\lceil\log_{\Lambda_*}N\rceil+K$ and $\kappa_n=N\Lambda_*^{-t_n}$. At any physical band clock choose $k=\lfloor m/2\rfloor$, fix the two starts $(0,0),(k,k+1)$ and the two exact maximal-flag lengths $k+t_n,\ m-k+t_n-1$. Write $B_m(1;k,t_n,t_n)$ for the corresponding original signed full-root coefficient before its $m^2$ independent common placements. The following **unheated, all-level** evaluation is uniform in the clock:
$$
 N^2 B_m(1;k,t_n,t_n)
    =\Lambda_*^{-1}\kappa_n^2\,|J_*(\kappa_n)|^2+o(1).                         \tag{2}
$$
It is unchanged at this accuracy by restricting these prescribed flags to distinct primitive geometries. This is a label-counted two-flag subtotal, not the once-counted existence indicator on all pairs. In particular with any sufficiently large **fixed** $K$, the true signed value after its $m^2$ placements has real part bounded above and strictly away from zero at **every sufficiently large level and every band clock**. The quantity $N^2B_m$ has a nondegenerate limiting empirical distribution on the actual integer levels: it is the image of the probability $dv/(v\log\Lambda_*)$ on $[\Lambda_*^{-K-1},\Lambda_*^{-K}]$ by $v\mapsto\Lambda_*^{-1}v^2|J_*(v)|^2$. No averaging or genericity of the prequantum anchor phases is assumed.

There is also a result for the **actual once-counted unmarked** observable of the macroscopic two-seam theorem. There exist fixed $J,C,c>0$ such that at every sufficiently large tower level at least one integer $|j|\le J\log(2N)$ satisfies, at every canonical band clock $m$ of its parity,
$$
  \Re\frac{U(m,(m+j)/2)}{m^2}\le -c N^{-C}.                                  \tag{3}
$$
No additional marks or radical exclusion are used in (3). This provides an actual quantitative signed excursion within logarithmic distance of the original half-clock, on every large level, not just algebraic nonvanishing somewhere on a subsequence. Neither its offset nor its parity is asserted to be fixed, and the unknown power in (3) need not reach any canonical BGS normalization. In particular this is **not** a sign or size theorem for the exact threshold $j=0$ or $1$, or for $R(0,0)$, $J_2$ or spacings.

## 1. Four known true fixed multipliers, one survives the logarithmic shift

The verified fixed-point computation in `root_fixed_point_multipliers.md` (import 09fac7ff, embedded original 42e52ff2, equations (1)–(7)) gives all of this explicitly. For clarity: on $q=0,1/2$ the gradient of the true Hamiltonian vanishes identically; the linearized kick is the exact shear $\left(\begin{smallmatrix}1&0\\ \tau a_{qq}/(2\pi)&1\end{smallmatrix}\right)$. By conjugacy the four retained fixed points are all of them. Their one-step traces in the order $00,01,10,11$ are
$$
 T_X=6-(2\pi\tau/125)c_X,\qquad
 (c_{00},c_{01},c_{10},c_{11})=(-19606,-19594,24306,24894).
$$
All $T_X>2$, determinant one, so $\Lambda_X=(T_X+\sqrt{T_X^2-4})/2$. Consequently $\Lambda_*<\Lambda_X$ at every other fixed point. At our fixed $\tau$ this is strict, uniformly in $N$ but **not** uniformly as $\tau\downarrow0$. At an individual fixed point $r_t(X)=\Lambda_X^t$ exactly, independent of the metric used for this closed power. For $t=t_n$ let $v_X=N/r_t(X)$. Then $v_{X_*}=\kappa_n$ lies in a fixed positive compact interval, whereas
$$
   v_X=\kappa_n(\Lambda_*/\Lambda_X)^{t_n}=o(1)\quad(X\ne X_*).               \tag{4}
$$
The huge possible onset scale is not disguised by a finite-level numerical calculation.

## 2. A direct physical, finite-frequency approximation with a relative per-anchor cost

Use bd53b09d, bb7a85f5 §1 and 11f97d1f §1, strictly with the original normalized axes. We explain why the fixed $d=1$, growing $t>d$ use of the local aperture does **not** appeal to the two-block transfer estimate that requires $t\le d$, or to the separate symmetric $d=2t$ theorem (8).

At each $X$ slide the positive switch by $j=\lfloor t/2\rfloor$. The hard rectangle has the two rescaled coordinates $a,b$ over $I_u(F^tX;c_1)\times I_s(X;c_1)$; here $F^tX=X$. When the normalized physical middle plaque is pulled back $j$ steps, the area identity is $a_{X_j}(Vw,Uy)=a_X(lw,y)$ with $l=r_t(X)^{-1}$ as in (1) of 11f97d1f. This uses precisely the $t$ iterates **along the fixed point** to transport the two axis widths. The $d$ iterates in the rectangle-flux relation run from the middle chart back to itself; here there is just one such iterate. Covered boxes stay bounded even when $t>d$: up to the middle the incoming bare unstable/stable sizes are $O(\lambda^{-d-t+j}),O(\lambda^{-j})$, and the outgoing ones $O(\lambda^{-t+j}),O(\lambda^{-d-j})$. The fixed-scale continuation of each axis is along that same plaque. The period-one factor $1-r_d^{-1}=1-\Lambda_X^{-1}$ is retained. The axis-normalized density equals one on the stable axis and is uniformly $C^{.99}$, so for bounded $a,b$ the scaled flux and the square-root amplitude in (2)–(3) of 11f97d1f are respectively
$$
 (1-\Lambda_X^{-1})ab+O(l^{.99}),\qquad 1+O(l^{.99}).
$$
The true imaginary W6 insertion costs $O((1+t+\log N)/N)$ times the positive one-endpoint mass, by bd53b09d §§2–4 (the logarithmic defect is bounded before multiplication by $N^{-1}$). Thus, writing $J_X$ for (1) with $X$ instead of $X_*$ and $A_X(N)$ for its **unit** true inverse prequantum holonomy, the original one-endpoint field is
$$
 G_{1,h}(t)=\sum_{FX=X} A_X(N)\Lambda_X^{-1/2}l_X
 \left[J_X(v_X)+O\!\left((1+v_X)l_X^{.99}+(1+t+\log N)/N\right)\right],
 \qquad l_X=\Lambda_X^{-t}.                                                  \tag{5}
$$
In this formula there are four actual period-one roots, no net-short-frequency averaging, no Jacobian of the topological conjugacy, and no constant replacement of (1). Equations (1)–(3) of 11f are single-rectangle identities; their use here does not extend its separately stated $d=2t$ threshold without proof. Since all $v_X$ are bounded, the bracket error is uniformly $o(1)$ and the *complete* error after multiplying (5) by $N$ is $o(1)$. The three faster-root terms also become $o(1)$ in this same normalization by (4), regardless of their phases. We obtain the calibrated complex statement
$$
 N G_{1,h}(t_n)=A_{X_*}(N)\Lambda_*^{-1/2}\kappa_nJ_*(\kappa_n)+o(1).          \tag{6}
$$
In particular this dominant-anchor phase may rotate arbitrarily. No attempt is made to drop it from (6).

To pass to the true full coefficient, bd53b09d (2) applies with $o_1=t_n,o_0=t_n-1,d=1$ and both lengths $\ge\lceil m/2\rceil$. Its leading scalar is $b_{m,h}=1+O(N^{-1})$ and its absolute error before the free placements is $O(P_*N^{-2}(1+\log N)^2)+O_M(N^{-M})$. Here $E=2t_n-1,Q_*=1,B_*=2t_n$ for large $n$. Thus
$$P_*\ll\lambda^{-(2-4(1-\beta))t_n},\qquad \beta>1-10^{-7},$$
so multiplication of the error by $N^2$ is harmless. Equation (2) now follows from (6). Proper-geometry subtraction for these two prescribed macroscopic flags costs $\mathrm{poly}(m)e^{-cm}$ by W17 and the two polynomial-Wiener masks; coincident primitive geometry forces a nonzero self-flight of length at least $.49m$ at one of the distinct lags and its positive squared mass has the same type of bound, precisely the corrections of the macroscopic two-seam source §4.

## 3. Empirical law and the original signed unmarked front

The number $\log41/\log\Lambda_*$ is irrational: rationality would make $\Lambda_*$ algebraic, hence its trace reciprocal sum algebraic, contradicting $T_*=6-(2\pi\tau/125)24894$ and the transcendence of $\pi$. Therefore the fractional parts $\{n\log41/\log\Lambda_*\}$ are equidistributed on the circle (the finite normalized geometric series vanishes at each nonzero Fourier integer, then approximate by trigonometric polynomials). Since no such level is an integer multiple in this logarithm, the stated log-uniform law follows, including arbitrary continuous bounded tests of the squared profile in (2). The chart intervals are bounded and nonempty. The function $J_*$ is entire with $J_*(0)>0$, and $v^2|J_*(v)|^2$ is real analytic, equal to a positive constant times $v^2+O(v^3)$ as $v\downarrow0$. It is not constant on any positive interval. Choose a sufficiently large fixed $K$ that $|J_*(v)|\ge J_*(0)/2$ on the whole indicated band. This proves nondegeneracy and the positive lower bound.

For completeness connect the microscopic labeled selector to the *unmarked* result, rather than identifying a prescribed summand with the unmarked value. Let $a_{N,d}$ be the true profile of the macroscopic two-seam Gram theorem. Its uniform individual schedule error is $O(e^{-cm})$, so (2) with the above choice of $K$ implies $|a_{N,1}(t_n)|\ge c/N$ at all large $N$. The root-free overall phase of this calibrated profile is irrelevant. Let $E_N$ denote the single real positive-part detector (2) of 907d3fe2, calculated using both parities of the actual raw, fixed-pin threshold measurements. In its notation, the bounded-strip Cauchy and slit estimates give on a fixed $0<t_0$ and all $|\theta|\le\pi$
$$
 \sup\|F(t_0+i\theta)\|\le C N^{C_0}(E_N+e^{-c_0N})^{\gamma_0}
$$
for $\gamma_0>0$. Fourier inversion **of a component**, not just of the scalar product, yields
$$
 e^{(r-d/2)t_0}|a_{N,d}(r)|\le
 \sup_{|\theta|\le\pi}\|F(t_0+i\theta)\|.                                  \tag{7}
$$
For odd $d$ first multiply the component by $e^{dz/2}$, recovering its integer Fourier series; the captured component norm is unaffected by the unitary angle factor. More generally integrating the squared norm gives the corresponding weighted sum of squares by Parseval. At $d=1,r=t_n$, (7) and the $c/N$ lower bound force $E_N\ge N^{-C_1}$ for some fixed finite $C_1$. This deduction does not assume the initial unmarked value has either sign.

For precision $N^{-C_1-2}$ use the genuine logarithmic truncation of 907d3fe2 §2. The signed average defining $E_N$ is now positive and differs from the truncated negative of the weighted real $u_N(j)$ sum by $o(N^{-C_1})$. All weights in this last sum are strictly positive. On $|j|\le J\log(2N)$ their **total** is polynomial, at most $C\log(2N) e^{B J\log(2N)}$. Thus for some $j$ one measured $\Re u_N(j)$ is at most $-c N^{-C}$, proving (3). The uniform same-front clock error is exponentially small, so the same $j$ works for every band clock of its parity. This positivity/continuation step is indispensable: unrelated unmarked signed configurations may cancel any one chosen prescribed diagram.

**Distinctions.** 0ebb4245 had arithmetic bare-spike exact nonvanishing at the exact half, restricted to a subsequence and without quantitative transfer of size or sign to the true kick. Here (2) is a direct asymptotic evaluation for a genuine physical two-flag family on every large level; (3) gives a sign and a power bound for the full unmarked union somewhere in its logarithmic threshold front, not the sharpened claim at the exact half. Neither result evaluates $J_2$ or proves cold Sine universality. We do not extrapolate (2) to moderately sized levels before the fixed multiplier splitting becomes effective.

## 4. Explicit original endpoint distribution at the single buffer $K=1$

One need not leave the choice “sufficiently large $K$” qualitative. Use the independent fixed-scale chart bounds of 179051c3 §1 **only** for the *fixed* endpoints at $d=1$: in the same determinant-one unit-unstable, dual-stable gauge, each of the eight actual endpoints differs from its bare value by at most $2\cdot10^{19}|\tau|=2\cdot10^{-61}$. This assertion involves neither $t_n$ nor the nonlinear long power; in particular we do **not** substitute $\lambda^{t_n}$ for $\Lambda_*^{t_n}$. In bare coordinates the respective intervals are $[-a,-a/\lambda]\cup[a/\lambda,a]$ and $[-b,-b/\lambda]\cup[b/\lambda,b]$ up to immaterial endpoint inclusions, where
$$
     a=\frac{c_1}{2}\sqrt{3/2},\qquad b=\frac{c_1}{\sqrt3}.
$$
Their product area is $\sqrt2$. Allowing the above eight independent endpoint errors gives actual widths product between $1.41$ and $1.42$, and throughout the true intervals $|u|<.75, |w|<.71$. Also $5.82<\Lambda_*<5.84$. For $K=1$ the whole phase on $0<v\le\Lambda_*^{-1}$ has magnitude below $.48$ radians because $2\pi(1-\Lambda_*^{-1})v|uw|<.48$. If $A=J_*(0)$, it follows that $|J_*(v)|\ge(1-.48^2/2)A$, and $|J_*'(v)|\le2\pi(1-\Lambda_*^{-1})(.75)(.71) A$. Thus $|J_*|>v|J_*'|$ on this entire interval and $v^2|J_*(v)|^2$ is strictly increasing there by differentiation. Consequently the liminf and limsup of the **real part** of $N^2B_m$, for any sequence of canonical clocks, are attained in the limiting law at $v=\Lambda_*^{-2}$ and $\Lambda_*^{-1}$ respectively. They satisfy
$$
\begin{aligned}
 .0002970567426437 &< \liminf \Re (N^2B_m) < .0002970567426439,\\
 .0097636495189237 &< \limsup \Re (N^2B_m) < .0097636495189239 .
\end{aligned}                                                                         \tag{8}
$$
In particular for all sufficiently large $n$ and all band clocks the actual $m^2$-placement real signed subtotal exceeds $.00045$.

Here is a reproducible enclosure calculation, not an extrapolation from small torus samples. To evaluate (1) with the true $\Lambda_*$ but bare sign endpoints the symmetric rectangle integral is the real series
$$
 4\sum_{j\ge0}\frac{(-1)^j[2\pi(1-\Lambda_*^{-1})v]^{2j}}{(2j)!(2j+1)^2}
     (a^{2j+1}-(a/\lambda)^{2j+1})(b^{2j+1}-(b/\lambda)^{2j+1}).
$$
The first thirteen terms suffice: since the integrand is $\cos$ on an interval of arguments of magnitude $<.48$, its Taylor remainder is at most $1.42\cdot .48^{26}/26!<3\cdot10^{-35}$. The normalized true-versus-bare endpoint symmetric-difference area is $<10^{-58}$, by summing the eight endpoint errors times twice a maximum opposite total width. At each endpoint $v$ multiply by $v^2/\Lambda_*$ and square the modulus with these additive bounds included. For example substituting rationals bracketing $\pi,\sqrt2,\sqrt3$ to $10^{-30}$ with outward operations gives the looser intervals (8); the reproducible gate computes them with rational interval endpoints and the exact fixed $\tau$. No asserted precision in the *finite-$N$ convergence rate* follows from (8).
