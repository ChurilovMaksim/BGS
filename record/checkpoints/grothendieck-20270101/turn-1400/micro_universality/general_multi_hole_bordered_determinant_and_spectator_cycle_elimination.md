# Exact bordered determinant spectator-cycle elimination for the complete multi-hole ratio hierarchy

**Finite algebraic theorem and partial limiting direction.** In the signed Cauchy–Vandermonde character expansion used by the complete fixed-phase Jacobi dual, the coefficient of each actual neutral character has a simple bordered determinant. Its determinant permutation graph decomposes exactly into detached probe cycles and paths from occupied exterior frequencies to sea holes. The detached cycles can be eliminated recursively with universal smaller determinants, without incorrect independent common external label sums or exponential counting losses. On a compact center-frequency set all remaining path frequencies lie in a fixed compact scaled frequency interval. These are exact finite algebraic facts, aimed at the full multi-hole Lévy generator (source a061cf02…). They do NOT yet prove a full generator uniqueness/core theorem, distributional inversion in contrast frequencies, actual native weighted sign cancellation, or BGS.

## 1. Bordered determinant coefficient, with signs independent of the number of spectator probes

Use N-dimensional centered sea S={−h,…,h}, h=(N−1)/2 for odd N; subtracting the common half-integer shift handles even N. Take p numerator/denominator probes u_i,v_j in the exact nested strict radial domain of the Cauchy–Vandermonde expansion. After subtracting the finite sea powers from each denominator Laurent expansion (ordinary determinant column operations), its coefficients have only the appropriate exterior shore Υ_j (negative shore for upper v_j, positive for lower v_j), with a fixed sign s_j=±1 per denominator column. Write with the same centered Fourier convention

    K_(ij) = Σ_(e∈Υ_j) s_j exp(2π i e(u_i−v_j)/N).

Its normalized version k_(ij)=K_(ij)/N is uniformly bounded in N on a fixed separated nested strip, together with every fixed probe derivative. Indeed all exponentials have magnitude exp(−c|e|/N) for a positive fixed strip-gap c; normalized geometric moments of |e|/N of every fixed degree are bounded. The kernel converges locally uniformly with derivatives to its half-line integral under scaling. No assumption about U enters K.

For each strict neutral frequency set A, write H=S\A, E=A\S with |H|=|E|=r≤p. Define the pure probe matrices

    X_(i,h)=exp(2π i h u_i/N), h∈H,
    Y_(e,j)=1_(e∈Υ_j) s_j exp(−2π i e v_j/N), e∈E.

The coefficient of χ_A in the centered mixed Vandermonde times signed ratio determinant is, up to a global scalar per probe normalization and a sign ε_A depending only on A,S,

    D_(A,p)=det [[K,X],[Y,0]].                                (1)

For a direct proof, expand the particle rows' evaluation functions in their Fourier powers and extract the top N-row alternant at the increasing set A. Equivalently replace those top rows by the coefficient rows indexed by A: the original sea columns then have Kronecker entries 1_(a=s) for a∈A,s∈S, and each denominator column has top entries given by its exterior Laurent coefficients; bottom p rows remain the actual numerator evaluations. Each of the common sea rows a∈A∩S has just one nonzero entry in its sea column (no exterior series includes it). Expand along all these rows. The expansion sign depends only on positions of the common rows in the increasing A list and of their columns in S, not on p because these are the initial N rows and columns. Remaining rows are the r exterior top rows E followed by the p numerator rows; remaining columns are the r hole sea columns H followed by the p denominator columns. Their block matrix is [[0,Y],[X,K]]. Reorder the two row blocks (sign (−1)^(rp)) and the two column blocks (same sign): signs cancel, giving exactly (1) with ε_A independent of p. This proof includes the duplicate-frequency cancellation automatically by multilinearity of the determinant; K is allowed to sum independent exterior frequencies because repeated Laurent columns cancel in the full bordered determinant. No false product of distinct-frequency sums is introduced.

The usual microscopic Vandermonde prefactor has one N^−1 factor per denominator column (π/N up to fixed powers/sign convention); absorb it by defining

    d_(A,p)=det [[K/N,X],[Y/N,0]].                            (2)

Fixed scalar phase/powers per probe from the Cauchy–Vandermonde identity can be factored out uniformly; alternatively define the centered signed H_p directly as N^−p times the ratio of this exact Cauchy–Vandermonde determinant to the old sea alternant. Then coefficient is exactly ε_A d_(A,p); this harmless nonzero per-probe normalization has no effect on a central zero-residual identity. It makes the subset recursion below exact between different p. Top hole/exterior indices are always sorted consistently.

## 2. Determinant graph and exact recursive elimination of cycles

In the permutation expansion of the bordered determinant, identify each of the top p rows u_i and left p columns v_i by the same probe index i. A nonzero entry gives one of: K-edge from row probe i to column probe j, X-edge from row probe i to a sea-hole column, or Y-edge from occupied-exterior row to column probe j. Each probe index has exactly one incoming and one outgoing edge. The r occupied exterior rows have only outgoing edges, the r sea-hole columns only incoming edges. Hence the graph consists of disjoint pure probe-index cycles and r paths from the exterior source vertices to hole sinks (a path must pass at least one probe index because bottom-right block zero). A global permutation can have multiple paths joined through identifications of auxiliary row/column index labels, but pure probe cycles are genuine detached cycles of that permutation; their permutation signs multiply independently of the rest. The set I of probe indices in pure cycles is uniquely determined.

