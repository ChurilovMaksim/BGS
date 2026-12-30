# Dense, all-dates native contact transform and static holomorphic Gabor perturbation

**Companion input.** Use the exact native Gabor conventions, matrices P_t and positive profiles r_t,k_t, and the proved estimates (3)–(6) of 'native_asynchronous_any_contact_erasure.md', SHA-256 9890da4f6352a40379df326386f23fc14b9162be919faa04a6bf831b836ea903. In particular P_t is an N²-by-N² doubly stochastic matrix of powers of the actual unitary, not a surrogate replacing those powers by P_1^t. We now pass from bounded temporal degree to **unrestricted dense temporal graphs** with bounded row and column sums of weights, and to a representation of the full unmarked Heisenberg pair statistic by a single static spatial Gaussian perturbation. No nonnormal deformed matrix is claimed unitary.

## 1. Dense contact interpolation

For each m,N on the same band choose arbitrary temporal weights w_ij (complex allowed) on the full m-by-m positive/negative date square, with
    max_i sum_j |w_ij| <= D,      max_j sum_i |w_ij| <=D.
For each temporal edge choose a spatial factor b_ij(x_i,y_j), |b_ij|<=1, row and column absolute sums at most d, d>=1. Let H be a nonempty simple bipartite edge set, D_m(H) the two-shore contraction with those spatial factors, as previously. Write x=B dD. For D,d>=1, x<=(1-epsilon) log log N with fixed epsilon>0, uniformly
    N^-2 sum_{aN<=m<=BN} sum_{H nonempty} |D_m(H)| product_{e in H}|w_e| = o(1).          (A)
If D<1 one can reduce to the fixed/growing theorem whenever the same budget with max(D,1) holds; in the principal uniform Gaussian application d=1. Hence inserting the complete product over **all date pairs** of (1+w_ij b_ij) changes the full native form factor by o(1) in the band L1 sense. A product may also include arbitrary temporal zeros.

**Proof.** The weighted count of h-edge matchings with a given set of h distinct positive dates, weighted by product |w_e|, is bounded by D^h by dropping the distinct-negative-date constraint. The same holds for a fixed negative set. The weighted Cauchy-Schwarz argument of the core source now gives the identical absolute bound C N x exp(x)/L for h>=2 and <=m Dd k_m for h=1. The H with overlaps must be summed with their weights, not discarded on the assumption that a randomly sampled full temporal graph has low maximum degree.

Put u_e=|w_e|. For a fixed connected nonempty temporal edge set on s vertices, attach activity (d/N)^(s/2) product u_e. The aggregate for s=2 is at most (d/N)mD<=x. For s>=3 bound its full aggregate using spanning trees. On any set S of s vertices, the sum over connected subgraphs of product u_e is at most the sum over spanning trees T on S of (product_{e in T}u_e) product_{e in E(S) outside T}(1+u_e), since every connected graph contains a tree. The latter product is at most exp(Ds/2) by the weighted row and column sums on all 2m temporal vertices. Sum over distinct ordered s-tuples of vertices and divide by s!. To upper bound the tree contribution for each abstract labelled tree and an assigned root, forget injectivity and allow arbitrary repeated choices of temporal vertices when summing its descendants. Defining absent and same-shore edge weights as zero, the sum of weights from a given vertex to the opposite shore is at most D. Iterated leaf summation/parent choice therefore bounds this by 2m D^(s-1). The number of rooted-at-vertex-1 trees on [s] is at most s^(s-1), since every vertex other than 1 records its parent in [s]; no Cayley enumeration is required. Since s!>=(s/e)^s, for D>=1 the aggregate over s>=3 is at most
    A_large <= 2m sum_{s>=3} [e^(1+D/2) D sqrt(d/N)]^s.
Here D,d=O_B(log log N), so A_large=N^(-1/2+o(1)). The temporal overlap estimate (6) in the core source gives their total <=N exp(x)(exp(A_large)-1); this is o(N) per m. Combined with (3) for k_m and the matching bound proves (A). All estimates were on each fixed full signed constrained sum, not on absolute path variation.

## 2. Positive all-order occupation tensor budget in the full native pair

Let n(x) in N^(N²) have components n_v(x)=#{i:x_i=v} for a cyclic Gabor word in the exact physical trace. The integer
    C(x,y)=<n(x),n(y)>=sum_{i,j} 1{x_i=y_j}
