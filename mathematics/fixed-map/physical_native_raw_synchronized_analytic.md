# Raw Heisenberg cancellation with a synchronized analytic observation at every step

12 December 2026. **Working proof for independent audit.** On the original physical map, no average in N, m, coupling, phase, layout or boundary conditions. All sums in the statements are over the true rooted geometric coefficients. Auxiliary comb fibres are used to prove bounds, not in the observable. The main estimate is at the **raw, unnormalized** scale.

## R1. Statement

Use the conventions of global assignment I, with \(F=\Phi_g^{-t_*} L,\ L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(t_*=10^{-80}/(2\pi)\), \(g\) the corrected plane symbol in OT (5.2), \(h=(2\pi N)^{-1}\), odd \(N\to\infty,\ m\asymp N\). Write \(H L=F H\) for the conjugacy homotopic and close to the identity, \(Z_m=\operatorname{Fix}(L^m)\), \(x=HX,\ y=HY,\ x_j=F^j x,\ y_j=F^j y,\ X,Y\in Z_m\). Write \(\beta(x)\) for the **actual** rooted coefficients including all transverse factors, with their common unit phase immaterial. Here \(\mathcal A_m\) is the Fourier algebra on the finite group \(Z_m\), or on its square where appropriate, norm the sum of absolute Fourier coefficients. \(d\) is the quotient of the fixed adapted sup metric in I; all estimates can equally use an equivalent flat metric.

Let \(a_j(x,y)\), \(0\le j<m\), be arbitrary complex-valued periodic functions holomorphic and bounded by a fixed M on the physical strip \(\|\operatorname{Im}(x,y)\|_\infty<10^{-4}\). On the real torus suppose for some fixed \(c>0\)
\[
             a_j(x,x)=1,\qquad |a_j(x,y)|\le 1-c\,d(x,y)^2.
                                                               \tag{R1}
\]
Uniformly in all such sequences and all \(D\in\mathcal A_m\),
\[
 \boxed{\displaystyle
 \left|\sum_{X,Y\in Z_m}\beta(x)\overline{\beta(y)}
               D(X,Y)\prod_{j=0}^{m-1} a_j(x_j,y_j)\right|
                       \le C\,\|D\|_{\mathcal A_m}.}
                                                               \tag{R2}
\]
The same bound holds on distinct primitive orbits in rooted convention. One may shift either clock by an arbitrary offset and may replace the diagonal value 1 by any **constant** of modulus one per date. In particular this gives raw \(O(1)=o(N)\) at **each** prescribed offset. There is no uniform assertion about summing m offsets at \(o(N)\) cost.

The mask can be a very weak, everywhere positive, physical distance penalty. For example set
\[
 a(x,y)=1-\epsilon[\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)],
                  \qquad 0<\epsilon<1/4.
                                                               \tag{R3}
\]
On the complete sum and also distinct primitive orbits the corresponding **absolute** mass is at least
\(\exp[(2P+\log(1-2\epsilon))m+o(m)]\), with \(2P>\log5\), by I (1). This rate is positive. The result is not positive absolute suppression. The diagonal alone contributes \(1+o(1)\) in (R2) at \(D=1\). We do not infer a value for the limit from the bound. Neither the unweighted trace square nor the indicator of the sharp metric matching event nor Sine₂ is estimated by (R2).

