# An abelian spectral representation of hyperbolic compact-co-cycle frame potentials
**Scope.** The following finite-dimensional-bundle theorem applies to exact stable and unstable unitary transports over a two-dimensional hyperbolic unimodular toral automorphism with irrational quadratic eigendirections. There is no statistical independence hypothesis between stable and unstable transports. The frame potential becomes an exact local-mass statistic of an invariant positive spectral measure, and admits a quantitative upper bound by a two-leaf spectral overlap. The overlap estimate is a reduction, not a dimension-uniform mixing theorem. In the actual BGS tower the existing full holonomy theorem identifies the fixed-dimensional atom, but the necessary shrinking spectral window estimate remains open.

## 1. Bundle and exact abelian action
Let \(L\in SL_2(\mathbb Z)\) be hyperbolic, with positive eigenvalues \(\lambda^{-1},\lambda\), stable and unstable real projections \(P_s,P_u\). The sign convention is \(s_b=P_s b,\ u_b=-P_u b\), so \(b=s_b-u_b\). Let \(V\) be a finite-dimensional Hilbert fibre of dimension \(d\), with ordinary commuting unitary deck operators \(D_z\) for \(z\in\mathbb Z^2\). Projective underlying physical deck operators are allowed after applying a scalar-insensitive representation. Sections satisfy \(f(x+z)=D_z f(x)\). Write \(S(x+s,x)\) and \(T(x+u,x)\) for exact stable and unstable transports from the first to the second point, defined on real lifts, continuous in their arguments. Assume same-leaf composition, deck covariance, and compatibility with the actual unitary cocycle over \(L\). Define
\[
H_b(x)=S(x+s_b,x)D_b T(x+u_b,x)^*.
\]
The deck factor is in this indicated position. All identities below are in the scalar-insensitive representation.

For an endomorphism section \(M(x+z)=D_z M(x)D_z^*\), define
\[
(\mathcal L_b M)(x)=S(x+s_b,x)M(x+s_b)D_b T(x+u_b,x)^*.
\]
The norm is \(\|M\|^2=\int_{[0,1)^2}\|M(x)\|_{\rm HS}^2dx\), with ordinary unnormalized Hilbert--Schmidt norm. Each \(\mathcal L_b\) is unitary by translation Haar and unitary left/right factors. In the right-hand factor of \(\mathcal L_b\mathcal L_e\), use
\[
T(x+s_b+u_e,x+s_b)^*D_b
 =D_b T(x+u_b+u_e,x+u_b)^*
\]
by deck covariance. The two right factors now compose along the unstable leaf (the two deck operators commute), and the left factors compose along the stable leaf. Thus
\[
\boxed{\mathcal L_b\mathcal L_e=\mathcal L_{b+e},\qquad \mathcal L_b I=H_b.}
\]
This is an exact unitary representation of the abelian lattice on an endomorphism-section space, even though the physical matrices \(H_b(x)\) do not form a representation at a fixed base. In particular it implies the exact shifted-base identity
\[
H_{b+e}(x)H_b(x)^*=S(x+s_b,x)H_e(x+s_b)S(x+s_b,x)^*.
\]
The skew-cocycle transfer \(\mathcal U\) acts by the true one-step unitary on both sides and pulls back \(x\mapsto L^{-1}x\). Its transport covariance gives \(\mathcal U\mathcal L_b\mathcal U^*=\mathcal L_{Lb}\) and \(\mathcal U I=I\). This follows by the stable covariance on the left, the exact deck identity at the intermediate stable/unstable endpoint, then the unstable covariance on the right; the projective scalar of the physical chart has disappeared.

