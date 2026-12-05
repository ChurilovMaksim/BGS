# Joint endpoint-only overlaps: an exact one-clock shift

Consider the actual fixed physical \(U_N\) in odd dimensions, the canonical adjacent-subdivision \(\psi\) expansion, and its selected diagrams whose **used** matched strips share no directed edge on either history. This selected signed subtotal permits arbitrary chains and equality circuits, and endpoint touches on both histories at once. Set \(L=\lceil(\log N)/8\rceil+1\), \(t=L-1\) and \(\beta=N/L\). After factoring out the common \(m^2\) chart normalization, the signed sum of its positive-defect diagrams, aggregated over all ranks, is at most \(\exp[(1.15+o(1))\beta]\) in absolute value, uniformly at the original clocks \(1\le m\le 2N\). This estimate also holds on the exponential scale with the original bounded time weight.

The reversible clock resummation below uses [canonical adjacent subdivisions](canonical_low_rank_word_cancellation.md), the [charged pure-\(J\) bound](pure_j_charged_neutral_cancellation.md), and the [true-\(E\) marked determinant](true_e_marked_determinant.md). An [exact finite replay](../../computations/verification/endpoint_only_joint_clock_shift_exact.js) checks both the scalar clock identity and the marked matrix chain with \(L=2,3\).

This is a statement about the signed sum of these diagrams, not all coefficients of every top equality graph admitting a diagram without shared edges. In particular, it does not prove the full pair law.

## 1. Exact canonical class and two touch markers

All used matched strips are circular intervals of length≥L with chronological orientations preserved. If no directed edge is shared, a clock can belong to at most two strips on either history: two strands ending there or two beginning there would share a directed edge, so any allowed meeting is end-to-start. Conversely any such contact is one of the outgoing step gaps h=0 or g=0. The ξ,η variables mark these x and y zero gaps respectively. A double zero at DIFFERENT x and y successors is allowed; by the actual identity \(U^0=I\) it joins their physical start labels through the common end. A double zero at the SAME successor is forbidden: the two strips share an end clock with equal shift and would not be disjoint ψ subblocks of that shift. This is the only same-shift overlap veto. Same-shift adjacency with gaps 1/1 is allowed as always in the ψ decomposition.

Within a chosen diagram, absence of shared used edges is invariant under legal ψ subdivision and merger at L≥3 on both histories. A newly restored seam j→j+1 covered by another existing strip would have shared the left or right neighboring edge unless that other strip was only length two. Two distinct shifts restoring the same seam would already share their preceding edge. Thus no physical shared edge can be hidden or created by a legal subdivision. Full-shift circular runs, genuine or artificially tiled, cannot coexist with a positive endpoint-only defect: any other strip of length at least L≥3 would share a directed matched edge with the complete shift, or in the case of artificial tilings would violate the just-proved merger invariance. Those d=0 contributions are independent of the touch markers and cancel in the final difference. For m<L the selected positive endpoint diagram subtotal is empty: each full comparison already uses every directed edge of both histories.

As usual a clean terminal with both outgoing gaps positive pairs widths \(L+aL\), \(L+1+aL\) when both gaps≥2; \(J\) cancels there, leaving the min-one contact link \(G\). At any zero gap there is no such pairing; the full signed ψ width is \(1-z\) times the body denominator, and each missing positive minimum contributes its \(x^{-1}\) or \(y^{-1}\), paid by the packet's own \(z^L\). Let \(A_x=U(I-xU)^{-1}\), \(A_y=U^*(I-yU^*)^{-1}\), \(z=xy\). Ignoring only the just-listed forbidden common successor, the \(J\) slot has central link
\[
 G_{\xi\eta}
   =G+\xi(1-z)A_y/x+\eta(1-z)A_x/y+\xi\eta(1-z)I/z
   =G[(1-\xi)+\xi x^{-1}U^*][(1-\eta)+\eta y^{-1}U].
\]
The zero/zero same-successor exception is a singleton correction \(j_{\xi\eta}=\xi\eta(1-z)/z\) multiplying its trace N. It is NOT the ordinary min-one singleton veto of the maximal, unsubdivided width book.

