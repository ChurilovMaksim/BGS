# Native amplified Bott flux excludes the entire projected two-partial-swap plane and its near-peripheral transfer structures

Use the original actual native map, $N=41^n$, $\tau=10^{-80}$, actual dual-Bloch fibres, and actual two-leaf winding holonomies. Direct inputs are `9224132a45b2a28dd3c65619a08b23ef4de617719321d18db1aeddf524e21563` (operator-Schmidt/polar product identity), `8b82c014d41a1404e0bdd76dd7737a8f37fe85281e5cefd5d699f2b9481bf112` (rank-sensitive amplified Bott obstruction), `f3d06918b81465c845cfc17861a41b438b77bcc7b0de0dd2862f1557fd0f3720` (unordered equal-factor extension), and the actual near-peripheral partial-swap transfer application `63cacd30bcc46e5d5c3e86e66f7cc2a6acff092082fd6be551dbe4cce9c2cd89` with TRACE1290 therein. This new theorem does not assume that preserving a sum of partial swaps implies preserving an individual summand. It gives quantitative rigidity for the entire two-dimensional plane, including arbitrary complex linear combinations and independent target coefficients.

## 1. Statement

For a splitting $J:\mathbb C^a\otimes\mathbb C^b\to E_\theta$, $a,b>1$, $ab=N$, write $F_A(J),F_B(J)$ for the partial swaps of the respective factors on $E_\theta^{\otimes2}$, $F$ for the full swap, and $\Pi$ for the normalized-HS orthogonal projection onto $\operatorname{span}\{I,F\}$. Define the complementary matrix plane
\[
        \mathcal S(J)=\operatorname{span}_{\mathbb C}\{(1-\Pi)F_A(J),(1-\Pi)F_B(J)\}.
\]
All norms/inner products in matrix space below are normalized by matrix dimension $N^2$: $\|X\|_{2,N^2}^2=N^{-2}\operatorname{Tr}X^*X$. Put $g=\min(a,b)$. There are constants $g_0,c,c'>0$ independent of N, a,b, the base and the charts, such that at every sufficiently large tower level, for any $g\ge g_0$, every pair of source/target charts of the same type $a\times b$, and any translated winding square of radius $R\ge10\lceil\sqrt g\rceil+20$, a fraction at least $c'$ of the labels l obey
\[
  \sup_{\substack{X\in\mathcal S(J_{\rm in}),\ Y\in\mathcal S(J_{\rm out})\\
                  \|X\|_{2,N^2}=\|Y\|_{2,N^2}=1}}
     |\langle Y,W_l^{\otimes2}X(W_l^*)^{\otimes2}\rangle|
                \le1-cg/N .                                               \tag{1}
\]
In particular each such label has squared distance $\ge2cg/N$ between the image of **every** unit vector of the input plane and **every** unit vector of the output plane, with completely arbitrary complex coefficients and unit phases, even chosen label by label. The plane itself is two-dimensional, but a typical matrix vector in it is high-rank. For equal size factors, the statement is unchanged by independently forgetting the two factor orientations in either chart. It includes the previously unaddressed symmetric sum $F_A+F_B$ and both antisymmetric orientations. No assertion about general subalgebra stabilizers or arbitrary high-rank sections follows.

There is a direct strengthening of the actual finite-cylinder near-peripheral exclusion `63cacd30`. Keep its exact physical complementary eigen-section $X_N(\theta)$, normalized squared $L^2$ mass one, eigenvalue loss $\delta_N=1-|z_N|^2=O(N^{-c_*})$ for fixed $c_*>0$, and its sufficiently deep actual cylinder approximants. Fix $0<\alpha\le1/2$. Let $G_N$ be all twists with $\|X_N(\theta)\|_{2,N^2}>0$ for which its normalized direction is within $\kappa\sqrt{g/N}$ of **some unit vector in $\mathcal S(J)$** for some splitting there with $g\ge N^\alpha$, for a sufficiently small fixed $\kappa>0$. Then for every fixed A>0,
\[
 \int_{G_N}\|X_N(\theta)\|_{2,N^2}^2\,d\theta
 \le C_A N^{1-\alpha}\bigl((\log N)^2\delta_N+N^{-A}\bigr),                 \tag{2}
\]
and the Haar measure of $G_N$ is at most that bound multiplied by a fixed constant plus $C_A(\log N\sqrt{\delta_N}+N^{-A})$. This holds for arbitrary twist-dependent charts, factor dimensions and two complex coefficients without any continuity or phase assumption. At Heisenberg-relevant $\delta_N=O(N^{-1})$, these structured neighborhoods have vanishing section mass and measure. Even the whole plane, rather than a single partial swap, cannot serve as this high-rank carrier of a near-Heisenberg complementary pole.

