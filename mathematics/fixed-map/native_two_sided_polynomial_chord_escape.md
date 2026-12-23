# Two-sided escape of the actual commutant from every polynomial-margin Weyl ball

**Claim:** `BGS-TRACE-1106`.

For the actual \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\), fix \(0<\eta<1\). There exists \(c_\eta>0\) such that for every sufficiently large \(N\) and every actual trace-zero normalized HS commutant member \(Y\),
\[
 \sum_{|v|_\infty>N^{1-\eta}} |\mathrm{tr}_N(D_v^*Y)|^2
       \ge c_\eta .
\tag{1}
\]
Equivalently, if actual commutant states have Weyl mass \(1-o(1)\) inside any radius \(N^{1-\eta}\) of fixed polynomial margin, they are asymptotically scalar in normalized HS. This is stronger than an annulus bound or a weak log-radius density restriction. It still does **not** show the same for arbitrary \(o(N)\) radii with a subpolynomial deficit, and gives no unconditional pinned trace estimate.

As an immediate corollary, for the two primitive Weyl generators and every commutant member \(X\) (no normalization required),
\[
 \sum_{i=1}^{2}\|[D_{e_i},X]\|_{2,N}^{\,2}
 \ge c'_\eta N^{-2\eta}\big(\|X\|_{2,N}^2-|\mathrm{tr}_N X|^2\big).
\tag{2}
\]
Indeed each Weyl mode is multiplied in its commutator norm by the corresponding exact character \(e^{2\pi i\sigma(e_i,v)/N}-1\), and a centered coordinate of magnitude \(>N^{1-\eta}\) gives squared sum at least \(cN^{-2\eta}\). Apply (1) to the normalized centered residual. Thus any **polynomial-rate** commutation with the two primitive Weyls for a normalized commuting operator forces a scalar limit. Merely vanishing commutator norms with no rate do not give the conclusion.

## 1. Two-sided escape cutoff

Use a smooth function \(0\le p\le1\) on \(\mathbb R^2\), equal to 1 on \(|z|_\infty\le1\) and zero on \(|z|_\infty\ge2\). For any centered radial scale \(R\) write \(p_R(v)=p(v/R)\), and let
\[
  \psi_{r,R}(v)=(1-p(v/(r/2)))p(v/R)
\]
for \(r<R\). This is supported at \(r/2\le |v|_\infty\le 2R\), is between zero and one, and equals one throughout \(r\le|v|_\infty\le R\). For normalized \(Y\) denote the exact Weyl tail outside \(R\) by \(\epsilon_R(Y)\). The expectation of \(1-p_R\) in the Weyl law is at most \(\epsilon_R(Y)\), while the exact shell probability is bounded by the expectation of \(\psi_{r,R}\).

We will prove in each of two overlapping scale corridors that if \(R=N^a\), \(r=R N^{-\Delta}\) with a fixed sufficiently small \(\Delta>0\), then
\[
 \epsilon_r(Y)\le 3\epsilon_R(Y)+C N^{-\gamma}
\tag{3}
\]
uniformly on the indicated range of \(a\), with \(\gamma>0\). This allows downward iteration a finite number of times depending only on the chosen exponents, not on \(N\) or \(Y\).

In the relevant classical escape problem on either corridor, the fixed stable and unstable coordinates of the bare linearization give constant cones, since the actual derivative and its inverse are uniformly very near those of the bare hyperbolic cat. The unstable cone is forward invariant with expansion by at least 2 in the dominant coordinate; the stable cone is similarly backward invariant and expanding in reverse. Norm equivalence between these coordinates and the original centered labels costs fixed constants. Thus any initial chord or cotangent momentum of magnitude \(\ge r/2\) expands to magnitude \(>2R\) at time \(+H\) or at time \(-H\) as soon as \(c\,2^H r>2R\), provided the appropriate dynamics stay in their cone corridor. With \(H=\lfloor c_0\log N\rfloor\), choose \(0<\Delta<c_0\log 2\). The precise pointwise implication is
\[
  \psi_{r,R}\le (1-p_R)\circ \kappa^{H}+(1-p_R)\circ \kappa^{-H},
\tag{4}
\]
for the corresponding classical lift \(\kappa\) and matching phase-space coordinates. Indeed either output lowpass vanishes on the support of \(\psi\); away from that support use positivity. Below we explain cutoff propagation of both sides with an error \(O(N^{-\gamma})\).

