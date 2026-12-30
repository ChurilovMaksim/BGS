# Ungauged physical matrix resolvents below mean spacing under one real quenched perturbation

**Result.** Keep the literal fixed-coupling odd-dimensional U, the same time-independent real Gaussians X=sum xi_x E_x with E_x=|g_x><g_x|/N, and the true unitary V=exp(isX)U, s²=lambda/N. Let L=floor(c log N) on the established two-center logarithmic coherent corridor. For any mixed tensor representation of degree k>=1, U to U^(tensor p) tensor bar(U)^(tensor q) with p+q=k, or restriction to any fixed subspace invariant under the entire representation of U(N), write U0,V0 for the images of U,V. The *original* Hilbert space corresponds to k=1. Unfold all these spectra on the physical N-scale, not at the generally much finer reciprocal of the dimension of the tensor representation. Define
   R_M=(I-zM)^-1,   P_M=R_M+R_M^*−I=(1−|z|²)R_M^*R_M,
   z=exp(−a/N+i theta),  0<a<=1,  kappa=k² lambda/(a² L).
For every deterministic theta, a, k, allowed to depend on N, with kappa<=1, uniformly for large N,
```
 E[(R_V0−R_U0)^*(R_V0−R_U0)] <= C kappa R_U0^* R_U0,
 ||(E R_V0−R_U0)f|| <= C kappa ||R_U0 f|| for every f,                         (1)
 (1−C kappa)P_U0 <= E P_V0 <= (1+C kappa)P_U0 .                               (2)
```
Inequalities of self-adjoint matrices are in Loewner order. All comparisons are **in the same actual unperturbed basis**; the final V0 and marks in (1),(2) undergo no auxiliary change of basis or realization-dependent conjugation. In particular for every deterministic positive preparation A with finite positive Tr A P_U0, nonzero even for spectrally dark preparations,
   E |Tr A(P_V0−P_U0)| <= C (sqrt(kappa)+kappa) Tr A P_U0 .                    (3)
For fixed k,lambda one can take a tending to zero with a sqrt(log N) tending to infinity: this is a genuine relative comparison of physical matrix elements of local resolvents at widths **below one physical mean spacing**, with no bound on source or perturbed microscopic occupancy and without an excluded spectral origin. The error is uniform over choices made before the Gaussian realization; it is not E of a supremum over test directions, offsets or scales selected after seeing the perturbation. No limit of the original microscopic density, no deterministic rigidity, and no sine/Dyson selection is claimed.

**Dependencies.** Use the genuine uniform-in-x summability of |<g_x,U^j g_x>| up to L from the packet proof in SHA 9890da4f6352a40379df326386f23fc14b9162be919faa04a6bf831b836ea903 and its all-center consequence; use the signed static coboundary and Gabor variance-operator calculation in SHA 632b6cc610dc3e32dc02eed5a60b6ef375cbea855cd841e29c28beb4ce77c4be. The earlier variance/transport of traces by itself is insufficient here. We give all additional resolvent, moment and same-noise estimates.

## 1. Uniform same-frame susceptibility *before* dimension averaging

Put h=1−|z|, comparable with a/N. For all unitaries S, ||R_S||<=1/h, ||R_S f||>=||f||/2; R_S is normal. The identity defining P_S follows by multiplication by I−zS and its adjoint, using unitarity. For the one-body spectral measures nu_x of g_x the coherent prefix bound gives uniformly
    nu_x(I)<=C(|I|+1/L) for all radian arcs I.
Indeed convolution with the Fejer kernel of order L is bounded by the summed absolute prefix coefficients including zero, and this positive kernel is >=cL on a centered interval of radius c/L. Cover larger arcs. The same holds for the conjugate representation with the conjugated frame. The scalar Poisson kernel is bounded by C h/(h²+t²) in signed circular distance |t|<=pi. Decomposing into the central |t|<=h and dyadic shells, its integral against any such translated nu_x is <=C(1+1/(hL))<=C/(hL). The bound is uniform in the offset theta. Therefore
   sum_x E_x R_U^*R_U E_x <= C N/(a² L) I .                                  (4)
Indeed E_x R_U^*R_U E_x= <g_x,P_U g_x> E_x/[N(1−|z|²)] and sum E_x=I.

For a Hermitian matrix B use B0 for its degree-k generator, the sum of B acting on each direct tensor leg and minus its entrywise conjugate on each conjugate leg. Thus (exp(itB))0=exp(itB0) and ||B0||<=k||B||. Use subscript x0 similarly for the generators induced by E_x, A_x, Z_x below. Constants do not depend on the dimension of the sector. For arbitrary vectors,
   sum_x ||R_U0 E_x0 f||² <= C k² N/(a² L) ||f||².                           (5)
