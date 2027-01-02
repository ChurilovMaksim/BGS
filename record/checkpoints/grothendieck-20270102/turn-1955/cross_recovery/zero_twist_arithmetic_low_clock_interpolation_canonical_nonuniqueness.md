# Exact bare-cat arithmetic and growing actual low-clock trace data do not determine canonical Heisenberg variance

**Deterministic comparison theorem, not a native counterexample.** Fix the same nonzero real algebraic coupling tau=10^-80, the actual algebraic odd zero-twist bare cat matrices U_N^0, and a sequence of odd N tending to infinity (in particular the necessary 41^n tower). Fix any 0<alpha<1/3 and L_N=floor((log N)^alpha). Given any complex target low-clock traces T_{N,m}, 1<=m<=L_N, satisfying

    |T_{N,m}| <= C N m/log N,

and any c>=0, there is a deterministic sequence of unitary entire-on-real-parameter families

    U_N^cmp(t)=exp(i t G_N) U_N^0

with G_N algebraic Hermitian, commuting with U_N^0, such that:

1. U_N^cmp(0)=U_N^0 exactly, hence all bare trace/arithmetic identities are unchanged. Moreover ||G_N||op -> 0 as N -> infinity (tau is fixed); U_N^cmp(t) is uniformly operator-close to bare for every fixed compact of real t.
2. At the literal t=tau, the spectrum is simple, the actual low-clock data are matched to arbitrary fixed inverse-power precision simultaneously,

       max_(1<=m<=L_N) |Tr(U_N^cmp(tau)^m)-T_{N,m}| = O_B(N^-B) for every fixed B>0.

   This includes the actual native low-clock traces whenever their established angular discrepancy is O(1/log N), as follows immediately from integration of the Fourier characters against the discrepancy. In fact the comparison angular discrepancy is itself o(1), or O(1/log N) when the supplied target traces allow it; the displayed general bound below is O(L_N²/log N+N^-1/2), and we make no uniform O(1/log N) claim for arbitrary input data.
3. For each finite N sufficiently large, every nonzero-clock trace at tau and every positive-clock squared trace modulus is nonzero and transcendental, and the complete canonical weighted square sum is transcendental. The families have precisely the algebraic-frequency/algebraic-coefficient exponential-polynomial structure needed for the Lindemann-Weierstrass comparison in TRACE1958, at the same literal parameter.
4. The canonical band weight w(x)=16(1-4|x-3/2|)_+² gives

       N^-2 Σ_m w(m/N)|Tr(U_N^cmp(tau)^m)|² -> (8/3)c².

   Thus even matching a growing true short trace prefix to superpolynomial precision, qualitative exact arithmetic nonvanishing and the exact bare reference do not force the desired plateau value 8/3 or a nontrivial range restriction on finite subsequential canonical limits. For every fixed c, the comparison common-origin microscopic weak law is instead the uniformly shifted unit clock, because the cluster has vanishing fraction and the bulk grid is asymptotically uniform at its local spacing.

The matrices G_N are intentionally dimension-dependent commuting perturbations; they are not the literal fixed polynomial Hamiltonian and do not satisfy the native long-time Weyl dynamics, the actual all-character W6 stability/root restrictions, or the native signed geometric decomposition. This is a sharp barrier for an argument using zero-twist algebraic exponential-polynomial structure, operator proximity to bare, and the stated low trace data alone. It is not a counterexample to BGS for the frozen physical map.

## 1. Prescribe a small exceptional cluster and exactly selected low-frequency bulk density

Put r=floor(c sqrt(N)), M=N-r; for c=0 set r=0. For sufficiently large N, M>0. If r>0 put r distinct target cluster phases eta_j=N^-3 j/(r+1) for 1<=j<=r, on the positive side of zero. Write C_m=Σ_j exp(i m eta_j), interpreted as zero for r=0. Define

    a_m=(T_{N,m}-C_m)/M,   1<=m<=L_N,
    rho(theta)=1+2 Re Σ_(m=1)^L_N a_m exp(-i m theta).

The density is normalized relative to dtheta/(2pi), with integral of exp(i m theta) exactly a_m at these positive clocks. Uniformly,

    ||rho-1||inf <= C' (L_N²/log N + L_N r/N)=o(1),
    ||rho'||inf <= C' (L_N³/log N + L_N² r/N)=o(1).

