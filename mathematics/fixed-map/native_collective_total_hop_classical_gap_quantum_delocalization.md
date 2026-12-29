# Collective total-hop monitor: a classical two-point gap and quantitative quantum near-survivor delocalization in both swap charts

**Registry:** BGS-TRACE-1917. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Retain the actual native odd-dimensional \(U_N=\exp(iN\tau A_N)M_N\), \(\tau=10^{-80}\), and its two-copy adjoint \(V=\operatorname{Ad}(U_N\otimes U_N)\). The present monitor is the exact *total* one-dimensional coordinate-offset constraint, different from the earlier opposite-sign equal-offset monitor:
\[
      P_+=\sum_c P_c\otimes P_{-c},\qquad A_+=P_+VP_+.
\]
It is the commutant projection of \(D_0^+=Z\otimes Z\), \(Z=W_{(0,1)}\); \(D_j^+=(U_N\otimes U_N)^jD_0^+(U_N\otimes U_N)^{-j}\). It contains the entire exact total-Weyl-zero block and both invariant operators \(I\) and \({\rm Swap}\). In particular this monitor is strictly larger than the neutral block of TRACE659, where both components of the total Weyl label vanish (a label constraint, not a two-dimensional vector space). It is also relevant to the positive coherent record statistic: conjugation in the original matrix-unit coordinate basis of one tape sends the one-copy adjoint to its adjoint-conjugate by within-End transpose, and sends \(P_c\) to \(P_{-c}\), so \(\sum_w|\operatorname{Tr}B_w|^2=\operatorname{Tr}[(P_+V)^d]\) for a length-\(d\) record, not the equal-offset signed swap trace of TRACE1893(8). Use the same one-copy space for both tapes in this identity (full End, or its common traceless restriction); in the full space the scalar line contributes its exact zero word. The quantitative result below does not evaluate that full trace.

Use the actual normalized Hilbert--Schmidt norm and centered tensor Weyl cube \(\mathcal C_N=\{-(N-1)/2,\ldots,(N-1)/2\}^4\). Let \(L_{K,N}\) project onto the tensor Weyl labels \(|k|_\infty\le K\). Let \(X\) be a unit vector of \(\operatorname{ran}P_+\) orthogonal to the span of \(I,{\rm Swap}\), and write its actual two-step squared loss \(L=1-\|A_+^2X\|^2\).

**Theorem.** For every fixed \(0<\alpha<2/3\), there are fixed \(C,\gamma>0\) (depending on the literal map and \(\alpha\)), such that for \(K=\lfloor N^\alpha\rfloor\) and all sufficiently large odd \(N\),
\[
 \boxed{\quad \|L_{K,N}X\|+\|L_{K,N}(X\,{\rm Swap})\|
                    \le C\bigl(\log N\,\sqrt L+N^{-\gamma}\bigr).\quad}     \tag{1}
\]
Thus any almost lossless vector with \(L=o((\log N)^{-2})\) has vanishing mass in both ordinary and permutation-twisted low-Weyl charts. This removes smooth common-symbol and smooth swap-symbol competitors for the *larger* actual total-hop monitor. It is not a full norm gap on its high-high complement, not a result for the physical broad low-total aperture \(|k_{\rm total}|\lesssim\tau N\), and not a bound for the unmarked static exterior \(S_0\) trace.

The main additional theorem is a uniform \(L^2\) all-power Poincaré inequality on the actual *collective* classical action on pairs. Its generating fields are degenerate on the coincidence diagonal, so the previous full-tangent argument for the equal-offset monitor cannot just be reused. We prove weighted spanning on the punctured configuration space and quantitatively handle the degeneration by uniform relative rescaling and a dyadic Poincaré argument.

## 1. Exact collective groups and native first jets

Use the physical Weyl signs of the already audited native all-power semiclassical gap. In classical coordinates \(z=(z_1,z_2)\in\mathbb T^4\), \(e_k(z)=\exp(2\pi i k\cdot z)\), \(J(a,b)=(-b,a)\) on each shore, \(L_h=(2\pi)^{-1}J\nabla h\cdot\nabla\), \(Z_\theta=J\nabla\theta\cdot\nabla\) for any circle phase. The preceding all-power proof supplied the exact finite quantum/classical multiplier and Sobolev Egorov comparison for a fixed number of native kick factors; we use the same calculus with collective (same-sign) linear phases.

