# Weak Sine₂ requires polynomial signed mass at a single critical winding blank (BGS-TRACE-740)

**14 December 2026. Scoped analytic proof.** The original Heisenberg clocks admit a local necessary condition stronger than the test of a single plateau value. The lower bound (D11) keeps the unmarked plateau contribution and adds a power-amplified bounded probe. If this power of signed mass is absent at one fixed radius, every subsequential point-process limit has a Fourier gap across the open band (§D10).

**Scope.** This is a conditional obstruction and a necessary local signed mass, not an evaluation of the signed mass or proof of a limiting law. We use only the true unmarked return at the literal fixed kick $\tau=10^{-80}$ and zero boundary, through odd $N$. Displacements are in the **bare conjugacy coordinates**, not position-path equalities, physical distances after conjugacy, or translated-complement labels at clock $m+1$.

## D1. The smaller test

Let $I_N=[5N/4,7N/4]\cap\mathbb Z$, $w_m=16(1-4|m/N-3/2|)_+^2$ and
\[
 V_N=N^{-2}\sum_{m\in I_N}w_m|\mathrm{Tr}\, U_N^m|^2 .
\]
Here $\mathrm{Tr}$ is ordinary trace. Take the earlier [full winding identity and logarithmic blank theorem](physical_logarithmic_blank_winding_suppression_2026-12-04.md), with
\[
 L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\quad
 \lambda=3+\sqrt 8,\quad G_m=\mathrm{Fix}_{\mathbb T^2}(L^m),\quad
 C_m(v)=\sum_{x\in G_m}\overline{\beta_m(x)}\,\beta_m(x+v).
\]
The amplitudes are the actual Gaussian-sector amplitudes, including repetitions and their physical phases, with a common unit scalar immaterial. For $v\in G_m$, let $x_j(v)\in[-1/2,1/2)^2$ represent $L^jv$ and let the cyclic digits be $x_{j+1}(v)-Lx_j(v)$. Fix a sufficiently large constant $B$ as in D3 below. Write $\mathcal D_m$ for nonzero $v$ whose digit word has **no** cyclic run of at least $\lceil B\log(2N)\rceil$ successive zero digits.

For any fixed $\rho>0$, let $a=\rho/\sqrt N$ and use
\[
 P_{\rho,N}(v)=\prod_{i=1}^2(1-\|v_i\|_{\mathbb R/\mathbb Z}/a)_+,
 \qquad
 E_{\rho,N}=\frac1N\sum_{m\in I_N}w_m
  \sum_{v\in\mathcal D_m}P_{\rho,N}(v)\operatorname{Re} C_m(v).
 \tag{D1}
\]
Taking the real part avoids any issue from half-open lifts in a digit mask. Then, without any boundedness hypothesis on $V_N$,
\[
 \boxed{\ E_{\rho,N}\ \ge\ \rho^2 V_N-\frac83-o(1).\ }             \tag{D2}
\]
Thus CUE plateau convergence $V_N\to 8/3$ requires $\liminf E_{2,N}\ge8$. If along any infinite subsequence $\limsup E_{2,N}\le 8-\delta$ for fixed $\delta>0$, then along that subsequence
\[
             \limsup V_N\le 8/3-\delta/4 .
\]
The required estimate is **one-sided**: no vanishing estimate is needed. This strict deficit also contradicts weak Sine₂ by [TRACE-672, the bounded local test](physical_native_plateau_deficit_7power.md), or directly by lower semicontinuity applied to the squared signal in D5 below. A general failure in the opposite direction need not imply such a contradiction.

## D2. How few displacements enter

For every sufficiently large $N$, $a<1/2$ and the nonzero-weight displacements have $\|v\|_{\mathbb T^2,\infty}<a$. Their number before the additional digit exclusions is
\[
       |G_m|\left(4\rho^2/N+O_\rho(N^{-1/2}\lambda^{-m/2}+
                                            \lambda^{-m})\right).
 \tag{D3}
\]
Indeed $G_m$ is the lattice $(L^m-I)^{-1}\mathbb Z^2$ modulo $\mathbb Z^2$; $|\det(L^m-I)|=\lambda^m+\lambda^{-m}-2=|G_m|$. Right multiplication of the lattice basis by the integer unimodular $L^{\lfloor m/2\rfloor}$ gives a fundamental parallelogram of diameter $O(\lambda^{-m/2})$ by diagonalizing $L$. Compare the square with the resulting translated cells on the torus, losing only the boundary strip of that width. This is an upper bound after exclusions, not a smallness estimate for signed mass.

