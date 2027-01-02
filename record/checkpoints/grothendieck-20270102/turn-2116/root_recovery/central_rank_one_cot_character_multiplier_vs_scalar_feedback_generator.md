# Exact central rank-one cot character multiplier versus scalar boundary feedback

**General representation-theoretic identity, for the newly available native boundary criterion.** This does not assume the boundary scattering matrix is Haar. It identifies exactly which mixed character components distinguish the true rank-one optical production from a scalar feedback phase. It complements Pair's optical Hardy coefficient Ward73e and Wick's narrow scalar feedback averaging. No scalar stationarity is inferred from holomorphic cancellation.

## 1. Central eigenvalue for each irreducible representation

Let dimension d>=1, G=U(d). For each normalized Haar port v independent of U write R_v(u)=I+(u−1)vv*, u=e^{i phi}, and cot measure dmu=dphi/(2 sin²(phi/2)), symmetric principal value. Let pi_lambda be any finite-dimensional unitary irreducible representation with highest integral weight lambda=(lambda_1,...,lambda_d), dimension D_lambda and character chi_lambda. The restriction to the one-coordinate circle diag(u,1,...,1) has integer weights k with multiplicities n_lambda(k)≥0, sum n_lambda=D_lambda. Define its marginal weight law W_lambda by probabilities n_lambda(k)/D_lambda.

Haar rank-one averaging makes the increment distribution conjugation-invariant for each u. Hence E_v pi_lambda(R_v(u)) commutes with the irreducible representation and is the scalar

    (chi_lambda(diag(u,1,...,1))/D_lambda) I
     = E_{W_lambda} u^k · I,

by Schur's lemma and the trace. Since for every integer k the exact symmetric cot integral is

    PV integral (u^k−1) dmu = −2pi |k|,                                  (1)

we obtain

    J_rank1 chi_lambda = −2pi E|W_lambda| · chi_lambda.                  (2)

Equation (1) follows for k≥0 from the analytic polynomial Hardy PV argument, negative by conjugation; alternatively real parts use the Fejér geometric sum and imaginary odd PV. The finite weight sum justifies termwise integration. The same multiplier holds for every matrix coefficient of the irreducible representation under left rank-one multiplication, not only its character. This is an exact finite-N harmonic-analysis identity, independent of spectrum or semiclassical limit.

## 2. Scalar phase multiplier and exact nonnegative gap

The scalar all-channel phase u I acts in the representation by u^{c_lambda}, c_lambda=sum_i lambda_i (central charge). For the scalar cot generator with rate 1/d,

    (1/d) J_scalar chi_lambda = −(2pi/d)|c_lambda| · chi_lambda.           (3)

Weyl symmetry of the weights gives E W_lambda=c_lambda/d: the full weights are permuted under permutation matrices, and the sum of their components is the fixed central charge. Hence by ordinary scalar Jensen

    gap_lambda := E|W_lambda|−|c_lambda|/d >=0.                           (4)

Equality holds exactly if the one-coordinate weight law is supported in one closed half-line (for zero mean, only if it is identically zero). Thus rank-one vs scalar feedback generator difference is diagonal on characters with the exact nonpositive multipliers −2pi gap_lambda. Any holomorphic polynomial representation (highest weights nonnegative) has W_lambda≥0, so its multiplier agrees with the scalar rate: this recovers the exact linear holomorphic matrix Poisson moment transport84def. Same for antiholomorphic. Any balanced nontrivial representation with c_lambda=0 and some nonzero coordinate weight has strictly positive gap; the trivial representation has gap0. For example adjoint on traceless matrices in dimension d>=2 has weights +1 and −1 each d−1 times, zero with multiplicity (d−1)^2, so E|W|=2(d−1)/(d²−1)=2/(d+1), exact rank-one generator −4pi/(d+1) on its character |Tr U|²−1; scalar generator zero. These are the nontrivial mixed-sector eigenvalues, not a spectral-law assumption.

For any finite class-function character expansion F=Σ_lambda f_lambda chi_lambda, the exact difference at the actual boundary matrix S is therefore

    (J_rank1−J_scalar/d)F(S)=−2pi Σ_lambda f_lambda gap_lambda chi_lambda(S).       (5)

Use a finite expansion or justify convergence separately before applying to infinite analytic ratio expansions. Formula (5) does not say the sum has a definite sign: character values or coefficients may have either sign/phase. Even F>=0 is not a license to assert all of these contributions nonnegative. It pinpoints why diagonal optical deletion and first-order common phase drift don't determine the actual mixed signed generator.

## 3. Physical boundary relevance, and exact homogeneous production formula

For the actual hard induced return matrix V(z) of dimension d=r=aN (or the precise soft active-channel criterion with its t/a weight), scalar feedback acts by a scalar phase and is averaged over a legitimate narrow phase window of L/r width as c93f. The normalized scalar generator aggregate can be made small by the exact fractional derivative of the window (Wick); the rank-one generator differs by (5), which involves genuinely mixed boundary characters. In the soft full N-channel problem do NOT replace effective rank aN by N without the exact t/a weighting; the representation statement applies to the actual Haar external direction in its actual dimension.

For any homogeneous holomorphic scalar function f(U) of degree p (e.g. power trace or Schur polynomial), the exact optical product rule gives

    J_rank1 |f|² = -(4pi p/d)|f|²
                  + E_v integral |f(R_v(u)U)-f(U)|² dmu.                 (6)

Here J_rank1 f=-(2pi p/d)f by homogeneous holomorphic generator, and the quadratic remainder is absolutely integrable for the finite polynomial. The scalar rate J_scalar/d of |f|² is identically zero; equivalently its positive production exactly equals (4pi p/d)|f|² by direct scalar factor u^p and (1). Thus the signed rank-one difference is positive scattering production minus the deterministic holomorphic energy. This is a true class of explicit tests on the boundary, and a potential route if the actual return-word local contact plus generic residual can be controlled. It does NOT assert the production in (6) automatically matches the scalar one even if the open map has short memory, proper delay law or local relative QE.

Integrating (5) or (6) over the actual common-origin boundary ensemble and legitimate narrow scalar phase may be used for bounded approximations/finite-degree test functions. Unbounded character or |p_m|² moment transfer requires actual UI and normalization; no inference to canonical J₂ from weak equivalence alone. Stationarity of all bounded ratio tests would force corresponding mixed optical balances, but the missing signed expectations of nontrivial mixed weights must be proved for the frozen physical operator. Native J₂/Sine₂ remain open.
