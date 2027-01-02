# Fixed-q exact analytic stationary Hessian inverse without a q-times-perturbation smallness assumption

**Native companion to 17fc293a and 7fb92ce8, and to the Gaussian stationary transfer.** Fix any q independent of N, positive proportional segment clocks and total corridor as there. This supplies the fixed-algebra analytic Hessian inverse, determinant square root, real guard admissibility, and a core-tail admissibility replacement needed to run the stationary Gaussian about the *actual* Hessian rather than a small perturbation of a q-dependent bare Hessian. It does not assert growing-q uniformity or evaluate the exceptional independently marked scalar.

## 1. Off-root symplectic matrices and exact determinant in the full algebra

Work in the actual fixed-width independent-date Wiener algebra, shrinking its fixed width once if needed for all maintained analytic cone estimates. For every formal date j use the true horizontal derivative matrix D F(X_j); it is symplectic on real independent X by the actual local map, and its symplectic polynomial identity extends analytically to the fixed complex strip. The derivative of the relative segment Green equation at the zero parameter is exactly the forced cyclic linear equation with these local matrices. Therefore for segment i at its terminal it gives the inverse S_i=(A_i-I)^-1 of the product A_i of its actual date derivative matrices, in the full algebra. The product A_i itself need not have bounded norm; its resolvent response S_i is uniformly bounded in that algebra by the genuine linear Green contraction. This identity holds for the formal independent dates, not only after evaluation on actual roots, since it is obtained by differentiating the actual independent-date equation whose zero solution is identically zero.

For every symplectic invertible A_i-I in this commutative coefficient algebra, the identity

    S_i J + J S_i^T = -J

follows exactly by multiplying the symplectic polynomial relation as in 7fb92ce8. Consequently each source Hessian (S_i+I/2)J and the full constrained Hessian, including the ordinary scalar cocycle, are symmetric in that full algebra. In particular the derivative at zero of the cumulative seam-gap vector in the radial scalar lift e0a/7fb is already symmetric; the Hessian at parameter zero of the scalar radial integral is this same matrix, not an unspecified symmetric approximation. This observation is needed only at parameter zero. No off-root global envelope integrability for arbitrary inconsistent date arrays is asserted.

The noncommuting determinant elimination in 17fc293a is algebraic over this same commutative Wiener coefficient algebra (each A_i-I is invertible there). In two underlying dimensions the block eliminations and any block-coordinate reorderings have determinant sign +1, as do the triangular cumulative-gap transform and the q-1 copies of J. Hence the exact signed identity is

    det H_q = det(A_q...A_1-I) / ∏_i det(A_i-I).                 (1)

One can check the sign explicitly by using x_1,w_1,...,w_(q-1) as full coordinates with x_(i+1)=A_i x_i-w_i: each diagonal -I block has determinant +1, and removing the final two-coordinate product block entails only an even-dimensional block permutation. Passing from the full v,w coordinate maps to their common zero-sum subspace uses the same sum as last coordinate, with determinant-one transformation on both sides. No commutation of A_i is used.

## 2. Exact expanding multiplier ratio and bounded analytic inverse

The actual near-bare symplectic cone matrices D F(X_j) have the maintained contracting cyclic unstable slope graph also for arbitrary independent-date arrays in the fixed algebra. To make the multiplier identity explicit, choose the fixed bare symplectic eigenbasis. The actual one-step derivative matrix is uniformly close to diag(lambda,lambda^-1), and the cyclic unstable slope in a fixed small complex ball solves the standard projective one-step recurrence with fixed contracting derivative. Start from any fixed admissible slope and iterate; the contraction provides the unique analytic cyclic graph. At each date choose the normalized unstable vector with first coordinate one. Its image has first coordinate theta_j uniformly close to lambda and a uniquely prescribed next normalized slope. Hence the entire cyclic product has expanding multiplier

    Lambda_gamma=∏_j theta_j = lambda^(clock_gamma) exp(Σ_j r_(gamma,j)),
    r_(gamma,j)=log(theta_j/lambda),