In particular rho>=1/2 for all large N. Every fixed-order derivative has at most polylogarithmic growth; no analyticity radius uniform in L_N is needed.

Let F(theta)=(2pi)^-1 integral_0^theta rho(t)dt, and let f=F^-1 denote its real lift, with f(u+1)=f(u)+2pi. Put the M bulk phases theta_j=f((j+1/2)/M), 0<=j<M. The derivative f'=2pi/rho(f) is uniformly 2pi+o(1), and f'' is uniformly bounded (indeed o(1)) from rho'. Repeated differentiation of the inverse and the lower bound on rho gives polylogarithmic bounds at every fixed derivative order. All bulk phases are distinct, and the first is at distance comparable to 1/N from zero. Thus the cluster does not coincide with any bulk phase.

For m<=L_N, the periodic function exp(i m f(u)) has every fixed derivative bounded by a fixed power of log N. The shifted trapezoid rule (Fourier expand, summing only frequencies divisible by M, and integrate by parts B+3 times, increasing this integer if needed) gives

    Σ_(j=0)^(M-1) exp(i m theta_j)
         = M integral_0^1 exp(i m f(u))du + O_B(N^-B)
         = T_{N,m}-C_m + O_B(N^-B)

uniformly over this growing low-clock prefix. The phase set thus matches the required sums upon adding the cluster. In this argument and below O_B holds for every fixed B for the same constructed sequence, not a sequence depending on B.

## 2. Uniform bounded bulk trace throughout the complete canonical band

Let m/N belong to [5/4,7/4]. Since M/N->1 and rho->1 uniformly, each adjacent phase increment

    delta_j = m [f((j+3/2)/M)-f((j+1/2)/M)]

lies uniformly away from 2pi times the integers, for j=0,...,M-1 with the lift at the cyclic endpoint. This is because delta_j/(2pi)=(m/M)(1+o(1)) remains, for example, inside [1.1,1.9]. Moreover

    Σ_j |delta_j-delta_(j-1)| <= (m/M) integral_0^1 |f''(u)|du = O(1).

To see this exact bound, write delta_j=m integral_{u_j}^{u_j+1/M} f'(s)ds, use the common shift by 1/M to compare consecutive integrals, and sum over a full period. For z_j=exp(i m theta_j), the cyclic identity z_(j+1)-z_j=z_j(exp(i delta_j)-1) is exact since m is integer. Therefore

    Σ_j z_j
      = Σ_j (z_(j+1)-z_j)/(exp(i delta_j)-1)
      = Σ_j z_j [(exp(i delta_(j-1))-1)^-1 - (exp(i delta_j)-1)^-1].

This telescoping formula and the lower bound on the denominator give |Σ_j z_j|<=C uniformly, using the variation bound. The map delta->(e^(i delta)-1)^-1 is uniformly Lipschitz on the common closed interval of permitted increments, not across a pole.

The cluster contribution C_m=r+O(rm N^-3)=r+o(1). Consequently the complete intended target trace is r+O(1) uniformly in m on the full band, and the square modulus is r²+O(r+1). The Riemann sum yields

    N^-2 Σ_m w(m/N)|r+O(1)|² -> c² integral w = (8/3)c².

The angular discrepancy of the target bulk plus cluster is bounded by C(||rho-1||inf+r/N+1/N). Its bulk consecutive unfolded gaps converge uniformly to one; the chance a uniform common angular origin meets the cluster within a fixed microscopic radius tends to zero, as does the chance it lies at the bulk wrap seam. These observations imply the uniformly shifted unit-lattice microscopic weak limit by local gaps and the uniform location in each bulk gap. In particular canonical variance can be nonzero or arbitrarily large finite even though the same weak clock limit persists; the rare cluster contributes the missing pair mass.

## 3. Exact bare path and algebraic-frequency realization

The exact bare cat has algebraic entries and an orthonormal eigenbasis with algebraic complex coordinates (solve algebraic linear systems and normalize using algebraic square roots). Label its eigenvalues lambda_j=e^(i beta_j) by nondecreasing principal angles. The bare angular empirical distribution tends uniformly in discrepancy to uniform area on the circle. Indeed for each fixed nonzero integer m, the exact finite Weyl permutation identity gives

    |Tr((U_N^0)^m)|² = #ker(S^m-I mod N) <= |det(S^m-I)|,

