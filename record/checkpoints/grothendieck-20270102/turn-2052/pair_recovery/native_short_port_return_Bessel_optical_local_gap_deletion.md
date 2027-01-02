# Actual logarithmic short port-return Bessel deletion and exact local optical chronology

Companion to73e8547d and Wick338930. This establishes a native short-return sector estimate at a physical broad normalized rank-one port, using the literal short trace bound and the admitted relative aperture QE, not a random eigenvalue model. It applies to exact complete-sewn port words and to bounded gauge-free fields. No bound of arbitrary full signed root arrays or long return gaps is asserted.

## 1. Almost orthogonality of actual short clock powers

Write p_m=Tr U_N^m for the literal fixed native unitary. TRACE113 gives |p_m|<=C rho^|m| on the maintained logarithmic corridor, rho>1. Choose L_N tending to infinity such that 2L is in that corridor, L rho^(2L)/N->0 and L/(aN)->0. In particular L=floor(c log N) with sufficiently small fixed c works for the admitted broad apertures with aN>>log N; if only aN->infty is assumed, choose a slower diverging L. No N-dependent tau is used.

On the normalized matrix Hilbert space with inner product <A,B>=Tr(A*B)/N, the family U^-m, 0<|m|<=L, has Gram entries p_(m-n)/N. Its diagonal is one and each off-diagonal row sum is bounded by C L rho^(2L)/N=o(1). Thus its synthesis norm squared is at most 1+o(1), by the elementary matrix Schur bound. For E_T=P_T/a-I, actual relative QE ||E_T||_(2,N)<=eta_N, Bessel yields

    sum_(0<|m|<=L) |Tr(E_T U^m)/N|² <= (1+o(1)) eta_N².          (1)

This is sharper than multiplying a pointwise eta estimate by the number L of short times. Since U^m commutes with the time averaging operation,

    Tr((P/a-I)U^m)=Tr(E_T U^m)

exactly for every clock, no retiming of a pulse required.

## 2. Actual broad normalized Gaussian return sum

Draw x covariance C=P/(aN), write S=||x||², v=x/sqrt(S), Q_v=vv*. Let q_m(v)=<v,U^m v>. For x unnormalized the exact complex Gaussian formulas give

    E x*U^m x = Tr C U^m = p_m/N + Tr(E_T U^m)/N,
    Var_complex(x*U^m x) = Tr(C U^m C U^-m) <= Tr C² <= C0/(aN).

The inequality is HS Cauchy with U^m unitary. Sum the squared means using (1) and the true short trace bound. For normalization, on S>=1/2, |q_m(v)|²<=4|x*U^m x|². On S<1/2, it is at most one because v is normalized; by Chebyshev probability of that event is <=4 Var S<=C/(aN). Consequently

    sum_(0<|m|<=L) E|q_m(v)|²
       <= C [eta_N² + L rho^(2L)/N² + L/(aN)] = o(1).             (2)

The zero-time return is exactly q_0=1, never deleted by (2). For any fixed nonzero short gap the pointwise return also tends to zero; for a sum over the actual logarithmic corridor (2) is the correct squared budget.

## 3. Exact chronological port sensitivity and local optical deletion

For any finite signed integers t_1,...,t_k and same physical normalized port v,

    Tr(Q_v U^t_1 Q_v ... Q_v U^t_k) = prod_j q_(t_j)(v).          (3)

This is exact rank-one multiplication, including zero and negative times (q_-t=conjugate(q_t)). If a complete native Weyl contraction or literal cyclic matrix product identifies two opposite pulse slots at the same actual time (zero signed gap between them), then the two adjacent factors

    (I+(u-1)Q_v)(I+(conjugate(u)-1)Q_v)=I

cancel all their nonempty local insertion options exactly because Q_v²=Q_v and 2Re(u-1)+|u-1|²=0. This cancels all corrections associated with that *full matched operator word*, not merely its principal stationary phase. It is valid before gaussian averaging and with arbitrary untouched spectator factors in the same word. A root-by-root selected subgroup that no longer equals that complete operator contraction is not covered.

If instead one of the gaps in (3) is nonzero short, every other factor is at most one in modulus. Thus for any such sum with coefficients A_m(v,other labels) with bound sum_(0<|m|<=L)|A_m|²<=C uniformly (or with a corresponding integrable squared bound), its averaged absolute value is o(1) by Cauchy and (2). To sum over other labels requires a genuine bounded integrated squared coefficient budget; no uncontrolled full signed orbit-library variation is silently assigned this property. For a finite number of factors, a union over specified short slots is harmless. This is native dynamical short-gap deletion in addition to the exact zero-gap optical cancellation.

At the phase-scattering level73e8547d (2) deletes every equal port phase-count channel exactly. The above chronology distinguishes actual zero return gap from a nonzero short or long gap after complete contractions. The remaining unequal scattering-count products with non-adjacent long return gaps, and independently projected scalar channels for which the contraction is absent, are not shown to vanish. Phase counts and actual duration clocks are distinct and not conflated.

## 4. Full logarithmic short-field deletion before arbitrary bounded good-event cutoffs

For fixed microscopic probe w=e^(-s/N)e^(-i(Theta+y/N)), s>0, the actual port Herglotz coordinate is

    H_v(w)=1+2 sum_(m>=1) w^m q_m(v).

The exact common-uniform-origin Parseval formula gives for its finite short part

    E_(Theta,v) |2 sum_(1<=m<=L) w^m q_m(v)|²
        =4 sum_(m<=L) exp(-2sm/N) E|q_m(v)|² = o(1).             (4)

No angular binning, independence between probe heights, count UI or tail gauge is used. Retaining an arbitrary bounded measurable origin/probe cutoff only decreases the corresponding absolute L² error. The same holds for any fixed finite vector of real marked fields and imaginary differences, with constants depending on the probe list. This removes the whole admitted logarithmic portion of the physical rank-one field at bounded test scale, rather than only fixed nonzero clocks.

For the compact centered-real-level scattering production observable in73e8547d §5, one may replace these fields by their short-deleted values at o(1) cost: couple by (4), use tightness of the original gauge-free marked fields, and apply the bounded continuous integrated ratio function on a fixed compact level interval. If the short-deleted field loses positivity, it is an analytical approximation only; define the same clipped integrated function on all complex field lists by dominated convergence exactly as in73e8547d (real denominator roots occupy a finite set of levels). The actual production outside the compact level has its proved uniform tail bound; no new interlacing property or tail estimate for an unphysical short-deleted field is claimed. Thus at any fixed requested accuracy a bounded all-ratio physical generator can be examined after this native short field has been removed.

This is a genuine unconditioned native deletion of a local optical input, not a proof of the remaining Heisenberg-time signed balance. It cannot convert complete-sewn contraction into the missing scalar identity mode.
