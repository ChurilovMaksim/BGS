# Deterministic common-origin CMV: signed small-block quadrature, area, and a complete beta-two terminal floor closure

**Scope.** This is an exact deterministic relative-Prüfer block mechanism, plus a sufficient finite-depth martingale test for the full weak Sine₂ point-process law. Its terminal closure does **not** require control of the last $o(N)$ CMV coefficients, a random terminal condition, any auxiliary eigenphase ensemble, count-square uniform integrability, or convergence of discriminant energy. It applies to the actual simple odd-dimensional native spectrum (in particular the $41^n$ tower) once a cyclic vector has been selected and frozen. The required small-coefficient, radial-profile, tightness and marked block conditions for the actual native map remain unproved. The finite expansion, partial Hardy cancellation, and terminal removal below are deterministic theorems; no independent Verblunsky phases are assumed.

## 1. Fixed spectrum, exact relative lift, and its conservation law

Take any $N\ge2$ distinct eigenvalues on the unit circle, with arbitrary positive spectral weights summing to one. The measure can, for example, be the actual spectral measure at one frozen cyclic vector of a deterministic unitary. Let $\Phi_j,\Phi_j^*$ be its monic OPUC and reversal, and write $\alpha_j=-\overline{\Phi_{j+1}(0)}$, so $|\alpha_j|<1$ for $0\le j<N-1$, and $|\alpha_{N-1}|=1$. With the Szegő recursion $\Phi_{j+1}=z\Phi_j-\bar\alpha_j\Phi_j^*$, put
\[
 B_j(z)=z\Phi_j(z)/\Phi_j^*(z),\quad
 B_{j+1}(z)=z\frac{B_j(z)-\bar\alpha_j}{1-\alpha_j B_j(z)}.
\tag{1}
\]
For $j\le N-1$ the function $B_j$ is a finite Blaschke product of degree $j+1$ with $B_j(0)=0$. This follows by induction from (1), since the disk automorphism preserves the winding number and multiplication by $z$ adds one. Its boundary argument has a strictly increasing continuous lift $\gamma_j$ with $\gamma_j(\theta+2\pi)=\gamma_j(\theta)+2\pi(j+1)$. For one uniform $\theta\in[0,2\pi)$ and a fixed angular-scale parameter $x\ge0$, define
\[
 \psi_j(x)=\gamma_j(\theta+x/N)-\gamma_j(\theta),\quad
 A_j=\alpha_j B_j(e^{i\theta}).
\tag{2}
\]
The same angle is used for every $j$ and every $x$. All expectations below are over this one origin. The exact mean is
\[
 E_\theta\psi_j(x)=(j+1)x/N.
\tag{3}
\]
Indeed integrate the periodic derivative of $\gamma_j$ over the angular displacement $x/N$; its integral over one period is the degree times $2\pi$.

The boundary recursion gives, with the analytic logarithm vanishing at zero,
\[
 \psi_{j+1}(x)=x/N+T_{A_j}(\psi_j(x)),\quad
 T_A(v)=v-2\operatorname{Im}[\log(1-Ae^{iv})-\log(1-A)].
\tag{4}
\]
Here $T_A$ is an increasing real lift of a disk automorphism normalized at zero: $T_A(0)=0, T_A(v+2\pi)=T_A(v)+2\pi$, and $T_A'(v)=(1-|A|^2)/|1-Ae^{iv}|^2>0$. Thus for $x\ge0$,
\[
 M_j(x)=\lfloor\psi_j(x)/(2\pi)\rfloor\quad\text{is nonnegative and nondecreasing in }j.
\tag{5}
\]
These identities have no small-coefficient assumption. Also each $B_j(e^{i\theta})$ has Haar marginal exactly: for every positive integer $m$, the Hardy mean of $B_j^m$ equals $B_j(0)^m=0$, and conjugation handles negative Fourier powers. Joint independence is not asserted.

## 2. Small deterministic blocks including the oriented quadratic area

