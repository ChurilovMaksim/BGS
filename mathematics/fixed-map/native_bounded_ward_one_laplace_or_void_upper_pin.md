# Entirely bounded weak-Sine₂ criterion from one Laplace (or void) upper pin and bounded marked Ward

**Status.** A new strict-convex density pin strengthening the weak conclusion of `native_bounded_positive_ward_mixture_and_one_pair_abel_pin.md` (source SHA 1ca6c95fdc85743e0674967d29721f576584b62e0b3058c0edb7b591ead778a2). Under its bounded marked Ward tests, every local weak limit is a sine density mixture even if microscopic intensity has been lost. The present theorem pins that mixture to unit density using **one bounded** scalar Laplace upper condition, or one fixed interval void upper condition. No unbounded count moment, Abel pair/cube cap, macro density criterion, or first-count UI is needed anywhere for this weak-law conclusion. The ordinary pair/canonical unbounded statistics still require their own UI or one of the positive moment pins. The actual native bounded marked Ward limits and the one actual Laplace/void upper bound remain open. No priority claim is made for DPP determinant identities, Janossy densities or general point-process void convexity; the frequency-dual strictly convex Laplace density pin and its use after the screened Ward classification are the present subject.

## 1. Statement

For the true $N$-labelled unfolded periodic spectrum at one origin (deterministic or annealed with independent origin), assume all the fixed bounded positive Poisson marked screened Ward tests of (2) in the mixture companion tend to zero. Let $h$ be any bounded nonnegative continuous real function of compact support on the line, not identically zero; alternatively let $h=t h_a$, $t,a>0$, with $h_a(x)=2a/(a^2+4\pi^2 x^2)$ and on the finite circle use its **true normalized positive circular Poisson kernel** at radius $e^{-a/N}$ in place of the periodized line kernel (they coincide by the cotangent sum). More generally a continuous $h$ bounded by $C(1+|x|)^{-2}$ can be used, with its periodization and the same tail argument. Write
\[
 \mathcal L_N(h)=E\exp[-\langle h,\xi_N\rangle],\qquad
 \mathcal L_{\mathrm{Sine}_2}(h)=E_{\mathrm{Sine}_2}\exp[-\langle h,\xi\rangle].       \tag{1}
\]
For periodic kernels in the second alternative the statistic is over one period, equivalently over its periodic lift with the underlying line test. Then it suffices to prove just **one** upper inequality
\[
                  \limsup_{N\to\infty}\mathcal L_N(h)
                                      \le \mathcal L_{\mathrm{Sine}_2}(h).            \tag{2}
\]
The full weak local law along the dimension sequence is then Sine₂. The analogous statement holds when (2) is replaced by one fixed interval of positive length $\ell$ and its true uniform-origin void probability upper benchmark,
\[
              \limsup_N P_N[\xi_N([0,\ell])=0]
                         \le P_{\mathrm{Sine}_2}[\xi([0,\ell])=0].                  \tag{3}
\]
No sequence of all Laplace functions or all void lengths is required. In particular with $h=t h_a$ the additional pin is literally **one bounded scalar expectation of the same positive Poisson field** as the marked test hierarchy, $E e^{-t X_{a,N}}$. This is an entirely bounded weak-law route even when rare high-count defects make every stronger positive moment diverge. For a cube/pair-moment upper pin which additionally implies square-count UI, use the previous companions instead. Weak proof in the actual small phase ensemble transfers to the physical pin via TRACE-1953 as in the actual marked-transfer companion; this no longer requires even one unbounded moment in that ensemble.

## 2. Strictly convex decreasing density response for any nonzero bounded Laplace test

Let $\mathrm{Sine}_{2,d}$ be the density-$d$ sine process for $d\ge0$, with the vacuum at $d=0$. Define
\[
                      F_h(d)=E_{\mathrm{Sine}_{2,d}}e^{-\langle h,\xi\rangle}.       \tag{4}
\]
We show that $F_h$ is strictly decreasing and strictly convex on $[0,\infty)$. Put $b(x)=1-e^{-h(x)}$. Then $b\ge0$, $b\in L^1(\mathbb R)$, has positive integral and $b_*:=\sup b<1$, since $h$ is nonzero, bounded, and continuous with the stated decay or compact support. The density-$d$ sine kernel is the Fourier projection $P_d$ onto $\{\xi:|\xi|\le d/2\}$, using convention $e^{-2\pi i x\xi}$. The usual DPP Laplace determinant is
\[
             F_h(d)=\det(I-\sqrt b\,P_d\,\sqrt b).                   \tag{5}
\]
One can obtain (5) directly from the defining determinant correlation functions by expanding $\prod_j(1-b(x_j))$ in inclusion-exclusion and using the absolutely convergent Fredholm series (bound the $k$th absolute integral by $(d\int b)^k/k!$ by Hadamard). Thus it is valid also for the specified noncompact integrable test.