Put \(v_0=(0,1)\), \(w=S^{-1}v_0=(-4,3)\), \(w_2=S^{-2}v_0=(-24,17)\), and let now \(\ell_u(z)=u\cdot z_1+u\cdot z_2\bmod1\), \(T_u^s=\exp(s Z_{\ell_u})\). Its exact finite analogue at \(s=m/N\) is \(\operatorname{Ad}((W_u\otimes W_u)^m)\). Use classical symbols \(h_1,h_2\) of the native transformed kicks \(A^-_\Sigma,A^{--}_\Sigma\) of the preceding direct backward proof; they are sums of the *same* one-copy symbol on both shores. Put \(K_i=\exp(-\tau L_{h_i})\) and
\[
 G_0^s=T_{v_0}^s,\qquad
 G_1^s=K_1 T_w^s K_1^{-1},\qquad
 G_2^s=K_1K_2 T_{w_2}^s K_2^{-1}K_1^{-1}.
\]
These exact period-one groups act diagonally on the pair, are volume preserving, and correspond to the entire powers of \(D_0^+,D_{-1}^+,D_{-2}^+\). Their phases are \(\theta_0=\ell_{v_0}\), \(\theta_1=K_1\ell_w=\ell_w+f_1\), \(\theta_2=K_1K_2\ell_{w_2}=\ell_{w_2}+f_2\), with periodic increments on the universal cover. The symplectic pullback conjugation justifies these exact circle-valued phases.

Each \(f_i\) is a sum of the same single-shore periodic function on the two shores. The classical stripe average
\[
                   \mathcal P_s F=\int_0^1 e^{2\pi i s t}G_0^tF\,dt
\]
selects \(a_1+a_2=s\). For \(s\ne0\), the same average of transported \(Z_{\theta_i}\) gives \(Z_{\mathcal P_s f_i}\), because the translated linear vector field is unchanged. We shall use these complex averages for pointwise span only, not pretend that they are themselves group actions.

We need control of second derivatives of phase errors to handle the coincidence diagonal. The two fixed symbols \(h_1,h_2\) have coefficient mass \(<4\) and support length \(\le398\); their vector fields \(B_i=J\nabla h_i/(2\pi)\) and derivatives through order three have global Euclidean operator norm at most \(M=10^{16}\), by the termwise bound \(4\cdot398(2\pi\cdot398)^r\), \(0\le r\le3\). For their periodic lifted flows \(\phi_i^t\) and \(|t|M\le10^{-2}\),
\[
    \|\phi_i^t-\operatorname{id}-tB_i\|_{C^2}\le20 M^2 t^2 .
\]
Here the \(C^2\) norm is the maximum of the sup value and first and second derivative norms. The value and first derivative follow from the integral equations as in the previous all-power proof. For the second derivative, the differentiated equation is
\[
 D^2\phi_i^t=\int_0^t\bigl[D^2B_i(\phi_i^s)(D\phi_i^s,D\phi_i^s)
                                      +DB_i(\phi_i^s)D^2\phi_i^s\bigr]ds .
\]
The usual Gronwall estimate gives \(\|D^2\phi_i^s\|\le M|s|e^{3M|s|}\). Subtract \(tD^2B_i\) from this equation, using \(\|\phi_i^s-\operatorname{id}\|\le M|s|\), \(\|D\phi_i^s\|\le e^{M|s|}\), \(\|D\phi_i^s-I\|\le e^{M|s|}-1\), and \(\|D^3B_i\|\le M\): the integrand error is at most \(M^2|s|e^{2M|s|}+M(e^{2M|s|}-1)+M^2|s|e^{3M|s|}\), so the constant 20 suffices. Negative times obey the same bounds. Composing two such negative-time maps yields \(\phi_2^{-t}\circ\phi_1^{-t}=\operatorname{id}-t(B_1+B_2)+O_{C^2}(200 M^3 t^2)\). To check this generous constant, use the displayed \(20M^2t^2\) remainder after composition (derivatives of the inner map at most 2, its second derivative at most \(2M|t|\)); for the first-order term \(B_2\circ\phi_1^{-t}-B_2\), its value and derivatives through order two are at most \(10M^2|t|\) by chain rule, the Lipschitz bounds for \(B_2,DB_2,D^2B_2\) and the bounds on derivatives of \(\phi_1^{-t}\).

