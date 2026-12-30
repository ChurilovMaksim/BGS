# A positive single-radius Blaschke Fourier criterion for the entire weak microscopic law, and the full auxiliary Schur shape

**Model.** Let $U_N$ be the original literal odd-dimensional family of FM-001, at $\tau=10^{-80}$, with eigenvalues $u_j=e(\theta_j)$, $e(t)=e^{2\pi it}$, and $p_m=\operatorname{Tr}U_N^m$. In fact all finite identities and implications here hold for arbitrary finite unitary spectra, including multiplicities. Only the single uniform common origin $X$ is randomized in the microscopic process $\Xi_N=\sum_{j,\ell}\delta_{N(\theta_j-X+\ell)}$. Fix **one** arbitrary number $a>0$, set $r=e^{-a/N}$, and let
\[
 D_r(z)=\det(I-rzU_N),\qquad B_N(z)=D_r^*(z)/D_r(z)=\prod_{j=1}^N\frac{z-r\overline u_j}{1-ru_j z},\qquad D_r^*(z)=z^N\overline{D_r(1/\overline z)}.       \tag{1}
\]
This is the actual finite Blaschke product of degree $N$. Choose a continuous real phase lift $\phi_N$ on the real line with $B_N(e(x))=e(\phi_N(x))$, $\phi_N(x+1)=\phi_N(x)+N$. For any finite vector of real shifts $s=(s_1,\ldots,s_b)$ and signed probe weights $\gamma=(\gamma_1,\ldots,\gamma_b)$, choose $\gamma_{j,N}\in N^{-1}\mathbb Z$ with $\gamma_{j,N}\to\gamma_j$, e.g. nearest rounding. Define the **actual single periodic function and its positive spectral probability**
\[
 F_{N,a,s,\gamma}(x)=e\Big(\sum_{j=1}^b\gamma_{j,N}\phi_N(x+s_j/N)\Big),\qquad
 \mu_{N,a,s,\gamma}=\sum_{k\in\mathbb Z}|\widehat F_{N,a,s,\gamma}(k)|^2\delta_{k/N},\quad
 \widehat F(k)=\int_0^1 F(x)e(-kx)\,dx .                                      \tag{2}
\]
The rounding is essential to periodicity of the fractional phase itself. Lift changes contribute only a constant unit phase and have no effect on (2). The Fourier measure is a probability by Parseval, even for signed noninteger $\gamma$. The determinant in (1) is the original unmarked determinant; none of these probes modifies it or the kick. They can be formed from it without diagonalization, since $\phi_N(x)=Nx-\pi^{-1}\Im\log D_r(e(x))$ up to an integer, using the normalized analytic logarithm of $D_r$.

For a stationary locally finite random counting measure $\Xi$ of finite intensity $\rho$, write
\[
 c_a(y)=\frac{2a}{a^2+4\pi^2 y^2},\qquad
 R_{\Xi,a}(s)=\int c_a(y+s)\,\Xi(dy),\qquad
 \Phi_{\Xi,a,s,\gamma}(t)=\mathbb E\,e\left(\sum_{j=1}^b\gamma_j\int_0^t R_{\Xi,a}(s_j+v)\,dv\right).          \tag{3}
\]
The continuous field is almost surely well defined. The last expression is the characteristic function in the $e(tk)$ convention of a probability $\mu_{\Xi,a,s,\gamma}$ on $\mathbb R$; this probability is specified by the law of $\Xi$, with no auxiliary choices.

