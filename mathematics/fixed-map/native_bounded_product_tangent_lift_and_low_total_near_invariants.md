# Bounded-product near-pair limit, tangent-lift spectrum and growing low-total pseudoeigenspaces

**Registry:** BGS-TRACE-1267.

**Result and scope.** In the simultaneous near-pair/swap regime with relative Weyl scale \(r\to\infty,\ r/N\to0\) and conjugate center scale \(1/r\), the actual two-copy tensor adjoint has a rigorous fixed-time continuum limit on \(L²(\mathbb T²_\theta\times\mathbb R²_a)\), given by the cotangent lift of the actual deterministic classical map (pullback-state orientation as specified below). This limiting unitary has purely Lebesgue spectrum of countably infinite multiplicity, not just the two permutation modes. It supplies actual growing finite-dimensional **pseudospectral** subspaces in the original tensor low-total aperture, orthogonal to both exact permutation invariants. In particular no dimension-uniform fixed-block singular contraction can hold on the entire complementary low-total aperture. This does NOT rule out a uniform spectral-radius gap of a nonnormal compressed operator, or evaluate the fourth moment at Heisenberg time; the long approximate eigenvectors spread across a growing rescaled footprint, so they do not contradict the localized high-product escape gates. We give concrete logarithmic/polynomial rank and lifetime estimates.

## 1. Exact combined difference and continuum generator

Let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\), \(K_N^{(2)}=(\operatorname{Ad}K_N)^{\otimes2}=\exp(i\tau A_N^{(2)})\). Here \(A_N^{(2)}=N(\operatorname{ad}A_N\otimes I+I\otimes\operatorname{ad}A_N)\) is Hermitian in the normalized matrix tensor Hilbert space. In its ordinary centered Weyl basis use the exact total/relative labels \(w=v_1+v_2,\ u=v_1\), and wavefunction coefficients \(F_{w,u}\). Away from the residue seams, the exact generator action is
\[
 \begin{split}
   (A_N^{(2)}F)_{w,u}=2iN\sum_k g_k\big[&
      \sin(\pi[k,u]/N)(F_{w-k,u-k}-F_{w-k,u})\\
      &+(\sin(\pi[k,u]/N)+\sin(\pi[k,w-u]/N)) F_{w-k,u}\big].
                                                               \tag{1}
 \end{split}
\]
This follows by collecting the two finite shift terms of the exact Weyl commutator, as in the previous double-rescaled proof; midpoint skewness makes the input and output sine factors identical in these directions. The full operator has norm \(\le CN\), including its exact aliases, by the original finite Fourier Hamiltonian norm.

For a smooth function \(f(\theta,a)\) periodic in \(\theta\in\mathbb T²\) and compactly supported in \(a\in\mathbb R²\), write \(f(\theta,a)=\sum_{w\in\mathbb Z²} f_w(a)e(w\cdot\theta)\). Define the actual finite sampling map
\[
              (J_{N,r}f)_{w,u}=r^{-1}f_w(u/r)
\]
on centered integer labels w,u; the factor \(r^{-1}\) is the square root cell volume in the two-dimensional relative coordinate. For \(r\to\infty,\eta=r/N\to0\), with fixed compact supports eventually far from seam, its norm tends to \(\|f\|_{L²}\) by Riemann sums and θ Fourier Parseval. Product (1) tends to the following differential operator in w-Fourier coefficients:
\[
 (Af)_w(a)=2\pi i\sum_k g_k\big(
        [k,w] f_{w-k}(a)-[k,a]\, k\cdot\partial_a f_{w-k}(a)\big).
                                                               \tag{2}
\]
For the first term of (1), \(N\sin(\pi[k,u]/N)=\pi r[k,a]+O(r\eta²|a|³)\) and \(f(a-k/r)-f(a)=-r^{-1}k\cdot\partial_a f+O(r^{-2})\). The second sine sum is \(\pi[k,w]+O(|w|\eta²|a|²+|w|²/N)\) after multiplication by N, by addition identity and Taylor in w/N. Thus for every fixed smooth compact test,
\[
                        \|A_N^{(2)}J_{N,r}f-J_{N,r}Af\|\longrightarrow0 .
\]