Thus at the literal \(\tau\), using \(|(u,u)|_1\le82\) for these phases,
\[
 \left\|2\pi i f_1/\tau+2\pi i L_{h_1}\ell_w\right\|_{C^2},\
 \left\|2\pi i f_2/\tau+2\pi i (L_{h_1}+L_{h_2})\ell_{w_2}\right\|_{C^2}
                              < 10^{-26} .                                \tag{2}
\]
For clarity \(2\pi\cdot82\cdot200\,(10^{16})^3\,10^{-80}<10^{-26}\). These bounds also hold for the corresponding one-shore summands by applying exactly the same flow estimates in dimension two. The stripe averages contract \(C^2\) norms of periodic functions. For a character at a single-shore label \(k\) and carrier \(u\),
\(-2\pi i L_{e_k}\ell_u=-2\pi\Omega(u,k)e_k\), the same coefficient on either shore. We therefore read the direct first jets with the exact native supports and coefficients, as follows:

* In stripe \(s=-4\) of \(f_2\), the \(S^{-1}\)-transformed hop \(3a-4b=-4\) has sole native source \((0,1)\), and the \(S^{-2}\)-transformed hop \(17a-24b=-4\) none. The label is \(w\), \(\Omega(w_2,w)=-4\), coefficient \(8\pi c_{(0,1)}\), where \(c_{(0,1)}=1/20-i/200\).
* In stripe \(s=7\) of \(f_1\), the sole native source is \((1,-1)\), giving \(k_*=(7,-5)=S^{-1}(1,-1)\), \(\Omega(w,k_*)=-1\), coefficient \(2\pi c_{(1,-1)}\), where \(c_{(1,-1)}=-e^{-i\alpha_0}/400\).
* In stripe \(s=3\) of \(f_1\), the unique native source is \((1,0)\), giving \(w+k_*=(3,-2)\), \(\Omega(w,w+k_*)=-1\), coefficient \(2\pi c_{(1,0)}\), where \(c_{(1,0)}=e^{-i\alpha_0}/200\).

Uniqueness uses \(|a|\le1\) and the respective hop congruences, exactly as in the earlier direct stripe proof. Each displayed normalizing coefficient has modulus \(>.01\). Therefore the normalized \((2\pi i/\tau)\mathcal P_s f_i\) yield collective Hamiltonian functions close to
\[
              H_l=e^{2\pi i l\cdot z_1}+e^{2\pi i l\cdot z_2},
                  \quad l\in\{w,k_*,w+k_*\}.                             \tag{3}
\]
By (2), their one-shore vector field errors (values and first derivatives) are \(<10^{-24}\). Also the first classical generator \(Z_{\theta_1}\) is close as a collective field to the common constant \((Jw,Jw)\) within \(10^{-60}\) for its one-shore values and first derivatives, by the flow bounds. The fields (3) and their approximants in this step are complex, and their real and imaginary parts are real combinations of transported original fields because all the original fields are real.

## 2. Weighted collective tangent spanning

Write \(z=z_1\), \(d=z_2-z_1\in\mathbb T^2\), with \(\delta=|d_c|_\infty\) the centered torus sup distance from zero. A collective field of a one-point vector \(y\) has expression \((y(z), y(z+d)-y(z))\) in \((z,d)\) coordinates. Its difference in the second component is \(O(\delta)\) with bounded derivative of \(y\), even arbitrarily near \(d=0\). For a real cotangent vector write \((\xi,\zeta)\) in these same coordinates. We show finitely many actual transported original vector fields \(Y_a\) satisfy
\[
                 \max_a|(\xi,\zeta)Y_a(z,d)|
                   \ge c\bigl(|\xi|+\delta|\zeta|\bigr)                   \tag{4}
\]
for a fixed \(c>0\), at every \(z,d\) (at \(\delta=0\) only the common part is tested).