**Theorem A (complete criterion, one radial width).** Along any sequence of dimensions $N\to\infty$, the original common-origin point-process laws converge weakly to a specified stationary finite-intensity point process $\Xi$ if and only if, at this **one** fixed $a>0$,
\[
             \mu_{N,a,s,\gamma}\Longrightarrow\mu_{\Xi,a,s,\gamma}
      \quad\text{for every finite list }s_j,\gamma_j\in\mathbb Q.             \tag{4}
\]
In the reverse implication the candidate $\Xi$ may be assumed to have intensity at most one (as must every weak limit here); no count moment or uniform integrability assumption is needed. It suffices to test characteristic functions at rational $t$ in (4), with the target the continuous characteristic functions (3), **provided** these rational tests are known along the sequence and one uses the tightness of the original point processes rather than asserting tightness of arbitrary Fourier probabilities from rational tests alone. In particular with $\Xi=\mathrm{Sine}_2$ this gives a positive, countable, exact criterion for BGS-FM-001 along all odd dimensions (or any subfamily), in place of its alternating factorial-moment hierarchy. The new problem is proving actual convergence of these scalar Fourier probabilities; it is not assumed or asserted by this theorem.

**Theorem B (full Schur shape necessity even with intensity loss).** Use just the ordinary $b=1,s=0,\gamma=1$, no fractional probe, and write $B_N(z)=\sum_{k\ge0}\beta_k z^k$. Its index measure $\mu_{N,a}=\sum_{k\ge0}|\beta_k|^2\delta_{k/N}$ has exact mean one and
\[
 \operatorname{Var}_{\mu_{N,a}}(Y)=\frac{2}{N^2}\sum_{m\ge1}e^{-2am/N}|p_m|^2 .   \tag{5}
\]
If the common-origin point processes converge weakly to $\Xi$, with intensity $\rho\le1$, then $\mu_{N,a}\Rightarrow\mu_{\Xi,a,0,1}$ supported on $[0,\infty)$ and its limit mean is **exactly $\rho$**, despite no first/second factorial UI assumption. More precisely, for each fixed $M\ge0$,
\[
 \lim_N\int(y-M)_+\,d\mu_{N,a}(y)=1-\int\min(M,y)\,d\mu_{\Xi,a,0,1}(y),\qquad
 \lim_{M\to\infty}\lim_N\int(y-M)_+\,d\mu_{N,a}(y)=1-\rho .                  \tag{6}
\]
Thus in the intensity-preserving case this auxiliary Fourier probability converges even in $W_1$.

For the **entire untruncated** Schur partition probability at fugacity $r^2=e^{-2a/N}$,
\[
 \mathbb P_N(\eta)=Z_N^{-1}r^{2|\eta|}|s_\eta(U_N)|^2,\qquad \ell(\eta)\le N,
\]
let $h_i=\eta_i+N-i$ for $1\le i\le N$ (decreasing occupied sites), and $\sigma_{N,a}=N^{-1}\sum_i\delta_{h_i/N}$. Under weak $\Xi_N\Rightarrow\Xi$, this auxiliary random **full occupation probability** converges vaguely in probability on $[0,\infty)$ to the deterministic measure
\[
                  \sigma_{\Xi,a}(dx)=\mathbb P_{Y\sim\mu_{\Xi,a,0,1}}(Y>x)\,dx .       \tag{7}
\]
Its mass is $\rho$. For every fixed $M$, $\sigma_{N,a}((M,\infty))\to 1-\sigma_{\Xi,a}([0,M])$ in probability; letting $M\to\infty$ identifies the escaped occupation mass as exactly $1-\rho$. If $\rho=1$, (7) is weak probability convergence; define the unique quantile $Q_a(v)$ of its continuous strictly increasing CDF in the interior $0<v<1$. Then
\[
    \frac{\eta_{\lceil pN\rceil}}N\longrightarrow Q_a(1-p)-1+p
            \quad\text{in probability for every }0<p<1,                   \tag{8}
\]
uniformly on each compact subinterval of $0<p<1$. In particular weak Sine₂ would force an explicitly specified whole Schur limit shape, not just its lower edge or a bound on total size. There is still no assertion of an area moment or an extremal first-row estimate from weak convergence alone.

