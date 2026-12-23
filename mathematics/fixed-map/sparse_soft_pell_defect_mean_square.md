# Sparse soft translation defects suppress averaged actual long returns

**Claim:** `BGS-TRACE-1080`.


## Statement and scope

Let \(U_N=K_N M_N\) be the actual zero-boundary kick-cat map at \(N=41^n\) and fixed \(\tau=10^{-80}\). Let \(1\le m\le C N\), for fixed \(C\), let \(\delta\ne0\) be any torus \(N\)-grid translation, and let \(Q_j=M_N^jK_NM_N^{-j}\) for \(0\le j<m\). In the \(j\)-th date write \(Q_j^\delta=D_\delta^*Q_jD_\delta\), with the Weyl translation convention \(K_z=D_z^*K_ND_z\) on the grid (the continuous real \(z\) version is the translated midpoint generator). Choose any dates \(J\subseteq\{0,\ldots,m-1\}\) of cardinality \(L=|J|\to\infty\), however slowly. Independently across \(j\in J\), use \(Q_j^\delta\) with probability \(s_j\in[\epsilon,1-\epsilon]\), \(0<\epsilon<1/2\), and use \(Q_j\) otherwise. Any other date can be left literal or translated deterministically. Let \(U_{\mathrm{mask}}\) be the resulting ordered product followed by \(M_N^m\). Then
\[
  \sup_{\delta,J,s_j}\mathbb E_{\rm mask}|\operatorname{tr}_N U_{\rm mask}|^2=o(1)
\]
uniformly as both \(N,L\to\infty\). The supremum is for a given minimal \(L\) tending to infinity. In particular at the actual Pell clocks \(m=kT\asymp N\) this is a full signed physical product across every date, not selected path mass; the same global displacement can be used at every marked date. The result also holds for the absolute square of the mean trace by Jensen, and for fixed positive absolute moments by boundedness and Hölder. It does not bound the trace with no defects, the trace with all factors translated, a fully deterministic mask, or the statistic at CUE normalization. For \(m=kT\) translating every factor is exact global conjugacy of the actual return and gives exactly the unperturbed trace.

## Uniform relative-kick Haar moments away from the quantum displacement radius

For each fixed nonzero integer \(r\),
\[
 \operatorname{tr}_N\big[(K_N^*K_z)^r\big]\longrightarrow0
 \quad\text{uniformly whenever}\quad
 N\,d(z)\longrightarrow\infty,\qquad
 d(z)=\operatorname{dist}_\infty(z,\mathbb Z^2).                 \tag{1}
\]
The only Hamiltonians here are the literal generator \(g\) and its real translate \(g_z(x)=g(x+z)\). The real classical canonical transformation \(F_z\) of \(K_N^*K_z\) is the corresponding two stages \(g_z\) then \(-g\), each of length \(\tau\) in the mixed-Hamilton--Jacobi convention of the existing complete-deck theorem.

**Two-stage phase.** The actual \(F_z\) has global periodic analytic mixed generating phase \(S_{1,z}\). On a fixed joint complex strip (e.g. \(|\Im x|\le .13,\ |\Im z|\le .01\) with a slightly larger work strip) the short-stage characteristic proof of the complete-deck theorem gives
\[
 S_{1,z}/\tau=g_z-g+E_z,\quad \|E_z\|\le10^{-56},\quad E_0=0.
\]
For explicit size control, throughout both stages the translated symbols have the same finite-support \(\|\nabla g\|<10^{10}\), \(\|D^2g\|<10^{12}\) bounds on the ambient strip of width .20. Their mixed position projection stays within \(10^{-69}\) of its initial position and its derivative within \(10^{-65}\) of the identity on the smaller strips; inversion by contraction preserves the indicated work margin. The momentum offset in the Hamilton--Jacobi equation is \(O(10^{10}|\tau|)\), and comparison of the two PDE time integrals against \(g_z-g\) gives the displayed generous \(10^{-56}\) after division by \(\tau\). At \(z=0\) the second stage exactly retraces the first, so \(S_{1,0}=0\). Cauchy in \(z\) and interpolation on a shortest real lift give \(\|E_z\|\le10^{-52}d(z)\) including all limit directional derivatives at 0. For a coordinate \(i\) with \(|z_i|=d(z)\), the modulus of the coordinate fundamental in \(g_z-g\) is at least \(4|c_{e_i}|d(z)\ge .02 d(z)\) by the literal Fourier coefficients. Thus \(S_{1,z}\) is nonconstant whenever \(z\ne0\). A constant mixed phase is necessary for the identity canonical map, and every maximum/minimum of a periodic mixed phase gives a fixed point. Hence \(F_z\ne\mathrm{Id}\) and \(F_z\) has a fixed point for every nonzero \(z\).

