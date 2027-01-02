# Exact finite CUE benchmark and a phase-specific native arithmetic nonattainment

**Scope.** This is a new bounded mixed-phase arithmetic restriction for the literal fixed $\tau=10^{-80}$ zero-twist physical U_N on $N=41^n$, using the exact finite exponential-polynomial family in TRACE1958 and bare arithmetic of TRACE1458. It identifies the finite Haar/CUE scalar benchmark explicitly, constructs fixed microscopic dampings whose bare scalar is separated from that benchmark, and proves the *actual* bounded mixed-phase mean cannot equal the exact finite benchmark at any sufficiently large tower dimension. It supplies no quantitative separation at the literal coupling, and is consistent with convergence to CUE. It is not a value or sign of J2.

## 1. Explicit exact CUE mixed boundary phase mean

For a unitary U, $0<r<1$, $|z|=1$, define
$$D_r(z)=\det(I-r z U),\quad H_r(z)=\overline{D_r(z)}/D_r(z),\quad
B_r(z)=\frac{\det(r I-zU)}{\det(I-r zU)}.$$
Then $B_r(z)=(-1)^N z^N\det U\,H_r(z)$, so the common winding phase cancels exactly between r and s. Let
$$C_N(r,s;U)=E_\Theta H_r(e^{i\Theta})\overline{H_s(e^{i\Theta})}
=E_\Theta B_r(e^{i\Theta})\overline{B_s(e^{i\Theta})}.$$
For Haar U(N) the extra common angle is redundant. The exact character expansion of
$r^N\prod_j (1-r^{-1}u_j)/(1-r u_j)$
has constant term $r^N$ and only hook partitions $(n,1^j)$, n≥1, 0≤j≤N−1, with coefficient
$$r^N(r-r^{-1})\,r^{n-1}(-r^{-1})^j.$$
This follows by multiplying the elementary and complete symmetric generating functions and using the elementary Pieri hook decomposition $e_j h_k$ (or the single-numerator/single-denominator Schur identity). The series converges for r<1 with fixed finite N. Haar Schur orthogonality and the two geometric sums give
$$\boxed{\quad C_N^{\rm CUE}(r,s)=(rs)^N+
\frac{(1-r^2)(1-s^2)}{(1-rs)^2}[1-(rs)^N].\quad}\tag{1}$$
In particular this is real and algebraic for algebraic r,s. At microscopic radii $r=e^{-\alpha/N}$, $s=e^{-\beta/N}$, its exact limit is
$$e^{-(\alpha+\beta)}+\frac{4\alpha\beta}{(\alpha+\beta)^2}[1-e^{-(\alpha+\beta)}].\tag{2}$$
Neither Haar averaging nor this reference formula is being inserted into the native trace.

## 2. Bare split-cat mixed phase curvature separates from CUE

Write $M_N$ for the bare physical cat factor at the exact same N. TRACE1458 proves its symplectic diagonalization over $\mathbb Z/41^n$: up to a common unit scalar it is the position dilation by the split eigenvalue of order $L_s=5\cdot41^{s-1}$ at depth s, with eight cycles of each length $L_s$ for 1≤s≤n and one fixed zero. Thus its characteristic polynomial is $(1-z)\prod_{s=1}^n(1-z^{L_s})^8$ after a harmless common eigenphase rotation; the uniform common angle in C_N removes that rotation. Put $c=5/41$, so $L_n/N=c$.

For any fixed finite U with $p_m=\operatorname{Tr}U^m$, write $H_\alpha$ for $H_{e^{-\alpha/N}}$. Its canonical boundary log is analytic for every α>0, and differentiation gives
$$\|\partial_\alpha H_\alpha\|_2^2=\frac{2}{N^2}\sum_{m\ge1}e^{-2\alpha m/N}|p_m|^2.$$
Indeed $\partial_\alpha\log D_{e^{-\alpha/N}}(z)=N^{-1}\sum_{m\ge1}e^{-\alpha m/N}p_m z^m$ and the imaginary part has half its squared Hardy norm. Since $|H_\alpha|=1$, differentiating the constant squared norm twice gives
$$\left.\partial_\beta^2 \Re C_N(e^{-\alpha/N},e^{-\beta/N};U)\right|_{\beta=\alpha}
=-\|\partial_\alpha H_\alpha\|_2^2,\quad
\left.\partial_\beta\Re C_N\right|_{\beta=\alpha}=0.$$

