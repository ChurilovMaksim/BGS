# The literal hard last wall at the integer power radius

**BGS-TRACE-776.** For the [unweighted actual hard three-port class](physical_native_full_hard_quantum_close_three_port_section.md), fix \(R=\lfloor N^{1/100}\rfloor\), \(\delta=R/\sqrt N\), and \(K=2\pi R^2\). Use the same literal fixed map at \(\tau=10^{-80}\), odd dimensions, zero character, two independent macroscopic clock gaps, and canonical squared-tent band. For both actual coherent/comb amplitudes and the explicit corrected amplitudes,
\[
 W_N(\mathcal H_\delta)\sim -\frac{3C_*}{4\pi^2}\frac{N}{R^2},
 \qquad C_*=\frac{46117}{4200000}.                                       \tag{1}
\]
For its full actual different-primitive exterior,
\[
 \liminf_{\substack{N\to\infty\\N\ {\rm odd}}}
      \frac{W_N(\mathcal H_\delta^c)}{N/R^2}\ \ge\ \frac{3C_*}{4\pi^2}.    \tag{2}
\]
This is an integer-radius wall calculation, not a claim for \(\delta=N^{-.49}\) without rounding, an asymptotic evaluation of the exterior at this power scale, or a full form-factor or CUE estimate. Section 5 separately treats rounded logarithmic growth.

## 1. The endpoint term on the integer wall