Moreover $\|L^j\|_\infty\le C_L\lambda^{|j|}$ for all integers $j$. For $h=\lfloor\log_\lambda(1/(4C_L a))\rfloor$ the real lifts $L^jx_0(v)$ stay in the interior of the centered square for all $|j|\le h$. Hence each tested displacement has a **prescribed** blank at digits $-h,\ldots,h-1$, of length $2h=\log_\lambda N+O_\rho(1)$. Nothing requires another such blank elsewhere. It is essential that the test is rooted at one date; no union bound over its $m$ rotations is used.

## D3. Positivity on the full group, then deletion

Use normalized finite Fourier coefficients $\widehat f(\chi)=|G_m|^{-1}\sum_{v\in G_m}f(v)\overline{\chi(v)}$. For $a<1/2$ the periodic one-dimensional tent is $a^{-1}$ times the circle convolution of $\mathbf1_{[-a/2,a/2]}$ with its reflection. Thus the torus coefficients of $P_{\rho,N}$ are
\[
 a^2\operatorname{sinc}^2(a n_1)\operatorname{sinc}^2(a n_2)
 \quad(n\in\mathbb Z^2),\qquad \operatorname{sinc}(t)=\sin(\pi t)/(\pi t)
\]
with value 1 for $\operatorname{sinc}(0)$. They are nonnegative and sum to $P_{\rho,N}(0)=1$. Restricting this absolutely convergent series to $G_m$ coalesces coefficients with identical characters. In particular its finite Fourier coefficients are nonnegative, sum to one, and its trivial coefficient **is at least** $a^2=\rho^2/N$, without needing a no-alias assumption.

The full winding identity gives $\left|\sum_x\beta_m(x)\right|=|\mathrm{Tr}\,U_N^m|$. Direct multiplication and finite Fourier inversion give
\[
 \sum_{v\in G_m} P_{\rho,N}(v) C_m(v)
 = \sum_{\chi\in\widehat G_m}\widehat P_{\rho,N}(\chi)
                  \left|\sum_{x\in G_m}\beta_m(x)\chi(x)\right|^2
 \ge \frac{\rho^2}{N}|\mathrm{Tr}\,U_N^m|^2.                      \tag{D4}
\]
No nonzero twist is being substituted for the desired one. The nonnegativity is asserted **only before deletion**; the left side is then real.

By the [logarithmic blank theorem, §§5–7](physical_logarithmic_blank_winding_suppression_2026-12-04.md), $C_m(0)=1+O(e^{-cm})$, and the total signed contribution of nonzero displacements having any blank of at least $\lceil B\log(2N)\rceil$ digits, tested against $P_{\rho,N}$, is $O(N^{-3})$ uniformly on this band for sufficiently large fixed $B$. Indeed §6 expressly permits an additional fixed polynomial-Wiener displacement factor: in each intersection of the entrance-marker proof the Wiener norm cost is multiplied by at most $\|\widehat P_{\rho,N}\|_1=1$, the projection preserves the selected coefficients, and the mask still vanishes at zero. The long-blank deletion is a signed union, not an estimate by adding absolute values over individual shifts. Therefore per clock the real restricted sum in (D1) is at least
\[
       \frac{\rho^2}{N}|\mathrm{Tr}\,U_N^m|^2 -1-O(N^{-3}).
\]
Multiply by $w_m/N\ge0$ and sum. Since $N^{-1}\sum_m w_m=8/3+O(N^{-1})$ by the Lipschitz Riemann sum, this proves (D2). The normalization is $1/N$ on the local mass and $1/N^2$ on the plateau.

## D4. Boundary of the available estimates

The uniform individual bound $|C_m(v)|\ll_\tau e^{-c_\tau m/\log(2N)}$ is insufficient under (D3)'s exponential cardinality. In §6 of the blank proof a clean projected block is obtained only after removing $\lceil\log_\lambda(100N)\rceil+O(1)$ dates at **each** end; the forced blank in D2 does not contain such a block. The [Planck-scale graph bound](physical_native_planck_graph_cancellation.md) instead uses the physical marked translated complement and a $1/N^2$ normalization. Even an analogous $O(1/\log N)$ estimate at that normalization for this bare test would give only $O(N/\log N)$ for (D1). The near-zero **upper** estimate here is open. The positive contribution in (D2) and the negative conditional compensation $8/3-8\gamma$ in the adjacent translated complement are on different tests and do not contradict each other.