First allow the whole family of translates of \(Z_{\theta_1},Z_{\theta_2}\) by \(G_0^t\), and \(Z_{\theta_0}\). If each tested covector value is at most \(E_0\), the values on the complex averages and normalized fields of (3) and on the two actual common generators are at most \(C_\tau E_0\) for a fixed constant \(C_\tau\) (their weights, coefficient normalizations and \(\tau^{-1}\) are fixed). Write this last bound \(E\). Any one-shore \(C^1\) vector error \(\varepsilon=10^{-24}\) contributes at most \(C\varepsilon(|\xi|+\delta|\zeta|)\) in these coordinates, by the mean-value theorem along a shortest torus segment. For the constant fields \(Jv_0,Jw\) the relative part is zero. They are linearly independent with determinant of absolute value 4. Inverting their fixed two-by-two matrix gives
\[
               |\xi|\le 10E+100\varepsilon(|\xi|+\delta|\zeta|).            \tag{5}
\]
Constants here and below may be increased by fixed factors; the displayed margins are deliberately broad.

For (3) the vector field is \(2\pi i(e_l(z_1)Jl,e_l(z_2)Jl)\) in original pair coordinates, so in \((z,d)\) coordinates its covector value is \(2\pi i e_l(z)[\xi(Jl)+(e_l(d)-1)\zeta(Jl)]\). Here \(|l|\le9\). It follows that
\[
                    |(e_l(d)-1)\zeta(Jl)|
                   \le E+9|\xi|+10\varepsilon(|\xi|+\delta|\zeta|).        \tag{6}
\]
Since \(5w+3k_*=(1,0)\), \(7w+4k_*=(0,1)\), at least one of the torus phase distances \(\|w\cdot d\|_{\mathbb T},\|k_*\cdot d\|_{\mathbb T}\) is at least \(\delta/11\) (triangle inequalities on the circle). At least one corresponding complex chord is \(\ge4\delta/11\). The three phases for \(w,k_*,w+k_*\) multiply, so by the triangle inequality at least two of their chords are \(\ge2\delta/11\). Every such pair of vectors has determinant \(\pm1\), with entries bounded by 7. Hence (6) for the two detecting directions, using the inverse two-by-two matrix, gives for some absolute bound, for example
\[
                 \delta|\zeta|\le 2000\bigl(E+|\xi|
                                  +10\varepsilon(|\xi|+\delta|\zeta|)\bigr).
\]
When \(\delta=0\) the left side vanishes and no division is needed. Substitute (5) and absorb the tiny \(\varepsilon\) coefficients to obtain \(|\xi|+\delta|\zeta|\le10^6 E\). These estimates also show that (4) persists if the three complex averaged-field values are replaced by finitely sampled averages sufficiently close in the one-shore \(C^1\) norm, e.g. error \(<10^{-22}\). This sampling is possible by continuity on the compact time interval for the actual transported \(C^1\) fields, with the fixed normalization factors included. Include all the finitely sampled transported real fields and the two common generators; finite normalized sums have fixed coefficient bounds, so (4) follows for this actual finite family. This argument handles arbitrarily small \(\delta\) because the errors are collective one-shore errors, and their *relative* components are controlled by their derivatives times \(\delta\).

## 3. Uniform classical \(L^2\) gap despite the coincidence diagonal

Put \(D(F)=\max_{j=0,1,2}\sup_{s\in[0,1]}\|G_j^sF-F\|_2\). We claim
\[
                     D(F)\ge c_{\rm pair}\|F-\textstyle\int F\|_2        \tag{7}
\]
for a fixed \(c_{\rm pair}>0\) and all \(F\in L^2(\mathbb T^4)\).

