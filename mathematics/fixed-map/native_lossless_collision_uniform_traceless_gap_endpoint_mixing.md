# Lossless normalized native collision channel: logarithmic depolarization and a uniform full traceless gap

Inherit the actual bistochastic square-partition collision channel \(\Phi_N\) of the lossless approximate-entanglement-breaking theorem: a fixed smooth local square partition \(\sum_a\chi_a^2=1\) (plateaux allowed), actual finite coherent effects \(A_a\), and the additional small positive completion \(A_0=(I-\sum_a A_a^2)^{1/2}\). Thus the channel is exactly unital and trace-preserving, with no imposed loss, and the original finite \(U_N\) is unchanged. Let \(\mathcal D_N(X)=N^{-1}\operatorname{Tr}(X)I\).

**Theorem.** For sufficiently large fixed \(C_*>0\), at \(r=\lceil C_*\log N\rceil\),
\[
 \|\Phi_N^r-\mathcal D_N\|_\diamond=O((\log N)/\sqrt N),
 \qquad \|\Phi_N^r-\mathcal D_N\|_{\rm HS\to HS}
                            =O((\log N)/\sqrt N).          \tag{1}
\]
Consequently all traceless singular directions are uniformly contracted after this logarithmic block, and
\[
 \limsup_N \operatorname{spr}(\Phi_N|_{\operatorname{Tr}=0})
                       \le e^{-1/(2C_*)}<1.                \tag{2}
\]
A larger fixed number of such blocks gives arbitrary inverse polynomial convergence in both norms (with the norm contraction of the actual channel for residual dates). This concerns the full physical **measured collision channel**, not the spectrum of the unmeasured underlying \(U_N\); no BGS eigenangle or plateau conclusion is inferred from this gap. It strengthens the approximate-entanglement-breaking result: the endpoint transition weights are shown to factor, rather than relying on EB alone.

## 1. Boundary prefixes and suffixes independent of the middle of the word

Choose a boundary length \(L=\lceil C_1\log N\rceil\) to be fixed large below, and a still larger total length \(r>2L\), with \(n=r-1\). Put \(\ell=\lfloor L/2\rfloor\), and use the square partition from the lossless EB proof. A full categorical word \(w\) consists of early prefix \(e\) of length \(L\), middle word, and late suffix \(l\) of length \(L\). For each prefix that has a support-closure path, choose one such reference partial orbit, with the original integer recenterings determined by its boxes; similarly for each suffix. Choices are arbitrary once fixed at each length. Full words with no support-closure path have zero leading amplitude and will be assigned zero scalar below. If a prefix/suffix has no feasible path, its classical product is identically zero; define its canonical vector arbitrarily, with zero weights where needed. All reference first/last endpoints of words sharing that symbol lie in the same tiny lifted box. Taking the support diameter small relative to the fixed complex mixed endpoint radius in the moving nuclear proof ensures that one common smaller endpoint rectangle around the first (respectively last) box projection is contained in the domains of all the relevant full and partial mixed paths. No fractional recentering is used; for every first or last symbol use the same local integer representative.

For a feasible full word with mixed endpoint phase \(S_n(Q,\eta)\), let its pure input phase be \(S_n(Q^*,\eta)\) and pure output phase be \(S_n(Q,\eta^*)\) (subtracting a common constant when multiplying), as in the EB proof. Define canonical input phase for prefix \(e\) by the true mixed phase of its length-\(L\) local path, fixing its terminal position to its chosen reference value, and canonical output phase for suffix \(l\) by its mixed phase with initial momentum fixed to the suffix reference. Denote these by \(\phi_e(\eta)\), \(\psi_l(Q)\).