## D5. A stronger obstruction to *weak* Sine₂: a power is necessary

For some fixed $\kappa>0$ depending only on the actual map, **weak convergence of the uniformly translated spectrum to the unit-intensity Sine₂ process** along any subsequence implies, along that subsequence, for every fixed $\rho>0$,
\[
                 E_{\rho,N}\ \gg_{\rho,\tau}\ N^\kappa .             \tag{D5}
\]
Neither uniform integrability of squared counts nor convergence of $V_N$ is assumed here. The converse is not asserted. In particular a subpower upper bound on the D1 signed test along some infinite subsequence would be enough to obstruct weak Sine₂. The claim is only a necessary growth condition, not such an upper bound. We prove it by concentrating many small bare characters on the conjugacy preimage of physical area. The exponent at the literal kick is extremely small; it is not intended as a practical numerical threshold.

### A bounded spectral probe, not the unbounded quadratic statistic

Write $e(t)=\exp(2\pi it)$, $\tau_N=\mathrm{Tr}/N$, $z_m=\tau_N(U_N^m)$ and choose $x_j\bmod N$ so the physical eigenvalues with multiplicities are $e(x_j/N)$. Let
\[
  \phi(t)=\int_{\mathbb R}\sqrt{w(s)}\,e(st)\,ds
         =e(3t/2)\operatorname{sinc}^2(t/4),\qquad \|\phi\|_1=4 .
\]
Define a periodic signal and its mean absolute value on the circle of length $N$ by
\[
  F_N(t)=\sum_{j=1}^N\sum_{r\in\mathbb Z}\phi(t+x_j+rN)
        =\sum_{m\in I_N}\sqrt{w_m}\,z_m e(mt/N),\qquad
  A_N'=\frac1N\int_0^N |F_N(t)|\,dt .
\]
Indeed the periodization converges uniformly for each fixed $N$ and has Fourier coefficients $\sqrt{w_m}/N$ before summing over $j$. Put $s(t)=\overline{F_N(t)}/|F_N(t)|$ when $F_N(t)\ne0$, zero otherwise, and set
\[
  \alpha_m=\sqrt{w_m}\,\frac1N\int_0^N s(t)e(mt/N)\,dt,\qquad
  B_N=\sum_{m\in I_N}\alpha_m U_N^m .
\]
The plus sign gives the coefficient of $s$ at **minus** $m$. Then
\[
 \sum_{w_m>0}|\alpha_m|^2/w_m\le1,\qquad
 \tau_N(B_N)=A_N',\qquad \|B_N\|_{\rm op}\le4.                       \tag{D6}
\]
The first is Bessel’s inequality; the second follows by multiplication with $F_N$. At $e(x/N)$ the polynomial has value $\int_0^N s(t)\sum_r\phi(t+x+rN)\,dt$, giving the last bound. This avoids evaluating an unbounded field at its own eigenphase labels.

Weak Sine₂ convergence implies $\liminf A_N'>0$. For $t$ uniform, the points $t+x_j+rN$ form the uniformly translated periodic process of intensity one. The expected absolute truncation error for the statistic with test $\phi$ is bounded by the $L^1$ tail, uniformly in $N$ and for the limit. Use continuous compact cutoffs, then the bounded continuous function $\min(1,|\cdot|)$ and remove the cutoffs. The limiting random variable $\sum_{x\in\Xi_{\rm sine}}\phi(x)$ is not almost surely zero: its mean is $\widehat\phi(0)=0$ and its complex variance is
\[
 \int |\widehat\phi(s)|^2\min(1,|s|)\,ds=\int w=8/3 .
\]
This follows directly from intensity one and two-point density $1-\operatorname{sinc}^2(x-y)$ by Plancherel, since $\widehat{\operatorname{sinc}^2}=(1-|s|)_+$. All integrals converge by $\phi\in L^1\cap L^2$. In particular the expectation of the bounded truncation in the limit is strictly positive. The remainder of the proof needs only $\liminf A_N'>0$.

## D6. Low bare modes measured on the true unmarked clock