The transported fields \(Y_a\) in (4) have exact flows conjugate by \(G_0^t\) to one of \(G_1,G_2\) (or the original \(G_0\)); each such flow displaces \(F\) by at most \(3D(F)\) by unitary triangle inequality. Products of four displace \(F\) by at most \(12D(F)\). Let a Markov kernel \(K(z,d;\cdot)\) average all their ordered four-tuples, with independent durations jointly uniform in a sufficiently small fixed Euclidean parameter ball centered at zero. We show this kernel dominates a uniform anisotropic local density:
\[
 \begin{aligned}K(z,d;dz'\,dd')&\ge
 c_1\, r(d)^{-2}
      {\bf 1}\{|z'-z|_\infty<a_1,\ |d'-d|_\infty<a_1 r(d)\}\, dz'\,dd',
 \\
 &\quad r(d)=\min(r_0,\delta),\ \delta>0,                                   \end{aligned} \tag{8}
\]
for \(r_0,a_1,c_1>0\) fixed, using torus distances. Away from the diagonal (\(\delta\ge r_0/2\)), weighted spanning (4) is uniform ordinary spanning on a compact set, so the standard local inverse-function argument of the preceding all-power theorem proves such domination, after reducing constants. Near the diagonal, use at the chosen starting point a fixed local lift and \(d=r b\), \(r=\delta\), \(|b|_\infty=1\). Each collective smooth field becomes
\[
                    (y(z),(y(z+r b)-y(z))/r)
                  = (y(z),\int_0^1 Dy(z+u r b)b\,du).
\]
These rescaled fields are uniformly smooth on compact \(|b|_\infty\le3\) as \(0<r<r_0\), including at \(r=0\), since the finite native transported fields are smooth. Their pointwise covector testing at the starting point is uniformly nondegenerate by (4) with \(\zeta\) scaled by \(1/r\). Thus at every starting point one of the finitely many four-tuples has rescaled derivative at zero with smallest singular value bounded below. Uniform derivative and second derivative bounds for the rescaled maps for sufficiently short durations follow from these smooth bounded fields on a fixed larger compact (the trajectories stay there for a fixed small time). As in the previous all-power proof, choose a uniform small parameter ball on which the derivative differs from its value at zero by less than half that lower singular value. The lifted map is injective there by linearization and its image contains a fixed rescaled ball by the contraction fixed-point equation for its inverse. The upper bound for absolute Jacobian determinants is uniform in rescaled coordinates. The change-of-variables estimate then yields density uniformly bounded below in \(dz'\,db'\), that is density \(c_1r^{-2}\) in \(dz'\,dd'\). A small rescaled cube lies inside the image. Include the uniform finite tuple selection factor in \(c_1\). This proves (8); the diagonal itself has ambient Haar measure zero and needs no lower density bound.

We give details that (8) controls the variance of every \(L^2\) function. Define the nonnegative energy
\[
 E(F)=\int dz\,dd\int K(z,d;dz'\,dd') |F(z',d')-F(z,d)|^2 .
\]
The actual flow products are volume preserving, so \(E(F)\le144D(F)^2\); Tonelli justifies the expressions for arbitrary \(L^2\). Choose \(r_0=1/8\) in (8) by reducing constants if needed. Let \(B_0=\mathbb T^2\times\{\delta>1/8\}\), and \(B_j=\mathbb T^2\times\{2^{-j}/8<\delta\le2^{-(j-1)}/8\}\) for \(j\ge1\). Up to null boundaries these partition the space off the diagonal. Denote the Haar volumes by \(w_j\) and their means by \(m_j\); then \(w_{j+1}\le w_j/2\) for all \(j\), with exact ratio \(1/4\) once \(j\ge1\).

For every \(B_j\), and for each adjacent union \(B_j\cup B_{j+1}\), its unnormalized variance relative to its own mean is bounded by a fixed constant times the portion of the lower local energy (8) with both points inside that region. Indeed for \(j\ge1\) rescale relative coordinates by the outer radius \(r=2^{-(j-1)}/8\). The rescaled domain is one of the two fixed connected square annuli \(\mathbb T^2\times\{1/2<|b|_\infty\le1\}\) or \(\mathbb T^2\times\{1/4<|b|_\infty\le1\}\). The local region in (8) contains a fixed common and relative proximity cube in these coordinates, and its density is bounded below by \(c r^{-2}\). Both the unnormalized variance and the lower energy restricted to this region scale by \(r^2\). The local proximity quadratic form controls the variance on each fixed connected domain: partition into finitely many equal small grid cubes respecting the rational square-annulus boundaries and the torus seam in \(z\), with side length smaller than a quarter of the proximity radius. The face-adjacency graph is connected, and any two points in the same or adjacent cells are within the proximity cube. Within-cell variances are bounded by their full pairwise integrals (each cell has a fixed positive volume), and the squared difference of means on adjacent cells is bounded by the corresponding between-cell integral by Jensen. A path in the finite connected graph and Cauchy--Schwarz bound all differences of cell means, proving the claimed variance control. For \(B_0\) and \(B_0\cup B_1\), the domains are fixed complements of rational squares in the relative torus, also connected and admitting the same finite grid proof, with a fixed unscaled local proximity radius since \(\delta\) is bounded away from zero.