Factor (5) as $I-TT^*$, where $T:L^2([-d/2,d/2])\to L^2(\mathbb R)$ is the inverse Fourier transform of the band function followed by multiplication by $\sqrt b$. This operator is Hilbert–Schmidt, with squared norm exactly $d\int b$. The nonzero eigenvalues of $TT^*$ and $T^*T$ agree with multiplicities, so equality of their Fredholm products gives the exact dual formula
\[
 F_h(d)=\det_{L^2([-d/2,d/2])}(I-K_{b,d}),\qquad
 K_{b,d}(\xi,\eta)=\widehat b(\xi-\eta).                            \tag{6}
\]
(The opposite Fourier sign convention throughout gives the reflected kernel and the same determinant.) The full convolution operator $K_b$ on $L^2(\mathbb R)$ is a Hermitian positive contraction, with Fourier multiplier the reflection of $b$ according to convention and norm at most $b_*<1$. Every bounded-interval compression is trace class: the same Hilbert–Schmidt factorization as in (6) gives trace equal to interval length times $\int b$. By the standard DPP existence theorem, it is the kernel of a stationary determinantal process $\Pi_b$ on the *frequency line*: translation invariance of the kernel and uniqueness imply stationarity. Its void probability on an interval of length $d$ is (6), by the defining correlation determinant series. Thus
\[
                     F_h(d)=\Pr_{\Pi_b}\{\Pi_b([0,d])=0\}.           \tag{7}
\]
This is the key interpretation: the dependence of a real-space Laplace functional on **density** is the dependence of a dual stationary void probability on **interval length**.