For the [exact interaction quantization](physical_native_midpoint_wiener.md) use $D_{N,b}=C_N(e(b\cdot x))=\Omega_b B_{N,Jb}$, with the seam phase of [J8](physical_native_midpoint_holonomy_complement.md) and $J(q,p)=(p,-q)$. These are unitary. Put $R_N=\lfloor N^{.001}\rfloor$ and $h_m=\lfloor m/2\rfloor$. For $\|b\|_\infty\le R_N$,
\[
 \frac1N\sum_{X\in G_m}\beta_m(X)e(b\cdot L^{h_m}X)
      =\tau_N(D_{N,b}U_N^m)+O(e^{-c m}).                           \tag{D7}
\]
Use a consistent global phase for $\beta_m$ here; a common phase per m cancels on squaring. This is (K3) with identity at the initial slot (the zero label is explicitly allowed), return length $m$ instead of $m+1$, and zero background. For clarity, (J2)–(J3) use the character $e(\ell\cdot JL^{h_m}X)$ with $\ell=Jb$, hence $-J\ell=b$. The periodic gauge (J16)–(J17) differs from its two-sided profile by $O((1+|b|)^2\lambda^{-\min(h_m,m-h_m)})$ in normalized trace, by the summable tail and seam phase estimates of K2. This computation needs only the return length, not the adjacent-band mark or deletion. Only the squared modulus of (D7) will be used. By §4 of the blank proof $C_m(Lv)=C_m(v)$ exactly, since return matrices at consecutive compatible fibres are unitarily conjugate. Thus
\[
 \left|\sum_X\beta_m(X)e(b\cdot L^{h_m}X)\right|^2
   =\sum_v C_m(v)e(b\cdot L^{h_m}v)
   =\sum_v C_m(v)e(b\cdot v).
\]
In particular no choice of phases for individual cyclic rotations is required.

The expansion of D4 can equally be summed **over all torus frequencies** before coalescing, all terms being nonnegative. On the square $\|b\|_\infty\le R_N$ each torus coefficient is at least $\rho^2/(2N)$ eventually. There is no multiplicity assumption: the terms are kept with their own torus weights. In fact the square has no distinct aliases for large N: the dual period lattice $(L^m-I)^t\mathbb Z^2$ has minimum length $\gg\lambda^{m/2}$ by the balanced basis in §D2. Combining D3's deletion argument, D7 and D6 gives
\[
 \begin{split}
 E_{\rho,N}+8/3+o(1)
 &\ge \frac{\rho^2}{2}\sum_{\|b\|_\infty\le R_N}
           \sum_{m\in I_N}w_m|\tau_N(D_{N,b}U_N^m)|^2\\
 &\ge \frac{\rho^2}{2}\sum_{\|b\|_\infty\le R_N}
                       |\tau_N(D_{N,b}B_N)|^2.                    \tag{D8}
 \end{split}
\]
The polynomial number of modes and clocks costs exponentially little in the first line; the second is weighted Cauchy. Restricting to $b\ne0$ preserves both lower bounds.

## D7. An area bias and a rare trigonometric polynomial

Let $H$ conjugate $L$ to the physical $F=\Phi_g^{-\tau/(2\pi)} L$; write $\nu=(H^{-1})_*dz$ for the preimage of physical area. It is invariant and ergodic for $L$: the area-equilibrium identification and ergodicity for the inverse convention follow from [weighted periodic equidistribution, §§1,3,7](weighted_periodic_equidistribution.md). Crucially $\nu$ is not Haar. The [explicit four-mode calculation, §1](physical_affine_normalizer_partner_suppression_20261202.md) gives, for $b_*=e_1$,
\[
 d=\left|\int e(b_*\cdot x)\,d\nu(x)\right|>0.01\,\tau>0;
\]
the calculation uses the opposite Fourier sign, immaterial for the modulus. Equivalently the following independent check suffices with some fixed nonzero $b_*$.