counts all matching label pairs across the two entire words, with multiplicity and without choosing any temporal synchronization. For lambda_N>=0 put
    Z_m(lambda)=sum_{x,y} A(x) conjugate(A(y)) exp(lambda C(x,y)/N).
This is not hard deletion of all contacts. It is the exponential tilt of the full intersection occupation of both extensive words, simultaneously over all m² date pairs. It factors exactly as the product over all date pairs of (1+(exp(lambda/N)-1) 1{x_i=y_j}). In (A), d=1, D<=B N (exp(lambda/N)-1), x<=B² N(exp(lambda/N)-1). In particular all fixed lambda qualify, and also B² lambda_N<=(1-2epsilon) log log N for fixed 0<epsilon<1/2 eventually. Accordingly the sum of |Z_m(lambda)-|p_m|²|, divided by N², tends to zero. More strongly this difference is nonnegative, with
    Z_m(lambda)-|p_m|² = sum_{j>=1} (lambda/N)^j/j! * ||sum_x A(x) n(x)^(tensor j)||² .      (B)
Expansion of the real exponential proves the formula by the Euclidean tensor inner product. At each N,m the sums over words are finite and the exponential Taylor series converges absolutely for each pair, justifying the interchange. This is a true positive all-orders response of the unmeasured complete pair. Marking one endpoint or one aligned date would not produce (B). For frozen nonnegative lambda the normalized sum of all these nonnegative terms goes to zero, without any native unmarked energy cap. The same comparison works for bounded complex tilts (but positivity is for lambda>=0).

## 3. One quenched complex perturbation, exact variance and equivalence in mean

Draw iid circular complex Gaussian z_v (E z_v=0, E z_v²=0, E|z_v|²=1) and use the **same realization for every date and clock**. Define on the physical N-dimensional Hilbert space
   U_tilde = [sum_v exp(sqrt(lambda/N) z_v) E_v] U .
The matrix is generally neither normal nor unitary. Do not equate its eigenvalues with the closed spectrum or claim a sine law for them. The coefficient of the word x in its mth trace is exactly A(x) exp(sqrt(lambda/N) sum_v n_v(x) z_v). For circular Gaussians, E exp(Az+B conjugate(z))=exp(AB) for real nonnegative A,B here (and the same entire identity for complex A,B); this follows by integrating the independent real and imaginary normal components of variance 1/2. All finite-word exponential moments exist. Therefore for every individual m>=1, exactly
   E Tr(U_tilde^m)=p_m,
   E |Tr(U_tilde^m)|²=Z_m(lambda),
   E |Tr(U_tilde^m)-p_m|²=Z_m(lambda)-|p_m|² .
There is no self-shore covariance correction; it is the circular, holomorphic choice that makes the first equality exact. For real phases this assertion need not be true. Applying (A) or (B) gives the actual whole-band comparison
    N^-2 sum_{aN<=m<=BN} E |Tr(U_tilde^m)-Tr(U^m)|² ->0,
    E[ N^-2 sum_m w_m |Tr(U_tilde^m)|² ] - N^-2 sum_m w_m |Tr(U^m)|² ->0                 (C)
for any uniformly bounded deterministic weights supported on the band. In particular the actual deterministic target 8/3 holds **if and only if** the stated annealed second-moment limit holds for this single quenched-holomorphic Gabor deformation. No averaging of the original deterministic U is inserted in its definition and no evaluation of the new annealed statistic is asserted. For nonnegative weights the mean difference is nonnegative; without a base energy bound an o(1) bound on the expected absolute difference of the two random quadratic observables does NOT follow from (C). If base energy is bounded, Cauchy-Schwarz in the weighted l² clock space gives that stronger L1 coupling, and the error-in-energy-norm first line itself always implies probability convergence to zero in that norm.

**Scope checks.** This uses the genuine native logarithmic-time two-center spreading in the core source to control k_t and r_t on entire growing time bands. If U=I, one already has k_m=1; the j=1 term of (B) is exactly (lambda/N) m² k_m, of order N at a linear clock, giving a nonvanishing normalized-band correction. Thus (C) does not follow from a mere analytic Gaussian mean-value identity or exact frame tightness. A large absolute all-to-all hard union without the 1/N edge tilt is not claimed. A real Gaussian or exactly unitary static perturbation has additional self-interactions and requires a different proof. The actual signed J₂ and microscopic BGS law remain open.

