# A nearly minimal universal dictionary of actual short pulses, far from the targets it reproduces

Fix a genuine short native pulse distribution \(\mu_N\) and a fixed tested coefficient space \(\mathcal F\) as in the signed prefix theorems (full mixed degrees through \(h\), a balanced copy, or an eligible sparse charge prescription). Write \(L=\dim_{\mathbb R}\mathcal F\); it includes the constant and is invariant under left translation. Let \(F(Y)\in\mathbb R^L\) be its real Haar-\(L^2\)-orthonormal vector of evaluations. Thus \(\|F(Y)\|^2=L\) pointwise (translation invariance of the diagonal reproducing kernel, then integrate). We assume exactly the already proved uniform nondegeneracy and fixed-order design properties:
\[
      \mathbb E_\mu|\langle a,F(Y)\rangle|\ge c_h\|a\|_2,\qquad
      \|\mathbb E_\mu FF^T-I\|_{\rm op}=O_h(N^{-\infty}).           \tag{1}
\]
Every example just listed satisfies them under its native fixed moment hypotheses. No independence across *clocks* is needed; the only independent draws below select the dictionary once at that dimension.

Draw \(Y_1,\ldots,Y_M\) independently from \(\mu_N\), and freeze their chronological words. If \(M/L\to\infty\), however slowly, then with probability tending to one the following holds on **one and the same** equal-weight multiset of pulses:
\[
 \begin{split}
 \text{for every }V\in U(N):\quad
 \inf_{\substack{M^{-1}\sum_i w_i F(Y_i)=F(V)\\w_i\in\mathbb R}}
                 \max_i |w_i|
      &=(1+o(1))\,C_{\mu_N}(V),\\
 C_\mu(V)&=\inf_{\mathbb E_\mu[wF]=F(V)}\|w\|_\infty.               \tag{2}
 \end{split}
\]
Both infima are exact interpolation constraints at finite \(N\); only the norm comparison is approximate, uniformly in the target. In particular for the *complete mixed* degree-\(h\) family the sharp cap is \((1/m_{h,1}^{\mathbb R}+o(1))N^h\) on this frozen dictionary, with the same real-Gaussian monic constant as on the full genuinely noncentral pulse law. For the one-adjoint channel it is \((1/\log2+o(1))(N^2-1)\). Moreover any universal dictionary permitting exact interpolation at all \(V\), even with unlimited signed coefficients, needs at least \(L\) members. Thus no extra power of \(N\), or even necessary logarithmic oversampling factor, is spent here to achieve the sharp uniform essential-cap constant. The bare signed sum uses coefficients \(w_i/M\); these are not interpolation by positive probabilities.

For \(V=U_N^\ell\) the resulting *single* vector of signed coefficients works for every deterministic long-tail insertion of the same short prefix that fits the stipulated degree, including the original clocks. It is determined from the finite list and the short target by a real linear program with \(L\) interpolation equations and \(2M\) scalar box inequalities. Using the native law’s **all-fixed-order balanced trace moments** from the cited pulse design (the two displayed estimates (1) at a single tested degree do not by themselves imply this next assertion), all \(M\) actual words can be chosen **macroscopically separated** from every target of any prescribed polynomial-size target list, in particular the very \(U_N^\ell\) that the list represents: if \(M\) is polynomial in \(N\) and \(\varepsilon>0\) is fixed, with probability tending to one
\[
  \max_{i,V\ {\rm in\ that\ fixed\ list}}
                     |\operatorname{Tr}(V^*Y_i)|<N^\varepsilon .   \tag{3}
\]
One may take \(0<\varepsilon<1\). Hence normalized projective HS distances from all those targets are at least \(\sqrt{2-2N^{-1+\varepsilon}}\). This does **not** preclude exact signed interpolation of the targets at the sharp cap. It does preclude representing the physical power by surreptitious sampling of its unique zero calendar or any nearby word. The physical-number covariance in the long unmarked tails is still not evaluated.

## Proof: one random multiset controls the entire normed coefficient space