Indeed if $H$ preserved area, the forward Bowen ball of length $n$ near any fixed point of $F$ at any sufficiently small fixed radius $r$ would have area between $c_r\lambda^{-n}$ and $C_r\lambda^{-n}$. Uniform continuity of $H,H^{-1}$ sandwiches it between the images of two linear Bowen balls. In the latter, small radius makes the difference lifts evolve linearly (the integer error is strictly less than one); stable and unstable coordinates have widths comparable to $r$ and $r\lambda^{-n}$ respectively. At the physical fixed point $0$, one has $\nabla g=0$, $g_{pp}=g_{qp}=0$, $g_{qq}=-156.848\pi^2$ by the literal formula. Thus for $t=\tau/(2\pi)>0$ the derivative is $\left(\begin{smallmatrix}1&0\\t g_{qq}&1\end{smallmatrix}\right)L$ with trace $6-4t g_{qq}>6$ and determinant one, giving an expanding multiplier $\lambda_0>\lambda$. In local coordinates straightening the two smooth invariant curves, the two components of $F$ are $u\,a(u,s),s\,b(u,s)$ with $a(0,0)=\lambda_0$, $b(0,0)=\lambda_0^{-1}$. On a small enough ball $a>\lambda_1>\lambda$, so every point remaining there for $n$ steps has $|u|\le C_r\lambda_1^{-n}$, contradicting the area lower bound. The Fourier uniqueness of Haar proves the required existence.

Choose $\zeta$ of modulus one so that $Y(x)=\operatorname{Re}(\zeta e(b_*\cdot x))$ has $\nu$-mean $d$. Let $n=\lfloor10^{-4}\log_\lambda N\rfloor$ and $S_n(x)=n^{-1}\sum_{j=0}^{n-1}Y(L^j x)$. Take a fixed Lipschitz cutoff $0\le f\le1$ zero on $(-\infty,d/2]$ and one on $[3d/4,\infty)$. By ergodicity $f(S_n)\to1$ in $L^2(\nu)$. In contrast, for normalized Haar $dx$,
\[
        \int |f(S_n)|^2\,dx\le \exp(-n d^2/8).
\]
To see this, the frequencies $(L^t)^j b_*$ have no nontrivial relation with coefficients in $\{-1,0,1\}$: project to the expanding axis (the contracting eigenline contains no nonzero integer point) and the largest power of $\lambda>2$ dominates the rest. Thus for $u>0$, convexity on $[-1,1]$ gives
\[
  \int e^{unS_n}\,dx\le \int\prod_{j<n}(\cosh u+\sinh u\,Y(L^j x))\,dx
      =(\cosh u)^n\le e^{nu^2/2}.
\]
Use $u=d/2$. Convolve $f(S_n)$ with the two-dimensional product of mean-one Fejér kernels of degree $R_N$ to obtain $g_N$. The Lipschitz bound $O_{d,b_*}(\lambda^n)$ and the first absolute moment $O(\log(2R_N)/R_N)$ of that kernel give sup error $o(1)$ (integrate the one-dimensional bound $C\min(R_N,1/(R_N t^2))$). Convolution is a Haar $L^2$ contraction. Hence
\[
 \operatorname{supp}\widehat g_N\subset[-R_N,R_N]^2,\qquad
 \|1-g_N\|_{L^2(\nu)}=o(1),\qquad
 \sum_b|\widehat g_N(b)|^2\le e^{-n d^2/8}.                        \tag{D9}
\]

## D8. Quantitative validity on this growing square

Here is a weaker but uniform version of [the symbol formula J4–J13](physical_native_midpoint_holonomy_symbol.md), needed because pointwise fixed-mode convergence alone is not sufficient. Use $\|\cdot\|_\tau^2=N^{-1}\mathrm{Tr}(\cdot^*\cdot)$ and the centered square Weyl projection $\mathrm{Op}_N^\square$ of J4. We claim
\[
 \sup_{\|b\|_\infty\le R_N}
 \left\|D_{N,b}-\mathrm{Op}_N^\square\big(e(b\cdot H^{-1}z)\big)
 \right\|_\tau\le C N^{-.009}.                                    \tag{D10}
\]
All the following powers leave slack except the ordinary tail, which has the displayed order. We supply the estimates rather than using the implicit $b$-dependent constant in J4.