For one block $b\le j<b+L\le N-1$, put $a=\max_{b\le j<b+L}|\alpha_j|\le1/2$, and assume $La\le1$. Define
\[
 F(v,A)=2\operatorname{Im}[(e^{iv}-1)A],\qquad
 G(v,A)=\operatorname{Im}[(e^{2iv}-1)A^2].
\]
Expansion of (4), with the convergent logarithm series, gives
\[
 \psi_{j+1}-\psi_j=x/N+F(\psi_j,A_j)+G(\psi_j,A_j)+O(|\alpha_j|^3).
\tag{6}
\]
All constants are uniform in the angle, relative lift and coefficients. Let $v=\psi_b(x)$. There is the exact second-order expansion
\[
 \begin{split}
 \psi_{b+L}(x)-v={}&Lx/N+\sum_j F(v,A_j)+\sum_jG(v,A_j)\\
 &+\sum_{b\le h<j<b+L}F_v(v,A_j)F(v,A_h)+R_b(x),\\
 |R_b(x)|\le{}& C_x\{(La)^3+(La)(L/N)\}.
 \end{split}
\tag{7}
\]
Here $F_v=2\operatorname{Re}(e^{iv}A)$. To audit the remainder, write $d_j=\psi_j-v$ and $d=Lx/N$, $q=La$. From (6), $|d_j|\le d+Cq$. Subtraction of the frozen first-order increments yields
$|d_j-\sum_{b\le h<j}F(v,A_h)|\le d+Cq(d+q)+CL a^2$.
All first and second derivatives of $F$ have bound $C|A|$; $G$ and its first derivative have bound $C|A|^2$. Taylor expanding the $F$'s and replacing their linear displacement by the frozen first-order sum costs at most
$C[q(d+q)^2+q(d+q(d+q)+La^2)]$.
Replacing $G(\psi_j,A_j)$ by $G(v,A_j)$ costs $CLa^2(d+q)$; the logarithm remainder costs $CLa^3$. Since $d\le x, q\le1, L\ge1$, these are bounded by $C_x(q^3+qd)$, proving (7), also when $a=0$. No expected cancellation is used for this bound.

Only four block quantities are needed:
\[
 Z_b=\sum_j A_j,\quad W_b=\sum_j A_j^2,\quad Q_b=\sum_j |\alpha_j|^2,\quad I_b=\operatorname{Im}\sum_{h<j}A_j\overline{A_h}.
\tag{8}
\]
Here $Z_b,W_b$ are complex, $I_b,Q_b$ real, and $Q_b$ deterministic. Set
\[
 D_b=(Z_b^2-W_b)/2,\quad E_b=(|Z_b|^2-Q_b)/2+iI_b.
\]
The quadratic part of (7) is exactly
\[
 H_b(v)=\operatorname{Im}[(e^{2iv}-1)W_b]
 +2\operatorname{Im}[e^{iv}(e^{iv}-1)D_b+e^{-iv}(e^{iv}-1)\bar E_b].
\tag{9}
\]
Indeed $D_b=\sum_{h<j} A_j A_h$, $E_b=\sum_{h<j}A_j\bar A_h$, and $4\operatorname{Re}X\operatorname{Im}Y=2\operatorname{Im}(XY+\bar X Y)$. Thus 
$\psi_{b+L}=v+Lx/N+F(v,Z_b)+H_b(v)+R_b(x)$.
In particular one cannot discard the signed area $I_b$ merely from a quadratic energy bound on $Z_b$.

Fix $c<1$ and $0<\varepsilon<1/4$. Partition indices $0,\ldots,\lfloor cN\rfloor-1$ consecutively into blocks of length $L=\lfloor N^\varepsilon\rfloor$ with a possible shorter last block. Suppose
\[
 a_N(c):=\max_{0\le j<\lfloor cN\rfloor}|\alpha_j|\le N^{-1/2+o(1)}.
\tag{10}
\]
Summing (7) gives a **deterministic uniform absolute error**
\[
 \sum_b |R_b(x)|\le C_x [N L^2 a_N^3+L a_N]=o(1).
\tag{11}
\]
This condition is not established for the literal native coefficients. The statement only uses finite-depth intervals $c<1$, never requires (10) as $c\uparrow1$ with $N$.

## 3. Exact current-state Hardy marks and unconditional block statistics