## 2. Two distinct operator-Schmidt purities and a dimension-sensitive tracial rigidity bound

Work between arbitrary fixed input/output frames, writing the one-body unitary as $W$ on the ordinary $a\times b$ tensor space. Its normalized array is $u_{ij,kl}=W_{ij,kl}/\sqrt N$, with a-indices i,k and b-indices j,l. Define the two reshaped matrices
\[
       M_{ik,jl}=u_{ij,kl},\qquad M^\times_{il,jk}=u_{ij,kl},
\quad p=\operatorname{Tr}(MM^*)^2,\quad q=\operatorname{Tr}(M^\times(M^\times)^*)^2.
\]
Both matrices have HS norm one and $p,q\ge0$. If $\mathscr R(Z)=W^{\otimes2}Z(W^*)^{\otimes2}$, the normalized HS swap trace gives exactly
\[
  \langle F_A,\mathscr R(F_A)\rangle=\langle F_B,\mathscr R(F_B)\rangle=p,
 \qquad \langle F_A,\mathscr R(F_B)\rangle=\langle F_B,\mathscr R(F_A)\rangle=q.     \tag{3}
\]
For example the mixed trace after division by $N^2$ is the sum of
$\overline u_{ij,kl}\overline u_{i'j',k'l'}u_{i'j,kl'}u_{ij',k'l}$,
which is the purity of the reshuffle with rows $(i,l)$ and columns $(j,k)$. The same-orientation trace exchanges the two a pairings before and after the map and is the standard purity. The other equalities follow either by direct contraction or by multiplication by the full swap, which commutes with $W^{\otimes2}$. In the equal size case composition with the one-body swap on the input interchanges p and q. No such input swap is presumed available for unequal factors.

For unequal sizes the largest squared Schmidt coefficient in the crossed flattening is at most $g^2/N\le1/41$. Indeed a unit-Frobenius simple tensor across that cut is a one-body rectangular crossed product with rank at most $g^2$, since its factors have sizes $a\times b$ and $b\times a$ and the input legs are permuted. Its inner product with $W/\sqrt N$ is bounded by its trace norm divided by $\sqrt N$ and hence by $g/\sqrt N$. Thus its squared overlap is at most $g^2/N$; maximizing gives the crossed Schmidt bound, and summing squares of all Schmidt probabilities gives $q\le g^2/N$. On this tower unequal prime-power factors give the strict ratio $g^2/N\le1/41$. This is an exact rectangular rank test, not a purported unitary interchange of unequal factors.

