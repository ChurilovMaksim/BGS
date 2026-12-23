# Principal caustic insertion and rigorous removal of secondary packets

**BGS-TRACE-1029.**

Scope: the literal fixed kick and the horizontal line of ordinary midpoint symbol frequencies (q-Fourier label \(k\), p-Fourier label \(0\)). If one indexes by raw translation components, this is the diagonal multiplication line \((0,k)\); no Fourier-coordinate swap is implicit. This is a linear reduction of the selected four-sewing-cycle insertion to one explicit packet, not cancellation of that packet or of all the Weyl directions.

Write \(K=e^{iN\tau A_N}\), \(U=KM\), and fix \(q_0=1/14\). Write \(S_0=S(q_0,p)\), \(S_1=S_q(q_0,p)\); both are constant in p by the exact invariant-line characteristic calculation. Let \(\beta_0=S_1/(2\pi)\), \(k_0=N\beta_0\) (not necessarily an integer), and restrict \(k\) to \(I_N=\{k:|k-k_0|\le C\sqrt N\}\) for any fixed \(C>0\). Put \(s_k=(k-k_0)/\sqrt N\). Define the exact insertion \(B_{\rm line}=D_{\rm line}M\), where
\[
 D_{\rm line}(q)=\sum_{k\in I_N}|\kappa_{k,0}|^2\kappa_{k,0}e^{2\pi i kq}.
\]
It is a diagonal multiplication matrix in the position basis. Put \(A_{\rm line}=B_{\rm line}U^*=D_{\rm line}K^*\).

## 1. Isolation of the stationary family

