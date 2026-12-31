# The reversible local law of mean secular zeros and its native pressure-scale clock

Let the circle have angular length \(2\pi\); microscopic coordinates are \(x=N\theta/(2\pi)\). The Brownian convention throughout is the genuine full unitary motion \(\mathbb E B_t=e^{-t/2}I\). A **mean secular zero** below is a zero of a conditional mean characteristic polynomial, not a sample eigenvalue, an expected eigenvalue or the zeros of an averaged *local point law*. No averaging over the kick, the tower, a boundary character or the starting spectrum is used.

## Results

1. Let \(\mathcal M_M\) be all stationary laws of locally finite counting measures on the line (multiplicities allowed) with mean intensity at most \(M<\infty\), in the weak-vague topology. For every fixed microscopic age \(s\ge0\), there is a continuous injective map \(\Phi_s:\mathcal M_M\to\mathcal M_M\). It preserves the component density, is a semigroup, and is a homeomorphism onto its closed image. In particular its inverse is **uniformly** continuous in any fixed metric for this compact topology, without any higher moment, simplicity, mixing, or no-intensity-loss assumption. The inverse on the image is explicit. Write \(P_X(z)=\operatorname{pv}\prod_{x\in X}(1-z/x)\) with symmetric physical cutoff and value one at zero. Then, with \(G\sim\mathcal N(0,1)\),
\[
 \Phi_s(X)=Z\big(\mathbb E_G P_X(\cdot+i\sqrt{s}G)\big),\qquad
 \Phi_s^{-1}(Y)=Z\big(\mathbb E_G P_Y(\cdot+\sqrt{s}G)\big)\quad(Y\text{ in the image}).                 \tag{1}
\]
Here and below the same notation denotes the equivariant sample map and its pushforward on laws; \(Z\) includes multiplicity. Formula (1) is a conditional integral of an *entire function*, not another source of randomness for the output law. The pathwise inverse holds for the canonical products, away from the null event of a point at the normalization site. For finite circles with one uniform origin, the forward image is **exactly** the entire rescaled zero configuration of the conditional mean determinant of \(B_t U_N\), \(t=4\pi^2s/N\), after its known radial scaling. Thus, for example, for every fixed \(s>0\), the original weak Sine\(_2\) law is equivalent to convergence of this zero process to \(\Phi_s(\mathrm{Sine}_2)\). The criterion works without assuming uniformly integrable pair counts; it is not an assertion that the native limit has been evaluated. The target need not be invariant under this deterministic evolution.

2. For the actual fixed map \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^n\), let \(P>0\) be the native half-pressure, \(q=\lfloor(\log N)/P\rfloor\), and take \(t=t_N\to0\), \(qt\ge4+\eta\), \(\eta>0\) fixed. Write \(d=d_{N,t}\) for the *actual-datum* endogenous angular density of TRACE2548, normalized to mean one. If \(\gamma_j\) are all the angular mean secular zeros in cyclic order, \(\gamma_{N+1}=\gamma_1+2\pi\), then
\[
 \sup_j\left|\frac{N}{2\pi}\int_{\gamma_j}^{\gamma_{j+1}}d(\theta)\,d\theta-1\right|
 +\sup_j\left|\frac{N d(\gamma_j)}{2\pi}(\gamma_{j+1}-\gamma_j)-1\right|
       =O_\eta((Nt)^{-1/2}).                                                        \tag{2}
\]
In particular there are no missing, double or exceptional gaps at that scale. For \(qt\to\infty\) the ordinary mean-spacing version has uniform error \(O(e^{-qt/2}+(Nt)^{-1/2})\), using TRACE2548. After one uniform origin the local limit is then a uniformly shifted unit **clock**. Even for \(qt\ge4+\eta\) the same clock limit holds on rescaling around the random origin by its own \(d\). Yet the actual random spectral sample of **the same Brownian motion at the same time and density** has the Sine\(_2\) local law by TRACE2548. Thus taking zeros and taking the heat mean do not commute in this strong uniform sense on the literal map. Neither conclusion is a claim for its unheated eigenvalue statistics.

## I. Exact physical observable, radial shift and time

