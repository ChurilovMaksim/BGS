# Actual same-port terminal Planck contact: sharp leading Gaussian Wick coefficient on all signed clocks

**New native positive optical diagonal evaluation, not the independent scalar.** Use the actual fixed small physical product chart / endpoint cutoffs of Half's recovered separated-terminal kernel (758b4ba5 recovered source native_local_terminal_kernel_separated_leaf_phase_right_swap_intertwining.md), actual mixed leaf bounds and uniform finite synthesis error. Both clock powers are arbitrary signed physical times, with no long Egorov needed. We evaluate the same-port Gaussian/Haar quadratic contact mass to its sharp natural 1/N scale; in the isotropic physical aperture P=I, the leading coefficient is an explicit classical row-density integral independent of both clocks. This is stronger than an o(1) Planck patch upper bound. It is not the scalar exceptional contraction or full optical generator balance.

## 1. Actual separated terminal rows in counting HS normalization

Let A_N be the maintained actual local terminal synthesis on one normalized matrix HS space, with the fixed endpoint and physical chart cutoffs. The recovered separated endpoint proof gives a leading finite A0 of uniformly bounded operator norm, with ||A_N-A0||op=O(N^-1). In counting coordinates on both input and output (multiply physical-grid normalized L² coordinates by 1/N and matrix normalized HS by 1/sqrt N), its output row is a rank-one HS matrix B_x:

    (A0 X)(x)=Tr(B_x* X),   B_x=gamma(x) a_(u_x) b_(s_x)*,

where a,b are the one-dimensional vectors of length N, normalized by factors 1/sqrt N, with the exact separated stable/unstable leaf phases and principal one-leaf half-densities of the recovered theorem (complex conjugation or exchange of the two names according to the HS row orientation is immaterial here). All vector norms and gamma are uniformly bounded. More explicitly the principal counting row kernel carries the 1/N factor from the product of those two normalizations, the common phase exp(2pi i N Gamma(x)) and area density rho(x)^-1/2, plus the product endpoint and output cutoffs. Thus the row Frobenius mass is O(1); no missing power of N from the normalized raw endpoint formula.

For each family separately,

    |<a_u,a_(u')>| <= C_P (1+N|u-u'|)^-P
    |<b_s,b_(s')>| <= C_P (1+N|s-s'|)^-P                         (1)

for every fixed P (an arbitrary power-small finite-grid error may be added). In fact this is the one-dimensional version of the exact recovered endpoint TT* argument: phase derivative difference in the physical endpoint is the true p_s(u,Y)-p_s(u',Y), respectively p_u(s,Z)-p_u(s',Z), comparable below to the leaf-label difference and with higher endpoint derivatives O_j of that difference, from the maintained mixed analytic estimate. Poisson aliases are nonstationary in the fixed small endpoint chart. The usual integration by parts gives (1), with the trivial bound for N|difference|<=1. No high pure transverse derivative is needed.

Let D_x be any physical disk around x of radius C N^-1/2 in the output chart. It contains O(N) physical grid points. Moreover for a fixed leaf-label bin of length 1/N in either u or s, the number of grid points in D_x with that bin label is O(sqrt N). To verify this, use the fixed bi-Lipschitz physical product chart with Jacobian bounded above and below. Attach disjoint physical grid cells of size 1/N to these points; their chart-coordinate union lies in a rectangle of widths C/N and C/sqrt N, after harmless enlargement. Area comparison gives the asserted count.

By (1), the Gram row sums of either of the families indexed by y in D_x are O(sqrt N): group the sampled labels in 1/N bins and sum the decaying sequence, including the arbitrary power-small grid error. Hence for every fixed vector z in the physical one-particle space,

    sum_(y in D_x) |<z,a_(u_y)>|² <= C sqrt N ||z||²,
    sum_(y in D_x) |<z,b_(s_y)>|² <= C sqrt N ||z||².            (2)

The same holds if either complete family is transformed by an arbitrary bounded linear operator independent of y (possibly an actual long clock unitary). This is the crucial native one-leaf gain versus a trivial O(N) count of Planck neighbors.

## 2. Centered Gaussian four-row moment: only the product of variances leads

Fix any broad Gaussian covariance R/N with R positive, Tr R=N, ||R||op<=C (e.g. actual positive smooth physical P/a, or any of its translated centers, or R=I). Let x=R^1/2 g/sqrt N, g standard complex Gaussian. For the unnormalized scattering matrix X_m=U^m xx*,

    f_m(x_out)=(A0 X_m)(x_out)=N^-1 g* D_(m,x_out) g,
    D_(m,x)=R^1/2 B_x* U^m R^1/2.