## 2. True E double-zero corrections and centered chart

Every E wing, for any of the four x/y zero patterns, has the true finite width kernel
\[
 M(z)=E_0^t(I-zE_0)(I-z^L E_0^L)^{-1}.
\]
For two positive gaps one may either sum widths directly or use the actual right-extension subtraction; exact equality persists. For any touching pattern the two signed widths vary their common clock with the same zero pattern, hence the same E kernel. For a live marked E slot encode its x positive or zero free connector by \(K_i(A_x+\xi I/x)\), and its y by \((A_y+\eta I/y)K_i^T\).

If an E slot has a forbidden double-zero to the same following J, its putative contribution vanishes by the zero row sum of M: the common successor start appears jointly in the two zero flights and the following J, whose row is constant, and nowhere else. If the following packet is E instead, its correcting connector is \(-M\) to the common successor start, with extra \(\xi\eta/z\) because both minimum free steps were removed. Indeed the two \(U^0\)'s directly tie the E end to the next E start; no further \(E_0\) or \(P\) factor belongs in this correction. With its usual negative packet sign and scalar \(z^L\), a corrected E link has +\(\xi\eta z^t M\). Give each original E wing a marker \(\chi\). Wrong same-shift edges can now be corrected by exact expansion and removal of common directed chains, followed by reinsertion at the same successors. Nonempty corrected chains feeding a J vanish as just noted; those feeding a live E dress its kernel to
\[
 M_\chi^{\xi\eta}=\chi M(I-\chi\xi\eta z^t M)^{-1}.
\]
This is an ordered chain sum at a common successor; after removing a chain, each internal input position is accounted for once by ordinary matrix multiplication. Its negative live sign and live \(z^L\) are retained outside this kernel. A closed correction chain has no live E; it is a separate finite cyclic trace of powers of \(\chi\xi\eta z^tM\), bounded by \(N(C|\chi|\rho^t)^r\) with polynomial root multiplicity. These operations commute with exact coefficient extraction. Uniformly on \(|\chi|≤N^8\), \(|z|≤1\), and flags zero or one, \(\|M_\chi^{\xi\eta}\|≤C|\chi|\rho^t\).

A J slot's common double-zero into E is also zero: the J end contracts to a constant and the successor E start label then sums against its zero column. This remains true whenever two compound chains in the shortened determinant have the same first live E insertion, since that start label occurs in its own two marker factors and the E matrix row only. Consequently after deleting the live E indices, the only relevant J same-successor double-zero exclusion is an ORDINARY singleton with both inserted chains empty. The ordinary relative hook cycle factor is therefore
\[
 \exp(-NT j_{\xi\eta})\frac{\det(I+vT C_yG_{\xi\eta}C_x)}
                                  {\det(I-kT C_yG_{\xi\eta}C_x)} ,
\]
where the squarefree selectors for ordered E chains use the x/y alternatives just stated. This factor follows from the usual cycle-index exponential at q ordinary J slots: the singleton subtracts exactly N j and no other cycles are altered. The q ordinary roots give \(m^2/q\), and the r temporarily named live E packets give \(1/r!\). Reinserting any removed correction E chains carries their original marker \(\chi\) and common clocks, so their original per-packet count has not been lost.

## 3. Exact clock change when both flags are 1

Write a=\(z^L\). Ordinary widths produce \((q-1)!(1-a)^{-q}\) against \(T=-Ya/N\) after the same finite Borel reweighting as in the adjacent subdivision master proof, and hence the common \(\exp(Ya)\). Be careful to keep the unmarked constant subtraction: for a nonempty pure-J contribution one first multiplies \(D(T)-1\) by \(\exp(Ya)\), not \(\exp(Ya)D(T)-1\).

