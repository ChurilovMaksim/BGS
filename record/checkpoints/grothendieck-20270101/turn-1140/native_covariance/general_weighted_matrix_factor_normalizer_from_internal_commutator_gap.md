# Weighted matrix-factor normalizer stability from an internal commutator gap

**General finite theorem, no compact inverse inferred.** An exact matrix factor with a soft (possibly badly conditioned) covariance can be tested for approximate normalizer action using weighted leakage, without first passing to a hard unweighted projection. This is relevant because the actual endogenous covariance has stronger Hellinger winding error than the hard projector's leakage. The key additional assumption is an intrinsic mixed Lie/commutator gap of the particular covariance on the factor. Neither the matrix-factor reconstruction nor this gap has been derived for the actual endogenous Lie packet.

Let \(H=\mathbb C^a\otimes\mathbb C^b\), \(\mathcal A=\operatorname{End}(\mathbb C^a)\otimes I_b\), trace metrics normalized on all matrix algebras, and \(E_{\mathcal A}\) the trace-preserving conditional expectation. Let \(X\) be an arbitrary random traceless Hermitian matrix of the a-dimensional factor, with finite second moment. Suppose
\[
 \mathbb E_X\|[X,Y]\|_{2,a}^2
 \ge\kappa\|Y-\operatorname{tr}_a(Y)I\|_{2,a}^2\quad\text{for every }Y\in M_a(\mathbb C),
 \tag{1}
\]
where κ>0. For a physical unitary U define the weighted leakage
\[
 L=\mathbb E_X\|(I-E_{\mathcal A})U(X\otimes I_b)U^*\|_{2,ab}^2.
\]
Then
\[
 \boxed{\inf_{V\in U(a),W\in U(b)}\|U-V\otimes W\|_{2,ab}
 \le4\sqrt{L/\kappa}.}\tag{2}
\]
The same conclusion holds after a fixed allowed factor permutation by conjugating the target algebra accordingly. No uniform lower covariance eigenvalue is assumed in (1). In particular zero or arbitrarily small covariance eigenvalues in some matrix directions are allowed provided (1) holds.

## 1. Operator-Schmidt channel and exact Stinespring error

Expand U in an operator Schmidt decomposition in normalized trace metrics:
\[
 U=\sum_i s_i A_i\otimes B_i,\qquad
 s_i\ge0,\quad\sum_i s_i^2=1,
\]
where A_i and B_i separately orthonormal in their matrix Hilbert spaces, and arrange s_i descending. Then
\[
 E_{\mathcal A}U(X\otimes I)U^*=T(X)\otimes I,\qquad
 T(X)=\sum_i K_i X K_i^*,\quad K_i=s_i A_i.
\]
The equality follows by taking the normalized trace on b and using orthonormal B_i. T is doubly stochastic (unital and trace-preserving) because U is unitary; equivalently
\(\sum K_iK_i^*=\sum K_i^*K_i=I_a\).
 
For fixed Hermitian X, put \(E_i=K_i X-T(X)K_i\). Expand squares, sum, and use both completeness identities:
\[
 \sum_i\|E_i\|_{2,a}^2
 =\operatorname{tr}_a X^2-\operatorname{tr}_a T(X)^2
 =\|(I-E_{\mathcal A})U(X\otimes I)U^*\|_{2,ab}^2.
\tag{3}
\]
This is the exact Kadison variance in the Stinespring dilation, requiring no approximation of a Kraus operator individually. For each i,j the identity
\[
 [X,K_i^*K_j]=E_i^*K_j-K_i^*E_j
\tag{4}
\]
follows by cancellation of the two T(X) terms. Squared triangle and completeness give
\[
 \begin{split}
 \sum_{ij}\|[X,K_i^*K_j]\|_{2,a}^2
 &\le 2\sum_{ij}(\|E_i^*K_j\|_{2,a}^2+\|K_i^*E_j\|_{2,a}^2)\\
 &=4\sum_i\|E_i\|_{2,a}^2.
 \end{split}
\tag{5}
\]
In particular no factor count a², no operator norms of X or K_i, and no small singular-value inversion enter.