The full mixed trajectory at fixed \(Q^*\) and initial momentum \(\eta\), and the canonical prefix mixed trajectory with the same initial physical momentum, agree up to a uniformly exponentially small displacement in the first half of their common interval. More explicitly, on the full common prefix interval both follow the same true lifted maps (unique compatible support-box deck recenterings); their local displacements from their respective reference paths are bounded, so the difference at the prefix terminal date has bounded size and their initial momentum difference is exactly zero. Subtract the two actual near-linear analytic equations in the fixed bare eigenframe. The difference obeys the bare forced system with a uniformly tiny linear perturbation (mean derivative), and the mixed endpoint conditions have zero initial momentum and a bounded terminal position difference. The one-sided Green inverse of the lossless EB proof gives, uniformly in the complex common input rectangle,
\[
                 |x_j^{w}(Q^*,\eta)-x_j^{e}(\eta)|
                           \le C\theta^{L-1-j},\quad 0\le j<L.  \tag{3}
\]
Here \(\theta=1/2\) is permitted, and both local representatives are compared in exactly the same lifts at their common dates. The equations for their difference can be used on one fixed enlarged complex strip; both actual reference continuations lie within a fixed neighborhood of the common box centers. Cauchy gives the same estimate for every fixed derivative of the difference on a common smaller endpoint domain. The corresponding suffix comparison between the full mixed trajectory at fixed \(\eta^*\) and the canonical suffix trajectory at the same final physical position has the symmetric bound \(C\theta^{j-(r-L)}\) on their common late interval: initial momentum difference bounded, final position difference zero. This uses the same one-sided two-ended inverse, not a global complex inverse-map assumption. In particular at the common early start their initial physical positions differ by \(O(\theta^{L-1})\); at the common late end their terminal physical momenta differ by \(O(\theta^{L-1})\). By the envelope identities \(\partial_\eta S=q_0\), \(\partial_Q S=p_n\), their pure phase differences from the canonical phases, after subtracting constants at fixed points in the common endpoint rectangles, obey
\[
      \|S_n(Q^*,\cdot)-\phi_e-\text{constant}\|_{C^1}
       +\|S_n(\cdot,\eta^*)-\psi_l-\text{constant}\|_{C^1}
                                       \le C\theta^{L-1}.  \tag{4}
\]
No long action differences accumulated along distinct itineraries are assumed small: only their separated endpoint phases modulo constants, which are exactly the quantities controlling the endpoint vectors. The remaining constant is allowed in the word scalar, of modulus one. The mixed full residual phase is still \(O(5.5^{-n})\) in fixed derivative norms. Thus in quantum phase units the additional canonical endpoint phase differences and mixed residual cost at most \(C(N\theta^{L-1}+N5.5^{-n})\) in fixed first derivative norms of their unit exponential factors.

The same comparisons apply to the horizontal derivative factors \(H_j=Q_q+Q_p s_j\) through their projective slopes. On the prefix the initial horizontal slopes both start at zero, and differences forced by (3) decay as \(C\theta^{L-1-j}\) by the contracting Riccati recursion. On the suffix the full word's slope at its beginning need not equal the suffix's starting horizontal slope, but their difference is uniformly bounded in the complex cone. Under the same Riccati contraction \(\vartheta<\theta\), it decays together with the local path differences, so the comparison at date \(j\) in the late block is \(O(\theta^{j-(r-L)})\). These estimates and their first endpoint derivatives apply to the branch of \(\log H_j\) real on the real trajectory, since the horizontal denominator stays separated from zero. The same small differences remain valid when the full trajectory is evaluated at variable \((Q,\eta)\): use its one-sided endpoint localization from the EB proof, with early additional error \(O(\theta^{n-j})\), late additional error \(O(\theta^j)\). In the middle, evaluating the full trajectory and its slopes on its own reference endpoints changes them by \(O(\theta^j+\theta^{n-j})\). All constants are uniform in the arbitrarily chosen partial/full compatible references.

## 2. Canonical endpoint vectors and aggregate approximation

Keep the first \(\ell\) aperture factors in a function of \(\eta\) evaluated on the canonical prefix path, and the last \(\ell\) in a function of \(Q\) evaluated on the canonical suffix path. Split the exact horizontal half-density product, where \(H_j\) is the transition \(j\to j+1\), into the early outgoing factors \(0\le j<\ell\), the late incoming factors \(n-\ell\le j<n\), and the remaining middle factors. The first late incoming transition has the same \(O(\theta^{\ell-1})\) comparison scale as the late aperture factors. Evaluate the early and late factors on those respective canonical paths/slopes and keep the remaining middle factors as real scalar values along the full word's reference. For apertures in the middle, likewise use their full reference scalar values. Include the two canonical pure phases of §1 in the endpoint vectors, with the remaining common unit constant in the full word scalar. Use fixed endpoint cutoffs covering the common support projections and supported in the common smaller domains (the first/last retained aperture itself forces vanishing outside those projections). This gives a deliberately factorized sampled matrix
\[
                         R_w^{\rm can}=\alpha_w u_l v_e^*   \tag{5}
\]
for each word; all finite-grid input/output representatives are original, and the complex conjugation convention in \(v_e\) is chosen to yield the canonical input phase in the matrix entries. The scalar includes the finite entry normalization \(N^{-1/2}\) and the reference middle mark and half-density factors. The rank-one endpoint vectors depend **only** on the first or last \(L\) symbols, never the intervening word. They need not be normalized yet; if they vanish the corresponding matrix is zero. Reference comparison (3) ensures that normalization of small endpoint amplitudes is never used in estimating the approximation itself.

