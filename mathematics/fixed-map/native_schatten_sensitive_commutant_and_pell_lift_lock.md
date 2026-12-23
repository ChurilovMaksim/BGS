# Schatten-sensitive native graph coercivity and Pell-root locking at \(N^{-2}\)

**Claim:** `BGS-TRACE-1102`.

The literal pin, finite observation exceptions, cutoff division (Q1), unrestricted polynomial gap with exponent \(\alpha>0\), and entropy-based fixed-cutoff mass are as in the [native polynomial commutant theorem](native_polynomial_commutant_gap.md). This consequence uses the full unrestricted theorem, not only its bounded-op variant. There is no assumption concerning the value of \(q_T\), and the theorem is not a bound for unmarked microscopic energy. All Schatten norms below use normalized trace: \(\|X\|_{p,N}=(N^{-1}\operatorname{Tr}|X|^p)^{1/p}\).

## 1. Sparsity-sensitive native coercivity

For every centered native commuter \(X\) with \(\|X\|_{2,N}=1\), put \(s=\|X\|_{1,N}\in[N^{-1/2},1]\). For all sufficiently large native \(N\), with a uniform constant \(c>0\),
\[
 \|[A_N,X]\|_{2,N}\ \ge\ c\max\{N^{-1+\alpha},\, (Ns)^{-1}\}.                       \tag{1}
\]
The first term is the already audited stationary graph theorem. Here is the second. Let \(\chi\) be its fixed cutoff, \(X^\chi=C_\chi X C_\chi\) with \(C_\chi=\operatorname{Op}_N(\chi)\). The cutoff-mass argument in that theorem proves: every sequence of norm-one native commuters with \(\|[A_N,X]\|_{2,N}\to0\) has \(\liminf\|X^\chi\|_{2,N}\ge\kappa>0\), for the same \(\chi,\kappa\); this part needs no rate assumption, logarithmic average, or low-frequency argument. Indeed every doubled Husimi accumulation is supported on the finite-exception observation relation, its first marginal is an eigenstate mixture, and the same fixed-cutoff entropy argument applies.

For any centered Weyl harmonic \(W_v\), \(|\operatorname{tr}_N(W_v^*X^\chi)|\le \|X^\chi\|_{1,N}\le C s\). Thus for \(R\ge1\),
\(\|\Pi_{\le R}X^\chi\|_{2,N}\le C'R s\). Suppose, contrary to (1), a sequence has \(N s\,e\to0\), where \(e=\|[A_N,X]\|_{2,N}\). Since \(Ns\ge\sqrt N\), \(e\to0\), so the cutoff norm has lower bound \(\kappa\). The first term of (1) implies \(s N^\alpha\to0\), hence \(s\to0\). For a sufficiently small fixed \(\eta>0\), pick \(R=\lfloor\eta/s\rfloor\), which tends to infinity and is at most \(\eta\sqrt N<N/2\). The low-frequency norm is at most \(C'\eta<\kappa/4\). By (Q1) the remaining norm is at most \(C(1+Ne)/R=O((s+Nse)/\eta)\to0\), a contradiction. This sequential argument proves a uniform positive lower constant. Equivalently, for a general centered commuter \(Y\ne0\),
\[
 \|[A_N,Y]\|_{2,N}\ge \frac{c}{N}\frac{\|Y\|_{2,N}^{\,2}}{\|Y\|_{1,N}}.       \tag{2}
\]
The improvement is strongest for low effective rank; \(\operatorname{rank}Y=k\) gives a gain \(\sqrt{N/k}\) over \(N^{-1}\|Y\|_2\), without any preassigned eigenspace or sparsity of spatial coordinates.

## 2. Discrete Pell-root locking

Let \(T=5N/41\). Let \(V\) be unitary with \(V^T=U^T\) exactly and either assume \(U^T\) simple (already true for the literal model) or assume directly \([V,U]=0\). Write \(D=U^*V\); then \(D^T=I\) and \(D\) commutes \(U\). Define the physical Hamiltonian discrepancy
\[
 d=\|V^*A_NV-U^*A_NU\|_{2,N}=\|[A_N,D]\|_{2,N}.
\]
The equality follows by conjugating by \(U\) and using \([U,D]=0\). There is \(c_1>0\) such that a nonscalar exact-root lift always has \(d\ge c_1 N^{-2}\). In particular \(d=o(N^{-2})\) locks \(V=\omega U\) with \(\omega^T=1\) for all sufficiently large \(N\), so it preserves canonical energy exactly. This improves the older unrestricted \(o(N^{-5/2+\alpha})\) locking test when \(\alpha<1/2\).

