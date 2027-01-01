# The literal measured one-clock revival survives all intervening projections through the 33rd 41-power

At each actual level N=41^n, 1<=n<=33, let T=5N/41 and let v be one Haar unit vector, frozen at every step. Write b_T(v)=<v,U[(I-vv*)U]^{T-1}v>. This is the first-detected amplitude at **exactly** T, not the unmonitored q_T and not total probability up to T. Then

    E_v |b_T(v)|² > .71  (1<=n<=32),     E_v |b_T(v)|² > .013  (n=33).

The exact same-port finite Haar-unitary reference for this single clock is 1/(N+T-1), from the exact echo covariance companion. The native matrix is unchanged, and there is no average in dimension, coupling or angular characteristic. The phase of the first-return amplitude rotates by the bare scalar; the bounds on its squared modulus are independent of this phase. There is no uniform bound established on the infinite fixed-coupling tail.

## Bare conditional return with strongly nonuniform tooth weights

In the known bare comb of N labels, T equally spaced teeth have multiplicities d_s>=8; the spectral configuration is a singleton plus eight copies of each regular clock of length T_j=5·41^{j-1}, j=1,...,n (TRACE807 / TRACE2543). Divide eigenvalues by a common scalar so the Tth power is 1. Couple a Haar port in an eigenbasis using uniform-simplex Dirichlet weights w_i, and denote total tooth weights by W_s. The matrix is not Haar. Conditional on weights, q_j=sum_s W_s exp(2pi i s j/T), q_T=1, q_{T-j}=conjugate(q_j). Let q=(q_1,...,q_{T-1})^t, let A be its lower triangular Toeplitz matrix A_{ij}=q_{i-j} for i>=j, zero above and q_0=1 (1<=i,j<T). Genuine renewal gives the early return vector b=A^-1 q and

    1-b_T=q* A^-1 q.

The Hermitian part is (A+A*)/2=(I+G)/2 with G_{ij}=q_{i-j}. For every accretive matrix A, Re A^-1 <= (Re A)^-1: conjugate by (Re A)^(-1/2), then Re (I+iH)^-1=(I+H²)^-1<=I. Extend G to the full T-by-T circulant G' indexed 0,...,T-1; its eigenvalues are T W_s. By taking the (0,0) inverse Schur complement of I+G',

    K:= T^-1 sum_s 1/(1+T W_s) = (2-q*(I+G)^-1 q)^-1,
    Re b_T >= 2/K-3.                                          (1)

Write X=T W_S with S a uniform independent tooth and v averaged. Then E X=1. The finite Haar covariance formula gives E(X-1)² = E_v sum_(1<=j<T)|q_j(v)|² < 6/41: indeed the bare flat sum is (1/41)-37/(41N) because the non-5-divisible clocks have trace modulus 1 and at valuation v_41(j/5)=u, u=0,...,n-2 the trace modulus is 41^{u+1}, at 40·41^{n-2-u} clocks. E_v |q_j(v)|²=(N |q_j(flat)|²+1)/(N+1), giving the exact sum (6N-78)/(41(N+1)). Also E 1/X<= (N-1)/(7T)<41/35, by the Beta(d_s,N-d_s) marginal (d_s>=8); if a single group has all mass take the constant limit. From

    1/(1+x) = (3-x)/4 + (x-1)²/[4(1+x)],
    1/(1+x) <= (1+x^-1)/4,

we obtain E K <= 1/2 + [E(X-1)² + E((X-1)²/X)]/16 < 1/2+(6/41+6/35)/16. Thus Jensen in (1) gives E Re b_T > .847. This estimate does not require the smallest Haar tooth weight to be uniformly bounded below. For comparison the flat bare seed already obeys Re b_T>=1-2(1/41) from the cruder 2||q||² bound. No Haar redraw at different clocks.

## Matched-angle transport of one complex detection coefficient

Let nu be the bare and mu the true native spectral measure with matched *individual* labels: couple the vector of weights (w_i) in the two eigenbases identically, preserving the Haar law in each. Let A0=N^-1 sum_i N|Delta theta_i|/(2 pi) be their mean geodesic unfolded displacement; coordinate orientation uses actual angles in radians. Put t=T/N=5/41, u>0, r=exp(-u/T) and P_r the circle Poisson kernel normalized to mean 1. Write G_mu(z)=sum_i w_i/(1-ze^{i theta_i}), G_nu analogously. Since Re G_mu>=1/2, and 2 Re G_nu=1+sum_s W_s P_r(theta+theta_s^bare),

    |B_mu-B_nu| <= 4 |G_mu-G_nu|/(1+sum_s W_s P_s),

where P_s are the bare kernel values at the given angular evaluation point. In bounding |G_mu-G_nu| by summing absolute changes along the shortest angular interpolation of each label, its i-th term contains the factor w_i. Size biasing the Dirichlet weights by N w_i adds one to the i-th Dirichlet parameter (simplex density or beta moments). Let L=sum_s (d_s/N)P_s, h_s=(d_s/N)P_s/L, beta_s=N W_s/d_s. Under this biased law E_i(1/beta_s)<= d_s/(d_s-1+1_{i on s})<=8/7. Convexity, followed by concavity in the inverse variable, gives

    E_i 1/(1+sum W_s P_s)
       <= sum_s h_s E_i[1/(1+L beta_s)] <= 1/(1+(7/8)L).

Indeed x/(x+L) is concave in x=1/beta_s. Bare d_s>=8 and equally spaced give L>=(40/41)(1-r^T)/(1+r^T)=(40/41)tanh(u/2). Uniform angular L¹ norm of the derivative of (1-r exp(i theta))^-1 is exactly r/(1-r²)=1/(2 sinh(u/T))<=T/(2u). Do the angular integration for each interpolated label after the uniform size-biased denominator estimate; **no** assumption that true marks and errors or bare and true resolvents are independent. Cauchy coefficient extraction at r costs r^-T=e^u, yielding

    |E_v (b_T(mu)-b_T(nu))| <=
            4 pi t A0 (e^u/u) / [1+(35/41)tanh(u/2)].        (2)

The same right side bounds E_v |b_T(mu)-b_T(nu)| for the given eigenlabel coupling. Omitting all denominator improvement gives 4 pi e t A0 at u=1, valid also for deterministic flat weights without the size-biased step. These comparisons concern Fourier coefficients of the complete nonlinear Schur function, not a perturbation of unmonitored raw traces times T.

## Explicit closed-map output

At 1<=n<=32, TRACE2543 proves T times the mean circular transport in turns <1/10000, hence A0<.00082. The crude u=1 bound in (2) costs <.00343 and the sharper bare lower >.847 gives E|b_T|²>(.847-.00343)²>.71. At n=33 use the **unpowered matched** bound A0<.24914 in TRACE1600 section 3 (5), also `digit_matching_evacuation.md` (5). At u=5/4, using pi<22/7, exp(5/4)<3.491 and tanh(5/8)>.554, the cost in (2) is <.726. The two rational inequalities for exp and tanh follow by the positive exponential Taylor sum and its geometric tail (finite script). Thus E|b_T|²>(.847-.726)²>.014, in particular >.013. All Haar expectations are on one and the same vector, with arbitrary coupling of the comparison bases for the proof only. Squaring uses Jensen for the ordinary phase-unwound real mean, which is positive under these constants. At n=33 (and any n), moving a fixed macroscopic fraction of phases by arbitrarily without an unpowered transport bound is not justified by q_T alone. This is a fixed finite prefix signature, not a failure of weak Sine in the limit, and not a solution of early Kac as eta goes to zero.
