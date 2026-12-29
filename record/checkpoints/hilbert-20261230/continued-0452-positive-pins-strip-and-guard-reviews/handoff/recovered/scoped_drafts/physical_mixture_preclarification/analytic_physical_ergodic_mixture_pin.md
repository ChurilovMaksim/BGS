# Analytic de-averaging from a separated scalar coupling ensemble to every pin

**Theorem.** Let $U_N$ be any deterministic unitary matrices of dimension $N\to\infty$ (along any subsequence), $A_N=A_N^*$ with $\sup_N\|A_N\|\le L<\infty$, and set $U_N(h)=\exp(ihA_N/N)U_N$ for real $h$. For each $h$, let $P_{N,h}$ be the law of the unfolded spectrum relative to one uniform continuous origin, with periodic lifts. Fix any probability $\eta$ on the real *physical parameter* $h$ whose support has a finite accumulation point. If
\[
                    \int P_{N,h}\,d\eta(h)\Rightarrow P,
\tag{1}
\]
where $P$ is a translation-ergodic stationary point-process law, then $P_{N,h_N}\Rightarrow P$ for **every bounded moving deterministic parameter $h_N$**, equivalently locally uniformly on the whole real axis in any metric for weak convergence. The support may be purely atomic, and may be separated from zero by an arbitrarily large fixed gap. No quantitative rate, count uniform integrability, factorial moment convergence, parameter density, or eigenvector assumptions are needed. In particular with $P=\mathrm{Sine}_2$ a single fixed positive physical mixture of weak point laws (even outside a full excluded neighborhood of the literal pin) suffices for weak Sine2 at that pin. This is a general bounded-generator theorem; no RMS velocity decay, pressure estimate or measured mixture limit is assumed. The literal $h$ here is displacement $h/N^2$ of the actual kick $\tau$ when $U_N=e^{iN\tau A_N}M_N$.

## 1. Ergodic extremality gives all support parameters

Every $P_{N,h}$ is stationary with intensity identically one. They are uniformly tight in the space of locally finite counting measures: each compact-window count has expectation equal to its length. Stationarity is preserved by weak limits. Thus any restriction of the mixture (1) to a fixed Borel set of positive $\eta$ mass, with its probability normalization, also converges to $P$. Indeed subsequential limits of it and its complement exist by tightness and give a convex decomposition of the ergodic $P$; the cases of full mass or zero complement need no decomposition.

Along the unitary path $U_N(h)$ on the real line one can match eigenangles continuously, with each angle (in radians) moving at speed at most $L/N$ almost everywhere. One elementary justification is to choose a cut avoiding all eigenvalues locally in the parameter and use the analytic Hermitian logarithm there: eigenangle branches are real analytic locally by the finite-dimensional Hermitian analytic perturbation theorem and their derivative in the eigenspace is an expectation of the generator $A_N/N$ (or an eigenvalue of its compression at a crossing). Patching ordered branches across finitely many local cuts on a compact real parameter interval gives a matching of lifted angles with absolute displacement at most $L|h-h'|/N$. Equivalently one may use the standard unitary eigenangle path-length inequality. Thus unfolded matched locations have displacement at most $L|h-h'|/(2\pi)$; the same relative uniform origin is used in their coupling.

