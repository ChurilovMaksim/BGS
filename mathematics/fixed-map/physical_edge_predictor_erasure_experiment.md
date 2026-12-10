# The optimized predictor matrix and the limiting one-erasure experiment

**BGS-TRACE-423 (scoped).**

Use the continuous area labels, the native physical tent state \(P_x=P_{q_N(x)}\), actual \(F=F_\tau\), \(Y=F^j x\), and critical clocks of [the Gaussian prediction threshold](physical_edge_predictive_gaussian_cutoff.md). Write \(p=\mathcal N(t)\), \(\langle f\rangle=\int fdx\), \(\mathrm{tr}_N=N^{-1}\operatorname{Tr}\). A single quantum preparation is considered; no unknown random symbol is disclosed to the measurement. The statements below also have their natural subcritical/supercritical limits \(p=0,1\).

## Exact finite optimizer, without a projectivity assumption

For bounded real \(f\) and any \(N,j\) define the **actual finite predictor matrix**
\[
       T_f=N\int f(F^j x)P_x dx .
\]
This is the positive unital torus quantization of the exact **cell averages** of the transported symbol: \(T_1=I\) since \(\int P_xdx=I/N\). In particular \(\|T_f\|\le\|f\|_\infty\). It is generally **not** \(U^{-j}f(E)U^j\): the latter's spectrum does not change with \(j\).