Here x_out is a physical output row, not the Gaussian vector. Each D is rank one, with two bounded one-particle vectors of the preceding leaf families transformed by R^1/2 and U^-m as appropriate (U is unitary even at long clocks). The full row matrix family is Bessel uniformly in m because A0 is bounded and the transformations on HS matrices have bounded norm. In particular every ||D||HS<=C.

Write mu_(m,x)=Tr D_(m,x)/N, z_(m,x)=g*D_(m,x)g/N-mu_(m,x). The exact centered Gaussian fourth moment for arbitrary complex matrices D_i is the sum over derangements of their four occurrences, with product of traces around each permutation cycle, divided by N^4 in our normalization. This follows directly by expanding Gaussian Wick permutations and subtracting the first moments: inclusion-exclusion cancels precisely the permutations with a singleton cycle. There are exactly three pair-of-pairs permutations and six connected four-cycles.

Take D_1=D_(m,x), D_2=D_1*, D_3=D_(n,y), D_4=D_3*. In E|z_(m,x)|² |z_(n,y)|² the three pair terms are

    N^-4 [ ||D_1||HS² ||D_3||HS²
                 + |Tr(D_1 D_3)|² + |Tr(D_1 D_3*)|² ].           (3)

The latter two, summed even over ALL physical rows x,y, are O(N^-2): for each x, Bessel of the y row matrices bounds their sum by C||D_1||HS², and there are O(N²) rows. The result remains valid with any contact cutoff taking values in [0,1].

For each connected four-cycle trace, use the exact rank-one product formula. Circling the four matrices (two x-type, two y-type), there are at least two transitions between an x and a y one-particle factor. The product of all four inner products is bounded by C times the absolute values of two such cross inner products (all remaining norms bounded). For fixed x one cross factor is an overlap between a fixed x vector and one of the two transformed leaf families at y, as is the other. The operator transforms depend only on m or n and the fixed R, not on y. Cauchy and (2) give

    sum_(y in D_x) |one connected cycle trace| <= C sqrt N.

This holds for all six permutations and arbitrarily long signed m,n: no claim that U^(m-n) nearly preserves a leaf is used. Summing x gives O(N^(5/2)), so the six connected terms cost O(N^-3/2) after N^-4. This is the exact local Gaussian optical deletion at leading scale from the native separated terminal geometry. Merely bounding each cycle by a constant would cost order 1/N and miss it.

## 3. Mean terms, fixed-frame errors and true normalized port

Let chi_N(x,y) in [0,1] be any deterministic contact weight supported in y in D_x (e.g. chi(sqrt N(x-y)) for a compact physical kernel chi). Define the unnormalized expected product mass

    M0_(m,n)=E sum_(x,y) chi_N(x,y) |f_m(x)|² |f_n(y)|².

The centered term from (3) and the connected bound equals

    N^-4 sum_(x,y) chi_N(x,y) ||D_(m,x)||HS² ||D_(n,y)||HS²
                         + O(N^-3/2).                           (4)

The leading sum is O(1/N) from at most CN neighbors per row and bounded row norms. The complete mean vector satisfies sum_x |mu_(m,x)|²<=C/N, since it is A0 applied to U^m R/N, whose squared HS norm is Tr R²/N²<=C/N. Moreover E|z_(m,x)|²<=C/N² per row. Hence contact mass of either product mu_m tensor z_n or z_m tensor mu_n is at most O(N^-2): sum over one Planck patch of the centered variance is O(1/N), then sum the other mean's squared norm. The double mean mass likewise O(N^-2). Cauchy against the O(1/N) centered product mass shows that removing all these terms changes (4) by O(N^-3/2). Thus M0 has the same expansion (4).

Now take the true normalized broad Gaussian port v=x/||x||, S=||x||². Product mass is the unnormalized mass divided by S^4; no independence is assumed for general R. The elementary Gaussian norm mgf gives Prob(|S-1|>N^-1/4)<=C exp(-c N^1/2). On the good event, S^-4=1+O(N^-1/4); on the complement, normalized contact mass is deterministically O(1) by the frame norm, and unnormalized mass <=C S^4 with uniformly bounded eighth norm moment (Jensen using covariance eigenvalues summing to one). Hence the expectation of the normalized mass differs by O(N^-5/4)=o(N^-1), uniformly m,n,R. For R=I the exact radial independence of direction and norm gives the stronger relative factor 1/E S^4=1+O(N^-1), but it is not needed.