**Real parameters away from zero.** A nonidentity finite-order orientation-preserving smooth map of the torus isotopic to the identity cannot have a fixed point. Indeed average a metric over its cyclic group; the map becomes an isometry. At a fixed point its derivative is a rotation; identity derivative would force a global identity isometry on the connected torus. Thus each fixed point is isolated and nondegenerate of index \(+1\), contradicting Lefschetz number \(1-2+1=0\). Consequently \(F_z^r\) is not the identity for any \(z\ne0\) and any \(r>0\). Real analyticity on the connected torus implies its fixed set has area zero, since locally fixed means vanishing of the analytic displacement in both coordinates, and a positive-area fixed set would force the map to be the identity everywhere. For \(d(z)\ge\eta>0\) the fixed-set sublevel areas tend to zero uniformly in z as the radius tends to zero: if not, take a compactly convergent subsequence of parameters and use uniform continuity of the maps to contradict zero area of the limiting fixed set.

For fixed r, usual fixed-stage Egorov with these translated literal symbols is uniform in \(z\). To see the required trace consequence directly, fix a smooth real square partition \(\sum_i b_i^2=1\) in diameter-\(\ell\) patches. Use its Weyl operators \(B_i\) and \(\sum_i B_i^2=I+O_\ell(N^{-1})\) in operator norm. In the trace write the r-stage operator sandwiched by \(B_i\). If the classical image of the patch under \(F_z^r\) is disjoint from the patch, Egorov and the Weyl product estimate make the sandwich \(O_{\ell,r}(N^{-1})\) in norm, since the product of the principal symbols vanishes. Each other term's normalized trace has absolute value at most \(\operatorname{tr}_N(B_i^2)\). The union of these latter supports lies in a fixed multiple of the \(\ell\)-fixed-set sublevel since \(F_z^r\) is uniformly Lipschitz at fixed r. Their total trace bound tends to its area bound as \(N\to\infty\) at fixed \(\ell\). Now send \(\ell\to0\). This proves the claimed uniform trace decay on \(d(z)\ge\eta\), with no growing-time Egorov assertion.

**Near \(z=0\).** At \(z=0\) each relative two-stage map equals identity exactly. For fixed r, sufficiently small \(d(z)\le\eta_r\) ensures that all repeated relative mixed graphs, including intermediate single-kick stages, are in near-identity projection charts on a fixed smaller complex strip. The allowed \(\eta_r\) may depend on r; no smallness of \(r\tau\) is assumed. The reason is that at \(z=0\) the stages consist only of the identity graph and one fixed near-identity kick graph, and each of the finitely many stage maps and mixed Jacobians is analytic in \(z\). Quantized mixed WKB by the same finite shifts and unitary Duhamel gives
\[
 \operatorname{tr}_N[(K_N^*K_z)^r]
   =N^{-2}\sum_{x\in (N^{-1}\mathbb Z/\mathbb Z)^2}
     a_{r,z}(x)e^{iN S_{r,z}(x)}+O_{r,\tau}(N^{-1}),
\]
with smooth bounded amplitude seminorms and periodic analytic phase. This follows by using the prior stage's transported phase and amplitude as the next stage's data; at fixed r the propagated residual errors add, rather than restart the graph. The trace is the average of all stripped plane-wave columns over their two labels. Both stage generators and every intermediate finite-stage map have uniformly bounded derivatives on the chosen parameter region.

