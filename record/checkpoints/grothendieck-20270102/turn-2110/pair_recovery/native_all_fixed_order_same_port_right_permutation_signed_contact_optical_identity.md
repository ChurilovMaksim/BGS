# Actual all-fixed-order same-port right-permutation signed contact optical identity

**Native matched-permutation cancellation at the sharp common Planck scale.** This uses the genuine separated endpoint principal terminal synthesis (Half recovered758b4ba5), actual bounded row corrections, and the all-fixed-order same-port contact law3ba8a13b. The same normalized physical port is used in each clock factor, so its repeated right endpoint is exactly permutation invariant, even for arbitrarily long signed clocks. We obtain the ACTUAL signed local right-permutation contact expectation at leading order, with all true curved phases retained. This is a matched complete optical contraction, not a proof of the separately projected scalar chirality or full generator stationarity.

## 1. Exact principal right-permutation identity for the same port

For q fixed write physical product-chart labels x_i=Psi(u_i,s_i). For any permutation pi define T_pi X by x'_i=Psi(u_i,s_(pi(i))). It preserves the common product chart with product leaf cutoffs, and maps a common physical Planck contact into a common Planck contact of a slightly larger fixed radius, because Psi and inverse are Lipschitz on the fixed small margin. Its physical area Jacobian is

    Jac T_pi = prod_i rho(x'_i)/rho(x_i)>0.

The recovered actual principal endpoint kernel has separated rank-one form, fixed common endpoint cutoffs, separable common product output cutoff, area factor rho^-1/2, and gauge exp(2pi i N Gamma(x)); it gives the established exact right-swap relation for transpositions. The same follows for every fixed pi either by composing transpositions with the Jacobian/cocycle multiplication or directly exchanging the right endpoints in the product of separated rows. With the convention of Half's recovered source put

    R_pr,pi F(X) = r_pr,pi(X) F(T_pi X),
    r_pr,pi(X)=sqrt(Jac T_pi) exp(2pi i N [sum_i Gamma(x_i)-Gamma(x'_i)]).

In the transposition convention this is exp(-2pi i N true rectangle area) times the Jacobian half-density. This exact expression retains the actual nonlinear mixed phase, not its frozen quadratic version. Ordinary deck phases are maintained by the fixed common lifted endpoint/chart assumptions of the source.

Let X_i=U^(m_i) vv* for the SAME normalized port v and arbitrary signed clocks m_i; counting HS vectorization has right endpoint vector conjugate(v) in every copy. The quantum right permutation S_pi therefore fixes the whole tensor EXACTLY, since only these identical right factors are permuted. It commutes with the arbitrary left transports U^(m_i) for this reason. Thus for the principal terminal output

    F0(X)=prod_i (A0 X_i)(x_i),

we have the pointwise physical identity

    R_pr,pi F0 = F0.                                            (1)

This equality can also be read directly from the separated factors: the products of right one-leaf endpoint evaluations are unchanged under pi, the left factors keep u_i and their own clock, and the gauge/Jacobian in r_pr precisely compensates the density/gauge ratio. No assumptions on p_m or independence of the clocks enter. It would be false for arbitrary different ports without retaining their permutation-dependent overlap.

## 2. Actual finite row correction on the transformed sample grid

Let f_i=A_N X_i, F=prod_i f_i. The maintained A_N-A0 is O(N^-1) in op norm on the normalized counting HS/input and physical/output spaces. For the required off-grid evaluations at T_pi X, we need its row and mean bounds on general separated physical samples, not an unsupported interpolation claim.

These follow by the same uniform TT* kernel estimates in the recovered separated endpoint source: each leading coefficient, and each fixed stationary correction coefficient, has counting-row Gram kernel bounded by C_P(1+N dist(x,x'))^-P plus arbitrary power-small errors. The proof is in the endpoint Fourier variables with fixed chart margin, and holds for arbitrary real output points in the chart. On any sample set separated by c/N, Schur row summation gives the uniform synthesis bound. The expansion after extracting the leading coefficient gives ||A_N-A0||<=C/N on every such sample set; pointwise row HS errors are O(N^-1). This is valid on every fixed chart and for the separable cutoffs being used, with constants uniform over separated samples. No grid inverse is required.

The tuple samples X on the physical product grid have spacing comparable to 1/N in 2q dimensions; their T_pi images retain separation c/N and satisfy enlarged common contact. Cover each physical output chart by physical cells of side 1/N. The number of transformed tuple samples in any product of q such cells is uniformly bounded, by separation and volume. For a given first cell there are O(N) available contact neighbor cells for each of the other components. This gives the same O(N^(q+1)) total tuple count and fixed-cell contact counts as ordinary grid evaluations.

For a fixed clock / covariance and either leading or error synthesis, define in each physical cell the supremum squared mean field of the Gaussian row on that cell, restricted to the valid chart. A representative attaining (or approximating to arbitrary error) this supremum can be selected in each cell. Divide the cells into a fixed number of color classes so representatives in each class are c/N-separated (e.g. use residue classes modulo 3 in each grid coordinate). The uniform sample Bessel estimate just proved then gives

    sum_cells sup |mu_leading|² <= C/N,
    sum_cells sup |mu_error|² <= C/N³.                           (2)

Indeed the input mean U^m R/N has squared HS norm <=C/N and the error synthesis op bound on each sample family is C/N. The row-wise fixed moments of centered Gaussian fields are O(N^-p) and O(N^-2p), respectively, for the p-th absolute moment, by their bounded/O(N^-1) row HS norms as in3ba8. Thus the product-error estimates in3ba8 §3 remain valid on the transformed tuple sample set: group tuples by these product cells (uniform bounded multiplicity), sum each centered slot via its pointwise moment bound and O(N) contact cells, and each mean slot via (2). For any fixed q, every product with at least one error slot has expected squared contact norm o(N^(1-q)), on both the original and the T_pi-transformed sample sets. The corresponding whole leading product contact norm squared is O(N^(1-q)). The common normalization of the broad Gaussian port is handled with the same exponentially small bad norm bound and good-event relative scaling of3ba8; no independent normalization hypothesis is made. This is why a global O(N^-1) operator error was not used naively at q>=3.

## 3. Actual sharp signed local optical contact

Let chi_N in [0,1] be any deterministic physical common-contact weight. Define the signed contact form

    Z_N,pi = E_v sum_X chi_N(X) conjugate(F(X))
                             r_pr,pi(X) F(T_pi X).

The actual principal permutation factor has uniformly bounded modulus by near-bare chart geometry. One may also multiply it by an admitted literal feedback factor 1+O(N^-1) uniformly on the fixed chart (when available; no unproved higher-q feedback formula is presumed), at cost o(N^(1-q)). Replace each F by F0 using the contact-weighted Cauchy inequality and the row estimates of section 2. The two error terms cost o(N^(1-q)), since both principal squared contact norms are O(N^(1-q)) and their difference squared norms are o(N^(1-q)). By (1), the remaining exact principal expression is

    E_v sum_X chi_N(X) |F0(X)|².

Hence the all-fixed-q actual local law3ba8 gives

    Z_N,pi = N^(-2q) sum_X chi_N(X) prod_i
             || R^1/2 B_(x_i)* U^(m_i) R^1/2 ||HS²
                       + o(N^(1-q)),                            (3)

uniformly arbitrary signed clocks, all fixed pi, bounded positive broad R with trace N. Here R is the Gaussian aperture covariance numerator, not the physical permutation factor. In particular **the entire leading signed twisted common-contact optical coefficient is REAL and exactly the same as the positive contact coefficient**: Im Z_N,pi=o(N^(1-q)). For isotropic R=I, multiplying by N^(q-1) gives the same explicit nonzero classical contact coefficient as3ba8 (2), for any fixed physical scaled contact kernel chi. No reflection-even assumption on chi is needed in this twisted identity, because the exact shared-port right permutation already compensates the true area phase.

For comparison, a different observable merely multiplying the diagonal contact by the bare phase exp(2pi i N[sum Gamma(x)-Gamma(T_pi x)]) has a different leading formula. For a compact scaled leaf-gap cutoff chi(U,S), set U_i=sqrt N(u_i-u_1), S_i=sqrt N(s_i-s_1), U_1=S_1=0. The exact mixed derivative Gamma_us=-rho and cancellation of pure leaf terms give

    N[sum Gamma(x_i)-Gamma(x'_i)]
        -> -rho(x_1) sum_i U_i(S_i-S_(pi(i)))

uniformly on the compact contact. The same complex-weight Wick estimate (absolute bounds with |chi|<=1) and the physical leaf Jacobian yield for isotropic port its scaled limit

    int_x nu(x)^q rho(x)^(q-1)
      int_(U,S) chi(U,S)
          exp[-2pi i rho(x) sum_i U_i(S_i-S_(pi(i)))] dU dS dx.

If chi is even under simultaneous S reflection this is real by the exact quadratic reflection. For nontrivial pi and a nonzero open nonnegative profile, the corresponding cosine loss relative to unweighted positive mass is strictly positive (the indicated mixed polynomial is not identically zero, and its discrete phase-one level sets have measure zero). This second bare-phase calculation is deliberately distinguished from the twisted right-permutation identity (3), whose leading phase cancels exactly against the same-port endpoint exchange. The actual optical contraction uses the appropriate *twisted* form when it really is a complete right permutation.

## 4. Correct scope and remaining sign

The theorem establishes a genuine local matched optical mechanism: a shared physical rank-one endpoint makes the right permutation invariant, the actual nonlinear terminal gauge/half-density represents that permutation, and all extra local Gaussian connected contractions and finite corrections are controlled at the sharp common-contact scale. It works for all fixed orders and arbitrary signed physical clocks. It does NOT identify an arbitrary source-target W6 pair with a same-port complete right permutation, nor show that all unequal optical phase counts disappear. For independent scalar histories, different right ports, nonlocal/root-dependent signed weights, or complement of complete contraction, the exact identity (1) is absent and further signed information is necessary. A leading local signed term is real and known here; the native full signed generator and J2 remain open.