We use the **mixed position/input-momentum** graph of the [native plane-wave construction](physical_native_weyl_local_center_phase.md#1-exact-finite-phase-carriers-and-regular-branch-action), not the ordinary midpoint center eikonal. Write \(e_p(q)=N^{-1/2}e^{2\pi iNpq}\) for the mesh Fourier vector. Exact Fourier inversion of \(K\) on the diagonal gives
\[
  \kappa_{k,0}
   =N^{-2}\sum_{q,p\in N^{-1}\mathbb Z/\mathbb Z}
             e^{-2\pi ikq}\sqrt N e^{-2\pi iNqp}(Ke_p)(q).        \tag{0}
\]
The mixed generating function is \(\Theta_t(q,p)=qp+S_t(q,p)/(2\pi)\), so the phase in radians is \(S_t\), satisfying
\(\partial_t S_t=g(q,p+\partial_q S_t/(2\pi))\), \(S_0(q,p)=0\) in this time-dependent notation. Its graph carries input \((\partial_p\Theta_t,p)\) to output \((q,\partial_q\Theta_t)\) by the time-t flow of \((-g_p,g_q)/(2\pi)\). At this vertical line the flow is exactly \((q_0,p)\mapsto(q_0,p+t g_q(q_0,p)/(2\pi))\). Since both \(g\) and \(g_q\) are independent of p there, at \(t=\tau\) we get the exact common value \(S(q_0,p)=\tau g(q_0,p)=S_0\), \(\partial_q S(q_0,p)=\tau g_q(q_0,p)=S_1\) and \(\partial_p S(q_0,p)=0\). This establishes the required slope in the mixed convention of (0).

For quantitative bounds, \(\sum|\widehat g|<2\), \(|k|+|\ell|\le9\), hence \(\|g\|_{.01}<4\) on the complex product strip, speed of the graph flow is bounded by 40 in coordinate maximum norm, and its derivative norm by \(10^4\). For \(0\le t\le\tau\), the flow stays in the strip for initial points with imaginary parts at most .009; its displacement is at most \(40t\), and the derivative displacement at most \(2\cdot10^4t\). Solving its first output coordinate for the first input coordinate at fixed input momentum is a contraction on margin .001, giving the mixed graph holomorphically on the strip .007. In particular \(|S_q/(2\pi)|\le40t\) there. Integrating the mixed Hamilton–Jacobi equation gives \(\|S-\tau g\|_{.007}\le5\cdot10^3\tau^2\) (use \(\|g_p\|\le4\cdot2\pi\cdot9\)), and Cauchy gives \(\|S-\tau g\|_{C^2}\le10^{12}\tau^2\) on the real torus. This is stronger than the convenient \(10^{40}\tau^2\) tolerance used below. The fixed-order transport coefficients are smooth uniformly. For the leading amplitude \(B_0\), direct Taylor expansion of the ordinary Weyl shifts gives zeroth-order coefficient
\(-\sum_{k,\ell}\widehat g(k,\ell)e^{2\pi i(kq+\ell p)+i\ell S_q}(\pi k\ell+\ell^2S_{qq}/2)\).
Its modulus on the real torus is at most \(10^3\) for the literal time; integrating the transport from initial amplitude 1 gives \(\|B_0-1\|_\infty\le 2\cdot10^3\tau\).

The native transport/Duhamel gives the exact rotated grid amplitude in (0) as \(e^{iNS}B_0+E\) with \(N^{-2}\sum_{q,p}|E(q,p)|^2=O_\tau(N^{-2})\), since the normalized Fourier-vector \(\ell^2\) error is \(O_\tau(N^{-1})\) for every mesh p. Taking the p-mean cannot increase this error, and discrete Parseval gives \(\ell^2\) coefficient error \(O_\tau(N^{-1})\) on the whole line. Applying Poisson summation to \(e^{iNS}B_0\) turns (0) into the ordinary Fourier integral; all noncentered aliases are \(O_{\tau,A}(N^{-A})\) per retained coefficient by nonstationarity, since \(k/N\) and \(\nabla S\) stay strictly inside the centered cube. A \(C^2\) error bound suffices for the geometric separation below; analyticity supplies bounded higher derivatives for uniform stationary phase.

Use angles \(\theta=2\pi q,\ \varphi=2\pi p-\alpha_0\). The p-dependent term is \(a(q)\cos\varphi\), \(a=(1+\cos7\theta)(1-\cos\theta)/100\). On a vertical line where \(a=a'=0\), the slope \(g_\theta\) is 0 at \(q=0\) and equals \(-\sin\theta/5+(\cos\theta+\cos2\theta)/50\) at \(\theta=(2j+1)\pi/7\). The seven latter numbers lie respectively in
\[
 (-.057,-.055),\ (-.210,-.207),\ (-.175,-.172),\
 \{0\},\ (.138,.141),\ (.180,.183),\ (.116,.119).
\]
The bounds follow, e.g., by reducing the angles by the quadrant symmetries to \([-\pi/2,\pi/2]\), using \(3.14159265358979<\pi<3.14159265358980\) and Taylor series with remainder at order 14. They separate q0 from every other vertical line. The symbol bounds \(|g_\theta+7\sin7\theta|\le1.96\) and \(|g_{\theta\theta}+49\cos7\theta|<15\) follow from \(|r|\le4,|r'|\le16,|r''|\le114\) in \(\theta\), as in the main certificate. Consequently, in strips of fixed halfwidth \(2\cdot10^{-6}\) in q about the *other* verticals the phase \(S-2\pi(k/N)q\) is q-nonstationary, uniformly for large N and bounded \(s_k\). In the q0 strip \(S_{qq}>0\) uniformly in p, by the strict \(+49\) dominant curvature in \(\theta\), and \(S_q(q_0,p)=S_1\) exactly. Use a smooth q cutoff there equal to one on the half-size strip.

On the rest, the distance to every vertical zero of \(a\) is at least \(10^{-6}\). The elementary sine chord bounds give \(a\ge(392\cdot8/100)(10^{-6})^4>3\cdot10^{-23}\). At a critical point of \(S-2\pi(k/N)q\), in angle derivatives \(|\sin7\theta|<1/3\), so \(|S_{\theta\theta}|>31\tau\). Also \(|\sin\varphi|\le\epsilon/a\), \(\epsilon=10^{40}\tau=10^{-40}\), and \(|S_{\varphi\varphi}|\ge\tau a/2\). Since \(|a_\theta|\le .16\), we have
\[
 |S_{\theta\varphi}|\le\tau(.16\epsilon/a+\epsilon),\qquad
 |S_{\theta\varphi}|^2/|S_{\varphi\varphi}|
 \le 2\tau(.16\epsilon/a+\epsilon)^2/a\ll\tau.
\]
Thus all remaining critical points are Morse, including at the limiting carrier \(k/N=\beta_0\). Their limiting set is finite by compactness, with no accumulation at the q0 line (q-stationarity in its strip occurs uniquely at q0 when \(k/N=\beta_0\)); the other strips are nonstationary. Use fixed disjoint Morse neighborhoods and their analytic continuations for all sufficiently large N. Outside the q0 neighborhood and these finitely many Morse neighborhoods there is a uniform phase gradient gap.

## 2. Two-term Fourier profile and trace-norm residual

Uniform stationary phase in q alone at fixed p near q0, and ordinary two-dimensional stationary phase at the Morse points \((q_j,p_j)\) away from q0, give, uniformly in \(I_N\),
\[
 \kappa_{k,0}=
 N^{-1/2}e^{iNS_0-2\pi i kq_0}A(s_k)
 +N^{-1}\sum_{j=0}^{J}e^{iN c_j-2\pi i kq_j}A_j(s_k)
 +r_k+e_k,                                                     \tag{1}
\]
where \(A,A_j\) are smooth on the fixed compact s interval, \(c_0=S_0\), \(c_j=S(q_j,p_j)\) for \(j>0\), the index 0 denotes the next caustic term, and \(|r_k|\le C_\tau N^{-3/2}\), \(\|e\|_{\ell^2(I_N)}\le C_\tau N^{-1}\). The leading explicit function is
\[
 A(s)=e^{i\pi/4}\int_0^1 B_0(q_0,p)
     \sqrt{\frac{2\pi}{S_{qq}(q_0,p)}}\,
     \exp\left(-\frac{i(2\pi s)^2}{2S_{qq}(q_0,p)}\right)\,dp.    \tag{2}
\]
This profile is explicit. On the invariant line \(g_p=g_{qp}=g_{pp}=0\), so the mixed transport has zero speed and zero zeroth-order coefficient there; hence \(B_0(q_0,p)=1\) exactly. Differentiating the mixed eikonal twice in q at q0 kills all its chain-rule cross terms:
\[
 \partial_t (S_t)_{qq}(q_0,p)=g_{qq}(q_0,p+t g_1/(2\pi)),\qquad
 g_1=g_q(q_0,p).
\]
Writing \(g(q,p)=g_{\rm base}(q)+a(q)\cos(2\pi p-\alpha_0)\), this gives the exact positive curvature
\[
 S_{qq}(q_0,p)=\tau g_{\rm base}''(q_0)+
 \tau a''(q_0)\operatorname{sinc}(\tau g_1/2)
     \cos(2\pi p-\alpha_0+\tau g_1/2),\qquad \operatorname{sinc}x=\sin(x)/x .
\]
Thus (2) is a one-dimensional Fresnel average over this positive sinusoidal curvature, and the p-phase origin drops from that average.

Here is the parameter bookkeeping. Near q0 the stationary point at parameter \(s\) is \(q_0+2\pi s/(S_{qq}\sqrt N)+O(N^{-1})\) with uniform derivatives. Expanding its phase value times N to one further order gives the quadratic phase in (2), a term N^-1/2 times a smooth function of s and p, and \(O(N^{-1})\); the principal stationary amplitude similarly expands to next order. The usual one-dimensional stationary-phase remainder \(O(N^{-3/2})\) in q is uniform in p. At a Morse point the critical value derivative in \(k/N\) is \(-2\pi q_j\); its quadratic term times N is a fixed quadratic in s, and the cubic Taylor remainder is \(O(N^{-1/2})\). The stationary amplitude is of order \(N^{-1}\) and its variation is \(O(N^{-3/2})\). Nonstationary charts are \(O(N^{-A})\) for any fixed A. These facts give (1), with the separate exact HS WKB remainder retained. In particular \(|\kappa_{k,0}|=O_\tau(N^{-1/2})\) pointwise in \(I_N\), and \(A(0)\ne0\) by \(B_0(q_0,p)=1\) and positive real curvature.

For the leading cubic Fourier packet set
\[
 D_0(q)=N^{-3/2}e^{iNS_0}
       \sum_{k\in I_N}|A(s_k)|^2A(s_k)e^{2\pi i k(q-q_0)} .       \tag{3}
\]
The linear term in expanding \(F(z)=|z|^2z\) around the leading coefficient \(z\) is \(2|z|^2w+z^2\bar w\). Inserting the secondary terms of (1) shows \(D_{\rm line}-D_0\) is a finite sum of order \(N^{-2}\) Fourier packets on the same interval, at spatial carriers \(q_j\) and \(2q_0-q_j\), plus an \(\ell^2\) Fourier error \(O_\tau(N^{-2})\). Indeed the sum of quadratic secondary terms and the \(r_k\) perturbations is pointwise \(O(N^{-5/2})\) over \(O(\sqrt N)\) coefficients; the \(e_k\) perturbation costs at most \(C N^{-1}\|e\|_{\ell^2}=O(N^{-2})\) by the cubic Lipschitz bound in the uniformly \(O(N^{-1/2})\) coefficient region.

For any smooth compact-interval profile \(F\), a hard-band sum \(\sum_{k\in I_N}F(s_k)e^{2\pi i k(q-\xi)}\) is bounded by \(C_F\min(\sqrt N,d_{\mathbb T}(q,\xi)^{-1})\): use the trivial count and discrete summation by parts including the two endpoints. Its mean absolute value over \(q\in N^{-1}\mathbb Z/\mathbb Z\) is \(O_F(\log(2+N))\) uniformly in the carrier \(\xi\), by sorting points by distance from \(\xi\). Orthogonality on the sampled grid identifies the Fourier \(\ell^2\) norm with the normalized HS norm, and normalized trace norm is bounded by normalized HS norm. This proves
\[
 \|(D_{\rm line}-D_0)K^*\|_{1,N}\ll_\tau N^{-2}\log(2+N),\qquad
 |D_0(q)|\ll_\tau \frac{N^{-1}}{1+\sqrt N d_{\mathbb T}(q,q_0)}. \tag{4}
\]
In particular \(\|D_0K^*\|_{1,N}\ll_\tau N^{-3/2}\log(2+N)\). At fixed \(x=\sqrt N(q-q_0)\), after removing the carrier \(e^{iNS_0+2\pi i k_0(q-q_0)}\), the quantity \(ND_0(q)\) tends uniformly on compact \(x\)-intervals to \(\int_{-C}^{C}|A(s)|^2A(s)e^{2\pi i sx}\,ds\) by uniform Riemann-sum convergence. A smooth frequency taper gives rapid spatial tails instead of the hard-window inverse-distance tails. It is not necessary to modify the given hard-window insertion for (4).

## 3. Vanishing of the secondary part in the actual timed c=4 coefficient

Use the exact linear formula (9) of the four-cycle reduction with any selected \(A\). For fixed positive support and specified signed exponents \(\Delta_1,\ldots,\Delta_4\), their sum zero, the combined absolute duration-count × \(N^{4-k}\) × first clock difference is \(O_k(N^{-1})\). If at least one cycle is mixed, fix that cycle's opposite-sign variable pair and one variable in each other cycle; from the four exponents and the upper shore sum the corresponding five-variable minor is unimodular. There are \(O(N^{k-5})\) durations at each J. Summing the absolute first differences over J costs \(O(1)\). If all cycles are monochrome, fix one duration per cycle from the four exponents; J itself is then fixed by the upper exponents. The count is \(O(N^{k-4})\), and the fixed clock first difference costs \(O(N^{-1})\). The finite number of patterns changes only the constant. Thus uniformly in A,
\[
 |\mathcal S_{k,4}^{\rm lin}(A)|
 \ll N^{-1}\|A\|_{1,N}
       \left(\sum_{|j|\le 2N}|q_j|\right)^3
 \ll_\tau \frac{N^2}{(\log N)^{3/2}}\|A\|_{1,N}.
\]
In the first inequality the free three bare exponents determine the charged one. The native trace cap is the same one as in the three-cycle proof. Applying it to (4) gives \(O_\tau((\log N)^{-1/2})\). The secondary Morse packets, the next caustic profile, and the exact WKB error can all be discarded from the original hard-window contribution to this c=4 linear term. Only \(A_0=D_0K^*\) remains, with no averaging over phases. This reasoning also applies to the stated linear mirror correction by adjunction.

## 4. Dynamical scope and what stays open

For the principal packet the surviving charge is exactly
\[
 t_j=\operatorname{tr}_N(U^j A_0)
     =\operatorname{tr}_N(D_0 M U^{j-1}).                         \tag{5}
\]
In particular, for \(j\ge1\) the native plane-comb entrywise proof applies to \(M U^{j-1}\): one of the forward analytic kernel edges is now bare (\(G=0\), amplitude \(1\)), the same uniformly definite internal quadratic Hessian and contour bounds hold, and lattice homology is unchanged. Hence \(|t_j|\ll_\tau C_0^j N^{-2}\log(2+N)\) on that positive short range by (4). It is not a useful bound at \(j\asymp N\). For a specified charged exponent \(j\), the uncharged triple convolution at \(-j\) is bounded by \(\|q\|_{\ell^1}\|q\|_{\ell^2}^2\ll_\tau N^2/(\log N)^{3/2}\). Consequently **any** \(O(\sqrt N)\) charged exponents, of either sign and including zero, have total bound \(O_\tau((\log N)^{-1/2})\) from \(|t_j|\le\|A_0\|_{1,N}\), (4) and the exponent-vector count. In particular zero and short-time terms cannot cause failure of cancellation of the line contribution.

A separate dynamical estimate controls the squared diagonal charge norm. Let \(\mathcal P\) be the normalized-HS orthogonal projection onto the commutant of U. Cut the position multiplier to \(d(q,q_0)\le N^{-1/3}\); call it \(D_{\rm in}\) and put \(A_{\rm in}=D_{\rm in}K^*\). Its rank is \(O(N^{2/3})\). By summing the inverse-distance tail in (4), \(\|A_0-A_{\rm in}\|_{2,N}=O(N^{-5/4-1/12})\), while \(\|A_0\|_{2,N}=O(N^{-5/4})\) by discrete Parseval. At every nonzero r the exact autocorrelation is
\[
  \langle A_{\rm in},\operatorname{Ad}(U)^rA_{\rm in}\rangle_{2,N}
   =N^{-1}\operatorname{Tr}\big(D_{\rm in}^*U^rD_{\rm in}K^*U^{-r}K\big).
\]
The ordinary HS norm of \(D_{\rm in}^*U^rD_{\rm in}\) is at most \(\max_{x,y}|(U^r)_{xy}|\,\|D_{\rm in}\|_{\rm HS}^2\ll_\tau C_0^{|r|}N^{-2}\) by the [native flatness theorem](fixed_power_plane_comb_flatness.md), also for negative r by adjunction. Converting to the ordinary nuclear norm costs at most the square root of the rank, and the factor \(N^{-1}\) is retained. The bound is \(O_\tau(C_0^{|r|}N^{-8/3})\). Restoring the tail costs \(O_\tau(N^{-31/12})\) by HS Cauchy. Thus for \(1\le |r|\le H=\lfloor\log N/(12\log C_0)\rfloor\) all autocorrelations are \(O_\tau(N^{-31/12})\). Since \(\mathcal P A_0\) is the same projection of each conjugate, normalized-HS Cesàro gives
\[
 \|\mathcal P A_0\|_{2,N}^2\ll_\tau N^{-5/2}/\log N,\qquad
 \sum_j|\langle\psi_j,A_0\psi_j\rangle|^2
       \ll_\tau N^{-3/2}/\log N
\]
in any orthonormal eigenbasis \((\psi_j)\), even with degeneracies. This is a genuine cat-propagation gain for the line, but only logarithmic; its individual trace consequence is weaker than (4) and it does not supply the needed c=4 estimate.

For the exact line insertion the zero-clock trace equals \(\sum_{k\in I_N}|\kappa_{k,0}|^4=N^{-3/2}\int_{-C}^C |A(s)|^4\,ds+O_\tau(N^{-2})\), positive to leading order. Thus the exact line packet is not an exact commutator with U. This is not a lower bound for the timed insertion. To show why fixed-time localization alone gives no uniform stronger long-time bound, one can round the actual eigenphases of U to nearest \(T\)-th roots at any prescribed \(T\asymp N\), obtaining a comparator \(U'\) with \(\|U'-U\|\le\pi/T\) and \((U')^T=I\). It keeps the kick K and the exact line profile unchanged if its second factor is \(M'=K^*U'\). Its fixed-time principal classical dynamics are unchanged under the \(O(N^{-1})\) change, but its charge at T is the positive zero-clock charge. This comparator **does not have the original exact metaplectic factor**, does not rule out signed or averaged native cancellation, and is only an obstruction to inferring a uniform stronger Heisenberg-time marked trace bound from the local kick profile and fixed-time classical propagation alone.

The presently uncontrolled part is the long-time N-scale trace family (5) with this single explicit leading packet, correlated with the three untouched traces as in the original (9). Neither locality of \(D_0\) nor the short-time propagation estimates provide that correlation bound.