From (1), on the circle, $B_{j+1}(z)=z B_j(z)+O(|\alpha_j|)$, uniformly, with an absolute constant when $|\alpha_j|\le1/2$. Consequently in a block,
\[
 B_{b+r}(z)=z^r B_b(z)+O(ra),\qquad
 A_{b+r}=\alpha_{b+r} z^r B_b(z)+O(ra^2).
\tag{12}
\]
For $h<j$ in the block this gives $|E B_j\overline B_h|\le C(j-h)a$, since the unperturbed integral of $z^{j-h}$ vanishes. The one-term analyticity gives $EZ_b=EW_b=0$ exactly. Thus
\[
 |E|Z_b|^2-Q_b|+|EI_b|\le C a^3L^3.
\tag{13}
\]
Also $EZ_b^2=0$ exactly because each $A_j(z)=\alpha_j B_j(z)$ is analytic and vanishes at zero.

A genuinely **marked** partial cancellation follows, for any fixed $d$ angular endpoints $x_1,\ldots,x_d\ge0$. Write $v_{b,i}=\psi_b(x_i)$, and let $m_i$ be nonnegative integers of total $\sum_i m_i\le2$. Set
\[
 K_b=\exp(i\sum_i m_i v_{b,i}),\quad P_b(z)=\sum_{r=0}^{L-1}\alpha_{b+r}z^r,\quad P_b^{(2)}(z)=\sum_{r=0}^{L-1}\alpha_{b+r}^2z^{2r}.
\]
Equation (12) gives uniform $Z_b^2=B_b^2P_b^2+O(a^3L^3)$ and $W_b=B_b^2P_b^{(2)}+O(a^3L^2)$; for the former use $ |Z_b|+|B_bP_b|\le 2La$. On the circle the product
\[
 K_b B_b(z)^2=B_b(z)^{2-\sum_i m_i}\prod_i B_b(e^{ix_i/N}z)^{m_i}
\]
is an analytic inner function vanishing at zero. Multiplying by the analytic polynomials does not change its vanishing constant coefficient. Hence
\[
 |E(K_b Z_b^2)|+|E(K_b W_b)|\le C a^3L^3.
\tag{14}
\]
Conjugation proves the corresponding negative-character tests with conjugate drivers. Under (10) all these errors are summable to $o(1)$ by (11), including over any subinterval of blocks and for deterministic bounded weights. This includes mixed current-state marks $e^{i(v_{b,1}+v_{b,2})}$. It does not prove arbitrary current marks, past path marks, or the real bracket/area marked conditions. In particular unmarked Haar marginals do not justify pretending the $A_j$'s are independent.

## 4. A sufficient signed native block martingale test at every fixed depth

Here are concrete hypotheses on the chosen deterministic CMV arrays, over the one common angle. These are sufficient, not asserted necessary. Use the fixed mesh above, and $V_N(u)=(\psi_b(x_1),\ldots,\psi_b(x_d))$ at the left endpoint $u=b/N$, defining a continuous piecewise-linear interpolation between the actual block endpoint values. If a final subinterval of length $<1/N$ is needed, extend constantly to $c$. Intermediate steps inside a block have uniform displacement at most $C_{\mathbf x}(L/N+La_N)=o(1)$.

For every fixed $c<1$ and every fixed finite list $x_1,\ldots,x_d>0$, suppose:

**A.** The smallness (10) holds. The deterministic positive clock profile satisfies, uniformly for $0\le u\le c$,
\[
 \sum_{0\le j<\lfloor uN\rfloor}|\alpha_j|^2\longrightarrow -\log(1-u).
\tag{15}
\]

**B.** The laws of $V_N$ are tight in $C([0,c],\mathbb R^d)$. Compact containment is automatic here: by (5), $\sup_{j\le N-1}\psi_j(x)\le\psi_{N-1}(x)+2\pi$, with mean bounded by (3). Thus only the usual vanishing modulus-of-continuity probabilities, directly testable on the block grid, remain to be shown.

**C.** For all fixed $0\le s<t\le c$, finite lists $s_1,\ldots,s_p\le s$, bounded continuous functions $h$ of those past states, and bounded continuous real functions $g(u,v)$ on $[0,c]\times\mathbb R^d$, require the following eight real signed sums to vanish:
\[
 \sum_{b:\,[b/N,(b+L_b)/N]\subset [s,t]}
 E_\theta\left[h(V_N(s_1),\ldots,V_N(s_p))\,g(b/N,V_N(b/N))\,\xi_b\right]\longrightarrow0,
\tag{16}
\]
where $L_b\le L$ is the true block length and independently $\xi_b$ runs through
$\operatorname{Re}Z_b,\operatorname{Im}Z_b,\operatorname{Re}Z_b^2,\operatorname{Im}Z_b^2, |Z_b|^2-Q_b,\operatorname{Re}W_b,\operatorname{Im}W_b,I_b$.
There are eight real tests in this displayed list (the first-order pair, two complex squares, real bracket and oriented area). The sum tests do not require conditional expectations on the full exact coefficient filtration, which can determine the complete deterministic spectrum. The finite signed sums include precisely the residue terms in (9); no pointwise block-wise independent phase hypothesis is imposed. Restriction to bounded continuous cylinder tests is essential to the formulation.