We detail the summed relative error rather than estimate each word separately. At early date \(j<\ell\), the change of local aperture value from the true full mixed trajectory to the canonical early one, and its first output-position derivative difference, is bounded by \(e_j=C(\theta^{L-1-j}+\theta^{n-j})\). At late date \(j>n-\ell\), the analogous bound is \(C(\theta^{j-(r-L)}+\theta^j)\). At middle dates, where it is replaced by the reference scalar, the bound is \(C(\theta^j+\theta^{n-j})\). In particular \(\sum_j e_j=O(\theta^{\ell-1})\), with constants uniform in the words. The same bounds apply to the changes in the logarithms of the respective horizontal factors by §1, so their total half-density ratio and its first output derivative differ from identity by \(O(\theta^{\ell-1})\). First output derivatives of the actual or modified aperture factors are bounded by \(v_j=C\theta^{n-j}\) in the retained late block and the full trajectory, zero for the canonical early and middle factors; for late canonical path derivatives use the one-sided estimate with its own final endpoint, which has the identical distance \(n-j\). Thus \(\sum_j v_j=O(1)\). Reference-dependent changes never require division by a vanishing aperture.

At a fixed actual physical initial point along the full mixed trajectory, put \(g_{a,j}=\chi_a(x_j)+e_j\). The exact square partition gives \(\sum_a g_{a,j}^2\le1+C e_j\). Telescope the true product against its changed product, majorizing by \(\sum_j e_j\prod_{i\ne j}g_{a_i,i}\); its derivative is bounded by those terms and \(\sum_{j\ne k}e_jv_k\prod_{i\ne j,k}g_{a_i,i}\). Weighted Cauchy and the full alphabet sum give fixed bounds after any one or two omission dates, since \(\prod_i(1+Ce_i)\) is uniformly bounded. Exactly as in the lossless EB proof, combining with the relative half-density factor and the residual quantum phases (4) gives an aggregate squared error majorant, after dividing out the true half-density, of order
\[
        d_{L,n}^2,\qquad d_{L,n}=\theta^{\ell-1}+N\theta^{L-1}+N5.5^{-n}.  \tag{6}
\]
Both value and first output derivative have this bound: the pure original/canonical phase comparison is made after removing the canonical row and column phases, whose derivative discrepancy is the small quantity in (4), not the large original phase derivative. Endpoint cutoffs cause only fixed derivative costs. The summation is over all words compatible with the physical initial point, bounded by the unrestricted label sum. The exact reciprocal horizontal Jacobian converts each squared-error endpoint integral to the initial position integral; for each physical initial point and word there is at most one copy, and its actual torus trajectory is independent of the chosen reference. Applying the same sampled Sobolev inequality in the output coordinate, and summing the original input momentum columns, yields
\[
                     \sum_w\|L_w-R_w^{\rm can}\|_{\rm HS}^2
                                       \le CN d_{L,n}^2.    \tag{7}
\]
Thus by choosing the fixed \(C_1\) sufficiently large and \(r>2L\), (7) can be made smaller than any prescribed fixed inverse power, e.g. \(N^{-10}\). In contrast the actual-to-leading aggregate WKB error is only \(O(r/\sqrt N)\) in HS stack norm; this is sufficient for the channel comparison, but we will compare the scalar weights in (5) to the **leading** matrices, not to the actual word norms, to obtain an absolutely small total weight error. This distinction avoids losing a factor \(\sqrt N\).

## 3. Exact limiting factorization of the endpoint weights by classical mixing

Normalize each nonzero endpoint vector in (5) to \(\widehat u_l,\widehat v_e\); choose arbitrary unit vectors for zero endpoint vectors. Let
\[
 W_{e,l}=\sum_{w:\,\text{prefix }e,\text{suffix }l}
                         \|R_w^{\rm can}\|_{\rm HS}^2 .     \tag{8}
\]
Then the canonical rank-one channel, with no normalization needed on individual word scalars, is
\[
                 \Psi^{\rm can}(X)=\sum_{e,l}W_{e,l}
                        \langle\widehat v_e,X\widehat v_e\rangle
                            |\widehat u_l\rangle\langle\widehat u_l|.
\]
Weights of zero vectors are zero by definition. We next identify the entire matrix of weights in ordinary absolute \(\ell^1\) over prefix/suffix pairs, not just fixed test functions of the endpoint variables.