Take $r=\lfloor .01\log_\lambda N\rfloor$. In J2–J3 and J6's product notation $\xi_j=\theta_j^\infty-b{\bf1}_{j=0}$, so $|\xi_j|\le C|b|\lambda^{-|j|}$. Removing $|j|>r$ costs $O(|b|\lambda^{-r})=O(N^{-.009})$ in operator norm by unitary telescoping and the Lipschitz bound for translated kicks, and the same sup cost on the ordinary product. The symbol factors, before the scalar $\Omega_b$, are
\[
 x_j(z)=(-1)^{b_1b_2{\bf1}_{j=0}}
       e\!\left({\bf1}_{j=0} b\cdot z+\xi_j\cdot[z-C^{-1}z]\right),
 \qquad y_j=x_j\circ F^j,\qquad C=\Phi_g^{-\tau/(2\pi)} .
\]
The full ordinary product is $(-1)^{b_1b_2}e(b\cdot H^{-1}z)$ by (J10); $\Omega_b$ cancels the sign and differs from that sign by $O(|b|^2/N)$. No assumption of smoothness of $H^{-1}$ is made.

For smooth symbols use the elementary operator estimates from J7–J8:
\[
 \|\mathrm{Op}_N(a)\|_{\rm op}\le C\|a\|_{C^2},\quad
 \|\mathrm{Op}_N(a)\mathrm{Op}_N(c)-\mathrm{Op}_N(ac)\|_{\rm op}
 \le CN^{-1}\|a\|_{C^3}\|c\|_{C^3}.
\]
These follow by summing Fourier coefficients and their first absolute moments respectively, via Cauchy in dimension two. The commutator remainder in J8 costs $CN^{-2}\|a\|_{C^5}$ in operator norm by summing the third moments; the generator has fixed support.

For completeness J9 on the growing ball has error $\le CN^{-1}(1+|\xi|)^6$. Indeed in its differential equation for $\exp(iNsG_\xi)\exp(-iNsG)$ the symbol $e(\xi\cdot[z-C_{-s}z])$ has $C^k$ norm $O_k((1+|\xi|)^k)$ through order five, uniformly for the fixed time interval. The fixed-support Taylor expansion of $N(g(\cdot+J\xi/N)-g)$ has remainder $O(|\xi|^2/N)$ in $C^3$, while its linear term costs $O(|\xi|)$ there. The two displayed operator bounds and the commutator estimate bound the equation residual by $CN^{-1}(1+|\xi|)^6$; integration uses unitary left-right evolution. Multiplication at $j=0$ by the extra raw Weyl gives initial operator error at most $CN^{-1}(1+|b|)^6$ by the product bound, leaving exactly $x_j$ as symbol.

For $|j|\le r$, all intermediate pullbacks up to $|j|$ iterates (also partial kicks) have $C^k$ norms $\le C_k(1+|b|)^k\Lambda^{kr}\le C_k N^{.012 k}$ for $1\le k\le5$, by J11 with $\Lambda=\lambda^{1.001}$ and the chain rule. Duhamel using the commutator bound for each step and exact bare covariance therefore gives
\[
 \|Y_j-\mathrm{Op}_N(y_j)\|_{\rm op}
       \le C N^{-1}(1+|b|)^6+C r N^{-2+.060}\le C N^{-.99},
\]
where $Y_j$ are the actual unitary factors of J6. A product $a$ of any subset of the retained ordinary factors has $\|a\|_{C^k}\le C_k(1+r)^k N^{.012k}$ by the product rule, since undifferentiated factors have modulus one. Build the product by adjoining $Y_j$ on the left. The preceding error is multiplied by a unitary, and the two new errors are bounded by $C N^{-.99}\|a\|_{C^2}$ and $CN^{-1}\|a\|_{C^3}\|y_j\|_{C^3}$. Even after $O(\log N)$ steps the total is $O(N^{-.9})$. Passing to the square projection of this smooth product costs at most $CN^{-2}\|a\|_{H^2}$ in normalized HS norm by J6. Restore the ordinary tail **after** this projection, using its $L^2$-to-normalized-HS contraction. This proves D10.

## D9. Lower bound from a single bounded probe