On the full tensor space split the sum over its k legs with squared-norm Cauchy. On each single leg, diagonalize the unitary on the spectator tensor legs: for each orthogonal spectator component the remaining resolvent is the one-body R of U or bar U with theta shifted by a phase. Apply (4) and sum. The entire sum of leg generators preserves each specified invariant subrepresentation (unitary group implies reducing); the full-space bound restricts there without requiring individual leg terms to preserve the sector.

## 2. One static conjugation and two-sided variance

Let T(B)=U B U*, A_x=L^-1 sum_{j=0}^{L-1} T^j E_x, Z_x=L^-1 sum_{j=0}^{L-2}(L−1−j) T^j E_x. Put Y=sum xi_x A_x and Z=sum xi_x Z_x; X−Y=(I−T)Z. We use ||Z||<=L||X|| and ||Y||<=||X|| for each realization. The core signed-crowding source proves sum_x A_x²<=C/(NL) I: each A_x is positive of norm <=C/(NL) by the true L-vector coherent orbit Gram bound, and sum A_x=I. Also sum_x Z_x²<=C L²/N I since Z_x>=0, ||Z_x||<=L/N and sum_x Z_x=(L−1)I/2. Squared-norm Cauchy over tensor legs and restriction then give
    sum_x A_x0²<=C k²/(NL) I,      sum_x Z_x0²<=C k² L²/N I.                  (6)
All covariance parameters here concern the **same coefficients** everywhere.

We will need E||X||^4<=3/N, E||X||^6<=15/N², E||X||²<=sqrt(3/N). For self-containment sum E_x²=I/N, E Tr X²=1, and for j>=2 Gaussian integration by parts on the finite trace polynomial bounds E Tr X^(2j) by (2j−1)N^-1 E Tr X^(2j−2): for each derivative insertion diagonalize X, and bound each eigenvalue product |t_u|^p |t_v|^(2j−2−p) by the convex combination of the respective (2j−2)-powers. Summing |(E_x)_{uv}|² on x and either index gives 1/N. This argument bounds the signed trace sum from above and yields the two stated constants. Operator powers are bounded by absolute trace moments.

Use the auxiliary representation-unitary G=exp(−is Z0) and W=G V0 G*=exp(−isZ0)exp(is X0) exp(is (T Z)0) U0, so its physical perturbation D=W−U0 satisfies
   D=isY0 U0+D2,      ||D2||<=C s² k² L² ||X||² .                              (7)
This is the unitary product’s second-derivative remainder, not a nonunitary Taylor bound. Set b=||E D|| and v²=max(||E D*D||,||E DD*||). Equations (6),(7), centering, and the moments above give
  b<=C s² k² L²/sqrt N,
  v²<=C [s² k²/(NL) + s⁴ k⁴ L⁴/N].
For the DD* side use Y0 U0 U0* Y0=Y0²; for D*D use U0*Y0²U0. Consequently
  b/h<=C kappa a L³/sqrt N,    v²/h²<=C[kappa+kappa² a² L⁶/N].               (8)

By the resolvent identities R_W−R_U0=z R_W D R_U0 and
  R_W−R_U0=z R_U0 D R_U0+z² R_U0 D R_W D R_U0,
for deterministic f,
  E|| (R_W−R_U0)f||² <=v²/h² ||R_U0 f||²,
  ||E(R_W−R_U0)f|| <=(b/h+v²/h²)||R_U0 f|| .
For the second bound ||E[D R_W D]||<=v²/h by testing between two deterministic unit vectors and Cauchy-Schwarz, with both variance directions; R_W need not be independent of D. Equations (8) make both coefficients O(kappa). These bounds currently hold in the auxiliary conjugated basis only.

## 3. Remove the gauge for the *actual* physical preparations

Below write R=R_U0 and use [S,T]=ST−TS. Exact conjugation gives
  R_V0−R = G*[(R_W−R)+(R_W−R)(G−I)+[R,G]].                                  (9)
We estimate the latter two terms in vector norm relative to ||Rf||, without assuming independent Gaussian factors in them.

For each x, [R,Z_x0]=z R[U0,Z_x0]R=z R(A_x0−E_x0)U0 R by the exact telescoping identity. Equations (5),(6), ||R||<=1/h and h comparable to a/N imply
  sum_x ||[R,Z_x0] f||² <= C k² N/(a² L)||Rf||².                             (10)
