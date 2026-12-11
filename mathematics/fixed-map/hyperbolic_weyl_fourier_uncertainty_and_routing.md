# A finite Weyl uncertainty alternative for every hyperbolic toral automorphism

**BGS-TRACE-546 (scoped).**

Let T be any fixed hyperbolic matrix in SL₂(Z), U∈SL₂(Z) any fixed integral change of basis and k≥1 an integer. In U-coordinates put

    S_k={±e₁, ±e₂, ±(k,1), ±(k+1,1)},       S=U S_k.
    E_n(f)=Σ_v 4 sin²(π det(n,v)/N) |f(v+n)−f(v)|²,
    A(f)=Σ_(n∈S)E_n(f),               D_T f(v)=f(T⁻¹v).

The sums are on Λ_N=(Z/N)² with counting ℓ² norm. For all odd N≥3 there are fixed constants c,c'>0 (depending only on T,U,k, not on N) such that for any normalized f with f(0)=0 and Σf=0 and any |ζ|=1,

    A(f)>c/N   or   ||D_T f−ζ f|| log(2N)>c'.                                (1)

These constants need not coincide with the explicit ones for the [native Pell case](physical_native_fgr_hyperbolic_fourier_uncertainty.md). Also for every n∈Z², independently of T,N and without any mean condition,

    E_n(f) ≤ C_k (1+||U⁻¹ n||₁)^8 A(f).                                      (2)

The power 8 is sufficient and is not asserted optimal. By the scalar alternative, the self-adjoint positive operator whose form is A(f)+||(D_T−ζ)f||² has a gap ≥c''/N off the two invariant directions, uniformly in ζ. It would be false to remove the transport term and assert that power for A alone. No return observable is implicit in these finite graph statements; a separate [specific compatible transfer construction](hyperbolic_modular_weyl_compatible_fourth_mixing.md) explains when (1) controls a physical fourth moment.

## Uniform comparison of all Weyl steps

Changing basis conjugates the lattice permutation and preserves the symplectic determinant, so assume U=I. Denote s(j)=|sin(πj/N)| and H(v)=max(s(x),s(y)), using centered coordinates. There exist C₀,C₁ depending only on k such that

    Σ_(H(v)≥C₀/N, e=e₁,e₂) H(v)² |f(v+e)−f(v)|² ≤ C₁ A(f).                 (3)

Here is a route proof. For a horizontal unit edge take the direct step if s(y)≥H/[4(k+1)]. Otherwise H=s(x); take (k+1,1),(−k,−1). The determinants at the two steps are (k+1)y−x and x−k y+1. Their sine weights are ≥H−(k+1)s(y) and H−k s(y)−π/N, both ≥H/2 if C₀≥4π. For a vertical unit edge take the direct step if s(x)≥H/[4(k+1)]. Otherwise H=s(y); one of j=k,k+1 has s(jy−x)≥H/2 because the two arguments differ by y. Take (j,1), then j negative horizontal steps at height y+1; the latter weights are ≥H−π/N. Thus each route has bounded length and displacement, and each used edge weight is ≥c_k H. In summing the input edges any one directed graph edge is within bounded displacement of only O_k(1) origins and occurs O_k(1) times. Cauchy along the route proves (3), including possible modular repeat visits in small dimensions. Row sine inequalities used here follow from the addition law and the triangle inequality.

For (2) put L=1+||n||₁. If H(v)≥C₂ L/N for sufficiently large C₂(k), walk along a fixed coordinate word for n of length <L. Every vertex of the word satisfies H(w)≥H(v)−πL/N≥H(v)/2≥C₀/N, including both ends of a negatively directed edge. The omitted sine weight is ≤L H(v), by the addition law. Cauchy along the word costs L; any directed unit edge can be reached from ≤L indexed starting positions. Applying (3) bounds this part of E_n by C_k L⁴ A.

At the remaining starts H(v)<C₂L/N, both centered coordinates have magnitude ≤C₂ L/2 since s(j)≥2|j|/N. This gives O_k(L²) such starting points even if the whole torus is included. Discard zero-cost edges, so neither v nor v+n is the origin. Both endpoints have centered size O_k(L), because centering the modular sum does not increase its minimal circular distance beyond adding ||n||₁. Link them via (1,1) by axis unit steps avoiding zero transverse coordinates: when y≠0 go horizontally at that height to column 1, then vertically; when y=0 leave first by a vertical step to row 1. Apply the construction backwards from the other endpoint. Length is O_k(L), using shortest circular segments. Every used sine weight is ≥2/N. The omitted weight is ≤L H(v)≤C₂L²/N, so the ratio of squared weights is O_k(L⁴). Counting starting points, allowing O_k(L) occurrences per route, and applying Cauchy costs at most O_k(L^(2+1+1+4)) A. This proves (2). No finite support assumption is needed on n.

## Proof of the transport alternative

