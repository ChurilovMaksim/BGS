# A complete conditional Jensen realization theorem for one-origin circular spectra

**Theorem (uniform macro law, unrestricted finite invariant parameters).** Let $a\mapsto\nu_a$ be a measurable probability kernel from the circle with Haar probability $da$ to the **finite** closed upper half-plane $\overline{\mathbb H}$. No bound on the real part, positive lower bound on the imaginary part, or moment assumption is imposed. Put $\gamma=i\pi$. The following are equivalent.

1. For each bounded continuous real $u$ on $\overline{\mathbb H}$ subharmonic on $\mathbb H$, $u(\gamma)\le\int u\,d\nu_a$ for almost every $a$. The null set may depend on $u$.
2. There are deterministic circular spectra with macro empirical limit $da$ and **one uniform origin**, whose macroscopic origin $A$ and component center-width $Z=D+i\pi R$ in a joint microscopic Herglotz limit have disintegration $da\,\nu_a(dz)$.

Moreover the spectra in 2 can be chosen in **every sufficiently large integer dimension**, not just on a product subsequence. Their full origin/point-measure/field laws converge. Draw $(A,Z)$ with the indicated joint law, put $d=\Re Z$, $s=\Im Z/\pi$, and draw $V$ uniform mod one independently of $(A,Z)$. The limiting point measure and field at $w\in\mathbb H$ are
\[
 X=\sum_{k\in\mathbb Z}\delta_{(k+V)/s},\qquad
 F(w)=d+\pi s\cot\big(\pi(V-sw)\big)\quad(s>0).
\]
For $s=0$ they are the empty measure and the constant real $d$. Thus $F(iy)\to Z$ almost surely. The arrays can have simple spectra. This is a characterization of the **invariant parameters** realizable by unrestricted deterministic arrays. It neither prescribes arbitrary microscopic point-process laws nor claims that one physical map attains a given kernel. In particular these equispaced conditional components are not Sine processes.

**Necessity and significance.** The conditional Jensen obstruction of the preceding result proves $2\Rightarrow1$ with exactly the same one origin. The analytic Cauchy mixture identity alone is strictly weaker, by its explicit compact counterexample. Both conditional harmonic equality and $\int\Im z\,d\nu_a(z)\le\pi$ follow in 1: use both signs for bounded harmonic functions, and apply Fatou to the imaginary parts of the bounded holomorphic maps $T^{-1}(\alpha T(z))$, $0<\alpha\uparrow1$, where $T(z)=(z-i\pi)/(z+i\pi)$. All these maps take $\gamma$ to itself. For the intensity assertion a countable sequence of $\alpha$ suffices. No uniform integrability of the finite-array intensity is used.

## Turning Jensen laws into bounded analytic discs

Write $m$ for Haar measure on the unit circle. For any dyadic interval $I$ let $\bar\nu_I=|I|^{-1}\int_I\nu_a\,da$. For $0<\alpha<1$, put $\xi_{I,\alpha}=(\alpha T)_*\bar\nu_I$, supported on $|z|\le\alpha$. This probability is a Jensen measure at $0$ **for all subharmonic functions on the plane**: for any smooth global subharmonic $v$, $v(\alpha T(\cdot))$ is an admissible bounded continuous test in 1; integrate in $a$ on $I$. Radial mollifications on the plane approximate any non-identically-minus-infinite subharmonic $v$ decreasingly on compact sets; monotone convergence after subtracting from a constant proves the assertion, including singular tests. This averaging argument requires no common exceptional set for an uncountable test family.