For arbitrary deterministic \(U\in U(N)\) put \(D_0(w)=\det(I-wU^*)=\sum_{j=0}^N a_j w^j\). The exact average is
\[
 \mathbb E\det(I-w(B_t U)^*)=\sum_{j=0}^N a_j e^{-t j(N+1-j)/(2N)}w^j .              \tag{3}
\]
For completeness the Hermitian driving increment in the standard unitary SDE \(dB=i\,dH B-B\,dt/2\) has covariance \(\mathbb E[dH_{ab}dH_{cd}]=N^{-1}\delta_{ad}\delta_{bc}\,dt\). On \(j\) tensor factors the drift is \(-j/2\) minus \(N^{-1}\) times the sum of the factor swaps. On the antisymmetric tensor space each swap is \(-1\), giving the scalar \(-j(N+1-j)/(2N)\). Conjugating yields the same scalar for \(B_t^*\); tracing against the fixed exterior power of \(U^*\) proves (3), including both endpoints.

At \(w=e^{t/(2N)}e^{i\theta}\), the multiplier is \(e^{-tj(N-j)/(2N)}=e^{-Nt/8}e^{t(j-N/2)^2/(2N)}\). Remove the common scalar and the central phase \(e^{iN\theta/2}\). With starting angles \(\alpha_j\) the resulting real function is, up to a nonzero constant,
\[
 P_t(\theta)=e^{-t\partial_\theta^2/(2N)}P_0(\theta),\qquad
 P_0(\theta)=\prod_j 2\sin((\theta-\alpha_j)/2).
                                                                                         \tag{4}
\]
All its zeros stay real. Indeed for simple starts the roots solve \(\dot\alpha_j=(2N)^{-1}\sum_{k\ne j}\cot((\alpha_j-\alpha_k)/2)\) as long as simple. The logarithm of the absolute circular Vandermonde has nonnegative derivative along this gradient flow; its other factors are bounded above, hence no collision can occur in finite forward time. Polynomial coefficient continuity and approximation by distinct starts give the real-zero assertion with multiplicities for arbitrary starts. Thus the raw polynomial in (3) has all zeros on the circle of radius \(e^{t/(2N)}\), not in general the unit circle. Under the uniform microscopic origin the finite periodic real determinant is the canonical product of its repeated zeros: the centered finite sine determinant has exponential type \(\pi\), and the periodic divisor has density one and unique minimal exponential type \(\pi\) (the principal-value/minimal-type theorem). Both are normalized to one at the origin. Therefore the finite forward evolution in (4) is precisely (1) modulo scalar, at \(s=Nt/(4\pi^2)\).

Finite backwards conditioning on the whole secular function is also transparent: on the angular Fourier modes \(j-N/2\), the inverse has multipliers in \([e^{-\pi^2s/2},1]\); the full finite \(L^2\) condition number is **at most** \(e^{\pi^2s/2}\) (exact at even \(N\)). This norm statement is not a condition number for simple roots with collisions or for the signed form factor.