## 2. Supercoherent stage (fixed exponents up to \(1-\eta\))

Use the pair torus and \(T_N=\operatorname{Ad}(U_N)\) in normalized HS. The exact Weyl quantization of a smooth function of the physical chord \(y-x\) is diagonal in the \(D_v\) basis, by the pair mode \(e_k(y-x)\) acting via \(L_{-k}R_k\) and the Weyl commutation character. Thus \(p_R(v)\) and \(\psi_{r,R}(v)\) are the exact multipliers associated to chord cutoffs of radii \(R/N\) and \(r/N\), respectively (with the fixed symplectic label convention accounted for by a constant relabeling). This is the exact chord calculus from §5 of the native supercoherent annulus note, with standard sharp Gårding on the pair torus.

Let \(a\in[3/5,1-\eta]\) if this interval is nonempty. Choose \(c_0>0\) small enough that with \(H=\lfloor c_0\log N\rfloor\), every orbit of a starting chord in the support of \(\psi\) remains within the fixed small-lift cone corridor for every \(|t|\le H\). Explicitly its initial physical magnitude is \(\le C N^{-\eta}\), hence all those distances are \(\le C L^H N^{-\eta}=o(1)\) for common Lipschitz constant \(L\) of \(F,F^{-1}\) and \(c_0\log L<\eta/2\). Adjacent lifts are consistent when staying in this fixed small corridor. The difference of two lifted maps is a matrix mean of \(DF\) along the tiny joining segment, so is uniformly close to the bare cat, and the same for the inverse. The cone argument gives (4) with \(\kappa=F\times F\). Choose \(\Delta<\min(c_0\log2,1/100)\), so the lower radius still satisfies \(r/N\ge N^{-1/2+1/20}\). The scale \(\eta\) in the central hypothesis is separate from this fixed supercoherent corridor margin.

For completeness the \(N\)-dependent cutoffs here are in a fixed \(S_\rho\) class with \(\rho<1/2\). Their initial derivatives of order \(j\) are bounded by \(C_j(N/r)^j\le C_jN^{(1/2-1/20)j}\). Pullback of the larger-scale \(p_R\) by either \((F\times F)^{\pm H}\) costs \(C_j L_1^{jH}\) by the chain rule (choose any fixed \(L_1\) larger than the first derivative norm and its inverse). Shrink \(c_0\) before selecting \(\Delta\), so all transported seminorms are uniformly bounded in \(S_\rho\) for e.g. \(\rho=1/2-1/40\). Pair one-step Egorov along these symbols has \(O(N^{-2+3\rho})\) norm error: the finite Fourier Hamiltonian's exact Moyal shift minus its classical vector field is a three-derivative remainder in \(N^{-2+3\rho}S_\rho\); Duhamel and exact cat covariance give the result. Telescoping costs \(H\), still polynomially small. Sharp Gårding applied to the nonnegative difference in (4) costs \(O(N^{-1+2\rho})\). The cited primary torus \(S_\rho\) norm/Gårding is Dyatlov and Jézéquel (AHP 25, 2024), §2.2 (2.48), with both exponents equal to \(\rho\). These steps apply equally in negative time. By \(T_NY=Y\), either transported \(1-p_R\) has expectation at most \(\epsilon_R(Y)+O(N^{-\gamma})\). Thus (4) bounds the shell ≤\(2\epsilon_R+O(N^{-\gamma})\), and adding the tail outside \(R\) proves (3).

## 3. Cotangent symbol–Koopman stage

Let \(a\in[\delta_0,3/5]\), where \(\delta_0>0\) will be the small fixed exponent of the low-centered-band gap. Use the actual quantitative symbol–Koopman bridge and classical kernel estimate from *Literal subcoherent Weyl annular escape by a deterministic symbol–Koopman bridge*, Sections 1–3. The finite quantum comparison allows either signed time \(H=\lfloor c_0\log N\rfloor\) (for negative time use the fixed inverse kick and exact inverse cat). Radius \(R\le N^{3/5}\) leaves a fixed margin below \(N^{2/3}\). Take \(c_0>0\) sufficiently small depending on \(\delta_0\), and \(\Delta<\min(c_0\log2,\delta_0/2)\).