Use E. A. Poletsky, [*Sequences of analytic disks*, §2, Theorem 2.1, pp. 6–8](https://arxiv.org/pdf/math/9207202), in one complex dimension. For a compactly supported global Jensen probability whose center and support are inside a disk $D_r$ ($\alpha<r<1$), it gives a sequence of bounded holomorphic disks into $D_r$ whose individual boundary pushforwards of $m$ converge weakly to the prescribed measure, and whose centers tend to $0$ (also by the first moment since all images are bounded). This is approximation by **one disk at a time**, not only a convex hull. Bounded analytic functions have radial limits almost everywhere. Replace each disk $h$ by $h(t\cdot)-h(0)$ with $t<1$ sufficiently close to one: radial dominated convergence, followed by $h(0)\to0$, preserves the target weak limit. The new disks are holomorphic past the closed unit disk, centered exactly at $0$, and eventually have closed-disk image in $D_{r'}$ for any fixed $r<r'<1$. Applying $T^{-1}$ gives holomorphic disks $G$ centered exactly at $\gamma$, with images compactly in $\mathbb H$, approximating $(T^{-1})_*\xi_{I,\alpha}$. Only the cited classical disk theorem is imported at this step; the spectral realization below is a separate construction.

At stage $j$ partition the circle into dyadic cells of length $2^{-j}$ and choose $\alpha_j\uparrow1$. For each of its finitely many cells choose one such $G_I$ whose boundary law is within $1/j$ in bounded-Lipschitz distance of $(T^{-1}\circ\alpha_j T)_*\bar\nu_I$. The compact image bounds may depend on $j$. For any positive integer carrier $M$ divisible by $2^j$ set
\[
 Z_{j,M}(a)=G_I(e^{2\pi iMa})\quad(a\in I),\qquad
 g_{j,M}(a)=\Im Z_{j,M}(a)/\pi .
\]
Each cell has exactly the prescribed single-disk boundary law and mean $\gamma$ for $Z_{j,M}$, the latter by analyticity. Thus $g_{j,M}$ is a strictly positive bounded density, piecewise smooth, of mass $|I|$ in each cell. For any such sequence of carriers, the laws of $(a,Z_{j,M}(a))$ under $da$ converge to $da\,\nu_a$. Indeed for bounded Lipschitz joint tests freeze $a$ at each cell midpoint at cost at most its diameter times the Lipschitz constant, use the disk approximation, then reverse the freezing for the target. For every finite $z\in\overline{\mathbb H}$, $T(z)\ne1$ and $T^{-1}(\alpha_j T(z))\to z$; bounded convergence on the target joint law completes the argument. This includes measures charging the real axis and measures with unbounded support.

## Suppressing negative frequencies and placing the actual eigenangles

Use Fourier modes $e^{2\pi i n a}$ and denote the strictly negative and positive projections by $P_-,P_+$. At fixed $j$, $\|P_-Z_{j,M}\|_2\to0$ as multiples $M$ tend to infinity. Indeed $G_I-\gamma$ has only positive modes on the circle. Approximate each indicator $1_I$ in $L^2$ by a trigonometric polynomial; when $M$ exceeds its degree the product of that polynomial with $(G_I-\gamma)(e^{2\pi iMa})$ has no nonpositive modes. The approximation error is bounded by the fixed supremum of $|G_I-\gamma|$ times the indicator error; then sum over the finitely many cells. Choose $M_j$ giving norm at most $1/j$, and abbreviate $Z_j=Z_{j,M_j},g_j=g_{j,M_j}$.

For a real probability density $g$, let $H_g(w)=i\pi\int(\zeta+w)/(\zeta-w)\,g(a)da$, $\zeta=e^{2\pi ia}$. For bounded $g$ its radial $L^2$ boundary function is $i\pi+2i\pi P_+g$, by the geometric series and Parseval. Since $\int Z_j=\gamma$ and $2i\pi g_j=Z_j-\overline{Z_j}$,
\[
 H_{g_j}^*-Z_j=-P_-Z_j-\overline{P_-Z_j},\qquad
 \|H_{g_j}^*-Z_j\|_2\le 2/j.
\]
Thus discontinuities at cell boundaries cause no unscreened Hilbert-transform term. For fixed $j$ radial $L^2$ convergence then approximates $Z_j$ to within $3/j$ by $H_{g_j}(r_N(y)e^{2\pi ia})$ for all integer $1\le y\le j$ and all $N$ sufficiently large, $r_N(y)=e^{-2\pi y/N}$.

Let $B_j(a)=\int_0^a g_j(t)dt$; in dimension $N$ place the $N$ distinct midpoint quantiles $q_{k,N}=B_j^{-1}((k+1/2)/N)$, $0\le k<N$. The empirical measure $\mu_N$ has cumulative discrepancy at most $1/(2N)$ from $g_j da$. Integration by parts with the disk kernel gives an all-origin estimate independent of $j$, the density, and $a$:
\[
 |H_{\mu_N}(r_N(y)e^{2\pi ia})-H_{g_j}(r_N(y)e^{2\pi ia})|
 \le \frac{2\pi^2 r_N(y)}{N(1-r_N(y)^2)}
 =\frac{\pi^2}{N\sinh(2\pi y/N)}\le\frac{\pi}{2y}.
\]
In fact the integral of the absolute angular derivative of the kernel is $4\pi^2r/(1-r^2)$, from $|\zeta-w|^{-2}$; the periodic integration by parts has no endpoint contribution. The empirical macro measures tend to Haar along any slow stage diagonal with $j\to\infty$: the comparison densities have exactly Haar mass on every stage cell, so continuous macro tests have error at most their cell oscillation; the quantile discrepancy handles the discrete approximation, first for smooth tests, then by uniform approximation.

## Identifying the entire limiting one-origin field

At fixed $j$, center the local point measure at $a$ on scale $N$. Away from the finitely many cell cuts the local quantiles converge, on each bounded microscopic window, to the lattice of intensity $g_j(a)$ with phase $V_N(a)=\{1/2-NB_j(a)\}$. More explicitly the inverse Taylor expansion on a smooth cell is $N(q-a)=(k+1/2-NB_j(a))/g_j(a)+O_j(N^{-1})$ for the indices in a fixed window on any compact subinterval of that cell. Periodically extend the inverse, and disregard a vanishing neighborhood of the finitely many cuts; first shrink that neighborhood after taking the fixed-stage limit. For each bounded measurable macro weight $b(a)$ and nonzero integer $k$ one has $\int b(a)e^{2\pi ikNB_j(a)}da\to0$ by the change of variable $u=B_j(a)$ and Riemann–Lebesgue. Hence the phase tends to a uniform $V$ independent of $(a,Z_j(a))$, without adding any randomness to the angles. Testing bounded continuous functions follows by Fourier approximation in the phase on the fixed compact stage range. Equivalently, for fixed $j$ the true law of $(a,Z_j(a),X_N)$ approaches the law of $(a,Z_j(a),X_{g_j(a),V})$ in any metric for weak convergence, where $X_{s,V}$ is the lattice in the theorem.

Choose increasing thresholds $N_j$ so both this last distance is at most $1/j$ and the preceding radial approximation holds for $1\le y\le j$ for every $N\ge N_j$. Use stage $j$ for $N_j\le N<N_{j+1}$. On passing to the limiting law of $(a,Z_j(a))$, the kernel $X_{s,V}$ is continuous vaguely for $s>0$ (phase modulo one), and continues to the empty measure as $s\downarrow0$ for every $0<V<1$: the nearest lattice point escapes. This almost-sure continuity in the independent phase yields convergence of the full $(A_N,Z_j(A_N),X_N)$ law; no lower or upper intensity bound uniform in $j$ was used.

Use the general one-origin secular-lift tightness and spectral-measure identification of the companion result for $F_N(w)=H_{\mu_N}(e^{2\pi i(A_N+w/N)})$. Attach the auxiliary tight coordinate $Z_j(A_N)$, and take any joint subsequential limit. For each positive integer $y$ the uniform quantile inequality and the $L^2$ radial bound imply
\[
 |F(iy)-Z|\le\pi/(2y)\quad\text{almost surely};
\]
the inequalities hold together for the countable set of $y$. This identifies the high-height parameter without assuming continuity of invariant drift under weak convergence. The limiting spectral measure is $X$. For $s>0$ the displayed cotangent field has exactly that lattice measure (simple poles with residue $-1$ and zero linear coefficient), and its limit at large imaginary height is $d+i\pi s$. Two Herglotz fields with the same spectral measure differ by a real affine function. A finite common limit along integer heights, given by the last bound, forces this affine difference to vanish. For $s=0$ the same argument with the empty measure and constant field works. The conditional law of the candidate lattice and its field given $(A,Z)$ is stationary and ergodic under real translations for $s>0$ (rotation of a uniform circle), and is a single fixed field for $s=0$. Consequently the invariant center and intensity really are $d,s$. All joint subsequential limits agree, proving the claimed full convergence.

**Scope and attribution.** The necessity, tightness and recovery of the Herglotz spectral measure are earlier secular-field results. The disk-density theorem is Poletsky's, not a new abstract characterization of Jensen measures. The new sufficiency couples its individual disks to physical-format, equal-weight deterministic eigenangle arrays using one origin, high-frequency leakage control, exact quantile discrepancy and a closed lattice-field model. The macro limit in the stated characterization is Haar; no claim is made for singular macro laws, for arbitrary prescribed microscopic processes, or about the fixed native BGS operator.
