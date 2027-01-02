# Actual positive outer-modulus mesoscopic cap, and the precise unproved UI estimate

Keep f45bf6b0/70947b49, the actual soft physical aperture C and fixed original native U_N. Write a=Tr(C)/N, r=Na, u=e^{-s/r}, h=(1-u)/(1+u), and X_N=r log|F_C,s|, for fixed s>0. The positive part X_N^+ has uniformly bounded mean and the genuine pointwise improvement

    ||X_N^+||_infty <= C_s N/log N.

The original normalized microscopic Poisson field Y_N=Re L_N,s satisfies the same pointwise cap, exactly EY_N=1, and both X_N^+,Y_N have L^p norms O_s,p((N/log N)^{1-1/p}) for fixed p>=1. These dynamic bounds do not supply UI. The actual amplitude exact first-order readout already gives asymptotic UI equivalence of X_N^+ and Y_N; the needed fixed-width signed Fourier/positive local tail estimate remains open.

## 1. Native log-band count cap

Take T=floor(c log N) with c sufficiently small. The actual TRACE113 bound |Tr U_N^m|<=C rho^m for 1<=m<T gives sum_{m<T}|Tr U_N^m|<=o(N) (choose c log rho<1). For the nonnegative normalized Fejer kernel F_T(t)=T^-1|sum_{j<T} e^{ijt}|^2, exact Fourier expansion gives for every theta

    sum_j F_T(theta_j-theta) = N + 2 Re sum_{m=1}^{T-1}(1-m/T)e^{-im theta}Tr U_N^m = N+o(N)

uniformly. F_T>=c_1 T on |t|<=1/T. Hence any arc I of angular length |I| satisfies the actual multiplicity cap

    # {theta_j in I} <= C N(T^-1+|I|).                     (1)

For fixed s, normalized Poisson kernel k_N(t)=N^-1 P_{e^{-s/N}}(t) is bounded by C_s/(1+N^2 t^2), principal |t|<=pi. Dyadically sum shells |t|<=2^l/N using (1) (or integrate the decreasing kernel against cumulative count). This yields Y_N<=C_s N/T, uniformly theta. No large-time dynamics is used. EY_N=1 by constant Fourier coefficient.

## 2. Deterministic upper bound for the actual outer loss

In the notation of f45bf6b0, K_C=I-C+iH_C, H_C=C^1/2 diag(cot((theta_j-theta)/2)) C^1/2 in the original eigenbasis, with Schur complex eigenvalues x_j+iy_j, 0<=x_j<=1. The exact Cayley expansion there yields

    X_N = 2rh sum_j x_j f_h(y_j) + O_s(N/r^2),
    f_h(t)=h^2 t^2/(1+h^2 t^2).

This also bounds the negative part by O_s(N/r^2)=o(1). The Hoffman-Wielandt Schur comparison of 9086103b matches y_j to the Hermitian eigenvalues lambda_j(H_C) with sum_j |y_j-lambda_j|^2<=Tr C^2<=r. Since f_h(y)<=2 f_h(lambda)+2 h^2|y-lambda|^2 (use the triangle inequality for min(1,h|y|), or directly the Lipschitz bound |v/sqrt(1+v^2)|<=1), the sum f_h(y_j)<=2 sum f_h(lambda_j)+O_s(1/r).

For any t>0, the positive count #lambda_j(H_C)>t is bounded by #original cot_j>t: the latter diagonal operator is at most tI plus a PSD rank-d correction, and congruence by the contraction C^1/2 preserves that rank bound and maps tI to <=tI. Negate the operator for negative counts. Thus for t>=1, (1) gives

    #|lambda_j|>t <= C N(T^-1+t^-1).

For t<1 use N. The layercake identity sum f_h(lambda_j)=integral_0^infty f_h'(t) #|lambda_j|>t dt now gives <=C N/T + C N h + C N h^2, because integral_0^infty f_h'(t)/t dt= (pi/2)h. Here r>>T. Therefore X_N^+<=C_s N/T, as claimed. This bound is pointwise away from the finite original spectral poles; the continuous outer factor supplies the a.e. statement needed. There is no use of probabilistic Gram surgery in this pointwise deduction.

## 3. Meaning for the original UI and exact L² target

By fixed f45bf6b0 and b/a bounded below and above, X_N^+−(s² b/(2a))Y_N→0 in L¹. Exact mean and nonnegative variables yield uniform bounded L¹. Interpolating with the cap proves the announced L^p bounds. UI of either family is equivalent to UI of the other (L¹ difference tending zero is itself asymptotically UI, including finite initial terms). This equivalence has no deficit due to gauge or soft aperture tails. In particular a uniform L^{1+epsilon} bound would suffice, but the current cap grows with N.

For emphasis, the original exact Parseval second moment is

    E Y_N^2=1+(2/N²) sum_{m>=1} e^{-2s m/N}|Tr U_N^m|².

The short range m<=T contributes o(1). The native positive signed occupation-pressure bound a023724b controls coefficients outside a central k/am strip; at w=1 and with real damping of order 1/N it gives only a trace bound O(N). It does not bound this microscopic weighted square sum by O(N²). Nor does the very strong genuinely open determinant trace estimate c39439a3 apply at the almost-closed radius u=e^-s/r: the dark-free block gap then only gives radial contraction c/(r J), not the deeply open rho<=e^-c beta_N. The full phase reflection and L¹ outer readout preserve, rather than settle, this missing bound. A new native microscopic tail estimate, or a smaller fractional moment estimate, is needed. No canonical J2 or Sine2 value follows.