By the spectral theorem for commuting unitaries, the unit vector \(I/\sqrt d\) has a probability spectral measure \(\mu\) on \(\mathbb T^2\). It satisfies
\[
\widehat\mu(b)=d^{-1}\int\operatorname{Tr}H_b(x)\,dx,
\qquad (L^T)_*\mu=\mu.
\]
For the physical degree-two adjoint representation \(V=\operatorname{End}((\mathbb C^N)^{\otimes2})\), \(d=N^4\), and the coefficient on the right equals \(\int|\operatorname{tr}_N H_b^{\rm phys}(x)|^4dx\ge0\). Here \(\operatorname{tr}_N=\operatorname{Tr}/N\) is normalized physical trace. For a finite probability law \(p(b)\) on the lattice, the actual outer marginal frame potential of \(H_b^{\rm phys}(x)\) is
\[
\boxed{\int\left\|\sum_b p(b)H_b(x)\right\|_{\rm HS}^2dx
=d\int\left|\sum_b p(b)e^{2\pi i b\cdot\theta}\right|^2d\mu(\theta).}
\tag{1}
\]
Indeed the left side is precisely \(\|\sum p(b)\mathcal L_b I\|^2\); for this representation the Hilbert--Schmidt inner product between two monomials is \(|\operatorname{Tr}(H_b^{\rm phys*}H_e^{\rm phys})|^4\). This is a genuine spectral local-mass statistic with no unproved independence.

## 2. Exact zero atom and fixed-dimensional limit
On the section Hilbert space \(\mathcal H=L^2(V)\), define the two real unitary groups
\[
(A(s)f)(x)=S(x+s,x)f(x+s),\quad
(B(u)f)(x)=T(x+u,x)f(x+u).
\]
They are strongly continuous, separately along their respective real lines, and the skew clock normalizes each, dilating its length by the corresponding eigenvalue. Let \(W_s,W_u\) be their invariant subspaces. Pointwise Gram inner products of any finite set of stable-invariant sections are invariant under the irrational stable translation, hence constant almost everywhere by Fourier uniqueness. Thus \(\dim W_s\le d\), and similarly for \(W_u\). The clock preserves these finite-dimensional spaces. Choose a clock eigenvector \(f\) in \(W_s\). For a real unstable displacement \(u\), exact clock covariance and the clock eigenrelation give
\[
\|(B(u)-I)f\|_{L^2}=\|(B(L^{-J}u)-I)f\|_{L^2}.
\]
As the unstable displacement contracts, the right side tends to zero by strong continuity of the real unitary action. Therefore \(f\in W_u\), and the reverse argument proves \(W_s=W_u=W\). The invariant sections admit continuous representatives: convolution along a small interval on either leaf with continuous compactly supported kernels of integral one is the identity on the invariant section; composing the two leaf convolutions smooths an \(L^2\) section in a local two-dimensional product box, since the finite-dimensional transport kernel is continuous and extends with a compact support in that box. Thus evaluation at a base is injective and pointwise orthonormal for a Hilbert-space orthonormal basis of \(W\).

We identify the invariant space of \(\mathcal L\) exactly. For real lifts \(x_1,x_2\), decompose \(x_1-x_2=s-u\), \(s=P_s(x_1-x_2),u=-P_u(x_1-x_2)\), put \(x=x_1-s=x_2-u\), and associate to \(M\) the kernel
\[
K(x_1,x_2)=S(x_1,x)^* M(x) T(x_2,x).
\]
For invariant \(M\) the two separate deck shifts of \(K\) hold: shifting \(x_1\) by \(z\) changes the middle lift to \(x-u_z=x-s_z+z\); the equality \(\mathcal L_zM=M\) at \(x-s_z\) and deck covariance cancel precisely, leaving \(K(x_1+z,x_2)=D_zK(x_1,x_2)\). The second shift yields \(K(x_1,x_2+z)=K(x_1,x_2)D_z^*\) by the same calculation with the unstable leg. In coordinates \((x_1-x_2,x_2)\) modulo the lattice the measure is Haar, and for fixed difference changing \(x_2\) to \(x\) is a translation. The map is isometric. Stable shift of \(x_1\) and unstable shift of \(x_2\) leave \(x\) unchanged, so the two independent leaf invariances of the kernel follow exactly from leaf composition. By the tensor-product orthogonal projections it lies in \(W_s\otimes\overline{W_u}=W\otimes\bar W\). Conversely every finite tensor \(f_i(x_1)f_j(x_2)^*\) from the continuous horizontal sections arises from \(M_{ij}(x)=f_i(x)f_j(x)^*\), which is \(\mathcal L\)-invariant. This proves equality without any unsupported diagonal restriction of arbitrary \(L^2\) kernels.