Then $V_N$ converges in law in $C([0,c],\mathbb R^d)$ to the solution of the coupled stochastic equation with one shared pair of independent standard real Brownian motions:
\[
 dV_i=x_i\,du+\frac{\sqrt2}{\sqrt{1-u}}
 \{\sin V_i\,dB_1+(\cos V_i-1)\,dB_2\},\qquad V_i(0)=0.
\tag{17}
\]
For completeness the martingale-problem proof is as follows. Let $f\in C_c^\infty(\mathbb R^d)$ and write vector versions of $F(v,Z_b)$ and $H_b(v)$ coordinatewise. The true block update (7)-(9) and Taylor's formula give
\[
 \begin{split}
 \Delta_b f={}&\nabla f(v_b)\cdot(\mathbf x L_b/N+F(v_b,Z_b)+H_b(v_b))\\
 &+\tfrac12 D^2f(v_b)[F(v_b,Z_b),F(v_b,Z_b)]+r_b,
 \quad\sum_b|r_b|=o(1).
 \end{split}
\tag{18}
\]
Indeed $|F|\le C_d La_N, |H_b|\le C_d (La_N)^2$; cross terms between the latter and the leading linear part, and all cubic Taylor remainders, are $O_{f,\mathbf x}((La_N)^3+(La_N)L/N+(L/N)^2)$ per block. The last term sums to $O(L/N)$, the others to (11). The finite endpoint partial blocks contribute $o(1)$ by the true deterministic displacement bound. For $Z=X+iY$, $F_i=2\sin v_i X+2(\cos v_i-1)Y$. The three real drivers $\operatorname{Re}Z^2,\operatorname{Im}Z^2,|Z|^2-Q$ remove all deviations from the deterministic quadratic rule $X^2=Y^2=Q/2, XY=0$ inside the marked sum (18). The linear part and $H_b$ vanish under (16), since (9) is a linear combination of the marked drivers $W_b,Z_b^2,|Z_b|^2-Q_b,I_b$ with bounded smooth coefficients of $v_b$. Therefore the remaining expectation is the Riemann-Stieltjes sum for the generator with drift $\mathbf x$ and covariance
\[
 a_{ij}(u,v)=\frac{2}{1-u}[\sin v_i\sin v_j+(\cos v_i-1)(\cos v_j-1)].
\tag{19}
\]
Concretely, the cumulative mass profile (15) converges uniformly to $\int_0^u (1-r)^{-1}dr$, and tight continuous paths with convergent law imply convergence of the bounded continuous functional integrating the smooth Hessian coefficients against this deterministic positive measure. To check this one may approximate by Riemann sums on a fixed coarse mesh, controlling the uniform modulus of the bounded integrand on the high-probability path-compact set; the total mass of the deterministic measure is bounded. The drift ordinary Riemann sum is similar. Thus every path-law subsequential limit from B satisfies the martingale problem for (19), testing against the bounded continuous finite-past cylinder functions in (16); a monotone class argument gives the usual past sigma algebra. The initial value tends to zero $(\psi_0=x/N)$. The diffusion representation in (17) has bounded, globally Lipschitz spatial coefficients on each $u\le c<1$, continuous in time there. One can see uniqueness of the martingale problem directly: localizing the coordinate and coordinate-product tests gives a continuous vector martingale $M=V-\mathbf x u$ with quadratic variation $a=\sigma\sigma^{\mathsf T}$ where $\sigma$ is the displayed $d\times2$ coefficient. On an extension with an independent two-dimensional Brownian motion $\widehat B$, define a two-dimensional martingale by $dB=\sigma^+dM+(I-\sigma^+\sigma)d\widehat B$, where $\sigma^+$ is the measurable Moore–Penrose pseudoinverse. Both integrals exist since their quadratic variation rates are the orthogonal projections $\sigma^+\sigma$ and $I-\sigma^+\sigma$. Thus $[B]_u=uI$ and the usual Lévy Brownian characterization applies; also $M=\int\sigma\,dB$ since their difference has zero quadratic variation. Globally Lipschitz Picard iteration of this Itô equation gives the solution as a functional of $B$ and uniqueness (by the Itô isometry and Gronwall). This identifies the law of every martingale solution and proves joint functional convergence. No growing-dimensional state vector is required.

