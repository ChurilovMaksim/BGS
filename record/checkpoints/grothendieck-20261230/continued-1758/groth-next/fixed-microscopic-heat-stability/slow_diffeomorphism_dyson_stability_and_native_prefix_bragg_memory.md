# Fixed microscopic Dyson time: slow spectral diffeomorphism stability and exact-native-prefix Bragg memory

**Scope.** We prove a deterministic common-origin weak-law stability theorem for circular Dyson heat at any fixed finite microscopic time under slow degree-one diffeomorphisms of the initial spectrum. These maps may move levels by a diverging number of spacings, but have sufficiently small first and second derivative errors. We also evaluate the exact fixed-time clock-start kernel, whose rooted point-process law has persistent Bragg harmonics for every finite time. Combining with the existing exact low-clock spectral surgery yields a **nonnative** spectrum with the literal native short complex trace prefix, determinant, and optionally actual Floquet eigenbasis, with vanishing normalized discriminant deficit, which does not become Sine₂ under any fixed microscopic heat. This is a quantitative obstruction to deriving fixed-time heat universality from excellent macroscopic/Gram data. It neither claims the literal BGS spectrum has this behavior nor proves its fixed-microscopic-time heat Sine₂ law.

## 1. Microscopic clock convention and exact coupling

Unfold angles on the length-$N$ circle. For circular unitary Dyson heat at normalized matrix Brownian time $t=4\pi^2 s/N$, the angle generator in unfolded time $s$ is
\[
 \mathcal G_N=\tfrac12\sum_i\partial_i^2+\sum_{i<j}k_N(x_i-x_j)(\partial_i-\partial_j),\qquad
 k_N(r)=\frac\pi N\cot(\pi r/N).
\tag{1}
\]
This follows by the change of variables from the normalized group generator recorded in FLOW-014/015. Use distinct deterministic starting spectra; the usual finite circular beta-two Dyson SDE (the radial unitary Brownian process) has noncolliding ordered continuous lifts for distinct starts. In these lifts each pair gap modulo $N$ lies in its fixed cyclic order interval $(0,N)$. A common scalar rotation is immaterial. We use the usual strong finite-dimensional radial SDE, which may be synchronously coupled by its independent standard real Brownian motions. For an explicit primary external input, see E. Cépa and D. Lépingle, *Brownian particles with electrostatic repulsion on the circle: Dyson’s model for unitary random matrices revisited*, ESAIM Probab. Stat. **5** (2001), 203–224, DOI [10.1051/ps:2001109](https://doi.org/10.1051/ps:2001109), [paper PDF](https://www.numdam.org/item/PS_2001__5__203_0.pdf), Theorem 2.2 (printed p.208, PDF index 5) for unique strong solution, equation (2.53) and Theorem 3.1 (printed p.214, PDF index 11) for the circular cotangent system and noncollision at their parameter greater than one half. In angular variables after scaling Brownian time to standard variance, (1) has their parameter one; thus this precise noncollision and strong-coupling input applies. These locators were checked directly in the primary PDF.

Let $\phi_N$ be an increasing $C^2$ real lift, $\phi_N(x+N)=\phi_N(x)+N$, with
\[
 \delta_N=\|\phi_N'-1\|_\infty,\qquad B_N=\|\phi_N''\|_\infty.
\tag{2}
\]
Given any distinct configuration $y(0)$ and $x(0)=\phi_N(y(0))$, sample solutions $y(s),x(s)$ of (1) with the same driving Brownian motions, preserving the matched cyclic labels. Write $d_i=x_i-\phi_N(y_i)$ in real matched lifts. Then for each fixed $S<\infty$ there is $C_S$ independent of the starting spectrum and of $N$, such that, provided $\delta_N$ is below a sufficiently small absolute constant,
\[
 \boxed{\sup_{0\le s\le S} E\,\frac1N\sum_i |d_i(s)|^2\le C_S\{N\delta_N^2+N^2B_N^2\}.}\tag{3}
\]
In particular if $\sqrt N\,\delta_N\to0$ and $N B_N\to0$, then at any fixed microscopic time the two common-origin weak local laws agree asymptotically. The lift itself may have arbitrarily large common scalar part or large slowly varying displacement: the hypotheses concern only derivatives.

## 2. Pairwise dissipativity beats the transformed drift singularity

We give the precise finite estimate, so that no lower-gap assumption is hidden. For $r\in(0,N)$ set $d(r)=\min(r,N-r)$. The elementary sine bounds imply
\[
 |k_N(r)|\le d(r)^{-1},\qquad d(r)^{-2}\le -k_N'(r)\le C d(r)^{-2}.
\tag{4}
\]
Indeed $|\cot v|\le1/\min(v,\pi-v)$ and $\sin v$ lies between $2\min(v,\pi-v)/\pi$ and $\min(v,\pi-v)$ for $0<v<\pi$.

For one oriented ordered pair, take the same lift choice for the pair gaps $r=y_i-y_j\pmod N\in(0,N)$, $\widetilde r=\phi_N(y_i)-\phi_N(y_j)\pmod N\in(0,N)$ and $r'=x_i-x_j\pmod N\in(0,N)$. The orientation is preserved, so $a=r'-\widetilde r=d_i-d_j$. Put $d=d(\widetilde r)$ and $p=(\phi_N'(y_i)+\phi_N'(y_j))/2$. Degree one and the first derivative error imply
\[
 |\widetilde r-r|\le \delta_N d(r),\qquad (1-\delta_N)d(r)\le d\le(1+\delta_N)d(r).
\tag{5}
\]
The first bound holds via the oriented gap if $r\le N/2$ and via its complementary gap otherwise. All intermediate gaps between $r,\widetilde r$ stay away from the circular poles by a comparable distance when $\delta_N\le1/4$. Thus (4)-(5) give
\[
 |k_N(\widetilde r)-p k_N(r)|\le C\delta_N/d.
\tag{6}
\]
There is a stronger dissipative inequality than a crude singular drift bound. Integrate the lower bound on $-k_N'$ between $\widetilde r$ and $r'$; the distance to the nearest pole at an intermediate offset $u$ is at most $d+|u|$ by the 1-Lipschitz distance function. It follows that
\[
 a\,[k_N(r')-k_N(\widetilde r)]\le -\frac{|a|^2}{d(d+|a|)}.
\tag{7}
\]
Consequently the principal transformed pair term is bounded above by an absolute $C\delta_N^2$:
\[
 a[k_N(r')-p k_N(r)]\le -\frac{q^2}{1+q}+C\delta_N q\le C'\delta_N^2,
 \qquad q=|a|/d.
\tag{8}
\]
To check the last inequality algebraically, let $e=C\delta_N\le1/2$. Multiply by $1+q$: $-q^2+eq(1+q)=-(1-e)q^2+eq\le e^2/2$ by $eq\le(q^2+e^2)/2$. Divide by $1+q\ge1$. This bound is uniform even if either of the two systems has arbitrarily small gaps.

Apply Itô to $d_i=x_i-\phi_N(y_i)$ under synchronous Brownian driving. Its noise is $(1-\phi_N'(y_i))dB_i$, and its drift is
\[
 \sum_{j\ne i}\big[k_N(x_i-x_j)-\phi_N'(y_i)k_N(y_i-y_j)\big]-\tfrac12\phi_N''(y_i).
\]
The pair contribution after summing $d_i$ times this drift (one unordered pair) is exactly
\[
 (d_i-d_j)[k_N(r')-p k_N(r)]
 -\frac{d_i+d_j}{2}[\phi_N'(y_i)-\phi_N'(y_j)]k_N(r).
\tag{9}
\]
The first term obeys (8). For the second, periodicity and the second derivative bound give $|\phi_N'(y_i)-\phi_N'(y_j)|\le B_Nd(r)$. Use (4) to bound its absolute value by $C B_N(|d_i|+|d_j|)$. Hence the complete transformed pair drift in normalized squared-distance energy has upper bound $C N\delta_N^2+C NB_N\sqrt{N^{-1}\sum d_i^2}$. The single-particle Itô correction contributes at most $B_N\sqrt{N^{-1}\sum d_i^2}$ and the quadratic noise at most $\delta_N^2$. Young's inequality therefore bounds the total drift by
\[
 C\left[\frac1N\sum_i d_i^2+N\delta_N^2+(NB_N)^2\right].
\tag{10}
\]
Localize in the noncollision SDE at finite $N$ so that the martingale has zero expectation. The pathwise pair estimate does not depend on the localization radius. Gronwall with zero initial discrepancy proves (3) after removing localization by Fatou; for example stop simultaneously when total displacement exceeds a finite bound or any gap is below a positive threshold, then let the displacement bound tend to infinity and gap threshold to zero, since the noncolliding continuous finite configuration on a fixed compact time interval is almost surely bounded with positive minimum pair gap. For the stopped process the drift bound applies up to stopping, and the nonnegative energy can be kept constant afterwards for the same integral upper bound. No uniform-in-$N$ noncollision estimate is needed.

## 3. Transfer of rooted local observables despite large absolute shifts

At each fixed unfolded time the periodic rooted local point process is formed from the $N$ labels and an independent uniform origin on the length-$N$ circle. For any smooth compact test $f$, use a single root for $x(s)$ and $\phi_N(y(s))$. Periodization integration gives
\[
 E_{\theta,B}\left[\left|\langle f,\Xi_x\rangle-\langle f,\Xi_{\phi(y)}\rangle\right|\right]
 \le\frac{\|f'\|_1}{N}\sum_i E|d_i(s)|
 \le\|f'\|_1\sqrt{E[N^{-1}\sum_i|d_i(s)|^2]}.
\tag{11}
\]
This uses the real lift differences, so no shortest-arc ambiguity matters. For $f\ge0$, bounded Laplace expectations have the same bound.

Independently, compare the rooted process of $\phi_N(y)$ to that of $y$ for any deterministic spectrum, or after conditioning on $y(s)$. Change root $\alpha=\phi_N(\beta)$; the density changes from the uniform one by at most $\delta_N$. For a compact test supported in $[-R,R]$, the relative difference $\phi_N(y_i+\ell N)-\phi_N(\beta)$ differs from $y_i-\beta+\ell N$ by at most $\delta_N |y_i-\beta+\ell N|$. If either relative displacement is in the support, the original one has magnitude at most $2R$ for $\delta_N\le1/2$. Thus the integrated total error after root change is $O_f(\delta_N)$ by exact intensity one of the uniform-root configurations (sum of first moments), including the density factor contribution for bounded Laplace tests. No count UI or uniform spacing is required. With (3),(11), this proves the weak common-origin stability claim at every fixed $s\in[0,S]$, uniformly in that time interval for each fixed test.

### Actual native Möbius-centered heat transfer

The bounded-observable stability just proved extends to starts with repeated eigenangles: approximate the deterministic multiset by distinct configurations at a fixed $N$, deform those by the same smooth map, use the uniform-in-spacing estimate (3)--(11), and pass to the limit by continuity of the finite group Brownian semigroup on bounded continuous class functions. The rooted Laplace observables for smooth compact tests are such continuous functions. At fixed $N$ this passage requires no assertion of a jointly labelled singular entrance process.

There is an actual native application. The literal fixed map has the exact fixed-time trace bounds $p_1,p_2=O(1)$. Therefore its Möbius centering $\Pi(U_N)=M_{w_N}(U_N)$ from FLOW-009, with $M_w(z)=(z-w)/(1-\bar w z)$, has $|w_N|\le8|p_1|/N=O(N^{-1})$ for all sufficiently large odd $N$. The increasing angular lift has derivative $(1-|w|^2)/|1-\bar w e^{it}|^2$, so its first derivative error and second angular derivative are $O(|w|)$ when $|w|\le1/2$ by direct differentiation. Passing to the unfolded lift divides the second derivative by $N/(2\pi)$. Thus 
\[
 \delta_N=O(N^{-1}),\qquad B_N=O(N^{-2}),\qquad
 |P_{4\pi^2s/N}\Phi_{N,f}(U_N)-P_{4\pi^2s/N}\Phi_{N,f}(\Pi(U_N))|=O_{f,S}(N^{-1/2}),
 \quad 0\le s\le S .
\tag{11a}
\]
Here $\Phi_{N,f}$ is the original uniform-origin local Laplace test. This is a genuine literal-native fixed-microscopic-time centering transfer, not commutation of Brownian evolution with the Möbius map at the matrix-law level. It does not supply the desired heated Sine₂ law or unbounded pair statistics. The original FLOW-014 slow-time result expressly did not assume such commutation.

## 4. Exact fixed-time clock kernel and persistent density harmonics

For odd $N=2L+1$, take the deterministic regular clock, initial angles $2\pi j/N$; a common rotation gives the same rooted law. For distinct starts, the arbitrary-start circular beta-two heat kernel of FLOW-014, formula U6, has with respect to normalized Haar angular measure the centered occupied frequencies $\ell=-L,\ldots,L$ and Gaussian weights $e^{-t m^2/(2N)}$ for integer $m$. That formula uses the external Kieburg--Li--Zhang--Forrester kernel (arXiv:2012.11993v2, Proposition 12, Theorem 7(3), Proposition 21, as verified in FLOW-014). For the clock the Vandermonde inverse is exactly the discrete Fourier inverse: the interpolation coefficient vanishes unless $m+\ell\equiv0\pmod N$. At microscopic time $t=4\pi^2 s/N$, in unfolded coordinates with respect to $dx$, this yields exactly
\[
 K_{N,s}(x,y)=\frac1N\sum_{\ell=-L}^L\sum_{r\in\mathbb Z}
 e^{-2\pi ir y}e^{-2\pi^2s(r^2+2r\ell/N)}e^{2\pi i(\ell/N)(x-y)}.
\tag{12}
\]
Here the sign of the integer winding was chosen by writing the free Fourier index as $m=-\ell-rN$; all windings are retained. The kernel is periodic under the simultaneous unit translation $(x,y)\mapsto(x+1,y+1)$.

For each fixed $s>0$, (12) converges uniformly on compact sets by Riemann sums and the uniform bound $\sum_r e^{-2\pi^2s(r^2-|r|)}<\infty$ to
\[
 K_s(x,y)=\sum_{r\in\mathbb Z} e^{-2\pi ir y}e^{-2\pi^2s r^2}
 \int_{-1/2}^{1/2} e^{2\pi i v(x-y)}e^{-4\pi^2s r v}\,dv.
\tag{13}
\]
A uniform common origin on the length-$N$ circle reduces exactly to a uniform shift $u\in[0,1)$ for this kernel. On every fixed compact window the kernels are uniformly bounded, including shifts $u\in[0,1]$. The Fredholm inclusion--exclusion expansions therefore converge uniformly dominated: the determinant of a $k\times k$ matrix with entries bounded by $C_s$ has magnitude at most $k^{k/2} C_s^k$ by Hadamard, and the resulting series with factor $1/k!$ converges. Thus the actual heated rooted clock laws converge to the mixture over the uniform shift of the determinantal law specified by (13). This can be understood directly through the limit of nonnegative finite-N Laplace functionals and exact intensity tightness; no separate existence claim for an arbitrary non-Hermitian kernel is needed. The same compact uniform bound permits factorial count generating functions for all fixed compact intervals and fixed exponential parameter, so the limiting factorial moment measures are given by the corresponding kernel determinants. Equivalently convergence of the determinant generating polynomials by the same Hadamard bound gives uniform local exponential moments and hence the indicated moment limits. In particular these are true pair intensities of the limiting rooted law, not just finite-N unbounded-statistic anomalies.

On the diagonal, evaluate the integral in (13):
\[
 \rho_s(x)=1+2\sum_{r\ge1}a_r(s)\cos(2\pi r x),\qquad
 a_r(s)=e^{-2\pi^2s r^2}\frac{\sinh(2\pi^2s r)}{2\pi^2s r}>0.
\tag{14}
\]
The uniform shift makes the first intensity one, but does not erase the conditional density harmonics. In particular the first Bragg coefficient is exactly
\[
 a_1(s)=\frac{1-e^{-4\pi^2s}}{4\pi^2s},
\tag{15}
\]
which decays only as $1/(4\pi^2s)$ at large microscopic times and is never zero at a finite positive time.

Integration by parts in $v$ in each term of (13), bounding the boundary terms and the derivative of $e^{-4\pi^2srv}$, gives uniformly in $x,y$
\[
 |K_s(x,y)|\le C_s/(1+|x-y|).
\tag{16}
\]
Indeed the bound for $|x-y|\ge1$ is $C(1+s|r|)e^{2\pi^2s|r|}/|x-y|$ before multiplying $e^{-2\pi^2s r^2}$, a summable series. The averaged two-point intensity of the rooted limit is
\[
 \rho_{2,s}^{\rm root}(x,y)=1+2\sum_{r\ge1}a_r(s)^2\cos(2\pi r(x-y))
 -\int_0^1 K_s(x+u,y+u)K_s(y+u,x+u)\,du .
\tag{17}
\]
At integer separations tending to infinity the last term vanishes by (16) and the cosine terms equal one, so the pair intensity tends to $1+2\sum_{r\ge1}a_r(s)^2>1$. The Sine₂ pair intensity at nonzero integer separations is exactly one. Thus at a sufficiently large **fixed** integer separation these continuous pair densities differ, giving a difference of expected count products on two disjoint compact windows. The limiting mixtures have finite local moments as proved above, hence their laws are unequal. As bounded local Laplace functionals determine point-process laws, the weak fixed-time clock-start limit is not Sine₂ at any finite $s>0$. This proof of persistent Bragg memory does not use a retrospective uniqueness theorem; it directly evaluates the heated comparator kernel.

## 5. Exact literal-native-prefix crystal with persistent fixed-time heat memory

For the actual frozen BGS unitary $U_N=e^{iN10^{-80}A_N}M_N$ on the simple odd tower, denote its actual complex traces by $p_m$. The native short exponential trace envelope gives fixed constants $a>1,C$ and $|p_m|\le C a^m$. Take $H=\lfloor c_0\log N\rfloor$ with small positive $c_0$, so $\max_{m\le H}|p_m|\le C N^\varepsilon$ for a fixed $0<\varepsilon<1/2$. Use the exact low-clock surgery theorem `exact_low_trace_surgery_and_sharp_discriminant_energy_indistinguishability.md`, displayed (1)-(2), from a regular $N$-clock first rotated to match the literal determinant, fitting exactly the target $p_m$ through $H$. Its real trigonometric diffeomorphism in turns is $\Phi(t)=t+u(t)/N$, with degree of $u$ at most $H$ and coefficient bounds derived in that source from the Banach fixed-point inverse. In particular its derivative perturbation is $O(H^2 N^\varepsilon/N)$ and $\|u''\|_\infty=O(H^3N^\varepsilon)$ by the explicit trigonometric coefficients. The unfolded diffeomorphism is $\phi_N(x)=N\Phi(x/N)=x+u(x/N)$, so
\[
 \delta_N=O(H^2 N^{-1+\varepsilon}),\qquad B_N=O(H^3 N^{-2+\varepsilon}).
\tag{18}
\]
Both requirements of (3) follow. Its discriminant deficit is $o(N)$ by the exact surgery formula (from the zero-deficit clock it adds $\sum_{m\le H}|p_m|^2/m+O(H^6 W^3/N)=o(N)$ with $W=O(N^\varepsilon)$). The simple comparison angles may be realized in the true native eigenbasis if desired; the **operator is not the native fixed unitary**. It preserves determinant, the actual consecutive complex short prefix, the normalized low Gram moment data, and this zero normalized discriminant deficit.

By (3),(11),(18) and the slow-diffeomorphism transfer, the fixed microscopic heat local laws of this comparison converge to exactly the rooted clock heat law of (13). In particular they fail Sine₂ for every fixed $s>0$, although the comparator satisfies that native short trace prefix and strong smooth-spacing/Gram geometry. The fixed heat memory is quantitatively visible in (15),(17). This is an obstruction to deriving actual fixed microscopic heat universality from the established short trace envelope or even imposing the special small-discriminant and slow crystal geometry; it is not itself a counterexample to the literal map. In particular the prior slow time relaxation $N t_N\to\infty$ is consistent with this result, since the persistent coefficient in (15) then tends to zero.

There is a positive methodological consequence of (3): if the actual native spectrum can be related to a heat-solvable reference by a degree-one smooth angular deformation with the indicated derivative scale, it is enough to evaluate the reference at fixed microscopic time (common-origin and bounded tests). The established native macroscopic discrepancy estimates and short traces do not produce such a deformation to a Sine-like reference; they also do not establish the fixed-time noisy Sine₂ required by the retrospective theorem. The actual heated local law and original BGS/J₂ remain open. No priority claim is made for the finite Dyson radial generator, arbitrary-start heat kernel, ordinary Fourier clock interpolation, or low trace surgery inputs. The new constituents are the singular pairwise slow-diffeomorphism stability, the resulting exact-native-prefix fixed-time transfer, and explicit persistent Bragg diagnostic in this application.

## 6. Further actual heat inputs: weak phase windows and the low-charge interpolation shoulder

### Synchronous weak transfer of actual generator-phase windows

As a special case of the pair drift calculation with the identity deformation, if two starting configurations are matched by cyclic ordered lifts, synchronous Dyson evolution never increases the sum of squared unfolded matched distances. The Brownian noise then cancels exactly, and the difference drift energy is a sum of the nonpositive pair terms $(r'-r)(k_N(r')-k_N(r))$. Thus the weak rooted Laplace difference bound (11) holds at any later time with the initial RMS in place of its evolved value. Repeated starts can again be handled for the bounded observable by approximation at fixed dimension.

For the actual diagonal generator-phase family of TRACE-1978, the established eigenangle velocity estimate gives, for independent mean-zero diagonal phases with amplitude $b_N/N$, $b_N=o(\sqrt{\log N})$, a matched expected unfolded RMS after removing their common scalar shift tending to zero. This uses the same cyclic ordered matching: along each local spectral cut, order the eigenvalues of the Hermitian logarithm, and concatenate cuts by their cyclic order at the endpoint. A common scalar shift remains a common rotation of the heated law, and is absorbed by the same uniform root. It follows that the actual annealed small generator-phase-window local Laplace law agrees asymptotically with the literal family also **after** fixed microscopic Dyson heat, with the same bound from the previously proved RMS transfer. This permits combining a justified small physical phase window with the new retrospective heat route; it does not prove a heat limit for that window. In particular these phase windows do not randomize generic long word occupations: for independent centered phases with absolute value at most $b_N/N$ and integer occupation difference array $\Delta n_i$,
\[
 \left|E e^{i\sum_i\Delta n_i D_i}-1\right|
 \le\tfrac12 E|\sum_i\Delta n_iD_i|^2\le\frac{b_N^2}{2N^2}\sum_i\Delta n_i^2 .
\]
Thus when the difference-square sum is $O(N)$ at a Heisenberg clock, this multiplier is $1+o(1)$, not a full independent-phase dephasing. The remaining highly oscillatory signed calendar estimates are not eliminated by the allowable weak-transfer window.

### Exact native low-charge shoulder of the arbitrary-start heat kernel

There is also a direct kernel reduction on simple native dimensions, uniformly in any nonnegative heat time. Write the actual monic secular polynomial in the eigenvalue variable as
\[
 P(z)=z^N+a_1z^{N-1}+\cdots+a_N,\qquad
 (1+a_1 u+\cdots+a_N u^N)^{-1}=\sum_{r\ge0}h_r u^r.
\]
The exact native short complex trace bound $|p_m|\le C a^m$ gives a fixed $0<\rho<1/a$ and $C_0$ with $|a_d|,|h_d|\le C_0\rho^{-d}$ through any chosen short consecutive prefix $d\le K$. Indeed at coefficient order $d$, the determinant and reciprocal are the formal exponentials of $\mp\sum_{m=1}^d p_m u^m/m$; on $|u|=\rho$ the absolute value of these truncated exponentials is uniformly bounded, and Cauchy's coefficient bound applies. No polynomial estimate beyond the known short prefix is used.

Using the general Fourier Lagrange kernel U6 of FLOW-014, let $B=\{-L,\ldots,L\}$, $N=2L+1$. At Fourier input $q\in\mathbb Z$, the interpolation coefficients $C_{\ell,q}$ are those of the unique Laurent polynomial $\sum_{\ell\in B} C_{\ell,q} z^\ell$ agreeing with $z^q$ at all actual nodes. For $q\in B$ they are exactly $\delta_{\ell,q}$, giving the universal occupied-band projector. The unfolded kernel at normalized group time $t$ has each coefficient multiplied by $N^{-1}e^{-t(q^2-\ell^2)/(2N)}$. For $q>L$, multiply the interpolant by $z^L$ and write $q+L=N+u$, $u\ge0$, $j=\ell+L$. The ordinary interpolation polynomial is the remainder of $z^{N+u}$ modulo $P(z)$; its quotient is $\sum_{r=0}^{u}h_r z^{u-r}$. At coefficient $j$, let $d=q-\ell=N+u-j$, so $d>u$. Polynomial division gives the exact low-charge formula
\[
 C_{\ell,q}=-\sum_{r=0}^{u}h_r a_{d-r},\qquad
 |C_{\ell,q}|\le C_0^2 d\rho^{-d}\quad(d\le K).
\]
For $q<-L$, replace the spectrum by its inverse and conjugate the analogous interpolation problem; the same absolute bound holds for $d=|q-\ell|$. There are at most $2d$ off-band pairs with that difference, and their heat multiplier has magnitude at most one since $|q|>L\ge|\ell|$. Therefore the **actual unfolded heat kernel component with $0<|q-\ell|\le K$ outside the occupied band** has uniform supremum bound
\[
 \frac{C}{N}\sum_{d\le K}d^2\rho^{-d}\le C_1K^2\rho^{-K}/N=o(1)
\]
for $K=\lfloor c\log N\rfloor$ with $c\log(1/\rho)<1$. On any fixed compact window of total length $R$, its trace norm is bounded by the same quantity times $R$, since each Fourier summand is rank one there and its two $L^2$ norms are at most $\sqrt R$. This is a true native all-heat-time off-band shoulder estimate (also for the finite selected terms at zero heat time). It removes only differences up to the logarithmic cutoff; the higher-charge interpolation coefficients and all their signed Fredholm contractions at fixed microscopic heat are not evaluated. No Fredholm comparison with the full kernel is asserted merely from the small shoulder, since the rest of the non-Hermitian kernel need not have a bounded trace norm.