The leading normalized matrix values give \(\|L_w\|_{\rm HS}^2=N^{-1}\sum_{i,j}|a_{w,0}(q_i,\eta_j)|^2\). The moving nuclear theorem's joint smooth compact endpoint symbol bounds, without the oscillatory phase, permit normalized double Riemann quadrature to any prescribed inverse power per word by high fixed Fourier order. The total number of full words is at most \(N^{C_*\log|\mathcal A|}\), still a fixed polynomial; choose the quadrature order sufficiently large once to make its total error arbitrarily small. For a feasible word change the endpoint output coordinate to its initial position through the positive horizontal Jacobian. The resulting exact continuous amplitude-square integral is
\[
                   N\int_{\mathbb T^2}\prod_{j=0}^{r-1}
                                         \chi_{a_j}(F^j z)^2\,dz.  \tag{9}
\]
For any physical initial point satisfying all support values, the marked local deck transitions are uniquely determined, and its actual mixed endpoint lies in the single word chart; conversely nonzero mixed amplitude gives that same path. Thus change of variables counts the whole physical nonzero product exactly once. Impossible words have zero on both sides. The large-support-free auxiliary endpoint cutoffs preserve all nonzero values as before. In particular summing (9) over all labels yields exactly \(N\), by the square partition. Hence the aggregate squared norms of the leading matrices are \(N+o(1)\). Cauchy--Schwarz and (7) now give total weight error
\[
 \sum_w\left|\|R_w^{\rm can}\|_{\rm HS}^2-\|L_w\|_{\rm HS}^2\right|
 \le\left(\sqrt{\sum_w\|R_w^{\rm can}\|_{\rm HS}^2}
                 +\sqrt{\sum_w\|L_w\|_{\rm HS}^2}\right)
                          \left(\sum_w\|R_w^{\rm can}-L_w\|_{\rm HS}^2\right)^{1/2}
                                     =o(1),                 \tag{10}
\]
and smaller than a fixed inverse power if desired. This is why the classical weights are compared to principal WKB matrices with high-accuracy rank split; (6) of the EB theorem alone would not give (10) with the actual word matrices.

For each prefix \(e=(a_0,\ldots,a_{L-1})\), put \(f_e(z)=\prod_{j=0}^{L-1}\chi_{a_j}(F^j z)^2\), and define \(g_l\) analogously from the suffix word, indexed from zero. Summing over the middle labels in (9) uses the **exact square partition**, yielding
\[
     W_{e,l} = N\int f_e(z)g_l(F^{r-L}z)\,dz+\text{errors},
                    \qquad\sum_{e,l}|\text{errors}|=o(1).   \tag{11}
\]
The sum bounds follow from the preceding total quadrature and rank-weight comparison, even if an endpoint vector is zero. The functions \(f_e,g_l\) are smooth with their fixed Hölder norms at most \(C e^{C L}\) uniformly in the word, by the product rule and bounded smooth map derivatives, using \(0\le\chi_a^2\le1\). The actual invariant area has an exponential Hölder correlation bound from its fixed mixing Anosov Markov Gibbs transfer (the maintained actual weighted periodic/mixing framework), so
\[
 \left|\int f_e(z)g_l(F^{r-L}z)\,dz - \mu_e\mu_l\right|
          \le C e^{-c(r-L)}e^{C L},\quad
             \mu_e=\int f_e,\ \mu_l=\int g_l.             \tag{12}
\]
The number of prefix/suffix pairs is at most \(|\mathcal A|^{2L}\). Having fixed \(C_1\) large enough for (7), choose the total duration \(r=C_*\log N\) with \(C_*\) sufficiently large that the right side of (12) times \(N|\mathcal A|^{2L}\) is smaller than any desired fixed inverse power, while \(r>2L\). This is a fixed-symbol classical exponential mixing estimate with explicitly polynomial test-norm cost and a longer fixed logarithmic gap; it is not invoking Planck-scale mixing with a hidden uniform constant. Equations (11),(12) give the full endpoint weight factorization
\[
                   \sum_{e,l}|W_{e,l}-N\mu_e\mu_l|=O(N^{-2})  \tag{13}
\]
with ample freedom to increase the fixed constants. Notice \(\sum_e\mu_e=\sum_l\mu_l=1\) by the exact square partition. If a canonical endpoint vector is zero, its actual \(W\)-row or column is zero, so (13) also rigorously bounds the total classical mass attached to such arbitrarily assigned unit vectors; no division by a tiny weight or unsupported uniform relative estimate is used.

