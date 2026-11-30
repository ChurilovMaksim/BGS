# The local and nearest-neighbor limits on every odd prime tower

Fix any odd prime \(p\), let \(N=p^a\to\infty\), and keep the [canonical cat and kick](fixed_map_path_model.md). If
\[
 |\tau_N|N^{3/2}(1+\log N)^{1/4}\longrightarrow0 ,
\]
then the original uniform-origin unfolded spectrum converges to a marked \(p\)-adic lattice and its level-centered gap law has an explicit finite support. The prime is fixed in the limit, and the theorem is not a fixed nonzero coupling statement.

Set \(r_1=\operatorname{ord}_pS\), let \(\kappa=v_p((3+2\sqrt2)^{r_1}-1)\) be the minimum of the two quadratic-coordinate valuations, and put \(h=p^\kappa/r_1\). Let \(A\) be Haar-uniform in \(\mathbb Z_p\) and \(Y\) uniform on \([0,1)\), independent. The stationary limit is \(\sum_{j\in\mathbb Z}m(A+j)\delta_{h(j+Y)}\) with the following weights and limiting forward gap laws. The case \(A+j=0\) has probability zero.

| Modulo \(p\) | Multiplicity mark \(m(z)\) | Nearest-neighbor gap law at a uniformly selected eigenlevel |
| --- | --- | --- |
| \(2\) splits | \(c(1+v_p(z))\), \(c=(p-1)p^{\kappa-1}/r_1\) | \((1-1/h)\delta_0+(1/h)\delta_h\) |
| \(2\) inert | \(c\mathbf1_{\{v_p(z)\ {\rm even}\}}\), \(c=(p+1)p^{\kappa-1}/r_1\) | \((1-1/c)\delta_0+((p-1)/(pc))\delta_h+(1/(pc))\delta_{2h}\) |

The level-centered law means cyclic forward gaps with multiplicities. In particular every such prime tower, including exceptional first lifts, has a non-Sine₂ local limit in this regime. Distinct points in the limit have pair separations on a fixed lattice \(h\mathbb Z\), unlike Sine₂.

## Exact arithmetic input and bare limits

