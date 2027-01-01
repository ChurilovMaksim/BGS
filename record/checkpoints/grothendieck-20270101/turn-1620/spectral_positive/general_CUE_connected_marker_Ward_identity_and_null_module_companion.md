# Exact CUE connected marker Ward identity: all-order companion of the negative four-frequency null-module benchmark

**Result.** In Haar CUE, the exact neutral two-shore determinant ratio differs from the universal matched rational factor only by numerator degrees ≥N on **both** shores. Its connected logarithm has the same property. Consequently at any marker coefficient x^p T^a S^b in the stable null-module range (0<a,b<N, p−a,p−b>N, a+b>p−N, p<2N), the negative fourth trace cumulant contribution is canceled **coefficientwise exactly** by the complete sum of connected cumulant orders ≥5. Integrating gives the exact opposite of the nonzero CUE bare null module benchmark of a3a64950. This is a genuine all-order signed companion identity for the ideal Haar reference, not a phase-selected compensation, but it does not assert that the original fixed unitary satisfies the Haar identity. It identifies what actual connected ratio hierarchy must control instead of annihilating the stable null core independently.

## 1. Exact finite neutral ratio by hook Schur orthogonality

Let V∈U(N) Haar. For holomorphic z,w near zero and formal numerator variables T,S, define

    Z_N(x,T,S) = E [ det(I−z T V)/det(I−z V)
                       · det(I−w S V*)/det(I−w V*) ], x=zw.

Haar scalar rotation makes only balanced z,w clock degrees survive; thus a power series in x with numerator polynomial in each original ratio coefficient. This is the standard symmetric-function hook expansion and Haar character orthogonality. Explicitly multiply complete symmetric and elementary generating series: det(I−zTV)/det(I−zV)=Σ_{m≥0} z^m Σ_{k=0}^m (−T)^k e_k(V)h_(m−k)(V), with e_k=0 for k>N. The Pieri rule combines adjacent terms into hooks s_(m−r,1^r)(V); for m≥1 their exact coefficient is (1−T)(−T)^r and 0≤r≤min(m−1,N−1) (hooks of length>N vanish). Endpoints e_m or h_m give the same coefficient by the adjacent term identity. Haar Schur characters indexed by partitions length≤N are orthonormal, including across m by central rotation, giving

    Z_N = 1+(1−T)(1−S) Σ_(m≥1) x^m Σ_(r=0)^(min(m,N)−1)(TS)^r
        = 1+(1−T)(1−S) x[1−(xTS)^N]/[(1−x)(1−xTS)].           (1)

Classical attribution: Pieri and unitary character orthogonality are standard representation/symmetric-function identities; a closely related exact unitary determinant ratio treatment is Conrey, Farmer & Zirnbauer, *Autocorrelation of Ratios of L-Functions*, Communications in Number Theory and Physics 2 (2008), 593–636, arXiv:0711.0718; the short derivation here fixes the exact neutral x,T,S conventions. We claim no novelty for (1) as a Haar ratio identity. Let R_match=(1−xT)(1−xS)/[(1−x)(1−xTS)] =1+(1−T)(1−S)x/[(1−x)(1−xTS)]. Then

    Z_N/R_match = 1 − (1−T)(1−S) x^(N+1)(TS)^N /[(1−xT)(1−xS)]. (2)

Formal denominators here have nonnegative numerator exponents. Taking the formal logarithm in x (constant1) shows log Z_N−log R_match is supported only at T^A S^B with A,B≥N, clock ≥N+1; every power of the displayed correction has the same support or larger. Thus for **all** p and a,b such that 0<a,b<N and a,b<p,

    [x^p T^a S^b] log Z_N = [x^p T^a S^b] log R_match =0,       (3)

since log R_match=Σ_{d≥1} x^d(1−T^d)(1−S^d)/d and its only nonzero joint positive marker exponent at clock p is a=b=p. This is exact coefficientwise in the connected logarithm, not merely a triangular projection or weighted averaging.

## 2. Connected cumulant expansion and opposite of the null fourth module

The exponential log ratio before Haar expectation is

    Y = Σ_{d≥1} z^d (1−T^d) P_d/d
          + Σ_{e≥1} w^e (1−S^e) P_−e/e,