For Sine₂ the limit Fourier variance in (5) is finite and equals
\[
                   \operatorname{Var}_{\mu_{\mathrm{Sine}_2,a,0,1}}(Y)=\frac{1-e^{-2a}}{2a^2}.       \tag{9}
\]
Hence conditional on weak Sine₂, uniform integrability of $Y^2$ for the ordinary Blaschke degree probabilities is **exactly equivalent** to convergence of the corresponding actual positive Abel pair energy $N^{-2}\sum_m e^{-2am/N}|p_m|^2$ to $(1-e^{-2a})/(4a^2)$. If this UI holds at every $a>0$, the full family of positive Laplace transform values identifies the usual ramp/plateau pair measure on $(0,\infty)$ and in particular the canonical value $8/3$ (see §5). There is no claim that weak Sine₂ alone supplies the UI, that the auxiliary probabilities are the physical spectrum, or that the actual signed remainder has been evaluated. No novelty claim for classical Blaschke, Hardy, determinantal, or characteristic-function identities.

## 1. Exact correlation identity and passage to any weak microscopic limit

Let $P_r(v)=(1-r^2)/(1-2r\cos(2\pi v)+r^2)$. Differentiation of each factor in (1) on the unit circle using its logarithmic derivative, or geometric series of its denominator, gives exactly
\[
                \phi_N'(x)=\sum_{j=1}^N P_r(x+\theta_j).                   \tag{10}
\]
Its integral over the turn circle is $N$, matching the degree. The inverse Fourier transform of $e^{-a|\xi|}$ in the $e(t\xi)$ convention is $c_a(t)$ in (3), by directly integrating the two exponential half-lines. Consequently
\[
       \frac1N P_{e^{-a/N}}(y/N)=\sum_{\ell\in\mathbb Z}c_a(y+N\ell) .       \tag{11}
\]
Indeed both sides are continuous periodic of period $N$ and have identical Fourier coefficients $(1/N)e^{-a|m|/N}$; the sum of Cauchy tails converges uniformly on compact sets. There is no approximate microscopic normalization here. With $x=-X$, (10)–(11) give $(1/N)\phi'_N(x+v/N)=R_{\Xi_N,a}(v)$. Applying Parseval to the shifted unit-modulus function (2), and integrating the phase derivative along the interval $[x,x+t/N]$, proves the exact identity
\[
 \begin{split}
 \int e(ty)\,\mu_{N,a,s,\gamma}(dy)
 &=\int_0^1 F_{N,a,s,\gamma}(x+t/N)\overline{F_{N,a,s,\gamma}(x)}\,dx\\
 &=\mathbb E_X e\left(\sum_j\gamma_{j,N}\int_0^t R_{\Xi_N,a}(s_j+v)\,dv\right).  \tag{12}
 \end{split}
\]
Negative $t$ is an oriented integral and requires no separate branch. This does not randomize the phase separately at any of the shifts.

Each $\Xi_N$ is stationary of intensity one, so its probabilities on locally finite counting measures are tight for the vague topology by uniform expected compact counts and Markov on an increasing sequence of compact windows. Any weak subsequential limit $\Xi$ is stationary; for every nonnegative compactly supported continuous test, truncation of its integral and weak convergence imply its limiting expected integral is no greater than the corresponding Lebesgue integral. Thus the limit intensity is some $\rho\le1$. For any stationary finite-intensity process (including an actual finite periodized one), Cauchy kernel tails are uniformly integrable *as spatial test functions*, independently of any count UI: on bounded $v$-ranges they are dominated by $C/(1+y^2)$, whose expectation integral is bounded by the intensity times its Lebesgue integral. Hence $R_{\Xi,a}$ is almost surely continuous on each compact by uniform convergence of the tail and local finiteness of $\Xi$. Along $\Xi_N\Rightarrow\Xi$, truncate $y$ with a continuous compact cutoff, use continuity of each integrated test in (12), then remove the cutoff using the uniform tail expectation and the Lipschitz bound $|e(s)-e(t)|\le2\pi|s-t|$. The rounding error has expectation bounded by $C|t|\sum_j|\gamma_{j,N}-\gamma_j|$, since $\mathbb E R_{\Xi_N,a}=1$. This proves (12) converges pointwise to (3) for all $t$. The same intensity estimate gives continuity at $t=0$ of (3). The characteristic-function continuity theorem gives weak convergence of the Fourier probabilities.