By D9 the Fourier $\ell^1$ norm of $g_N$ is $O(R_N)$ by Cauchy. Consequently D10 and the same square contraction give
\[
 \left\|\sum_b\widehat g_N(b)D_{N,b}-I\right\|_\tau
   \le C R_N N^{-.009}+\|g_N-1\|_{L^2(\nu)}=o(1).
\]
Thus by D6,
\[
 A_N'-o(1)\le
 \left|\sum_b\widehat g_N(b)\tau_N(D_{N,b}B_N)\right|
 \le e^{-n d^2/16}
       \left(\sum_{\|b\|_\infty\le R_N}
                  |\tau_N(D_{N,b}B_N)|^2\right)^{1/2}.
\]
In fact one may first remove an entire growing low-frequency square from the pairing. Set $\kappa=10^{-4}d^2/(8\log\lambda)$, so $0<\kappa/4<.001$ since $d\le1$. By (D9) and $|\tau_N(D_{N,b}B_N)|\le4$ the contribution with $\|b\|_\infty\le N^{\kappa/4}$ is at most
\[
 4(2\lfloor N^{\kappa/4}\rfloor+1)e^{-nd^2/16}
       =O(N^{-\kappa/4}).
\]
Applying Cauchy to the remaining pairing shows that the power amplification already comes from the annulus $N^{\kappa/4}<\|b\|_\infty\le R_N$. Keep the torus zero mode separately in (D4) with weight $\rho^2/N$, and retain just that annulus in (D8). These terms are disjoint, and $e^{nd^2/8}\ge e^{-d^2/8} N^\kappa$ by the floor in $n$. We obtain
\[
 E_{\rho,N}+8/3+o(1)\ge \rho^2 V_N+\frac{\rho^2}{2} e^{-d^2/8} N^\kappa\,(A_N'-o(1))_+^2, \tag{D11}
\]
with errors independent of the spectral probe except through the fixed bounds in (D6). Under weak Sine₂ convergence the bounded truncation in §D5 supplies $\liminf A_N'>0$, proving (D5).
All uses of $m$ in this argument are at the original unmarked clock, and the time sum has exactly the canonical weights. In particular the result is not an exponent for $V_N$ itself; the signed statistic (D1) can be much larger than the unmarked plateau. Nor is the weak convergence assumption used to discard any exceptional spectral clusters in an unbounded quadratic observable.

## D10. If the signed power fails, every local limit has a Fourier gap

Suppose $E_{\rho,N}=o(N^\kappa)$ along a subsequence for one fixed $\rho>0$. Then $A_N'\to0$ by D11. For every weak point-process limit $\Xi$ along that subsequence, $\Xi(\phi)=0$ almost surely by the same bounded truncation argument as in D5. Indeed the limit intensity is dominated by Lebesgue even if some mass escapes: for nonnegative compactly supported continuous tests apply weak convergence to the integral clipped at a fixed height, then monotone convergence. Thus the same $L^1$ tails apply in the limit.

More generally take any $f\in C_c^\infty((5/4,7/4))$ and write $\phi_f(t)=\int f(s)e(st)\,ds$. In the probe and its definition of $F_N$ replace $\sqrt{w_m}$ by $f(m/N)$. The operator bound becomes $\|\phi_f\|_1$, and $\sum_{w_m>0}|\alpha_m|^2/w_m\le \sup|f/\sqrt w|^2<\infty$. Thus D11 still applies to the corresponding mean absolute value with a positive constant depending on each nonzero fixed $f$, the same exponent, and $o_f(1)$ errors. Hence $\Xi(\phi_f)=0$ almost surely. These conditions hold simultaneously by taking a countable dense family on a countable compact exhaustion of the open interval. Indeed $\Xi$ is a tempered measure almost surely, since $\mathbb E\int (1+x^2)^{-1}\,d\Xi(x)\le\pi$, so its pairing with Schwartz functions is continuous. Reflection follows by complex conjugation. In distributional notation,
\[
 \widehat\Xi=0\quad\text{on}\quad
       (5/4,7/4)\cup(-7/4,-5/4)\quad\text{almost surely}.
\]
This is a necessary consequence of the **conditional** estimate $E_{\rho,N}=o(N^\kappa)$, not a proof that the actual map has such a gap or that the limit is a lattice.

### Finite control for D6 and the weighted Cauchy interface

The [finite controls](../../evidence/research/20261214_unmarked_deck/README.md) include a literal probe that uses mpmath at 130 decimal digits and the literal midpoint matrices for $N=5,7,9,11,13$. It checks a discrete analogue of D6 on $4N$ equally spaced translated origins, Bessel on the distinct clock residues, and weighted Cauchy on every matrix entry (445 in total). The trace and sampled Parseval errors were below $4.51\cdot10^{-131}$, the opposite Fourier sign had discrepancy exceeding $0.27$ in every case, and the computed probe norms were below $3.46$. Runs in ordinary and $-OO$ modes agreed. This is a numerical check, not an interval certificate or evidence for the asymptotic estimate; the continuous formula, Fourier gap implication and operator approximation are analytic.
