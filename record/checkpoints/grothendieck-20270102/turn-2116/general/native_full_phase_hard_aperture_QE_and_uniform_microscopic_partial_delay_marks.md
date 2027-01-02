# Full feedback-phase actual hard-aperture QE and uniform microscopic partial-delay marks

Native extension of 1b22a51a,62959c7c,94aed8d9,05a2bfb2,d297cef6 and root d8b/d3c/c93f. The hard physical aperture construction has transition eta=exp(-(loglog N)^2), a=r/N=log^-o(1)N (actual fixed generic or admissible center), and true open compression power gap T_open=O(log^3 N). We extend the actual relative QE and crossing speed concentration from tiny twists to the full hard aperture feedback circle. This gives velocity marks at EVERY boundary microscopic level, not only the fixed target or global angular mean. It does not show the full feedback spectral law equals the unperturbed spectrum, nor prove boundary pair correlation.

## 1. Uniform actual QE over the full hard phase circle

For U_phi=e^(i phi P)U, |phi|≤2pi, approximate P by E=AW(b), the same positive smooth aperture with the superpolylog narrow transition of 05a2. The exact scalar threshold estimates imply for every fixed p≥2
    ||P−E||_(p,N)^p ≤ C a eta + N^-1+o.
Set W_phi=e^(i phi E)U, a genuine unitary. Duhamel between the two selfadjoint exponentials gives
    ||U_phi−W_phi||_(p,N) ≤ C ||P−E||_(p,N)
uniformly phi. Thus all short unitary power conjugations through T=c log N differ in normalized Schatten p by at most C T||P−E||_(p,N), which is negligible relative a and every fixed log power, using the stated eta. This does not assert an op-norm approximation of the hard projection.

The smooth e^(i phi E) has principal ordinary Weyl symbol e^(i phi b), modulus one, with uniform fixed-order seminorm N^o(1), and is approximated in op norm to N^-1+o by that quantization. One direct proof solves its bounded-time ODE with approximate symbol e^(i phi b), and integrates the fixed-order product error using the genuine unitary evolution; the initial symbol is exactly one. Conjugation by this zeroth-order smooth phase leaves each smooth observable's principal symbol unchanged, with the same ordinary Weyl product error. Consequently W_phi has exactly the same leading classical F Egorov as U on sufficiently short c logN histories, uniformly phi; choose c small for the finite derivative/moment orders, as in 62959c7c. Its averaged aperture E has the same classical time-average trace moments. Return to U_phi and P by the above normalized Schatten comparison. The actual high-moment cluster proof of 62959c7c/05a2 therefore gives uniformly all phi, for any fixed integer p,
    tr_N | K_T(U_phi;P) − aI |^(2p)
        ≤ C_p (log T)^(C_p)/T^p + superpolylog-small,
where T=c_p log N and the loglog cylinder depth as in 05a2 is absorbed in C_p. Dividing by a^(2p) still tends to zero; all fixed derivative seminorms and threshold tails are genuinely those of the original physical aperture.

Every eigenvector ψ of U_phi has p_j=<ψ,Pψ>=<ψ,K_T(U_phi;P)ψ>. Scalar spectral convexity thus gives these same high-moment bounds for the relative deviations p_j/a−1 in any orthonormal eigenbasis, with no simplicity assumption.

## 2. Uniform deterministic reciprocal lower bound and all partial speed moments

The lower Q block of U_phi is UNCHANGED by the aperture phase. At eigenphase θ the full eigenvector has complement component y=z(I−zA)^−1 B x, A=QUQ, B=QUP, z=e^-iθ. The stable open compression and exact Gramian row budget of 1b22/05a2 give uniformly |z|=1
    ||z(I−zA)^−1 B|| ≤ C sqrt(T_open).
Consequently p_j=||x||²≥1/(1+C T_open)≥c/log³N for every normalized eigenvector and every phi. This avoids applying the old undamped observation directly to the perturbed operator at macroscopic phi.

At a return-matrix crossing of V(z) through phase -phi, the exact colligation identifies the positive partial-eigenphase speeds λ_j=1/p_j in a basis diagonalizing the crossing compression of the Wigner–Smith G. With D_j=aλ_j=a/p_j, for every fixed s≥1 the high moment estimates of §1 and the reciprocal bound give
    sup_phi (1/N)Σ |D_j−1|^s →0,
    sup_phi (1/N)Σ |D_j−1|^s / D_j →0.                    (1)
For detail on p_j/a≥1/2, |D−1|≤2|p_j/a−1| and the divided expression is
|p_j/a−1|^s (a/p_j)^(s−1)≤C_s |p_j/a−1|^s. On p_j/a<1/2 the reciprocal bound costs at most C_s (1+a log³N)^s, whereas the bad fraction is bounded by the relative 2p moment with p arbitrarily large fixed. Choose p larger than 3s+fixed margin so the inverse-log power beats this cost; a=log^-o(1) and the threshold error preserve this. This provides uniform macroscopic feedback partial speed information using the true open gap, not an assertion of spectral equality for those feedback phases.