Use the [bare prime-tower decomposition](critical_prime_power_transport_20261129.md#the-bare-hierarchy-including-exceptional-lifts). The lift identity is \(r_a=r_1p^{a-\kappa}=N/h\) for \(a\ge\kappa\). Rotations of the entire bare spectrum do not affect these two laws.

In the split case the bare cyclic dilation permutes each additive-order layer. For each layer of order \(p^b\), \(\kappa\le b\le a\), there are exactly \(c\) cycles of length \(r_b=r_a/p^{a-b}\). On the \(r_a\)-grid this contributes \(c\mathbf 1_{p^{a-b}\mid j}\) at index \(j\), with all layers aligned at the permutation eigenvalue 1 before a common rotation. The layers with \(b<\kappa\), including zero, have bounded total mass. Thus apart from a bounded number of added levels the multiplicity at \(j\) is \(c\sum_{d=0}^{a-\kappa}\mathbf1_{p^d\mid j}\). All \(r_a\) sites are occupied, from \(d=0\) alone. Consequently the bare level-centered gap law is exactly the claimed split measure once \(r_a\ge2\), because precisely \(r_a\) of the \(N\) forward gaps equal \(h\) and all others are zero.

In the inert case let \(T=(p+1)p^{a-1}\) be the full torus order. The simple full-generator support has the aligned rotation class
\[
 O_1=(\mathbb Z/(p+1))\setminus\{0\},
 \qquad O_b=(\mathbb Z/((p+1)p^{b-1}))\setminus p O_{b-1}.
\]
The rotation alignment follows from the hole autocorrelation inversion described in the [prime-tower decomposition](critical_prime_power_transport_20261129.md#the-bare-hierarchy-including-exceptional-lifts) and proved in the maximal-order example [here](eleven_power_clock_20261129.md#exact-holes-and-the-full-local-law). Repeated substitution gives alternating layers \(p^d\) times the full subgroup of order \(T/p^d\), \(0\le d\le a-1\), all aligned, plus the signed terminal atom \((-1)^a\delta_0\). Raising the unitary generator to the power giving \(S\) projects the indices mod \(r_a\), up to a common rotation. For \(d\le a-\kappa\), the subgroup of order \(T/p^d\) folds onto the subgroup of order \(r_a/p^d\) with a constant weight \(c=T/r_a\). These layers give
\[
 c\sum_{d=0}^{a-\kappa}(-1)^d\mathbf1_{p^d\mid j}.
\]
All omitted layers, including the terminal atom, have bounded total absolute mass, since \(\kappa\) is fixed and their unfolded subgroup orders are bounded in terms of \(p,\kappa\). The truncated multiplicity above is nonnegative. Away from the deeper class it is \(c\) if the valuation is even and zero otherwise. It contains all indices prime to \(p\), so holes are isolated.

For the local bare limits, write the origin relative to the \(h\)-grid with uniform integer part mod \(r_a\) and an independent uniform fractional part. Couple its integer part, with the sign appropriate to the displayed translation, to \(A\bmod p^{a-\kappa}\), which is uniform because that power divides \(r_a\). For each fixed lattice index, both the split and inert truncated marks depend only on these low bits except on the deepest class of probability \(p^{-(a-\kappa)}\). In a bounded window, a union bound controls all the finitely many touched sites. The bounded total mass of omitted levels affects a stationary length-\(w\) window with probability \(O(w/N)\); for a signed layer correction use its total absolute mass. This proves the full bare limit on compacts.

In the inert truncated grid the occupied fraction tends to \(p/(p+1)\), since the Haar valuation is even with that probability. Every hole causes one positive gap \(2h\) and every remaining positive gap is \(h\). There are \(r_a/N=1/h\) lattice sites per unit total bare dimension, \(c\) tied levels per occupied site, and exactly one positive gap per occupied site. The limits of the counts divided by \(N\) are therefore \(1/(pc)\) for \(2h\) and \((p-1)/(pc)\) for \(h\). Replacing the truncated spectrum by the true bare spectrum changes bounded gap sums by at most three test terms per omitted insertion or deletion, so division by \(N\) removes the bounded total correction. This proves the inert gap law and explicitly accounts for the tied levels.

## Stability for the physically kicked spectra

Apply the [balanced block estimates](log_free_chronological_return_20261130.md#a-quadratic-trace-expansion-which-does-not-accumulate-errors-at-each-scale) on consecutive blocks of length at most \(r_a\). At fixed \(p\) the arithmetic factor \(K=1+1/p\) is bounded and \(d(p^a)=a+1\), so the block inputs in the [literal odd arithmetic bound](log_free_chronological_return_20261130.md#common-bounds-for-the-fourth-moment-and-the-full-chronological-commutator) are
\[
 A_0=O_p(|\tau_N|N^{3/2}),\qquad
 Z=O_p(\tau_N^2N^3\sqrt{a+1}).
\]
In particular both tend to zero. For any \(j\le r_a\), apply the real-trace bound to the interaction-picture product \(U_N^j M_N^{-j}\). The block scales are \(A_0\sqrt{j/r_a}\) and \(Zj/r_a\), and the normalized squared power difference is at most \(A_0^2+26A_0Z+(11/2)Z^2\) uniformly. This use of chronology does not require the shorter block endpoint to be a scalar return.

Take the largest even \(J\le r_a\); then \(N/J\to h\) and the [capped Fejér comparison](capped_window_count_transfer_20261130.md#a-finite-comparison-for-arbitrary-unitaries) has \(E_J=o(1)\). It transfers bounded-window Laplace functionals and count laws. For the gap-law transfer the mean matching cost \(\min(1,Jd/N)\) going to zero implies the same for \(\min(1,d)\), since \(N/J\) stays bounded. Use the [deleted-pairs and sorted-gap bound](dyadic_gap_law_20261130.md#transport-handles-sorted-gaps-and-ties) on this matching. Neither transfer uses uniform integrability of factorial moments, and the shrinking assumption remains essential to the proof.
