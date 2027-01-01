# Canonical positive exterior transfer for every contraction; unrestricted raw rank surgery and compression

**Extension of abe71f74.** Its direct positive no-contact exterior criterion does not in fact require a comparison model compatible with an N-dimensional physical stationary detector. There is a canonical finite positive transfer for **every** contraction C on the exterior, including fixed eigenvalue 1 by an exact radial limit, such that the rank bound claimed there holds between arbitrary such contractions. One can therefore delete arbitrary rank-o(N) subspaces from the primitive native raw exterior *before* this transfer and retain the complete original weak-law criterion. This does not justify naively taking the ordinary positive resolvent of the compressed contraction instead of the canonical transfer. Nor is norm-stability of the transfer claimed; near fixed eigenvalue 1 the conditioning-free rank result is fundamentally different.

## 1. Every contraction admits the recovered positive metric and unitary core

Let C be any contraction on a finite-dimensional Hilbert space Q, initially with no eigenvalue 1. Set $A=I-C$, $S=A+A^*$. Then A is invertible and $S>0$: if $\langle x,Sx\rangle=0$, then $\Re\langle x,Cx\rangle=\|x\|^2$, which by Cauchy–Schwarz and contraction equality forces Cx=x; only x=0 is possible. Moreover
\[
        S-A^*A=I-C^*C\succeq0 .
\]
Take $H=A S^{-1}A^*>0$. Because $S^{-1/2}A^*A S^{-1/2}\preceq I$, we have $H\le I$ (the squared singular values of $A S^{-1/2}$ are ≤1). Direct algebra gives
\[
       H^{-1}=(A^*)^{-1}+A^{-1},\quad A^* H^{-1}A=S,
       \qquad H(I-T^{-1})=A,\quad T=-A^{-1}A^*.              \tag{1}
\]
For the last identity use $I-T^{-1}=(A^*)^{-1}(A^*+A)=(A^*)^{-1}S$. The canonical whitened core
\[
        V=I-H^{-1/2} A H^{-1/2}=H^{1/2} T^{-1}H^{-1/2}
\]
is unitary: expanding $V^*V$ cancels its two cross terms against $H^{-1/2}A^*H^{-1}AH^{-1/2}=H^{-1/2}SH^{-1/2}$. The finite dimensions then give both directions of unitarity, and I−V is invertible. No reference to a native stationary E or a genuine tensor counterpart is needed for this algebra.

For any real bounded $0\le f\le1$ on the unit circle define the canonical physical transfer
\[
          \mathcal B_f(C)= f(1)(I-H)+H^{1/2}f(V)H^{1/2}.                         \tag{2}
\]
It is manifestly a positive contraction, since both terms are positive and their sum ≤$(I-H)+H=I$. For the particular positive rational microscopic mask $f=f_{u,N}$ of abe71f74, this is precisely its rational raw formula
\[
          \mathcal B_f(C)=f(1)I+H[f(T^{-1})-f(1)I].                            \tag{3}
\]
For the literal original full coincidence exterior the actual stationary transversality shows (2) equals the desired true post-calculus $Q f(W_N)Q|_Q$, as already proved in abe71f74. In abstract terms there is also a finite canonical stationary dilation of any such C: take an auxiliary space P' isomorphic to Q, define $D=(H^{-1}-I)^{1/2}$ as a map Q→P', and $F=[I;D]$ on Q⊕P'. Then $F^*F=H^{-1}$ and $Y=FH^{1/2}$ is an isometry. The unitary $\mathcal W=I-F A F^*$ equals I on the orthogonal complement of ran Y and $Y V Y^*$ on ran Y; hence its raw Q compression is exactly C. Its full functional calculus compresses to (2), because $QY=H^{1/2}$. This dilation can have an auxiliary stationary dimension as large as dim Q and is **not** claimed to be a physical native pair tensor or a rank-N detector. It shows why the positive transfer exists universally.

