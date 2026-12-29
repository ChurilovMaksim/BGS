# Signed deletion of all nonzero exactly repeated-half native offset histories at Heisenberg clocks

**Companion to BGS-TRACE-1909.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Consequence of the independently reviewed all-power semiclassical gap, its critical cutoff endpoint, and the exact folded trace of BGS-TRACE-1893 §5 (with the scalar handling in §3 and its native peripheral-exclusion companion).** This concerns the *literal raw coordinate-offset condition* that a length-\(2d\) word is two repeats of its first length-\(d\) record, not general crossed pair diagrams or any arbitrary subset of such repeated words.

Use the actual native \(Q=\operatorname{Ad} U_N\) on one-copy End, with \(u=I/\sqrt N\), \(\mathcal K=u^\perp\). Let \(P_c\) be the one-copy coordinate-offset projector and use its restriction to \(\mathcal K\) unless otherwise specified. The folded projection is \(P=\sum_c P_c\otimes P_c\), \(V=Q\otimes Q\), \(A=P V P\) on \(\operatorname{ran}P\subset\mathcal K\otimes\mathcal K\). Let \(R\) be the exact tape swap. The critical all-power result gives, for fixed map-dependent \(c_0>0\) and sufficiently large odd \(N\),
\[
                         \|A^2\|\le1-c_0 N^{-2/3}.
\]
The following also follows from the earlier all-power exponent \(p=3/4\) alone, with \(N^{1/4}\) instead of \(N^{1/3}\) in the final exponent.

For \(m=2d\), denote by \(Z_{2d,N}^{\rm pair}\) the signed raw trace restricted to all words of actual offsets \((c_0,\ldots,c_{d-1},c_0,\ldots,c_{d-1})\), with no condition of distinctness or minimal period. Let \(Z_{2d,N}^{\rm pair,\ne0}\) be the same signed sum excluding the entire identically zero offset word. No absolute sum of individual histories or change of phase is taken. For fixed \(0<a<b<\infty\), there is \(c_a>0\), depending only on \(a\) and the literal map, such that uniformly in even \(m=2d\in[aN,bN]\) and sufficiently large odd \(N\),
\[
 \boxed{\quad
     Z_{2d,N}^{\rm pair}=1+O(N^3 e^{-c_a N^{1/3}}),\qquad
     |Z_{2d,N}^{\rm pair,\ne0}|=O(N^3 e^{-c_a N^{1/3}}).
 \quad}                                                                    \tag{1}
\]
In particular the entire nonzero repeated-half marker vanishes in the pinned macroscopic band after the standard \(N^{-2}\) weighted sum. This is an actual signed Heisenberg-scale consequence for a prescribed repeated-half marker, not merely a fixed-\(N\) peripheral exclusion.

**Proof.** For a length-\(d\) word \(w=(c_0,\ldots,c_{d-1})\), write \(B_w=P_{c_{d-1}}Q\cdots P_{c_0}Q\) on \(\mathcal K\). The exact folded identity of TRACE1893(8) is
\[
  \sum_w\operatorname{Tr}_{\mathcal K}(B_w^2)
      =\operatorname{Tr}_{\mathcal K\otimes\mathcal K}[R(P V)^d]
      =\operatorname{Tr}_{\operatorname{ran}P}(R A^d).
\]
The first equality expands the \(d\) exact projectors and uses
\(\operatorname{Tr}[R(B\otimes B)]=\operatorname{Tr}(B^2)\).
For the second, \(P V\) maps into \(\operatorname{ran}P\); its \(d\)-th power restricted to this range is \(A^d\), and \(R\) preserves the range (it commutes with \(P\) and \(V\)). Thus the complementary diagonal trace vanishes for \(d\ge1\). There is no assumption of normality of \(A\).

The rank of each one-copy \(P_c\) on \(\mathcal K\) is \(N-1\) for \(c=0\) and \(N\) for each other offset: only the scalar line is removed from the zero-offset coordinate basis. Consequently the exact folded dimension is
\[
           D_{\rm eq}=(N-1)^2+(N-1)N^2=N^3-2N+1.
\]
Using the swap's unitary norm and the true norm-power bound,
\[
 \left|\operatorname{Tr}_{\operatorname{ran}P}(R A^d)\right|
    \le D_{\rm eq}\|A^d\|
    \le (N^3-2N+1)\exp(-c_0 N^{-2/3}\lfloor d/2\rfloor).                  \tag{2}
\]
For \(aN\le2d\), the floor is at least \(aN/8\) for sufficiently large \(N\), so (2) is bounded by \(N^3 e^{-c_0 a N^{1/3}/8}\).

Restoring the actual full raw coordinate history trace adds precisely the scalar line contribution 1, all from the identically zero original offset word, because \(Q\) preserves the scalar and \(P_c u=\mathbf 1_{c=0}u\). This proves the first part of (1). To exclude that word, do **not** subtract just its scalar component. In the actual one-copy traceless sector, its trace is
\[
        Z^{\rm zero}_{2d,N}
           =1+\operatorname{Tr}_{\operatorname{ran}P_0}(P_0 Q P_0)^{2d}.
\]
Here \(\operatorname{ran}P_0\subset\mathcal K\) has dimension \(N-1\). The trace equality follows by compression to the range just as above (or cyclic invariance and idempotence). The fixed one-copy block gap TRACE483 used in TRACE1893(5) gives one fixed \(\kappa<1\) and
\[
                    |Z^{\rm zero}_{2d,N}-1|\le(N-1)\kappa^{2d}.
\]
Subtracting the complete zero word from the complete pair marker therefore gives exactly
\[
     Z_{2d,N}^{\rm pair,\ne0}
       =\operatorname{Tr}_{\operatorname{ran}P}(R A^d)
         -\operatorname{Tr}_{\operatorname{ran}P_0}(P_0 Q P_0)^{2d}.
\]
Combine (2) with the one-copy bound; the latter also decays exponentially in \(m\ge aN\). This proves the second part of (1).

Finally for any fixed bounded clock weight \(w\) on the macroscopic band (in particular the original compactly supported pinned weight), the standard normalization gives
\[
 \left|N^{-2}\!\!\sum_{\substack{aN\le m\le bN\\ 2\mid m}}
                 w(m/N)Z_{m,N}^{\rm pair,\ne0}\right|
                    \le C_{a,b,w} N^2 e^{-c_a N^{1/3}}=o(1).
\]
The complete pair marker including its single scalar contribution per even clock also vanishes under this normalization, with the additional deterministic term \(N^{-2}\sum_{2\mid m}w(m/N)=O(N^{-1})\). The conclusion uses no overlap approximation: histories of smaller period are allowed in the exactly repeated-half set, and the algebraic subtraction here is only of the zero word. This does not imply cancellation after imposing arbitrary additional phase-dependent, coordinate-dependent, or distinctness masks on the remaining histories, nor does it delete general interlaced pairs that do not form the literal repeated-half word. No full pin or BGS theorem follows from this sector alone.