where the near-one logarithm is genuinely analytic in the fixed algebra. The theta_j and the local r_j have uniform analytic bounds and fixed local derivatives in the date and slope variables. This construction is the same exact horizontal expanding multiplier appearing in the maintained ordinary stability amplitude (where the rate log is written 2Σ a_j). It also directly proves the algebraic multiplier identity: conjugate the product by the triangular basis with its exact cyclic unstable vector as first column; its diagonal entries are Lambda_gamma and Lambda_gamma^-1 by determinant one. Thus

    det(A_gamma-I) = -Lambda_gamma (1-Lambda_gamma^-1)^2          (2)

as an identity in the full algebra, not merely a bound on real trajectories.

Compare the q separately closed critical segment slope graphs to the ordinary full M reference slope graph. This is the same seam-reset contraction proof as 7fb92ce8/497ae9c4, here applied directly to the exact horizontal normalized slope maps: on interior edges the relative graph difference is contracted, seam jumps bounded, and both past graphs can be truncated inside the union of fixed seam neighborhoods to prove actual localized independent-date dependence. The relative rate sum

    T(X)=Σ_(joined) r_j - Σ_(all separate segments) r_j

is therefore uniformly bounded in the fixed A algebra with exponentially small projected date tail, since only q seams differ. The exact lambda powers cancel. Consequently

    Lambda_M/∏ Lambda_i = exp(T(X))

is a bounded analytic invertible function in that algebra; its inverse is exp(-T). The true cyclic expanding multipliers obey ||Lambda_gamma^-1||<=C exp(-c clock_gamma), by the uniform small near-bare rate bound. Hence all factors 1-Lambda^-1 and their inverses are analytic bounded and exponentially close to one. The compact proportional corridor makes their projected dependence tails uniformly exp(-cR), as in the actual amplitude companion.

Combining (1) and (2) yields the exact analytic signed determinant ratio

    D_q := (-1)^(q-1) det H_q
       = exp(T) [(1-Lambda_M^-1)/∏_(i=1)^q(1-Lambda_i^-1)]².    (3)

It has a bounded analytic inverse and the explicit analytic square root

    sqrt(D_q) = exp(T/2) (1-Lambda_M^-1)/∏(1-Lambda_i^-1).

On real independent-date arrays all Lambda are positive expanding and T real, so this is precisely the positive sqrt(|det H_q|). The choice is globally specified by the genuine normalized unstable multiplier construction, not a local branch of an arbitrary determinant close to a q-dependent bare constant. Every entry of H_q is bounded in the fixed algebra by the bounded S_i responses and fixed cumulative/cocycle matrices. For each fixed q its adjugate therefore has bounded algebra norm, and (3) gives a bounded exact H_q^-1 by the adjugate identity. The projected localization of the inverse follows from the same fixed-width log-rate and resolvent localization, or by comparing to the sufficiently accurate fixed-core approximation H_R and using inversion stability. Constants may depend on q without restriction.

For every real independent-date tuple the step matrices lie in the same near-bare positive hyperbolic cone. The symplectic interpolation argument of 7fb92ce8 section 2 therefore gives H_q signature (q-1,q-1) uniformly over all real tuples, not only true orbit arrays. This uses hyperbolic nonzero determinants throughout the symplectic path, not smallness of a q-dimensional Hessian perturbation. No assertion of uniform inverse or chart size as q grows follows.

## 3. Gaussian calculus about the actual Hessian

Use dimension d=2(q-1) and radian Hessian H=2pi H_q (the fixed scaling is harmless). On each fixed compact chart let Q be the real positive guard Hessian, and consider K=T_clock Q-iN H with polynomial contact strength T_clock comparable to L and lambda=T_clock/N tending to zero. The actual H and H^-1 are bounded in the fixed algebra by section 2, and Q has a bounded fixed algebra norm from the analytic centered gap. Thus

    K^-1 = N^-1 [I+lambda (-iH)^-1 Q]^-1 (-iH)^-1

with the Neumann inverse valid for sufficiently large N for each fixed q. (Order of the factors follows K=N(-iH)[I+lambda (-iH)^-1 Q].) This is an expansion about the actual Hessian, not about a bare H0. The Gaussian determinant has the exact factorization

    det(K/N)=det(-iH) det[I+lambda (-iH)^-1 Q].

