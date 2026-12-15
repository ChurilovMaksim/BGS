# A logarithmic frame for the coherent marked Heisenberg band

**BGS-TRACE-749.** All odd N sufficiently large, physical kick τ=10^-80, zero boundary phase. No ensemble, change of coupling or assumed microscopic level-count bound. The quantitative nonzero-lag estimate is (F12), for logarithmically many bare powers and physical lags, uniform in both Weyl marks. The simultaneous frame for a polynomial number of marks is (F17)–(F19). This upper-bounds marked coherent energy, not a surrogate positive transfer. It is not a bounded (or vanishing) Heisenberg-band estimate or an estimate of the full unmarked plateau.

## F1. Statement

Use the physical notation and midpoint signs of [TRACE-747, §§1–2](physical_native_ordered_coarse_packets.md) and [the fixed map](fixed_map_path_model.md). Write \(U=K M_{\rm phys}\), \(M\) any scalar multiple of \(M_{\rm phys}\) by a phase, \(\operatorname{tr}=\operatorname{Tr}/N\), \(\langle X,Y\rangle_2=\operatorname{tr}(X^*Y)\), \(V=\operatorname{Ad}_U\) on this Hilbert space, and \(\Pi\) its orthogonal fixed-space projection. Let \(J=\lfloor .004\log N\rfloor\) (natural log). As a consequence of the marked-frame theorem below there is a uniform Bessel bound for the family
\[
  \{V^j M^a:0\le j<J,\quad 0<|a|\le J\}.
\]
In particular, for \(X=\sum_{0<|a|\le J}c_a M^a\),
\[
 \|\Pi X\|_2^2\ll_\tau (\log N)^{-1}\sum_a|c_a|^2.                 \tag{F1}
\]
For \(X=1_I(M)-|I|\mathbf 1\) with any arc I in eigenangle turns, (F1) holds with the last coefficient sum replaced by one. This includes arbitrary moving endpoints and endpoint conventions. Centering instead by \(\operatorname{tr}(1_I(M))\) only improves (F1).

For any interval of \(L_{\rm clk}\ge1\) consecutive integer clocks, with arbitrary starting point, one has
\[
 \sum_m|\operatorname{tr}(XU^m)|^2
  \ll_\tau \frac{1+L_{\rm clk}/\log N}{\log N}
     \begin{cases}
       \sum |c_a|^2&\text{for the harmonic sum},\\
       1&\text{for the centered arc}.
     \end{cases}                                                    \tag{F2}
\]
The same bound holds with \(\operatorname{tr}(XU^m)\) replaced by
\(\operatorname{tr}(XU^m)-\operatorname{tr}(XU^*)\operatorname{tr}U^{m+1}\).
In the canonical band \(5N/4\le m\le7N/4\), \(0\le w_m\le16\), this gives \(O_\tau(N/\log^2 N)\) on the weighted coherent energy of any fixed nonzero bare power, in fact an operator-norm bound on its growing low-harmonic Gram. For the split normalization of the seven-power tower it also gives
\[
 \sup_I\sum_m w_m |x_I(m)-|I|x_{\rm all}(m)|^2\ll_\tau N/\log^2 N
\]
using TRACE-748's actual insertions. There is no statement that this is \(o(1)\), or that \(V_N\) itself gains a second logarithm.

## F2. Both time orientations and the literal slope estimate

By the packet proof of TRACE-747 §1, the bare packet-center map is \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), and U has map \(F=C L\), with C the time-τ flow of \(b=-J_0\nabla g/(2\pi)\), \(J_0(q,p)=(p,-q)\), and g the ordinary-half physical symbol. We also need the reverse pair \(M^{-1}, M U^{-1}M^{-1}\); the latter is, up to scalar, \(K^{-1}M_{\rm phys}^{-1}\). For this pair use \(L^{-1}\) and the time-τ flow of \(-b\). In the following packet estimates use \(L,F,C,b\) generically for either consistent choice. The eigenbasis is ordered expanding, contracting:
\[
 e_u=(1,-1/\sqrt2),\quad e_s=(1,1/\sqrt2)
\]
for the forward pair, and swapped in reverse. In this basis \(L=\operatorname{diag}(\lambda,\lambda^{-1}),\ \lambda=3+\sqrt8\). Use max vector norm in this basis, induced multilinear norms, and the maximum of the bounds through the indicated derivative order. Torus distance uses the quotient of the same norm; diameter is at most one by taking centered representatives in physical coordinates. Physical and eigenbasis norms are equivalent with comparison factor at most 2 each way. All derivative estimates below on lifts are invariant under lattice changes.

