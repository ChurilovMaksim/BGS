# A fixed physical edge: Gaussian operator spectrum, global pressure, and large deviations

**BGS-TRACE-393 (scoped).**

**10 December 2026.** Work with the original nonlinear kicked torus map \(F=\Phi_g^{-\tau/(2\pi)}\circ S^{-1}\), original odd-dimensional unitary \(U_N\), and fixed \(\tau=10^{-80}\). Area \(dx\) has mass one. Let \(E_\pm\) be the actual norm limits of the translated-kick endpoints from [the two-mark theorem, §2](physical_full_pair_equivalence_two_primitive_marks_20261209.md). The coherent average need not be Hermitian. Use its **actual Hermitian part**
\[
 H_N=\operatorname{Re}\frac{E_++E_-}{2}-\mu I,\qquad
 h=\cos\Phi_\tau-\mu,\qquad \mu=\int\cos\Phi_\tau\,dx .
\]
Define \(\operatorname{Re}A=(A+A^*)/2\), normalized trace \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), and
\[
 B_N=\sum_{j=0}^{T-1}U_N^{-j}H_NU_N^j,\qquad
 b_T(x)=\sum_{j=0}^{T-1} h(F^jx),\qquad T=\lfloor c\log N\rfloor.
\]
We study **the spectrum of \(B_N\)**. In particular neither \(B_N\) nor its exponentials here are \(U_N^m\) or marked Heisenberg-time traces. All statements tolerate division of \(H_N,h\) by the **fixed** \(\tau^2\); no onset or variance estimate uniform as \(\tau\to0\) is asserted.

## Results

For every sufficiently small fixed \(c>0\) there is \(\eta>0\) such that, along **all odd** \(N\to\infty\), the empirical eigenvalue measure \(\sigma_N=N^{-1}\sum_\ell\delta_{\lambda_\ell(B_N)}\), with multiplicity, satisfies
\[
 W_2\big(\sigma_N,(b_T)_*dx\big)=O_\tau(N^{-\eta})                         \tag{1}
\]
on the **unscaled** sum. With \(Z_N(z)=\operatorname{tr}_N e^{z B_N}\), \(M_T(z)=\int e^{z b_T(x)}dx\), one has simultaneously
\[
 |\log Z_N(s)-\log M_T(s)|\le C_\tau |s|N^{-\eta}
                    \quad(s\in\mathbb R),                                    \tag{2}
\]
\[
 |Z_N(z)-M_T(z)|\le C_\tau |z|\,e^{C_\tau T|\operatorname{Re}z|}N^{-\eta}
                    \quad(z\in\mathbb C).                                    \tag{3}
\]
The same \(c,\eta\) work for every real tilt in (2), **including varying tilts**. Equation (3) is absolute, not relative; on a sufficiently small fixed complex disk it is \(O_\tau(N^{-\eta/2})\). Large imaginary frequencies have only a linear cost in this absolute comparison. There is no relative assertion for arbitrary imaginary tilts.

Let \(\phi=\log J^u F\), \(P_F(-\phi)=0\), and set
\[
 \Lambda(s)=P_F(-\phi+sh)-P_F(-\phi),\quad
 v=\Lambda''(0)=\sum_{k\in\mathbb Z}\int h\,(h\circ F^k)\,dx>0,\quad
 I(x)=\sup_{s\in\mathbb R}\{sx-\Lambda(s)\}.                                \tag{4}
\]
* The operator spectrum of \(B_N/\sqrt{Tv}\) has Kolmogorov distance \(O_\tau(T^{-1/2})\) from a standard Gaussian. Every fixed moment converges.
* The spectrum of \(B_N/T\) satisfies the **full large deviation principle** at speed \(T\) with rate \(I\) (closed-set upper and open-set lower). At each real \(s\), \(T^{-1}\log Z_N(s)\to\Lambda(s)\). If \(a_N\to\infty\), \(a_N/\sqrt T\to0\), the spectrum of \(B_N/(a_N\sqrt T)\) satisfies the **full moderate deviation principle** at speed \(a_N^2\) with rate \(x^2/(2v)\).
* For **any** orthonormal eigenbasis \(\{\psi_\ell\}\) of \(U_N\), \(d_\ell=\langle\psi_\ell,H_N\psi_\ell\rangle\) obey the corresponding **upper** large deviation bound (on \(d_\ell\)) and upper moderate deviation bound (on \(\sqrt T\,d_\ell/a_N\)). More precisely for every integer \(k\ge1\),
\[
 \limsup_N \frac{T^k}{N}\sum_\ell |d_\ell|^{2k}\le (2k-1)!!\,v^k.           \tag{5}
\]
This is a concentration upper bound, **not** a diagonal Gaussian law or a lower deviation estimate. Degenerate eigenspaces cause no difficulty.