Put \(P_M f=M^{-1}\sum_i f(Y_i)\), and let
\[
 \delta_M=\sup_{\|a\|\le1}\big|
 (P_M-\mathbb E_\mu)|\langle a,F(Y)\rangle|\big|.
\]
We give the short sample bound, with no logarithmic product-net loss:
\[
                          \mathbb E\delta_M\le4\sqrt{L/M}.          \tag{4}
\]
Introduce an independent copy of the sample and apply Jensen to replace the expectation by the ghost empirical mean inside the absolute supremum. Exchanging each original/ghost pair independently converts this difference to one with independent signs \(\epsilon_i\). Splitting the original and ghost sums costs a factor two. Conditional on the original sample, the absolute-value contraction for Rademacher signs costs at most a further two:
\[
 \mathbb E_\epsilon\sup_{\|a\|\le1}
 \left|\sum_i\epsilon_i|\langle a,F(Y_i)\rangle|\right|
 \le2\mathbb E_\epsilon\sup_{\|a\|\le1}
                         \sum_i\epsilon_i\langle a,F(Y_i)\rangle.
\]
To see this directly, split the outer absolute into two identical expected one-sided suprema (their one-sided suprema are nonnegative since \(a=0\) is allowed). In a one-sided supremum condition on the signs except a selected one. Writing the fixed part as \(u_a\), the two terms in its sign average sum to \(\sup_{a,b}(u_a+u_b+|x_a|-|x_b|)\). This is at most \(\sup_{a,b}(u_a+u_b+|x_a-x_b|)=\sup_{a,b}(u_a+u_b+x_a-x_b)\), since the indices are symmetric. Thus that coefficient can be replaced by the corresponding linear one; iterate. The last displayed supremum is the Euclidean norm of \(\sum_i\epsilon_i F(Y_i)\), whose expectation is at most \(\sqrt{\sum_i\|F(Y_i)\|^2}=\sqrt{ML}\). This proves (4).

By Markov, except on probability \(4(L/M)^{1/4}\) one has \(\delta_M\le(L/M)^{1/4}\). Combining with the first bound of (1) gives **relative** \(1+o(1)\) comparison of empirical and original \(L^1\) norms simultaneously on all nonzero coefficient functions. In particular no nonzero coefficient vanishes on the sample. The norm of the real evaluation functional \(f\mapsto f(V)\) on that empirical \(L^1\) space is exactly the least cap on the left in (2), by finite-dimensional Hahn--Banach or the dual of the displayed box interpolation problem. The analogous identity holds for \(C_\mu(V)\). Relative norm comparison gives (2) for *all* \(V\) on this same event, without taking a union bound over the unitary group. When \(M<L\) the sample vectors cannot span the \(L\)-dimensional space, whereas the collection \(F(V)\) of all targets spans it by exact Haar covariance \(I\). This proves the claimed support lower bound for universal, not single-target, interpolation. A fixed desired relative distortion instead needs just \(M\ge C_{h,\delta} L\) for success probability bounded away from zero by (4).

For (3), for any fixed \(r\), (1)'s underlying pulse-design moments give \(\sup_V\mathbb E|\operatorname{Tr}(V^*Y)|^{2r}\le r!+o_r(1)\), even for a changing target. Markov and a union bound over the polynomially many pairs give (3) by choosing \(r\) large *before* \(N\to\infty\). Thus (2) and (3) hold together. No separation from all unannounced targets can hold (one could subsequently name \(Y_i\) itself). If the eligible pulse is conditioned on a true endpoint, the draws are from that law; a feasible sampler can use rejection when the proven closure acceptance is \(\asymp N^{-2}\).

For quantitative scale, the minimum-square finite Gram formula gives \(\min\|w\|_2^2=F(V)^T(\mathbb E_\mu FF^T)^{-1}F(V)=L+O_h(N^{-\infty})\). Combining with the fixed-\(h\) real Gaussian Hermite constant at \(p=2\) gives \(L\sim (2^h/h!)N^{2h}\) for the complete mixed-degree dictionary. For an eligible conjugate-closed sparse dictionary with maximum total degree \(h\) this instead gives \(L\sim N^{2h}\sum_{a+b=h,\ (a,b)\ {\rm present}}1/(a!b!)\), using its independently proved orthogonal complex-Wick coefficient formula (or just keep the exact finite dimension \(L\)). Thus one may select \(M=\lceil L\log\log(3N)\rceil\), polynomial in \(N\), with no paid enumeration of the \(\exp(\Theta(\log^2 N))\) possible physical words and no unproved assertion about exact Haar design on the small dictionary. Relative empirical \(L^1\) interpolation, not exact equality of all empirical moments, is what is proved.