**Attribution.** The expected-characteristic-polynomial heat identity, unit-circle preservation and macroscopic free-unitary Brownian root distribution are known; see Z. Kabluchko, [*Lee–Yang zeroes of the Curie–Weiss ferromagnet, unitary Hermite polynomials, and the backward heat flow*](https://doi.org/10.5802/ahl.227), Theorems 2.10, 2.16 and Corollary 2.11. The claims here are the stationary microscopic topology and its explicit inverse, and the uniform individual-gap separation on the actual arithmetic map. No novelty is claimed for global mean-polynomial/free heat or the underlying real-zero-preservation principle.

## II. A reversible equivariant microscopic evolution

Write \(A_s f(z)=\mathbb E f(z+i\sqrt{s}G)\) for \(s\ge0\) and \(A_{-s}f(z)=\mathbb E f(z+\sqrt{s}G)\). On entire functions bounded by \(\exp(C(1+|z|)^p)\) for some \(p<2\), Gaussian integration and dominated convergence are legitimate on compact subsets; the images have the same kind of subquadratic bound. Independent imaginary and real increments at the same variance have rotation-invariant joint Gaussian law. The circle mean-value identity, conditional on their radius, gives \(A_{-s}A_s f=A_s A_{-s} f=f\). Gaussian addition gives the same-sign semigroup rule. For exponential-type inputs Gaussian contour translation also gives, for real \(a\),
\[
 A_s(e^{az}f)(z)= e^{az-sa^2/2}(A_s f)(z-sa).                                       \tag{5}
\]
Indeed complete the square in the real Gaussian variable and shift its contour back; the connecting integrals vanish by Gaussian decay. Translation of a minimal product under a real shift \(v\) is \(P_{X-v}(z)=P_X(z+v)/P_X(v)\) whenever the denominator is nonzero (the aforementioned principal-value theorem). Thus \(Z(A_s P_X)\) is translation-equivariant, including when a reference site is a zero by changing it to any regular site.

Fix a stationary configuration and let \(\rho\) be its component density. Its canonical product is of finite exponential type and obeys the directional bound: for every \(\epsilon>0\) there is a finite sample constant such that
\[
 |P_X(z)|\le C_\epsilon \exp(\pi\rho |\operatorname{Im}z|+\epsilon |z|).             \tag{6}
\]
Indeed the principal-value theorem gives the uniform off-real indicator \(T^{-1}\log |P_X(Tz)|\to\pi\rho|\operatorname{Im}z|\) away from the real axis; within angle \(\delta\) of the real rays raise the imaginary modulus to \(\delta T\), using monotonicity of the modulus of every real-zero product at fixed real part, and then choose \(\delta\). Both \(A_s\) and \(A_{-s}\) preserve the bound (6) with the same \(\rho\) by translation inside the Gaussian integral. The inverse identity implies \(F=A_s P_X\) is not identically zero.

All zeros of \(F\) are real. Here are details valid beyond finite circles. The real-rooted algebraic symmetric truncations \(P_{X,T}\) converge locally to \(P_X\). Their reciprocal sums are uniformly bounded in \(T\) and \(X([-r,r])=O_X(1+r)\) by the principal-value theorem and the ergodic density theorem. Writing the genus-one product times the bounded reciprocal-slope exponential and splitting at \(2R\) gives \(\sup_{T,|z|\le R}\log^+|P_{X,T}(z)|=O_X((1+R)\log(2+R))\): for near points sum \(\log(1+R/|x|)+R/|x|\), for far points sum \(C R^2/x^2\), using the positive distance to zero. Hence the transformed truncations converge locally uniformly by a common Gaussian majorant. For an algebraic real-rooted polynomial \(p\), the operators \(1\pm a\partial\), \(a\in\mathbb R\), preserve real roots by interlacing/Rolle: away from multiple roots \(p'/p=\sum (x-x_j)^{-1}\) decreases from \(+\infty\) to \(-\infty\) in each interior gap and the missing root lies in the appropriate exterior interval; a root of multiplicity \(m\) retains at least \(m-1\). Consequently \((1-s\partial^2/(2k))^k\) preserves real roots and tends coefficientwise to \(A_s p\) by the Gaussian moments. Hurwitz's theorem now gives the assertion for \(F\).

Set \(Y=Z(F)\). Its law is stationary by equivariance and has finite mean intensity. To check the latter without assuming it, apply Jensen's disk formula centered at \(i\), where \(F(i)\ne0\), with radius \(3r\), to bound \(Y([-r,r])\) by a constant times \(\log \max_{|z-i|\le3r}|F(z)|-\log|F(i)|\) for \(r\ge2\). Equation (6) and \(\epsilon\downarrow0\) bound the limsup of the count divided by \(r\) by \(C\rho\). Apply the ergodic theorem to each truncated unit count (or its continuous unit-interval average) and then monotone convergence. This gives \(\mathbb E Y([0,1))\le C\mathbb E\rho<\infty\); in particular \(0\notin Y\) a.s. Write \(\rho_Y\) for the resulting sample/component density. By the finite-type canonical factorization for the real entire function with this divisor,
\[
 F(z)=F(0)e^{az}P_Y(z),\quad a\in\mathbb R .                                           \tag{7}
\]
Insert \(z=T(\pm1+i\delta)\) in (7), use (6) for \(F\) and the off-axis *equality* of the indicator for \(P_Y\), let \(T\to\infty\) and \(\epsilon\downarrow0\). One gets \(\pm a+\pi\rho_Y\delta\le\pi\rho\delta\) for every fixed \(\delta>0\). First \(\delta\downarrow0\) forces \(a=0\); then \(\rho_Y\le\rho\). Conversely \(A_{-s}F=P_X\) and (6) holds for \(F=F(0)P_Y\) with \(\rho_Y\); evaluation on the imaginary axis gives \(\rho\le\rho_Y\). Thus the **component density is unchanged** and \(P_Y=F/F(0)\) exactly. This proves the claimed pathwise inverse and forward semigroup. An arbitrary negative flow need not preserve real zeros outside this image.

## III. Weak continuity without uniform integrability of any higher count

Suppose \(X_n\Rightarrow X\) and all laws are in \(\mathcal M_M\). Under their respective laws write \(h_n=\operatorname{pv}\sum_{x\in X_n}1/x\), so \(P_{X_n}=e^{-h_n z}W_{X_n}\) with \(W\) the canonical genus-one product. Conditional on the ergodic component, \(h_n\) is centered Cauchy of width \(\pi\rho_n\) by the principal-value theorem. Hence \(\Pr(|h_n|>A)\le 2M/A\), with no maximum-component-intensity condition. Also \(\Pr(X_n((-A^{-1},A^{-1}))>0)\le2M/A\). For any \(0<\delta<1\), dyadic Markov bounds give
\[
 \Pr\{\exists r\ge1:\ X_n([-r,r])>C_\delta A (1+r)^{1+\delta}\}\le C_\delta M/A.
\]
All three good events therefore hold jointly outside probability \(C_\delta M/A\). On them the near/far product estimate of II gives, for any fixed \(1+\delta<p<2\),
\[
 \log^+\sup_{|z|\le R}|P_{X_n}(z)|\le C_{A,p,\delta}(1+R)^p,\quad R\ge1 .           \tag{8}
\]
For example there are \(O_A((1+R)^{1+\delta})\) near factors contributing individually \(O_A(\log(2+R))\) to the log part and \(R\sum_{|x|\le2R}1/|x|=O_A((1+R)^{1+\delta})\) by dyadic summation. The tail \(R^2\sum_{|x|>2R}x^{-2}=O_A((1+R)^{1+\delta})\). Constants may depend on \(A\), never \(n\).

The joint laws of \((X_n,h_n,P_{X_n})\) are tight by these estimates and Montel's theorem. For any subsequential joint limit, \(X\) has intensity \(\le M\) by compact truncation. The genus-one tail on a fixed disk has expected absolute log bound \(C_R M/L\) outside radius \(L>2R\), from \(\mathbb E\sum_{|x|>L}x^{-2}\le2M/L\). Truncation away from zero and a radius without atoms, then vague convergence, identifies the entire coordinate in the limit as
\[
 C=e^{-h z}W_X=e^{-D z}P_X,\quad D=h-h_X .                                           \tag{9}
\]
There is no assertion that \(D\) is zero or independent. The finite joint law is invariant under \((X_n,P_{X_n})\mapsto(X_n-v,P_{X_n}(\cdot+v)/P_{X_n}(v))\) for each fixed real \(v\). Since \(C(v)\ne0\) almost surely (by (9) and stationarity), the limiting joint law has the same invariance. Applying the same covariance to \(P_X\) in (9) shows specifically that \((X,D)\) and \((X-v,D)\) have the same joint law. This is the invariant gauge fact that fails for an arbitrarily chosen origin-dependent slope.

On the high-probability sets (8), \(f\mapsto A_s f\) is continuous for compact-open convergence by a common integrable Gaussian majorant, also uniformly for \(s\) in a fixed bounded interval (in particular if \(s_n\to s\)). More explicitly one may truncate the integral to \(|G|\le L\), where continuity is immediate, bound the tails uniformly on each such set, and then send \(L,A\to\infty\) in that order. The nonzero limiting entire functions have locally convergent zero divisors by Rouché, using disks whose boundaries miss the limit zeros. Therefore every limit of \(\Phi_{s_n}(X_n)\) has the law of
\[
 Z(A_s C)=Z(A_s P_X)-sD .                                                              \tag{10}
\]
This last translation does **not** change its law: \((Z(A_s P_X),D)\) is invariant under deterministic translations in its first coordinate. Conditioning on \(D\) gives translation invariance first at all rational translations simultaneously and then at all real translations by continuity; translation by the conditional constant \(-sD\) preserves the conditional distribution. Thus (10) has exactly the law \(\Phi_s(X)\), proving joint weak continuity at all finite \(s\). This step keeps intensity escape, rather than silently normalizing it away.

Finally \(\mathcal M_M\) is compact: first-moment bounds on a countable compact exhaustion give tightness in the space of locally finite counting measures (zero and multiplicities included), stationarity is closed, and nonnegative compactly supported integrals and truncation pass the mean bound to all limits. The inverse from II and compactness give the stated homeomorphism, closed image and uniform continuity of the inverse. The argument also works jointly for bounded microscopic ages: \((s,\nu)\mapsto(s,\Phi_s\nu)\) on \([0,S]\times\mathcal M_M\) is a continuous injection from a compact space for each fixed \(S\). This is a genuine uniform reverse-stability statement, not an explicit modulus as \(S\to\infty\).

## IV. Native all-gap evaluation at the critical pressure scale

Now fix the literal zero-character map and hypotheses of result 2. Denote by \(\mathcal S(z;\theta)=(z-\theta)^2/(2t)+N^{-1}\log P_0(z)\) the native phase, local logarithms only. Use the already proved TRACE2548 §II–III for these inputs: real lifts \(\Theta\), \(b\) give upper saddle \(z_*=u+ib(u)\), \(u=\Theta^{-1}(\theta)\), \(d(\theta)=2b(u)/t\); \(c_\eta t\le b\le C_\eta t\), \(|z_*'|\le C_\eta\), \(c_\eta\le d\le C_\eta\), \(|d'|\le C_\eta/t\), \(\int_0^{2\pi}d=2\pi\). Put \(H=\mathcal S''(z_*;\theta)\), \(L=\Re\mathcal S(z_*;\theta)\). The curvature and global descent there give
\[
 c_\eta/t\le\Re H\le |H|\le C_\eta/t,\qquad
 \Re\mathcal S(u+iy;\theta)\le L-c_\eta(|y|-b)^2/t .                                  \tag{11}
\]
On a disk of radius \(c_\eta t\) around \(z_*\) one has \(|\mathcal S'''|\le C_\eta/t^2\): there \(\mathcal S'=(z-\theta)/t-iF(z)/2\) with the native Herglotz transform; the bound on \(F'\) on a strip of comparable heights in TRACE2548 (6) and Cauchy's derivative estimate suffice. The conjugate bounds hold below.

The exact imaginary-Gaussian representation of (4), shifted from \(\Re z=\theta\) to \(\Re z=u\), reads
\[
 P_t(\theta)=\sqrt{N/(2\pi t)}\int_{\mathbb R}
    \exp[N(u+iy-\theta)^2/(2t)]P_0(u+iy)\,dy .                                        \tag{12}
\]
The contour translation crosses no poles (the integrand is entire); at fixed \(N,t\) the Gaussian beats the finite sine product on both horizontal closing segments. Let \(E(\theta)=\exp[N(z_*-\theta)^2/(2t)]P_0(z_*)\) (nonzero), \(|E|=e^{NL}\). Integrating the two saddles with (11) gives uniformly in \(\theta\)
\[
 P_t(\theta)=2\Re\!\left\{ E(\theta)(tH)^{-1/2}\right\}
                +O_\eta(e^{NL}(Nt)^{-1/2}) .                                           \tag{13}
\]
For clarity: in \(|y-b|\le\epsilon_\eta t\), Taylor gives complex quadratic \(-H(y-b)^2/2\) and remainder at most \(C|y-b|^3/t^2\). Shrink \(\epsilon_\eta\) to absorb its modulus into half the real quadratic decay. Bounding \(|e^v-1|\le |v|e^{|v|}\), the relative integrated error is \(O(N t^{-2}(t/N)^{3/2})\); the complex Gaussian main integral with \(\Re H>0\) uses the principal square root. Outside the upper/lower saddle disks (11) gives an exponentially small relative error. The two main terms are conjugate because the initial sine product is real on the real axis. This establishes (13) also at angles of destructive interference, as an **absolute** normalized error.

Take a continuous real phase lift \(\varphi=\arg E-\frac12\arg(tH)\). The second argument is a periodic single-valued branch since \(\Re H>0\). Stationarity gives
\[
 (\arg E)'=\Im[N(\theta-z_*)/t]=-Nd(\theta)/2,\qquad
 |(\arg(tH))'|\le C_\eta/t,\qquad
 \varphi(\theta+2\pi)-\varphi(\theta)=-N\pi .                                        \tag{14}
\]
Indeed \(H'=\mathcal S''' z_*'\) since the explicit second derivative of the quadratic is constant. The exact winding of the first factor follows by integrating the exact density. Consequently \(\varphi\) is strictly decreasing with derivative of magnitude between \(c_\eta N\) and \(C_\eta N\) at large \(N\). Divide (13) by the positive quantity \(2e^{NL}|tH|^{-1/2}\). At the successive levels \(\varphi=k\pi\) the signs alternate. There are exactly \(N\) successive level intervals per circle, including the cyclic last interval (odd \(N\) gives the correct antiperiodic sign). Each contains a real zero. A nonzero centered trigonometric polynomial from degree \(N\) cannot have more than \(N\) zeros per period counted with multiplicity; hence each contains **one simple zero** and no further zeros exist. Within each phase interval the zero has distance \(O_\eta((Nt)^{-1/2})\) in phase from its unique cosine zero. Consecutive phase differences are therefore \(\pi+O_\eta((Nt)^{-1/2})\) and consecutive angles are \(O_\eta(1/N)\) apart. Integrating (14), the curvature-argument correction over one gap is \(O_\eta((Nt)^{-1})\); replacing its average \(d\) by its left endpoint costs \(O_\eta((Nt)^{-1})\) in normalized spacing as well. This proves both estimates (2).

A uniform origin chooses a gap with probability proportional to its length and, conditionally, has a uniform fractional position inside it. The consecutive scaled gaps differ from one by \(o(1)\) uniformly on every fixed cluster of neighboring gaps, also when the scale used is the density at the selected origin, because \(|d'|\le C_\eta/t\) and \(Nt\to\infty\). This gives convergence to a unit lattice with uniform shift, including bounded-window mixed count moments (uniform deterministic gap bounds); similarly in ordinary coordinates for \(qt\to\infty\). At a fixed deterministic angle there need not be a limiting *phase* for the mean zeros: (2) is a spacing assertion, not a random phase from a deterministic point. A genuine Brownian sample at this very angle instead has Sine\(_2\) by TRACE2548. The clock distinguishes the two operations even at the level of a one-origin bounded statistic: an interval of length below one contains at most one unit-clock point, whereas the Sine\(_2\) factorial second moment in it is strictly positive by the sine-kernel determinant.

## Limits and dependency boundary

The fixed-age theorem and the pressure-regime evaluation have different quantifiers. Uniform inverse continuity is on every **bounded** microscopic time range; in (2), \(Nt\to\infty\). No inverse estimate is claimed uniformly all the way to this clock-forming age. In particular neither (1) nor (2) evaluates the fixed pin's unheated BGS pair discrepancy, or supplies its missing signed \(-4/3\). No claim of third-moment uniform integrability is made. The fixed-age result uses the previously established [principal-value and minimal-type theorem](common_origin_principal_value_minimal_type_and_escape.md) (including its explicit ergodic Hilbert-transform input); the arithmetic evaluation uses independently verified project statements [TRACE2548](native_pressure_scale_poisson_envelopes_and_critical_all_angle_sine.md), and, only for the comparison with genuine samples, its stochastic kernel conclusion. The numerical and finite Lean checks accompanying this text test finite identities and hostile configurations, not the analytic limit theorem.