## 1. Two cutoffs; no smoothness assumed for the limiting edge

Use the [finite-word quantitative Egorov and operator tail bounds (3)–(4)](marked_sparse_heisenberg_quantum_rate.md); taking the Hermitian part preserves their norm estimate because the ordinary midpoint Weyl quantization of a real function is self-adjoint. For \(a_R=\cos\Phi_{\tau,R}\), these bounds give
\[
 \begin{split}
 \|H_N-\operatorname{Op}_N(a_R-\mu)\|
    &\le C_\tau(\lambda^{-R}+N^{-1}e^{CR}),\\
 \|b_{R,T}-b_T\|_\infty &\le C_\tau T\lambda^{-R},\qquad
 b_{R,T}=\sum_{j<T}(a_R-\mu)\circ F^j,\\
 \|B_N-\operatorname{Op}_N(b_{R,T})\|
    &\le C_\tau T(\lambda^{-R}+N^{-1}e^{C(R+T)}),\\
 \|b_{R,T}\|_{C^k}&\le C_{k,\tau}e^{C_{k,\tau}(R+T)}
                       \qquad(k\text{ fixed}).                              \tag{6}
 \end{split}
\]
Here \(\lambda=3+2\sqrt2\); the last inequality follows by the chain rule on finitely many derivatives of the smooth finite words. The exact limiting \(h\) is Hölder: sum the two discounted smooth forcing series with exponent \(\beta>0\) such that \(\max(1,\operatorname{Lip}F,\operatorname{Lip}F^{-1})^\beta<\lambda\). This need not make \(h\) Lipschitz.

Set \(R=T=\lfloor c\log N\rfloor\). Choose \(c>0\) small enough for (6) and the finite derivative orders below. In particular, with \(b=b_{R,T}\), for some \(\eta>0\) the sum
\[
 \delta_N=\|B_N-\operatorname{Op}_N(b)\|
          +\|b-b_T\|_\infty
          +C N^{-1/2}\|b\|_{C^6}+C N^{-1}\|b\|_{C^1}
                 \le C_\tau N^{-\eta}.                                      \tag{7}
\]
One may always decrease \(\eta\) to absorb logarithms. These choices do not depend on the tilt or on a selected eigenbasis.

## 2. A tight finite torus frame and an explicit probability coupling

Write \(\omega=e^{2\pi i/N}\). In the ordinary midpoint convention a Fourier mode \(e_m(x)=e^{2\pi i(kq+lp)}\) gives
\[
 (\widetilde W_m f)(y)=e^{\pi i kl/N}\omega^{ky} f(y+l),\qquad m=(k,l).
\]
Thus \(\widetilde W_m=(-1)^{kl}T_N(l,k)\) in terms of raw modular Weyl matrices. Do not Fourier-expand the ordinary symbol against the raw matrices without this sign.

