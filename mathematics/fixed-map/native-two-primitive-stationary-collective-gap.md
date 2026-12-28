# Two primitive native holonomies alone coerce the entire exact stationary collective sector

**Companion to BGS-TRACE-1804.** True all fixed degree exact zero-charge complement, two primitive loops only; collective root energy + overlap graph + weighted interchange/Casimir, includes repeated and swap sectors; no near-cluster claim.

**Actual fixed physical coupling, every fixed balanced degree.** Let \(U_0\) be the literal pinned matrix at \(N=41^n\), \(\tau=10^{-80}\). Let \(W_i=W_{e_i}(0)\) be the two actual primitive holonomies, and put \(\rho_r(W)=\operatorname{Ad}(W^{\otimes r})\), \(Q_r=\rho_r(U_0)\), \(E_0=\ker(Q_r-I)\). Let \(\mathcal P_{N,r}\) be the exact full unitary invariant space, the span of place permutations when \(N\ge r\). Use ordinary Hilbert--Schmidt normalization. Then for fixed \(r\ge1\), all sufficiently large \(N\) and every \(X\in E_0\),
\[
 \boxed{\quad
   \sum_{i=1}^{2}\|\rho_r(W_i)X-X\|
       \ge {c_r\over\log N}\|(I-P_{\mathcal P_{N,r}})X\| .\quad}     \tag{1}
\]
This removes the **entire common polynomial one-design defect** and the requirement of nonzero-mean or typical diagonal entries of the tested loops from the earlier all-degree exact stationary gap TRACE1298. It maintains its logarithmic order. The statement includes the complete distinct-pair and mixed pair-swap zero-charge blocks, with no omission of repeated labels. It does not extend exact torus commutation to an arbitrary near-charge interval.

## 1. Actual reversible overlap graph and exact charge energy

Use the independently established even-winding one-copy commutator-anchor result in the companion native-even-winding-commutator-anchor-gap.md, equation (5). In the actual eigenbasis let \(P_i=(|(W_i)_{ab}|^2)_{a,b}\), row outgoing and column incoming. Define
\[
 K=\tfrac12\sum_{i=1}^2 P_i^TP_i,\qquad
 g_{ab}=K_{ab}\quad(a\ne b),\qquad g_{aa}=0 .
\]
This is a nonnegative symmetric rate graph, and \(\Lambda=I-K\) is its exact one-particle Laplacian: \((\Lambda f)_a=\sum_b g_{ab}(f_a-f_b)\). Its weighted degree is at most 1 (K stochastic) and
\[
 \langle f,\Lambda f\rangle=\sum_{a<b}g_{ab}|f_a-f_b|^2
  \ge \gamma_N\|(I-P_{\mathbf1})f\|^2,\qquad
                  \gamma_N=c(\log N)^{-2}.                \tag{2}
\]
The graph is connected by (2). Moreover its total offdiagonal mass has a fixed positive lower bound:
\[
 \sum_{a\ne b}g_{ab}=N-\tfrac12\sum_{i=1}^2
                                     \sum_{a,b}|(W_i)_{ab}|^4
                      \ge c_*N .                          \tag{3}
\]
Indeed, TRACE1290, equation (14), bounds the normalized inverse participation ratio of \(W_{e_1}\) by \(1-1/16\); the other unitary has unnormalized inverse participation ratio at most \(N\). Thus (3) holds with \(c_*=1/32\). Alternatively the sharper exact IPR limit in native-holonomy-centered-eigenbasis-spreading.md gives (3) since both \(e_i\ne0\) and their true principal Fourier means have modulus strictly less than one. Thus (3) is not inferred merely from the small logarithmic spectral gap in (2).

The actual projective phase independence TRACE1005 implies \(E_0\) is precisely the zero diagonal-torus weight space at every fixed degree: each basis matrix unit has charge equal to outgoing minus incoming label multiplicities, and its Floquet eigenvalue is the corresponding product of native eigenvalues. Every nonzero balanced integral charge has phase different from \(1\). Consequently \(X\in E_0\) commutes with all \(D^{\otimes r}\) for diagonal unitary \(D\), including arbitrary diagonal signs, and with \(J_r(P_a)\), where \(P_a=|e_a\rangle\langle e_a|\) and \(J_r(H)=\sum_{j=1}^r H^{[j]}\).

