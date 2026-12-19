# Two exact obstructions to scalar compression of overlapping tested seams

Registered scope: **BGS-TRACE-890**.

## Literal conjugate-rail defect

At equal physical angles take the native unitary Φ on d ports, V=Ad Φ on the paired coordinate space, P its ordinary diagonal projection, Q=I−P, M=PVP=|Φ|² on the diagonal, and T=PVQ. The normalized uniform vector e on P satisfies T*e=0. But unitarity gives exactly
`TT*=I_P−MM*,   T*T=I_Q−(QVQ)*(QVQ)`.
Thus shared-seam glue does not multiply two isolated scalar Ward gains. Whenever the known ordinary rail gap ||M−|e〉〈e|||≤κ<1 is available, all d−1 nonconstant singular values of T are at least √(1−κ²). The exact trace of T*T is d−||M||_F²; the flat native one-flight bound makes ||M||_F²=O(1). In the actual q=2 overlap word, an equal seam x and the distinct paired x-fields a,b give at a strict direct/swapped contact the positive local factor |Φ_xa|²|Φ_xb|². Summing x gives an entry of the diagonal of T*T on the off-diagonal shore. The full tested q=2 result also has opposite signed channel terms, so this is not a counterexample to its cancellation or to BGS.

An actual ordinary rail of length L restores ||T* M^L T||≤κ^L up to the trivial norms, by eliminating the uniform direction before using the gap. If D_j=Q_j VQ_(j−1) and T_j=(1−Q_j)VQ_(j−1) use arbitrary chronological projections, unitarity also gives D_j*D_j+T_j*T_j=I on Q_(j−1). After transport the complete complementary exit defects telescope. However the two hard match counts extract coefficients from channel-labeled words; distinct exits P0 only, Pℓ only, and both are not the full unlabeled complementary sum at that coefficient. Chronological seam states must therefore maintain their cross-channel joins or exhibit a genuinely count-preserving cancellation.

## Exact cutoff indicator contains an exponentially large identity

Take k=3n with n divisible by 6, lag ℓ=n, and view the physical time word as three rows of n columns. In n/2 active columns prescribe top=(a,R_i,b), bottom=(L_i,b,b), for fixed distinct sentinels a,b,c and L_i,R_i taking arbitrary labels in an alphabet of d−3 other values. The unshifted match count of each column is 1, and its shifted match count (using the next row cyclically) is 1+1_(L_i=R_i). In n/3 fixed pure-unshifted columns use distinct top labels and bottom equal top. In n/6 fixed pure-shifted columns use bottom equal the cyclic next-row top instead. Thus the literal counts are S=3n/2 and C=n+Σ_i 1_(L_i=R_i). Both are ≥k/2 exactly when L_i=R_i in every active column.

Across the chronological cut after row 0, the L inputs lie on one side and the R inputs on the other. The exact two-cutoff indicator on this submatrix is the identity indexed by the alphabet words of length n/2, of rank (d−3)^(k/6). Its low-rank relative Frobenius approximation also requires a large fraction of that rank. This is a lower bound for exact-indicator representation across that cut, not a rank bound for other cuts, not an absolute weight lower bound for the complete signed sum, and not a lower bound for algorithms that keep shifted rows together. In particular a finite-dimensional geometric Green rank statement does not compress either this hard quota register or the oscillatory defect block above.