Define d_(A,J)^path as the same bordered determinant PERMUTATION sum on probe subset J with NO pure probe cycle allowed (ordered subset retains the original order; zero if |J|<r). For r=0 it is zero on nonempty J and one on the empty set. All pure cycles on I together contribute exactly det(k_(ij))_(i,j∈I): this is their ordinary determinant permutation expansion, since the only edges on a pure cycle are K-entries. The product with the remaining path-only permutation signs is exact because detached permutations on disjoint index sets have multiplicative sign; regrouping ordered subsets by simultaneous row and column permutations introduces no net sign. Summing over the unique pure-cycle subset gives the finite identity

    d_(A,p)=Σ_(I⊂[p]) det(k_(I,I)) · d_(A,[p]\I)^path.       (3)

Here empty determinant equals1. No disconnection approximation, distinct exterior order restriction or semiclassical inference has been made. This is a true decomposition of the bordered determinant, not of independent old random phases.

Let H_(N,p)=Σ_A ε_A χ_A(U_N) d_(A,p) for the actual complete common-origin signed expansion, with neutrality enforced by the same root. Let P_(N,p) denote the analogous path-only sum. Universal scalar k depends only on probes and N, so (3) gives triangular recursion

    P_(N,p)=H_(N,p)−Σ_(I nonempty) det(k_(I,I)) P_(N,[p]\I).

Any central generator or phase multiplier acts ONLY on χ_A, hence the identical recursion holds for J_N P_(N,p), or for H-weighted differences between actual old law and CUE reference, with the same lower-order operator. Thus if J_N H_(N,q) tends to zero as distributions on separated near-diagonal probe domains at all fixed q≤p, and if all these lower signed tests are admitted, induction makes J_N P_(N,p) tend to zero THERE as well: multiply the lower-order vanishing distributions by the smooth universal kernels (uniform local derivatives from §1) and use the exact finite recursion. This algebraic cancellation is independent of root spectral evaluations and is not a positivity claim. Lower orders with unequal numbers of upper/lower probes would need to be reached by analytic signed extension or padding by trivial factors, rather than silently assuming the physical positive product domain covers them. Such analytic-limit hypotheses are separate.

## 3. Compact scaled path frequencies on bounded center-frequency regions

Write u_j=t_j+i y_j^u+δ_j', v_j=t_j+i y_j^v, with t_j real center variables and δ_j' small contrast displacements. In each term of a path-only expansion, each incoming edge at column probe j carries an external frequency e_j (whether from K or from an exterior source Y), and each outgoing edge at row probe j carries b_j, an external K-frequency or a deleted hole frequency at the path sink. The same K-edge between row and column carries the SAME external frequency in its two factors. The exponent in the center variable t_j is therefore 2π i k_j t_j with k_j=(b_j−e_j)/N. Along any path, the frequencies of successive edges differ by k_j N at each visited probe index, and the final outgoing frequency is a hole with |h|≤(N−1)/2. Consequently on any compact center-frequency region |k_j|≤B,

    |b_j|/N, |e_j|/N ≤ 1/2+pB

for every probe edge and all occupied-exterior source endpoints in that path-only term. This is an exact deterministic support bound on each finite Fourier series after cutting center frequencies to a compact region. The detached cycles removed in (3) were the only components not anchored to a bounded sea hole, and would indeed allow arbitrarily large common exterior frequencies at fixed center differences.

The support statement has a precise LIMITATION: compact frequency support at finite N plus local convergence of analytic contrast functions is not by itself enough to extract a bounded-order compactly supported contrast-frequency distribution uniformly in N. Coefficient cancellations can hide unbounded distribution orders (finite differences approximating high derivatives at fixed frequency are an elementary adverse to that inference). One must have suitable uniform full contrast growth/Paley-Wiener bounds or other positive coefficient control before using distributional multiplier inversion. Also the exact scaled multi-hole Lévy rate vanishes at edge-depth zero configurations even within the compact path sector; those possible signed boundary modes require separate treatment. The present recursion solves the spectator graph issue only, not these analytical issues. In particular it is invalid to claim full J-stationarity uniqueness solely from the path-support bound and pointwise compact-probe convergence.

## Actual frontier

The complete signed native multi-hole generator residual can now be organized at fixed order via a pole-free scalar spectral rate (a061cf02…) and exact universal spectator determinants (3), leaving anchored paths. The actual character coefficients χ_A(U_N) in those paths remain signed physical quantities at microscopic/heisenberg frequencies. The known positive torsion and orbit-diagonal compensation do not evaluate them, and no boundary-mode deletion follows from this finite algebra alone. This is a rigorously delimited structural theorem with a possible use in a generator-core proof, not either a core theorem or actual BGS solution.