Put \(D_{ab}Z=[J_r(E_{ab}),Z]\) and define the weighted collective form
\[
 \mathcal E(Z)=\sum_{a\ne b}g_{ab}\|D_{ab}Z\|^2 .
\]
We have the direct energy bound
\[
       \mathcal E(X)\le 2r^2\sum_{i=1}^2
                                 \|\rho_r(W_i)X-X\|^2 .     \tag{4}
\]
Here is a short proof, avoiding even an auxiliary random-sign interpolation. In the tensor matrix-unit basis the commuting selfadjoint operators \(C_a=[J_r(P_a),\cdot]\) have simultaneous eigenvalues \(q_a\) with \(\sum_a|q_a|\le2r\). Hence for every Z exactly
\[
                  \sum_a\|C_a Z\|^2\le4r^2\|Z\|^2 .
\]
Since \(C_a X=0\) and the representation is unitary,
\[
 \sum_a\|[J_r(W_i^*P_a W_i),X]\|^2
   =\sum_a\|C_a(\rho_r(W_i)X-X)\|^2
   \le4r^2\|\rho_r(W_i)X-X\|^2.
\]
The expansion \(W_i^*P_a W_i=\sum_{b,c}\overline{(W_i)_{ab}}(W_i)_{ac}E_{bc}\) gives no terms from b=c because \(D_{bb}X=0\). For ordered \(b\ne c\) the vectors \(D_{bc}X\) belong to mutually distinct characters of the exact diagonal torus, and are therefore orthogonal (this uses **exact** weight zero). Squaring and summing a leaves precisely \(\sum_{bc}(P_i^TP_i)_{bc}\|D_{bc}X\|^2\). Averaging i proves (4), with no estimate of exchange amplitudes, repeated-label coefficients, or product transition independence.

## 2. The graph-to-Casimir argument, with all hypotheses checked

We reproduce the essential graph-general argument of TRACE1298 specialized to the new rates. It uses only bounded row and column sums, the graph gap, the total rate bound (3), and exact torus weight zero; thus its old marginal/bad-column argument is unnecessary.

Let \(S_{ab}\) be the coordinate transposition on the one-particle eigenbasis and \(Y\) the orthogonal average of X under all coordinate permutations \(S_N\) in \(\rho_r\). These coordinate permutations are not the place permutations of the tensor slots. Up to right multiplication by a diagonal sign matrix, \(S_{ab}=\exp((\pi/2)(E_{ab}-E_{ba}))\). The diagonal sign fixes X; unitary generator telescope gives
\[
 \|\rho_r(S_{ab})X-X\|^2
                    \le C(\|D_{ab}X\|^2+\|D_{ba}X\|^2).
\]
In the canonical interchange-generator convention \(\mathcal G=\sum_{a<b}g_{ab}(I-\rho_r(S_{ab}))\), the Dirichlet form is \(\frac12\sum_{a<b}g_{ab}\|\rho_r(S_{ab})X-X\|^2\le C\mathcal E(X)\). The weighted interchange theorem of Caputo, Liggett and Richthammer, *Proof of Aldous' spectral gap conjecture*, arXiv:0906.1238v4, Theorem 1.1, PDF p.4, published JAMS 23 (2010), 831–851, DOI 10.1090/S0894-0347-10-00659-4, states equality of the one-particle and regular interchange spectral gaps for finite connected symmetric weighted graphs. Its hypotheses hold by (2), allowing zero edges. Here the one-particle operator \(I-K\) uses the same unordered rate convention as that theorem. Every irreducible unitary representation of the finite coordinate permutation group appears in the regular representation, so the same gap lower bound applies to each nontrivial summand of the present operator representation. Consequently
\[
                 \|X-Y\|^2\le C\gamma_N^{-1}\mathcal E(X).   \tag{5}
\]
Coordinate permutations normalize the diagonal torus, so Y is still weight zero; if X is orthogonal to the full collective Haar invariant space then so is Y, because every coordinate permutation fixes that space pointwise.

