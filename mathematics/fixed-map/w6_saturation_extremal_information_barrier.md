# Sharp extremal obstruction after the exact W6 factorial and saturation theorems

**Registry:** BGS-TRACE-1883. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Nonnative extremal comparison, not a counterexample to the fixed-map conjecture.** Use the actual literal \(N=41^n\) physical \(U_N\), \(\tau=10^{-80}\), geometric primitive library \(T_{\gamma,N}\), actual fixed half-pressure \(P>0\), \(q=\lfloor\log N/P\rfloor\), and the protected true pressure prefix \(p_m=\operatorname{Tr}U_N^m\) for \(m<q\). Let \(r=e^{-\theta/N}\), any fixed \(\theta>0\). Define for a spectrum \(V\)
\[
 \mathcal E_\theta(V)=\|\log\det(I-r e^{ix}V)\|_{L^2(dx/(2\pi))}^2
       =\sum_{m\ge1}\frac{r^{2m}}{m^2}|\operatorname{Tr}V^m|^2 ,
 \qquad
 \mathcal V_w(V)=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}V^m|^2
\]
where the complex logarithm is the analytic branch vanishing at zero and the prescribed pinned weight is \(w(t)=16(1-4|t-3/2|)_+^2\).

**Theorem.** Every \(N\)-dimensional unitary with exactly this native pressure prefix has
\[
  \mathcal E_\theta(V)\ll_\theta \frac{N^2}{q^2},\qquad
  \mathcal V_w(V)\ll \frac{N}{q}.                                            \tag{1}
\]
Both powers are **simultaneously attained, to constant factors**, even within the following much smaller explicitly nonnative class: exact W6 primitive rephasings
\(T_\gamma\mapsto\eta_\gamma T_\gamma\), \(|\eta_\gamma|=1\), \(\eta_\gamma=1\) for every \(d_\gamma<q\), having the exact finite monic unitary spectral determinant, same actual determinant phase, simple spectrum, exact pressure prefix, same entire equal-geometric-primitive multiplicity-matched sectors, all the same true moduli and pressure mass data, and the same **numerical** marked repeat bounds of TRACE-1223 §5. In particular there are such \(V_N^{\rm big}\) with
\[
 \mathcal E_\theta(V_N^{\rm big})\asymp_\theta N^2/q^2,\qquad
 \mathcal V_w(V_N^{\rm big})\asymp N/q.                                      \tag{2}
\]
For their exact rephased primitive-ground field \(F^{\rm big}(z)=\sum_\gamma \eta_\gamma\alpha_\gamma z^{d_\gamma}\), the actual Planck log moment has
\[
 \|F^{\rm big}(r\cdot)\|_2^2\asymp_\theta N^2/q^2,\qquad
 \|F^{\rm big}(r\cdot)\|_4^4\gg_\theta N^4/q^4 .
\]
Thus the weak harmonic and stronger growing-transport moment hypotheses of TRACE-1868 fail by polynomial scales for this nonnative comparison. The previously proved TRACE-1223 \(V_N^{\rm small}\) instead has canonical statistic tending to zero. **Both** comparison classes obey the full relative factorial formula of TRACE-1879 with the identical deterministic Gram form, the evaluated reciprocal lattice and thin-slit limits, and the exact large-field and full saturation-front conclusions proved from it. These are precisely the conclusions controlled by the unchanged diagonal library and numerical signed same-orbit blocks; the count field in each formula is that of its own spectrum. We do not assert identical off-lattice count characteristic functions or identical unnormalized orbit products.

This extends the earlier zero-canonical rephasing obstruction to the **sharp maximal orders** permitted by the whole protected prefix, with preservation of the newer evaluated all-order W6 product responses. In particular **those responses, numerical all-clock contractions, and exact finite-polynomial closure cannot alone enforce an improvement by even an unbounded factor of the worst-case Planck logarithmic variance or canonical positive energy.** The true cross-primitive physical action relations, including native auxiliary-dimension identities (not merely their numerical upper caps), are not preserved. No assertion is made that the actual physical model attains these upper orders.