The \(M_{ij}\) are orthonormal and \(\langle I,M_{ij}\rangle=\delta_{ij}\). Hence
\[
\boxed{\mu(\{0\})=\dim W/d.}\tag{2}
\]
In particular for a growing box probability, the abelian mean ergodic theorem (or dominated convergence in (1)) gives the fixed-dimensional frame limit \(\dim W\). On the literal sufficiently large prime-power tower \(N=41^n\), BGS-TRACE-1257 and BGS-TRACE-1522 established that the actual physical loop group at the zero base contains \(SU(N)\); the scalar-free physical coordinate dictionary identifies the loops here up to unit scalar and unitary conjugacy. Hence for degree two horizontal sections evaluate into the commutant of \(SU(N)\) on \((\mathbb C^N)^{\otimes2}\), exactly the identity and swap span. These two sections are horizontal, so \(\dim W=2\). The atom is \(2/N^4\); this fixed-dimensional conclusion is consistent with the older full holonomy results, not a new uniform Heisenberg estimate.

## 3. Quantitative spectral-window comparison
We now assume uniformly bounded own-leaf derivatives of the logarithmic generators of the real actions, at every fixed derivative order, and bounded connection coefficients. This holds for the actual scalar-free BGS cocycle: differentiating the finite relative kicks along the contracted leaf gives a geometrically convergent series, and higher derivatives along that same leaf have the corresponding contracted factors. No transverse differentiability is asserted. Use the flat deck Fourier frame \(\phi_{k,j}(x)=e^{2\pi i(k+\rho_j)\cdot x}v_j\), with the pointwise orthonormal deck eigenvectors \(v_j\), \(\rho_j\in[-1/2,1/2)^2\). Let the real selfadjoint generators be \(P_s,P_u\), locally \(-i\partial_s+K_s(x)\) and \(-i\partial_u+K_u(x)\) in each deck chart (sign of the real group parameter can be chosen consistently). For \(a,b\le1\) write low spectral projectors \(P_{[a]}=1_{|P_s|\le a}\), \(Q_{[b]}=1_{|P_u|\le b}\), and
\[
\mathcal C(a,b)=\operatorname{Tr}(Q_{[b]}P_{[a]}Q_{[b]})
 =\|P_{[a]}Q_{[b]}\|_{\rm HS}^2.
\]
Own-leaf regularity implies \(\|P_{[a]}\phi_{k,j}\|\le C_m(1+|(k+\rho_j)\cdot e_s|)^{-m}\), and the analogous unstable bound: either apply repeated generator-minus-frequency to \(\phi\), or apply repeated ordinary directional derivative to the bounded spectral subspace and duality. The product of these two decay factors is summable on the lattice, uniformly \(\rho_j\). Indeed the rank-one expansion \(P Q=\sum_{k,j}|P\phi_{k,j}\rangle\langle Q\phi_{k,j}|\) converges in trace norm. Thus this is a finite positive overlap, and exact hyperbolic covariance gives
\[
\mathcal C(a,b)=\mathcal C(\lambda a,\lambda^{-1}b)
\]
with the orientation switched if the generators are ordered oppositely. The finite bound \(C d\) holds when both widths are at most one.

Let \(p_R\) be uniform on integer box radius \(R\), \(\nu_R=p_R*\check p_R\). Its lattice translate by \(h\) differs in total variation by at most \(C|h|/R\). The operator \(M_R=\sum_b\nu_R(b)A(s_b)B(-u_b)\) is multiplication by the actual weighted matrix \(\sum \nu_R(b)H_b(x)\), because the final base shift equals \(b\) and the deck factor restores exactly \(H_b\). It is a contraction, and
\[
\|A(s_h)M_R-M_R B(u_h)\|\le C|h|/R.
\tag{3}
\]
The original degree-two frame potential is exactly \(\int\operatorname{Tr}M_R(x)dx\) by shifted-base identity, Haar, and triangular weights, equivalently by (1).