Take a nonnegative compactly supported Lipschitz $f$ and $\Phi_f(X)=\exp(-\int f\,dX)$. For real $h,h'$ at distance $\le1$, using $|e^{-u}-e^{-v}|\le|u-v|$ for nonnegative reals and integrating over one uniform origin,
\[
 |P_{N,h}\Phi_f-P_{N,h'}\Phi_f|
 \le N^{-1}\sum_{j=1}^N\int_{\mathbb R}|f(x+\delta_j)-f(x)|\,dx
 \le C_{f,L}|h-h'|,\quad |\delta_j|\le L|h-h'|/(2\pi).
\tag{2}
\]
The exact integral comes from periodic lifting and uniform translation; the last bound follows from the Lipschitz constant and bounded support enlarged by $L/(2\pi)$. For any fixed $h_*$ in the support of $\eta$, average (2) over a ball of radius $\epsilon$ about $h_*$, whose positive mass need not be bounded below as $\epsilon\downarrow0$. The normalized restricted mixture converges to $P$ by the preceding extremality argument. Let $\epsilon\downarrow0$ *after* taking the limit in $N$. The Laplace tests determine the point law, so $P_{N,h_*}\Rightarrow P$ at every support point. This does not yet propagate across a gap in the support.

## 2. Bounded analytic readouts propagate across the whole strip

Use the exact convention of `common_origin_secular_lift_and_cauchy_escape.md`: for a uniform $s\in[0,N)$, $z\in\mathbb H$, define
\[
 C_{N,s}(h,z)=e^{2\pi i(s+z)/N}U_N(h)^{-1},\qquad
 H_{N,s}(h,z)=\frac{i\pi}{N}\operatorname{Tr}[(I+C)(I-C)^{-1}],
\quad B_{N,s}(h,z)=\frac{H_{N,s}(h,z)-i\pi}{H_{N,s}(h,z)+i\pi}.
\tag{3}
\]
For real $h$ this is the finite circular score and its Cayley transform, with each pole location exactly the original unfolded spectrum. For complex $h$ the inverse is the analytic matrix inverse $U_N^{-1}\exp(-ihA_N/N)$, **not** the adjoint of the complex matrix. Hence on $|\Im h|<2\pi\Im z/L$ (all $h$ if $L=0$),
\[
 \|C\|\le\exp[(-2\pi\Im z+L|\Im h|)/N]<1.
\]
For any strict contraction $C$,
\[
 \Re[(I+C)(I-C)^{-1}]=(I-C^*)^{-1}(I-C^*C)(I-C)^{-1}>0 .
\tag{4}
\]
This is the Hermitian real part identity (check by multiplication on the left by $I-C^*$ and on the right by $I-C$). In particular $\Im H>0$ and $|B|<1$ throughout the strip, with a bound independent of $N,s$, despite possibly many almost-real poles. Each $B$ is holomorphic in $h$ there.

Fix finitely many $z_j\in\mathbb H$ and nonnegative integer exponents $p_j,q_j$. On the connected open symmetric strip $|\Im h|<2\pi\min_j\Im z_j/L$ the functions
\[
 f_N(h)=\frac1N\int_0^N\prod_j B_{N,s}(h,z_j)^{p_j}
       \overline{B_{N,s}(\bar h,z_j)}^{q_j}\,ds
\tag{5}
\]
are holomorphic and bounded by one. The reflected conjugate is holomorphic by conjugating Taylor coefficients, and integration preserves holomorphicity by Morera/dominated integration. For real $h$, (5) is precisely an ordinary mixed moment of a bounded multivariable readout of the **one** common-origin field. In particular we do not discard conjugate moments, which would generally fail to determine a complex probability law.

The prior secular-lift theorem says that if the point law has an ergodic limit $P$ of intensity $\rho$ (necessarily $0\le\rho\le1$), its entire normalized determinant ratio and its microscopic Herglotz field have a unique joint limit. The real escaping center is independent Cauchy of width $\pi(1-\rho)$, zero at full density; the rest is determined by the point configuration. Let $H_P$ denote this canonical random field (real constant in the empty case), and let $B_P$ be its Cayley transform at $i\pi$. At each $h$ in the support of $\eta$, step 1 and this theorem therefore give $f_N(h)\to c$ for the same mixed moment $c=\mathbb E\prod B_P(z_j)^{p_j}\overline{B_P(z_j)}^{q_j}$, including the possible intensity-loss case. The finite $H$ and its limiting values are finite and never $-i\pi$.

Bounded holomorphic families are normal. Any subsequence of (5) admits a further subsequence converging locally uniformly on the strip to a holomorphic function. It equals $c$ at every support point and that set has a finite real accumulation point, an interior point of the strip. The identity theorem forces the limiting function identically $c$. This proves locally uniform convergence of the entire sequence (5) on its strip. In particular at every bounded moving real $h_N$, all its mixed Cayley moments converge to those of $B_P$. Polynomials in the coordinates and their conjugates are dense in the continuous functions on the compact closed unit polydisk by Stone–Weierstrass. Thus the finite-dimensional Cayley laws converge, not merely their holomorphic moments.

## 3. Recover the point law at arbitrary moving pins

For every such sequence $h_N$, the spectra are genuine unitaries at real parameters. The general tightness part of the same prior secular theorem applies to $(X_{N,h_N},Q_{N,h_N})$ without assuming any limit. Every subsequential joint limit has upper-half-plane Herglotz field $H=i\pi-Q'/Q$ and representing point measure $X$, because $H(z)=h_0+\sum_{x\in X}[(x-z)^{-1}-x^{-1}]$ with locally uniform convergence in the upper half-plane. The latter is the stated canonical finite-density local lift, not a continuity assertion about a divergent sum. The Cayley map is continuous there. Step 2 forces the joint values of its Cayley transform on any fixed countable dense subset of $\mathbb H$ to have the same law as those of $B_P$. These values determine the holomorphic random field uniquely (the restriction map is injective Borel between standard Borel spaces and its image has Borel inverse). Invert the Cayley transform: the limiting $H$ is finite, and the law is the same as $H_P$. Finally its representing counting measure is recovered by the Herglotz inversion formula, e.g. $\pi^{-1}\int f(u)\Im H(u+iy)du\to\int f\,dX$ for continuous compactly supported $f$ as $y\downarrow0$. Consequently the point law of every subsequential limit is $P$. This proves the theorem, including uniformity on bounded real parameter sets by the sequential characterization. Conversely if all bounded moving parameters converge to $P$, then pointwise convergence and bounded dominated integration give (1) for every fixed probability $\eta$.

## 4. Even some discrete exterior ensembles without finite accumulation suffice

The support hypothesis in the theorem may be replaced by the following stronger uniqueness criterion: there exist $a>0$ and distinct real support points $h_j$ such that
\[
                   \sum_j e^{-\pi |h_j|/(2a)}=\infty .                    \tag{6}
\]
This permits, for example, any fixed $R>0$ and positive summable probability weights on the entirely one-sided sequence $h_j=R+\log(j+1)$, with $a\ge\pi/2$. In (5) now first restrict the field probes to $\Im z_j>aL/(2\pi)$. The functions are bounded holomorphic on $|\Im h|<a$ as before. Map that strip conformally to the unit disk by $w=\tanh(\pi h/(4a))$. A nonzero bounded holomorphic function in the disk has zeros satisfying $\sum_j(1-|w_j|)<\infty$: divide out a possible zero at the center and apply Jensen's formula on radii tending to one, then use $-\log |w_j|\ge1-|w_j|$. For the real points $h_j$, $1-|w_j|\asymp e^{-\pi|h_j|/(2a)}$ at infinity. Thus (6) forces every subsequential holomorphic limit of $f_N-c$ to vanish identically, exactly as with a finite accumulation point. All resulting mixed moments at the high probes determine the entire upper-half-plane analytic field: any countable dense set in that nonempty open subdomain is already an injective analytic restriction. Step 3 applies unchanged. No necessity of (6) for the matrix model is asserted.

There is also a way to avoid even the phase matching in step 1 if using the joint, rather than pointwise, formulation. Sampling $h$ with its fixed law makes a mixture of stationary point/secular laws, with uniform tightness and exactly the same conditional finite real-score Cauchy law. Every normalized restriction of this mixture has limiting point law $P$ by extremality; the proof of the prior secular-lift theorem then applies verbatim to each such restricted sequence of random arrays (all bounds and the Cauchy identity hold conditionally on the finite array). All these restricted field laws converge to the unique $H_P$. For a compact-real-uniform subsequential limit $f$ of (5), integrating against any bounded continuous test in $h$ consequently yields $f=c$ $\eta$-almost everywhere by dominated convergence. Continuity gives the same equality on the support. This version extends to any real-unitary analytic family with the uniform contractivity tube of (3), even if no separately available real eigenphase matching bound is supplied.

**A single isolated reading is not enough in this general class.** Take any deterministic finite spectra with one-origin weak Sine2 law (they exist by standard empirical approximation or the previous bulk construction). At $h=1$ use these exact spectra. At $h=0$ round each unfolded angle to the nearest integer modulo $N$, allowing multiplicities; if desired give the repeated labels distinct vanishing unfolded offsets. Diagonal matrices interpolating those paired angles have selfadjoint generator norm $\le\pi+o(1)$ and the form in the theorem. At $h=0$ every subsequential law is supported on a randomly translated unit lattice (the vanishing splittings do not change this), so it cannot be Sine2, which almost surely has no two points with integer separation in any compact interval and has positive probability of two nearby points. This countercontrol shows why (1) at a single nonzero atom cannot replace the accumulation condition for arbitrary bounded generators. It does not concern the actual kick, which has additional physical velocity constraints.

**Priority and scope.** The previous rank-one pin theorem and random-port positive canonical pin use extremality and an explicit perturbation modulus on the parameter's own support; the native weak-noise/auxiliary field results concern their specified parameter laws. The full common-origin secular lift is essential here and is credited, not reproved. The new mechanism is bounded holomorphic Cayley *mixed* readouts on a dimension-independent complex scalar-coupling strip, propagating an ergodic annealed weak limit to every bounded real physical parameter even across arbitrary fixed holes, without RMS decay, count UI or a measure-density hypothesis. This is a general conditional transfer, not an actual proof of convergence in (1), a signed canonical energy evaluation or a rate of analytic continuation. The physical bounded-generator family is an instance, but its special stronger RMS velocity estimates may already give weak transfer directly. The analytic method applies even when they fail.