Let \(M(dy)\) be any measurement whose clipped prediction is its real outcome \(y\). With \(B=\int yM(dy)\), \(C=\int y^2M(dy)\), expand the mean loss:
\[
    \mathrm{Risk}(M)=\langle f^2\rangle-2\mathrm{tr}_N(T_fB)+\mathrm{tr}_N C.
\]
If \(T_fe_i=t_i e_i\), the positive coupling
\(N^{-1}\langle e_i,M(dy)e_i\rangle\) has marginals the empirical law of \(T_f\) and the true distribution of estimated \(y\) under the prior. It gives the exact identity
\[
  \mathrm{Risk}(M)=\langle f^2\rangle-\mathrm{tr}_N(T_f^2)
                              + {\mathbb E}_{\rm coupling}|t_i-y|^2.            \tag{1}
\]
The projective measurement of \(T_f\) attains zero last term. Thus \(R_{N,j}=\langle f^2\rangle-\mathrm{tr}_N(T_f^2)\); this is also the maximally mixed-prior special case of the Bayesian quadratic estimator (compare [Personick, IEEE Trans. Information Theory 17 (1971), 240–246](https://doi.org/10.1109/TIT.1971.1054643)). The elementary proof is included, not a novelty claim for finite quadratic optimization.

The actual covariant initial measurement with the classical stopping decoder in the threshold proof is asymptotically attaining. With probability \(1-p+o(1)\) it tracks \(Y\) to \(o(1)\) in distance; with probability \(p+o(1)\) it outputs the single erasure flag and predicts \(\langle f\rangle\). Both branches have asymptotically the ordinary marginal law of \(Y\), in the weak fixed-test sense, by (8) of that note. Thus for every bounded continuous \(f\), and in fact each bounded measurable \(f\) by continuous \(L^2\) approximation as below,
\[
   \nu_{T_f}\ \longrightarrow\ (1-p)\,(f_*dx)+p\,\delta_{\langle f\rangle}
                                      \quad\text{in } W_2.                     \tag{2}
\]
Indeed (1) couples the true spectrum to the law of decoding outputs with cost tending to zero. Alternatively, the elementary inequality \(\mathrm{tr}_N T_{f-g}^2\le\langle(f-g)^2\rangle\) follows from (1) and nonnegative minimum risk, and the eigenvalue squared transport bound by the Hilbert–Schmidt difference then handles measurable functions. One can avoid any eigenvalue perturbation theorem: predict \(f\) with the decoder for an \(L^2\)-close continuous \(g\); its risk is close by the triangle inequality and so is the candidate limit output law. Apply (1), first taking \(N\to\infty\), then the approximation error to zero.

For a fixed finite collection of continuous real scores, there is more than marginal convergence. Let \(V\) be the isometry \((V\psi)_y=N^{-1/2}\langle v_y,\psi\rangle\) of the native POVM into grid outcome space. Write \(\widehat f(y)\) for its classical stopped estimate and \(M_{\widehat f}\) for multiplication. From (1) or its trace expansion,
\[
  \|VT_f-M_{\widehat f}V\|_{2,N}^2
     =\mathrm{Risk}(\widehat f)-R_{N,j}(f)\longrightarrow0,
\]
where the rectangular Hilbert–Schmidt norm is divided by \(\sqrt N\). The stop flag is common to **all** scores. Telescoping through each fixed product, using the uniform sup-norm bounds, gives for any fixed ordered word
\[
 \mathrm{tr}_N(T_{f_1}\cdots T_{f_d})
       \longrightarrow (1-p)\int f_1\cdots f_d\,dx+
                               p\prod_{i=1}^d\langle f_i\rangle.              \tag{3}
\]
Here \(\mathrm{tr}_N(V^*M_gV)\) averages \(g\) under the actual POVM output law, uniform on the \(N^2\) grid by the prior \(I/N\). Equation (3) also holds for bounded Borel scores by uniformly bounded continuous \(L^2\) approximation, since \(\|T_f-T_g\|_{2,N}\le\|f-g\|_2\). The commutators vanish in normalized Hilbert–Schmidt norm by the common multiplication intertwiner (or degree-four words); this is not an operator-norm theorem. Nor is the limiting map multiplicative: the erasure branch assigns \(\langle fg\rangle\) to the single symbol \(fg\), which need not equal \(\langle f\rangle\langle g\rangle\).

## Reversible statistical reduction for every fixed finite target partition

Take a fixed finite **deterministic** Borel partition \(B_i\) of the target torus, with \(s_i=dx(B_i)>0\). Source symbol \(i\) means \(Y\in B_i\); by area invariance its prior is \(s_i\) for every \(j\). The physical experiments are the conditional density matrices
\[
               \rho_i=s_i^{-1}\int_{\{Y\in B_i\}}P_xdx.
\]
Compare with a classical erasure experiment: input \(i\) is output unchanged with probability \(1-p\) and as a common symbol \(\perp\) with probability \(p\). There are classical-to-quantum and quantum-to-classical channels such that both simulation errors tend to zero in prior-weighted trace norm (ordinary total variation for classical outputs, equivalently half their \(\ell^1\) difference). Fixed positive \(s_i\) and a finite number of them give per-input convergence too. This is not a uniform-in-partition comparison of the full continuous target.

For the forward simulation use the actual stopped tentative estimate from the threshold proof. On its high-expansion set \(A\) it reports \(\perp\) except on a set of joint probability \(o(1)\); on the complement, except on such a set, its reconstructed point is within \(o(1)\) of \(Y\). Equation (8) at \(D=I\) gives \(\mathbb P(A,Y\in B_i)=p s_i+o(1)\). For cells with zero-area boundary, label the reconstructed point by its cell. For an arbitrary fixed finite Borel partition choose disjoint compact cores \(K_i\subset B_i\) with omitted total mass \(<\varepsilon\), then classify by nearest core in the nonerased branch. Distinct nonempty compact cores have a positive mutual separation. Continuity of the reconstruction error and stationarity of \(Y\) thus give total additional misclassification at most \(\varepsilon+o(1)\). A diagonal choice \(\varepsilon\downarrow0\) slowly yields the claimed single sequence of admissible readouts. An arbitrary rule on ties or absent cores is harmless.

For the reverse simulation set \(Q_i^L=\int_{A^c,Y\in B_i}P_x\,d\mathfrak m\) and \(Q^H=\int_A P_x\,d\mathfrak m\), with the coding convention of the threshold proof. For a received \(i\), prepare \(Q_i^L/\operatorname{Tr}Q_i^L\); for received \(\perp\), prepare \(Q^H/\operatorname{Tr}Q^H\). Give zero-weight exceptional cases any state. Eq. (8) with \(u={\bf1}_{B_i}\) gives
\[
 \left\|\int_{A,Y\in B_i}P_x\,d\mathfrak m-s_iQ^H\right\|_1=o(1),
 \qquad
 \operatorname{Tr}Q_i^L=(1-p)s_i+o(1),\quad\operatorname{Tr}Q^H=p+o(1).
\]
Using positivity and summing the errors for the finitely many \(i\) proves the reverse approximation in trace norm. At \(p=0\) one may simply prepare the appropriate physical conditional state from a nonerased label; at \(p=1\) prepare \(I/N\) on the erasure. Hence no fixed finite bounded-loss decision task can distinguish the two experiments asymptotically. This does not claim that a randomly generated detector letter can be predicted on the nonerased branch; the conclusion concerns a deterministic target partition. It does not construct an erasure channel for unknown quantum input states, or make a claim about Floquet spectra.
