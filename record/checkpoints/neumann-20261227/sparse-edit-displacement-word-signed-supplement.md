# Signed sparse-edit displacement-cell libraries

This is an elementary further actual consequence of `arbitrary-word-block-signed-union.md` SHA 3a42e1843cb8fcb2b47309777a578e5a03108d995eda718fd9959457eab160a1 and its anchored operator extension SHA 1f2c4ea8025efcf656d6a8023d5e1d9b5f8e7a60fc48a66a841b7297abff21df.

Use a fixed finite alphabet of half-open torus squares, of sup diameter ≤ρ_a=1/10000, forming an orthogonal geometric partition with seam ties fixed. At each predetermined disjoint block of H edges, prescribe at most L_0 reference words on this alphabet. Select winding directions whose **bare displacement-cell itinerary** on the block differs from one of those words at no more than
```
s_H=floor(κ H / (log²(2N) log log(3N)))
```
dates. Here 0<κ≪1 is an absolute sufficiently small constant (per required precision), and log(2N)+log(2L_0)≤σ H/log²(2N) with σ sufficiently small and H≥C_D log³ N as before. Take the once-counted nonzero union over the predetermined blocks.

The polygon proof applies exactly to half-open axis-aligned torus squares, not only closed balls. For each square choose its local real center; a viable reference gives a fixed relative coordinate chart, and replace the closed inequalities ±ρ_a by the actual rectangular coordinate bounds with the correct strict endpoints. Both points in the same square differ by ≤ρ_a, so the no-wrap integer bound is even stronger. Convex pieces, line arrangement, membership-constant strata and vertical-strip decomposition remain exact, including coordinate equalities and seams (all row Wiener estimates already allow strict/weak endpoints). The projection containment still uses the wider radius .001, so no change in Taylor/gauge/analytic estimates.

Each reference word has at most Σ_{j≤s_H} binom(H+1,j)(K−1)^j edited words, where K is fixed alphabet size. If s_H=0 this count is one. Otherwise using binomial bound (e(H+1)/j)^j, its log is O(s_H log((H+1)(K−1)/s_H)+log(H+1))=O(κ H/log²N+log N). The latter estimate holds uniformly with integer floor: when the unfloored expression is ≥2, s_H≥half of it and log((H+1)/s_H)=O(log log N); when between 1 and 2, log(H+1)=O(log log N) since H≤C log²N loglog N in that case, and the same bound follows. Thus the enlarged *word list*, including every exact allowed edit pattern, meets the block-library logarithmic cost after decreasing κ,σ and increasing C_D. Its exact union is the stated sparse-edit selector, not a superset inference.

Consequently the true signed winding subtotal over this once-counted selector, also over its difference from the old long-blank family, is O_D(N^-D), uniformly all marked returns and all χ_0. The anchored matrix Fourier sums obey the same op-norm decay with adjusted precision, by the already established fixed seam guard. One can include arbitrarily high-conductor reference displacement words, not only rational templates of bounded denominator.

This is a signed theorem on **bare displacement-cell winding directions**, not the earlier measured ordinary Weyl record mass result and not an identification of the two kinds of records. The family of all highly incompressible displacement itineraries still has unbounded library complexity. No scalar lower bound or whole pinned asymptotic follows.