In θ coordinates, \(iA\) is exactly the real first-order differential generator
\[
                    iA f=Y(\theta)\cdot\partial_\theta f
                          -[DY(\theta)]^T a\cdot\partial_a f ,
      \quad Y(\theta)=-J\nabla g(\theta)/(2\pi),            \tag{3}
\]
where \(J(q,p)=(-p,q)\) is the Weyl-label convention and the same \([k,v]=k\cdot Jv\) as in (1). Indeed \([k,w]=-Jk\cdot w\), and \(\partial_\theta\) multiplies by \(2\pi i w\); the second coefficient follows from \(D²g=-(2\pi)^2\sum_k g_k e(k\theta)kk^T\) and \(DY=-J D²g/(2\pi)\). This is the pullback generator of the **cotangent lift** of the actual inverse-state kick (the native state convention uses the opposite physical J). In particular its unitary group \(\mathcal K_\infty(t)\) is just pullback by that smooth complete cotangent flow. It preserves product Lebesgue measure, and sends smooth compact-a functions to such functions at every fixed time because the covectors are transformed linearly at each base point. Thus \(d_t\mathcal K_\infty(t)f=i A\mathcal K_\infty(t)f\) rigorously on this dense subspace; no unproved selfadjoint extension assertion about (2) needed.

Similarly the exact bare Weyl permutation \(W_v\mapsto W_{C v}\) induces \(F_{w,u}\mapsto F_{C^{-1}w,C^{-1}u}\) away from the seam (C is the fixed integer label cat of the actual bare map). Its limit \(\mathcal D_\infty f(\theta,a)=f(C^T\theta,C^{-1}a)\) is the cotangent lift pullback of the fixed linear base map. Consequently the combined limiting unitary
\[
                   \mathcal Q_\infty=\mathcal K_\infty(\tau)\mathcal D_\infty
\]
is pullback by the cotangent lift \(\mathscr F^{\rm cot}\) of the actual classical base map in its observable orientation \(\mathscr F=C^T\circ(\text{inverse-state kick})\), an area-preserving analytic Anosov perturbation of the hyperbolic cat (the actual inverse map with consistent ordering). This is not a comparison map chosen for convenience.

For fixed f, Duhamel compares \(\exp(i\tau A_N^{(2)})J_{N,r}f\) and \(J_{N,r}\mathcal K_\infty(\tau)f\) by integrating the just established generator error on \(\mathcal K_\infty(t)f\). The required smooth, compact support and Fourier bounds are uniform throughout this fixed time interval. Use the exact unitary in the finite system to bound the integrated discrepancy. The bare comparison is exact on central input labels and negligible on the smooth Fourier tails. Therefore for every fixed integer m,
\[
          \|Q_N^m J_{N,r}f-J_{N,r}\mathcal Q_\infty^m f\|
                              \longrightarrow0 .           \tag{4}
\]
In particular no growing-time Egorov is used to establish the limiting spectrum.

## 2. Quantitative version on a growing smooth compact family

