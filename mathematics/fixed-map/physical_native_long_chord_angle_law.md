# Actual long chord Jacobians: exact angle law, fixed-pair formula and area-typical regularity

Registered scope: **BGS-TRACE-957**.

Classical statements at the original fixed tau=10^-80 for F=C_tau L, L=[[3,-4],[-2,3]], with the actual native kick C_tau. The normalized Weyl chord variable is B=J(y-x) with J(q,p)=(p,-q). These are not quantum propagation estimates at Heisenberg times, and the product-area conclusions are not statements for any specified fixed chord, chord lattice, stationary fiber, or trace weighting.

## 1. Exact normalized two-angle formula

For an integer t>=1 define the actual composite chord map at fixed B by

    Gamma^(t)_x(B)=J[F^t(x-JB)-F^t(x)] mod Z^2.

Using coherent lifts, its center Jacobian P_t=J(DF^t(y)-DF^t(x)), y=x-JB. Since both derivatives are symplectic in dimension two, exactly

    det P_t = 2-tr((DF^t(x))^-1 DF^t(y)).                   (1)

The actual Anosov lines are uniformly close to the global bare unstable and stable lines ([FM-001](fixed_model_symmetry_theorem.md)). Choose continuous positively oriented symplectic frames R_z=(u_z,s_z) with det R_z=1 by orienting each line in its fixed cone and rescaling. They and their inverses are uniformly bounded. One may take u_z of Euclidean length one in its cone. Then

    DF^t(z) R_z = R_(F^t z) diag(a_z(t),1/a_z(t)),
    a_z(t)>0,    exp(chi_- t)<=a_z(t)<=exp(chi_+ t),         (2)

with chi_->0, since one-step unstable dilation stays close to the positive bare multiplier. Let B_in=R_x^-1 R_y, B_out=R_(F^t x)^-1 R_(F^t y). Diagonal multiplication and cyclicity give

    tr((DF^t(x))^-1 DF^t(y))
      =(a_y/a_x)(B_out)11 (B_in^-1)11
       +(a_x a_y)(B_out)21 (B_in^-1)12
       +(a_x a_y)^-1 (B_out)12 (B_in^-1)21
       +(a_x/a_y)(B_out)22 (B_in^-1)22.

Here U_t(x,y)=(B_out)21=det(u_(F^t x),u_(F^t y)), and S_0(x,y)=(B_in^-1)12=det(s_x,s_y). Thus the signed normalization is

    det P_t/(a_x a_y) = -U_t S_0 + E_t,
    |E_t|<=C[a_x^-2+a_y^-2+(a_x a_y)^-1+(a_x a_y)^-2]
          <=C' exp(-2 chi_- t).                            (3)

This is an exact endpoint factorization with quantitative error, not a perturbation in t tau. It isolates outgoing unstable angle separation and incoming stable angle separation; either can be small on a selected ray. The usual unnormalized error bound O(exp((chi_+-chi_-)t)) follows directly from the four terms, but (3) is sharper per ray.

## 2. Exact original fixed pair, regular for every t>=2 despite one-step caustic

The physical points x=(0,0), y=(1/2,0) are exactly fixed by F. Indeed the native g has both first derivatives zero on the vertical q lines 0 and 1/2, and these two points are fixed mod integers by L. At these points g_pp=g_qp=0. In angular q variable the derivatives r'' at q=0 and q=1/2 are respectively 98 and 2, the r sin mixed term contributes zero there, and cos(alpha)=-3/5. Thus g_qq/(2 pi)^2 is exactly -39.212 at x and +48.612 at y. This is obtained as -49+98/10+(2/100)(-3/5), respectively 49+2/10+(98/100)(-3/5). The kick derivative at each point is an exact unipotent shear because the vector field linearization at the stationary point is nilpotent. Put

    c_x=2 pi tau (-39.212),       c_y=2 pi tau (48.612),
    G_i=DF(i)=[[3,-4],[3c_i-2,3-4c_i]].

Let alpha_i=3-2c_i, chi_i=arcosh(alpha_i)>0, Δ=chi_x-chi_y and

    kappa=(alpha_x alpha_y-1)/(sinh chi_x sinh chi_y)>1.

The strict inequality follows from (alpha_x alpha_y-1)^2-(alpha_x^2-1)(alpha_y^2-1)=(alpha_x-alpha_y)^2>0. To compute exact powers use T_i=G_i-alpha_i I=[[2c_i,-4],[3c_i-2,-2c_i]], with T_i^2=(sinh chi_i)^2 I and half tr(T_x T_y)=alpha_x alpha_y-1. Thus (1) gives

    det P_t = 2(kappa-1) sinh(t chi_x) sinh(t chi_y)
              -2[cosh(t Δ)-1].                            (4)

At t=1 this is zero because G_y-G_x has one nonzero row. The same identity gives (kappa-1)sinh chi_x sinh chi_y=cosh Δ-1. For t>=2 the ratio of the subtracted term to the first is therefore

    [sinh(t d)/sinh d]^2
      / ([sinh(t chi_x)/sinh chi_x][sinh(t chi_y)/sinh chi_y]),
      d=|Δ|/2.