where the inequality follows from the integer Smith normal form in two coordinates, and the determinant is nonzero by hyperbolicity. Thus each nonzero normalized Fourier coefficient tends to zero, which implies weak uniform distribution by trigonometric approximation, and uniform interval discrepancy by continuity of the limiting distribution. This applies along all odd N, not merely the tower.

Sort the target phases from sections 1–2 on the same principal interval, calling them gamma_j. Their discrepancy tends to zero as well. The bound on quantile mismatch for two empirical distributions each approaching the continuous uniform distribution gives

    max_j |gamma_j-beta_j| <= 2pi(Delta_target+Delta_bare+2/N) = o(1),

including ties in the bare phases. This bound follows by applying the discrepancy to both one-sided CDF values at an ordered sample point. Match sorted eigenvectors in this order.

Choose real rational frequencies omega_j within N^(-log N) of (gamma_j-beta_j)/tau, decreasing this radius if necessary to preserve simplicity at tau. They can simultaneously avoid the finite collection of proper hyperplanes consisting of omega_j=0, omega_i=omega_j, and

    m(omega_i-omega_j)=m'(omega_k-omega_l),

for distinct ordered triples (m,i,j),(m',k,l), i!=j, k!=l, and m,m' ranging over 1 and the positive-clock canonical support. Each comparison hyperplane is proper: the oriented distinct standard basis differences multiplied by positive integers can agree as vectors only for identical ordered pairs and identical multipliers. Rational points outside their finite union are dense in any open box (for example intersect a rational generic line and avoid its finitely many forbidden points). In particular all oriented pair differences are distinct, and all the requisite frequencies are nonzero. Let G_N be diagonal with these rational omega_j on the algebraic orthonormal eigenbasis of U_N^0.

Then G_N is algebraic Hermitian and commutes with U_N^0 exactly. Its norm is at most tau^-1 max_j |gamma_j-beta_j|+N^(-log N)=o(1), since tau is fixed. The actual family U_N^cmp(t)=exp(i t G_N) U_N^0 is therefore unitary for all real t and approaches U_N^0 in operator norm uniformly on compact t sets. At tau its phases are within |tau|N^(-log N) of the target phases. Such errors affect traces on m<=2N by at most 2N² |tau|N^(-log N), and do not change either the short-data or canonical conclusions. They preserve the weak clock law as well. Shrinking the approximation box further ensures all phases are simple at tau.

Finally for every nonzero integer m,

    p_m(t)=Σ_j lambda_j^m exp(i t m omega_j)

has distinct nonzero real algebraic frequencies and nonzero algebraic coefficients. The Lindemann-Weierstrass evaluation property used in TRACE1958 implies p_m(tau) cannot be algebraic: subtracting any purported algebraic value gives a forbidden linear relation among exponentials of distinct algebraic numbers, with zero frequency included if needed. The real-axis exponential polynomial |p_m(t)|² likewise has nonzero coefficients at the distinct nonzero oriented pair frequencies m(omega_i-omega_j), hence its value at tau is transcendental. For the canonical finite square sum, rational weights w(m/N) and the additional cross-clock hyperplane avoidance ensure at least one, in fact every positively weighted, nonconstant oriented pair frequency has a nonzero algebraic coefficient. The same argument gives transcendence of that entire sum. Quantitative proximity to a chosen real limiting value is not prohibited by any of these qualitative arithmetic constraints.

## 4. Exact scope relative to the native problem

The supplied low traces can be the actual native traces: the established macro discrepancy Delta_N=O(1/log N) gives |T_{N,m}|/N<=2pi m Delta_N by circular Fourier Stieltjes integration. The construction matches these simultaneously on the logarithmically growing prefix. It preserves the bare reference and qualitative fixed-coupling arithmetic at the zero twist, but not the common, fixed, nonlinear Hamiltonian generating every twist and every dimension. It does not assert the exact native W6 root pressure, positive Hellinger suppression of nonzero radical displacements, or any of the true dynamical long-clock signed estimates. The actual canonical pair remains open. This comparison identifies what a proposed scalar proof must exploit beyond short trace data and algebraic nonattainment.