Average (5) over X and apply (1) to each K_i^*K_j (complex matrices allowed; if (1) is proved for Hermitian Y, extend by real and imaginary parts because the squared norm sums exactly). Thus
\[
 \sum_{ij}\|K_i^*K_j-\operatorname{tr}_a(K_i^*K_j)I\|_{2,a}^2
 \le4L/\kappa.
\tag{6}
\]
The left side has the exact simplification
\[
 \underbrace{\sum_{ij}\operatorname{tr}_a(K_j^*K_iK_i^*K_j)}_{1}
 -\underbrace{\sum_{ij}|\operatorname{tr}_a(K_i^*K_j)|^2}_{\sum_i s_i^4}
 =1-\sum_i s_i^4.
\]
Consequently \(1-s_1^2\le1-\sum_i s_i^4\le4L/\kappa\). The leading Schmidt term \(Z=s_1A_1\otimes B_1\) thus has \(\|U-Z\|_{2,ab}^2=1-s_1^2\). A polar unitary minimizing distance to Z may be taken as a product of polar unitaries of A_1,B_1 (extend null polar directions to unitaries). Its distance to Z is ≤the distance of the already unitary U to Z; this follows directly from singular-value polar optimality, or by expanding Frobenius norm and maximizing the real trace. Triangle then proves (2). In the regime 4L/κ>1 the bound is vacuous but still correct.

## 2. Soft covariance Hellinger conversion

Let Q be a PSD covariance trace 1 on the real traceless matrix Hilbert space of the physical H, supported entirely on \(\mathcal A\). Let u_U be the genuine physical adjoint action on this space. Then
\[
 L_Q(U)=\|(I-P_\mathcal A)u_U\sqrt Q\|_F^2
 \le\|u_U\sqrt Q u_U^*-\sqrt Q\|_F^2
\]
since \((I-P_\mathcal A)\sqrt Q=0\) and right multiplication by u_U^* is unitary on the operator-space Frobenius norm. Thus if this same Q has gap (1) on its exact matrix factor and mean squared Hellinger motion \(\mathbb E_g\|u_g\sqrt Q u_g^*-\sqrt Q\|_F^2\le\epsilon^2\), (2) gives
\[
 \mathbb E_g\operatorname{dist}_{2,ab}(U_g,U(a)\otimes U(b))^2\le16\epsilon^2/\kappa.
\]
For \(\kappa=N^{-o(1)}\), actual soft Hellinger motion \(N^{-1+o(1)}\) would propagate to a Heisenberg-scale normalized HS product approximation. This avoids converting to the hard unweighted squared leakage \(N^{-1/2+o(1)}\) of the actual endogenous packet theorem. A fixed-gate or all-labelled approximation still requires the corresponding uniform/finite-word motion bound, not an illegal interchange of average and supremum. The normalizer exclusion may therefore use an averaged version or a separately controlled actual calibrated Bott pair.

For hard well-conditioned full covariance on the exact factor, κ is subpower by the ordinary su(a) Casimir identity: a real orthonormal traceless basis in normalized trace metric, uniformly weighted, gives \(\mathbb E\|[X,Y]\|_2^2=2a^2/(a^2-1)\|Y-\operatorname{tr}Y\|_2^2\). A lower covariance eigenvalue ≥a^-2 N^-o yields κ=N^-o. But the actual soft covariance need not obey that lower eigenvalue bound; combining it with a tiny weight of the hard covariance also includes the hard leakage at the same inverse-gap cost. No such hybrid conclusion is asserted.

**Remaining native inversion.** This result can be used if the endogenous soft covariance rounds to a true matrix factor in a way preserving its weighted leakage and intrinsic gap. Obtaining that factor, or proving a dichotomy where absent mixed gap yields a finer actual split, is open. It cannot be concluded from uniform *self-orbit* dispersion (which is weaker than (1), and is compatible with product-group examples on different factors). It also does not by itself prove a covariance effective rank >N or any BGS universality statement.