We detail error control for the use below \(r=\lfloor\sqrt N\rfloor\). For a sufficiently large fixed integer D define the finite seminorm
\[
 \mathfrak p_D(f)=\sum_{|\alpha|\le D}\sum_{w\in\mathbb Z²}
          (1+|w|)^D\sup_a(1+|a|)^D|\partial_a^\alpha f_w(a)|.
\]
It is bounded by a finite collection of weighted real derivatives on compact supports using θ integration by parts; it gives uniform continuum and sampled L² bounds, even if the support grows. Assuming all compact a supports at issue radius \(\le N/(100 C r)\) (the fixed C covers the bare map and fixed short flow), Taylor, summability and Riemann sums above give
\[
 \begin{split}
  |\|J_{N,r}f\|²-\|f\|²|&\le C(r^{-1}+N^{-D/2})\,\mathfrak p_D(f)^2,\\
  \|A_N^{(2)}J_{N,r}f-J_{N,r}Af\|
       &\le C(r^{-1}+\eta²+N^{-1})\,\mathfrak p_D(f),\\
  \| (I-P_R)J_{N,r}f\|&\le C(1+R)^{-D/2}\mathfrak p_D(f).
                                                               \tag{5}
 \end{split}
\]
For completeness the first estimate follows by subdividing the relative plane into cells of side \(1/r\): for \(|f_w|²\) the mean-value bound on its derivative is summable in both a and w with the prescribed weights. The centered truncation in w costs arbitrary available weighted Fourier powers; no a tail is lost when the compact support is as specified. For the generator estimate restrict \(|w|_\infty\le N/10\); all nonzero terms have ordinary centered u,w and finite k, so (1) has no seam. The two Taylor remainders preceding (2) are bounded by \(C(r^{-1}+\eta²+N^{-1})\) times the indicated weighted derivatives, allowing the powers |a|³ and |w|²; weighted lattice summation and r^-1 normalization turn them into the stated norm. Outside this w window the exact norm ≤CN times the sampled tail suffices, and the leading expression (2) has the same negligible weighted tail. The last estimate is direct weighted summation. Raising the fixed D and decreasing the exponent D/2 harmlessly absorbs all dimension factors. The bare map comparison similarly costs \(O(N^{-D/2}\mathfrak p_D(f))\) by smooth w tails and exact central relabeling, including inverse shifts. Norm inequalities hold for arbitrary complex f without requiring a positivity test.

For \(r=\lfloor\sqrt N\rfloor\) the one-step conclusion, by Duhamel as in §1, becomes
\[
 \|Q_N J_{N,r}f-J_{N,r}\mathcal Q_\infty f\|
        \le C N^{-1/2}
          \Big(\mathfrak p_D(f)+
          \sup_{0\le t\le\tau}\mathfrak p_D(\mathcal K_\infty(t)\mathcal D_\infty f)
          \Big),                                          \tag{6}
\]
with the same support requirement. This compares one true step only and is sufficient even when f itself has been formed by many continuum iterates.

We will use compact smooth f made by at most M continuum iterates of bump functions of moderate derivatives. For every fixed order D there are constants \(C_D,d_D\) such that a family of smooth functions supported in one fixed compact a-domain and with initial weighted derivatives bounded by \(C_D K^{d_D}\), has after any \(|j|\le M+1\) iterates (and intermediate fixed short kick flows) the norm bound \(C_D e^{C_D M}K^{d_D}\) for the needed seminorm \(\mathfrak p_D\), with support radius \(C e^{CM}\). To see this, \(\mathscr F^j\) and every fixed derivative have an exponential bound by the ordinary chain rule on the fixed compact torus (induction on derivative order). Its cotangent matrix is \((D\mathscr F^j)^{-T}\), with entries linear in \(D\mathscr F^j\) in dimension two and determinant1, so all its fixed derivatives are also exponentially bounded. The cotangent map is linear in a. On the pulled-back compact supports, and at every fixed needed derivative order, the chain rule therefore gives a factor exponential in M, including the polynomial growth of the support and weights. Take sufficiently many θ derivatives to bound the weighted Fourier sum defining \(\mathfrak p_D\). A unit-norm combination of M iterates with ℓ²-bounded coefficients gains at most \(\sqrt M\) by the triangle inequality, absorbed into the exponential. This controls (6) in the growing families below, not just each vector separately.

## 3. Pure Lebesgue spectrum of the limiting cotangent lift

The cotangent cocycle of the actual Anosov base perturbation, \(C(x)=(D\mathscr F(x))^{-T}\), has orientable continuous invariant unstable and stable line fields, by the existing small perturbation cone construction (both lines stay close to the two fixed real eigendirections of the linear cat). Choose continuous oriented basis fields \(e_u,e_s\) normalized by \(\det(e_u,e_s)=1\), with lengths bounded above and below and close to a fixed determinant-one eigenbasis. The exact cocycle maps
\[
                C(x)e_u(x)=\rho(x)e_u(\mathscr F x),\quad
                C(x)e_s(x)=\rho(x)^{-1}e_s(\mathscr F x)
\]
with \(\rho(x)>1+c_0>1\) uniformly: choose fields continuously close to the bare eigenvectors using its narrow cones, and the actual derivative and determinant-normalization are uniformly close to the bare ones. No differentiability of these fields is needed. The second relation follows exactly from determinant1 and the chosen orientation. If using inverse base orientation simply choose its own unstable line.