On writing $u=1-e^{-q}$, (17) becomes
\[
 dV_i=x_i e^{-q}dq+\sqrt2\{\sin V_i\,d\widetilde B_1+(\cos V_i-1)\,d\widetilde B_2\}.
\tag{20}
\]
Swapping the Brownian coordinate labels and using twice this time identifies it with the beta-two coupled stochastic sine equation. Its endpoint count and terminal-side property are classical; the next step is a deterministic transfer to the true terminal coefficients not covered by (10)-(16).

## 5. Terminal closure from the exact floor and conservation of degree

Let $C_N(x)$ be the actual number of eigenangles in the oriented interval $(\theta,\theta+x/N]$, periodically interpreted. The actual characteristic polynomial satisfies $\Phi_N=z\Phi_{N-1}-\bar\alpha_{N-1}\Phi_{N-1}^*$; thus its roots are exactly the crossings of the **fixed actual** phase $B_{N-1}=\bar\alpha_{N-1}$. For each $k<N$, by (3),(5),
\[
 0\le Y_N(x)-M_k(x),\quad Y_N(x)=\psi_{N-1}(x)/(2\pi),\quad
 E[Y_N(x)-M_k(x)]=x/(2\pi)-E M_k(x).
\tag{21}
\]
If the nonnegative difference is at most $\eta\in(0,1)$, the count $C_N(x)$ equals $M_k(x)$, except possibly when the initial phase $B_{N-1}(e^{i\theta})$ is within the oriented arc of length $2\pi\eta$ preceding the terminal level. This exceptional starting arc has probability exactly $\eta$ by the exact Haar marginal, with no independence from the relative lift needed. Hence the quantitative finite estimate
\[
 \boxed{\Pr\{C_N(x)\ne M_k(x)\}\le \eta+\frac{x/(2\pi)-E M_k(x)}{\eta}.}
\tag{22}
\]
The endpoint events have zero origin measure. This finite estimate holds for every simple spectrum, all cyclic weights, and every $k<N$. It involves no last-coefficient estimates or random terminal phase.