At \(\xi=\eta=1\) there are the exact identities
\[
 G_{11}=z^{-1}G,\quad j_{11}=(1-z)/z,\quad
 T'=T/z=-Y z^t/N,\quad
 \exp(Ya)\exp(-NTj_{11})=\exp(Yz^t).
\]
Thus the unmarked charged scalar is exactly the previously verified D0 comparator with clock length \(t=L-1\), not a new asymmetric root estimate. Its finite polynomial degree at time m is ≤floor(m/t): every T' term or term of the new scalar exp pays \(z^t\), and each true E live marker still carries its own baseline \(z^L\), with at most two removed minimum steps leaving \(z^t\). The dressing also carries nonnegative \(z^t\). The apparent x/y reciprocals can be paid in their own paired mark before analytic coefficient extraction. Exact Laguerre nodes now have \(Y≤4N/t+2\), and \(\beta'=N/t\sim\beta\). The original compact/far interval certificate is dimensionless with \(t\) in place of \(L\), unchanged. The actual short-trace hypothesis remains valid on \(K≤9t\), since \(t≤L\).

At \(\xi=\eta=0\) the exact same formal procedure gives the standard \(L\)-clock comparator. The common pure-J subtraction \(-e^{Yz^L}\) is identical and cancels in the difference. Thus at pure J the complete positive endpoint-only contribution is literally the signed difference of the standard fixed-strip comparator at clock \(t\) and at clock \(L\), at each actual m. This is an aggregate identity: it does not preserve the numerical surviving slot count through Borel reweighting, and none is needed.

## 4. Actual marked bounds and q=0

With \((\xi,\eta)=(1,1)\) both ordinary E chain marker factors satisfy \(\|A_x+I/x\|+\|A_y+I/y\|=O(t)\) on the same contour. In each marked \(E\) factor allocate its one baseline \(z^L=x^L y^L\) as \(x^L\) to the x selector and \(y^L\) to the y selector when checking analyticity on the filled time bidisk. This removes both negative powers without counting a baseline twice. At marker radii \(c/(r t^8)\), the cleared numerator/denominator perturbation of \(G\) has norm \(O(t^{-7})\), while the old true charged denominator inverse is \(O(t^2)\). The exact same root padding, singular-value bound and homotopy as in the all-true-E proof yield \(\exp((1.15+o(1))\beta')\). Each live centered body still has norm \(C|\chi|\rho^t\), so its label and marker costs are absorbed as before (polynomial \(N^3 t^{16}\) per mark followed by \(\rho^t\)). At 00 use the old L contour. Both statements hold before assuming a bound on individual graph ranks.

When q=0 use the actual free-flight circles at radial x₀=.045 and two chronological orders of live E marks; there is no Borel moment. Each positive-gap or zero option is analytic after its baseline clock and bounded \(O(L)\) on the circle. Counts \(N^{4r+O(1)}(CL)^{2r}\) of orders, endpoints and geometric gaps are absorbed by \((C|\chi|\rho^t)^r\). The q=0 closed correction rings were already bounded in Section 2. Chronological rings formed of genuine proper strips of DIFFERENT shifts on one or both histories need not be omitted: if ordinary J is present, it is a valid root and its zero outgoing link is a literal identity; otherwise the direct q=0 cyclic order moment allows all zero gaps. No shared EDGE is introduced.

Subtracting the two flag values leaves exactly the signed subtotal of *used-strip* diagrams with a positive endpoint overlap, with all centered wing signs and both orientations. Every genuine endpoint overlap has positive rank because a duplicate two-color pair edge would be the common same-shift overlap explicitly excluded, and an alternating closed equality component of length at least four has positive excess. These results give \(1.15\) only on the exponential scale, bound the selected positive endpoint-only signed subtotal of these charts, and leave open the \(O(1)\) weighted correction and every shared-edge family.

Scope precision. In two-sided networks a top equality graph admitting an endpoint-only drawing may also admit different refining raw windows with shared edges using transitive endpoint identifications. Those charts are not included. The result controls the exact signed canonical ψ expression restricted by its used-strip geometry, not every part of the true coefficient of any graph admitting one endpoint drawing. The y-unique case separately has no such alternative pair assignments because each y vertex has a unique forced x image.