Write \(a=u e_u(x)+v e_s(x)\). Off the measure-zero stable line \(u=0\), introduce \(I=uv,\ t=\log|u|\), and sign of u. The fibre Jacobian \(|\partial(u,v)/\partial(t,I)|=1\), and the base-dependent basis change has fibre determinant1; by Fubini the product phase-space measure becomes \(dx\,dt\,dI\) with two signs. The cotangent lift sends
\[
                    (x,t,I,\pm)\mapsto
                         (\mathscr F x,\ t+\log\rho(x),\ I,\pm).
\]
Put \(\phi=\log\rho\), bounded above and bounded below by a positive constant. Its measurable fundamental crossing domain
\[
         \mathcal D=\{(x,t,I,\pm):0\le t<\phi(\mathscr F^{-1}x)\}
\]
is wandering and its integer translates cover the phase space up to the negligible endpoints. Indeed along each complete orbit t increases by a fixed positive minimum at each step and decreases backward, so there is a unique crossing of 0 from below. The cotangent map preserves product Lebesgue measure, hence the pullback unitary is unitarily equivalent to the bilateral shift on \(\ell²(\mathbb Z;L²(\mathcal D))\). Fourier transform of that shift proves pure Lebesgue spectrum of countably infinite multiplicity, no point eigenmodes (including no nonzero invariant L² functions). This is the actual bounded-product continuum limit, not the two permutation vectors, which are singular/extreme-scale states in these coordinates.

## 4. Quantitative many-dimensional approximate eigenvectors of the actual low-total compression

The bilateral-shift mechanism can now be realized on a growing finite-dimensional family. Choose a small nonempty open coordinate box \(\mathcal O\) compactly contained in the phase-space region \(0<t<\min\phi/3\), with |a| bounded above and away from zero. This is possible by continuity of the splitting. Its images under distinct integer powers of the cotangent map are disjoint: t strictly increases by at least min φ at each forward date. Equivalently the subspaces \(\mathcal Q_\infty^j L²(\mathcal O)\) are pairwise orthogonal for all integer j. Inside the fixed box take K disjoint smooth normalized bump functions along one of its real coordinate directions, using rescaled translates in K disjoint equal subintervals and fixed smooth factors in the other directions. Let \(E_K\) be their span. For any unit f in it all fixed derivative seminorms are bounded by a fixed power of K (pointwise at most one bump contributes, \(\sup|c_j|\le1\); derivatives cost fixed powers of K). These are precisely the initial families of §2.

For a unit complex phase \(z\) and integer M≥2 put
\[
  F_{M,z}(f)=\sum_{j=0}^{M-1} c_j z^{-j}\mathcal Q_\infty^j f,
      \qquad c_j=\sqrt{\frac2{M+1}}
                            \sin\frac{\pi(j+1)}{M+1}.
\]
This is an exact isometry on \(E_K\), by the disjoint translates and \(\sum c_j²=1\). Extending \(c_{-1}=c_M=0\), the shift difference has exact norm
\[
        \|(\mathcal Q_\infty-z)F_{M,z}(f)\|²
              =\sum_{j=0}^{M}(c_{j-1}-c_j)^2
              =2-2\cos(\pi/(M+1))\le \pi²/(M+1)^2 .        \tag{7}
\]
The same derivative bounds of §2 hold uniformly on this entire K-dimensional image and all phases z, with factor \(C e^{CM}K^d\). Its support remains compact away from a=0 (the lower bound may decay exponentially with M), since each cotangent iterate is invertible linear in a. The support radius is ≤\(Ce^{CM}\).