External reference: B. Valkó and B. Virág, *Continuum limits of random matrices and the Brownian carousel*, Inventiones Mathematicae **177** (2009), 463–508, [DOI 10.1007/s00222-009-0180-z](https://doi.org/10.1007/s00222-009-0180-z), [arXiv:0712.2000v4 PDF](https://arxiv.org/pdf/0712.2000v4), Theorem 1 (printed p.3, PDF index 2) for the Sine-beta carousel identification; Eq. (2) and Proposition 4 (printed p.5, index 4) for the coupled sine equation and count; Proposition 9(iii),(iv),(vii) (printed p.8, index 7; proof p.9) for monotone floor, lattice limit and its exact expected value; Theorem 7 (printed p.6, index 5; proof §2.4 pp.12–13) for eventual approach from above at $\beta\le2$. These locations were checked directly in the primary PDF. The paper's sine process has angular density $1/(2\pi)$, so dividing its coordinates by $2\pi$ gives unit-density sine. At beta two it is the standard determinantal sine process. Coordinate process identification is joint because the same complex Brownian motion drives all angular parameters in their Eq. (2) and defining counting function. We claim no novelty for their beta-two endpoint-side theorem.

Take any fixed finite vector $x_i>0$. Equation (20) is their beta-two equation after time doubling. By the cited results, its floor at deterministic depth $T\to\infty$ converges almost surely to the carousel counting function at $x_i$; by the monotone floor and mean identity,
\[
 \lim_{T\to\infty} E\lfloor V_i(1-e^{-T})/(2\pi)\rfloor=x_i/(2\pi).
\tag{23}
\]
For clean finite-depth passage choose $T$'s outside the null set of deterministic times at which any of these finitely many diffusion coordinates has a lattice atom. Such a choice can be justified without a density theorem: once a positive-parameter coordinate hits $2\pi n$, its displacement $y$ from that lattice value satisfies a linear multiplicative-noise equation with strictly positive deterministic forcing. Indeed in (20) its two noise coefficients vanish at zero and are $y$ times bounded continuous functions of $y$ (use their removable limits at zero). The stochastic integrating-factor formula after the hitting time gives $y>0$ at every later finite time. Thus each lattice value is hit at most once; there are at most countably many lattice times on each continuous sample path. Tonelli and a finite union give the asserted null set of deterministic times. The monotone floor and eventual approach from above are also exactly the cited Proposition 9 and Theorem 7.

For a fixed such $T$, take a block endpoint $k_N/N\to1-e^{-T}$. Section 4 gives joint convergence of $\psi_{k_N}(x_i)$ and hence of $M_{k_N}(x_i)$. By bounded truncation and the portmanteau theorem (nonnegative counts),
\[
 \liminf_N E M_{k_N}(x_i)\ge E\lfloor V_i(1-e^{-T})/(2\pi)\rfloor.
\]
Use (22) and a finite union bound to compare the true count vector with the finite-depth floor vector, then let $T\to\infty$ in (23), and finally $\eta\downarrow0$. This proves the joint limit of all finite positive-endpoint anchored counts of the original spectrum to the beta-two carousel count, with (angular) intervals $x_i/(2\pi)$ in unfolded units. Arbitrary finitely many bounded intervals follow by stationarity (shift the leftmost endpoint to zero and take differences of anchored counts). Exact unit intensity gives tightness in the space of locally finite counting measures; the limiting Sine₂ has no atoms at deterministic endpoints, so convergence of these finite interval vectors identifies the whole weak point-process law. In particular all bounded local Laplace functionals converge. No claim follows here about unbounded pair statistics or their uniform integrability.

## 6. Native interpretation and exact remaining work

For the BGS fixed matrix $U_N=e^{iN10^{-80}A_N}M_N$, take a simple-spectrum dimension and one cyclic spectral measure. A Gaussian vector may be used solely to select a suitable cyclic vector and then frozen; (1)-(23) are deterministic for the selected vector, and use only the common origin for probabilistic tests. One can instead use a true cyclic coordinate seed where the existing exact native result applies. The frozen weights do not alter the eigenphase law. The unresolved tests are (10), (15), the path modulus in B, and the general marked sums (16). Equations (13)-(14) establish unmarked and a restricted class of current-state analytic marked cancellations **if** the coefficient cap (10) holds, not the cap itself. The argument removes all estimates at indices $j/N\to1$, including all last $o(N)$ coefficients, where a full exact-filtration refreshment is particularly implausible. It retains explicit signed block areas at every fixed positive fraction of the full CMV depth. Neither the known early fixed-prefix Gaussian law with an auxiliary random vector nor short native trace bounds prove these finite-depth conditions. No BGS microscopic convergence or canonical pair value is asserted unconditionally.

### Repeated eigenvalues and the dimension scale

The same sufficient route applies to any $N$-label sequence for which the number $d_N$ of distinct eigenangles satisfies $N-d_N=o(N)$. First keep one label at each distinct angle, and apply the deterministic CMV result with degree and unfolding $d_N$, using arbitrary positive weights on that reduced spectrum. To transfer back, use the same common uniform origin, and first unfold both spectra by $N$. For any compactly supported integrable nonnegative test $f$, the expected total contribution of the deleted labels is exactly
\[
 E_\theta\sum_{\text{deleted }j,\ell} f\big(N(\theta_{j,N}-\theta/(2\pi)+\ell)\big)
     =\frac{N-d_N}{N}\int_{\mathbb R} f.
\]
Here \(\theta_{j,N}\) denotes the eigenphase in turns. This is simply the circle periodization integral, with no gap assumption. It gives the same common-origin bounded Laplace transfer by \(|e^{-a}-e^{-b}|\le |a-b|\) for \(a,b\ge0\). For the retained labels the $N$-unfolded points are precisely the $d_N$-unfolded points multiplied by $N/d_N\to1$; continuous compact tests transfer, for example by the exact intensity-one first-moment bound and \(L^1(\mathbb R)\)-continuity of dilation of the test. Thus density-one distinct support together with the stated reduced-degree tests suffices. Density-one simplicity for the full native odd sequence is **not** asserted by this corollary; the known simple tower is already covered without deletion.