## 1. Universal optimal-scale upper bounds from the true prefix

TRACE-632, C4 and TRACE-1223 §2 give \(|p_m|\le C e^{Pm}\) uniformly \(m<q\), and thus \(\sum_{1\le m<q}|p_m|/N\le C'\). In this argument every other spectrum is merely unitary. Let \(K_J(t)=\sum_{|m|\le J}(1-|m|/(J+1))e^{imt}=|\sum_{j=0}^J e^{ijt}|^2/(J+1)\) be the nonnegative Fejér kernel, with \(K_J(0)=J+1\) and
\[
 K_J(t)\le\min(J+1,C/[(J+1)\operatorname{dist}(t,2\pi\mathbb Z)^2]).
\]
For the eigenangles \(\phi_i\), the convolution \(\sum_i K_{q-1}(t-\phi_i)\) is bounded by \(N+2\sum_{1\le m<q}|p_m|\ll N\). On the arc \(|t-\phi_i|\le1/q\), the sine quotient is at least \(c q\). Consequently every arc of length \(1/q\) contains \(\ll N/q\) levels, **including multiplicity**.

For any center angle \(\phi_i\), split the circle into successive shells of width \(1/q\), at most two arcs per shell. The kernel bound now gives
\[
 \sum_j K_{2q}(\phi_i-\phi_j)\ll \sum_{\nu\ge0}(N/q)\,q/(1+\nu^2)\ll N.
\]
At every integer translate \(b\), expand the finite Fourier sum
\[
 \sum_{|m-b|\le2q}\Big(1-\frac{|m-b|}{2q+1}\Big)|\operatorname{Tr}V^m|^2
    =\sum_{i,j}e^{ib(\phi_i-\phi_j)}K_{2q}(\phi_i-\phi_j)\ll N^2,
\]
taking absolute values only on the right. On \(|m-b|\le q\) each positive weight is at least \(1/2\). Thus any block of at most \(q\) consecutive frequencies has squared trace sum \(O(N^2)\), **uniformly** in its translate, without an assumed pair law or simple spectrum.

Below \(q\), \(\sum_{m<q}e^{2Pm}/m^2\ll N^2/q^2\): split at \(q/2\), sum the upper geometric tail with \(m^{-2}\ll q^{-2}\), and bound the lower half by \(O(e^{Pq})\). Above \(q\), divide into consecutive \(q\)-blocks, bound each unweighted squared sum by \(C N^2\), and sum \(1/(\nu q)^2\) for \(\nu\ge1\). This proves the energy bound uniformly for all radial \(r\le1\) in the coefficient formula (the use here is interior \(r<1\)). A fixed-width canonical band \(m\asymp N\) intersects \(O(N/q)\) such blocks, giving (1).

## 2. Positive trigonometric density and a sparse grid with exact target moments

Fix \(K\) sufficiently large for TRACE-1223 §§1,5, write \(Q=q+K\), and prescribe
\[
 t_0=1,\quad t_m=p_m/N\ (1\le m<q),\quad t_m=0\ (q\le m<Q),
 \quad t_{-m}=\overline{t_m}.
\]
Use the **already proved positive representing density** \(f_N\) of TRACE-1223 §2: with normalized angular measure, \(0<\epsilon_K\le f_N\le C_K\), and \(\int e^{imx} f_N(x)dx/(2\pi)=t_m\) for all \(|m|<Q\). That source derives the Toeplitz positivity (row sum \(<.8\)), finite quadrature and positively regularized measure also for these fixed extra zero moments. We only need its uniform lower/upper density bounds and the exact moments; no new use of its dense-segment zero-canonical conclusion.

Choose integer \(J=\lceil C_* Q\rceil\) with a large fixed \(C_*\). Convolve \(f_N\) with \(K_J\) to obtain the real trigonometric polynomial \(f^{(0)}\) of degree \(J\), still between \(\epsilon_K\) and \(C_K\) and with \(m\)th moment \((1-m/(J+1))t_m\). Restore the lost prescribed moments by adding
\[
 g(x)=2\Re \sum_{1\le m<Q}\frac{m}{J+1}t_m e^{-imx}.
\]
By the bounded prefix \(\ell^1\) norm, \(\|g\|_\infty\le C Q/(J+1)\le\epsilon_K/2\) for suitably large **fixed** \(C_*\). Thus \(f=f^{(0)}+g\) has all desired moments, degree \(J\), and \(0<c_K\le f\le C'_K\). Put \(M=2(J+Q)+1\asymp_K q\), grid centers \(a_j=2\pi j/M\), \(0\le j<M\), and weights \(w_j=f(a_j)/M\). Exact root-of-unity orthogonality integrates all frequencies of \(e^{imx} f(x)\), \(|m|<Q\), without aliasing since their absolute frequencies are \(<M\). Hence
\[
 \sum_j w_j=1,\qquad c_K/M\le w_j\le C_K/M,\qquad
 \sum_j w_j e^{im a_j}=t_m\quad(|m|<Q).
\]

Round \(Nw_j\) to integer occupancies \(n_j\) with total \(N\) and \(|n_j-Nw_j|\le1\) (floor then distribute the remaining units among largest fractional parts). All occupancies are between \(c_K N/M\) and \(C_K N/M\) for sufficiently large \(N\). The desired spectrum will use \(n_j\) distinct levels in a tiny interval about a corrected center \(a_j+\delta_j\). Choose initial distinct intra-cluster offsets \(\zeta_{j,l}\), with \(\sum_{l\le n_j}\zeta_{j,l}=0\), \(\max|\zeta_{j,l}|\le N^{-10}\); equally spaced offsets inside that tiny centered segment suffice. Across clusters the original spacing is \(2\pi/M\). A common angular shift \(\omega_N\), of magnitude at most \(\pi/N\), makes the initial determinant exactly the native determinant, using an appropriate real lift of its argument.

## 3. Exact correction using only the cluster centers

On the \(M\) real variables \(y_j\), shift every member of cluster \(j\) by \(y_j\). Use the normalized real determinant-lift and divided-moment map
\[
 \Phi(y)
 =\left( \frac1N\sum_{j,l}\big(a_j+\omega_N+\zeta_{j,l}+y_j\big),\
 \Big(\frac{\Re\sum_{j,l}e^{im(a_j+\omega_N+\zeta_{j,l}+y_j)}}{N m},
 \frac{\Im\sum_{j,l}e^{im(a_j+\omega_N+\zeta_{j,l}+y_j)}}{N m}\Big)_{1\le m<Q}\right).
\]
Its target first coordinate is the real value at zero, and its moment coordinates are \((\Re t_m/m,\Im t_m/m)\). The residual vector \(d=\Phi_{\rm target}-\Phi(0)\) has Euclidean norm \(O_K(M/N+\sqrt Q/N)=O_K(Q/N)\): rounding changes each divided moment by at most \(M/(Nm)\), and a common phase/individual displacement changes it by \(O(N^{-1})\) uniformly in \(m\).

At the unshifted exact grid with occupancy weights \(n_j/N\), the Jacobian columns are \(n_j/N\) times \((1,(-\sin ma_j,\cos ma_j)_{1\le m<Q})^\mathsf T\). Its Gram is bounded above and below by constants times \(M^{-1}I\), because \(n_j/N\asymp1/M\) and the equal-grid sine/cosine rows are exactly orthogonal (\(M>2Q\)), with squared lengths \(M\) or \(M/2\). The deviations \(\omega_N+\zeta_{j,l}\) perturb this Jacobian in operator norm by \(O(Q^{3/2}N^{-1}/\sqrt M)=o(M^{-1/2})\), from the per-column sum of squares in \(m\), summed over the \(M\) columns. Therefore the exact Jacobian \(D\Phi(0)=B\) has \(BB^\mathsf T\asymp M^{-1}I\). Its right inverse \(R=B^\mathsf T(BB^\mathsf T)^{-1}\) satisfies
\[
 \|R\|_{2\to2}\ll\sqrt M,\qquad
 \|R\|_{2\to\infty}\ll\sqrt Q
\]
by the Gram bound and the column norm \(O(\sqrt Q/M)\). For arbitrary shifts \(y\),
\(\|D\Phi(y)-B\|_{2\to2}\le C Q^{3/2}\|y\|_\infty/\sqrt M\), using \(|e^{im\delta}-1|\le m|\delta|\).

Apply the contraction mapping theorem to
\(u\mapsto u-\Phi(Ru)+\Phi(0)+d\)
on the real Euclidean ball of radius \(2\|d\|_2\) (if \(d=0\) take the zero correction). Its derivative is \(I-D\Phi(Ru)R\), of norm at most
\(C Q^{3/2}\|Ru\|_\infty \le C Q^3/N=o(1)\).
For large \(N\) this map has Lipschitz norm \(<1/2\), maps the closed ball into itself since its value at zero is \(d\), and fixes some \(u\). Take \(y=Ru\). Thus \(\Phi(y)=\Phi_{\rm target}\) **exactly**, and \(\|y\|_\infty=O(Q^{3/2}/N)=o(1/M)\). The clusters are still separated by at least \(c/M\), every cluster's members remain distinct, and the determinant is unchanged. The resulting comparison \(N\)-unitary (for instance diagonal in the original eigenbasis) has every desired prefix trace, including transition zeros. Its occupancies, tiny internal width, and exact spacing are proved without treating fractional quadrature weights as eigenvalue multiplicities.

## 4. Both sharp lower orders

First collapse the tiny offsets but keep the exact corrected centers \(\psi_j=a_j+\omega_N+y_j\), and write \(P_m=\sum_j n_j e^{im\psi_j}\). The actual simple comparison traces \(p'_m\) satisfy
\[
 |p'_m-P_m|\le N |m| N^{-10}.                                        \tag{3}
\]
Fejér positivity, without any phase cancellation, gives
\[
 N^2+2\sum_{m=1}^{2M}\Big(1-\frac m{2M+1}\Big)|P_m|^2
   =\sum_{j,k}n_j n_k K_{2M}(\psi_j-\psi_k)
   \ge(2M+1)\sum_j n_j^2\ge 2N^2 .
\]
Thus \(\sum_{m\le2M}|P_m|^2\ge N^2/2\); the error (3) is negligible in this norm and hence \(\sum_{m\le2M}|p'_m|^2\gg N^2\). On these clocks \(r^{2m}/m^2\gg_\theta M^{-2}\), since \(M\asymp\log N\). This gives the lower energy in (2).

To isolate the **specified canonical band** center \(b=\lfloor(3/2)N\rfloor\), bandwidth \(H=\lfloor N/12\rfloor\); all \(|m-b|\le H\) are in a fixed region \(w(m/N)\ge c>0\) for large \(N\). In
\[
 \sum_{|m-b|\le H}\Big(1-\frac{|m-b|}{H+1}\Big)|P_m|^2
   =\sum_{j,k}n_j n_k e^{ib(\psi_j-\psi_k)}K_H(\psi_j-\psi_k),
\]
the diagonal is \((H+1)\sum_jn_j^2\gg N^3/M\). The centers have circular separation \(\gg 1/M\), so the kernel's off-diagonal absolute row sums are \(O(M^2/N)\) by the inverse-square kernel bound and \(\sum_{\nu\ge1}\nu^{-2}<\infty\). Using \(2n_j n_k\le n_j^2+n_k^2\) bounds the off-diagonal mass by \(O((M^2/N)\sum n_j^2)=o(N\sum n_j^2)\). The weighted spectral band sum is therefore \(\gg N^3/M\). By (3) the weighted norm difference between \(P_m\) and \(p'_m\) is again negligible. After normalization by \(N^2\) the weighted canonical statistic is \(\gg N/M\), proving (2) with the universal upper already proved.

## 5. Realizing the exact nonnative spectrum on the actual primitive library

Apply TRACE-1223 §§1,3,5 **as a target-realization mechanism**, not its particular small-canonical spectrum construction. Every hypothesis of that recursive construction is met: target \(p'_m=p_m\) for \(m<q\), transition targets \(p'_m=0\) for \(q\le m<q+K\), and \(|p'_m|\le N\) at all later clocks from the exact \(N\)-unitary. The actual primitive side disk radius is \(\gg e^{(P-C/N^2)d}\), the already chosen proper-repeat subtotal \(\ll e^{Cd/N^2}\), and one can choose sufficiently large fixed \(K\) to retain room for the reserve construction for all \(d\ge q+K\). At each \(d\ge q\) the exact residual target after previous repeats is fixed. The biased independent comparison bulk phases in that theorem have this first moment, and zero \(k\)th moments for every integer \(k\ge2\); the reserve disk corrects the remaining first-moment error. Its simultaneous bound, with the actual geometric root characters, holds for all \(d\ge q,\ k\ge2\), with an exponential penalty \(e^{-(\ell_0-.0008)(k-1)d}\) where \(\ell_0=\tfrac12\log(3+2\sqrt2)\), and the short-period primitives are unchanged. The probabilistic reasoning certifies existence of deterministic reassignments period by period; there is no averaging of the physical phases.

The actual W6 determinant factors are rephased by \(\eta_\gamma\). Absolute small-disk convergence and equality of all trace coefficients make their Fredholm product exactly the characteristic polynomial as normalized analytic germs, hence provide its finite polynomial continuation. Matched equal-multiplicity contributions are phase-independent term by term. The modulus of every actual ground eigenvalue, all transverse ratios, exact repeat laws and pressure masses are unchanged. The phase changes do not maintain the exact native same-root identity at other arithmetic dimensions, nor any required signed distinct-primitive action relation.

The same-group square cap needed in TRACE-1879 follows even with these rephased exact trace powers. At \(d<q\) use the true native TRACE-1237 bound. At \(d\ge q\), TRACE-1223 §5 equation (7) for repetition \(k=2\) and mark 1 gives
\(\big|d\sum_{\gamma:d}\eta_\gamma^2\operatorname{Tr}(T_\gamma^2)\big|\le Ce^{-c d}\).
Replacing trace-square-power by \((\operatorname{Tr}T_\gamma)^2\) costs \(Ce^{-c'd}\) in that rooted sum by the unchanged transverse mass; this is exactly the all-clock numerical signed block needed in the factorial theorem. The opposite-sign diagonal and high collisions are unchanged or exponentially small by the same uniform absolute estimates. The rephased primitive-ground sum differs by a uniformly bounded \(H^2\) and \(H^4\) norm from the negative normalized logarithm of its comparison determinant, as in TRACE-1868. The absolute proper-repeat trace mass at clock \(m\) is bounded by \(C\sum_{d\mid m,\ d\le m/2}.415^{m-2d}=O(1)\) from the primitive square mass. After division by \(m\), this is \(O(1/m)\in\ell^2\cap\ell^{4/3}\); Parseval and Hausdorff--Young give the respective radial Hardy norm bounds. The transverse singleton error is exponentially summable. This transfers the energy and Jensen's fourth-moment lower bound to the comparison primitive-ground field.

Finally every ingredient of the recent physical factorial product and saturation proofs was checked: the true trace law to the chosen finite unitary, identical primitive-square mass and orbital count cap, uniform highest-order blocks, identical all-clock signed same-orbit pair cap and positivity/quantization of the comparison count. Thus the comparison inherits the evaluated reference Gram, all-radius uniform relative product, lattice, thin-slit, arbitrarily large field bounds and clipped all-field saturation. These remain true even when its actual trace statistics are at their allowed worst-case orders.

For clarity this is an **information limitation of a precisely specified family of data and arguments**. It does not claim that a physically allowed perturbation, dimension-independent action rephasing, geometric homoclinic constraints, or exact cross-dimensional signed transport identity could realize the clustered comparison. It cannot be used as evidence against actual BGS. It proves that genuinely distinct-orbit phase information beyond the full evaluated scalar-product responses and the existing numerical caps is indispensable if those are the only inputs.
