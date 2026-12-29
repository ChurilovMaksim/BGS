# Lossless normalized native collision channel becomes approximately entanglement breaking at logarithmic time

Use the actual fixed-strength finite native unitary \(U_N\), its exact plane/comb propagation, and the uniform moving local-aperture and mixed-boundary graph estimates. The finite alphabet consists of a fixed smooth nonnegative local family \(\chi_a\) with sufficiently small support diameters and **square partition of unity** \(\sum_a\chi_a^2=1\) on the torus. It may have fixed open plateaux with individual value one. Such a family can be made Gevrey as well: on a sufficiently fine cyclic one-dimensional lattice, use smooth flat transition functions \(\vartheta\) from 0 to \(\pi/2\) in adjacent overlapping intervals, with the two neighbors \(\cos\vartheta,\sin\vartheta\), and constant one on the cores. Products of the two one-dimensional partitions give the required small rectangular supports and exact square sum. Fixed Gevrey flat cutoffs as in the direct smooth-run theorem may be used for \(\vartheta\); analytic composition preserves the fixed Gevrey order by repeated chain rule/Faà di Bruno. The argument below only needs fixed smoothness, not analytic extension of any aperture.

Let \(A_a=\mathcal A_N(\chi_a)\) be the actual coherent effects. By coherent compression Schwarz,
\[
        S=\sum_a A_a^2\le I,\qquad S\ge I-Ch.               \tag{1}
\]
Indeed a coherent effect is compression of the scalar multiplier by an isometry, so \(A_a^2\le\mathcal A_N(\chi_a^2)\); the lower inequality follows from the fixed-symbol coherent/Weyl comparison and ordinary first-order product bound, since the finite sum of squares is exactly one. Here \(h=N^{-1}\). Adjoin one positive completion \(A_0=(I-S)^{1/2}\), with norm \(O(\sqrt h)\), and define the genuine bistochastic physical channel
\[
                 \Phi_N(X)=\sum_{a\text{ including }0}
                              A_a U_N XU_N^* A_a.          \tag{2}
\]
Trace preservation and unitality are exact, since all \(A_a\) are selfadjoint and their squared sum is exactly identity. Thus the scalar stationary direction is preserved without any artificial loss.

**Theorem.** For a sufficiently large fixed \(C_*>0\), at \(r=\lceil C_*\log N\rceil\) there exists a trace-preserving entanglement-breaking channel \(\Psi_N\) on the same physical \(N\)-dimensional space, built from rank-one approximations of the actual local-word Kraus operators, such that
\[
 \|\Phi_N^r-\Psi_N\|_\diamond+\|\Phi_N^r-\Psi_N\|_{\rm HS\to HS}
                          =O((\log N)/\sqrt N).             \tag{3}
\]
Here the diamond norm is the completely bounded trace norm, and Hilbert--Schmidt operator norm is the usual induced norm (normalizing the Hilbert--Schmidt scalar by \(N^{-1/2}\) does not change it). In particular for every fixed \(\varepsilon>0\), the number of singular values of \(\Phi_N^r\) above \(\varepsilon\) is \(O_\varepsilon(N)\), rather than order \(N^2\). The channel remains exactly bistochastic; no positive loss or low-entropy word restriction is used. This does **not** by itself imply an individual traceless gap: entanglement-breaking channels can preserve classical diagonal information.

## 1. Aggregate principal WKB propagation over all local histories

Initially exclude the small completion symbol 0, and let \(\Phi_{\rm loc}\) denote the sum over the actual local symbols. Put \(B_w=A_{a_r}U_N\cdots A_{a_1}U_N\). Their word stack is the Stinespring column operator \(W_B:v\mapsto(B_w v)_w\). By (1), at each step column norm is at most one, and squared column norm is bounded below by \((1-Ch)I\). Hence \(\|W_B\|\le1\), \(W_B^*W_B\ge(1-Ch)^r I\). Similarly the sum of word output squares is at most identity by subunitality. We use only these exact instrument inequalities and the classical square partition in the principal transport.