P_d=Tr V^d. Hence log Z_N=Σ_(k≥1) κ_k(Y,…,Y)/k!. Rotation makes each nonzero connected joint cumulant neutral in total signed frequencies, and at balanced total positive/negative p there are precisely finitely many positive integer compositions on the two shores. The marker exponents select subset sums separately on each shore, with inherent signs (−1)^(selected factors). For coefficient a,b strictly between 0 and p, each shore must have at least two trace factors: a single factor at frequency p has marker exponents only 0,p. Consequently orders k≤3 contribute exactly zero to [x^p T^a S^b] log Z_N.

At k=4 necessarily two positive, two negative traces. In our interval p∈[1.73N,1.75N], a,b∈[.42N,.45N], neither a nor b equals p/2. To select a on positive shore its frequency pair must be (a,p−a) in either order; likewise (b,p−b) negative. Each marker product contributes −1 to the chosen single proper subset, total sign +1, and the 2!×2! permutations cancel the coefficient 1/(2!2!) from cumulant multinomial expansion. Hence the exact fourth-order connected coefficient is

    κ_4(P_a,P_(p−a),P_−b,P_−(p−b))/[a(p−a)b(p−b)]
      = −(a+b+N−p)/[a(p−a)b(p−b)],                            (4)

using the finite cumulant formula proved directly in a3a64950 (classical general ordered-partition CUE trace cumulant formula, Soshnikov Entropy 25 (2023), Lemma1 Eq26). Here a+b+N−p>0 uniformly. The covariance pairings at a=b belong to disconnected product expectations, not this log, hence their exact collision subtraction in a3a64950 matches the connected fourth coefficient. By (3), the complete connected cumulant sum of total orders 5≤k≤2p on this same marker coefficient is precisely

    Σ_(k≥5) [x^p T^a S^b] κ_k(Y,…,Y)/k!
           = +(a+b+N−p)/[a(p−a)b(p−b)].                       (5)

This is the actual **CUE all-order companion identity**, at the same clock and marker exponents, not an expectation that all null-core sectors vanish. It need not assign compensation to one particular higher cumulant order or one geometric tag class; the connected sectors as a complete sum are forced by unitary hook orthogonality. Multiplying (4),(5) by ab w(p/N)/N² and summing the fixed macro domain gives exact opposite nonzero finite terms of the null benchmark (3) in a3a64950, with limiting integrals opposite sign. Thus the relevant CUE cancellation is intrinsically across connected orders in this determinant-marker algebra; annihilating the four-frequency sector independently would erase a genuine nonzero component of the benchmark.

## 3. Native distinction and concrete missing global bound

For an arbitrary deterministic U_N, average its determinant ratio over a single uniform scalar origin; neutral clock coefficients are then well-defined, and joint cumulants of the scalar-rotated traces produce the same formal connected expansion in terms of actual deterministic p_d=Tr U_N^d. But Haar Schur orthogonality no longer holds. In fact at the above four frequencies for a≠b the scalar-origin connected fourth cumulant is just p_a p_(p−a) conjugate(p_b p_(p−b)) (no equal-frequency pair partition), while at a=b it is zero because the two deterministic trace magnitudes' product is exactly their covariance product. This differs from finite Haar even if weak local Sine₂ were true, because the two probability spaces and global unbounded trace observables differ. Ordinary polynomial numerator degree≤N and exact self-inversive symmetry do not by themselves imply the Haar coefficient vanishing (3) for the deterministic neutral logarithm.

Thus an actual connected replacement of (3) or integrated companion sum on these marker clocks would be a genuine signed hierarchy result for the fixed operator, tied to the exact positive/one-ratio determinant representation. It cannot be obtained by independent spectator annihilation of the stable null module (56dd5caf, a3a64950): that bare module has exact projection channel v0=0 and is invariant. Nor does the CUE identity evaluate any actual S_d phase convolution. This result gives a precise reference finite cancellation mechanism and exposes the order≥5 companion needed in the ideal reference algebra, not a native full BGS result or a necessity from weak Sine₂. The original complete unmatched primitive hierarchy is not identified termwise with the connected cumulant decomposition, and an actual bridge/estimate at these global proportional clocks remains open.