In U-coordinates the new automorphism U⁻¹TU is still integral, unimodular and hyperbolic; write it as T again. Choose real eigencoordinates u,s of the action on integer vectors with |u(Tv)|=λ|u(v)|, |s(Tv)|=λ⁻¹|s(v)| for fixed λ>1 (negative eigenvalues cause no change). In these coordinates constants implicit below depend only on T,k. Neither eigendirection is horizontal: an integral hyperbolic unimodular matrix has no rational eigenvector, since a rational eigenvalue would be an integer unit ±1. The same holds for any chosen unimodular basis.

Let B=N² A(f). First suppose B≤cN for a sufficiently small constant c to be chosen. Pick K=ceil(C√(1+B)) with C fixed large, and R=floor(aN/√K) for a sufficiently small fixed a>0. Write m(v) for the centered sup norm. Thin cones |u(v)|≤m(v)/K and |s(v)|≤m(v)/K, restricted to K≤m(v)≤a' N for a fixed sufficiently small a', have squared f-mass ≤C_T(1+√B)/K. To see this, on each cone the transverse |y|=q is comparable to m(v) because the corresponding line is not horizontal. The allowed integer x on the row form an interval of length O_T(q/K+1)=O_T(q/K); its center is O_T(q). Enlarge to an interval of length comparable to q containing it and lying within the centered grid (decrease a' according to T). On this interval, squared row values are bounded by O_T(U/q+√(UV)), where U is row mass and V its sum of squared horizontal finite differences; telescope squared values starting at a row minimum. Since the horizontal part of A dominates 16q²V/N², summing over rows gives the cone bound by Cauchy. By choosing C large the cone mass can be made smaller than 1/1000.

For any v≠0 choose forward or backward transport according as its larger eigencoordinate is u or s. Its size after j steps has lower/upper bounds c_T λ^j m(v) and C_T λ^j m(v); the relative contracting coordinate is ≤C_T λ^(−2j). For 1≤m(v)≤K take j such that λ^j is between C₃ K and λ C₃K; choose C₃ large enough. The image is in a tested cone, at size between K and C₄ K²≤a' N if N is large and c small. For K<m(v)≤R take λ^j between C₅√K and λ C₅√K instead. The image again has size at least K, is in the corresponding cone, and has size ≤C₆√K R≤a'N by the choice of a. These are inequalities on the actual integer image, not modulus-wrapped growth assumptions. At most four signed times j=O_T(log(2N)) are required. If the second alternative in (1) fails, the squared mass of every set and its j-th translate differs by at most 2|j|c'/log(2N), by unitary telescoping. Choose c' sufficiently small. Since f(0)=0, the entire central box m≤R has squared mass <1/20.

The unitary symplectic DFT F has Ff(w)=N⁻¹Σ_v exp(−2πi det(w,v)/N)f(v). It commutes with D_T. For each n its transform interchanges translation X_n f(v)=f(v+n) and modulation Z_n f(v)=exp(2πi det(n,v)/N)f(v), with inverses: FX_nF⁻¹=Z_n⁻¹, FZ_nF⁻¹=X_n⁻¹. Since these two operators for the *same* n commute, the product-difference norm E_n(f)=||(X_n−I)(Z_n−I)f||² is unchanged. The two mean conditions exchange. Thus the Fourier mass of f on m≤R is likewise <1/20.

Cut f smoothly to g by a radial piecewise-linear cutoff which is zero for m≤R/2, one for m≥R and nearest-neighbor Lipschitz ≤2/R. Then ||g−f||²≤1/20, and (3) gives Σ_e||Δ_e g||²≤C_k(1+B)/R²: on retained gradient edges H≥cR/N, whereas the derivative of the cutoff uses only ||f||=1. By discrete Plancherel the mass of Fg outside m≤R is ≤C N²(1+B)/R⁴≤C'(1+B)²/N². Choose the fixed c small and N large so this is <1/100. The high Fourier norm of f would be ≤√(1/20)+1/10, contrary to its squared norm >19/20 there. This proves (1) for large N. For each of the finitely many remaining N, horizontal and vertical steps alone connect all nonzero sites (use the same nonzero-axis paths to (1,1)), giving a strictly positive graph gap on the two-constraint subspace. Decrease c finitely many times. This proof assumes no unproved finite-group expansion estimate or semiclassical correspondence.

## An explicit seed set always exists

When selecting a score supported on S for a given T it can be important that all eight *signed* seeds occupy different full T-orbits. This is possible for every T in the theorem. Let u=e₁ and v_p=p e₁+e₂. The invariant q_T(n)=det(n,Tn) is nonzero for every nonzero integer n. The quadratic p↦q_T(v_p) has nonzero leading coefficient q_T(u); its values at p,p+k,p+k+1 are distinct and larger in magnitude than q_T(u) for all sufficiently large positive p. Set U=(u,v_p) as its two columns. These four different invariant values separate the four unsigned seed pairs in S. Moreover ±n in each individual pair cannot occupy one T-orbit, since T^j n=−n with j≠0 is impossible for a hyperbolic T. Therefore the required eight orbits are distinct. This is an existence construction of a basis, not an assertion that the standard coordinate axes are singleton orbits for every hyperbolic T.
