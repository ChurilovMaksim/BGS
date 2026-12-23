# Generic far phase cancellation from the Weyl-area permutation rank

**BGS-TRACE-1049.**

This note supplements the fixed-cut [equal-displacement area proof](native_far_equal_displacement_area_cancellation.md) for genuine far, true no-common **forward block-permutation** word pairs of the literal zero-character \(U=KM\), \(N=41^n\), \(\tau=10^{-80}\). It shows that the equal-displacement quartet is sufficient but not necessary: the symplectic area permits arithmetic cancellation for generic permutations through its exact permutation rank. It does not cover arbitrary fine histories with no long forward permutation decomposition.

Let \(R=\mathbf Z/N\mathbf Z\). The cat \(S\) splits symplectically over \(R\): choose \(\sqrt2\bmod41\) (for instance 17) and Hensel lift, then eigenvalues \(\lambda=3+2\sqrt2,\lambda^{-1}=3-2\sqrt2\) are units whose difference is a unit. Normalize the two eigenvectors to symplectic product one. In these coordinates adopt \(D(a,b)D(c,d)=e_N((ad-bc)/2)D(a+c,b+d)\). The finite Weyl representation is irreducible; conjugating to this eigenbasis, \(M^m\) acts up to scalar as dilation \(f(x)\mapsto f(t^{-1}x)\), \(t=\lambda^m\), since that implements the same exact Weyl automorphism. The zero-character convention supplies exact covariance. The scalar cancels between the two traces.

Use clocks \(5\mid m,\ 41\nmid m\), so \(t-1\) has valuation one by \(S^5-I=41D\) with \(D\) invertible mod 41. The trace of \(D(A,B)M^m\) is zero unless \(A,B\in41R\). On that support its modulus is 41 and its phase, apart from the same scalar at m, is
\[
  B\big(A/(t-1)+A/2\big).
  \tag{1}
\]
Indeed the diagonal in the dilation kernel imposes \((t-1)x=A\), and summing its 41 solutions gives zero unless \(41\mid B\); at support their phases agree. Division in (1) is modulo \(N/41\), with no choice affecting the phase. This also follows from the basis-independent trace support proof in the fixed-cut theorem.

## 1. Twisted predecessor Green operators

Let \(\alpha\) and \(\beta\) be the upper and lower cyclic successors on k labeled blocks. Root both orders at a common block. Write \(\ell_i\) for the block lengths, \(p_i,p'_i\) for their upper and lower prefixes, \(d_i=p'_i-p_i\), and \(t_i=\lambda^{d_i}\). The upper transported block grades in the split coordinates are \(y_i=(a_i,b_i)\), with lower transported grades \((t_i a_i,t_i^{-1}b_i)\). The upper metaplectic trace support is \(\sum a_i\equiv\sum b_i\equiv0\bmod41\); the lower support is \(\sum t_i a_i\equiv\sum t_i^{-1}b_i\equiv0\bmod41\).