## 4. Replacement channel, exact bistochasticity, and the traceless gap

Use the aggregate actual principal WKB error of the lossless EB theorem, \(O(r/\sqrt N)\) in HS stack norm, and (7). The actual local-word Kraus operators and the canonical rank-one word matrices thus have both column and row differences of operator norm \(O(r/\sqrt N)\), with uniformly bounded row/column norms. The same explicit Stinespring telescope and tensor row/column Cauchy--Schwarz bounds in that theorem give
\[
   \|\Phi_{\rm loc}^r-\Psi^{\rm can}\|_\diamond+
   \|\Phi_{\rm loc}^r-\Psi^{\rm can}\|_{\rm HS\to HS}
                                 =O((\log N)/\sqrt N).
\]
The small exact bistochastic completion changes its logarithmic power by \(O(rh)\) in both norms. Define
\[
       E=N\sum_e\mu_e|\widehat v_e\rangle\langle\widehat v_e|,
         \quad \rho=\sum_l\mu_l|\widehat u_l\rangle\langle\widehat u_l|,
         \quad \mathcal T(X)=\operatorname{Tr}(EX)\rho.
\]
Here \(E\ge0,\rho\ge0,\operatorname{Tr}E=N,\operatorname{Tr}\rho=1\). The total endpoint-weight error (13) bounds both induced HS and diamond operator norm differences between \(\Psi^{\rm can}\) and \(\mathcal T\): each normalized measurement-and-preparation rank-one map has each of these norms exactly one. Consequently, writing \(\delta_N=O((\log N)/\sqrt N)\), the actual bistochastic \(\Phi_N^r\) is within \(\delta_N\) of this replacement map in both norms.

Exact trace preservation, tested on arbitrary density matrices, gives \(\|E-I\|\le\delta_N\), since \(\operatorname{Tr}\mathcal T(X)=\operatorname{Tr}(EX)\). Exact unitality tested on \(I/N\) gives \(\|\rho-I/N\|_1\le\delta_N\), since \(\mathcal T(I/N)=\rho\). Thus the replacement map is within \(2\delta_N\) in diamond norm of exact depolarization by splitting the functional and output-state differences; this proves the first part of (1). The independent induced HS comparison supplies sharper Hilbert--Schmidt normalization than the trace-norm inequality alone: apply \(\Phi_N^r-\mathcal T\) to \(I/\sqrt N\), and its Hilbert--Schmidt adjoint to the same vector, using exact unitality and trace preservation. Since \(\mathcal T(I/\sqrt N)=\sqrt N\rho\) and \(\mathcal T^*(I/\sqrt N)=E/\sqrt N\),
\[
        \|\rho-I/N\|_{\rm HS}\le\delta_N/\sqrt N,
               \qquad \|E-I\|_{\rm HS}\le\sqrt N\delta_N.
\]
For traceless inputs its induced HS norm is therefore at most
\[
           \|E-I\|_{\rm HS}\|\rho\|_{\rm HS}
                  \le \delta_N(1+\delta_N)=O(\delta_N).
\]
The actual map preserves trace and identity exactly, hence its difference from \(\mathcal D_N\) vanishes on identity and is controlled on the orthogonal traceless subspace by this estimate plus \(\delta_N\). This proves the second claim of (1) at the same \(O((\log N)/\sqrt N)\) rate, without incorrectly using a dimension-free conversion from diamond to HS norm. Since \(\Phi_N\) commutes with \(\mathcal D_N\) by bistochasticity, repeated logarithmic blocks give arbitrary inverse polynomial power convergence on the entire traceless subspace, and the spectral radius on that subspace is bounded by the \(r\)-th root of the HS norm estimate, proving (2).

The preserved scalar direction and the elimination of exceptional traceless directions are conclusions about the actual normalized measured collision channel. The unmeasured adjoint quantum map retains its invariant spectral-projector algebra and is not equal to this channel. A signed unmarked Heisenberg pair-sum or orbit-complement comparison would require additional work; no conclusion on \(V_N\), full Sine2 or implicit W6 coefficients is asserted.
