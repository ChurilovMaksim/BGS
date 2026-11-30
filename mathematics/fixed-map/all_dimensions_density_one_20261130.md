# The density-one empty local law in all dimensions

Fix a hyperbolic integer toral map and use any compatible exact symmetric Weyl boundary phase (possibly varying with dimension), or the odd periodic convention. Assume uniformly bounded first weighted Fourier mass for the real kicks. Write \(L=\log\log N\), \(M=L\log L\), and
\[
 C_*=2\log 2+1-\sum_{p\text{ prime}}\frac{\log p}{(p-1)^2}
     =1.15932556\ldots .
\]
For each fixed \(C>C_*\), the [Pell density-one empty law](density_one_empty_spectrum_20261130.md) holds in this generality, on a relative-density-one set in each parity. If \(|\tau_N|\le N^{-3/2}\exp[(M-CL)/4]\), uniform-origin windows of unfolded width at most \((\log N)^B\), \(0\le B<C-C_*\), converge in total variation to the empty configuration. Counts still have exact mean equal to window width. For the level-centered process, the [crowding bound](return_level_crowding_20261130.md) guarantees at least \(\lfloor(\log N)^A\rfloor\) neighbors on each side within \((\log N)^{-B}\) with probability tending to one, when \(A>0\), \(B\ge0\), and \(A+B<(C-C_*)/2\). Neighbor indices count multiplicity. This is not an asymptotic for fixed nonzero coupling.

## Period and local congruence densities

For odd primes outside a fixed finite bad set, the order at \(p^a\) divides \(p^{a-1}(p-\chi(p))\), where \(\chi\) is the primitive even quadratic character of the real quadratic field of the map. The [general signed return theorem](all_dimensions_signed_weyl_20261130.md) supplies a fixed upper bound on the ratio of the signed return period \(r\) to the order modulo \(N\). At the prime two and the other bad primes, local order is bounded by a fixed constant times the local dimension, so
\[
 r/N\le C_S\,\frac{\operatorname{lcm}_{p\mid N,\ p\ \mathrm{good}}(p-\chi(p))}
                        {\prod_{p\mid N,\ p\ \mathrm{good}}p}.
\]
An empty product or lcm is one. The total effect of the exceptional primes above is a map-dependent multiplier independent of their exponents.

For every \(d\ge3\), the reduced residue classes with \(d\mid p-\chi(p)\) have proportion \(1/\varphi(d)\), computed on the unit group modulo the lcm of \(d\) and the conductor of \(\chi\). The map to the unit group modulo \(d\) is onto. If the character is nontrivial on its kernel, it is balanced in each of the two fibers of \(+1,-1\), and the two half-fibers give the stated proportion. If the restriction is trivial, the character factors modulo \(d\) and is even there. It is therefore \(+1\) on both fibers; only the \(+1\) fiber qualifies. For \(d=2\) every good prime qualifies, also giving \(1/\varphi(2)\). A joint divisor condition is the condition at its lcm. In particular distinct prime-power bases give the product of their densities, and the same-base case uses the larger power.

## Transfer of the arithmetic envelope and of the geometry

In the [occupied prime-power proof](density_one_empty_spectrum_20261130.md#the-arithmetic-envelope-for-the-return-period) the arithmetic inputs are precisely these single and joint reduced-class densities. The new conductor is fixed, so the moduli in the reciprocal-prime sums remain \(O_T((\log\log X)^2)\), in the same Siegel–Walfisz range. The fixed exceptional primes lie below the selected range once \(X\) is large. In either parity the divisibility probability for an odd product \(m\) is \(1/m+O(1/X)\) in the uniform sample up to \(X\). Thus the individual means, second moment for total eligible weight, and Bonferroni occupancy estimates carry over with exactly the same terms of order \(\log\log X\). The elementary upper bounds on \(\log K\) and \(\log\mathcal D\) have the same orders; ignoring the prime two in \(K\) or the prime count and retaining it in \(\mathcal D\) changes the needed bound by \(o(\log\log X)\) in probability, since its exponent has a geometric tail, also conditionally on even parity.

With \(R=r/N\), \(G=K2^{\omega_o}R\mathcal D\), the argument gives \(\log G\le-M+(C_*+o(1))L\) on relative-density-one sets with diagonal selection of slacks. This is an upper envelope, not a normal-order equality. The [linear and fourth-moment estimates](all_dimensions_signed_weyl_20261130.md) keep \(a=O(|\tau|N^{3/2}\sqrt R)\) and \(z=O(\tau^2N^3\sqrt G)\): in the fourth-moment term \(r\sqrt{N/r_0}=N\sqrt{R}\sqrt{r/r_0}\), with \(r_0\) the order modulo \(N\), and \(r/r_0\) is uniformly bounded. Constants depend only on the map and uniform Fourier mass bound. Substitution yields \(\delta^2=O((\log N)^{-C+C_*+\eta})\) for every fixed positive slack \(\eta\) on a relative-density-one set, and \(R\) is smaller than every fixed negative power of \(\log N\) there. The ordered folded-chord inequality gives the empty limit when \(w\delta^2\to0\) and \(wR\to0\). The exact capped-count estimate gives the level-centered conclusion when \(k\delta/w\to0\) and \(kR\to0\). Taking a countable diagonal selection handles all strict window exponents. The union of the two relative-density-one sets has natural density one.

The [finite congruence replay](../../computations/verification/quadratic_progression_density_replay.cjs) checks 434 single and 2,821 joint class counts for 31 real quadratic conductors. It does not sample an asymptotic sequence of spectra.

