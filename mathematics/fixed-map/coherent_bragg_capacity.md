# Coherent Bragg capacity in weak local limits of finite spectra

**BGS-TRACE-390 (scoped).** This note addresses arbitrary finite spectra, not a recurrence theorem for the fixed quantum map.

Let \(e(t)=\exp(2\pi i t)\). For each \(N\) let \(y_{1,N},\ldots,y_{N,N}\) be arbitrary points of the unfolded circle of circumference \(N\), multiplicities allowed. At a uniform origin \(x\) modulo \(N\) put
\[
  \Xi_N(x)=\sum_{j=1}^N\sum_{n\in\mathbb Z}\delta_{y_{j,N}-x+nN},
  \qquad T_N(k)=N^{-1}\sum_{j=1}^N e(ky_{j,N}/N).
\]
Assume that \(\Xi_N\) converges in law in the vague topology to \(\Xi\), and **the limit retains the intensity** \(\mathbb E\Xi(dt)=dt\). Stationarity passes to the limit. For the Bragg-mass assertions assume in addition \(\mathbb E[\Xi([0,1])^2]<\infty\); the dynamical section drops this assumption. Neither ergodicity nor **uniform integrability of prelimit squares** is required. Write \(\mu\) for the *centered* covariance spectral measure, in the convention
\[
  \mathbb E|\Xi(f)-\textstyle\int f|^2
  =\int |\widehat f(s)|^2\,d\mu(s),\qquad
  \widehat f(s)=\int f(t)e(-st)\,dt,\quad f\in C_c^\infty(\mathbb R).
  \tag{1}
\]
This is a nonnegative tempered Radon measure; it omits the deterministic forward peak contributed by the mean. It need not omit a random invariant-density component at zero. For completeness, the second moment measure in coordinates \((x,h=y-x)\) is \(dx\,\gamma_2(dh)\) by translation invariance and uniqueness of Haar measure. Its local finiteness follows by Cauchy–Schwarz and stationarity; in particular \(\gamma_2([u,u+1])\) is bounded uniformly in \(u\), using \(x\in[0,1]\) and \(y\in[u,u+2]\). Subtract \(dh\) for centering. The resulting signed reduced covariance is positive definite by its quadratic form (the variance); its Fourier transform is the positive tempered measure in (1), by Bochner–Schwartz. For the standard variance/diffraction formulation see [Björklund & Byléhn, §4, Theorem 4.1 and Definition 4.2](https://doi.org/10.1007/s00208-026-03349-0). Our formulas use frequency in turns, not radians.

## The finite coherent-profile theorem

Along a subsequence take a **fixed** \(J<\infty\) of pairwise distinct nonzero integral frequencies \(k_{1,N},\ldots,k_{J,N}\) at each \(N\). Suppose
\[
    k_{j,N}/N\longrightarrow\kappa_j\in\mathbb R,
    \qquad |T_N(k_{j,N})|\longrightarrow d_j.
\]
The limiting frequencies are allowed to coincide. For every attained frequency \(\kappa\),
\[
       \boxed{\displaystyle
       \sum_{j:\,\kappa_j=\kappa} d_j^2\ \le\ \mu(\{\kappa\}).}
       \tag{2}
\]
Equivalently, the finite positive atomic measure \(\sum_j d_j^2\delta_{\kappa_j}\) is bounded **as a measure** by \(\mu_{\rm pp}\), the pure point part of \(\mu\). The squared heights of distinct coherent finite-volume modes landing on one Bragg atom must share its mass; bounding each separately loses that information. Repeating an identical finite \(k\) is not allowed. The sign of \(k\) is unrestricted, but \(k=0\) is excluded: \(T_N(0)=1\) is the removed mean, not a centered mode.

**Finite, bounded-observable estimate.** For any complex \(f\in C_c^\infty\), put \(X_N=\Xi_N(f)-\int f\). Choose \(g\in C_c,\ g\ge|f|\), \(g\ge0\), and put \(Z_N=\Xi_N(g)\), \(m_g=\int g\). Given \(A>|\int f|\), set \(B=A-|\int f|\). Then, at every \(N\),
\[
\begin{split}
 \left(\sum_{j=1}^J |T_N(k_{j,N})\widehat f(k_{j,N}/N)|^2\right)^{1/2}
 \le{}&\left(\mathbb E\min(|X_N|^2,A^2)\right)^{1/2}\\
       &+\sqrt J\,\big[\mathbb E(B-Z_N)_++m_g-B\big].
\end{split} \tag{3}
\]
Both random observables on the right are bounded and continuous in the local point measure for fixed \(A,f,g\); the bracket is nonnegative despite the constant subtraction.

**Proof.** Unfolding one period and making the change of variable \(t=y_{j,N}-x+nN\) gives \(\mathbb E\Xi_N(g)=\int g\) and, for \(k\ne0\),
\[
    \mathbb E[X_N e(kx/N)]=T_N(k)\widehat f(k/N).
    \tag{4}
\]
The torus characters \(e(-k_{j,N}x/N)\) are orthonormal. Clip \(X_N\) **radially** to the disk of radius \(A\): \(C_A(z)=z\min(1,A/|z|)\), with \(C_A(0)=0\). Bessel's inequality bounds the Euclidean norm of the coefficients of \(C_A(X_N)\) by \(\left(\mathbb E\min(|X_N|^2,A^2)\right)^{1/2}\). Each coefficient of the omitted part has absolute value at most \(\mathbb E(|X_N|-A)_+\). Since \(|X_N|\le Z_N+|\int f|\), its tail is bounded by
\[
  \mathbb E(Z_N-B)_+=\mathbb E(B-Z_N)_+ +m_g-B.
\]
The triangle inequality gives (3). No finite-system square-moment bound enters it.

For clarity, the first-moment uniform-integrability step is genuine, not an invocation of second-moment convergence: \(Z_N\Rightarrow Z=\Xi(g)\) and \(\mathbb E Z_N=m_g=\mathbb E Z\). For any fixed \(B\ge0\), \(\mathbb E(Z_N-B)_+\to\mathbb E(Z-B)_+\) by the bounded deficit identity above. The limit tends to zero as \(B\to\infty\), and each of finitely many early \(N\) has an integrable tail. This proves uniform integrability of \(Z_N\) (use \(u\mathbf1_{u>2B}\le2(u-B)_+\)), hence of the complex \(X_N\) in absolute value by the envelope.

In (3) pass to the weak limit at fixed \(J,A,f,g\). Then send \(A\to\infty\); the deficit bracket vanishes and monotone convergence applies only to the **limit** square. We obtain
\[
      \sum_j d_j^2 |\widehat f(\kappa_j)|^2
           \le \mathbb E|\Xi(f)-\textstyle\int f|^2.                 \tag{5}
\]
Choose \(w\in C_c^\infty,\ \int w=1\) and \(f(t)=L^{-1}w(t/L)e(\kappa t)\); then \(\widehat f(s)=\widehat w(L(s-\kappa))\). Now, after (5), take \(L\to\infty\). This tends to one at \(\kappa\) and zero elsewhere. For \(L\ge1\) its square is dominated by \(C_{w,M}(1+|s-\kappa|)^{-M}\) for any \(M\), integrable against \(\mu\) for sufficiently large \(M\) by temperedness. Equation (1) gives (2). In particular there is no moving test \(L=L_N\), nor an exchange of the weak limit with unbounded prelimit variances. More generally the argument applies to nonnegative weighted circle configurations of total mass \(N\), replacing the normalized trace by the normalized Fourier coefficient.

## All peaks of a fixed positive height, without assuming their number

For compact \(K\subset\mathbb R\) and \(\delta>0\) consider the full set
\[
       H_N(K,\delta)=\{k\in\mathbb Z\setminus\{0\}: k/N\in K,\ |T_N(k)|\ge\delta\}.
\]
It satisfies
\[
\begin{split}
 \limsup_N\#H_N(K,\delta)
 &\le\sum_{\kappa\in K}\left\lfloor {\mu(\{\kappa\})\over\delta^2}\right\rfloor,\\
 \limsup_N\sum_{k\in H_N(K,\delta)} |T_N(k)|^2
 &\le \sum_{\kappa\in K:\,\mu(\{\kappa\})\ge\delta^2}\mu(\{\kappa\}).
\end{split}                                                            \tag{6}
\]
Terms for non-atoms in the first sum are zero. If cardinalities were unbounded, take any fixed \(J>\mu(K)/\delta^2\) distinct members along a subsequence and extract limits in \(K\times[\delta,1]\); (2) gives a contradiction. Thus along a subsequence realizing each limsup one can fix the entire cardinality and extract all the locations and heights. Group them by their limiting atoms and apply (2) again to obtain both inequalities. The same argument for a shrinking band around \(\kappa\) gives an eventual upper bound \(\lfloor\mu(\{\kappa\})/\delta^2\rfloor\) on the number, and a limsup energy bound \(\mu(\{\kappa\})\).

For an atomless centered diffraction measure, (6) implies uniform vanishing of individual normalized traces on every compact linear band. For Sine₂ this specializes to the [existing linear-time trace obstruction](weak_sine2_linear_trace_necessary_20261129.md); it is not a new verification or refutation of BGS for the fixed kicked map. The additional information is quantitative mode sharing when atoms *are* present. No equivalence or assertion of a converse for an arbitrary target is made.

## A sharp simultaneous splitting of every nonzero lattice atom

Let \(a:\mathbb R/\mathbb Z\to\mathbb R\) be Lipschitz and let \(y_{\ell,N}=\ell+a(\ell/N)\pmod N\), \(0\le\ell<N\). The lifted points are strictly ordered if \(N>\operatorname{Lip}(a)\), so these are simple spectra eventually. Write the uniform origin as \(q+t\) with \(q\) uniform on \(\{0,\ldots,N-1\}\), \(t\) independent uniform on \([0,1)\). In any fixed bounded test window, compare \(\ell=q+p\) to the frozen shifted lattice with locations \(p+a(q/N)-t\). Only \(|p|\le C_R=R+\|a\|_\infty+2\) can enter either window of radius \(R\); the displacement of corresponding points is at most \(C_R\operatorname{Lip}(a)/N\). Therefore the difference of each compact continuous test is uniformly small, by its modulus of continuity and at most \(2\lceil C_R\rceil+1\) contributing points. Conditional on \(q\) the frozen process has exactly the law of \(\mathbb Z+U\) for uniform \(U\bmod 1\). This coupling proves vague convergence in law to the randomly shifted lattice. Periodizing \(f\) and applying Parseval in \(U\) gives its centered diffraction \(\mu=\sum_{m\in\mathbb Z\setminus\{0\}}\delta_m\).

For any fixed nonzero integer \(m\) and any fixed integer offset \(j\), a direct Riemann sum gives
\[
\begin{split}
 T_N(mN+j)&={1\over N}\sum_{\ell=0}^{N-1}
  e\left(j\ell/N+(m+j/N)a(\ell/N)\right)\\
 &\longrightarrow c_{m,j}:=\int_0^1 e(ma(t))e(jt)\,dt .
\end{split}                                                            \tag{7}
\]
The term \(j a/N\) is uniformly negligible. With \(A=\|a\|_\infty\) and \(D=\operatorname{Lip}(a)\), an elementary error bound is \(\pi(|j|+|m|D+2|j|A)/N\): apply the Lipschitz left-endpoint Riemann estimate and then bound the carrier mismatch. For **each** nonzero \(m\), Parseval on the unit circle gives \(\sum_{j\in\mathbb Z}|c_{m,j}|^2=1=\mu(\{m\})\). These are sums of the individual fixed-offset limits, not fixed-\(N\) sums of all offsets. The one sequence realizes all those splittings simultaneously.

To see nontrivial exact splitting, choose \(0<r<1\), \(z=e(t)\), and
\[
 e(a(t))={1-rz^{-1}\over1-rz},
 \qquad a(t)=-\operatorname{Arg}(1-rz)/\pi .
\]
The argument is single-valued, smooth and periodic because the real part of \(1-rz\) is strictly positive. Its geometric expansion is
\[
 e(a(t))=-r z^{-1}+(1-r^2)\sum_{n\ge0} r^n z^n .
\]
Thus \(c_{1,1}=-r\), \(c_{1,-n}=(1-r^2)r^n\) for \(n\ge0\), and \(c_{1,j}=0\) otherwise. Already \(r=1/2\) gives exact nonzero amplitudes \(-1/2,3/4,3/8,3/16,\ldots\) and total squared mass one. At finite \(N\) the DFT of the *unmismatched* multiplier \(e(a(\ell/N))\) is exactly
\[
    -r\mathbf1_{j\equiv1\pmod N}
       +(1-r^2){r^{(-j\bmod N)}\over1-r^N}.
\]
It is not the physical trace (7) unless the extra \(j a/N\) term vanishes; their discrepancy is at most \(2\pi |j|A/N\).

## Why an unthresholded shrinking cloud is different

There are even **simple deterministic** spectra with the weak randomly shifted lattice law and divergent trace energy in a shrinking band about \(\kappa=1/2\), where the centered limit diffraction has no atom. Take \(N=t^4\) for even \(t\ge8\), \(m=J=t^3\). On the unfolded integer lattice replace the first \(m\) points \(0,\ldots,m-1\) by distinct points \(b_\ell=\ell/N^2\), \(0\le\ell<m\). For any \(f\in C_c\), the common-origin mean absolute change is at most \(2m\|f\|_1/N\to0\) by unfolding individual labels. Hence the local weak limit and its intensity are unchanged.

For \(N/2\le k<N/2+J\), the original lattice trace is zero, the removed unnormalized geometric sum has magnitude at most \(1/|\sin(\pi k/N)|\le2\), and each new summand differs from 1 by at most \(2\pi(k/N)\ell/N^2\). The total error of the new sum relative to \(m\) is at most \(2\pi m^2/N^2<1\) for these \(t\). Consequently
\[
  (m-3)/N\le |T_N(k)|\le(m+2)/N,\qquad
  \sum_{N/2\le k<N/2+J}|T_N(k)|^2\ge J(m-3)^2/N^2\sim t\to\infty .
\]
Each individual amplitude tends to zero; only their sum grows. If a sequence on every dimension is desired, use the unmodified lattice at other \(N\). This verifies the necessity of a coherence restriction for general weak limits; it does not supply a violation on the physical BGS spectrum.

## A dynamical obstruction with only retained first intensity

Here the local square-moment hypothesis and the measure \(\mu\) are **not** needed. After further extraction suppose the complex \(T_N(k_{j,N})\to c_j\). The joint laws of \((\Xi_N(x),\chi_{1,N},\ldots,\chi_{J,N})\), \(\chi_{j,N}=e(k_{j,N}x/N)\), are tight since the torus marks are compact. Each joint limit is a stationary extension for
\[
   (\mathcal X,\chi_1,\ldots,\chi_J)\mapsto
       (\tau_h\mathcal X,e(\kappa_1h)\chi_1,\ldots,e(\kappa_Jh)\chi_J)
\]
where \(\tau_h\) moves points by \(-h\). Indeed \(x\mapsto x+h\pmod N\) preserves the finite joint law with frequencies \(k_{j,N}/N\); for every fixed \(h\) the translation is continuous and the torus rotations converge uniformly, so invariance passes by tightness. In the limit the marks remain unit-modulus, mean zero, mutually orthonormal by their bounded mixed moments. The previous first-moment UI passes (4) to the joint law:
\[
   \mathbb E[(\Xi(f)-\textstyle\int f)\chi_j]=c_j\widehat f(\kappa_j).
\]
Projecting \(\overline{\chi_j}\) conditionally onto the process factor gives \(H_j=\mathbb E[\overline{\chi_j}\mid\Xi]\), which satisfies \(H_j(\tau_h\Xi)=e(-\kappa_jh)H_j(\Xi)\) in \(L^2\) for every \(h\), by invariance and equivariance of conditional expectation. It has mean zero and absolute value at most one. If \(c_j\ne0\), a test with \(\widehat f(\kappa_j)\ne0\) makes the pairing above nonzero, so this bounded factor eigenfunction is nonzero. These conclusions hold even if \(\Xi(f)\) has no second moment; it is integrable and \(H_j\) is bounded.

In particular, an **ergodic** retained-intensity target forbids persistent nonzero modes with \(k_N/N\to0\): an invariant bounded function is then constant, whereas \(H_j\) has mean zero. A **weakly mixing** retained-intensity target forbids all persistent nonzero modes at \(|k_N|=O(N)\), since it has no nonconstant translation eigenfunctions. Compactness of any bounded rescaled band gives the corresponding uniform vanishing by subsequence extraction. These conclusions involve only first moments, not the existence of diffraction.

With a local second moment, the conditional projections are a Bessel family (orthogonal projection of an orthonormal family); they need **not** remain orthogonal. In an ergodic process, the eigenspace at a given frequency has dimension at most one, since eigenfunction moduli and same-frequency ratios are invariant. Even then several distinct finite characters can project into the *same* one-dimensional space, exactly as the sharp example shows. This interpretation is consistent with the classical stationary diffraction/dynamics link, e.g. [Lenz & Moody, §§2–3](https://arxiv.org/abs/1111.3617); no assertion that all dynamical eigenfunctions are visible in centered diffraction is needed.

## Bounded complex marks, including channel-wise and matrix bounds

Suppose each finite position also carries a deterministic mark \(a_{\ell,N}\in\mathbb C^r\) with \(\|a_{\ell,N}\|\le M\) uniformly. Translate positions with the origin and keep the marks attached. Assume joint convergence of the marked configurations in the local vague topology (for instance as point measures on position times the compact mark ball), and retained unit intensity of the **unmarked** first marginal. Write \(Y_N(f)=\sum_{\ell,n}a_{\ell,N} f(y_{\ell,N}-x+nN)\) and \(Y(f)\) for its limiting vector. The finite means are \(\mathbb E Y_N(f)=\bar a_N\int f\), \(\bar a_N=N^{-1}\sum_\ell a_{\ell,N}\). The bound \(\|Y_N(f)\|\le M\Xi_N(g)\) with \(g\ge|f|\) gives first-moment UI exactly as above. Taking a test of integral one proves \(\bar a_N\to\bar a\) and \(\mathbb E Y(f)=\bar a\int f\). The identity at each nonzero \(k\) is
\[
 \mathbb E[(Y_N(f)-\bar a_N\textstyle\int f)e(kx/N)]
    = t_N(k)\widehat f(k/N),\qquad
 t_N(k)=N^{-1}\sum_\ell a_{\ell,N}e(ky_{\ell,N}/N).
\]
There is **no conjugate on the mark** in this convention.

If the marked limit has a centered positive semidefinite matrix-valued tempered covariance measure \(\boldsymbol\mu\) normalized by
\[
  \mathbb E[(Y(f)-\bar a\textstyle\int f)(Y(f)-\bar a\textstyle\int f)^*]
     =\int |\widehat f(s)|^2\,d\boldsymbol\mu(s),
\]
and finite second moments for these tests (in particular this holds if the unmarked limit is locally square integrable), then for every fixed family with \(t_N(k_{j,N})\to v_j\in\mathbb C^r\),
\[
    \sum_{j:\,\kappa_j=\kappa} v_jv_j^* \ \preceq\ \boldsymbol\mu(\{\kappa\})
\]
in positive-semidefinite matrix order. Indeed apply the same radial clipping and Bessel argument to the scalar channels \(u^*Y_N(f)\) for each fixed \(u\in\mathbb C^r\), then polarize. For a single complex channel the spectral measure need not be symmetric: the atom on the right is at \(+\kappa\) for the stated Fourier convention, not at a silently reflected frequency. Without second moments the conditional-character argument still gives a nonzero bounded eigenfunction of the **marked** limit whenever any \(v_j\ne0\).

For a unitary \(U_N\) with orthonormal eigenvectors \(\psi_\ell\) and \(U_N\psi_\ell=e(y_{\ell,N}/N)\psi_\ell\), the weights \(a_{\ell,N}=\langle\psi_\ell,A_N\psi_\ell\rangle\) (matrix convention \(a_{\ell,N}=\psi_\ell^*A_N\psi_\ell\)) obey \(|a_{\ell,N}|\le\|A_N\|\) and give \(t_N(k)=N^{-1}\operatorname{Tr}(A_N U_N^k)\). This connects the criterion to diagonal observables but supplies no limit law or measured revival for them. Unmarked weak mixing is **not** enough for a marked conclusion: for any finite configuration, the bounded marks \(a_{\ell,N}=e(-k_N y_{\ell,N}/N)\) give \(t_N(k_N)=1\) identically, regardless of the unmarked local law.

Two sign and sharpness checks are explicit. On the integer lattice with \(4\mid N\) use the mark \(a_\ell=e(-\ell/4)\). A direct four-period Parseval calculation gives \(\mu_a=\sum_{h\in\mathbb Z}\delta_{h+1/4}\): the positive quarter-frequency is visible, the negative quarter-frequency is not. For a simultaneous matrix example, in the slowly displaced lattice above use two channels \(a_{\ell,N}=(1,e(\ell/N))\). In the frozen coupling their limiting mark is constant across the local configuration, equal to \((1,e(S))\) for a uniform \(S\) independent of the random lattice translation (conditional on the macro-index the lattice phase is already exactly uniform). Thus \(\boldsymbol\mu(\{1\})=I_2\); the ordinary lattice's fiber at frequency 1 has unit mass and the mean of the outer product of the mark vector is \(I_2\). At \(N+j\) the trace vectors limit to \((c_{1,j},c_{1,j+1})\). Their outer products sum over \(j\in\mathbb Z\) to \(I_2\) by Parseval and \(\int_0^1 |e(a(t))|^2 e(t)\,dt=0\). As before this is a sum of the fixed-offset limits.