The first variation of the mixed generating phase under composition of near-identity graphs adds: at \(z=0\) the r relative graphs are all identity, so their classical infinitesimal displacements add, and the gradients of their mixed phases are exactly the corresponding first-variation Hamiltonians. Consequently \(\partial_z S_{r,z}|_{z=0}=r\,\partial_z S_{1,z}|_{z=0}\) modulo an x-independent constant, harmless for trace modulus and for phase derivatives. Thus along \(z=d a\), \(\|a\|_\infty=1\), the nonconstant part of \(S_{r,z}/(r\tau d)\) tends in analytic norm to \(a\cdot\nabla g\) plus the \(O(10^{-52})\) differentiated two-stage error. Shrinking \(\eta_r\) if necessary, the remainder is small enough on a fixed strip, uniformly in a, for the explicit frequency-isolating derivative polynomial of the complete-deck theorem. In detail the leading trigonometric phase is supported in \([-9,9]\times[-1,1]\); its \(e_i\) coefficient for \(|a_i|=1\) has modulus at least \(2\pi(.005)\). The polynomial \(D_iP_{e_i}(D)\) isolates that coefficient and has orders 2 through 21 and coefficient sum below \(10^{14}\). Cauchy on a strip of fixed width at least .10 gives a derivative penalty below \(10^{24}\), so the small analytic discrepancy permits one derivative of orders 2 through 21 uniformly bounded below. Compact directional polarization and partitions give the corresponding one-dimensional van der Corput estimate uniformly. The noncentral grid aliases are harmless by repeated integration by parts because \(\nabla S_{r,z}\) is uniformly small on this chosen near-zero parameter region. This proves \(O_{r,\tau}((1+Nd(z))^{-1/21}+N^{-1})\) in the near-zero region. Combine with the away-from-zero argument for (1), and use conjugation for negative r.

## Uniform count of dates inside the quantum displacement radius