For each actual finite momentum beam (after removing the common input unitary if necessary), initialize a separate compact plane WKB amplitude for every initial mark, with principal amplitude \(\chi_a(q,\eta)\) and horizontal phase. At each subsequent date use the exact finite sampling and single-lift propagation of the moving theorem. A parent local wave on its global horizontal graph with amplitude \(a_w(q)\) produces child principal amplitudes, for the next local symbol \(a\), of the form
\[
          a_{wa}(Q)=\chi_a(Q,g(Q))\sqrt{\varphi'(Q)}
                                      a_w(\varphi(Q)),    \tag{4}
\]
where \(\varphi\) is the inverse position map and the target lift is uniquely determined when its support is reached. The local copies agree with the torus symbols on the supported graph points. The constant phase of each integer-recentered plane step is unit magnitude. Each inverse derivative satisfies \(|\varphi'|\le\nu<1\) uniformly; all fixed graph and inverse-map derivatives are uniformly bounded. Even a parent with zero amplitude is included as a zero term. At each physical image point the squared local aperture sum is exactly one, so changing variables from \(Q\) to \(q\) in (4), summing all children of each parent and then all histories yields
\[
                  \sum_{|w|=i}\|a_w\|_{L^2}^2\le C        \tag{5}
\]
with equality of the propagated total once initialized (the initial bounded mass suffices). This concerns the continuous local amplitudes; the finite sampled errors are treated separately below. For a parent support of small diameter the image meets at most one lift of each label, so no child is missing and no image is counted twice for the same label. The actual square partition is periodic, and recentering by an integer changes none of these integrals.

For every fixed integer derivative order \(s\), there is also a uniform aggregate bound \(\sum_{|w|=i}\|a_w\|_{H^s}^2\le C_s\), independent of duration and of the input momentum. To prove it, differentiate (4) \(s\) times in output position. Its highest old derivative term is \(\chi_a\sqrt{\varphi'}(\varphi')^s a_w^{(s)}\circ\varphi\); all other terms use lower derivatives of \(a_w\) with uniformly bounded coefficients. Summed squared integral of the highest terms over the children is at most \(\nu^{2s}\|a_w^{(s)}\|_{L^2}^2\), using again the change of variable and exact square sum. Lower terms sum to at most \(C_s\|a_w\|_{H^{s-1}}^2\), since the alphabet size is fixed, inverse derivative and its inverse are uniformly bounded (the actual forward derivative is bounded above), and derivatives preserve compact supports. Use \(|u+v|^2\le(1+\epsilon)|u|^2+(1+1/\epsilon)|v|^2\), choosing fixed \(\epsilon\) with \((1+\epsilon)\nu^{2s}<1\), then sum over parents. Induction on \(s\) and the contracting recurrence with (5) prove the claimed aggregate Sobolev bound. The initial local amplitudes are uniformly smooth with compact supports in a fixed bounded enlargement of the fundamental domain, and the alphabet is finite, starting the induction. This is a summed derivative estimate, not the product of a per-word bound by the number of words.

Use the true one-step sampled WKB error of the original HS theorem, at first order in the sense of retaining only the principal coefficient. For each parent and child, its normalized finite vector error is at most \(Ch\|a_w\|_{C^M}\) for a fixed sufficiently large derivative order; it includes the actual Weyl/coherent comparison, stationary-phase error, and summable far-deck tails. Sobolev embedding on the fixed bounded-support intervals gives \(\|a_w\|_{C^M}\le C\|a_w\|_{H^{M+1}}\). Therefore the sum of squared new finite errors over all parents and children is at most \(Ch^2\). The total previous error in the stacked finite word vectors is propagated by the actual Stinespring column of norm at most one, not by an uncontrolled sum over children. Start with the actual initial marked momentum beams, whose total principal sampled error is \(O(h)\) by the fixed alphabet comparison. Iterating over \(r-1\) steps gives total stacked error \(O(rh)\) for each orthonormal momentum beam. Summing the squared error over the \(N\) actual finite beams, and writing \(L_w\) for the leading jointly sampled matrix, proves
\[
                 \sum_w\|B_w-L_w\|_{\rm HS}^2
                                    \le C N r^2h^2.         \tag{6}
\]
Common final/initial unitary factors are retained on both word matrices, so they do not affect (6). The finite comb lattice remains original at all times. This bound is valid for logarithmic duration and does not lose the number of local words.

## 2. One-sided mixed-boundary localization

Now fix a word with a true support-closure reference path \(x_j^*\); if none exists its leading matrix is identically zero, and set its rank-one approximant to zero. Use the fixed bare eigenframe and the mixed endpoint trajectory \(x_j(Q,\eta)=x_j^*+z_j(Q,\eta)\) from the moving nuclear theorem, with \(n=r-1\). All feasible endpoints lie in one smaller fixed polydisk determined by the tiny supports and the reference; impossible endpoints may still be evaluated there, with at least one zero aperture factor. Adjacent deck choices are unique. In addition to the earlier two-ended estimate, we need one-sided comparisons:
\[
 \begin{split}
 |z_j(Q,\eta)-z_j(Q^*,\eta)|&\le C\theta^{n-j},\\
 |z_j(Q,\eta)-z_j(Q,\eta^*)|&\le C\theta^j,
 \end{split}                                                    \tag{7}
\]
with \(Q^*=q_n^*,\eta^*=p_0^*\) and fixed \(\theta\in(\lambda_b^{-1},1)\), e.g. \(\theta=1/2\). The same estimates hold for every fixed derivative of the displayed differences on a smaller endpoint polydisk. To verify (7), subtract the two mixed equations in the bare eigenframe. The difference obeys the constant bare diagonal linear equation with a tiny uniformly bounded linear perturbation (integral mean derivative of the small analytic kick difference), and only one of the two physical endpoint conditions is changed. The same explicit forward stable/backward unstable Green sums now bound the forced linear solution in the one-sided norm \(\max_j |z_j|/\theta^{n-j}\), respectively \(\max_j |z_j|/\theta^j\): the endpoint with zero difference simply receives the exponentially small opposite propagated endpoint, by the off-diagonal bare endpoint matrix. The geometric convolutions preserve either weight since \(\lambda_b^{-1}<\theta\); explicitly a right forcing produces \(u_j=O(\theta^{n-j})\), its induced \(s_0\) has size \(O(\theta^n)\), and the forward stable forced sum has the same right weight. The symmetric argument gives the left weight. The tiny linear perturbation is absorbed by the same uniform contraction. The functions are holomorphic, so Cauchy on smaller polydisks gives the derivative assertions, with constants uniform in the itinerary.

The horizontal derivative factors \(H_j=Q_q+Q_p s_j\) along the mixed trajectory, where \(s_j\) is its ordinary projective horizontal slope, obey the same one-sided comparisons (7). Indeed the slope recursions start at zero and the fractional-linear slope update has uniformly contracting derivative in a small complex neighborhood of the real cone, with contraction factor smaller than \(1/2\). The difference forced by the orbit-coordinate difference is Lipschitz uniformly. Convolution of \(\vartheta^{j-i}\), \(\vartheta<\theta\), with either one-sided weight preserves that weight. Thus each analytic \(\log H_j\), choosing its branch real on the real trajectory, has the same one-sided difference and Cauchy derivative estimates. The denominators remain bounded away from zero on the fixed neighborhood. The inverse horizontal Jacobian \(J(Q,\eta)=\partial_Q q_0=\prod_{j=0}^{n-1}H_j^{-1}\) is real positive, comparable to the reciprocally expanding reference scale, and its logarithmic first endpoint derivatives are uniformly bounded by summing the one-sided estimates (or their derivative versions). This uses the actual moving path, not a phase expansion at the bare map.

## 3. Rank-one split with an aggregate relative endpoint error

Write the leading amplitude as \(J(Q,\eta)^{1/2}P(Q,\eta)\), where \(P=\prod_{j=0}^n\chi_{a_j}(x_j(Q,\eta))\). The true mixed phase after removing the pure endpoint phases at \(Q^*,\eta^*\) is \(S_{\rm mix}\), with \(\|S_{\rm mix}\|_{C^1}\le C5.5^{-n}\) by the moving nuclear theorem.

Split dates at \(\lfloor n/2\rfloor\). For each early date replace \(Q\) by \(Q^*\), and at each late date replace \(\eta\) by \(\eta^*\), both in the aperture and in the horizontal derivative factor at that date. Call the resulting product \(\widetilde P\) and reciprocal horizontal Jacobian \(\widetilde J\). By (7) for \(\log H_j\),
\[
        |\sqrt{\widetilde J/J}-1|+
        |\partial_Q\sqrt{\widetilde J/J}|
                                    \le C\theta^{n/2}.      \tag{8}
\]
Indeed take the sum of the logarithmic changes, whose two geometric endpoint tails are bounded by \(C\theta^{n/2}\), then exponentiate; the derivative estimates follow in the same fixed neighborhood. The product \(\sqrt{\widetilde J}\widetilde P\) is exactly separated between the input momentum and output position. Multiplying it by the two pure endpoint phases, the entry normalization \(N^{-1/2}\), and sampling the original finite grids gives a rank-one (or zero) matrix \(R_w\). Use product endpoint cutoffs equal to one on the initial momentum and terminal position support projections and compactly supported inside the smaller polydisk. Both products are zero outside the respective projections because their first and last aperture factors test the unchanged initial momentum and final position; the cutoffs therefore preserve the matrices and ensure smooth extension by zero. All these operations use integer lifts only.

We must estimate the **aggregate** error of this split, rather than count words. For a real endpoint pair in a word's rectangle put \(a_j=\chi_{a_j}(x_j)\) (the subscript on the right is the label), and \(\widetilde a_j\) its modified value. The nonnegative undifferentiated factors are at most one. From (7), the fixed smooth aperture derivative bounds, and the chain rule,
\[
 |\widetilde a_j-a_j|+|\partial_Q(\widetilde a_j-a_j)|
            \le e_j=C\theta^{\max(j,n-j)},\qquad
 |\partial_Q a_j|+|\partial_Q\widetilde a_j|
            \le v_j=C\theta^{n-j}.                        \tag{9}
\]
At an early date the modified factor is independent of \(Q\); at a late date use the parameter difference and its derivative from (7). All constants are uniform across the fixed family. Define \(g_{a,j}=\chi_a(x_j)+e_j\). The actual path at a given initial physical phase point is independent of the word labels, so
\[
       \sum_a g_{a,j}^2\le1+C e_j,
          \quad \sum_j e_j=O(\theta^{n/2}),\quad \sum_j v_j=O(1).   \tag{10}
\]
The first inequality uses exactly the square partition, not a positive loss. Telescoping the product difference gives the pointwise bound \(\sum_j e_j\prod_{l\ne j}g_{a_l,l}\). Its derivative is bounded by the same type of expression plus \(\sum_{j\ne k}e_jv_k\prod_{l\ne j,k}g_{a_l,l}\), by (9) and the product rule. Apply weighted Cauchy--Schwarz to the sum over omitted dates. For any one or two omitted dates, the sum over **all** label words of the squared remaining product is at most
\[
      |\mathcal A|^2\prod_l(1+C e_l)\le C,                  \tag{11}
\]
since the factors along the actual initial path are the same for every word (all reference dependence has been bounded by the universal \(e_j\)). Equations (10),(11) show that the squared error of the product and its derivative, summed over all compatible label words at this physical initial point, is \(O(\theta^n)\). The same argument without the \(e_j\) weights shows that the products themselves and their first output derivatives have bounded summed squares. This proof includes the case where a factor vanishes or the actual mixed trajectory leaves a support; no division by a small aperture value occurs.

To pass from this pointwise word sum to the sampled kernel, remove the two pure endpoint phases for each word by row and column unitary multipliers. Its dephased continuous kernel amplitude error is
\[
 J^{1/2}\left[(e^{iS_{\rm mix}/h}-1)P+(P-\widetilde P)
                    +(1-\sqrt{\widetilde J/J})\widetilde P\right].
\]
By (8)--(11), the bounded relative derivative of \(J^{1/2}\), and \(\|e^{iS_{\rm mix}/h}-1\|_{C^1}\le CN5.5^{-n}\) in the long logarithmic regime, after factoring out \(J^{1/2}\) both its value and first output derivative obey summed squared bounds of order
\[
                        d_n^2=(\theta^{n/2}+N5.5^{-n})^2.   \tag{12}
\]
Cutoff derivatives are uniformly bounded and preserve these estimates. More precisely integrate each word's squared value and derivative at fixed \(\eta\) over its output lift. The change of variable \(Q\mapsto q_0\) satisfies \(dq_0=J\,dQ\). Its initial range is within a fixed small neighborhood of the word reference initial position, so after reduction modulo one it has multiplicity at most one for that word. For a given physical initial point \((q_0,\eta\bmod1)\), every included word has the same actual torus trajectory; deck choices and reference points may vary but (9),(10)'s majorants do not. Thus (11) applies after this change of variable, and summing the integrals over words is at most \(C d_n^2\) for the value and derivative, uniformly in the initial physical momentum. Words with no support path were already assigned zero. Different local representatives of the same initial momentum differ only by integer Weyl choices and do not change this physical-point summation.

For a compact supported position function on a local lift, periodize smoothly and use the elementary sampled Sobolev inequality
\[
 N^{-1}\sum_{i=0}^{N-1}|f(i/N)|^2\le C(\|f\|_{L^2}^2+N^{-2}\|f'\|_{L^2}^2),
\]
proved by the fundamental theorem of calculus on each adjacent grid cell and Cauchy--Schwarz. This applies to the dephased error (not its large pure phases). Summing over all words and then the original \(N\) momentum columns yields
\[
                 \sum_w\|L_w-R_w\|_{\rm HS}^2\le C N d_n^2.  \tag{13}
\]
The pure row/column phase removal and common unitary on the input side preserve each word's HS norm and its rank-one form. Choose \(r=\lceil C_*\log N\rceil\) with a large fixed \(C_*\) so that \(d_n=O(N^{-2})\), for example using the displayed geometric exponents. Combining (6),(13) gives the actual whole-family aggregate Kraus approximation
\[
                    \left(\sum_w\|B_w-R_w\|_{\rm HS}^2\right)^{1/2}
                               =O((\log N)/\sqrt N).       \tag{14}
\]
This is dimension-free in the number of words, even for the full alphabet and an exponentially sized family on the logarithmic scale. No entropy estimate, classical pressure loss or unproved high-order Ehrenfest Egorov is used here.

## 4. Exact trace-preserving rank-one channel and norm comparison

Let \(W_R\) be the word column associated with the rank-one matrices \(R_w\), and put \(d=\left(\sum_w\|B_w-R_w\|_{\rm HS}^2\right)^{1/2}\). Its column operator difference is at most \(d\). The row difference also is at most \(d\) (the sum of output squares is bounded by the sum of squared HS norms); the original column and row norms are at most one. By (1), \(W_B^*W_B=I+O(rh)\). Consequently \(S_R=W_R^*W_R=I+O(d+rh)\) is invertible for large \(N\). Define \(R'_w=R_w S_R^{-1/2}\); these are still rank one or zero, and \(\sum_w R_w'^*R'_w=I\) exactly. Their column differs from the original by \(O(d+rh)\). Their row difference is also \(O(d+rh)\): for the extra right-normalization term use \(\sum_w R_w(S_R^{-1/2}-I)(S_R^{-1/2}-I)^*R_w^*\le\|S_R^{-1/2}-I\|^2\sum_w R_wR_w^*\), whose row norm is bounded by the approximation to the old row. Thus \(\Psi_N(X)=\sum_wR'_w X R_w'^*\) is an exactly trace-preserving entanglement-breaking map.

For the diamond estimate use the two Stinespring columns: for any ancillary factor and input trace-class matrix, telescope the two isometric/subisometric evolutions before partial trace. The resulting trace norm is bounded by the column difference times the sum of column norms, independently of ancillary dimension. For the Hilbert--Schmidt operator estimate vectorize each CP map, and telescope each term \(B_w\otimes\bar B_w-R'_w\otimes\bar R'_w\). The operator norm of a sum of tensors is bounded by the product of the corresponding row and column norms, factoring it as a block row and column on the intervening word-indexed direct sum. The two difference row/column bounds just obtained give \(O(d+rh)\) in that norm as well. Finally adding the small completion Kraus changes one step by \(O(h)\) in both norms (direct left/right operator norm), and telescoping over \(r\) actual subtrace-preserving or bistochastic contractions gives \(O(rh)\). This proves (3).

Write the trace-preserving EB channel as \(\Psi_N(X)=\sum_i\operatorname{Tr}(E_i X)\rho_i\), with positive POVM effects summing to identity and normalized rank-one outputs. Its Choi matrix has HS norm squared at most
\[
            \sum_{i,j}\operatorname{Tr}(E_iE_j)
                    \operatorname{Tr}(\rho_i\rho_j)\le\operatorname{Tr}I^2=N.
\]
Reshuffling indices leaves HS norm unchanged, so the sum of squared singular values of the superoperator is at most \(N\). The Hilbert--Schmidt operator comparison in (3) and the singular-value variational inequality show that the number of singular values of the actual completed channel power exceeding fixed \(\varepsilon\) is at most \(4N/\varepsilon^2\) for sufficiently large \(N\). The scalar stationary contribution of the actual channel is exactly preserved; no strict overlap loss was substituted for it. However an EB channel can preserve a whole classical commutative diagonal algebra, so this estimate is not a traceless spectral gap. To eliminate the remaining classical modes one would need a quantitative identification/mixing estimate for the actual endpoint POVM transition on Planck-scale observables, beyond the rank-one factorization. It is not implied by ordinary fixed-symbol mixing or by this singular-value count alone, and no canonical plateau or complete BGS consequence is asserted.