Finally replace A0 by the actual A_N. For normalized input matrices of HS norm one the tensor-product vector difference is O(N^-1) in norm, by the maintained uniform operator comparison. The contact projector or square-root contact weight is a contraction. By Cauchy against the proved leading O(N^-1) expected mass, the mass difference is O(N^-3/2). Therefore for the actual terminal frame and true **same normalized port** we obtain

    E sum_(x,y) chi_N(x,y) |(A_N U^m vv*)(x)|²
                           |(A_N U^n vv*)(y)|²
      = N^-4 sum_(x,y) chi_N(x,y) ||D_(m,x)||HS² ||D_(n,y)||HS²
                    + o(N^-1),                                  (5)

uniform over arbitrary signed clocks m,n, for the fixed chart/endpoint geometry and bounded broad covariances above. The row weights on the right are those of the actual leading separated terminal synthesis, not arbitrarily substituted classical symbols.

## 4. Explicit leading actual isotropic-port coefficient

Take the physically allowed constant AW symbol P=I, R=I, giving normalized Haar Gaussian port. Now ||D_(m,x)||HS²=||B_x||HS²=:nu_N(x) independent of m exactly. By the recovered half-density formula and uniform endpoint Riemann sums,

    nu_N(x) -> nu(x)=|chi_out(x)|² rho(x)^-1
               [int |chi_Y(Y)|² |partial_u p_s(u_x,Y)| dY]
               [int |chi_Z(Z)|² |partial_s p_u(s_x,Z)| dZ],

uniformly on the compact supported physical chart, zero extended outside. Orientation/conjugate naming is immaterial to this positive density. Coordinate area convention is the actual physical output grid, with its fixed normalization. Smooth compact cutoffs give continuity and nu bounded; nontrivial endpoint/output cutoffs give a positive nonzero integral.

For chi_N(x,y)=chi(sqrt(N)(x-y)) with any fixed continuous compact nonnegative physical kernel 0<=chi<=1, the exact physical grid spacing N^-1 gives

    N^-3 sum_(x,y) chi_N(x,y) nu_N(x) nu_N(y)
           -> (int_R² chi(z) dz) (int_T² nu(x)² dx).

Indeed write y=x+k/N, uniform continuity permits replacing nu_N(y) by nu(x) on the support, and N^-1 sum_k chi(k/sqrt N)->int chi; the remaining N^-2 physical x sum is its Riemann integral. Cutoffs are supported inside the valid chart so no chart boundary or torus lift ambiguity. Thus (5) yields the sharp actual local optical diagonal law

    N E same-port actual terminal relative Planck contact mass
        -> (int chi)(int nu²),                                  (6)

uniformly in ALL signed physical clocks. The coefficient is generally nonzero; naive zeroing of the entire local optical contact is incorrect even for Haar port. The truly connected rank-one Gaussian four-cycles are smaller by N^-1/2 relative to this leading contact. This is a concrete native use of the separated leaf terminal frame, not just abstract random-vector covariance.

For fixed non-isotropic physical broad P the equally rigorous (5) retains the two positive actual variance weights ||R^1/2 B_x*U^m R^1/2||² instead of presuming them independent of long dynamics. No unjustified Haar substitution is made.

## 5. Relation to optical stationarity and its open scalar sector

The true rank-one optical identity cancels matched adjacent inverse phase slots exactly (89801db8), and the all-order Hardy Ward deletes equal phase-scattering counts (73e8547d). The theorem here computes an actual **positive local complete contact** at its sharp natural scale and proves that its extra connected same-port Gaussian Wick four-cycles do not alter the leading coefficient. The use of complete bounded terminal rows is essential. It does not show that the full signed determinant-ratio response is a linear combination of just these local complete quadratic masses: independently projected scalar histories, unequal scattering counts, long chronological crossings and completeness complements still carry signed information. Nor can a leading positive contact be canceled merely by declaring the lifted physical phase real. An actual identification of the complementary negative optical drift with (6) inside the same original signed response would be a further new dynamical theorem. No native scalar cubic, optical stationarity, J2 or weak Sine2 follows from (5)-(6) alone.
