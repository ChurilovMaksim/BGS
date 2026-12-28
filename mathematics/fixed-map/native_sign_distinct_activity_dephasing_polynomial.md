# Actual deterministic activity dephasing polynomial on sign-distinct macroblocks

**Registry:** BGS-TRACE-1944. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Thirteenth-wave signed native result, separate from the auxiliary sparse-mark Gaussian experiment.** It bounds the actual complex analytic generating polynomial of coordinate-record activity in a chosen macroscopic block, retaining exact sign-distinctness (or any fixed signed equality-pattern marker), and deletes all coefficients with a small but fixed positive density of nonzero offsets. The coefficients are coherent signed path sums over all choices of their nonzero offset values. This is not a bound at the unit-circle unmarked pin, nor a comparison to a random mark value.

Use the unchanged literal odd-dimensional native \(U_N\), \(\tau=10^{-80}\), \(Q=\operatorname{Ad} U_N\) on its one-copy traceless Hilbert space \(\mathcal K\), whose dimension is \(D=N^2-1\). Let \(P_c\) be the actual coordinate-offset projections, and use the exact chronological record operator \(B_w=P_{c_{d-1}}Q\cdots P_{c_0}Q\) for \(w=(c_0,\ldots,c_{d-1})\in(\mathbb Z/N)^d\). The maintained literal native TRACE483 gives a fixed \(0<\kappa<1\) with \(\|P_{c'} Q P_c\|\le\kappa\) on \(\mathcal K\); in particular \(\|B_0\|\le\kappa^{d-1}\). Write \(h(w)=\#\{t:c_t\ne0\}\), its exact number of active offsets; \(h(-w)=h(w)\). No relation to a displacement-root carry word or its entropy is assumed.

Fix k≥1, a deterministic placement of k disjoint chronological blocks of equal length d in a length-m one-copy physical coordinate history, with arbitrary free seams, \(d\ge aN\), \(m\le bN\) for fixed \(a,b>0\). Let \(\mathcal F\) select the actual tuples of k full nonzero block records mutually distinct even modulo whole-record sign reversal (all free seams remain unmarked), or any fixed exact nonzero signed equality partition of these records, including the repeated ones. For one designated block j define the analytic polynomial
\[
        H_{N,\mathcal F,j}(z)=\sum_{\mathbf w\in\mathcal F}
                   z^{h(w_j)} Z_{\rm raw}(\mathbf w),
              \qquad z\in\mathbb C, \tag{1}
\]
where \(Z_{\rm raw}\) is the original coherent signed chronological trace with all free seam histories summed exactly to their Q powers. On this nonzero-record selection the full scalar line contributes exactly zero, so the trace on \(\mathcal K\) is the same as the full physical path score. Then there are \(c,C_k>0\) depending only on the fixed physical map, order and clock band, such that uniformly for all \(|z|\le1\),
\[
       \boxed{\quad |H_{N,\mathcal F,j}(z)|
                     \le C_k D^k e^{-c(1-|z|)d}.\quad}       \tag{2}
\]
If several designated blocks use the same activity variable z, the weight is \(z^{\sum_j h(w_j)}\); the same estimate holds, including arbitrary specified signed partitions, provided at least one block is weighted. No arbitrary record-dependent weights are permitted.

In particular there is a fixed \(\theta>0\) such that, writing \(H(z)=\sum_a H_a z^a\) for one weighted block, the **actual signed-coefficient** low-activity tail satisfies
\[
      \boxed{\quad\sum_{0\le a\le \theta d}|H_a|
                       \le C_{a,b,k}e^{-c' N}.\quad}      \tag{3}
\]
This permits any bounded weights depending only on those low activity counts. At fixed k the signed union that at least one chosen block has activity ≤\(\theta_k d\), for a possibly smaller fixed \(\theta_k>0\), is similarly exponentially small. These statements sum complex amplitudes at each count first; they are not absolute sums over individual path records. Even a small prescribed positive density of active offsets here allows \(\exp(\Theta(d\log N))\) possible detailed records. The result uses coherent summation, not individual-record entropy truncation.

## 1. Exact signed-class activity multiplier and complex soft gap

Fix one imposed signed equality class C of s positions (any prescribed relative signs \(\epsilon_i\in\{+1,-1\}\)) from the exact signed-partition calculus of the twelfth-wave raw sign-distinct reduction. All records of this class are \(\epsilon_i w\) for a single free nonzero record w. Let \(h_C\ge0\) be the number of designated weighted block occurrences in this class (for the one-block case, 0 or 1). The total activity factor for the class is \(z^{h_C h(w)}\). Set \(\Pi_C=\sum_c\bigotimes_i P_{\epsilon_i c}\), \(R_0=P_0^{\otimes s}\le\Pi_C\), and \(V_s=Q^{\otimes s}\). Expanding the independent choices of c at each time gives the **exact operator**
\[
  M_C(z):=\sum_{w\ne0} z^{h_C h(w)}\bigotimes_{i=1}^s B_{\epsilon_i w}
       =\left[(R_0+z^{h_C}(\Pi_C-R_0))V_s\right]^d-B_0^{\otimes s}. \tag{4}
\]
For \(h_C=0\) interpret \(z^0=1\) even at zero. This is the actual complete signed record sum, including arbitrarily many values of all nonzero offsets, not a phase modulus bound after unfolding labels. The removed zero word is exactly B0^⊗s. If \(h_C=0\) then \(\|M_C\|\le1+\kappa^{s(d-1)}\le2\). If \(h_C\ge1\), we prove uniform strict contraction of the soft factor at the correct scale for **complex** z.

Let \(r=|z|\le1\), \(K=R_0+z^{h_C}(\Pi_C-R_0)\), \(T=K V_s\). On R0 the attenuation K is the identity; on the orthogonal piece \(\Pi_C-R_0\) its singular multiplier has modulus \(r^{h_C}\le r\); outside \(\Pi_C\) it vanishes. For a unit vector x let \(x_1=Tx\), \(x_2=Tx_1\), and denote the two unattenuated complement norms of the zero subspace by \(\ell_1=\|(I-R_0)V_s x\|\), \(\ell_2=\|(I-R_0)V_s x_1\|\). Orthogonal Pythagoras and the exact attenuation moduli give
\[
                  1-\|T^2 x\|^2\ge(1-r^2)(\ell_1^2+\ell_2^2).\tag{5}
\]
Set \(y=R_0 V_s x\); its squared norm is \(1-\ell_1^2\) and \(\|T x-y\|\le\ell_1\) for any complex phase of z. The hard one-step zero tensor compression has norm
\[
                   \|R_0 V_s R_0\|=\|P_0 Q P_0\|^s\le\kappa^s\le\kappa.
\]
Thus
\[
 (1-\kappa^2)(1-\ell_1^2)\le\|(I-R_0)V_s y\|^2
             \le(\ell_1+\ell_2)^2\le2(\ell_1^2+\ell_2^2).
\]
Rearranging gives \(\ell_1^2+\ell_2^2\ge (1-\kappa^2)/(3-\kappa^2)\ge (1-\kappa^2)/3\). Combining with (5), using \(1-r^2\ge1-r\) and \(\sqrt{1-t}\le1-t/2\), gives
\[
              \boxed{\quad\|T^2\|\le1-\frac{1-\kappa^2}{6}(1-|z|).\quad} \tag{6}
\]
This is a fixed-map phase-independent loss estimate on the entire tensor Hilbert space, with no assumption that x starts in the class projector or that any marked phase is real. It needs no all-r balanced gap, and depends on h_C≥1 only through \(r^{h_C}\le r\). For d≥3, grouping two-step powers gives exponential decay \(\|T^d\|\le e^{-\gamma(1-r)d}\), \(\gamma=(1-\kappa^2)/18>0\). Also \(\|B_0^{\otimes s}\|\le\kappa^{s(d-1)}\le e^{-\gamma(1-r)d}\) there, since \(|\log\kappa|\ge(1-\kappa^2)/2\). Hence (4) has norm \(\le2 e^{-\gamma(1-r)d}\) on every class with a weighted occurrence. The same proof works if different weighted variables occur in a sign class: replace \(z^{h_C}\) by their product, of modulus at most any one's modulus when all are in the disk.

## 2. Exact signed partition reduction and coefficient estimates

For an imposed signed partition the class terms (4) are summed independently; the cyclic tensor trace closure of TRACE1911 and the signed-reversal macroblock theorem inserts a norm-one terminal cyclic permutation and free seam Q powers. It costs a trace dimension at most \(D^k\). At least one class is weighted; all others have norm at most two. Therefore its activity polynomial is bounded by \(2^k D^k e^{-\gamma(1-|z|)d}\). The exact nonzero signed equality partition (including the all-singleton sign-distinct partition) follows by finite inclusion-exclusion over equality of the class representatives with sign ±, exactly as the twelfth-wave signed-reversal theorem. Nonzero words at odd N have no sign-fixed word; an inconsistent negative cycle forces zero and the intersection empty; consistent merges preserve the activity multiplier because activity is invariant under sign reversal. A merged class may have h_C>1, already covered by (6). The number of terms is bounded by a fixed k-dependent constant. This proves (2) for the actual selected polynomial (1). Bounded signed partition coefficients can likewise be included by finite summation.

Apply Cauchy's coefficient bound on the **complex** circle \(|z|=1/2\):
\[
        |H_a|\le 2^a C_k D^k e^{-\gamma d/2}.
\]
Choosing \(\theta=\gamma/(4\log2)\) and summing the ≤d+1 coefficients with \(a\le\theta d\) gives (3) after absorbing the polynomial in N. To treat the union of low-activity events on a fixed list of up to k blocks, expand their exact finite inclusion-exclusion. For a nonempty sublist introduce a separate activity variable on each selected block, with the corresponding product on each merged signed class as in (4). On the multivariate coefficient extraction torus where all these variable moduli are 1/2, at least one weighted class has (6) and every other class norm ≤2. Its coefficient bound is \(C_kD^k 2^{\sum a_j}e^{-\gamma d/2}\), so \(a_j\le\theta_k d\) for each selected j leaves exponential saving if \(\theta_k=\gamma/(4k\log2)\). The polynomial number of count tuples at fixed k is harmless. Summing the finitely many inclusion-exclusion terms gives the stated exact union bound; an arbitrary uncounted overlapping collection of block placements is not asserted small.

## 3. Sparse dephasing and the unresolved boundary

For a real \(z=1-\epsilon\in[0,1]\), (1) is exactly the intensity's selected raw Fourier score after independent uniform Weyl phase marks are switched on with probability ε at each date of the designated block and identity used otherwise. Indeed the per-date characteristic mean of the marked coordinate phase is 1 for zero offset and \(1-\epsilon\) for every nonzero offset, so the multiplier is precisely \((1-\epsilon)^{h(w_j)}\). This statement is only a Fourier identity for the *specified selected score*; it makes no full marked Gaussian claim. From (2), any \(\epsilon_N d/\log N\to\infty\) makes this selected sign-distinct remainder superpolynomially small, already when only one macroscopic marked block is randomized. The original unmarked selected score is its value at z=1, for which precisely no gap in (6) remains. To use (2) one needs \((1-r)d\) at least of logarithmic size to overcome polynomial prefactors; r in that region can be separated from the pin by substantially more than 1/d. There is no uniform analytic continuation from this interior estimate to z=1.

For example the elementary analytic polynomial \(L z^d\) itself obeys \(|L z^d|\le L e^{-d(1-|z|)}\) on the disk, consistent with (2) for polynomial L. Its entire mass is at maximal activity and its value at one is L. This observation alone is an analytic boundary obstruction, not a model for the actual native coefficients. The separate information-obstruction companion constructs a synthetic intensity on the exact native mark torus by overwriting **only the deterministic all-zero mark value**, preserving the Gaussian mixed moment limits, raw coherent ℓ² mass and sign-distinct reduction, and even preserving an estimate of the form (2). In the absence of an additional genuine native phase relation, these established data do not determine H(1). The actual polynomial (1) retains precise signed U-derived factors, and further such structure would be needed. No synthetic intensity is promoted to the native operator, no full BGS result or unweighted canonical mean is established.