For arbitrary Z, the collective commutator is a sum of \(2r\) one-leg actions; the triangle-squared bound with factor \(2r\) and row/column sums of g at most one give
\[
                    \mathcal E(Z)\le4r^2\|Z\|^2 .           \tag{6}
\]
For example, summing the outgoing one-slot squared norms against g gives \(\sum_b\sum_a g_{ab}\|P_b^{[j]}Z\|^2\le\|Z\|^2\). The incoming one-slot squared norms similarly use row sums. This is valid regardless of repeated labels or charge. Therefore (5) and the triangle inequality for the weighted gradient imply \(\mathcal E(Y)\le C_r \gamma_N^{-1}\mathcal E(X)\), since \(\gamma_N\le1\) can be taken.

The complete unweighted Casimir estimate from TRACE1298 is
\[
 \sum_{a,b}\|D_{ab}Y\|^2\ge2N\|(I-P_{\mathcal P_{N,r}})Y\|^2.
                                                               \tag{7}
\]
Recall the self-contained normalization argument: the operator \(\sum D_{ab}D_{ba}\) is central by matrix-unit bracket identities; \(D_{ab}^*=D_{ba}\). On each irreducible nontrivial unitary collective component, choose a highest integral torus weight \(\lambda_1\ge\cdots\ge\lambda_N\), \(\sum\lambda_a=0\). Its Casimir value is \(\sum_a\lambda_a^2+\sum_{a<b}(\lambda_a-\lambda_b)\), obtained by applying the raising/lowering brackets to a highest vector. A nontrivial balanced weight has \(\lambda_1\ge1,\lambda_N\le-1\), so the first sum is at least 2 and the terms involving the first or the last index of the second sum equal \((N-1)(\lambda_1-\lambda_N)\ge2(N-1)\); the remaining terms are nonnegative. A zero highest weight gives a trivial representation because all raising/lowering and diagonal actions then vanish on that vector. This establishes (7) in the displayed convention; the full collective invariant operators are exactly place permutations for \(N\ge r\) (the same TRACE1298 proof, or Schur--Weyl).

For a coordinate-permutation invariant, diagonal-torus weight-zero Y, all ordered off-diagonal root norms \(\|D_{ab}Y\|\) are equal by coordinate covariance, and \(D_{aa}Y=0\). When Y is Haar complementary, (3),(7) give
\[
 \mathcal E(Y)
 ={\sum_{a\ne b}g_{ab}\over N(N-1)}
                        \sum_{a,b}\|D_{ab}Y\|^2
 \ge c_0\|Y\|^2.
\]
Hence \(\|Y\|^2\le C_r\gamma_N^{-1}\mathcal E(X)\). Combining with (5), using orthogonal decomposition X=Y+(X−Y), yields
\[
             \mathcal E(X)\ge c_r\gamma_N\|X\|^2
                   \quad(X\in E_0\ominus\mathcal P_{N,r}).   \tag{8}
\]
The fixed-order total rate bound (3) matters: using only \(\sum g\ge (N-1)\gamma_N\) would yield the weaker \(\gamma_N^2\) force after this argument. Our actual primitive holonomies do satisfy the stronger total rate bound.

Equation (4) and (8) prove (1) on the complementary exact stationary space. For general stationary X, its orthogonal Haar projection commutes with every collective action and removes zero defect; applying the conclusion to its complementary part proves the displayed general form (1).

## 3. Boundaries

The full stationary gap and the graph-to-Casimir framework were already established in TRACE1298. The actual new input is the direct reversible **overlap graph** gap (2) from the primitive commutator loops via the even-torsion sublattice theorem. Thus the collective energy no longer needs to compare overlap weights to direct anchor weights by QE good-diagonal entries plus a tight-frame marginal estimate on bad labels. The short commuting-charge identity giving (4) is another simplification. We use the same primary Aldous weighted interchange theorem, not a new exclusion or interchange spectral result. The exact zero-charge decomposition is essential for root orthogonality and the diagonal-transposition phase removal; the theorem deliberately makes no corresponding claim for near-charge eigenclusters. The genuine two-copy broad monitored gap, Heisenberg-time Haar and fixed zero-twist BGS are still unresolved.