In detail, for E_x0 use (5); for A_x0 apply ||R||² sum_x A_x0². Thus we can control the Gaussian mean-square commutator directly. Write G−I=−isZ0+G2, ||G2||<=s² k² L²||X||²/2. Using ||Rf||>=||f||/2,
  E||[R,G]f||² <= C[kappa+kappa² a² L⁶/N]||Rf||²,
  ||E[R,G]f|| <= C kappa a L³/sqrt(N) ||Rf|| .                                (11)
Indeed the first-order commutator is centered and has second moment as in (10); the residual commutator is bounded by C ||G2||/h times ||Rf||. Also
  E||G−I||²<=C kappa a² L³/N^(3/2).                                         (12)

The critical mixed term retains the same static Gaussian both times. Since [R,Z_x0]=R Z_x0−Z_x0 R, (6),(10) give
  sum_x ||U0 R Z_x0 f||² <= C k² [N/(a²L)+L²/N] ||Rf||²
                          <= C k² N/(a²L)||Rf||².                              (13)
For any Hermitian A_i and any vectors B_i f with B_i deterministic matrices, real Gaussian Wick contraction proves
  E ||(sum_i xi_i A_i)(sum_j xi_j B_j)f||²
     <=3 ||sum_i A_i²|| sum_j ||B_j f||².                                    (14)
The identical-index-pairing sum is sum_{ij}||A_i B_j f||² with the stated bound. The interchanged pairing sum is bounded by the same quantity by Cauchy-Schwarz on the ordered pairs. The remaining pairing is ||sum_i A_i B_i f||², bounded by ||sum_i A_i A_i*|| sum_i ||B_i f||² using the row operator [A_1 ... A_M]. This explicitly accounts for all self-correlations rather than pretending the two factors independent.

Use R_W−R=z R_W D R. The leading part of D R(G−I) is s² Y0 U0 R Z0. Apply (14) with (6),(13) and ||R_W||<=1/h. Its expected squared contribution is <=C kappa² ||Rf||². For the remainder use
  ||D2 R(G−I) + is Y0 U0 R G2|| <= C s³ k³ L³ ||X||³ / h,
valid in every realization by (7), ||G−I||<=s k L||X||, and the Taylor bound for G2. Including the outside R_W and the sixth moment bounds the total squared residual relative to ||Rf||² by C k^6 lambda³ L^6/(Na^4)=C kappa³ a² L^9/N. We have proved
  E|| (R_W−R)(G−I) f||² <= C[kappa²+kappa³ a² L^9/N] ||Rf||² .               (15)
In particular its first absolute moment is O(kappa)||Rf|| uniformly for kappa<=1. This is the step that a raw worst-case operator-norm replacement would degrade at subspacing scales.

Apply (9) with (8),(11),(15) and pointwise unitarity of G*: the first assertion of (1) follows. For the signed mean in (9), the ungauged mixed term already costs O(kappa)||Rf|| in first absolute moment by (15). For the first and the commutator use the two bounds for E(R_W−R) and E[R,G]. Multiplying those random terms on the left by G* rather than I costs at most sqrt(E||G−I||²) times their existing RMS vector bounds, by ordinary Cauchy–Schwarz, without an independence assumption. Equations (8),(11),(12) make this o(kappa)||Rf|| uniformly in the stated range. This proves the second assertion of (1). Finally expand the quadratic form of (1−|z|²)R_V0^* R_V0 about R, using the signed-mean estimate for the linear terms and the square estimate for the remainder. This gives (2). For (3) first apply ordinary Cauchy to the absolute linear difference for a rank-one test vector, then sum a deterministic spectral decomposition of A. All claims apply also to complex z, negative phase offsets, correlated tensor legs and degenerate spectra.

**Examples and non-implications.** The unweighted trace of the true adjoint-sector Poisson operator gives the positive Poisson density of *all* two-point differences at each chosen microscopic gap; dividing by its own size, its annealed relative bias is O(lambda/(a² L)) without any C_N hypothesis. Taking exterior powers yields sums of distinct same-shore phases; symmetric and traceless invariant subspaces are allowed with their true multiplicities. An arbitrary condition of distinct labels across opposite tensor shores is not represented by merely deleting the diagonal of an arbitrary product, and is not claimed. A zero-gap positive full Abel crowding bound can therefore be transferred in *either* direction for this true smoothing, but a bound or universality theorem for the perturbed ensemble is not supplied. In particular a highly clustered comparison may be just as clustered before and after the noise: relative resolvent stability is not a new unconditional upper bound on the positive density, nor does it force the original signed tent to converge. The constants rely on native short-time coherent spreading and can fail for a general U such as the identity.