Proof: it suffices to consider \(d\le N^{-2}\). Let \(p_\omega\) be relative root multiplicities. With \(q=\operatorname{tr}_N D\), the old gap gives \(1-|q|^2\le C N^{-2-2\alpha}\). Distinct roots are separated by \(d_T=2\sin(\pi/T)\gtrsim N^{-1}\), so
\[
 1-|q|^2=\tfrac12\sum_{\omega,\omega'}p_\omega p_{\omega'}|\omega-\omega'|^2
 \ \ge\ \tfrac12 d_T^2(1-\max_\omega p_\omega).
\]
Hence a dominant root \(\omega_0\) has mass \(1-O(N^{-2\alpha})\). Put \(Z=D-\omega_0I\), with rank fraction \(\delta=1-p_{\omega_0}\le1/2\), and \(Y=D-qI=Z-\operatorname{tr}_N Z\). Then
\[
 \|Y\|_2^2\ge(1-\delta)\|Z\|_2^2,\qquad
 \|Y\|_1\le2\|Z\|_1,\qquad
 \|Z\|_2^2\ge d_T\|Z\|_1.
\]
The first follows from Cauchy–Schwarz on the support of \(Z\), and the last from the distance of each nonzero root shift. For nonscalar \(D\), (2) forces \(d\ge(c/4N)d_T\ge c_1N^{-2}\).

An operator-norm alternative follows directly from the old unrestricted power gap: if \(d_\infty=\|V^*AV-U^*AU\|_\infty=o(N^{-2+\alpha})\), then the same variance estimate gives a dominant root of mass \(1-o(1)\). Writing \(Z=D-\omega_0 I\) of rank \(k\ge1\) gives \(\|Y\|_2\ge c d_T\sqrt{k/N}\), while \(\operatorname{rank}[A,D]\le2k\) gives \(d_\infty\ge\sqrt{N/(2k)}\,d\). Combining with the power gap forces \(d_\infty\gtrsim N^{-2+\alpha}\), a contradiction. This is simply another normed version, not a stronger statement in the normalized Schatten-2 metric.

For an approximate lift **already known to commute with \(U\)**, if \(\varepsilon=\|V^T-U^T\|_{2,N}\), round each eigenvalue of \(D\) to its nearest \(T\)-th root. The resulting \(\widetilde V=U\widetilde D\) obeys \(\|\widetilde V-V\|_{2,N}\le C\varepsilon/T\), since for \(|x|\le\pi/T\), \(2|\sin(x/2)|\le (\pi/(2T))\,2|\sin(Tx/2)|\). Its physical discrepancy is at most \(d+2\|A\|_\infty\|\widetilde V-V\|_{2,N}\). Thus \(d+\varepsilon/N=o(N^{-2})\) forces \(\widetilde V=\omega U\). At every \(|m|\lesssim N\), \(|\operatorname{tr}_N V^m-\omega^m q_m|\lesssim\varepsilon\) by telescoping. For the canonical nonnegative window \(w\), the difference of the two square-root energies is \(O(\sqrt N\,\varepsilon)=o(1)\). No estimate of actual folded eigenphase spacing or approximate commutation from \(\varepsilon\) alone is claimed.

## 3. What the gap says, and does not say, about the physical Pell clock

The exact physical derivative, writing \(U(t)=e^{iNtA}M\), is
\[
 (\partial_t U(t)^T)U(t)^{-T}=iN\sum_{j=0}^{T-1} U(t)^j A U(t)^{-j} .
\]
In the **actual** eigenbasis the diagonal is \(iNT A_{aa}\), and the off-diagonal multiplier is \(iN D_T(\theta_a-\theta_b)\), with \(D_T(x)=\sum_{j=0}^{T-1}e^{ijx}\). Since \(|D_T(x)|\,|1-e^{ix}|=|1-e^{iTx}|\), the actual speed at the physical pin satisfies
\[
 \|\partial_t U(t)^T\|_{2,N}^2\big|_{t=\tau}
 \ \ge\ N^2T^2\frac1N\sum_a|A_{aa}|^2+\frac{N^2}{4}\|[A,U^T]\|_{2,N}^2
 \ \ge\ \frac{N^2\gamma_N}{4}(1-|q_T|^2).
\]
The last comparison needs no assumption about the derivative of the individual eigenvectors; it is an identity/inequality for the power itself, and the scalar derivative has zero trace in the logarithmic derivative because the actual \(A\) is traceless. This is a lower bound for response speed given a known physical Pell trace deficit, not a lower or upper deficit without new dynamical input. Direct echo inversion is \(1-|q_T|^2\le 2(c_0-C_T)/\gamma_N\); it would force near-scalar actual return given \(c_0-C_T=o(N^{-2+2\alpha})\). The existing early finite signed echo floors are not of that precision and have no fixed-pin asymptotic range. In particular neither (1) nor discrete root locking closes a physical \(q_T\), high-band energy, or BGS limit.
