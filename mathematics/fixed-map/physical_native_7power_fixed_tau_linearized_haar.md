# Nonperturbative fixed-strength behavior of the dominant *linearized* return

This is at literal fixed nonzero tau, but is a theorem for the
dominant first chronological average ONLY. It does not replace the
chronological product of physical kicks by that average.

Let T=3N/7 for N=7^n, let Q_dom be the dominant orbit average, and
`W_N=exp(i tau N T Q_dom)`. At any fixed nonzero integer k,
`29/49 - o(1) ≤ |tr_N W_N^k| ≤ 31/49 + o(1)`.
More precisely the phase law from its 18/49 exact rotated-cosine
grid sector tends to uniform on the circle; its separate 30/49
sector is identically one; the leftover has weight 1/49.
In particular the dominant linearized return is non-Haar even
when tau N^(3/2) is unbounded, in marked contrast to a small-coupling
Taylor inference. This is not a trace lower bound for U_N^(kT).

On each active sector grid the kth trace is a rotated-grid average
of e(f_L(j)) in the convention e(v)=exp(2 pi i v), where
`f_L(x)=c_L L^3 cos(2 pi x/L+theta)`,
`L=7^floor((n-1)/2)` and
`c_L=k tau (3/7) A N^(3/2)/(2 pi L^3)`.
The coefficient c_L takes two fixed nonzero values (by the parity
of n-1), since N^(3/2)/L³ equals 7^(3/2) or 7³, and
A²=3087/100. We prove that the grid average is O(L^(-1/32))
uniformly in theta, with a constant allowed to depend on k,tau.

For large L choose H=floor(L^1/4) and eta=L^(-1/32). Remove
arcs where |cos|<eta, and split the remaining arcs also at extrema
of cosine, so that f_L^(4) has fixed sign and is monotone on each
remaining interval. The removed positions cost O(eta L+1).
For a normalized exponential sum on one remaining interval I,
extend the summand by zero outside I. Three applications of
Cauchy-Schwarz to its average over H shifts give the usual
three-step differencing inequality
`|S_I/L|^8 <= C[1/H + H^-3 sum_(1≤h1,h2,h3≤H)
                           |S_(h1,h2,h3)/L|]`,
where S_(h1,h2,h3) has phase g=Δ_h1Δ_h2Δ_h3 f_L on the overlapping
interval. For clarity the one-step version follows by averaging
translates of the zero-extended sequence, squaring by Cauchy over
its support (length ≤L+H), and expanding the H² differences.
The zero shifts give O(1/H). Iteration with Jensen and uniform
support length ≤L gives the displayed inequality, with an absolute
constant depending only on the count of steps.

Throughout the overlapping interval, intermediate shifted arguments
remain in the same I. Thus
`g'(x)=∫_[0,h1]×[0,h2]×[0,h3] f_L^(4)(x+s1+s2+s3) ds`
has fixed sign, is monotone, and is bounded in absolute value
between c eta h1 h2 h3/L and C h1 h2 h3/L, for c,C>0 depending
only on the two coefficients. The upper is <1/2 for large L.
The elementary first derivative estimate then gives
`|S_(h1,h2,h3)|/L ≤ C/(eta h1 h2 h3)`.
One derivation is to write e(g(j)) as the consecutive difference
of e(g(j))/(e(g(j+1)-g(j))-1) in summation by parts: more precisely
`e(g(j))=(e(g(j+1))-e(g(j)))/(e(δ_j)-1)`,
δ_j=g(j+1)-g(j). The phase increments are monotone, of one sign
with magnitudes in [d,1/2], and the inverse denominator has endpoints
and total variation O(1/d) by its integral derivative. This gives
the stated first-derivative bound (an endpoint term of size one
may be added harmlessly). Summing reciprocals of h yields
`C[1/H + eta^-1 (1+log H)^3/H³]` in the eighth-power bound.
Therefore the normalized full sum is
`O(eta + H^-1/8)=O(L^-1/32)` uniformly in the initial rotation.

Apply this to every rotated active grid. The fixed-k trace
contribution of that block tends to zero; Weyl's Fourier criterion
gives Haar within the block. The identically-one block and the
leftover size give the claimed two-sided absolute trace estimates.
This proof does not rely on treating the root-grid values as random,
and is valid on the actual τN^(3/2) scale of the *linearized* return.
The missing bridge is signed comparison of the full ordered return
to this or another legitimate model at fixed tau. The exact
small-coupling variance control cannot be invoked for that bridge.