Let \(P_{\rm perm}\) be the exact orthogonal projection onto the actual two invariant tensor operators \(I\otimes I\) and Swap. Their span is in total w=0. Normalize the first basis vector (the two-copy matrix identity) and use the normalized swap \(N^{-1}\sum_u W_u\otimes W_u^*\); their inner product is \(1/N\), so the Gram inverse is uniformly bounded. The first invariant overlap of \(J_{N,r}F_{M,z}(f)\) is zero: its \(w=u=0\) value vanishes by support away from a=0. The second is bounded by
\[
     N^{-1}r^{-1}\sum_u |(F_{M,z}(f))_0(u/r)|
          \le C(r/N)\,\mathfrak p_D(F_{M,z}(f)),
\]
by weighted lattice sums (on w=0 the centered opposite Weyl is exactly the adjoint; no unexpected alias signs). Both overlaps remain as bounded after \(P_R\), since the invariants are in that subspace. Hence the map
\[
          \mathcal A_{N,M,z} f
                 =(I-P_{\rm perm})P_R J_{N,r}F_{M,z}(f)
\]
differs from the sampled continuum map in norm by
\(C[(1+R)^{-D/2}+r/N]e^{CM}K^d\), uniformly on unit f. Its Gram operator is I+o(1) by (5), provided parameters chosen below. Polar normalize it, obtaining an exact isometric embedding of \(E_K\) with range \(E_{N,z}\subset P_R\cap(\mathrm{ran}P_{\rm perm})^\perp\), of dimension K. The normalization changes the map by the norm of its Gram discrepancy times a uniform constant (positive functional calculus near1). Equations (5),(6),(7), applied also to the difference \((\mathcal Q_\infty-z)F_{M,z}(f)\), give for every unit \(\psi\) in this range
\[
                        \|(Q_N-z)\psi\|\le C/M+o(M^{-1}) ,  \tag{8}
\]
provided all sampling, truncation and Gram errors are \(o(M^{-1})\). These are uniform operator statements on the full dimension K, not a vector-wise claim without rank control.