For fixed d<chi_i, the factor sinh(td)/sinh(t chi_i) decreases in t since u coth u increases. At t=2 the ratio above is at most cosh(d)^2/cosh(min(chi_x,chi_y))^2<.14 at the literal coupling, using min chi_i>1.7 and d<.01. Thus (4) is positive for **every** integer t>=2, with

    det P_t ≍ tau^2 exp[(chi_x+chi_y)t]                     (5)

uniformly in t>=2 for the actual tau. Here kappa-1≍tau^2 directly from its squared ratio identity and c_y-c_x=2 pi tau (87.824). The exponent is the actual chi_x+chi_y, not bare 2 log(lambda) at unbounded t. This native ray proves composite regularity even though its separate one-step Weyl chart is singular; its kick chords have zero physical impulse, so this is not a large-jump path estimate. No uniform-in-t endpoint chart width or semiclassical remainder is claimed.

## 3. No atoms in either actual direction law

If an invariant line field (stable or unstable) had an atom at a fixed projective line ℓ under area, its level set E would have positive area. Recurrence for the actual area-preserving F gives an integer k>=1 with area(E intersect F^-k E)>0. For a fixed nonzero v in ℓ, covariance makes the real-analytic torus function det(DF^k(z)v,v) vanish on this positive-area set, hence everywhere. Average over z, using that a lift of F^k is L^k z plus periodic displacement. This gives det(L^k v,v)=0, so ℓ is a bare eigendirection of L (the positive distinct eigenvalues stay distinct under every positive power). At the exact fixed point x=(0,0), this would require G_x^k to preserve ℓ. G_x has two distinct positive eigenvalues, so G_x^k has the same two eigendirections as G_x. But G_x is the nonzero vertical shear times L; it does not preserve either bare eigendirection because each has nonzero first component. Contradiction. The two actual direction pushforwards are therefore both nonatomic. No analyticity of the line fields themselves is used.

## 4. Area-typical composite regularity and the mixing law

For (x,y) drawn with independent area, S_0 and U_0 have zero probability of value zero: this is equality of independent projective lines with nonatomic laws. U_t has the same distribution as U_0 for every t by invariance of product area. Thus for any fixed 0<beta<chi_-, outside a set whose product area tends to zero, simultaneously |S_0|,|U_t|>=exp(-beta t). No rate is claimed for that exceptional area. By (3) these pairs satisfy, for all sufficiently large t on the corresponding time-t set,

    |det P_t| >= (1/2) a_x a_y exp(-2 beta t),
    sigma_min(P_t) >= c min(a_x,a_y) exp(-2 beta t).          (6)

The latter follows from the actual norm bound ||P_t||<=C(a_x+a_y) and the two-dimensional singular-value product. In particular both singular scales typically grow exponentially if beta<chi_-/2. This is a sequence of time-t high-area sets, not almost-everywhere eventual nondegeneracy with a claimed rate.

Use the established mixing of literal area ([FM-018, §4](frozen_operator_transfer_coercivity.md), O11; summarized for this map and F×F in [TRACE-531](physical_native_two_end_dirichlet_clock_mixing.md)). Product mixing and continuity of the covariant frames give convergence in law of (S_0,U_t) to the independent product of the two marginal scalar angle laws. To see it on general continuous tests of the pair, first factor one-variable tests and then approximate continuous functions on the compact joint range by finite sums of products. Equation (3) then gives convergence in law of det P_t/(a_x a_y) to minus the product of those independent angle variables. Each marginal angle determinant is symmetric by swapping x and y, and has no zero atom by §3; hence the positive and negative determinant proportions tend to 1/2 each under product area. This is only a classical sign of center-Jacobian determinant: no inference about a Maslov sign, unweighted discrete sum, or quantum trace is licensed.

The independent area pair measure equals Haar in (x,B) for B=J(y-x), hence averages ALL initial chords. None of the measure statements here imply a fixed-chord statement, an equally weighted N-grid assertion, control of the singular set when sampled by actual constrained branches, or an approximation at t comparable to N. The earlier finite-step Planck composition is a distinct, genuinely quantum local result.

The finite replay checks the Cayley recurrence, exact chord determinant formula and positivity over rational specializations of the common coupling scale on a finite sample. The theorem for the literal fixed coupling and all t is analytic.


There is a separate **exact generic fixed-chord nondegeneracy** statement, without any quantitative estimate. At the single fixed point x=(0,0), for each t>=2 the analytic function of B given by det P_t(x,B) is nontrivial by the protected pair in §2. Outside its Haar-null zero set, x↦det P_t(x,B) is also nontrivial and therefore has area-null zero set. Intersecting these conclusions over the countably many integer t>=2 gives: for Haar-almost every B, for area-almost every x, all these determinants are nonzero. This does not treat any prescribed B, the Weyl grid, a uniform chart, or a quantitative asymptotic along any fixed chord.