For exact external scope use A. Soshnikov, *Determinantal random point fields*, Russian Math. Surveys 55(5) (2000), 923–975, DOI 10.1070/RM2000v055n05ABEH000321, pinned [arXiv:math/0002099v4](https://arxiv.org/pdf/math/0002099v4), §1 Theorem 3, printed p.13 (PDF index 12), for Hermitian locally trace-class positive-contraction existence/uniqueness; eqs. (1.35)–(1.36), same page, with Janossy interpretation on printed p.14 (PDF index 13), for the finite-volume Janossy formula. The source also credits Macchi and Daley–Vere-Jones for the formula. These are exact formulations already present as additional uses of `EXT-SOSH-2000` in the maintained registry; the new application is to the Fourier multiplier $b=1-e^{-h}$ rather than the original sine projection. All strictness and Fourier-density duality arguments below are internal.

For strictness we show that the dual process has positive probability of **exactly** one prescribed particle in each of any collection of pairwise disjoint nonempty open subintervals of a bounded interval $I$, and no other particle in $I$. Indeed for distinct real coordinates $x_1,\ldots,x_k$, the matrix $[\widehat b(x_i-x_j)]$ is strictly positive definite: for any nonzero complex coefficient vector its quadratic form is
\[
                 \int b(t)\left|\sum_j c_j e^{2\pi i t x_j}\right|^2 dt>0.          \tag{8}
\]
A nonzero finite exponential polynomial with distinct exponents is an entire function not identically zero, by e.g. its first $k$ derivatives at zero and the Vandermonde determinant; its real zero set is discrete unless the function is zero identically. Since $b$ is positive on a set of positive Lebesgue measure, strict positivity follows. For the finite interval $I$, $K_{b,I}$ has norm $<1$ and trace class, so $V_I=\det(I-K_{b,I})>0$. Its Janossy kernel $L_I=K_{b,I}(I-K_{b,I})^{-1}=K_{b,I}+K_{b,I}^2+\cdots$ has a continuous kernel: $K_b$ is continuous by $L^1$ integrability of $b$, and for powers $n\ge2$ uniform convergence follows from $|K_I^n(x,y)|\le\|K_I(\cdot,x)\|_2\|K_I(\cdot,y)\|_2\|K_I\|^{n-2}$, uniformly on the bounded interval. On any finite list of interior points, each added power matrix is PSD by the representation as the Gram of sections of $K_I$ with the positive operator $K_I^{n-2}$ between. Thus $[L_I(x_i,x_j)]$ is strictly positive definite by (8). The Janossy density $V_I\det[L_I(x_i,x_j)]>0$ for every list of distinct interior coordinates, so integrating over the prescribed disjoint subintervals proves the asserted event positivity. This also supplies strictness for arbitrarily short intervals; no uniform lower probability is asserted.

For a stationary point process and $d\ge\epsilon>0$, divide an interval of total length $d+\epsilon$ into a left strip $A$ of length $\epsilon$, a core $C$ of length $d-\epsilon$, and a right strip $B$ of length $\epsilon$. Void probabilities give the exact second difference identity
\[
 F_h(d-\epsilon)-2F_h(d)+F_h(d+\epsilon)
    = \Pr_{\Pi_b}(C\text{ empty}, A\text{ occupied}, B\text{ occupied})>0 .           \tag{9}
\]
The equality is just inclusion-exclusion of the two strip-empty events on the core-empty event, using stationarity of the two adjacent length-$d$ unions. Endpoints are null because the intensity is absolutely continuous. Strict positivity follows by the above Janossy event of one particle in each strip and no other in their union, also when the core has zero length. Monotonicity is similarly strict: for $0\le d<d+s$ the difference is the probability that the initial length-$d$ interval is empty and its adjacent length-$s$ strip occupied; the one-particle Janossy event is positive. At $d=0$ the void probability is one. Continuity in $d$ follows since changing interval length by $s$ changes the void event with probability at most the expected number of strip particles, namely $(\int b)|s|$. Thus strict midpoint convexity (9) yields strict convexity throughout $[0,\infty)$: continuity gives convexity, and equality on any nontrivial chord would make the function affine on that interval, contradicting its strictly positive midpoint second difference. This proves the claimed properties of $F_h$.

## 3. Pinning the density mixture with only bounded observations

By the companion mixture theorem, every subsequential weak limit $P$ of $P_N$ is $\int\mathrm{Sine}_{2,d}\sigma(dd)$ with mean density $ED\le1$ (where $D\sim\sigma$). For compact $h$, $\mathcal L_N(h)\to E_Pe^{-\langle h,\xi\rangle}$ along the subsequence by bounded vague-continuity. For the positive Poisson test, the positive field convergence argument of that theorem (uniform expectation tail, using only exact intensity) gives the same conclusion for the corresponding bounded exponential. Likewise for the stated decaying continuous extensions. Under (2), strict convexity and monotonicity of the **frequency-dual void density response** prove
\[
             F_h(1)\le F_h(ED)\le E F_h(D)=E_Pe^{-\langle h,\xi\rangle}\le F_h(1).                   \tag{10}
\]
All inequalities are equalities. Since $ED\le1$ and the function strictly decreases, $ED=1$; strict Jensen equality for a strictly convex function on its convex domain with finite first moment then gives $D=1$ almost surely. One can justify strict equality directly by choosing a real threshold separating two positive-mass parts of any nonconstant $D$, applying ordinary Jensen conditionally on each part and then strict convexity on their distinct conditional means. Thus $P=\mathrm{Sine}_2$. No prelimit intensity preservation or count bound has been used: both come from the bounded one-test upper pin combined with the mixture classification. The subsequential argument gives the full sequence weak limit. It also shows the actual scalar pin converges to equality if (2) holds.

For the direct void alternative (3), the response at density $d$ is the unit-intensity sine void probability on an interval of length $d\ell$. It has the same strictly decreasing/convex property by (9) and the standard sine projection Janossy argument: its bounded-interval compression has norm strictly below one (a nonzero Fourier-bandlimited function cannot also be supported in a bounded interval, by analyticity), and the sine kernel matrices at distinct points are strictly positive definite by (8) with multiplier $1_{[-1/2,1/2]}$. On bounded intervals compactness ensures norm one would give an eigenfunction and contradict that support argument. Thus the same one- and two-strip events are strictly positive. In every subsequential stationary limit, deterministic endpoints are unoccupied almost surely by its finite intensity measure, so the void event at fixed $\ell$ is a continuity event for vague convergence of locally finite counting measures. Apply (10) with this void response; again the full weak law follows. This argument also allows a sharp-edged void test without having to require a bounded smooth $h$ to approximate it uniformly in a rare-cluster prelimit law.

## 4. Physical meaning and exact limitation

One scalar upper pin in (2) or (3) is a genuinely bounded test: for $h=t h_a$ it is an expectation of $e^{-t X_{a,N}}$ of exactly the same true positive Poisson field entering the previously derived native marked Ward hierarchy. It requires neither convergence of $E X_{a,N}^2$ nor its third moment; rare high-count defects may increase those means without affecting this pin. The argument does not say the pin follows from stationarity or the native logarithmic trace estimates (the deterministic clock and density-mixture examples warn against such substitutions). The missing finite work is to evaluate the actual mixed marked residuals and obtain just one such scalar upper inequality. The conditional implications for **weak** BGS are now entirely bounded; the canonical unbounded pair value still needs the positive pair/cube moment pins or some independent ordinary-square UI. No claim is made that bounded weak convergence itself implies those unbounded tests, and no external frequency-DPP model is asserted for the physical spectrum: the dual process in (7) exists only as a tool computing the reference density response. All randomization of the physical finite spectra remains the one common origin or, for the already justified auxiliary phase-transfer route, the independent small physical phase experiment.