Suppose $p+q\ge2/3$. For equal sizes choose the orientation with $p\ge q$ by composing on the input with a one-body swap if necessary. For unequal sizes use the preceding crossed bound, so in either case the ordinary top Schmidt probability s satisfies $s\ge p\ge1/3$. Denote $t=1-s$. The top normalized tensor component of the Choi array is $\sqrt s A_{ik}B_{jl}$, where A,B have HS norm one, and the remaining component has HS norm $\sqrt t$. Unitarity gives both the individual output and input one-index reductions of the normalized Choi array exactly maximally mixed. After tracing the ordinary Schmidt partner, the selected positive component consequently satisfies $sAA^*\le I_a/a$, $sBB^*\le I_b/b$ (and also the corresponding transposed input bounds). Thus the crossed reshuffle of the selected component, call it C, is a row/column permutation of a tensor of A with $B^T$ times $\sqrt s$, so
\[
         \|C\|_{\rm op}\le(Ns)^{-1/2},\qquad \|C\|_{\rm HS}=\sqrt s .            \tag{4}
\]
The crossed remainder D has ordinary HS norm $\sqrt t$, exactly. By the product and triangle inequalities in ordinary matrix norms,
\[
 \begin{split}
 \sqrt q=\|(C+D)^*(C+D)\|_{\rm HS}
 &\le \|D^*D\|_{\rm HS}+\|D^*C+C^*D\|_{\rm HS}+\|C^*C\|_{\rm HS}\\
 &\le t+2\sqrt{t/(Ns)}+N^{-1/2}\le t+5N^{-1/2} .
 \end{split}                                                                  \tag{5}
\]
This is the dimension-sensitive cross correction. A triangle inequality only in Schatten four would instead introduce a larger floor not adequate for the balanced-factor flux lower bound. Now $p\le s=1-t$; for sufficiently large N, $10/\sqrt N\le1/6$, and $s\ge1/3$ gives
\[
        p+q\le1-st+10t/\sqrt N+25/N\le1-t/6+25/N .                       \tag{6}
\]
Let $d_{\rm model}(W)$ be the normalized one-body HS distance to product unitaries for unequal factors, and to their unordered normalizer for equal factors. The nearest unit-Frobenius Schmidt-component approximation in the corresponding orientation leaves ordinary normalized one-body error $\sqrt t$ before polar unitarization. Its best unitary polar extension is a product unitary (with the input swap subsequently restored if used), and is no farther from that simple tensor than W itself. Hence
\[
       d_{\rm model}(W)^2\le4t\le24(1-p-q+25/N)\qquad(p+q\ge2/3).          \tag{7}
\]
No dimension-dependent compactness or quantitative normalizer classification is used here.

## 3. Exact projected-plane compression, including independent target coefficients

The full swap F acts by left multiplication on the normalized-HS matrix space. This is a self-adjoint unitary, it commutes with $\mathscr R$, and it preserves the invariant span of I,F. Write $C_\pm=F_A\pm F_B$; then $FC_\pm=\pm C_\pm$. Their complementary projections therefore lie in orthogonal parity spaces, and their off-diagonal compression elements under $\mathscr R$ vanish **exactly**, even with different input and output charts (the full swap is identical in either chart). From the exact trace values $\langle I,F_A\rangle=1/a$, $\langle I,F_B\rangle=1/b$, $\langle F,F_A\rangle=1/b$, $\langle F,F_B\rangle=1/a$, and $\langle F_A,F_B\rangle=1/N$, one obtains
\[
 c_\pm=\tfrac12\|\Pi C_\pm\|_{2,N^2}^2
        =\frac{(a^{-1}\pm b^{-1})^2}{1\pm1/N},\qquad
 b_\pm=\tfrac12\|(1-\Pi) C_\pm\|_{2,N^2}^2=1\pm1/N-c_\pm .             \tag{8}
\]
Both $b_\pm>.99$ and $c_\pm<.003$ since $a,b\ge41$, $N\ge41^2$. In particular these are two genuine orthogonal nonzero complementary directions; the coefficient choice $\alpha=-\beta$ cannot cause a degeneration. Normalize them separately at source and target. Since $\mathscr R$ fixes I,F exactly, the cross compression in these orthonormal bases is diagonal with entries
\[
                 r_\pm=\frac{p\pm q-c_\pm}{b_\pm}.                         \tag{9}
\]
This identity subtracts precisely the true invariant parts **before** the normalized test. In particular it avoids an additional projection error floor of order $g^{-2}$.