For the definition of (3) with any stationary finite-intensity target, positivity may also be seen directly: put $f(x)=\sum_j\gamma_jR_{\Xi,a}(x+s_j)$ and $V(x)=e(\int_0^xf(v)dv)$. For $T>0$ the expectation of the squared real-line Fourier transform of $T^{-1/2}\mathbf1_{[0,T]}V$ is a probability by Plancherel. Its characteristic function is $(1-|t|/T)_+\Phi_{\Xi,a,s,\gamma}(t)$ by stationarity (complex conjugate product of values of $V$). As $T\to\infty$ continuity at zero of the pointwise limit again gives the asserted probability. Norm-one of $V$ and integration over a finite interval justify all interchanges. This provides a direct construction without an assumption about the spectrum of the infinite phase field.

## 2. Sufficiency of all fractional probes at a single width

Assume (4), or the stated countable rational characteristic tests, and take any weak point-process subsequential limit $\Xi'$ (tightness above). By (12) and the passage to the weak limit, the characteristic functions (3) for $\Xi'$ at our chosen $a$ agree with those for the proposed $\Xi$ at all finite lists of rational shifts, rational weights, and rational $t$. For each positive rational $t$ and each fixed list of rational shifts, these are exactly the joint characteristic functions in the weights of the random vector $(\int_0^t R_a(s_j+v)dv)_j$. Continuity in the weights extends the equality from rational weights to all real weights, so the vector laws coincide. Divide by $t$ and let rational $t\downarrow0$; almost sure continuity of each field proves equality of all finite-dimensional laws of $R_{\Xi',a}$ and $R_{\Xi,a}$ on rational shifts. A continuous field on the line is determined as a random continuous function, with compact-open Borel law, by its values on that countable dense set (suprema of differences on compact intervals can be tested on a dense set). Thus the entire continuous fields at width $a$ have equal laws.

We give the promised **single-width** inversion to avoid assuming multiple widths or an unstable inverse estimate. The real Cauchy kernels form a convolution semigroup $c_{a_1}*c_{a_2}=c_{a_1+a_2}$ by their Fourier transforms. For every $b>a$, applying $c_{b-a}$ to the known field produces $R_{\Xi,b}$ by Tonelli; the convolution integral is almost surely finite since its expectation is $\rho$. The same calculation holds for $\Xi'$. All these larger-width fields are measurable functions of the one known continuous field, by truncated integrals followed by monotone limits. They therefore have the same joint laws, across all finite and countable lists of larger widths and spatial points. Each positive stationary finite-intensity measure also satisfies $\int(1+y^2)^{-1}\Xi(dy)<\infty$ almost surely. For any fixed spatial point $s$, the function
\[
 b\longmapsto\int\frac{2b}{b^2+4\pi^2(y+s)^2}\,\Xi(dy)                    \tag{13}
\]
extends holomorphically to $\Re b>0$: denominator roots are purely imaginary, and on every compact subdomain the integrand is bounded by $C/(1+y^2)$, allowing integration of analytic functions by dominated convergence (or Cauchy's theorem). This works simultaneously for the countable rational $s$ and arbitrary compact subdomains by the single weighted integrability event.

At $b_0=2a$, every derivative of (13) is recovered from its known real values near $b_0$, using finite differences along, say, mesh $a/k$ as $k\to\infty$. These values are at widths greater than $a$ eventually. Taylor expansion at $b_0$ converges throughout $|b-b_0|<b_0$ inside the half-plane, thus computes $R_{\Xi,b}(s)$ for every $0<b\le a$, as a measurable function of the known larger-width values. Consequently the equality of field laws extends jointly to rational spatial points at any countable sequence $b\downarrow0$. This argument uses analytic uniqueness only for **exact** identities of random field laws and makes no stability claim for numerical inversion.

Finally for any compactly supported continuous real $g$, integration of the field with $g(-s)$ yields by Tonelli for positive/negative parts
\[
 \int g(-s)R_{\Xi,b}(s)\,ds=\int(g*c_b)(y)\,\Xi(dy).
\]
This integral, over the compact support of $g(-s)$, is measurable from rational field evaluations by continuity. The Cauchy approximate identity gives $\|g*c_b-g\|_1\to0$. Hence the last quantity tends in $L^1$ to $\int g(y)\Xi(dy)$, by the finite stationary intensity bound. The same holds for $\Xi'$, and joint equality extends to any finite list of such tests. In particular all their nonnegative Laplace functionals coincide, determining the vague point-process law. Thus every subsequential limit equals $\Xi$, and tightness proves sufficiency. Notice why the fixed unit phase of an ordinary Blaschke product alone is not claimed complete: arbitrary rounded fractional weights are used to recover all continuous characteristic functions of the field vectors. This finishes A.

## 3. The ordinary Fourier degree probability and intensity defect

For $F=B_N$, all its ordinary Fourier coefficients have nonnegative index because it is analytic beyond the closed unit disk. Its exact squared Fourier norm is one. Differentiating $B_N(e(x))=e(\phi_N(x))$ and applying Parseval (all derivatives converge uniformly for fixed $N,r<1$) gives
\[
 \sum_{k\ge0} k|\beta_k|^2=\int_0^1\phi_N'(x)dx=N,
 \qquad \sum_{k\ge0} k^2|\beta_k|^2=\int_0^1|\phi_N'(x)|^2 dx .              \tag{14}
\]
The Fourier series of (10) has constant term $N$ and positive-frequency coefficient $r^m p_m$. This yields (5) after division by $N^2$. No assumption of simple spectrum is required. Under weak $\Xi_N\Rightarrow\Xi$, (12) gives the ordinary degree probability limit on $[0,\infty)$. Its mean is finite and at most one by nonnegativity and the exact mean one. Its characteristic derivative at zero therefore equals $2\pi i\mathbb E Y$. On the right of (3), the average $t^{-1}\int_0^t R_{\Xi,a}(v)dv$ tends in $L^1$ to $R_{\Xi,a}(0)$: the $L^1$ continuity estimate is $\rho\|c_a(\cdot+v)-c_a\|_1\to0$. The Lipschitz bound on $e$ and dominated convergence then identify its characteristic derivative as $2\pi i\mathbb E R_{\Xi,a}(0)=2\pi i\rho$. This proves equality of the limiting mean to the surviving microscopic intensity $\rho$. The bounded continuous function $\min(y,M)$ on $[0,\infty)$ passes to the limit, and subtracting from the exact mean one yields (6). In particular when $\rho=1$ the ordinary Fourier probabilities have uniformly integrable first moments and hence converge in $W_1$ (weak convergence plus convergence of first absolute moments). At $\rho<1$ (6) instead quantifies the unavoidable tail moment defect, regardless of the arrangement of microscopic clusters.

## 4. Full finite Schur occupation and limit shape

Use the exact Schur-Cauchy Blaschke projection law already proved in `native_schur_cauchy_blaschke_partition_occupation.md`, §1 (2)–(4), now with the genuine $r=e^{-a/N}$ at all odd dimensions. It gives the projection kernel on nonnegative integers
\[
 K_{jk}=\delta_{jk}-\sum_{v=0}^{\min(j,k)}\beta_{j-v}\overline{\beta_{k-v}},\qquad
 K_{jj}=\sum_{k>j}|\beta_k|^2=\mu_{N,a}((j/N,\infty)) .                       \tag{15}
\]
To recall its exact scope: for distinct roots the Hardy columns $[r^ju_i^j]_{j\ge0}$ have Cauchy Gram and their Cauchy–Binet minors have exactly the Schur-Cauchy weights on $h_i$ by the alternant formula. Their span is the model space $H^2\ominus B_N H^2$, so subtracting the reproducing kernels of $B_NH^2$ from $H^2$ gives (15). For repeated roots approximate by distinct ones at fixed $N,r$; the bounded finite-cylinder probabilities converge because Schur coefficients on the unitary torus are dominated by their dimension $s_\eta(1^N)$, polynomial in $|\eta|$ at fixed $N$, and the radial weights decay geometrically. The model-space kernel formula also converges coefficientwise. Hence the exact occupation law remains the projection DPP of (15), with $N$ particles and no simplicity assumption.

For a compactly supported continuous real test $g$ on $[0,\infty)$,
\[
 \begin{split}
 \mathbb E\int g\,d\sigma_{N,a}
 &=\frac1N\sum_{j\ge0} g(j/N)\,\mu_{N,a}((j/N,\infty))\\
 &=\int\left(\frac1N\sum_{0\le j<k}g(j/N)\right)\mu_{N,a}(d(k/N))\longrightarrow\int\int_0^y g(x)\,dx\,\mu_{\Xi,a,0,1}(dy).
 \end{split}                                                               \tag{16}
\]
The inner sum approximates its continuous integral uniformly in the integer $k$ because $g$ is compactly supported and uniformly continuous. The resulting continuous function of $y$ is bounded even when the Fourier first moment is not UI. This proves the claimed limiting expectation density. Projection DPP variance for finitely supported real $f_j=g(j/N)$ equals
\[
 \operatorname{Var}\Big(\sum_j f_j\mathbf1_{j\in\{h_i\}}\Big)
 =\tfrac12\sum_{j,k\ge0}(f_j-f_k)^2|K_{jk}|^2\le2\|g\|_\infty^2\operatorname{Tr}K=2N\|g\|_\infty^2.         \tag{17}
\]
This follows from the one- and two-site determinantal correlations and $K^2=K$. The infinite sum is legitimate since $K$ has finite rank and $f$ bounded; the identity uses finitely supported nonzero entries of $f$. After division by $N^2$, the variance vanishes. A countable dense family of compact tests and the fact the total mass of $\sigma_{N,a}$ is exactly one give convergence vaguely in probability. Its limit has continuous CDF and mass $\int_0^\infty\mathbb P(Y>x)dx=\mathbb EY=\rho$, so cutoff approximation proves the finite-$M$ and iterated escaped-mass claims. When $\rho=1$, tightness in probability upgrades this to weak convergence of probability measures in probability. This uses no second moment; in particular concentration does not imply area convergence.

For $\rho=1$, the density on the right of (7) is in $[0,1]$ and strictly positive on $0<x<\mathrm{ess\,sup}\,Y$; it integrates to one. Thus its CDF is continuous and strictly increasing from zero to one on the interior before its possible saturation. Each interior quantile is unique and the quantile function is continuous on $(0,1)$ (including if the support is unbounded). Weak convergence in probability to this deterministic limit proves that the descending empirical order statistic $h_{\lceil pN\rceil}/N$ converges in probability to $Q_a(1-p)$. Subtract $1-\lceil pN\rceil/N$ to get (8). Uniformity in any compact interior range follows from the monotonicity of the empirical $h$ quantile and the continuity of the limiting quantile, partitioning the range by a sufficiently fine fixed grid and using the finite-grid convergence. Nonnegativity of the limiting row profile also follows from the density bound by one, or from the finite nonnegative partitions. These are whole positive Schur occupancy and shape statements consequent on a weak microscopic law of the independent deterministic circular spectrum, not a reconstruction of actual $\Xi_N$ from a single Schur mean.

## 5. Conditional exact Sine₂ variance and connection to the canonical target

The unit-intensity Sine₂ process has second-order centered correlation density given by the Fourier structure factor $S(\xi)=\min(|\xi|,1)$, by the determinant two-point formula and the Fourier transform of the squared sinc kernel. Consequently its Cauchy-smoothed density $R_a(0)$ has mean one and variance
\[
 \int_{\mathbb R} e^{-2a|\xi|}\min(|\xi|,1)d\xi
 =2\int_0^\infty e^{-2au}\min(u,1)du
 =\frac{1-e^{-2a}}{2a^2}.                                                   \tag{18}
\]
The use of noncompact Cauchy tests follows by $L^2$ approximation: for compact smooth tests the covariance formula gives variance at most the $L^2$ norm squared, and $c_a$ is in both $L^1$ and $L^2$; the corresponding random integrals converge in $L^1$ by intensity, identifying the $L^2$ limit. The same Fourier bound gives $L^2$ continuity of $R_a(v)$ in $v$. Thus $t^{-1}\int_0^t R_a(v)dv\to R_a(0)$ in $L^2$. For the ordinary characteristic function $\Phi(t)$, $(1-\Re\Phi(t))/(2\pi^2 t^2)\to\mathbb E R_a(0)^2$ by this convergence and the elementary inequality $0\le1-\cos u\le u^2/2$ (use uniform integrability of the squares and continuity of the quotient at zero). Fatou applied to the spectral probability and this same nonnegative quotient proves that its second moment is finite; dominated convergence then identifies it exactly with $\mathbb E R_a(0)^2$. Subtracting the mean-one square proves (9). This is a calculation of the reference limit variance, not a native variance estimate.

Under weak Sine₂ we already have $\mu_{N,a}\Rightarrow\mu_{\mathrm{Sine}_2,a}$ and exact convergence of their means. Thus second moment convergence is equivalent to uniform integrability of their squares (by truncation of a nonnegative integrand and weak convergence). By (5) and (9) it is exactly the stated positive Abel energy convergence. If it holds for every $a>0$, the positive measures $\chi_N=N^{-2}\sum_{m\ge1}|p_m|^2\delta_{m/N}$ have convergent Laplace transforms $\int e^{-2at}\chi_N(dt)\to(1-e^{-2a})/(4a^2)=\int_0^\infty e^{-2at}\min(t,1)dt$. Exponential tilting at one positive width gives finite measures, tight by the Laplace bound at half that width. Any weak tilted subsequential limit has all its Laplace transforms identified by the given values, hence is the indicated tilted ramp/plateau by uniqueness of the Laplace transform (or polynomials in $e^{-t}$ and density on the compactified half-line). Untilt on compact sets to get vague convergence of $\chi_N$ on $[0,\infty)$. Applying the canonical continuous compact tent weight $w(t)=16(1-4|t-3/2|)_+^2$, supported strictly above one, yields $\int w(t)dt=8/3$. The maintained matched physical contribution then requires the actual $J_2\to-4/3$. This is an exact **conditional** implication: neither the Fourier-probability convergence for all fractional probes nor the required native second-moment UI has been shown. It specifies a positive coherent alternative to a signed factorial hierarchy, not a shortcut through it.

**Verification and prior tools.** Finite controls check the exact multiple-shift fractional Fourier/phase relation, signs, periodization and normalization, finite Schur occupation, and the positive measure mean/variance interfaces, including noninteger signed weights critical for the converse. Lean covers bounded algebraic identities and finite variance/normalization relations only. The analytic Cauchy inversion, vague weak laws, full shape and reference variance are established in the argument, not by finite computations. The existing project supplies the finite Schur projection/Cauchy law in `native_schur_cauchy_blaschke_partition_occupation.md` §1 (2)–(4) and the stationary Sine₂ kernel formulas in the standalone target. No assumption of independent phase shifts, averaging over kicks or fixed-vs-growing window interchange is introduced.