For the bare cat, the exact Weyl adjoint trace and 41-adic order in TRACE1458 give
$$|p_m(0)|^2=1+\sum_{s=1}^n (41^{2s}-41^{2s-2})1_{L_s\mid m}.$$
Thus its curvature magnitude tends, for each fixed α>0, to
$$K_{\rm bare}(\alpha)=2(1-41^{-2})\sum_{j=0}^\infty
\frac{41^{-2j}}{\exp(2\alpha c41^{-j})-1}.\tag{3}$$
The base constant contribution is O(1/N), and dominated convergence follows by bounding each j term by $C_\alpha41^{-j}$. As α↓0, (3) is asymptotic to $8.4/\alpha$: multiply by α and sum the dominated geometric limit, obtaining $(1+1/41)/c=42/5$. In contrast, the exact CUE reference (1) at microscopic scaling has curvature magnitude tending to
$$K_{\rm CUE}(\alpha)=\frac{1-e^{-2\alpha}}{2\alpha^2}\sim1/\alpha.$$
This also follows by differentiating (2); the finite reference derivatives converge uniformly on compact positive α,β intervals.

To transfer this curvature separation to two fixed nearby but distinct dampings, verify uniform third derivative of the bare mixed real mean on every fixed positive α interval. Each bare factor in H_β equals the unit scalar function
$$h_\rho(t)=\frac{1-\rho e^{-it}}{1-\rho e^{it}},\qquad \rho=e^{-\beta \ell},\quad t=L_s\Theta,\quad \ell=L_s/N,$$
with multiplicity eight, plus the single fixed factor with $\ell=1/N$. For β in a compact subinterval of (0,∞), the kth derivative of its logarithm for k=1,2,3 has magnitude at most $C_k\ell^k/(|1-\rho e^{it}|^k)$. The branch of the individual log is the sum of canonical analytic logarithms of the two nonvanishing factors, so derivatives are unambiguous. For any fixed p with kp>1, its angular L^p norm is at most $C_{k,p}\ell^{1/p}$: use $|1-\rho e^{it}|\ge c(\ell+|t|_{\mathbb T})$ and integrate. The nested $\ell=c41^{-j}$ form a geometric series after the 1/p power, so the total product log derivatives have bounded L^p norms uniformly N (and the zero factor contributes the same estimate). Since $|H_\beta|=1$, the identity $H_\beta'''=H_\beta(L'''+3 L'L''+(L')^3)$ and Hölder give a uniform L¹ bound using p=1 for L''', p=2 for L',L'', and p=3 for L'. Thus the mixed bare mean has uniformly bounded third derivative; the CUE finite expression does also.

Choose a sufficiently small fixed positive $\alpha=\log A$ with A rational >1, so $K_{\rm bare}(\alpha)>K_{\rm CUE}(\alpha)$ by a positive margin. For every sufficiently large tower N the actual bare curvature difference is still separated. Both real means equal 1 and have first derivative zero at β=α. The uniform third derivative and second-order Taylor therefore give a fixed interval of small nonzero β−α where their real means differ strictly by a uniform positive multiple of $(\beta-\alpha)^2$. Choose a distinct fixed $\beta=\log B$ with B rational >1 in that interval. Hence
$$\Re C_N(A^{-1/N},B^{-1/N};M_N)< C_N^{\rm CUE}(A^{-1/N},B^{-1/N})$$
with a positive N-uniform gap for all sufficiently large N. This is a separation at the **bare** point only.

## 3. Exact real native mixed phase mean is a rational exponential-polynomial function

For variable real coupling t, write $U_N(t)=e^{i t G_N}M_N$, with the actual algebraic Hermitian generator including the N scaling. TRACE1242/1958 gives exact finite exponential-polynomial entries with real algebraic frequencies and algebraic coefficients (spectral decomposition of the algebraic generator; calibrated bare scalar is algebraic). For algebraic r,s∈(0,1), every coefficient of $D_r(z;t)=\det(I-r zU_N(t))$ belongs to the same finite class, and so does its conjugate on the real t line by negating frequencies and conjugating coefficients. Put $D_r^\sharp(z;t)=z^N\overline{D_r(1/\bar z;t)}$. On the unit circle the mixed phase is the exact rational function
$$H_r\overline{H_s}=\frac{D_r^\sharp D_s}{D_r D_s^\sharp}.$$
The denominator D_r has its N roots outside the disk and $D_s^\sharp$ has its N roots strictly inside; they are coprime for every real t by unitarity, with nonzero leading coefficients. Polynomial division and the unique coprime partial fraction split express this rational function as
$$Q+\frac{A_r(z)}{D_r(z)}+\frac{A_s(z)}{D_s^\sharp(z)},\qquad
\deg A_r,\deg A_s<N,$$
with Q constant. The coefficients of the split are rational functions of the determinant coefficients (solve the finite Sylvester/Bezout linear system; its resultant is nonzero for every real t). The first proper fraction is analytic inside with mean its value at zero; the second is analytic exterior with vanishing value at infinity, hence zero boundary mean. Therefore the exact actual mixed mean equals $Q+A_r(0)$ since $D_r(0)=1$. No eigenvalue branch, pole simple-root assumption, or external phase average is used.

Consequently $C_N(r,s;U_N(t))$ is a ratio R(t)/S(t) of finite algebraic-coefficient exponential polynomials with distinct collected real algebraic frequencies, S(t)≠0 for all real t. Its real part is also such a ratio by the conjugate-denominator formula. The exact Lindemann–Weierstrass evaluation lemma of TRACE1958 now applies after cross multiplication: if at the fixed nonzero algebraic $\tau$ this real mixed mean equals any algebraic number c, its numerator minus c times denominator is an exponential polynomial vanishing at τ, hence identically zero. It must then equal c also at t=0.

For the fixed algebraic radii $r=A^{-1/N}, s=B^{-1/N}$ of §2 the CUE value (1) is algebraic, while the actual bare mean is different. Therefore
$$\boxed{\quad \Re C_N(A^{-1/N},B^{-1/N};U_N(\tau))\ne C_N^{\rm CUE}(A^{-1/N},B^{-1/N})\quad}$$
for every sufficiently large N on the 41 tower. Moreover the actual real mean is either equal to its exact algebraic bare value or is transcendental. The result is a phase-specific exact arithmetic nonattainment for the same bounded original determinant phases transferred by a632c443/9328c78d/cb2b6799. It has **no effective Euclidean separation at τ** and no sign transfer; it does not exclude convergence to (2), and cannot itself determine Sine₂ or J₂. The central analytic signed estimate remains open.

## 4. Shifted bounded phase benchmark and nonzero-shift nonattainment

For microscopic shifts t,u put $\delta=t-u$, $w=e^{i\delta/N}$. In the hook expansion of §1, the common-origin shift contributes $e^{i(n+j)\delta/N}$ to hook (n,1^j), so the two geometric sums give the exact finite shifted Blaschke mean
$$E_{\rm CUE}B_r(e^{i(\Theta+t/N)})\overline{B_s(e^{i(\Theta+u/N)})}
=(rs)^N+
\frac{(1-r^2)(1-s^2)w\,[e^{i\delta}-(rs)^N]}
{(1-rsw)(w-rs)}.$$
The original H-phase mean is this expression multiplied by $e^{-i\delta}$, from the exact Blaschke winding factor. At $r=e^{-\alpha/N}$, $s=e^{-\beta/N}$ its limit is
$$e^{-(\alpha+\beta)}e^{-i\delta}
+\frac{4\alpha\beta[1-e^{-(\alpha+\beta)}e^{-i\delta}]}
{(\alpha+\beta)^2+\delta^2}.$$
This is the explicit two-radius, two-shift bounded CUE benchmark.

For any finite U and any radial r<1, the angular derivative of original H has L¹ at most $2N$: each normalized reversed determinant phase derivative equals a signed sum of $(1-P_r)$ with the positive Poisson kernel of mean one. Thus its microscopic shift correlations are uniformly Lipschitz with constant 2 per phase shift. The previously established bare/CUE real gap persists for a sufficiently small fixed nonzero $\delta=2\pi q$, rational q, by the uniform Lipschitz bound in both ensembles. Then w=$e^{i\delta/N}$ is algebraic. The rational determinant partial-fraction argument of §3 with one shifted argument has all algebraic shift coefficients and again separates the strictly inner and strictly outer poles. Therefore for these fixed nonzero microscopic shifts the actual literal real mixed mean cannot exactly equal the finite shifted CUE benchmark for sufficiently large N=41^n. Again this is a qualitative finite nonattainment, not a limiting separation.