Let $\rho=\max(|r_+|,|r_-|)\le1$ and $e=1-\rho\ge0$. The supremum over **all** pairs of unit input/output plane vectors with arbitrary complex coefficients is exactly $\rho$, by the norm of the diagonal two-by-two compression. This also handles changing orientations, since either swaps the sign of the minus basis vector or leaves both parity spaces unchanged. If $e>1/8$, trivially $d_{\rm model}^2\le4\le32e$. Otherwise there is an entry with magnitude $\ge7/8$. The plus entry cannot be large negative: by $p,q\ge0$ it is at least $-.003/.99$. The minus entry likewise cannot be large negative for unequal factors, since $q\le1/41$ and $c_-<.003$. If the large entry is positive, (9) yields respectively $p+q=1+1/N-b_+e$ or $p-q=1-1/N-b_-e$, so $p+q\ge1-1/N-2e$. The only remaining case is equal factors and a large negative minus entry, where $c_-=0$: then $q-p=(1-1/N)(1-e)$ gives the same lower bound for $p+q$. Thus for all cases with $e\le1/8$, at sufficiently large N, $p+q\ge1-1/N-2e\ge2/3$. Applying (7), we conclude for an absolute C, independently of all charts, coefficients and factor dimensions,
\[
                     d_{\rm model}(W)^2\le C(e+N^{-1}).                   \tag{10}
\]
The near-escape implication is purely tracial, with the $N^{-1}$ floor. It holds for arbitrary choices of input and output direction separately, not just for symmetric and antisymmetric sums or fixed coefficients.

## 4. Apply to actual mesoscopic winding flux and actual transfer modes

For the true winding map in any allowed box, the amplified rank-sensitive theorem `8b82c014`, with the equal-factor unordered supplement `f3d06918`, gives a positive absolute fraction of labels for which $d_{\rm model}(J_{\rm out}^*W_l J_{\rm in})^2\ge c_0g/N$. These labels are identified by their product/normalizer rank obstruction, before any coefficients of plane vectors are chosen. By (10), on every such label $e_l\ge c_0g/(CN)-N^{-1}\ge c_0g/(2CN)$ for $g\ge g_0=\max(41,2C/c_0)$. This proves (1); all constants are fixed. In particular it applies for every $g\ge N^\alpha$ eventually, for any designated fixed positive $\alpha\le1/2$. We do not claim a lower bound from this argument when a factor stays smaller than this fixed threshold.

For (2), take the one common square of radius $10\lceil N^{1/4}\rceil+20$ from `63cacd30`. At each twist in the specified set choose any splitting and unit plane vector Y witnessing its normalized closeness; no measurable optimizer need be selected. With the same chart on both sides, (1) implies
\[
 \left(\mathbb E_l\|(\mathscr R_l-I)Y\|_{2,N^2}^2\right)^{1/2}
                         \ge c_1\sqrt{g/N}.
\]
The label mean is over the identical physical square, independent of the chosen chart and Y. Triangle inequality and $\|\mathscr R_l-I\|\le2$ give at these twists
\[
 \mathbb E_l\|(\mathscr R_l-I)X_N\|_{2,N^2}^2
         \ge (c_1-2\kappa)^2N^{\alpha-1}\|X_N\|_{2,N^2}^2
\]
for $\kappa=c_1/4$. The norm-one plane family is a compact continuous parametrized image of the chart unitary group and the unit coefficient sphere (8), with finitely many factor dimensions at fixed N. Thus occurrence of a witnessing vector is measurable as in `63cacd30`. The actual TRACE1290 integrated holonomy defect bound used there is $C_A((\log N)^2\delta_N+N^{-A})$ uniformly over this square after choosing the true cylinder depth. Integrating gives (2). The scalar norm-flattening estimate `63cacd30` (4) applies unchanged to convert weighted mass to Haar measure. This does not turn the integrated transfer eigenvector estimate into pointwise covariance.

**Boundary.** The new step is a dimension-sensitive tracial rigidity theorem for the exact complementary partial-swap plane using both operator-Schmidt reshuffles, including arbitrary label-dependent complex mixtures and independent target coefficients. It excludes this whole structured plane on the actual native box; its true transfer application still requires that an actual mode be close to that plane at a substantial set of twists. No general high-rank classification, complete balanced gap, or evaluation of the literal zero-twist canonical spectrum is asserted.