In centered residues put \(L=\lfloor\sqrt N\rfloor\) and \(u(y)=(L-|y|)_+\), \(v=u/\|u\|_2\).
For odd \(N\ge3\), \(2L\le N-1\), \(\|u\|_2^2=(2L^3+L)/3\), \(\sum_y|u(y+1)-u(y)|^2=2L\). For \(x=(a/N,d/N)\in X_N=(N^{-1}\mathbb Z/\mathbb Z)^2\) set \(v_x(y)=\omega^{dy}v(y-a)\), \(P_x=v_xv_x^*\). Summation in \(d\) first gives
\[
 N^{-1}\sum_{x\in X_N}P_x=I .
\]
Multiplying the tent by one clock costs at most \(2\pi L/N\) in vector norm. Translating one position costs at most \(\sqrt3/L\); a general shift or clock is bounded by telescoping. The midpoint phase costs at most \(\pi|kl|/N\). Conjugation by the displacement at \(x\) now gives
\[
 \|(\widetilde W_m-e_m(x))v_x\|
       \le C(1+|m|_1)^2/\sqrt N,\qquad
 \|( \operatorname{Op}_N(b)-b(x))v_x\|\le C N^{-1/2}\|b\|_{C^6}.           \tag{8}
\]
For the last estimate, integrate by parts in a coordinate of maximal frequency six times to sum \(\sum_m(1+|m|)^2|\widehat b(m)|\) in dimension two. The bound also covers arbitrarily aliased native frequencies: no choice of small representatives of a Fourier input is made.

For an eigenbasis \(w_\ell\) of \(B_N\), sample \((x,\ell)\) with weight \(N^{-2}|\langle w_\ell,v_x\rangle|^2\). The tight resolution and normalization of the \(v_x\)'s make the two marginals uniform. The exact conditional identity
\[
 \mathbb E[|\lambda_\ell(B_N)-b(x)|^2\mid x]
       =\|(B_N-b(x))v_x\|^2
\]
is the spectral theorem. Jitter \(x\) uniformly in its \(1/N\)-square. The new point \(y\) has exact area law and \(|b_T(y)-b(x)|\le\|b_T-b\|_\infty+C\|\nabla b\|_\infty/N\). Equations (7)–(8) and the \(L^2\) triangle inequality prove (1). Both random variables are bounded by \(C_\tau T\). Applying the scalar mean-value integral to \(u\mapsto e^{zu}\), then Cauchy–Schwarz in this coupling, proves (3). This way one need not exponentiate a norm bound on a Weyl symbol with large derivatives.

**Direct Duhamel check on a fixed disk.** The product defect for smooth symbols is \(\|\operatorname{Op}b\,\operatorname{Op}d-\operatorname{Op}(bd)\|\le C N^{-1}\|b\|_{C^k}\|d\|_{C^k}\) at fixed order \(k\) by Fourier summation. First compare \(e^{zB_N}\) to \(e^{z\operatorname{Op} b}\) by operator Duhamel, with error \(|z|\|B_N-\operatorname{Op}b\|e^{|\operatorname{Re}z|C_\tau T}\), as both generators are Hermitian with norm \(O_\tau(T)\). This separation avoids multiplying the nonsmooth edge tail by an exponentially growing seminorm. Now compare \(e^{tz\operatorname{Op}b}\) with \(\operatorname{Op}(e^{tzb})\), \(0\le t\le1\). Their generator defect is
\[
 z\left[\operatorname{Op}b\,\operatorname{Op}(e^{tzb})-\operatorname{Op}(b e^{tzb})\right].
\]
For bounded \(|z|\), the fixed-order seminorm of \(e^{tzb}\) is bounded by \(C\exp(C_k(R+T))e^{t|\operatorname{Re}z|C_\tau T}\). The defect integrated with \(e^{(1-t)z\operatorname{Op}b}\) and the ordinary normalized Weyl trace error both cost \(O(N^{-1}e^{C_k(R+T)}e^{|\operatorname{Re}z|C_\tau T})\). Replacing the scalar orbit sum by \(b_T\) costs \(O(|z|T\lambda^{-R}e^{|\operatorname{Re}z|C_\tau T})\). With sufficiently small \(c\), then a sufficiently small fixed complex disk, this proves a negative power absolute error by independent smooth-symbol calculus. The stronger pointwise \(z\)-dependence in (3) follows from the coupling.