Since d=2(q-1) and signature is (q-1,q-1), det(-iH)=(-1)^(q-1)det(H) is positive on the real slice, with its bounded analytic square root/inverse supplied by (3) and fixed 2pi factors. The extra determinant near one admits the convergent analytic square root and inverse. Therefore Gaussian moments and all fixed-degree Wick coefficient bounds of the centered stationary expansion follow in the actual fixed algebra by the same combinatorial estimates: inverse Gaussian matrix costs O_q(N^-1), determinant prefactor O_q(N^-d/2), and the degree-dependent factorial constants may depend on q. In choosing a growing Taylor proof degree N^delta, choose delta sufficiently small depending on these fixed q constants, then the strip/contact exponents as in d9fe77a. This avoids any assumption that q times the fixed perturbation is small.

Uniform real centered phase/guard admissibility also follows from the same inverse bound: D_u S_rel(X,0)=H_q is uniformly invertible for every real independent-date tuple, with uniform real lower singular value for fixed q. Higher analytic derivatives are uniformly bounded on the fixed small parameter chart. Hence the real principal contact vector, proportional to D_u S_rel(X,u), satisfies |D_u S_rel(X,u)|>=c_q |u| for sufficiently small |u|, uniformly over all such real tuples (linearize at zero and absorb the quadratic error). The cosine lazy guard then has positive definite real quadratic Hessian and P0<=1-c_q' |u|² on this chart. This establishes uniform admissibility without comparing every real H_q to one fixed bare H0 in operator norm. The actual discrete O(h) phase correction is still retained separately as in 0c610.

## 4. Core evaluation without a convexity assumption on real admissible data

The localized functional calculus in 43e5/d9fe uses a finite core tuple and a tail Taylor expansion. Its proof can be used without assuming that convex averages of arbitrary valid symplectic tuples remain valid, as follows.

Let Theta(X) denote the actual tuple of centered analytic data (action, principal guard/gap, amplitude, inverse/determinant quantities as needed) valued in the fixed analytic parameter coefficient norm E. The established localized bounds give

    ||Theta-P_R Theta||_(A_R0,E) <= C exp(-cR).

At a fixed real setting of the core coordinates, choose arbitrarily a real setting of the exterior independent dates and evaluate the full tuple there. It is an admissible real tuple by the uniform real-independent-date cone, determinant and centered guard arguments above. The core value P_R Theta is within C exp(-cR) of this genuine full real tuple, immediately from the displayed coefficient norm inequality. There is no need to assert that the average of matrices stays in a symplectic cone. If the stationary center is a local affine seam lift, the seam coordinates belong to the core and the same fixed local chart lift is used; changing exterior dates does not move that center. Choose R large multiple of log N so this error is much smaller than the holomorphy-ball radius rho of d9fe. Moving the core to a complex strip of sufficiently small fixed multiple of rho adds O(rho) in E by the same fixed-strip Fourier moment bound as 19fbf38c. The core therefore remains in the required holomorphic neighborhood of a valid real tuple. The entire exterior-tail Taylor expansion remains in its fixed Wiener norm and converges exactly as in the hybrid proof.

This argument uses existence of a nearby admissible full real tuple for each real core value, not a single coherent choice of that tuple over the complex domain. The evaluated functional is the same holomorphic function of the actual core wherever its parameter balls overlap, since the finite-grid sum and Gaussian branch are uniquely defined there by the actual determinant continuation. The real-reference choices only establish a uniform bound, not a new patchwise definition. Fixed local Gevrey seam masks remain supported in the stipulated real valid margins.

## 5. Scope

This provides the missing analytic determinant inverse, true positive determinant branch, fixed-q symmetric Hessian and uniform real centered guard class for applying the Gaussian stationary transfer to the actual q-cycle data. It complements the actual relative phase/amplitude/deck composition 7fb92ce8 and the full ordinary unmarked modular stationary argument; use the actual H rather than a q-perturbatively small approximation to a bare H0 in every Gaussian coefficient estimate. The full fixed-q signed mixed contact input and chronology/branch reconstruction remain required. These facts do not evaluate the retained independently localized scalar projection or the native canonical J2, and no bound uniform for growing q is asserted.