## 3. Exact spectral coarea transfers to every microscopic boundary level

Let V(e^iθ) be the actual r-dimensional inner return matrix, G=−i V*∂θV. Choose monotone eigenphase lifts ψ_j(θ) and the corresponding partial derivatives λ_j=ψ'_j>0 a.e. At a degenerate crossing use the basis for the compressed positive G. For bounded measurable g on the boundary angle circle and nonnegative F of the positive scaled speed, exact coarea with the finite crossing bijection gives
    ∫ dθ/(2pi) (1/r) Σ_j g(ψ_j(θ)) F(a λ_j(θ))
      = ∫ dphi/(2pi) (1/N) Σ_(closed crossings of U_phi)
                                        g(−phi) F(D_j)/D_j.             (2)
Indeed dψ_j=λ_j dθ at each monotone branch crossing; the winding total and multiplicities are the exact degree N. The prefactor changes from 1/(r λ_j) to 1/(N D_j) since r=aN. No selected origin bias or simple spectrum is required. The finite branches may be permuted at a full period; the crossing count remains unchanged.

Use (1) with F(D)=|D−1|^s and any nonnegative g. Uniform in g, the RHS is at most o(1) times its angular integral. In particular with g the indicator of ANY fixed-length unfolded micro interval (ordinary width O(1/r)), multiplying by r yields
    E_theta Σ_(j in that interval) |a G_jj−1|^s = o(1),      (3)
uniformly its boundary center. More generally the same holds with an integrable rescaled positive kernel of total angular mass O(1/r). This local diagonal velocity estimate is strictly stronger than the global angular average from all-growing-q clock homogenization. It is compatible with the broad Exp1 PROPER-delay eigenvalues: diagonal partial speeds in the instantaneous return eigenbasis need not equal proper-delay eigenvalues.

Full-phase coarea also gives actual eigenphase density uniform to the same relative accuracy (for F=1, use E (1/D)=1 EXACTLY from Tr P=aN for every U_phi; in fact uniform angular intensity also follows from V(0)=0). The velocity law (3) is the new content.

## 4. Soft feedback analogue away from its singular boundary

For smooth actual Q=AW(1−g_N) and scalar unitary feedback f_chi(Q)=(Q+e^i chi)/(I+e^i chi Q), the denominator is uniformly invertible for |chi|≤pi−delta with fixed delta>0. The proposed scalar symbol f_chi(q(x)) has modulus one and the same finite-order polylog/N^o seminorms; multiply by I+e^i chi Q and use the fixed product estimates/inverse norm to obtain it in true op norm up to N^-1+o. Thus its zeroth-order conjugation also has unchanged principal classical F Egorov uniformly on this compact phase set. The actual transformed aperture H_chi=(1−Q²)/(I+Q²+2Q cos chi) has the true smooth symbol of the same quotient and therefore uniform classical relative QE (with its actual mean a_chi) on these phase sets. Near chi=pi this uniform argument need not hold because the denominator can be singular. Also a_chi varies; it is not the fixed a at chi=0. This soft statement gives uniform admissible relative QE, not full global scalar transport or equality of the frozen microscopic law.

## 5. Exact return-count current: what the phase transport does not solve

For the hard physical twist set p_m(phi)=Tr(U_phi^m), and expand p_m(phi)=Σ_k p_(m,k)e^(ik phi) using the exact two-variable determinant:
    p_m(phi)=Tr A^m + m Σ_(k≥1) e^(ik phi)/k Tr C_(k,m),
where C_(k,m)=[z^m] V(z)^k. The formula follows by logarithmic determinant expansion, as a finite coefficient identity. Direct differentiation gives
    d_phi |p_m(phi)|²
       = −2 m Im[Tr((P−aI) U_phi^m) overline(p_m(phi))],
since the a scalar drift contributes a real product and cancels. For canonical weighted sum over m the difference between the fixed phi=0 energy and full phase-average diagonal occupation energy is therefore EXACTLY an integral of this signed centered aperture current against a bounded periodic sawtooth: integrating a periodic differentiable F,
    F(0)−(1/2pi)∫_0^(2pi) F(phi)dphi
        = −(1/2pi)∫_0^(2pi)(2pi−phi)F'(phi)dphi.
Equivalently it is the full k≠l scalar Gram sum. This is a true physical signed current at the same feedback phase, not a product of independently sampled eigenmodes. Uniform relative QE of the diagonal p_j controls only its positive matrix size; it does not yield the needed high-clock trace-correlation cancellation at natural normalization. In particular integrating the small RELATIVE speed error over an order-one twist can move O(r sigma) microscopic counts, not o(1). The narrow phase window c93f and full scalar ensemble must not be conflated.

The actual boundary pair-force residual and the return-count scalar current remain central. Equations (1)–(3) give uniformly local diagonal velocity control useful in testing the spectral force Ward, but do not evaluate off-diagonal delay weights or prove linear clock variance. No canonical J2 or weak Sine₂ closure is asserted.