In classical \(L^2(\mathbb T^2)\), use physical cotangent momentum \(v\) in Fourier units with cutoff \(p(v/R)\). The lift \(\kappa\) is the exact cotangent lift of \(F\), whose momentum maps are \((DF)^{-T}\), uniformly close to the constant bare dual matrix. The same cone statement now holds globally with no wrapping and no restriction on the eventual momentum. Thus (4) is a global pointwise inequality on \(T^*\mathbb T^2\). To apply Gårding at effective parameter \(1/r\), convert \(v=r\xi\). The inner profile \(p(v/(r/2))=p(2\xi)\) has fixed bounded seminorms. The outer profile \(p(v/R)\) has \(\xi\)-scale \(R/r\) (not a loss). After either signed cotangent pullback by \(H\), each finite derivative seminorm is \(O(e^{CH})\) uniformly in \(R/r\): any nonzero derivative of \(p((r/R)(DF^{\pm H})^{-T}\xi)\) has \((r/R)|\xi|\le C e^{CH}\) on its support; the same controls all chain-rule factors, and each naked \(\xi\)-derivative also has \(r/R\le1\). Hence the usual semiclassical sharp Gårding at \(1/r\) costs \(C r^{-1}e^{CH}=O(N^{-\gamma})\) after \(c_0\) small, since \(r\ge N^{\delta_0/2}\).

The momentum rescaling is exact: \(\operatorname{Op}^w_{1/r}(b(x,(r/R)\xi))=\operatorname{Op}^w_{1/R}(b(x,\xi))\) by changing momentum in the Weyl kernel. Thus the signed transported outer profiles in (4) are classical Koopman conjugates of the fixed lowpass \(S_R=p(D/R)\), up to \(O(R^{-1}e^{CH})\) in norm, by the explicit kernel Schur estimate of the subcoherent bridge; it did not require the profile vanish at zero. The initial \(\psi\) is just an exact Fourier multiplier. Compress the resulting classical operator inequality by \(Q_N\), the projection onto centered Fourier representatives, and transfer through the unitary identification \(J_N\) of the native Weyl Hilbert--Schmidt space. Only the two \(S_R\) conjugates need quantum transfer, via the band-supported factorization of the bridge; constants transfer exactly. The \(O(N^{-2}R^3e^{CH}+N^{-4}R^5e^{CH}+N^{-2}R^2e^{CH})\) error is polynomially small for radius \(R\le N^{3/5}\). Invariance of \(Y\) now bounds each highpass expectation by \(\epsilon_R(Y)\), and Gårding again gives (3). No approximation on arbitrary high-frequency input is used; only the outer cutoffs are propagated through their supported factorization.

## 4. Iterate over fixed exponents
Choose \(\delta_0>0\) so small that the actual centered low-band estimate gives, for every trace-zero normalized \(Y\) commuting with \(U_N\), \(\epsilon_{N^{\delta_0}}(Y)\ge1/2\) for all sufficiently large \(N\). Start from \(a=1-\eta\). If it is already below \(\delta_0\), the claim is immediate by monotonicity. Otherwise first apply the supercoherent (3) repeatedly until \(a\le3/5\) (skip this if it starts there); the exponent step is fixed, at most \(1/100\), so there is a genuine overlap. Then apply the cotangent (3) repeatedly until \(a\le\delta_0\), using its own fixed exponent step. All choices depend only on \(\eta,\tau,\delta_0\); the number \(K\) of steps is finite and independent of \(N,Y\). The final tail is at least \(1/2\), while (3) bounds it by \(3^K\epsilon_{N^{1-\eta}}(Y)+O_{K}(N^{-\gamma})\), so \(c_\eta=3^{-K}/4\) works for all sufficiently large \(N\). Project onto the trace-zero component for the general scalar implication and (2).

The proof uses no quantitative rate of diagonal joining in establishing (1), but (1) itself does not control Fourier radii \(N^{1-o(1)}\). If a hypothetical native diagonal-joining nonscalar sequence exists, this theorem forces a nonvanishing portion of its Weyl residual larger than every fixed \(N^{1-\eta}\); it may still be entirely at physical chord distances tending to zero. This last distinction is essential.