Let \(P_\alpha,P_\beta\) be predecessor permutation operators with factor t at the seam in the respective rooted orders. Write \(T=\operatorname{diag}(t_i)\) and \(P'_\beta=T P_\beta T^{-1}\). For b satisfying the two support conditions choose solutions
\[
 (P_\alpha-I)f=b,\qquad (P'_\beta-I)f'=b.
 \tag{2}
\]
In the upper order, \(f_i=(\sum_j b_j)/(t-1)+\sum_{j>i}b_j\) is one solution; the same formula in the lower twisted coordinates gives the second. Changing a lift in (2) adds a seam-kernel vector, an ambiguity killed on the trace support of a. Indeed the kernel of \(P_\alpha-I\) consists of the constants c with \((t-1)c=0\), and the lower kernel is the t-vector times those same constants.

Combining the ordered upper Weyl area \(\frac12\sum_{i<j}(a_i b_j-b_i a_j)\) with (1) gives precisely \(a^T(f+b/2)\). The analogous lower phase is \(a^T(f'+b/2)\). To check the identity, the coefficient of \(a_i\) in the area is \(\sum_{j>i}b_j-\frac12\sum_j b_j+b_i/2\); the metaplectic division term then supplies the constant \((\sum b_j)/(t-1)\) after canceling the half term. Consequently the **full relative physical phase**, including both terminal trace phases, is
\[
       a^T(f-f')\pmod N .
       \tag{3}
\]
This construction never divides arbitrary ring elements by \(t-1\); (2) and (1) are used only on the exact trace support.

The difference operator governing \(f-f'\) has an exact permutation-rank factorization. Conjugate both predecessor operators by \(D_p=\operatorname{diag}(\lambda^{p_i})\). Every upper edge \(i\to\alpha(i)\) acquires weight \(\lambda^{\ell_i}\), because the seam factor \(t=\lambda^m\) compensates the prefix wrap. The same holds for the lower edge \(i\to\beta(i)\) of the conjugated \(P'_\beta\), since \(D_p T=\operatorname{diag}(\lambda^{p_i'})\). Thus
\[
 D_p(P'_\beta-P_\alpha)D_p^{-1}
   =(R_\beta-R_\alpha)\operatorname{diag}(\lambda^{\ell_i}),
 \tag{4}
\]
where \(R_\alpha,R_\beta\) are the ordinary permutation matrices. Its rank mod 41 is \(j=k-c(\alpha^{-1}\beta)\), and its nonzero Smith elementary divisors over \(R\) are all units: after invertible factors it is an identity-minus-permutation matrix, whose cycles have one-free-coordinate kernels and unit elimination of consecutive differences.

## 2. Two exact grade-shift mechanisms

**Net-grade preserving direction.** Define the lower transport vector \(\mathbf t=(t_i)_i\). Take a row \(y^T\) with \(y_1=0\) (first coordinate in the upper rooted order) and \(y^T(P_\alpha-I)\mathbf t=0\), and put \(x=(P_\alpha-I)^T y\). Then \(x^T\mathbf t=0\), and \(x^T\mathbf1=0\) because \((P_\alpha-I)\mathbf1=(t-1)e_1\). Therefore \(a\mapsto a+\eta x\) preserves the two actual net grades **exactly**, not just the residue supports. Using (2), its phase carrier is
\[
 x^T(f-f')=y^T(P'_\beta-P_\alpha)f'.
 \tag{5}
\]
The right side is independent of the lift of \(f'\) because \(x^T\mathbf t=0\). There exist at least \(j-2\) choices with carrier rows independent modulo 41: the first linear condition costs at most one dimension; for the second restrict off coordinate 1, divide its fixed common power of 41 if nonzero, and solve one remaining equation using a unit coefficient to lift any solution modulo 41. The permitted subspace modulo 41 has dimension at least \(k-2\), so (4) gives the claimed image rank. In particular every block permutation with \(\alpha^{-1}\beta\) fixed-point-free with \(k\ge6\) gives a primitive exact net-preserving carrier direction, regardless of pairwise displacement coincidences. This direction is isotropic in that it changes only stable coordinates; the cross term (3) is exactly linear in \(\eta\).

For uniform b on lower support, choose uniform \(f'\in R^k\) and set \(b=(P'_\beta-I)f'\); each b in that support has the same 41 choices of \(f'\). The remaining upper b-support condition is a homogeneous linear restriction modulo 41 only. Thus under conditioning the higher digits of \(f'\) remain uniform. For any primitive carrier row its value has additive order at least \(\sqrt N\) except conditional \(O(N^{-1/2})\); this follows by counting valuation thresholds in its conditional uniform coset of \(41R\). For any fixed b with carrier nonzero, averaging the exact net-preserving \(\eta\) gives zero signed phase, since the uniform a-support is invariant under the shift. A primitive (or high conductor) carrier also gives the uniform positive/negative fixed phase-arc means. For the \(j-2\) independent carriers, the conditional exceptional probability that all vanish is at most \((41/N)^{j-2}\), by the unit minor and uniform high digits. These estimates apply to the exact coordinate phase and trace support even when there is no equal-displacement pair.

**Support-preserving version and all ranks.** If the exact net grades need not stay fixed, (3) supplies an even stronger criterion. Conditional on b, the a-support is a linear submodule containing \(41R^k\), so shifts \(a_i\mapsto a_i+41\eta\) preserve both support congruences and trace modulus. The signed phase average can be nonzero only if \(f-f'\) annihilates this submodule, in particular \(f-f'\equiv0\bmod(N/41)\). By (2) this implies
\[
 (P'_\beta-P_\alpha)f'\equiv0\bmod(N/41).
\]
Under uniform unconstrained \(f'\) the last event has probability exactly \((41/N)^j\) by (4). In the full independent a,b uniform expectation there is a lower-support probability \(1/41\) for b and at most \(1/41\) for the a support; these cancel the trace modulus factor \(41^2\). The residual upper b-support restriction can only decrease this upper bound. Thus the real signed uniform full phase average is nonnegative and at most \((41/N)^j\). It is nonnegative since integrating the homogeneous character (3) over the actual a-support gives exactly 0 or 1. The transfer proof gives the sharper exact \(N^{-j}\); the present estimate explains the arithmetic mechanism and its shape without assuming a generic phase. Similarly whenever \((P'_\beta-P_\alpha)f'\) has a coordinate of valuation below \(n/2\), some \(f-f'\) coordinate does too, giving high conductor for a support-preserving one-coordinate pump. Conditioning the residual upper b-support modulo 41 still leaves a high-digit uniform product law for f'.

## 3. Scope for actual far/no-common families

For each raw block permutation with long cores, the iid p grade products produce independent net displacements within TV \(kN q_\tau^{\ell_{\min}}/2\) of uniform. Every statement above about phases therefore transfers with this quantitative error, times bounded original trace modulus \(41^2\), before any geometric selection. The far and no-common deletions and once-counting can use exactly the fixed-cut absolute estimates of the earlier theorem, provided comparability and no preserved adjacency are imposed. In particular at fixed comparable cuts, \(k\sim N^{.49}\), **all** dispersed forward permutations with \(\beta\) one cycle and \(\alpha^{-1}\beta\) without fixed points have a total signed score \(O_D(N^{-D})\) in the true far fine-block no-common population: \(j\ge k/2\), at most \(m k!\) maps, and \((41/N)^j\), the TV error, and separated-map intersections all beat their count. A single chosen carrier slice remains an explicit exact-cancellation class with opposite phase bins separately large when permutations are plentiful. This bound is for fixed cuts, and the criterion is for pure forward permuted tracks whose lengths make the displacement laws close to uniform. It is not a classification of arbitrary far fine-word pairs, whose grade multisets may differ or whose constant-displacement tracks are short.