Let \(H(y)=DC(y)\) in this basis. The following loose constants suffice:
\[
 \|C-\mathrm{id}\|_\infty\le50\tau,\qquad
 \|H-I\|_{C^2}\le10^{11}\tau,\qquad
 \|H-I-\tau Db\|_{C^1}\le10^{22}\tau^2.                             \tag{F3}
\]
Indeed on the Fourier list \(\sum|\widehat g_v|<2,\ |v|_1\le 11\), so \(\|D^k b\|_\infty\le50\cdot 140^k<10^9\) through \(k=3\): each differentiation multiplies by at most \(2\pi\cdot11\cdot2<140\). For the flow \(C_t\), \(0\le t\le\tau\), the first derivative has norm at most \(\exp(10^9 t)\le2\). The second variational equation therefore gives \(\|D^2 C_t\|\le8\cdot10^9t\); the third has inhomogeneous bound \(10^9(8+6\|D^2 C_t\|)\), so \(\|D^3 C_t\|\le 20\cdot10^9t\). Integrate \(H_t'=Db(C_t)H_t\) once more for the last bound: subtracting \(Db\) costs \(O(t)\) with coefficient below \(10^{22}\) even after a derivative, by the preceding bounds and \(\|D^k b\|\le10^9\). In particular \(\|DF\|\le6,\ \|D^2F\|\le36\cdot10^{11}\tau<1\).

Write
\[
 \Psi(y,h)=\frac{H_{22}(y)h-H_{12}(y)}{H_{11}(y)-H_{21}(y)h}
          =h+E(y,h)\qquad (|h|\le1).
\]
Here \(\|E\|_{C^2}\le10^{14}\tau\), in the joint variables: the denominator is at least .99, and the numerator of E is \((H_{22}-H_{11})h-H_{12}+H_{21}h^2\); the product and quotient rules through order two with (F3) give this bound. Consider
\[
 (\mathcal R f)(x)=\lambda^{-2}\Psi(Lx,f(Fx)).
\]
It maps the real continuous unit ball to itself, with contraction constant at most \((1+10^{14}\tau)/\lambda^2<.031\). Its fixed point r has
\[
  \max(\|r\|_\infty,\|Dr\|_\infty,[Dr]_{1/2})\le10^{19}\tau.           \tag{F4}
\]
For details put \(K=10^{19}\tau\) and iterate starting from zero. For any f satisfying these three bounds with K, \(g_1=f\circ F\) obeys \(\|Dg_1\|\le6K\) and
\[
 [Dg_1]_{1/2}\le (6^{3/2}+36\cdot10^{11}\tau)K.
\]
The argument \(A=(Lx,g_1(x))\) of E has derivative norm at most 6 and derivative Hölder seminorm less than 1. Thus \(E\circ A\) has value, derivative and derivative Hölder seminorm each bounded by \(10^{16}\tau\): for the last use \(10^{14}\tau(6^2+1)\), since the domain diameter is at most one. After multiplying the sum by \(\lambda^{-2}\) these three bounds close. Uniform convergence and compactness in \(C^1\) prove (F4). The fixed-point identity means exactly that \(v_s(x)=(r(x),1)\) spans a forward-invariant stable line; no regularity of a structural conjugacy is used.

In physical coordinates put \(\partial_s=e_s\cdot\nabla\) and define
\[
 h(y)=\frac{\sqrt2}{2\pi\tau}\big(r(y)-\lambda^2r(L^{-1}y)\big).
\]
Then
\[
             \|h+\partial_s^2g/(2\pi)^2\|_{C^1}<10^{-18}.             \tag{F5}
\]
Indeed \(r(y)-\lambda^2r(L^{-1}y)=r(y)-r(Cy)-E(y,r(Cy))\). The first difference costs at most \(10^{20}\tau^{3/2}\) in \(C^1\): bound the gradient difference by \(10^{19}\tau(50\tau)^{1/2}+10^{19}\tau\cdot10^{11}\tau\) and the function difference by \(50\cdot10^{19}\tau^2\). Replacing \(E(y,r(Cy))\) by \(E(y,0)\) costs at most \(10^{34}\tau^2\) by (F4) and the \(C^2\) estimate on E. Finally \(-E(y,0)=H_{12}/H_{11}=\tau(Db)_{12}+O_{C^1}(10^{24}\tau^2)\), directly from (F3). In forward coordinates the expanding dual row is \((1/2,-1/\sqrt2)\), so \((Db)_{12}=-\partial_s^2g/(2\pi\sqrt2)\). For the reverse pair use \((1/2,1/\sqrt2)\), the opposite vector field and the other stable direction: the same formula holds. Substituting the literal τ gives (F5).

For every positive integer a set
\[
 h_a(y)=\sum_{k=0}^{a-1}\lambda^{-2k}h(L^k y)
       =\frac{\sqrt2}{2\pi\tau}\lambda^{-2(a-1)}
              \big(r(L^{a-1}y)-\lambda^{2a}r(L^{-1}y)\big).
\]
For either orientation,
\[
  \|h_a-44.1\cos(14\pi q)\|_\infty<22.4,\qquad
  \|(\partial_s h_a)/(2\pi)+308.7\sin(14\pi q)\|_\infty<186.         \tag{F6}
\]
The two dominant Fourier coefficients of g give \(.9\cos(14\pi q)\); all other coefficients have absolute sum \(.05+.02\sqrt{101}<.251\) by the 32-term list (also TRACE-744's coefficient bound); on this support \(|v\cdot e_s|\le |v|_1\le9\), since the sine product has horizontal degree nine and every vertical term has horizontal degree at most eight. Their contributions to h and \(\partial_s h/(2\pi)\) are at most \(.251\cdot9^2\) and \(.251\cdot9^3\), apart from (F5). Thus total sup bounds 65 and 500 hold for those two functions. The tails of \(h_a\) after \(k=0\) cost at most \(65/(\lambda^2-1)\) and \(500/(\lambda^3-1)\), because \(L^k e_s=\lambda^{-k} e_s\). This proves (F6).

In particular for \(0<t\le1\),
\[
                 \operatorname{Leb}\{|h_a|\le t\}\ll t              \tag{F7}
\]
uniformly in a. The set lies in \(|\cos(14\pi q)|\le .54\), where \(|\sin(14\pi q)|>.84\); there \(\partial_s h_a\) has constant sign on each component strip and absolute value greater than \(70\cdot2\pi\). Slice the physical unit square by \(p\mp q/\sqrt2=\mathrm{constant}\), along the appropriate \(e_s\); the Jacobian in q and this intercept is one. On each slice there are at most 14 strips, each intersection an interval, so monotonicity gives (F7). This is a fixed-strength estimate on the true stable line even for arbitrarily large a.

## Common derivative and packet bounds

With \(v_s=(r,1)\) from the graph transform, the transverse covector
\(p_x=(1,-r(x))\) annihilates it. The exact identities
\[
  DF(x)v_s(x)=\mu_x v_s(Fx),\qquad p_{Fx}DF(x)=\xi_x p_x
\]
hold with \(\mu_x=H_{21}(Lx)\lambda r(x)+H_{22}(Lx)/\lambda\) and
\(\xi_x=\lambda[H_{11}(Lx)-r(Fx)H_{21}(Lx)]\).
They follow by evaluating both sides on \(e_u\) and \(v_s(x)\);
\(|\mu_x|\le1/5\), \(\xi_x\ge5\).
The adapted iterates satisfy \(\|DF^j\|\le6^j\) and
\(\|D^2F^j\|\ll36^j\) by the second derivative chain rule.
The unshifted and shifted word maps \(F^j(L^a x+h_0)\),
\(L^b F^j x+k_0\) with \(|b|\le a\) therefore obey the same first- and
second-derivative bounds with \(j\) replaced by \(a+j\).

By the exact Weyl packet resolution of TRACE-747, a word of \(a+j\)
bare and physical steps propagates the normalized packets with error
\(O_\tau(8^{a+j}/\sqrt N)\) on the two Weyl generators, in either
orientation. The bare or inverse bare one-step bound is
\(7\delta+12\pi/N\); the kick or inverse kick adds
\(O_\tau(1/N)\) and multiplies by at most
\(\exp(10^{10}|\tau|)\) using the finite commutator sum.
A raw Weyl translates the packet without changing the generator errors.
For two resulting states separated by at least \(\rho\) on the
physical torus, compare their approximate eigenvalues of the two Weyl
generators to bound their overlap by \(O_\tau(8^{a+j}/(\rho\sqrt N))\).
Counting the remaining mesh points by disjoint squares of side \(1/N\)
uses first derivative thickening \(O(6^{a+j}/N)\).

At lag zero and \(0<|h|\le2J\),
\[
 |\operatorname{tr}(M^h)|^2
  =N^{-2}\operatorname{Tr}_{\mathrm{End}}(\operatorname{Ad}_{M^h})
  \le N^{-2}\#\ker((S^t)^h-I\bmod N)
  \le N^{-2}|\det((S^t)^h-I)|\le N^{-2}\lambda^{|h|}.               \tag{Z0}
\]
Here \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) in the physical forward convention; swapping \(S,S^{-1}\) has no effect. The first inequality uses the permutation of the normalized Weyl basis up to phases; the second is elementary Smith normal form, or solve the integral lift in \(((S^t)^h-I)^{-1}\mathbb Z^2/\mathbb Z^2\). The determinant is nonzero for \(h\ne0\).

## F5. Bare arc approximation and the exact physical Schur factor

Let \(\mu_M\) be the normalized spectral measure of M, in turns with multiplicities. Use \(F_Q(t)=Q^{-1}|\sum_{j=0}^{Q-1} e(jt)|^2\), \(e(t)=\exp(2\pi it)\). By (Z0), \(F_J*\mu_M\) is uniformly \(O(1)\); on distance at most \(1/(2J)\), \(F_J\ge4J/\pi^2\). Thus every arc of length \(1/J\) has \(\mu_M\)-mass \(O(1/J)\). For any arc I,
\[
 f_I=F_J*1_I-|I|,\quad
 \sum_{0<|a|<J}|\widehat f_I(a)|^2\le1,\quad
 \int |1_I-|I|-f_I|^2\,d\mu_M\ll 1/J.
\]
Indeed at distance s from the endpoints the absolute error is bounded by \(\min(1,C/(Js))\) by integrating \(F_J(t)\le C J/(1+J\|t\|)^2\); at endpoints use one. Square and sum on shells of width \(1/J\) around each endpoint, with the preceding mass bound. This includes degenerate endpoint assignments. Applying (F1) to the polynomial and using HS contraction on the error proves the arc statement. Orthogonally subtracting its scalar component only decreases the norm.

For the physical occupancy input, [TRACE-113 (1)](fixed_kick_uniform_trace_bound.md) gives \(|\operatorname{Tr}U^h|\le C b_*^h\) for every \(h\ge1\) and sufficiently large odd N, with \(1<b_*<\sqrt\lambda\) independent of N and h. Thus \(F_J*\mu_U\le1+2CN^{-1}\sum_{h<J} b_*^h=O(1)\) for our J, where \(\mu_U=N^{-1}\sum_{l=1}^N\delta_{\theta_l}\). The same Fejér lower bound shows
\[
 \sup_{|I|=1/J}\mu_U(I)\ll1/J,\qquad
 \sup_{|I|=1/L}\mu_U(I)\ll J^{-1}+L^{-1}\quad(L\ge1) .                \tag{F11}
\]
The second statement follows by covering. In particular every \(1/N\) arc has at most \(O(N/\log N)\) eigenvalues, with multiplicity. This is precisely the physical input in [TRACE-689, proof of (C1) before (C4)](physical_native_centered_clock_consistency.md); no bounded local occupancy or pair law is assumed.

In any physical orthonormal eigenbasis \(\psi_l\) put \(d_l=\langle\psi_l,X\psi_l\rangle\), without grouping repeated angles. Then
\[
 \frac1N\sum_l |d_l|^2\le\|\Pi X\|_2^2,\qquad
 \operatorname{tr}(XU^m)=N^{-1}\sum_l d_l e(m\theta_l).
\]
The first inequality holds because the diagonal algebra in that basis is contained in the commutant. For any interval of L clocks shift its start to zero by unimodular modulation of each \(d_l\). The Fejér weights of order \(4L\) dominate half the indicator on those L shifted clocks. The normalized kernel row satisfies
\[
  \sup_l N^{-1}\sum_k F_{4L}(\theta_l-\theta_k)
        \ll L(J^{-1}+L^{-1})
\]
by the pointwise kernel bound and (F11) summed on \(1/L\) shells, exactly as in TRACE-689 (C4). Expanding the quadratic form, using \(2|d_l d_k|\le|d_l|^2+|d_k|^2\) and keeping the factor \(N^{-2}\) gives
\[
 \sum_m|\operatorname{tr}(XU^m)|^2
  \ll (1+L/J)\frac1N\sum_l |d_l|^2
  \ll (1+L/J)\|\Pi X\|_2^2.
\]
This proves (F2), including its normalization for coincident labels. For the centered variant replace X by \(X-\operatorname{tr}(XU^*)U\). As U is a unit vector in the commutant, this is an orthogonal subtraction after \(\Pi\), so the bound is unchanged. For \(X=1_I(M)-|I|\mathbf1\) this centered scalar is exactly \(x_I(m)-|I|x_{\rm all}(m)\). None of these arguments requires a bound on the unmarked plateau.

## F6. Arbitrary Weyl marks and uniform nonzero-logarithmic-lag decay

We prove an almost isometric frame for many translated marks simultaneously. Continue to restrict **bare powers and physical lags** to at most \(J=\lfloor.004\log N\rfloor\) in absolute value. Only the number of different Weyl labels below can grow polynomially. All choices of labels in the entry bound are unrestricted.

Write \(J_0(q,p)=(p,-q)\), \(\Omega(v,w)=-v\cdot J_0 w\), \(D_v=(-1)^{v_1v_2}W_v\) using TRACE-747's ordinary Weyls. In eigenangle turns the raw product and covariance are
\[
 D_vD_w=e_N(2^{-1}\Omega(v,w))D_{v+w},\qquad D_v^*=D_{-v},\qquad
 MD_vM^{-1}=D_{Tv},\quad T=S^t .
\]
Here \(e_N(k)=e(k/N)\), \(2^{-1}\) is the inverse modulo N, and all raw labels are modulo N. Indeed the parity produced by adding the two ordinary labels is \((-1)^{v_1w_2+v_2w_1}=(-1)^{\Omega(v,w)}\); this changes the ordinary half in the product to the modular half. The covariance has no parity error because \(T\equiv I\bmod 2\). Thus with \(X_{a,v}=D_v M^a\)
\[
 X_{a,v}X_{b,w}=e_N(2^{-1}\Omega(v,T^a w))X_{a+b,v+T^a w},\qquad
 X_{a,v}^*=X_{-a,-T^{-a}v}.
\]
In this section b is a bare exponent; the notation b for the vector field in F2 is no longer needed. We claim, uniformly over \(v,w\in(\mathbb Z/N)^2\),
\[
 \left|\operatorname{tr}(X_{b,w}^* U^j X_{a,v} U^{-j})\right|
      \ll_\tau N^{-1/10}
 \quad (0<|a|,|b|,|j|\le J).                                     \tag{F12}
\]
The following proof estimates the **whole** projected derivative, including the contracting endpoint.

For \(X=X_{a,v},Y=X_{b,w}\), write \(R_U(X,Y;j)=\operatorname{tr}(Y^* U^j X U^{-j})\). Cyclicity gives
\[
 R_U(X,Y;-j)=\overline{R_U(Y,X;j)},\qquad
 R_U(X^*,Y^*;j)=\overline{R_U(X,Y;j)} .
\]
If \(|b|>|a|\) use the identity
\[
 R_U(X,Y;j)=R_{M U^{-1}M^{-1}}(M Y^*M^{-1},M X^*M^{-1};j).
\]
In the reverse chart with bare matrix \(M^{-1}\) the two powers are b and a respectively, and the respective raw labels are \(-T^{1-b}w,-T^{1-a}v\). After possible adjunction we may therefore take \(1\le j\le J\), \(1\le |b|\le a\le J\), using one of F2's two orientations. Under these choices the two word centers are \(F^j z\) and \(L^b F^j x+k_0\), where \(z=L^a x+h_0\), \(h_0=-J_0 v/N,\ k_0=-J_0 w/N\), with v,w now denoting the raw labels in the chosen orientation. This follows by testing \(U^j X\) against \(Y U^j\): the raw shift is on the **left** of the bare power. The constant translations do not alter any packet errors. Write
\(\mathcal G=F^j z-L^b F^j x-k_0\)
on lifts.

For clean scalar estimates set
\[
 s(x)=\frac{\sqrt2}{2\pi\tau}r(x),\qquad
 s(x)=\lambda^{-2}\big(s(Lx)-h(Lx)\big).
\]
Bounds in F2 give \(\|h\|_\infty\le65\) and \(\|\partial_s h\|_\infty,\|\partial_u h\|_\infty\le 500\cdot2\pi\), where \(\partial_s,\partial_u\) denote derivatives along the fixed eigenbasis vectors, not derivatives along the invariant graph. The second directional estimate follows from (F5) using the same harmonic bounds, since \(|v\cdot e_u|\le9\) on the support. The recursion then implies
\[
 \|s\|_\infty\le\frac{65}{\lambda^2-1}<2,\qquad
 \frac{\|\partial_s s\|_\infty}{2\pi}\le\frac{500}{\lambda^3-1}<2.6,
 \qquad
 \frac{\|Ds\|_\infty}{2\pi}\le
 \frac{500}{\lambda^3-1}+\frac{500}{\lambda-1}<107 .               \tag{F13}
\]
In particular \(\|r\|_\infty<9\tau\). For any input shift \(h_0\) put
\[
 \begin{split}
 h_{a,h_0}(y)
 &=\lambda^{-2(a-1)}\big(s(L^{a-1}y+h_0)-\lambda^{2a}s(L^{-1}y)\big)\\
 &=h(y)-s(y)+\lambda^{-2(a-1)}s(L^{a-1}y+h_0).
 \end{split}
\]
The two s terms have combined size at most 4 and combined \(\partial_s/(2\pi)\) bound at most \(2\cdot2.6\), since \(L^{a-1}e_s=\lambda^{1-a}e_s\). Consequently
\[
 \|h_{a,h_0}-44.1\cos(14\pi q)\|_\infty<24.4,\qquad
 \|\partial_s h_{a,h_0}/(2\pi)+308.7\sin(14\pi q)\|_\infty<189 .     \tag{F14}
\]

Use \(\mu,\xi\) from the common derivative bounds, and \(\mu_j(x)=\prod_{i=0}^{j-1}\mu_{F^i x}\), \(\xi_j(z)=\prod_{i=0}^{j-1}\xi_{F^i z}\). Working in the eigenbasis and applying the exact covector identity, define
\[
 \begin{split}
 \Theta(x)&=-\frac{\sqrt2}{2\pi\tau}\,
           \frac{\lambda^{2-a}}{\xi_j(z)}
                     p_{F^j z}D\mathcal G(x)v_s(x)\\
 &=h_{a,h_0}(Lx)
       +\frac{\mu_j(x)}{\xi_j(z)}
          \left[\lambda^{b-a+2}s(F^j x)-
                \lambda^{-b-a+2}s(F^j z)\right].                   \tag{F15}
 \end{split}
\]
Indeed the first projected derivative is \(\xi_j(z)(\lambda^a r(x)-\lambda^{-a}r(z))\); the subtracted one is \(\mu_j(x)(\lambda^b r(F^j x)-\lambda^{-b}r(F^j z))\). Both end contributions appear, regardless of the signs of b and of the original lag.

Here is the quantitative control of the last term of (F15). First
\[
 \lambda^{b-a+2}+\lambda^{-b-a+2}
 \le\lambda^2+\lambda^{2-2a}\le\lambda^2+1<35 ,
\]
using \(|b|\le a\) and the monotonicity of \(\lambda^x+\lambda^{-x}\) for nonnegative x. The bracket therefore has modulus at most 70. Second, from (F3)–(F4) and the common derivative formulas,
\[
 1/6<\mu_x\le1/5,\quad \xi_x\ge5,\quad
 \|D\mu\|_\infty,\|D\xi\|_\infty\le10^{14}\tau .
\]
For example differentiating \(H_{21}(Lx)\lambda r(x)+H_{22}(Lx)/\lambda\) uses \(\|DH\|_\infty\le10^{11}\tau,\ \|H_{21}\|\le10^{11}\tau\), and \(\|Dr\|_\infty\le10^{19}\tau\); the expression for \(\xi\) has at most the additional factor 6 from \(F\). In the following calculation differentiate along the **fixed** \(e_s\) in x, so \(D z\,e_s=\lambda^{-a}e_s\) and no large bare expansion enters the derivative of the ratio. Setting \(Q_j=\mu_j(x)/\xi_j(z)\) gives
\[
 |Q_j|\le 5^{-2j},\qquad
 |\partial_s\log Q_j|\le(6+1/5)10^{14}\tau\sum_{i<j}6^i
                       \le10^{15}\tau\,6^j .
\]
Finally \(DF^j(x)e_s=\mu_j(x)v_s(F^j x)-r(x)DF^j(x)e_u\), so (F13) implies
\[
 |\partial_s(s\circ F^j)(x)|/(2\pi)
             \le3\cdot5^{-j}+10^3\tau\,6^j .
\]
The derivative of the same expression at z with respect to the input x has another factor \(\lambda^{-a}\le1\). Combining these bounds, the last term of (F15) has size at most \(70\cdot5^{-2j}\le2.8\); its \(\partial_s/(2\pi)\) derivative has size at most
\[
   105\cdot5^{-3j}+10^{18}\tau(6/25)^j<1\qquad(j\ge1).               \tag{F16}
\]
The inequality at \(j=1\) uses the **sum** bound 35 above.

Where \(|\Theta|\le1\), writing \(y=Lx\), one has \(|\cos(14\pi y_q)|\le .65\) since \(24.4+2.8+1<44.1\cdot.65\). On each such cosine strip, not just at the sublevel points,
\[
 |\partial_s\Theta|/(2\pi)
 \ge \lambda^{-1}(308.7\sqrt{1-.65^2}-189)-1>6,
\]
with sign fixed by the sine. As in F2, slice the square in y along \(e_s\); the derivative of \(\Theta(L^{-1} y)\) has the extra factor \(\lambda\). This proves \(\operatorname{Leb}\{|\Theta|\le t\}\ll t\) simultaneously for \(0<t\le1\), all translated labels, all \(1\le |b|\le a\), all \(j\ge1\) and the two time orientations. It uses no lift comparison modulo an irrational coordinate: only the periodic derivatives enter here.

Outside this sublevel set, (F15) implies
\[
 \|D\mathcal G\|\ge \frac{2\pi\tau}{2\sqrt2}\lambda^{a-2}5^j t
                    \ge \tau t .
\]
Partition the physical square into boxes by integer subdivision with side comparable to \(c\tau t\,36^{-(a+j)}\). On every good box one physical component has one coordinate partial of modulus at least \(\tau t/16\) of fixed sign by the second derivative bound; its range oscillation is at most one by the first derivative bound, so a slice meeting the near-integer condition costs \(O(\rho/(\tau t))\). The number of boxes times their transverse width is \(O(36^{a+j}/(\tau t))\). Boxes without good points lie in the scalar sublevel set. After mesh thickening and packet comparison we obtain
\[
 |R_U(X,Y;j)|\ll_\tau t+
       t^{-2}36^{a+j}(\rho+C6^{a+j}/N)+8^{a+j}/(\rho\sqrt N).
\]
Take \(t=N^{-1/10}\), \(\rho=N^{-7/20}\). The exponents of the three error terms after t are bounded above by
\[
 .2-.35+.008\log36,\qquad .2-1+.008\log216,\qquad
 -.15+.008\log8 ,
\]
each strictly below \(-.1\). This proves (F12).

## F7. Simultaneous size, Wiener marks, and the genuine coherent energy

For any set \(\mathcal A\) of cardinality K (not the kick operator) consisting of distinct pairs \((a,v)\) with \(0<|a|\le J\), consider the \(JK\) vectors \(V^j X_{a,v}\), \(0\le j<J\). At equal lag and equal power, distinct raw Weyls have exactly zero inner product by Weyl orthogonality. At equal lag and distinct powers the off-diagonal bound is \(\lambda^J/N\) as in (Z0): the extra Weyl conjugation is diagonal on the Weyl basis, so the number of possibly contributing supertrace terms is unchanged. For all distinct lags apply (F12). The Gram therefore differs from the identity by at most
\[
           (K-1)\lambda^J/N + C_\tau JK N^{-1/10}                  \tag{F17}
\]
in operator norm. In particular for \(JK=o(N^{1/10})\), for example \(K\le N^{1/12}\), the family is asymptotically isometric with error uniform over the chosen pairs. This permits \(q^2\) distinct marks **at every power** if \(J^2q^2=o(N^{1/10})\), e.g. \(q\le N^{.04}\) eventually, including the coarse subgroup \(H_q\) when \(q\mid N\). It does not give a dimension-free frame on all Weyl labels.

Under this size condition,
\[
 \left\|\Pi\sum_{(a,v)\in\mathcal A} c_{a,v}D_v M^a\right\|_2^2
       \le \frac{1+o(1)}{J}\sum_{a,v}|c_{a,v}|^2                     \tag{F18}
\]
by averaging the first \(J\) translates under \(V=\operatorname{Ad}_U\) and applying the orthogonal fixed-space projection. The squared synthesis coefficients sum to \(\sum |c_{a,v}|^2/J\). Thus for the physical Heisenberg clock matrix
\[
 B_{m,(a,v)}=\sqrt{w_m}\operatorname{tr}(D_v M^a U^m)
\]
the squared operator norm satisfies \(\|B\|_{\rm op}^2\ll_\tau N/\log^2 N\) by F5. The same holds for the exact centered columns
\(\sqrt{w_m}(\operatorname{tr}(D_vM^a U^m)-\operatorname{tr}(D_v M^a U^*)\operatorname{tr}(U^{m+1}))\).
For each individual m, including arbitrary clocks outside the band, (F18) and duality against the commutant unit vector \(U^{-m}\) additionally give \(\sum_{\mathcal A}|\operatorname{tr}(D_v M^a U^m)|^2\le(1+o(1))/J\). The coefficient arrays maximizing this last bound may vary with m. The band operator bound, in contrast, applies to the **same linear combination throughout the band**.

Without any size bound on the Weyl supports, for \(X=\sum_{0<|a|\le J}\sum_v c_{a,v}D_v M^a\) one still has
\[
             \|\Pi X\|_2^2\le\frac{1+o(1)}{J}
                   \sum_a\left(\sum_v|c_{a,v}|\right)^2 .           \tag{F19}
\]
Indeed use just one arbitrary chosen Weyl per power. Put \(r_a=\sum_v|c_{a,v}|\), omit zero rows, and select \(v_a\) with probabilities \(|c_{a,v}|/r_a\) on each row. Then X is exactly the convex combination of \(\sum_a r_a(c_{a,v_a}/|c_{a,v_a}|)D_{v_a}M^a\) under the product probabilities. For each choice (F18) uses at most \(2J\) pairs. Jensen for the squared norm gives (F19); F5 gives the corresponding band and centered band estimates with this row-Wiener cost. No phases of the actual dynamics are randomized by this convexity argument. A claim with square-summable coefficients on unrestricted simultaneous Weyl supports would not follow. No \(a=0\) row is included: the entire transversality argument starts at \(a\ge1\), and the row would contain the identity, for which (F18) is false.

## Physical quasimodes in thin spectral arcs

The same near-isometry controls short arcs of the unitary
\(V=\operatorname{Ad}_U\) spectrum, not just its fixed point. For
\(X=\sum c_{a,v}D_vM^a\) in the frame and any center \(\theta\), modulate
the \(J\) synthesis coefficients at lag \(j\) by \(e(-j\theta)\).
On the \(V\)-spectral arc of radius \(1/(2J)\) around \(\theta\),
the resulting normalized geometric sum has modulus at least \(2/\pi\).
Consequently the squared norm of that spectral projection of \(X\)
is \(O(J^{-1}\sum |c_{a,v}|^2)\), uniformly in \(\theta\). The bare
arc approximation of F5 and contraction of spectral projections
give \(O(J^{-1})\) for \(X=1_I(M)-|I|\mathbf 1\), uniformly in \(I\).

Partition the physical eigenangle circle into arcs of width at most
\(1/(2J)\) with spectral projectors \(Q_B\), and choose any orthonormal
basis \(\psi_l\) adapted to their ranges, not necessarily an eigenbasis.
The block compression \(\sum_B Q_B X Q_B\) retains only physical
eigenphase differences in the foregoing \(V\)-arc around zero.
The mean of squared diagonal entries in this basis is bounded by the
normalized squared Hilbert--Schmidt norm of this compression. Thus
\[
  \frac1N\sum_{l=1}^N
       \big|\langle\psi_l,1_I(M)\psi_l\rangle-|I|\big|^2
       \ll_\tau J^{-1}
\]
uniformly over both partitions, the chosen adapted basis, and the
bare arc \(I\). To make the arc empirical discrepancy simultaneous,
test the \(K\) cumulative intervals ending at a grid of spacing \(1/K\).
Positivity sandwiches every cumulative interval between neighboring
grid intervals; any circular arc is a difference of two of them
up to wrap-around. Hence the mean squared supremum over bare arcs
is \(O_\tau(K/J+K^{-2})\). Taking \(K\) comparable to \(J^{1/3}\)
gives \(O_\tau(J^{-2/3})\). This is uniform bare-phase equidistribution
in density among these physical quasimodes; it does not bound
microscopic physical level counts or the unmarked form factor.
