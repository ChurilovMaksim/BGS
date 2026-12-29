# Signed deletion of two matching long disjoint native offset subrecords with free seams

**Companion to BGS-TRACE-1909.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate consequence of the actual all-power equal-offset compression gap.** The previous repeated-half consequence is the case without seams. Consider the literal unchanged native raw coordinate history of cyclic clock \(m=2d+r_1+r_2\), with nonnegative integers \(r_1,r_2\) and \(d\ge1\). Mark the exact condition that the two prescribed disjoint contiguous length-\(d\) blocks have identical original offset records; the two intervening gaps of lengths \(r_1,r_2\) are completely unmarked. By cyclic invariance one may start the clock immediately before the first block. The repeated record is summed over all possible offset words, including words of smaller period. There is no restriction on the offsets in the gaps.

Use the traceless one-copy space \(\mathcal K\) and \(Q,P_c,P,V,A,R\) of TRACE1893(8), and let \(B_w=P_{c_{d-1}}Q\cdots P_{c_0}Q\) be the actual open length-\(d\) record matrix on \(\mathcal K\). The centered signed marker is exactly
\[
             \sum_w\operatorname{Tr}_{\mathcal K}
                       (Q^{r_2} B_w Q^{r_1} B_w).
\]
Indeed summing over the gap projectors gives the actual unmarked factors \(Q^{r_i}\), and the equal blocks share the same record variable. Expanding the folded transfer and applying the ordinary swap identity gives
\[
 \sum_w\operatorname{Tr}_{\mathcal K}(Q^{r_2} B_w Q^{r_1} B_w)
    =\operatorname{Tr}_{\mathcal K\otimes\mathcal K}
                   [R(Q^{r_2}\otimes Q^{r_1})(PV)^d].
\]
The seam factor is unitary; there is no assertion it commutes with \(R\) or \(P\), nor is any such commutation needed. The rank of \((P V)^d\) is at most \(\dim\operatorname{ran}P=N^3-2N+1\) for \(d\ge1\), and \((P V)^d=A^{d-1} P V\) with the compression interpreted on its range. Thus the absolute signed trace is bounded by the nuclear norm
\[
       (N^3-2N+1)\|A^{d-1}\|
       \le (N^3-2N+1)\exp(-c_0 N^{-2/3}\lfloor(d-1)/2\rfloor),             \tag{1}
\]
where the actual critical norm gap gives fixed \(c_0>0\). This estimate is independent of the lengths of the two unmarked seams, with no restriction on their offset records.

The full raw signed marker adds one scalar contribution, exactly from the original identically zero full offset record. To *exclude an identically zero repeated subrecord itself*, with the seams still free, subtract its actual marked contribution, which equals one scalar plus the centered trace
\[
                         \operatorname{Tr}_{\mathcal K}
                                 (Q^{r_2} B_{0^d} Q^{r_1} B_{0^d}).
\]
TRACE483, used in TRACE1893(5), gives \(\|B_{0^d}\|\le\kappa^{d-1}\), fixed \(\kappa<1\), and its range lies in zero-offset traceless space of dimension \(N-1\). Thus the absolute trace of this zero-subrecord term on \(\mathcal K\) is at most \((N-1)\kappa^{2(d-1)}\) by trace rank and operator norms; the scalar one cancels exactly on subtraction. Combining with (1), the marked signed sum of **nonzero matched subrecords with free intervening gaps** obeys
\[
 \boxed{\quad
   \left|Z_{m,N}^{\rm match,\ne0}\right|
    \le (N^3-2N+1)e^{-c_0 N^{-2/3}\lfloor(d-1)/2\rfloor}
                       +(N-1)\kappa^{2(d-1)} .
       \quad}                                                               \tag{2}
\]
For instance, uniformly for \(m\asymp N\) and any deterministic choices of two disjoint blocks of common length \(d\ge N^{2/3+\eta}\) with a fixed \(\eta>0\) (and \(2d\le m\)), the signed error is \(O(N^3 e^{-c_\eta N^\eta})\); if \(d\asymp N\) it is \(O(N^3 e^{-cN^{1/3}})\). Any sum of polynomially many prescribed such markers with bounded coefficients is still negligible by the triangle inequality, but their union or additional intersections are **not** authorized by this argument. In particular this is not a bound for arbitrary nonconsecutive interlaced pairs or for masks on the free seam histories. It is an actual signed extension of repeated-half deletion to fixed contiguous matching segments with unmarked gaps.