Write \(\delta\) on its primitive reduced \(P=41^s\) grid. Its \(S\)-orbit has period \(T_s=5P/41\), as in the Pell orbit calculation. For \(D\ge1\), the number of dates \(j<m\le CN\) with \(N d(S^{-j}\delta)\le D\) is \(O_C(D^2)\), uniformly in \(\delta\). It is zero if \(DP/N<1\). Otherwise the number of nonzero reduced grid points in that box is \(O((DP/N)^2)\); each is visited at most \(\lceil m/T_s\rceil\le C' N/P\) times. This bound uses only distinct orbit positions per period. Thus for any prescribed \(L\) mixture dates, all but \(O_C(L^{1/2})\) satisfy \(N d(S^{-j}\delta)> L^{1/4}\). In particular (1) is uniform on the good dates for every fixed moment.

## Tensor-product soft mask and normalized trace Hölder

On the doubled Hilbert space, of dimension \(N^2\), form
\[
 A_j=(1-s_j)(Q_j\otimes\bar Q_j)
           +s_j(Q_j^\delta\otimes\overline{Q_j^\delta})
\]
on the \(L\) mixture dates, and the corresponding deterministic tensor unitary at other dates. Exact product distributivity and independence give
\[
 \operatorname{tr}_{N^2}\left[
     A_0\cdots A_{m-1}(M_N^m\otimes\overline{M_N^m})\right]
    =\mathbb E_{\rm mask}|\operatorname{tr}_N U_{\rm mask}|^2 .
\]
This is a nonnegative expected square of physical signed traces, not a phase-removed path bound. Pull the first unitary of \(A_j\) to the left. Its relative unitary is, up to \(M^j\) conjugation on the factors, \(Y_{z_j}=C_{z_j}\otimes\overline{C_{z_j}}\), \(C_z=K_N^*K_z\), \(z_j=S^{-j}\delta\). Its nonzero fixed moments are \(|\operatorname{tr}_N(C_{z_j}^r)|^2\), which tend to zero uniformly on good dates. Hence, for fixed positive integer \(k\), on each good date
\[
 \operatorname{tr}_{N^2}|A_j|^{2k}
   =I_k(s_j)+o_{N,L}(1),\qquad
 I_k(s)=\frac{1}{2\pi}\int_{0}^{2\pi}
          (1-4s(1-s)\sin^2(\theta/2))^k\,d\theta.
\]
Uniformity over \(s_j\in[\epsilon,1-\epsilon]\) holds by the finite Laurent polynomial expansion and (1). On other mixture dates every such moment is \(\le1\) by convexity of operator norm. By trace Hölder, with Schatten exponent \(L\) on the mixture dates and operator norm on every intervening unitary, the absolute doubled normalized trace is at most \(\prod_{j\in J}(\operatorname{tr}_{N^2}|A_j|^L)^{1/L}\). The dimensions cancel under this normalization. For \(L\ge2k\), singular values at most one give an upper bound with \(|A_j|^{2k}\) in each factor. Thus
\[
 \limsup_{N,L\to\infty}\mathbb E_{\rm mask}|\operatorname{tr}_N U_{\rm mask}|^2
       \le \sup_{s\in[\epsilon,1-\epsilon]} I_k(s).
\]
Finally \(I_k(s)\le I_k(\epsilon)\to0\) by dominated convergence. This proves the uniform claim. The same proof for the signed mean trace uses the untensored \(Q_j\) and \(C_z\), or follows from Jensen. Zero or bounded number of probabilistic dates do not satisfy the conclusion. In particular the unmarked actual \(q_m\) remains open.


## Fixed number of defects: random orientation in disjoint adjacent pairs

There is a separate mechanism with no defect-count randomness. Take any \(L\to\infty\) disjoint consecutive date pairs \((j,j+1)\), choose independently in each pair **exactly one** date to be translated, with each orientation probability between \(\epsilon\) and \(1-\epsilon\), and allow arbitrary deterministic unitaries at every unpaired date. The doubled mean-square conclusion is unchanged, so there are exactly \(L\) random altered positions (plus any deterministic external choices).

For each pair undo the common \(M^j\) conjugation. With \(z=S^{-j}\delta\) and \(\widetilde K=M K_NM^*\), the two alternatives are \(E_1(z)=K_z\widetilde K\) and \(E_2(z)=K_N\widetilde K_z\), \(\widetilde K_z=D_z^*\widetilde K D_z\) on the grid and the translated midpoint generator off grid. The two-stage leading generator of \(\widetilde K\) in these mixed conventions is \(\tilde g=g\circ S\), as in the actual paired-cusp proof. The relative word \(E_1(z)^*E_2(z)\) is a four-stage near-identity graph at this fixed \(\tau\), with analytic mixed phase
\[
  S^{\rm pair}_{1,z}/\tau=(g-\tilde g)-(g-\tilde g)_z+O(\tau d(z)).
\]
Precisely, on fixed sufficiently small joint work strips use the four short-stage characteristic bounds of the two-kick certificate; for example on width .004 the two original or composed stage symbols are uniformly bounded, and on a smaller strip their first two derivatives are \(10^4,2\cdot10^7\). Complex translations can be allowed on a further fixed smaller product strip. The phase error after dividing by \(\tau\) is at most \(10^{14}\tau\), vanishes at \(z=0\) because the entire relative word is identical there, and hence gains \(d(z)\) by Cauchy in the shift coordinates. The two coordinate fundamentals of \(g-\tilde g\) are the original ones: their preimages \((3,-4)\) and \((-2,3)\) under \(S^\mathsf T\) are outside the support of \(g\). This verifies a uniform nonconstant phase for \(z\ne0\) and its every normalized directional limit as \(z\to0\).

Now repeat (1)'s proof for this relative word. Away from zero, the analytic classical map has a fixed point and cannot be finite order unless it is identity, ruled out by the same fundamentals. Near zero at each fixed r, every intermediate stage is in the small projection chart at \(z=0\), and the phase derivative of the r-th relative power is r times the initial derivative modulo a constant. For the near-zero oscillatory integral no explicit order 21 is required: the compact analytic family \(a\mapsto \partial_a S^{\rm pair}_{1,z}|_{z=0}/\tau\), \(\|a\|_\infty=1\), has those nonzero coordinate fundamentals. At every base point some positive-order directional derivative is nonzero, or analytic continuation would make it constant. Finite open covers and polarization give a uniform finite order and margin, persisting for small d. First-order patches use integration by parts; higher-order patches use van der Corput. Poisson aliases and fixed-stage WKB are as before. Thus all fixed nonzero relative power traces vanish uniformly at \(N d(z)\to\infty\). The starts of the distinct pairs obey the same \(O_C(D^2)\) small-shift count. Contract the adjacent pairs into single factors and apply the doubled normalized trace Hölder argument with exponent \(L\) on the \(L\) paired mixtures. The final statement is a positional randomization at **exactly fixed Hamming count** within the specified pairs, not uniform over all subsets of that count. The literal no-defect return is still not estimated.


## Stronger uniform theorem: arbitrary dates and nonzero translations, arbitrary probabilities with diverging variance

The Pell orbit count can in fact be omitted from suppression, and the probabilities need not stay bounded away from 0/1. This refinement makes separate use of the actual relative operator at the bounded **quantum** translation scale. Let \(z=v/N\) with bounded real v (shortest lift), possibly depending on N with \(v\to v_0\ne0\). For
\[
  W_v(t)=e^{-it N A_0} e^{it N A_{v/N}},\qquad 0\le t\le\tau,
\]
the exact interaction equation is
\[
 W'_v(t)=i\,e^{-itN A_0}\,[N(A_{v/N}-A_0)]\,e^{itN A_0} W_v(t).
\]
Since g has fixed finite support, \(N(A_{v/N}-A_0)=\operatorname{Op}_N(\partial_v g)+O_v(N^{-1})\) in operator norm for bounded v. Fixed-time Egorov for the unshifted generator replaces its interaction conjugate by \(\operatorname{Op}_N[(\partial_vg)\circ\Phi_t]+O_v(N^{-1})\), where \(\Phi_t\) has the interaction-picture flow sign. The finite-torus Weyl product calculus then verifies that \(\operatorname{Op}_N[\exp(i\int_0^t(\partial_vg)\circ\Phi_u\,du)]\) solves this operator ODE with operator-norm residual \(O_v(N^{-1})\); its exact initial operator is I. The exact generator is selfadjoint before multiplication by i, so matrix Duhamel gives
\[
  K_N^*K_{v/N}
    =\operatorname{Op}_N(e^{i H_v})+O_v(N^{-1}),\qquad
  H_v(x)=\int_0^\tau(\partial_vg)(\Phi_t(x))\,dt.              \tag{2}
\]
All errors are uniform when v ranges in a fixed bounded ball. This argument pins the scalar phase as well as the graph and does not rely on choosing mixed generating constants. The phase \(H_v\) is real analytic and
\(H_v=\tau\partial_vg+O(\tau^2|v|)\) in analytic norm on a fixed strip. Uniform literal derivative and short-time displacement bounds used in the two-stage proof make this error, after division by \(\tau|v|\), less than \(10^{-50}\); the two coordinate fundamentals of \(\partial_vg\), at least one of modulus \(\ge2\pi(.005)\|v\|_\infty\), prove nonconstancy for every nonzero v. Fixed powers and normalized traces in (2) therefore converge to those of the phase distribution of \(e^{iH_{v_0}}\) for \(v\to v_0\). This distribution has no atoms: an analytic nonconstant real function on the torus has a null set at each real level, and the inverse image of a circle point is a countable union of those level sets.

It follows that the relative eigenphase measures of \(K_N^*K_z\) have uniformly vanishing mass in shrinking arcs, over **all** nonzero \(N\)-grid translations z. In fact this holds over continuous z with \(Nd(z)\ge c>0\). Given any potentially exceptional sequence, if \(Nd(z)\) is unbounded take a subsequence tending to infinity and use (1) for Haar convergence; otherwise take a bounded shortest-lift \(Nz\to v_0\ne0\) and apply (2). In either case the weak limit is non-atomic. Compactness of arc centers and Portmanteau on every fixed small closed arc imply the required contradiction to a positive mass in a shrinking arc. The same holds for the doubled relative eigenphase law since it is the convolution of the single law with its reflection; alternatively its shrinking-arc mass is at most the single law's largest mass of an arc of the same width.

Now allow an arbitrary number of dates and arbitrary prescribed nonzero shifts \(z_j\) on the \(N\)-grid (or more generally \(N d(z_j)\ge c>0\)), not necessarily from the same orbit. Compare the literal kick with the translated kick at each probabilistic date, allowing common left and right unitary factors and any intervening deterministic unitaries. Independently across probabilistic dates take the translated alternative with probability \(s_j\in[0,1]\). Put
\[
   t_j=s_j(1-s_j),\qquad B=\sum_j t_j.
\]
If \(N\to\infty\) and \(B\to\infty\), then the expected squared normalized physical trace is \(o(1)\), uniformly without any bound on the number of dates. Indeed take Schatten exponent \(p_j=B/t_j\) at each nontrivial doubled mixture, ignore deterministic dates in operator norm, and note \(\sum_{j:t_j>0}1/p_j=1\). For a doubled relative eigenphase \(\theta\), its singular value to exponent \(p_j\) is
\[
 [1-4t_j\sin^2(\theta/2)]^{p_j/2}
      \le \exp[-2B\sin^2(\theta/2)] .
\]
Hence each normalized Schatten moment is at most the same quantity
\[
  \sup_z \int e^{-2B\sin^2(\theta/2)}\,d\nu_{N,z}(\theta)=o(1),
\]
where \(\nu_{N,z}\) is the doubled relative phase law; split the integral at \(|\sin(\theta/2)|=B^{-1/4}\) and use the just-proved uniform absence of shrinking-arc atoms. Multiplying the Hölder powers, which sum to one, and using the exact tensor expansion proves the uniform claim. It applies even when every marked displacement is a single Weyl grid cell, and at arbitrarily sparse marks. No claim follows for an unmodified product or for probabilities with bounded total \(B\).


### Exact sub-grid scaling

The arbitrary-shift theorem extends even to continuous shifts \(z_j\) with \(N d(z_j)\to0\), if their cumulative quadratic effect grows. Define
\[
  \sigma_N(z)=\min(1,N d(z)),\qquad
  B=\sum_j s_j(1-s_j)\,\sigma_N(z_j)^2.
\]
At a continuous translated kick use the exact finite torus operator \(K_z=\exp(i\tau N A_z)\) from the shifted midpoint symbol; no conjugation by a nonexistent fractional-grid Weyl matrix is used. If \(N\to\infty\) and \(B\to\infty\), the same arbitrary-length, arbitrary-surrounding-unitaries mean-square bound \(o(1)\) holds. Probability-zero or zero-displacement sites may be treated deterministically.

It suffices to add the regime \(h=N d(z)\to0\) to the uniform no-atom argument. Write a shortest lift as \(z=d(z)a\), \(\|a\|_\infty=1\). Taylor in the finite support gives
\[
 N(A_z-A_0)=h\,\operatorname{Op}_N(\partial_a g)+O(hd(z))
\]
in operator norm, uniformly in a. In the interaction equation for \(W(t)=e^{-itNA_0}e^{itNA_z}\), divide out h; fixed-time Egorov gives generator \(i h\,\operatorname{Op}_N[(\partial_a g)\circ\Phi_t]+O(hd(z)+h/N)\). Exact unitarity, \(\|W(t)-I\|=O_\tau(h)\), and a single Duhamel expansion imply
\[
 W(\tau)=I+i h\,\operatorname{Op}_N(H_a)
               +O_\tau(h^2+h d(z)+h/N).
\]
For \(h\) sufficiently small this has a principal logarithm. Its real normalized generator satisfies
\[
 \frac{\log W(\tau)}{i h}
     =\operatorname{Op}_N(H_a)+O_\tau(h+d(z)+N^{-1}),
\]
selfadjoint with uniformly bounded norm. Along subsequences \(a\to a_0\) with \(\|a_0\|_\infty=1\), fixed polynomial moments converge by the Weyl product calculus to the distribution of \(H_{a_0}\); uniform boundedness of the spectra then also gives weak convergence. The limit has no atoms by its already proved uniform nonconstant analytic fundamental. If \(\theta,\phi\) are the principal arguments of two relative eigenvalues, their difference has modulus \(O_\tau(h)\), so in this regime
\[
   \frac{|\sin((\theta-\phi)/2)|}{\sigma_N(z)}
       =\frac12\left|\frac{\theta}{h}-\frac{\phi}{h}\right|+o(1)
\]
uniformly over the two eigenvalues. The limiting independent phase-difference distribution has no atom at zero. Both other regimes, finite nonzero \(h\) and \(h\to\infty\), were proved above and \(\sigma_N(z)\) is then bounded below on the subsequence. Thus the doubled relative law of \(X=|\sin(\theta/2)|/\sigma_N(z)\) has uniformly vanishing mass near zero over all \(z\ne0\) on the continuous torus along every \(N\to\infty\). Formally, any counterexample with \(X\le\eta_N\to0\) admits one of those three subsequences; on the \(h\to0\) subsequence the normalized argument convergence and Portmanteau give the contradiction, and on the remaining subsequences the earlier unscaled argument applies.

Choose Schatten exponent \(p_j=B/[s_j(1-s_j)\sigma_N(z_j)^2]\) on every nontrivial mixture, so the reciprocals again sum to one. Each normalized singular-value moment is bounded by the doubled law's integral of \(e^{-2B X^2}\). Splitting at \(X=B^{-1/4}\) shows its uniform \(o(1)\), and multiplying the Hölder powers proves the claim. In particular this exact quadratic budget explains why merely taking individually arbitrarily small continuous shifts does not give a perturbative inference back to the original trace: the theorem needs divergent cumulative budget, not operator-norm closeness of the complete product.