If C has a fixed eigenspace K at eigenvalue 1, K reduces C: equality in contraction norm for Cx=x gives $C^* Cx=x$, hence $C^*x=x$. Thus C=I_K⊕C_0 where C_0 has no eigenvalue 1. Define $\mathcal B_f(C)=f(1)I_K\oplus\mathcal B_f(C_0)$. Equivalently, for continuous f use the exact finite-dimensional radial limit $\lim_{\varepsilon\downarrow0}\mathcal B_f((1-\varepsilon)C)$: on K the scaled contraction is scalar 1−ε, A=ε I, H=(ε/2)I, V=−I, so (2) tends to f(1)I; on K⊥ the inverse operations depend continuously on ε near 0. No arbitrary-direction continuity of (2) at contractions with a fixed sector is asserted.

## 2. Rank comparison for arbitrary contractions, without any native compatibility

For the specific $f=f_{u,N}$ of abe71f74 and arbitrary contractions C and C' on the same exterior space, suppose $\operatorname{rank}(C-C')=b$. First if neither has eigenvalue 1, the exact difference-of-inverses identity gives rank H difference ≤4b and T, T^{-1} differences each ≤2b (as in (16) of abe71f74). The rational denominator of $f(T^{-1})$ is a scalar linear combination of I,T,T^{-1}, so its difference has rank ≤4b and its inverse difference the same rank bound. From (3),
\[
      \operatorname{rank}[\mathcal B_f(C)-\mathcal B_f(C')]\le8b,
      \qquad \|\mathcal B_f(C)-\mathcal B_f(C')\|_1\le8b .                    \tag{4}
\]
The second inequality uses that both transfers are positive contractions, so the operator norm of their difference is at most 1. If either contraction has eigenvalue 1, apply (4) to $(1-\varepsilon)C,(1-\varepsilon)C'$ whose rank difference remains b, and take the just-proved radial limits. Both the rank-at-most-8b condition (vanishing larger minors) and trace-norm inequality are closed in finite matrix limits. This proves (4) for all contractions, without an assumed original stationary factorization, consistent comparison tensor unitaries, or any inverse conditioning control.

## 3. Arbitrary codimension deletion from the primitive raw exterior

For the actual N-dimensional one-copy map, Q is the fixed physical full-coincidence exterior in its N²-dimensional pair space. Given **any** contraction C on Q (in particular the actual QW_NQ), let J:Q'→Q be an arbitrary isometric inclusion with codimension b. There is no need for Q' to be invariant or spanned by physical coordinate vectors. Let $C'=J^*CJ$ and $C^{\oplus}$ be the block-diagonal part of C in the splitting ran J⊕ran J^⊥. Both diagonal blocks are contractions; $\operatorname{rank}(C-C^{\oplus})\le2b$. The transfer (2), including its fixed-subspace radial limit, respects orthogonal block sums and unitary conjugacy. Thus $\mathcal B_f(C^{\oplus})$ and $J\mathcal B_f(C')J^*$ differ only by a positive contraction on the removed b-dimensional block. Applying (4) first and then discarding this block gives the fully uniform inequality
\[
          \|\mathcal B_f(C)-J\mathcal B_f(C')J^*\|_1\le 17b .                   \tag{5}
\]
Here C' may have no genuine rank-N physical-model interpretation; the transfer is nevertheless positive and well-defined. Extend by zero in the fixed original physical pair space, partial trace over the original second factor, and take the one-shore reciprocal $[I+a\operatorname{Tr}_2(\cdot)]^{-1}$. Each step preserves the previous trace-norm stability, with extra factor at most a for the reciprocal, as in abe71f74. Consequently for every fixed mixed bounded reciprocal sensor with total factor count $1+\sum k_i$, arbitrary primitive rank-b replacement by a contraction costs at most $8a(1+\sum k_i)b/N$ and arbitrary raw codimension-b compression costs at most $17a(1+\sum k_i)b/N$.

Combining these estimates with the actual physical erasure error $O(1/\log N)$ of abe71f74 proves that the true complete weak Sine₂ criterion from the literal raw exterior survives **arbitrary** contractive rank-o(N) approximations and **arbitrary** raw rank-o(N) compressions, without any compatibility of the comparison's stationary rank, microscopic phase relations, or tensor factorization. It is the canonical transfer (2) of the compressed raw C', not its naive ordinary spectral resolvent, that must be used. No favorable explicit native approximation nor actual target evaluation is asserted.