Summing the variances for all individual shells costs each pair in the lower energy at most once; summing the adjacent-union variance bounds costs it at most twice. The variance of \(B_j\cup B_{j+1}\) contains
\[
             \frac{w_jw_{j+1}}{w_j+w_{j+1}}|m_{j+1}-m_j|^2
                         \ge \tfrac12 w_{j+1}|m_{j+1}-m_j|^2 .
\]
The geometric weights also give
\[
 \sum_j w_j |m_j-m_0|^2
       \le C\sum_j w_{j+1}|m_{j+1}-m_j|^2.
\]
For example telescope the means and use \(\sqrt{w_j/w_{l+1}}\le2^{-(j-l-1)/2}\) for \(l<j\), then the summable convolution kernel \(2^{-n/2}\) and Young's inequality. Decomposing \(\int|F-m_0|^2\) into shell variances and these mean differences and using the variance-minimizing global mean proves \(\|F-\int F\|^2\le C E(F)\), hence (7). No assertion of uniform full-tangent rank at coincidence, or removal of a positive-volume fixed set, was needed.

## 4. A classical averaged contraction and its quantum comparison

Let \(\mathcal P_j^{\rm cl}=\int_0^1 G_j^s\,ds\), orthogonal projections on invariant functions, and let \(T=(\mathcal P_0^{\rm cl}+\mathcal P_1^{\rm cl}+\mathcal P_2^{\rm cl})/3\). This is a positive self-adjoint contraction. Period-one unitarity gives \(\sup_s\|G_j^s F-F\|\le2\|(I-\mathcal P_j^{\rm cl})F\|\). By (7), on centered \(L^2\),
\[
    \langle F,(I-T)F\rangle
      =\tfrac13\sum_j\|(I-\mathcal P_j^{\rm cl})F\|^2
                   \ge c_{\rm pair}^2\|F\|^2/12 .
\]
Thus \(\|T|_{1^\perp}\|\le q<1\). Since the underlying maps are a fixed number of smooth classical kick flows conjugating translations, \(T\) is also bounded on each \(H^r\) for \(r\le6\), by the same uniform smooth-composition estimate as in the earlier all-power proof.

The finite analog is
\[
           T_N=\tfrac13\sum_{j=0}^2
                   \tfrac1N\sum_{m=0}^{N-1}\operatorname{Ad}((D_{-j}^+)^m),
\]
a positive self-adjoint contraction since each subgroup average is an orthogonal projector. Changing the sign of the second carrier from opposite to same changes none of the dimension-four alias bounds, Moyal sine remainders or Sobolev estimates in the previous all-power proof: the exact full-power formulas have the same finite kick factors around the full bare collective power. In particular its equations (6)--(9), now with the collective groups, give for any smooth input \(F\)
\[
 \left\|T_NQ_N F-Q_N T F\right\|_{\rm HS}
   \le C\left[N^{-2}(\|F\|_{H^3}+N^{-3}\|F\|_{H^6})
                +N^{-1}(\|F\|_{H^1}+N^{-3}\|F\|_{H^4})\right].            \tag{9}
\]
For clarity the first part follows by averaging the prior full-power comparison for general \(H^6\) input (finite kick products, not a traversal of \(m\) clocks). The second part is the classical grid-average error: \(s\mapsto G_j^sF\) has derivative bounded in \(H^r\) by \(C\|F\|_{H^{r+1}}\), for \(r=0,3\), uniformly \(0\le s\le1\), so its discrete versus continuous mean differs by at most \(C N^{-1}\|F\|_{H^{r+1}}\). Apply the prior alias bound (6) in \(r=3\) to that difference. No assumption on \(N\tau\) is introduced.