We prove a uniform estimate. Choose a frequency truncation \(F\ge2\), \(\delta=R^{-c}\), \(0<c<1/3\), and \(\delta<c_L/F\). The spectral resonance equations in the two scalar frequencies \(p,q\) are
\[
p\,s_{e_i}-q\,u_{e_i}\in2\pi\mathbb Z,\quad i=1,2
\]
where scalar leaf parameters are used. The two linear covectors are invertible, so resonances are precisely \((p_k,q_k)=(2\pi k\cdot e_s,2\pi k\cdot e_u)\), up to a shared fixed normalization/sign, indexed by \(k\in\mathbb Z^2\). In the square \(|p|,|q|\le F+1\) they have \(|k|\le C_L F\), and each separate resonant coordinate has mutual gap at least \(c_L/F\) by the quadratic irrational norm argument. Simultaneous phase distance at most \(\delta\) forces both coordinates within \(C_0\delta\) of one such resonance. Take a fixed larger window radius \(w=C_1\delta\); its windows are disjoint separately.

Compute \(\int\operatorname{Tr} M_R\) against the \(d\) flat sections \(\phi_{0,j}\), and truncate each of their two spectral variables to \([-F,F]\), costing \(O_m(d F^{-m})\) by generator moment bounds. Partition both intervals at exact resonance-window boundaries, subdividing into intervals of diameter \(c'\delta\) for small enough fixed \(c'\). For an offmatching interval pair (not both in the same resonant windows), at the respective phase centres one of the two integer basis labels has phase separation \(\gtrsim\delta\), while each phase arc width is less than a quarter of that separation. Apply (3) after the two spectral projections: writing \(X=P_I M_R Q_J\) gives \(A_I X-X B_J=Y\), \(\|Y\|\le C/R\). Subtraction of the two centre scalars yields
\[
 |a_0-b_0|\|X\|\le\|Y\|+(\|A_I-a_0\|+\|B_J-b_0\|)\|X\|,
\]
so \(\|X\|\le C/(R\delta)\). The number of pairs is \(O(F^2/\delta^2)\), giving total error \(O(d F^2/(R\delta^3))\). This argument uses a genuine operator estimate, not pointwise integration against a nonexistent joint spectral measure of the noncommuting leaf generators.

Regroup matching intervals into the full windows at \((p_k,q_k)\). Restoring end windows and extending the sum over \(k\) costs \(O_m(d F^{-m+2})\): the two directional tails on \(\phi_{0,j}\) multiply, since \(M_R\) is a contraction; partial-window norms are dominated by full-window norms. Multiplication by the base Fourier phase shifts both generators and commutes with \(M_R\). The complete deck Fourier basis therefore identifies the matching sum with \(\operatorname{Tr}(P_{[w]}M_RQ_{[w]})\). This trace is well-defined termwise: \(P A(s_b)B(-u_b)Q=A(s_b)P Q B(-u_b)\) is trace class. In its trace insert \(P\) at the right by cyclicity and factor it into the two Hilbert--Schmidt operators \(A(s_b) P Q\) and \(Q B(-u_b) Q P\). Cauchy--Schwarz bounds the absolute trace by \(\|P Q\|_{\rm HS}^2=\mathcal C(w,w)\). Average the triangular law. We obtain
\[
\boxed{\mathrm{F}_2^{\mathrm{outer}}(R)
 \le \mathcal C(C_1\delta,C_1\delta)
 +C_m d F^{-m+2}+C d F^2/(R\delta^3).}\tag{4}
\]
For \(R=\exp(N^\beta)\), \(0<\beta<1\), \(F=N^B\), and fixed sufficiently large \(m\), the two errors are \(o(1)\) on the actual degree-two tower. The unresolved quantitative condition is \(\mathcal C(C_1 R^{-c},C_1 R^{-c})=o(N)\). Neither (2) nor hyperbolic covariance alone gives a uniform rate for that overlap as the dimension grows. The previous exact-total-character low-rank theorem concerns a pinched operator and cannot be substituted into (4) without a new comparison.

**Review boundary.** Exact group law, clock covariance, zero atom, deck kernel normalization, the separate irrational spectral lines, trace-class/HS distinction, partition and arc-gap estimate, and actual triangular weighting have passed independent analytic review. All positive statements here are at the indicated scope; no claim of BGS, Half, or \(J_2\) closure.
