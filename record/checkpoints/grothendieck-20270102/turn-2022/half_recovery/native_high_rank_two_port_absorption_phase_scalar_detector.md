# Exact high-rank physical aperture two-port absorption–phase detector

This extends Wick 5053821b's rank-one physical scalar detector to an arbitrary positive aperture matrix P, in particular the actual smooth AW/positive mesoscopic phase-space aperture. It gives exact algebraic amplification by Tr(P²), not a dynamical bound for the resulting cross-aperture current.

Let U be any unitary (in application the literal native U_N), p_m=Tr U^m, A_M=Σ_{m=1}^{M−1}p_m p_{M−m}. For any positive matrix Q define D_M(Q)=∂ε∂φ |Tr[e^{(-ε+iφ)Q}U]^M|² at ε=φ=0. The finite expansion, cyclicity and product rule give exactly

    D_M(Q)=2M Im{ [Σ_(m=1)^(M−1) Tr(Q U^m Q U^(M-m)) + Tr(Q² U^M)] overline(p_M) }.

Indeed distinct pulse sites contribute M/2 times the ordered positive cyclic separation sum to the z² coefficient, same-site exponential Q² contributes M/2 Tr(Q²U^M), and the cross product of first loss/phase derivatives has zero real part. This is valid for any positive Q, including nonnormalized and nonprojective apertures. Loss ε≥0 is physical contraction.

Let P=VV*≥0 (V any rectangular matrix), and for independent uniform physical Weyl center translations c,d set V_c=W_c V, V_d=W_d V, P_c=V_cV_c*, P_d=V_dV_d*. For α uniformly 0,π/2,π,3π/2, use the actual matrix-superposition pulse Q_α=(V_c+e^{iα}V_d)(V_c+e^{iα}V_d)*. It is positive with ||Q_α||≤4||P||. Let S be ordinary tensor swap. The exact four-phase expansion gives

    E_α[Q_α⊗Q_α−P_c⊗P_c−P_d⊗P_d]
       = P_c⊗P_d+P_d⊗P_c+X⊗X*+X*⊗X, X=V_c V_d*.

By exact ordinary Weyl one-body twirl, E P_c=(TrP)I/N. Also writing V columns v_a gives X⊗X* = Σ_(a,b)(|c_a><c_b|⊗|d_b><d_a|)S, with E_c|c_a><c_b|=(<v_b,v_a>/N)I. Independence gives E X⊗X*=(Tr(P²)/N²)S, since Σ_(a,b)|<v_b,v_a>|²=Tr(P²). Thus the tensor contrast exactly equals

    2/N² [(TrP)^2 I + Tr(P²) S].

Use the exact general trace identity Tr(Q U^m Q U^n)=Tr[(Q⊗Q)(U^m⊗U^n)S]; the I contribution yields p_(m+n) and S contribution p_m p_n. The same-site term Tr(Q² U^M) corresponds to m=0 and similarly has only a real scalar times p_M. Therefore

    E_(c,d,α)[D_M(Q_α)−D_M(P_c)−D_M(P_d)]
         = (4 M Tr(P²)/N²) Im(A_M overline(p_M)).

In particular for a rank-r projection the amplification is exactly r, not r². For an actual AW positive aperture 0≤P≤I, any verified mesoscopic trace of P² may be used, no need to approximate it by a sharp rank. The normalized weighted criterion

    (1/(N² Tr(P²))) Σ_(M∈[aN,bN]) (N/M) w_M E[contrast] →0

is exactly four times the exceptional original quantum imaginary scalar normalization. If P=P_N with Tr(P²)~N a_N, the permitted average contrast bound is o(N² a_N). For an original fixed marked scalar target t_M rather than p_M, define mixed derivative of 2 Re(Tr(e^{zQ}U)^M overline(t_M)); the exact contrast becomes (4M/N²) Im{[Tr(P²) A_M + (M(TrP)^2+N Tr(P²))p_M] overline(t_M)}. Subtract the displayed self-cycle term to retain precisely the actual marked scalar; it is not silently dropped.

This tensor contrast is a physical direction family at the same fixed U, not averaging other spectra or replacing a scalar by HS norm. A high-rank aperture may allow classical loss estimates and better relative quantum observable bounds than a rank-one Planck port. However the cross pulse X=W_c P W_d* genuinely transports phase between different centers and need not be a local positive aperture. Its long-clock absorption–phase response is not controlled by one-port positivity, simple semiclassical escape, QE or complete-frame swap stationarity alone. No bound of the required size is proved here; the exceptional scalar and BGS universality remain open.