Fix \(\alpha<2/3\), \(K=\lfloor N^\alpha\rfloor\). For a centered \(F\) supported on \(|k|_\infty\le K\), \(\|F\|_{H^r}\le C_r K^r\|F\|_2\). The powers of \(T\) obey \(\|T^j F\|_{H^r}\le B^j\|F\|_{H^r}\) with a fixed \(B\ge2\) chosen to dominate all relevant Sobolev operator norms. Let
\[
                 \beta=\min(2-3\alpha,1-\alpha)>0,\qquad
                 n=\lfloor b_\alpha\log N\rfloor
\]
where \(b_\alpha>0\) is chosen sufficiently small that \(B^n\le N^{\beta/4}\). Telescoping (9) through \(n\) averages, using contraction of \(T_N\) and the \(B^j\) Sobolev bound, proves
\[
       \|T_N^n Q_N F-Q_N T^nF\|_{\rm HS}
                       \le C n N^{-3\beta/4}\|F\|_2.
\]
Indeed the other two alias terms in (9) are no larger than their respective main terms for \(K<N\). By the alias bound (6) and classical centered contraction,
\[
           \|Q_N T^n F\|_{\rm HS}
                  \le [q^n+C N^{-3} B^n K^3]\|F\|_2.
\]
Since \(1-\alpha>0\) and \(\beta\le1-\alpha\), these terms and the telescoped error are \(O(N^{-\gamma})\|F\|_2\) for some fixed \(\gamma>0\). Thus
\[
            \boxed{\quad \|T_N^n Q_N F\|_{\rm HS}
                         \le C N^{-\gamma}\|F\|_2 .\quad}                 \tag{10}
\]
This is a low-Weyl **input** statement for the auxiliary all-power average, not a norm gap for \(A_+\) itself.

## 5. All-power losses and both quantum charts

For the true \(A_+\) and unit \(X\in\operatorname{ran}P_+\), let \(\ell_1=\|(I-P_+)VX\|\), \(\ell_2=\|(I-P_+)VA_+X\|\). The exact squared loss \(L=\ell_1^2+\ell_2^2\) gives, just as in the preceding all-power proof,
\[
        \|\operatorname{Ad}((D_{-j}^+)^m)X-X\|\le2\sqrt{2L},
                        \quad j=0,1,2,\ m\in\mathbb Z .
\]
Here compare \(V^j X\) to \(A_+^j X\) that commutes exactly with all \(D_0^+\) powers; the bound is independent of \(m\). Hence \(\|(I-T_N)X\|\le2\sqrt{2L}\), so \(\|(I-T_N^n)X\|\le2n\sqrt{2L}\). Since \(T_N\) is self-adjoint, (10) gives for any centered low-frequency \(F\),
\[
               |\langle X,Q_NF\rangle|
                    \le (2n\sqrt{2L}+C N^{-\gamma})\|F\|_2 .
\]
The \(Q_N\) map is an exact isometry on the centered cube's low-frequency support, and \(X\perp I\) by hypothesis. Taking the supremum over those test functions proves the first projection bound in (1). For the second, right multiplication by \({\rm Swap}\) is a Hilbert--Schmidt unitary commuting with \(V\), \(P_+\) and all observed subgroup adjoints: swap commutes with every collective physical unitary \(Y\otimes Y\). Thus \(X\,{\rm Swap}\) has the same true two-step loss, and is scalar-orthogonal since \(X\perp{\rm Swap}\); apply the same bound to it. This proves (1).

The genuine coincidence degeneration has been handled at the classical group level, not assumed away. The residual quantum obstruction is now explicitly the high-Weyl sector in *both* swap charts. The present proof does not show that arbitrary small-loss vectors are concentrated in at least one of the two low-Weyl charts or give an upper trace/rank bound on the remaining high-high sector. That additional ingredient would be needed for a Heisenberg-relevant norm gap on this larger actual monitor.