A general transport estimate used below has no lower bound, nonvanishing condition, or decay assumption on any mask. For d' = 1 or 2 roots, signs \(+\) or \(+,-\), and any such uniformly holomorphic \(a_j\) of real-domain modulus at most 1,
\[
 \left|\sum_{\mathbf X}
    B(\mathbf X)D(\mathbf X)\prod_j a_j(\mathbf x_j)\right|
 \le C N^{d'}\|D\|_{\mathcal A_m},
 \quad B=\beta(x)\ \text{or }\beta(x)\overline{\beta(y)}.
                                                               \tag{R4}
\]
Thus even arbitrary bounded real-analytic phase insertions varying at every date cost only the dimension scale. In the single-root case the estimate improves to \(C\|D\|_{\mathcal A_m}\) when \(|a_j(x)|\le1-c\,d(x,y_j)^2\) with arbitrary real centers \(y_j\). The proof of (R2) is stronger than applying this last estimate twice: \(a_j\) couples both orbits, not a factorized damping of each.

**Inputs and conventions.** OT = **odd_trace_and_algebraic_rigidity.md**, EA = **exact_amplitude.md**, GC = **gaussian_cocycle_and_modulus.md**, all in the repository's **mathematics/spectral_research/proofs/research_continuation_2026_10_20/**. D0 = **physical_primitive_diagonal_phase_modulus_joint_20261208.md**, §§1–2. W = **bgs_20261212_exact_wiener_sector_harmonics.md**, §§2–3. The frame computation is also in **bgs_20261212_superlinear_phase_masks.md** (S4)–(S7); the needed parts are given below. I = **bgs_20261212_global_assignment_I.md** and its area Gibbs inputs, in particular **weighted_periodic_equidistribution.md**, supply area mixing, the pointwise positive comparison, and the imprimitive mass bounds. Only fixed-regularity stationary mixing is needed here. All other estimates are established below.

## R2. Exact inserted coefficients and finite matrices

On a comb fibre of character \(\theta=(\alpha,\delta)\in\mathbb T^2\) use
\[
 (\Theta_\theta f)_j=N^{-1/2}\sum_{l\in\mathbb Z}
       e(-\alpha l) f((j+\delta)/N-l),\qquad e(v)=e^{2\pi iv}.
\]
Thus \(\Theta_\theta R_n=e(\theta\cdot n)\Theta_\theta\) with OT's honest integer lattice operators. The plane step \(V=e^{it_*\operatorname{Op}_h^W(g)/h}\mu_L\) is unitary from the \(\theta\)-fibre to the \(L^{-T}\theta\)-fibre; this follows from OT (3.6), (5.4) with the character, or directly D0 §1. For pairs take the tensor product with the **conjugate** second fibre, with independent characters, and use \(V\otimes\overline V\); identify the tensor with Hilbert–Schmidt matrices from the second fibre to the first. Write \(\mathcal V\) for either step.

The normalized plane coherent state of OT (6.1) projected by \(\Theta_\theta\) gives \(\varphi_z\). Put \(dM_\theta(z)=N|\varphi_z\rangle\langle\varphi_z|\,dz\). This integrates to the identity. Use the positive operator-valued measure \(dM=dM_\theta\), or \(dM_\theta(x)\otimes d\overline M_{\theta'}(y)\), and set
\[
                         A_j=\int a_j\,dM.
\]
Integration is compression of scalar multiplication to the isometric frame analysis image, so \(\|A_j\|\le1\) and \(A_j^* A_j\le\int |a_j|^2\,dM\). Moreover \(\sup_z\|\varphi_z\|\le C\): each component is a periodized Gaussian with spacing 1, and summing the squared envelope over the N sample points costs at most \(C N\sqrt h\) before multiplying by \(1/(N\sqrt h)\). Thus \(\operatorname{Tr}dM\le C N^{d'}\,dz\).

In one coordinate put
\[
 W(\xi,\eta)f(q)=e(\xi(q+\pi h\eta))f(q+2\pi h\eta).
\]
For integer frequencies \(\int e(\xi q+\eta p)dM_\theta=e^{-\pi^2 h(\xi^2+\eta^2)} W(\xi,\eta)\) on the fibre. Indeed integration in momentum in the two comb sums imposes \(j'=j+\eta+N(l'-l)\). The position integral after tiling by l gives the Gaussian overlap \(e^{-(\eta/N)^2/(4h)-\pi^2 h\xi^2}\) and the midpoint phase; \(e(\alpha(l'-l))\) is exactly the required reduction of the input shift. For the conjugate coordinate use \(\overline{W(-\xi,-\eta)}\). Hence \(A_j\) descends from the plane Fourier series of translations with coefficients
\[
              \widehat a_j(n)\exp(-\pi^2h|n|^2).
                                                               \tag{R5}
\]
These insertions commute with all lattice operators and have every finite exponential displacement moment at fixed \(N\).

For a set J of retained dates, use the step \(\mathcal V A_j\) there and \(\mathcal V\) otherwise. Denote the resulting plane sector coefficients by \(B_J(\mathbf X)\), using the same common scalar as the unmasked physical coefficients, so \(B_\emptyset=B\). On every invariant return fibre, the trace of the product is up to a common unit scalar
\[
               \sum_{\mathbf X}\chi(\mathbf X) B_J(\mathbf X),
                                                               \tag{R6}
\]
and every character of the finite label group occurs. This is OT §§6–8 and D0 §1 with the insertions: expand the translated metaplectic words in all coordinates, with the second kernel conjugated. The displacement-moment bound (7.2) survives by the Gaussian in (R5), for each fixed N and m. The product Gaussian majorants (7.3)–(7.6) and the separate Abel integrals (8.1)–(8.4) therefore allow the same sums and integrals. Grouping by \(\mathbb Z^2/(L^m-I)\mathbb Z^2\) in each coordinate leaves precisely the characters of the windings; the map \(X\mapsto(L^m-I)X\) in this quotient is an isomorphism, and conjugating a character is a bijection. In particular (R6) is exact. All contractions are on the evolving sequence of fibres, not just a periodic boundary at each individual step.

## R3. A squarefree algebra removes every transverse defect

We give the local regularity details because even an error of order \(N^{-100}\) per *unweighted* orbit would not justify (R2). Write \(s=\sqrt h\), \(\mathcal S=F_0+G\) for EA's generating function, and \(B_h(Q,q)\) for its original one-step amplitude; use Schwarz conjugates in the second coordinate. Use the same phase in every inserted kernel. On a positive-sign coordinate the Fourier term of (R5) multiplies the bare phase kernel by the amplitude
\[
 e(\xi(q-\pi h\eta)) B_h(Q,q-2\pi h\eta)
   \exp\!\left[\frac{i}{h}\big(\mathcal S(Q,q-2\pi h\eta)
                                      -\mathcal S(Q,q)\big)\right].
                                                               \tag{R7}
\]
For the conjugate coordinate take the Schwarz conjugate at frequency \((-\xi,-\eta)\). This is direct composition, with unchanged amplitude deck law GC (1.3) by integrality and GC (1.2). All frequencies are then summed with (R5). On the edge strip \(\|\operatorname{Im}(Q,q)\|_\infty<4\cdot10^{-5}\) the ratio of the oscillatory factors is bounded by \(e^{2\pi\,5\cdot10^{-5}(|\xi|+|\eta|)}\): use the integral of \(-\mathcal S_q\) along the real shift, whose imaginary part has that bound by \((3q-Q)/4-G_q\) and EA (4)–(5). Relative to the limiting phase \(e(\xi q+\eta p)\), \(p=-\mathcal S_q(Q,q)\), the exponent difference is \(O(h(|\xi|+|\eta|)^2)\) by the bounded Hessian; both exponential moduli have the preceding bound so the integral along the straight exponent segment gives the same error multiplied by that bound. The amplitude shift and (R5)'s smoothing also cost \(O(h(1+|n|)^2)\). Summing is uniform by the fixed Fourier strip of the masks. Thus on this strip the inserted amplitude is the original amplitude product times \(a_j((q,p),\ldots)\) plus \(O(h)\), also with fixed spatial derivatives on narrower strips.

Use the contours in W §2, conjugated in the negative coordinate. A physical base strip of width \(10^{-6}\), the linear bound \(7\cdot10^{-6}\), the tiny kick and saturation \(\le2\cdot10^{-5}\) fit within the reserved edge strip. GC §3 deformation is unchanged: the centered phases and coercivity are unchanged, and the new amplitudes are bounded there. With the GC normalization, let \(K\) denote the tensor unmasked transverse operator at the current physical base and \(K^a_j\) the inserted one. Then
\[
  K=K_0+s K_{[1]}+O_{\mathcal A(\mathcal S_1)}(s^2),\quad
  \Delta_j=K^a_j-a_j(\mathbf x)K
            =s\Delta_{j,[1]}+O_{\mathcal A(\mathcal S_1)}(s^2).
                                                               \tag{R8}
\]
Here \(\mathcal S_1\) is trace class, all functions are pulled back by H separately and restricted to the label group, and derivatives are unnecessary in that group. Both linear coefficients are **odd** under simultaneous reflection of the transverse input and output variables, and \(K_0\) is even. Indeed on the straight contour use W (W3), multiplying by the spatial Taylor expansion of the inserted factor. Its first variation is linear in the transverse coordinates, and the remaining \(O(h)\) has the derivative bounds needed for GC (4.2) by Cauchy. The saturated tails give exponential errors with all required polynomial weights as in W §2. For the tensor use GC (4.2) in each coordinate, i.e. conjugate on both sides by the tensor of harmonic oscillators and use the Hilbert–Schmidt inverse on each side. This proves (R8) first uniformly on the physical complex-base strip with trace-class values. W §3's four contour shifts per coordinate and the fixed \(\|H-\mathrm{id}\|_{\mathcal A}<10^{14}10^{-80}\) from D0 give the Wiener estimates. Composition with \(L^j\) on the label group is isometric.

Adjoin formal commuting variables \(\varepsilon_j\) with \(\varepsilon_j^2=0\) and take the norm
\[
  \Big\|\sum_{S\subset[0,m)} C_S\varepsilon_S\Big\|_t
       =\sum_S t^{|S|}\|C_S\|_{\mathcal A_m},\qquad
               \varepsilon_S=\prod_{j\in S}\varepsilon_j ,
                                                               \tag{R9}
\]
for any fixed \(t\ge1\). The same norms are used on vector and operator coefficients. Multiplication has the bilinear norm bound by convolution, discarding terms with intersecting index sets. With \(K_j,\Delta_j\) evaluated at \(\mathbf x_j\), set
\[
 {\cal M}(\varepsilon)=
 \frac{\operatorname{Tr}\prod_{j=m-1}^{0}(K_j+\varepsilon_j\Delta_j)}
      {\operatorname{Tr}\prod_{j=m-1}^{0}K_j}.
\]
The denominator is invertible and, uniformly at \(m\asymp N\),
\[
                     \|{\cal M}^{-1}\|_t\le C_t .
                                                               \tag{R10}
\]

Here is a verification with bounds independent of the number of variables. At the zero-Planck parameter each one-copy kernel has left and right invariant graphs, leading scalar and normalized complement of W (W4). In the product, after dividing by the product \(\Gamma_j\) of the zero-parameter scalars, write the zero-parameter operator as \(E_{j+1}\ell_j+Q_j\), where the product sections satisfy \(\ell_j E_j=1\), \(Q_j E_j=0,\ \ell_{j+1}Q_j=0\). Their Wiener norms are bounded, as are those of \(\Gamma_j^{\pm1}\); the sections are even. Consecutive products of n of the \(Q\)'s have trace-class Wiener norm \(\le C(.22)^n\) for \(n\ge1\): expand the tensor into line and complement, observe that consecutive terms with different complement subsets vanish, and use W (W4) and the bounded telescoping line sections. This remains valid cyclically, repeating the \(m\)-tuple as needed.

Write \(D_j=(K_j+\varepsilon_j\Delta_j)/\Gamma_j\). By (R8) these operators differ from the preceding zero-parameter operators by \(O_t(s)\), with odd linear term. There are cyclic right sections \(E'_j=E_j+v_j,\ \ell_j v_j=0,\ \max_j\|v_j\|_t=O_t(s)\), obeying
\[
 D_j E'_j=g_j E'_{j+1},\qquad
              g_j=\ell_{j+1}D_j E'_j=1+O_t(s^2).
\]
Indeed the normalized recurrence at zero parameter on the v variables is \(v_{j+1}=Q_jv_j\). The operator \(I-\mathrm{shift}(Q)\) on cyclic sequences in maximum norm has a uniformly bounded inverse by the preceding consecutive-product estimate. Subtract this linear recurrence from the rational normalized recurrence at \(s\ne0\); the remainder is \(O_t(s)\) with Lipschitz constant \(O_t(s)\) on a fixed small ball, by the denominator bound and convolution. Applying that inverse gives a contraction on a ball of radius \(C_t s\). The scalar lacks a term of order s by \(\ell_{j+1}Q_jv_j=0\), \(\ell_jv_j=0\) and reflection oddness.

The operators \(R_j=(I-E'_{j+1}\ell_{j+1})D_j/g_j\) differ from \(Q_j\) by \(O_t(s)\) in trace-class norm in the algebra. Their product has norm \(O_t(e^{-c m})\) by grouping into a sufficiently large **fixed** block length so the zero-parameter bound for each block is \(<1/4\). The cyclic product trace of the D's is therefore
\[
       \Big(\prod_j g_j\Big)\big(1+\operatorname{Tr}\prod_j R_j\big).
\]
This is ordinary upper triangular multiplication in the moving splitting \(E'_j\mathbb C\oplus\ker\ell_j\); equivalently expand the finite product using \(R_j E'_j=0\) and cyclicity of trace. It holds coefficientwise in the commutative algebra. The same applies at \(\varepsilon=0\). The baseline \(\prod_j\Gamma_j\) cancels; Neumann inversion of the trace residuals and of each \(g_j\) costs at most \(C\exp(C_t m s^2)\). This proves (R10).

Write the coefficients of \({\cal M},{\cal M}^{-1}\) as \(M_S,C_S\). For **every** subset of retained dates J,
\[
 B_J=B\sum_{S\subset J} M_S\prod_{j\in J\setminus S}a_j(\mathbf x_j),
 \qquad
 B\prod_j a_j(\mathbf x_j)
       =\sum_S C_S B_{[0,m)\setminus S}.
                                                               \tag{R11}
\]
The first identity is multilinearity of the exact transverse trace, since the centered critical action, winding signs and constants are unchanged. The second is multiplication by the inverse in (R9). No division by \(a_j\), no discarded zeros, and no growing absolute sector sum enter this step. By (R6), (R10) and Fourier expansion of \(D C_S\), a uniform bound on the corresponding retained-mask comb traces costs only \(C_t\|D\|_{\mathcal A_m}\). The contribution of sets \(|S|>u\) is always bounded by \(C_t t^{-u}N^{d'}\|D\|_{\mathcal A_m}\). In particular (R4) follows at once.

## R4. The one-root bound and the cross-character basis

For the one-root localized masks in R1, every integer \(p\ge2\) gives
\[
   \operatorname{Tr}|A_j|^p \le \int |a_j|^p\operatorname{Tr}dM
          \le C N/p .
\]
Indeed take an eigenbasis of \(A_j^* A_j\), use the compression inequality and scalar Jensen on each associated probability measure, and integrate the Gaussian envelope on the two-torus. If at least \(p\ge m/2\) masks are retained, use Schatten Hölder with exponent p on precisely p of them and operator norm on the other factors in the trace. The result is \(O(1)\), and the tail of (R11) with \(t=2,\ u=m/2\) is negligible. This proves the one-root improvement. In contrast the same argument for a codimension-two diagonal in four dimensions would cost \(O(N)\).

For two roots at a given step, write the input fibres as \(\theta,\theta'\). On their matrix space use the Hilbert–Schmidt inner product. For any real frequency \(\rho=(\rho_q,\rho_p)\in \omega+\mathbb Z^2,\ \omega=\theta'-\theta\bmod1\), one has a unitary
\[
             W_\rho=W(\rho_q,\rho_p):\mathcal H_{\theta'}
                                     \longrightarrow\mathcal H_\theta .
\]
Indeed \(W_\rho R_n=e(n\cdot\rho)R_n W_\rho\) on the plane, and periodization with characters transports the norm exactly. More explicitly \(\Theta_\theta W_\rho\) samples the input on the shifted lattice of \(\theta'\) with a unit multiplier and a permutation of indices, using the same periodization rule. Integer lifts of the character may change the fibre bases by fixed unitaries. With
\[
 [u,v]=u_p v_q-u_q v_p
\]
the plane rule is
\[
 W_u W_v=e([u,v]/(2N))W_{u+v}.
\]
Two frequencies differing by \(N\mathbb Z^2\) represent the same matrix up to a unit scalar between these fixed fibres, by the integer lattice law. The \(N^2\) matrices
\[
 E_\rho=N^{-1/2}W_\rho,\qquad
        \rho\in(\omega+\mathbb Z^2)\cap[-N/2,N/2)^2
\]
form an orthonormal basis: their matrix inner products reduce to traces of integer Weyl frequencies, which vanish off \(N\mathbb Z^2\) by the shift and the geometric sum. Write \(P_R\) for the orthogonal projection on \(|\rho|\le R=N^{3/5}\) in this basis.

Put \(V_0(x,y)=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\). Formula (R5) and the Weyl rule give
\[
   \int V_0\,dM\, E_\rho=
     \left[1-\tfrac12 e^{-2\pi^2 h}
               \big(\cos(2\pi\rho_q/N)+\cos(2\pi\rho_p/N)\big)\right]E_\rho .
                                                               \tag{R12}
\]
Indeed \(e(n\cdot(x-y))\) induces \(W_n(\cdot)W_n^*\) times its smoothing scalar, including for unequal characters. Thus the bracket in (R12) is bounded below by \(c_1 |\rho|^2/N^2\) with an absolute \(c_1>0\). For any vector v, set \(b_j(v)=\|v\|^2-\|A_j v\|^2\). By (R1) and frame compression,
\[
 \|(I-P_R)v\|^2\le C N^2R^{-2} b_j(v),
 \qquad \|(I-A_j)v\|^2\le C b_j(v).
                                                               \tag{R13}
\]
For the first inequality use \(1-|a_j|^2\ge c_2 V_0\) and (R12); for the second use \(|1-a_j|^2\le C d(x,y)^2\) by the uniform Lipschitz bound and the constant diagonal value. These estimates require only a **single** retained test at that input.

## R5. One-step transfer on low chord frequencies

On the plane lift of the torus let \(\mathcal H_\omega^{\rm cl}\) be the \(L^2\) space per unit cell of functions satisfying \(f(z+n)=e(\omega\cdot n) f(z)\). Its Fourier basis has frequencies \(\rho\in\omega+\mathbb Z^2\). Identify the finite matrix space isometrically with its square frequency window by \(\iota E_\rho=e(\rho\cdot z)\) on the above representatives; use the same rule at every step. The physical lift F satisfies \(F(z+n)=Fz+Ln\) and preserves area. Thus \(\mathscr U f=f\circ F^{-1}\) acts unitarily from \(\mathcal H_\omega^{\rm cl}\) to \(\mathcal H_{L^{-T}\omega}^{\rm cl}\). With the appropriate input and output embeddings, uniformly in both evolving characters,
\[
       \|(\iota_{\rm out}\mathcal V-\mathscr U\iota_{\rm in})P_R\|
                       \le C R^3/N^2 + C N^{-2}
                       \le C' N^{-1/5}.
                                                               \tag{R14}
\]
This operator-norm estimate is required only for **one** step.

Here are details. The metaplectic conjugation on \(W_\rho\) is the exact map to \(W_{L^{-T}\rho}\), by OT (2.9), with no wrap on these frequencies for large N. For the subsequent kick write \(g=\sum_{n}g_n e(n\cdot z)\), a fixed finite polynomial. In the matrix evolution \(A\mapsto e^{it\operatorname{Op}(g)/h}A e^{-it\operatorname{Op}(g)/h}\) (with the two fibre operators), the generator on frequency \(\rho\) sends it to \(\rho+n\) with coefficient
\[
            -2h^{-1} g_n\sin(\pi[n,\rho]/N).
\]
The classical evolution \(f\mapsto f\circ\Phi_g^t\) has coefficient \(-4\pi^2 g_n[n,\rho]\) there, since the vector field of g is \((g_p,-g_q)\). This is the inverse of the physical kick, as required. The difference away from wrapping is bounded by \(C_n|\rho|^3/N^2\).

Let \(f_t\) be the classical kicked evolution of a unit band vector after the linear step. For every fixed integer \(a\ge1\) and \(0\le t\le t_*\), \(\|f_t\|_{H^a}\le C_a R^a\) by the chain rule, compactness modulo translations and preservation of area, with the twisted Fourier norm. Denote by \(\Pi_N\) the square-window cutoff. Comparing the exact matrix generator in this window with \(\partial_t\Pi_N f_t\), the interior \(\ell^2\)-error is \(\le C N^{-2}\|f_t\|_{H^3}\) by the finite shifts. Terms entering or wrapping through the boundary use only the \(O(1)\)-wide layer at that boundary, at frequencies \(\gg N\) in the sense \(\ge cN\). Their norm is \(\le C_a N (R/N)^a\): each multiplier is \(O(N)\) and the number of shifts fixed, including any unit phases from reduction. The omitted endpoint tail has norm \(\le C_a (R/N)^a\). Take \(a=10\). The matrix evolution is unitary, so integration of the forcing gives (R14) with no dimension factor, including the part outside the window. This proof uses no differentiability of H.

## R6. A logarithmic block has at most one almost-isometric direction

Choose an integer block length \(b=\lceil C_0\log N\rceil\) with \(C_0\) sufficiently large, independently of the masks. Consider a fully retained block
\[
                T=\mathcal V_{b-1}A_{b-1}\cdots\mathcal V_0 A_0
\]
in its evolving fibres (renumbered locally). We claim that its second singular value is at most \(1-N^{-9/10}\) for large N. If a unit vector v satisfies \(\|Tv\|\ge1-N^{-9/10}\), let \(v_0=v,\ v_{j+1}=\mathcal V_j A_j v_j\). Then \(\sum_{j<b} b_j(v_j)\le2N^{-9/10}\). By (R13), at **every** date before the last step
\[
       \|(I-P_R)v_j\|\le C N^{-1/20},\qquad
       \|(I-A_j)v_j\|\le C N^{-9/20}.
\]
Consequently for \(n=b-1\), by (R14), unitarity, and telescoping on these actual vectors,
\[
              \|\iota_n v_n-\mathscr U^n\iota_0 v\|
                   \le C b N^{-1/20}=o(1).
\]
In particular with \(P_R^{\rm cl}\) denoting each corresponding classical frequency cutoff, the norm of
\(P_R^{\rm cl}\mathscr U^n P_R^{\rm cl}\iota_0 v\)
is \(1-o(1)\). There is no Egorov propagation of a symbol through b iterates: low frequency is enforced anew by the loss at each step.

Uniformly over the initial and final twists,
\[
               \|P_R^{\rm cl}\mathscr U^n P_R^{\rm cl}\|_{\rm HS}^2
                          \le 1+o(1).
                                                               \tag{R15}
\]
For a proof put \(U=N^{13/20}\) and replace each cutoff in the **squared** matrix-element sum by the weight \(\exp(-\pi|\rho|^2/U^2)\) over the full twisted lattice. Each weight on the retained disk is at least \(e^{-\pi R^2/U^2}=1-o(1)\). The corresponding Fourier kernel has modulus bounded by
\[
   K_U(t)=\sum_{l\in\mathbb Z^2} U^2 e^{-\pi U^2|t-l|^2}.
\]
Indeed the twisted kernel is the same periodization with coefficients \(e(\omega\cdot l)\), as is seen by computing its Fourier coefficients on one cell. Expand the absolute squares of the transport matrix elements as two integrals and sum the absolutely convergent Gaussians. Taking moduli after summation, and using the periodic majorant even for the lifted arguments \(F^{-n}z\), gives the bound
\[
 (1+o(1))\int_{\mathbb T^2\times\mathbb T^2}
 K_U(z-z')K_U(F^{-n}z-F^{-n}z')\,dz\,dz'=1+o(1).
\]
Here each kernel has mean 1 and Lipschitz norm \(O(U^3)\). Exponential mixing of \(F\times F\) for area and Lipschitz tests gives an error at most \(C U^6 e^{-c n}\), which tends to zero by choosing \(C_0\) large. One direct derivation from the area Gibbs inputs of I is to approximate either test on two independent copies by words of centered radius \(\lfloor n/4\rfloor\), with uniform error \(\le C5^{-n/4}\) times its Lipschitz norm by the cone estimate. The relative mixing bound for separated word pairs in I §4, applied independently in the two copies and summed over the words, gives an exponentially small covariance error times their sup norms. The same applies in reverse time by stationarity. This proves (R15).

Two orthogonal unit singular vectors with norms \(\ge1-N^{-9/10}\) would now contribute \(2-o(1)\) to the squared Hilbert–Schmidt norm in (R15), a contradiction. This proves the claim. The operator can have one exceptional direction; ignoring its possible presence would not be justified.

For (R11) discard the terms with \(|S|>m/(4b)\) at cost \(O(N^2 2^{-m/(4b)})\|D\|_{\mathcal A_m}\) by (R10). In every remaining word of matrices split the dates into consecutive b-blocks, leaving a remainder of contractions. At least \(p\ge m/(2b)\) blocks are fully retained. The Schatten p-norm of each such block to power p is at most
\[
                 1+N^2\exp(-p N^{-9/10})=1+o(1).
\]
Hölder for the entire product, with these p factors and operator norm on everything else, bounds the modulus of its trace by \(1+o(1)\), uniformly over every character. Equations (R6), (R10) and (R11) prove (R2) on the complete rooted set. The inverse-algebra norm costs a bounded constant, so **the bound \(1+o(1)\) is for the auxiliary retained-mask comb traces**, not yet asserted for the physical sum.

## R7. Primitive and same-orbit corrections

The single-root imprimitive mass \(\sum_{\text{imprimitive}}|\beta|=O(1)\) by I §1. With one root fixed, (R1) is precisely the one-root localized situation of R4 in the other root; restriction of D to that slice does not increase its Fourier norm. Thus deletion of either imprimitive population costs \(O(\|D\|_{\mathcal A_m})\), using inclusion–exclusion and the same absolute mass for their intersection.

On the same primitive orbit, the unshifted diagonal costs \(O(1)\|D\|_{\mathcal A_m}\) by I (1). In fact the other cyclic shifts cost \(O(e^{-c' m})\|D\|_{\mathcal A_m}\) in aggregate. We give an argument uniform in \(1\le l<m\). Under the positive squared mass, comparable to \(e^{-S_m\phi}\), the probability that fewer than \(\eta m\) dates satisfy \(d(x_j,x_{j+l})>r_0\) is exponentially small for suitable fixed \(\eta,r_0>0\).

For details take a sufficiently fine mixing Markov code at the area potential \(-\phi\). The probability of a prescribed tuple of a disjoint word intervals under the weighted geometric periodic law, at a fixed seam outside the intervals, is bounded by \(C^{a+1}\) times the product of their stationary probabilities. Indeed each geometric root has a bi-infinite code; select one and read length m at the seam. Different roots give different words by periodicity and expansivity. Bound its weight by the stationary Gibbs probability times a fixed constant, split at all prescribed intervals, use Gibbs concatenation and sum intervening gaps after dropping compatibility. This works also for unions of allowed tuples by positivity.

Take \(r_0\) small and a fixed centered word radius J so that any one such word projects to diameter \(\le r_0\). For \(\min(l,m-l)>2J\), among disjoint paired windows about j and \(j+l\), the stationary product probability of the enlarged close test is at most \(C_1 r_0^2\) by independent area: if one realization passes at \(r_0\), every pair of realizations passes at \(3r_0\). For \(1\le l\le 2J\) use one window covering both dates. The corresponding stationary probability is at most \(C_1 r_0^2\) by the physical displacement estimate for area, uniformly in nonzero lag (see **physical_native_two_short_links_absolute_bound.md**, or the displacement input of **bgs_20261212_dense_phase_natural_run_minimum.md**). One may avoid that estimate here: fix the first small radius and J for the long-lag tests, then shrink the tested radius further and increase the window length in just the finitely many short-lag tests. Each short-lag coincidence set is finite by conjugacy, so its stationary area tends to zero. For \(l\) near m reverse the comparison. In all cases the fixed small probability can thus be taken below \(1/(100 C^2)\), since the Gibbs constant is independent of the window length.

Ignore the bounded number of windows crossing a fixed seam. Greedily select at least \(c_3m\) pair tests with disjoint supports: each conflicts with only \(O_J(1)\) others. If fewer than \(\eta m\) dates are far, for \(\eta<c_3/2\) at least half the selected tests are close. A subset union bound and the preceding product estimate give \(O(e^{-c_4 m})\), uniformly in l. On the complementary event (R1) gives a factor \((1-c r_0^2)^{\eta m}\) in absolute value. This proves the same-orbit assertion after summing the m shifts. A prescribed shift of either whole clock just permutes the roots and the bare Fourier characters, by cyclicity of the coefficients. This completes (R2).

The logarithmic block and squarefree correction serve different purposes: the first gives a trace bound even at unequal comb characters, the second transports that bound to the unaltered physical coefficients without any exponentially amplified approximation.

## R8. Finite arithmetic checks and a nonuniform small-dimension warning

The companion **bgs_20261212_raw_synchronized_analytic_replay.py** uses only exact integers/rationals. It verifies (R11) for small noncommuting matrices, including vanishing masks, and the cross-character Weyl rule. It also encloses the **actual** complete rooted sum at (R3), \(\epsilon=1/10,\ D=1\) for several finite clocks. Here is the finite computation.

Let \(Q(X)=([X,n_X]+n_{X,q}n_{X,p})/2\bmod1\) for a bare point, \(n_X=(L^m-I)X\); use the bracket of R4. The bare sector phase is \(e(N Q(X))\) up to a common scalar: substitute \(q'\!=q+n_q\) in the metaplectic m-step action and include the endpoint term of GC (1.5) and the winding half-sign. Its modulus is \(\Delta_m^{-1/2}\) with \(\Delta_m=|\det(L^m-I)|\), by OT (8.3). Polarization gives \(Q(X+Z)-Q(X)-Q(Z)=[Z,n_X]\bmod1\): the two mixed symplectic terms differ by the integer pairing of the windings since \(L^m\) preserves the bracket, and the half-sign gives precisely the compensating parity. This is a nondegenerate character pairing on \(Z_m\). Indeed \(n_X\) traverses all integer vectors modulo \((L^m-I)\mathbb Z^2\), and \([Z,(L^m-I)u]\) is integral for each integer u by symplecticity and periodicity mod 1. The character is trivial only at \(Z=0\). At an N-torsion point, \(2N Q(Z)\) and \(N^2 Q(Z)\) are integral since Q is homogeneous quadratic modulo 1 on the group, so \(N Q(Z)\) is integral by oddness. Consequently the complete bare sum at zero kick is exactly
\[
     \sum_{\substack{Z\in Z_m\\N Z=0}}
         \prod_{j=0}^{m-1}
   \left(\tfrac9{10}+
      \tfrac1{20}\big(\cos(2\pi(L^j Z)_q)+\cos(2\pi(L^j Z)_p)\big)\right).
\]
The group-size factor cancels the pair normalization. This sum uses neither a floating phase nor a trace inferred from numerically close eigenvalues.

For the actual physical coefficient, the expansion of both copies in OT (7.1)–(8.3) bounds the sum of terms using any nonempty kick word in either copy in absolute value by \(\Delta_m(e^{4\tau Nm}-1)\): every translated metaplectic word has the same sector modulus and the Fourier absolute coefficient sum of g is \(<2\). Replacing physical positions in the remaining zero-kick term by the bare ones costs \(\le4m\,10^{14}\tau\Delta_m\), since each partial derivative of (R3) is \(<1\), and at *every* date the position error is \(\le \|H-\mathrm{id}\|_\infty\) by conjugacy. These bounds provide outward intervals at \(\tau=10^{-80}\); they are deliberately unsuitable once the exponential \(\Delta_m\) grows too large. Symmetry of (R3) makes the sum real. For example at \(N=17,m=16\) it lies between 57.812591342048307704 and 57.812591342048307705; at \(N=19,m=18\) it differs from 1 by at most \(10^{-18}\). These checks illustrate how poorly a finite onset can be inferred from the asymptotic scale.