## 3. Real tilts: relative comparison without a tilt-dependent Ehrenfest constant

For samples \(f:X_N\to\mathbb C\), let
\[
 Q_N(f)=N^{-1}\sum_{x\in X_N} f(x)P_x,\qquad
 \gamma_m=\langle v,\widetilde W_m v\rangle .
\]
The map is unital and positive. One has **exactly** \(Q_N(e_m)=\overline{\gamma_m}\,\widetilde W_m\) for every integer \(m\): its \((y,y')\) entry vanishes on summing \(d\) unless \(y'=y+l\bmod N\); the remaining sum, after \(a=y-t\), is \(\omega^{ky}\sum_t\omega^{-kt}v(t)v(t+l)\). This is precisely the claimed entry including the midpoint phase. Thus, by (8),
\[
 \|Q_N(b|_{X_N})-\operatorname{Op}_N(b)\|
       \le C N^{-1/2}\|b\|_{C^6}.                                         \tag{9}
\]
Apply scalar Jensen to the spectral measure of \(B_N\) at \(v_x\):
\(\exp(s\langle v_x,B_N v_x\rangle)\le\langle v_x,e^{sB_N}v_x\rangle\).
Average this using the tight frame; (7)–(8) give a lower comparison for \(Z_N(s)\) with \(N^{-2}\sum_x e^{sb(x)}\) times \(e^{-|s|C\delta_N}\).
Conversely let \(f_\ell\) be eigenvectors of \(Q_N b\). Each of its eigenvalues is the convex average \(\sum_x N^{-1}|\langle f_\ell,v_x\rangle|^2 b(x)\). Scalar Jensen, now summing over \(\ell\), gives \(\operatorname{tr}_N e^{sQ_N b}\le N^{-2}\sum_x e^{sb(x)}\). Ordered eigenvalues of \(B_N\) and \(Q_N b\) differ by \(O(\delta_N)\) by the min–max principle and (9). This multiplies the upper bound by at most \(e^{|s|C\delta_N}\); no operator-monotonicity of the exponential is used. On each jitter cell the oscillation from \(b(x)\) to the true \(b_T(y)\) is at most \(C\delta_N\). This final relative Riemann comparison proves (2) for *all* real \(s\).

## 4. Pressure, fluctuations, and eigenstate upper bounds

The smooth area-preserving map is a mixing Anosov diffeomorphism conjugate to the hyperbolic toral automorphism. Area is the equilibrium for its unstable geometric potential \(-\phi\) and \(P_F(-\phi)=0\). The finite Markov coding of this equilibrium and Hölder transfer spectral gap are as used in [the physical pressure proof, §3](physical_primitive_diagonal_phase_modulus_joint_20261208.md). Standard real Gibbs cylinder estimates give, for every compact real tilt interval,
\[
 \log M_T(s)=T\Lambda(s)+O(1)                                               \tag{10}
\]
uniformly there. Explicitly, on each length-\(T\) cylinder the variations of \(S_T h,S_T\phi\) are bounded independent of \(T\); for a two-sided coding these variations sum geometric tails from both endpoints. The cylinder mass for \(-\phi\) is comparable to \(e^{-S_T\phi-TP(-\phi)}\). Reweight by \(e^{sS_T h}\) and sum. The cylinder normalization for the Gibbs state of \(-\phi+sh\) makes that partition comparable to \(e^{TP(-\phi+sh)}\), with constants locally uniform by the Hölder transfer spectral gap (or bound the two-sided coboundary uniformly for \(s\) in a compact interval and apply the one-sided positive transfer operator). This is a true area calculation, not a periodic-point prefactor assumption. Real pressure is analytic at each real tilt; \(\Lambda'(0)=0\), and its second derivative is the absolutely convergent correlation sum (4). See [Parry–Pollicott, Chapters 2 and 4](https://www.numdam.org/item/AST_1990__187-188__1_0/).

The variance-zero criterion says a Hölder observable of a mixing Gibbs system has zero asymptotic variance if and only if it is cohomologous to its equilibrium mean. At a protected fixed point \(p=(0,0)\), \(h(p)=1-\mu\), and the [exact literal normalization](primitive_edge_normalization.md) gives
\[
                100\tau^2<1-\mu<106\tau^2.                                 \tag{11}
\]
A centered continuous coboundary has zero sum on this fixed orbit. Equivalently under a Markov coding a periodic point above it exists (its finite fibre is permuted, hence periodic), giving the same contradiction on the code. Thus \(v>0\); it is **not** the single-time variance of \(h\) or the unrelated geometric log-Jacobian variance. Indeed \(\Lambda''(s)>0\) for all real \(s\): a coboundary plus any constant would have to have the same integral for area and for the fixed orbit, contradicting (11).

The classical Gibbs Berry–Esseen theorem gives \(d_K((b_T/\sqrt{Tv})_*dx,\mathcal N(0,1))=O(T^{-1/2})\); see [Coelho–Parry, *Central limit asymptotics for shifts of finite type*, Chapter IV in Coelho's dissertation](https://wrap.warwick.ac.uk/id/eprint/67095/1/WRAP_THESIS_Coelho-Filho_1990.pdf#page=58). The one-sided result suffices: the Hölder change to a future function contributes a bounded coboundary to the unscaled sum, and a shift of \(O(T^{-1/2})\) costs \(O(T^{-1/2})\) against the smooth Gaussian when combined with the one-sided bound. No nonlattice condition is needed at this order. The coupling (1) makes \(|\lambda_\ell-b_T(y)|>1\) have probability \(O(N^{-2\eta})\); shifting the Gaussian argument by \(1/\sqrt{Tv}\) gives the claimed operator Berry–Esseen rate. For fixed real \(u\), (2),(10) and the pressure Taylor expansion bound \(\int e^{u\lambda/\sqrt T}d\sigma_N(\lambda)\) uniformly in \(N\). This uniform exponential integrability yields all fixed moment limits.

Equations (2),(10) give the limiting scaled log-Laplace transform \(\Lambda\) on the whole real axis. The measures of \(B_N/T\) are supported in a common compact interval; differentiability on all of \(\mathbb R\) yields the full Gärtner–Ellis principle, with no slope or steepness assumption at a finite endpoint. For moderate deviations use \(s=u a_N/\sqrt T\) in (2),(10): \(a_N^{-2}\log Z_N(s)\to u^2v/2\), locally uniformly in finite \(u\) by the \(O(1)\) control and Taylor expansion. Exponential tightness at the moderate scale follows by taking arbitrary fixed positive and negative \(u\) in Chernoff's inequality. This proves both moderate bounds by Gärtner–Ellis. No local limit theorem is used.

In any \(U_N\)-eigenbasis \(\langle\psi_\ell,B_N\psi_\ell\rangle=T d_\ell\) exactly. Scalar spectral Jensen gives
\[
  N^{-1}\sum_\ell e^{sT d_\ell}\le Z_N(s),\qquad
  N^{-1}\sum_\ell |\sqrt T\,d_\ell|^{2k}
      \le \operatorname{tr}_N |B_N/\sqrt T|^{2k}.
\]
This proves (5) and the stated upper deviations: apply exponential Chebyshev and optimize, covering closed compact sets by finitely many neighborhoods associated to their optimizing tilts; exponential tightness handles tails. Similarly any subsequential weak limit of \(\sqrt T d_\ell\) is dominated in convex order by \(\mathcal N(0,v)\): use convex Lipschitz tests (and common zero limiting mean from (1)); exponentially bounded moments also follow by Jensen. The argument gives no converse Jensen inequality for these eigenbases.

## 5. Genuine large eigenvalues on both tails, including a protected spectral edge

The coherent vector estimate (8) and the order bounds \(\min_x b(x)I\le Q_N b\le\max_x b(x)I\) show, after jitter, that **both** ordered spectral extrema of \(B_N\) differ from the corresponding extrema of \(b_T\) by \(O_\tau(N^{-\eta})\) in the unscaled sum. Since \(\cos\Phi_\tau\le1\) everywhere and equals one at the fixed point \(p\),
\[
        \lambda_{\max}(B_N)=T(1-\mu)+O_\tau(N^{-\eta}),\qquad
        \|(B_N-T(1-\mu))v_p\|=O_\tau(N^{-\eta}).                          \tag{12}
\]
This is compatible with a Gaussian on the much smaller \(\sqrt T\) scale.

There is also a negative witness on the actual continuation of the two-cycle \((1/4,1/8),(1/4,7/8)\). Its period mean of \(\Phi_\tau/\tau\) is \(>19\); see the explicit trigonometric calculation and bounded-time continuation in [the joint quadrature note](physical_edge_joint_law.md). Write \(\Psi=\Phi_\tau/\tau\). Since \(\|\Psi\|_\infty<41\), Taylor's inequality gives
\[
 \langle h\rangle_{\mathcal O_2}
 \le (1-\mu)-\tfrac12\tau^2\langle\Psi^2\rangle_{\mathcal O_2}
                         +41^4\tau^4/24 <-74\tau^2 .
\]
Use \(\langle\Psi^2\rangle\ge\langle\Psi\rangle^2>361\) and (11); the small classical offset at an odd final orbit clock is \(O_\tau(1)\) in the sum. In particular \(\limsup\lambda_{\min}(B_N)/T\le\langle h\rangle_{\mathcal O_2}<-74\tau^2\).

More than a single outlier is forced. Write \(\chi_p=\phi(p)\), \(\chi_2=\langle\phi\rangle_{\mathcal O_2}\). For every fixed \(0<d<70\tau^2\),
\[
 \liminf_N T^{-1}\log \frac{\#\{\lambda_\ell(B_N)>dT\}}N\ge-\chi_p,
 \qquad
 \liminf_N T^{-1}\log \frac{\#\{\lambda_\ell(B_N)<-dT\}}N\ge-\chi_2.       \tag{13}
\]
Indeed if an invariant orbit probability has mean \(x\), then the pressure variational principle gives \(I(x)\le\int\phi\,d\rho-h_\rho(F)\). Apply the LDP open-set lower bound at the two periodic means, whose entropies are zero. With \(c\max(\chi_p,\chi_2)<1\) this supplies \(N^{1-c\chi_p-o(1)}\) and \(N^{1-c\chi_2-o(1)}\) eigenvalues respectively, even though each fraction is exponentially small in \(T\) by the LDP upper bound. These are eigenvalues of a physical Hermitian observation operator, not new phases or scarred Floquet eigenstates.

## Precedents and scope

The pressure, Gibbs CLT and eigenfunction large deviation strategies are established: see the cited classical results, [Schubert, §4, perturbed torus quantum ergodicity](https://arxiv.org/abs/math-ph/0503045), [Anantharaman–Rivière, quantum large deviations for Anosov geodesic dynamics](https://arxiv.org/abs/1007.4343), and [Schenck on damped quantized maps](https://arxiv.org/abs/0811.3134). Those settings/results should not be rebranded as discoveries here. The specific conclusions are the true nonlinear edge operator with its only-Hölder principal symbol and growing cutoff, the absolute power-accurate coherent probability coupling, the global real relative partition comparison with the same logarithmic time, and the explicit protected extrema and tail witnesses for its literal physical model. We claim no classification of all prior Szegő-type semiclassical laws. The companion finite replay checks frame/quantization conventions and finite models; it cannot establish the classical mixing, the logarithmic limit, or the BGS eigenphase law.