Here are two concrete choices, both with \(r=\lfloor\sqrt N\rfloor\). Choose D and fixed seminorm constants above first, then choose a sufficiently small positive \(c\).
* For any fixed \(0<\alpha<1\), take \(R=\lfloor N^\alpha\rfloor,\ M=\lfloor c\log N\rfloor,\ K=\lfloor N^c\rfloor\). Because \(e^{CM}K^d\le N^{c(C+d)}\), choose c so this exponent is <\(1/16\) and <\(\alpha D/4\); choose also \(e^{CM}\ll N^{1/8}\) for the support criterion. Equations (5),(6) and the invariant overlap bound then give all normalization and approximation errors inverse-power small, as required. This supplies dimension at least \(c' N^c\) and defect \(O(1/\log N)\), entirely inside the physical Green aperture eventually since \(R/N\to0\).
* With \(R=\lfloor a_0\log N\rfloor\) for any fixed \(a_0>0\), take \(M=\lfloor c\log\log N\rfloor,\ K=\lfloor(\log N)^c\rfloor\). The derivative factor is now ≤\((\log N)^{c(C+d)}\); choose c so exponent <D/4. The Fourier-tail error is \(O((\log N)^{-D/4})\), and all other errors decay faster. Dimension at least \(c'(\log N)^c\) and defect \(O(1/\log\log N)\) follow. These are within even the logarithmic low-total regime of the earlier escape bounds. In both cases constants c depend only on the actual map and the fixed box/α, not on phase z; the quantitative statements hold simultaneously as constructions for any chosen unit phase.

These states are genuinely near the **physical intersection of the pairing loci**. Their sampled relative labels are within \(r e^{CM}=o(N)\), and their total labels are ≤R=o(N). Their relative center difference tends to zero in probability uniformly: one-unit relative chord shifts alter the sampled smooth a-profile in ℓ² norm by \(O(r^{-1}e^{CM}K^d)\) by the derivative bound; equivalently its finite relative Fourier profile has vanishing \(|e(b_i)-1|²\) moment for both center coordinates. Polar normalization and the vanishing permutation projection do not change these localization conclusions. Standard positive discrete coherent comparisons for fixed smooth chord/center tests then give physical Husimi localization near both pairings. However the *rescaled* a and conjugate B footprints may grow with M; (8) is **not** an assertion that a single compact bounded-product shell provides near-invariants as N grows. The pure AC tangent limit explains why growing footprints enter.

## 5. Consequence for the true compressed transfer, and limits

Let \(P_{\rm G}\) be any fixed positive-radius true centered total-label aperture containing P_R eventually; the actual Green choice qualifies. The exact permutation invariants lie in it and both \(Q_N\) and \(P_{\rm G}\) preserve their orthogonal complement. On the growing subspaces above,
\[
    \|(P_{\rm G}Q_NP_{\rm G}-z)\psi\|
                           \le C/M,\qquad \psi\in E_{N,z},\quad\|\psi\|=1.
\]
In particular the restriction to the complementary compressed operator has at least K singular values of \(P_{\rm G}Q_NP_{\rm G}-z\) bounded by \(C/M\), by the min-max principle for singular values. If invertible at a chosen boundary phase its resolvent norm is at least \(M/C\), and if not invertible the obstruction is stronger. No dimension-uniform fixed-block singular contraction, or dimension-uniform boundary resolvent bound, is possible on the whole complementary aperture. This is a statement about **pseudospectral** or singular behavior; the compression is not normal and neither its own eigenvalues nor its spectral radius are bounded below by this argument.

For any positive integer \(j\), true contraction and the approximate-eigenvector estimate telescope to \(\|(P_{\rm G}Q_NP_{\rm G})^j\psi-z^j\psi\|\le Cj/M\), so for \(j\le c_1 M\) the norm is ≥1/2 for all unit vectors in that subspace. This gives a positive survival Hilbert–Schmidt subtotal at least \(K/4\) on those **logarithmic (or double-logarithmic) clocks**; it is not a signed trace or a survival claim on clocks \(\asymp N\). The theorem rigorously explains that near-pair tensor states cannot be identified simply with the two exact permutation invariants, and that a successful Heisenberg moment method must control the associated long-lived packets at the appropriate growing times rather than assuming a uniform fixed-block gap.



## 6. Sharp logarithmic near-diagonal pseudospectral scale, by the full diagonal monitored theorem

Combine this construction with the independently reviewed actual full-diagonal soft-monitor result native_full_diagonal_monitored_pressure_contraction: \(A_N=\operatorname{Op}_N(a)^2/(1+C/N)^2\) is a positive contraction, with fixed smooth real \(0\le a\le1\) supported near the full four-copy diagonal and equal to one on a smaller fixed neighborhood, and \(\|(A_N Q_N)^{n_N}\|=o(1)\) for \(n_N=\lceil T\log N\rceil\), T fixed. The following gives exact compatibility and sharpness of the two results, rather than mistaking near-invariant vectors for infinite-duration near-diagonal confinement.

For any unit finite state ψ and any \(|z|=1\),
\[
 \|(A_N Q_N-z)\psi\|
            \le \|(Q_N-z)\psi\|+\|(I-A_N)\psi\| .
\]
By telescoping its powers and contractivity, \(1-\|(A_NQ_N)^{n_N}\|\) is at most \(n_N\) times the right side. Consequently, uniformly over ψ and z,
\[
        \|(Q_N-z)\psi\|+\|(I-A_N)\psi\|
                                  \ge c/\log N.             \tag{9}
\]
The log-scale obstruction cannot be improved in order on the fully diagonal-localized states: the polynomial-rank construction in §4 saturates it, with physical monitor leakage polynomially smaller than \(1/\log N\). Here is a direct finite proof of this strengthened localization, beyond the qualitative near-pair statement in §4.

Choose the polynomial regime \(R=N^\alpha,\ M=\lfloor c\log N\rfloor,\ K=\lfloor N^c\rfloor,\ r=\lfloor\sqrt N\rfloor\), with \(0<\alpha<1\) fixed and c as chosen there (can decrease c). On the sampled continuum packet \(\widetilde\psi=J_{N,r}F_{M,z}(f)\), u is supported in \(|u|\le C r e^{CM}\), ordinary relative coordinate unit shifts have norm defect \(O(r^{-1} e^{CM}K^d)\) by the sampled derivative estimate, and the projection onto exact \(P_R\) introduces only an inverse-power-small norm error. The supports and chosen c guarantee \(r e^{CM}\ll N\) and \(R\ll N\), so all fixed relative/total Weyl shifts here take place in one ordinary integer chart, except discarded negligible Fourier tails. Removal of the exact permutation projections and the polar normalization change the resulting vector by an inverse-power-small amount uniformly over f and phases z, as already proved. The norm defect of any fixed unitary changes by at most twice that amount under state replacement. These statements yield uniform polynomial-small defects for the following three sets of physical endpoint-difference unitaries (one for each coordinate harmonic \(k=e_1,e_2\); consistent fixed sign choices are immaterial):
* The two within-pair physical differences \(z_1-z_2\) and \(z_3-z_4\) are the exact diagonal doubled-Weyl characters on \(u\) and \(w-u\) respectively. Their unitary phases differ from one by at most \(C(|u|+|w|)/N=O(N^{-c_1})\) on the retained support.
* The between-positive-copies physical difference \(z_1-z_3\) is the product of left multiplication by \(W_k\) on the first matrix factor and by \(W_{-k}\) on the second. In the ordinary centered \(w,u\) basis this sends \(u\) to \(u+k\) at fixed w with phase \(e([k,2u-w]/(2N))\), by the exact Weyl products. Its phase on the same support is \(1+O(N^{-c_1})\), and the relative unit shift has the already proved inverse-power-small norm defect.
Thus for all unit states in the constructed exact subspaces \(E_{N,z}\), all six endpoint-difference unitaries have norm defect \(O(N^{-c_2})\) for some fixed \(c_2>0\) (depending on α,c and the fixed map). The positive classical symbol
\[
 d_{\rm diag}(Z)=\sum_{k=e_1,e_2}
    [(1-\cos(2\pi k\cdot(z_1-z_2)))+
     (1-\cos(2\pi k\cdot(z_3-z_4)))+
     (1-\cos(2\pi k\cdot(z_1-z_3)))]
\]
vanishes exactly on the full diagonal. Its quantization is the sum of the six positive \(I-\operatorname{Re}V\) for those exact unitary products, so
\(\langle\psi,\operatorname{Op}_N(d_{\rm diag})\psi\rangle=
\tfrac12\sum \|(V-I)\psi\|²=O(N^{-2c_2})\).
As a=1 in a fixed neighborhood of the diagonal, the smooth real symbol \(1-a²\) obeys \(0\le1-a²\le C_a d_{\rm diag}\) on the compact physical torus. Apply the admitted fixed-symbol uniform positive anti-Wick vs Weyl comparison \(O(N^{-1/2})\) to \(C_a d_{\rm diag}-(1-a²)\), which is nonnegative, to obtain
\[
 \langle\psi,(I-A_N)\psi\rangle
   \le C_a\langle\psi,\operatorname{Op}_N(d_{\rm diag})\psi\rangle
                          +O(N^{-1/2}) .
\]
Here \(\operatorname{Op}(a)^2=\operatorname{Op}(a²)+O(N^{-1})\) and the fixed contractive normalization only adds O(N^-1). Since \(0\le A_N\le I\), its squared defect norm is at most this expectation. Thus
\[
       \|(I-A_N)\psi\|=O(N^{-c_3}),\qquad
       \|(Q_N-z)\psi\|=O(1/\log N)
\]
on the same polynomial-dimensional exact low-total subspaces, orthogonal to both permutation invariants, for some \(c_3>0\). Together with (9), the simultaneous near-unitary/near-full-diagonal pseudoeigenvector scale is precisely order \(1/\log N\) in this quantitative sense (upper rank ≥\(N^c\), lower universal). The full-diagonal monitored product nevertheless contracts on its larger fixed multiple of log N, and no long-time free trace, spectral-radius or eigenvalue claim for a nonnormal compression follows. This provides a sharp time-scale interface for any attempt to use monitored escape to control the bounded-product modes.