Use the [exact hard-hexagon marginal](physical_native_full_hard_quantum_close_three_port_section.md#3-exact-whole-hexagon-fourier-integral), with \(L(a)=\lambda_a^{-1}\in[1/6,1/5]\). The two scalar functions satisfy
\[
 A(x)=c_A-\log x+\frac{\sin x}{x}+O(x^{-2}),\qquad
 B(x)=\frac{\pi}{2}-\frac{\cos x}{x}+O(x^{-2})
\]
by elementary integration of the oscillatory tails. Their order-\(x^{-1}\) terms cancel in \(\cos x A(x)+\sin x B(x)\). Two integrations by parts in \(u\) therefore give
\[
 I(L,K)=\frac4{K^3}
 \left[\frac{(c_A-\log(Ku))\sin(Ku)-(\pi/2)\cos(Ku)}{u}\right]_{u=L}^{u=1}
 +O(K^{-4}\log K)                                                       \tag{3}
\]
uniformly in \(L\). The upper endpoint is \(-2\pi/K^3\) because \(K/(2\pi)=R^2\) is an integer. The lower endpoint averages to \(o(K^{-3})\) by §3; in particular this averaging must absorb its \(\log K\) factor and cannot be inferred merely from the range of \(\lambda_a\).

## 2. Analytic plaques and the first jet for the actual map

Use the ordinary midpoint kick \(g\) of [the fixed map model](fixed_map_path_model.md), including the shift \(r(q+1/2)\) in its vertical term. In the adapted Darboux basis
\[
 e_u=2^{-1/4}(1,-1/\sqrt2),\quad e_s=2^{-1/4}(1,1/\sqrt2),\quad
 L=\operatorname{diag}(\lambda,\mu),\quad \lambda=3+2\sqrt2,\quad \mu=\lambda^{-1}.
\]
Write \(F_\tau=C_\tau L\), where \(C_\tau\) is the time-\(\tau\) flow of \(X=-J\,dg/(2\pi)\). In the complex polydisc of radius \(r=.001\) around any real point \(a\),
\[
 F_\tau(a+h)-F_\tau(a)=Lh+E_a(h),\qquad E_a(0)=0,\quad\|DE_a\|<10^{12}\tau.
                                                                         \tag{4}
\]
To see the uniform strip margin, the finite Fourier sum has absolute coefficient sum \(<2\) and \(|d\cdot e_u|+|d\cdot e_s|<30\) at each label \(d\). On the .01 strips the exponential factors are \(<e^2\); the Fourier derivatives give \(\|X\|<10^4\) and \(\|DX\|<10^8\) on the slightly smaller input strips. Bare images of .001 inputs are inside .006, and integrating the small kick leaves fixed Cauchy margin. Integrating \(X(z+w)-X(z)\) also gives the uniform local jet \(C_\tau z=z+\tau X(z)+O(10^{12}\tau^2)\); its derivative after composition with \(L\) has error \(O(10^{17}\tau^2)\). These are local single-step jet bounds. No derivative in \(\tau\) of any orbit or unstable field as a global function is used.

For each real base point, run a plaque graph transform along its **actual** backward orbit, not the bare backward orbit. The complex graphs satisfy \(s=w(u)\), \(|u|<r\), \(w(0)=0\), \(|w'|\le10^{13}\tau\). For the image near the next center solve
\[
 u=\lambda^{-1}\big(u_{\rm new}-E^u(u,w(u))\big).
\]
By (4) this is a contraction into \(|u|<r/4\) for \(|u_{\rm new}|<r\); iteration gives a holomorphic inverse. The new slope is bounded by
\[
 \frac{\mu\|w'\|+10^{12}\tau(1+\|w'\|)}
      {\lambda-10^{12}\tau(1+\|w'\|)}<10^{13}\tau .
\]
For two inputs, their solved \(u\)'s differ by \(O(\tau)\|w_1-w_2\|_\infty\), by the same contraction and the \(E^u\) Lipschitz bound in the stable variable. Their stable outputs then differ by at most \((\mu+O(\tau))\|w_1-w_2\|_\infty<.2\|w_1-w_2\|_\infty\). All evaluations and difference line segments lie in the complex chart. Starting at any finite past time with zero graph and increasing the past length gives uniform convergence on the disk to a holomorphic plaque. Its real part is the true unstable plaque: the same local inverse contracts past displacements along the plaque geometrically. This proves analyticity **along** the unstable plaque only, not transverse analyticity of the bundle.

In these coordinates \(z=a+u e_u+w_a(u)e_s\), and both \(w_a,w'_a\) are \(O(\tau)\). In the unstable gauge with first bare coefficient one, the actual expansion is
\[
 \lambda_\tau(z)=\partial_u F_\tau^u(z)+\partial_sF_\tau^u(z)\,w'_a(u)
   =\lambda+\tau m(a+u e_u)+O(10^{30}\tau^2),\qquad
 m(z)=-\frac{\lambda}{2\pi}\partial_u\partial_s g(Lz).                   \tag{5}
\]
The bare off-diagonal derivative is zero; replacing \(z\) by \(a+u e_u\) in the order-\(\tau\) coefficient uses only the bounded derivatives of a finite Fourier sum and \(w_a=O(\tau)\). The comparison is holomorphic on a slightly reduced plaque; Cauchy across a gap at least \(2.5\cdot10^{-4}\) bounds the error and its first three \(u\)-derivatives by \(10^{43}\tau^2\) on a smaller disk. The reciprocal expansion is \(1/\lambda_\tau=1/\lambda-\tau\lambda^{-2}m(a+u e_u)+O(10^{44}\tau^2)\) with the same derivative orders. This quantifies the first-jet comparison without any regularity assumption in \(\tau\) on the full orbit history.

## 3. Uniform plaque phase decay and the averaged lower wall

For the raw Fourier mode \(d=(q,p)\) set \(\alpha_d=d\cdot e_u\), \(\beta_d=d\cdot e_s\), \(a_0=2^{-1/4}\). In (5) its coefficient is \(2\pi\lambda\alpha_d\beta_d g_d\) at frequency \(L^Td\). Each \(u\)-derivative along the bare plaque direction contributes \(2\pi i\lambda\alpha_d\). For derivative orders \(j=1,2\), normalize by \(M_j=2\pi\lambda(49/\sqrt2)(2\pi\lambda\,7a_0)^j\). In the first jet the horizontal \(\pm(7,0)\) pair contributes \(.9\cos(\theta+j\pi/2)\), \(\theta=2\pi(7,0)\cdot Lz\). The other terms have normalized absolute sum bounded by
\[
 \sum_{d\ne\pm(7,0)} |g_d|
         \left(\frac{|q|+|p|}{7}\right)^{j+2}.
\]
The horizontal total-magnitude bounds at \(|q|=1,2,5,6,8,9\) are \(.11,.005,.0025,.055,.055,.0025\). They use the exact cancellation at \(|q|=7\) of the \(r(q)\sin(2\pi q)\) part, leaving the coefficient \(.9\) of the dominant cosine. The vertical totals for \(|q|=0,1,6,7,8,\ |p|=1\) are \(.01,.01,.005,.01,.005\); the half shift gives the ordinary cosine polynomial \(1-\cos x+\cos7x-(\cos8x+\cos6x)/2\) before multiplication by the vertical unit cosine. For \(|q|+|p|\le7\) use the third power and otherwise the fourth. The resulting exact rational sum is \(165792/960400<.174\). The constant mode contributes zero.

At each point one of \(|\sin\theta|,|\cos\theta|\) is at least \(1/\sqrt2\), so some normalized first or second derivative of \(m\) has magnitude \(>.46\). The first-jet reciprocal comparison then implies a uniform positive lower bound for at least one of the first two derivatives of the actual real plaque phase \(\Phi(u)=(\lambda_\tau^{-1}-\lambda^{-1})/\tau\). Its first three derivatives are uniformly bounded. The error in the normalized phase derivatives from Cauchy is at most \(10^{44}\tau\), negligible at this literal coupling.

Disintegrate area in a finite product-chart cover with a fixed subordinate partition. On each unstable plaque parameterized by \(u\), the area density is uniformly \(1/2\)-Hölder: the [normalized product-chart Jacobian and its axis coordinates](physical_native_four_switches_intrinsic_cell.md#2-a-real-four-corner-identity-for-phase-and-half-density) have that regularity and the parameter change has derivative bounded above and below. Multiplication by a fixed smooth function \(H(\lambda_\tau)\) retains the bound. A fixed sufficiently short partition of each plaque interval, from the bounds on the next derivatives, ensures the first or the second phase derivative is bounded away from zero throughout each part. On any subinterval the elementary first-derivative integration-by-parts or second-derivative van der Corput estimate for constant amplitude is \(O((K\tau)^{-1/2})\). Approximate the Hölder amplitude by steps of mesh \((K\tau)^{-1/4}\); its integrated error is \(O((K\tau)^{-1/8})\), and the sum of step estimates is \(O((K\tau)^{-1/4})\). Integration over the stable chart label thus gives
\[
 \int_{\mathbb T^2}H(\lambda_\tau(a))e^{iK/\lambda_\tau(a)}\,da
       =O_{\tau,H}(K^{-1/8}).                                           \tag{6}
\]
This fixed-coupling bound has no claim of practically accessible onset. The functions \(H(\lambda)=\lambda,\lambda\log\lambda\) in (6) handle all lower-edge terms of (3), including their factor \(\log K\).

## 4. Physical coefficient and exterior lower bound

The [hard physical transfer](physical_native_full_hard_quantum_close_three_port_section.md#4-original-physical-band-and-optimized-scale) has absolute error \(O(N^4\delta^{13/2}+N^3\delta^{9/2})\) and faster terms. At this rounded scale the first is \(O(N^{163/200})\), and all are \(o(N/R^2)\). This includes the alternative-orientation collar; the raw small-ratio and small-total-span exceptions are smaller. Thus substitution of (3) and (6) into the true amplitude sum gives
\[
 3C_*N^3\delta^4[-2\pi K^{-3}+o(K^{-3})]
    =-\frac{3C_*}{4\pi^2}\frac{N}{R^2}+o(N/R^2),
\]
the sign and coefficient in (1). The three phase anchors are separate from the transpose, already included in \(C_*\).

For (2), use the established removal of mixed imprimitive shores, including the signed [W17 bound](physical_native_split_line_fejer_bridge.md), and the [unmarked same-primitive accounting](physical_native_negative_ap_relinked_primitive_family.md#5-accounting-consequence-using-the-prior-unmarked-diagonal), with same-primitive subtotal \(4+o(1)\). Equivalently the latter gives directly the requisite \(o(1)\) energy deletion of the imprimitive shores for this unmarked expansion. Thus \(W_N(\mathcal H_\delta^c)=V_N-4-W_N(\mathcal H_\delta)+o(1)\). Nonnegativity of \(V_N\) gives the displayed liminf. It does not supply a matching upper bound, since the total is not established to be \(o(N/R^2)\) at this power radius.

## 5. Rounded logarithmic radius: exact compensation in the full exterior

Use instead \(R=\lfloor(\log N)^{1/4}\rfloor\) and \(\delta=R/\sqrt N\) for large odd \(N\). The section and both amplitude conventions are unchanged; \(K=2\pi R^2\) is again an integer multiple of \(2\pi\). Equation (6) makes the lower wall \(o(K^{-3})\) even after its logarithmic factor in (3). The hard transfer errors are smaller still: \(N^4\delta^{13/2}=N^{3/4}R^{13/2}=o(N/R^2)\), and \(N^3\delta^{9/2}\) and the other errors are \(o(N/R^2)\). Thus
\[
 W_N(\mathcal H_\delta)\sim -\frac{3C_*}{4\pi^2}\frac{N}{R^2}.
\]
At this radius, unlike the power radius of (2), the [total band bound](../trace-bridge/microscopic_unitary_stability_20261027.md) gives
\(V_N=O(N/\log N)=o(N/R^2)\). The full different-primitive exterior therefore satisfies
\[
 W_N(\mathcal H_\delta^c)\sim +\frac{3C_*}{4\pi^2}\frac{N}{R^2}.
\]
These are full odd-dimensional asymptotics at the stated rounded logarithmic radius, in contrast with the [unrounded logarithmic sign subsequences](physical_native_hard_three_port_oscillatory_exterior.md#2-logarithmic-growth-and-the-actual-full-exterior). Rounding changes the hard wall phase and does not identify the two physical selections. Neither compensation is an order-one evaluation of the total band.

[Finite verification receipts](../../evidence/research/20261215_hard_last_wall_integer_negative/README.md) distinguish the analytic statement from exact finite and numerical checks.
