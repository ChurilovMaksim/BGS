# A two-step \(N^{-2}\) native equal-offset norm gap from direct backward stripes

**Registry:** BGS-TRACE-1907. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate prospective improvement, not a replacement of the earlier \(N^{-22}\), \(N^{-6}\), or \(N^{-4}\) proofs.** Retain their literal native odd-\(N\) operator \(U_N=\exp(iN\tau A_N)M_N\), \(\tau=10^{-80}\), equal-coordinate-offset two-traceless range, chronological generators \(D_j\), and compression \(A\). Use the exact Weyl phases and twisted Fourier algebra of [the polynomial \(N^{-22}\) proof](native_equal_offset_polynomial_norm_gap.md), and the native position coefficient calculation and pointwise position separation of [the \(N^{-4}\) proof](native_equal_offset_three_clock_position_gap.md). No polar Fourier average or scaled commutator is needed here.

**Theorem.** For all sufficiently large odd \(N\),
\[
                 \boxed{\quad \|A^2\|\le1-10^{-200}N^{-2}.\quad}             \tag{1}
\]
In particular \(\|A^m\|\le\exp(-10^{-200}N^{-2}\lfloor m/2\rfloor)\). Both observations are now backward chronological; this returns from the earlier three-step bound to a two-step estimate. It is a true polynomial norm-power bound uniform in \(N\), but still does not decay at the Heisenberg scale \(m\asymp N\).

## 1. Backward conjugates and the uniform analytic strip bound

Write \(v_0=(0,1)\), \(w=S^{-1}v_0=(-4,3)\), \(w_2=S^{-2}v_0=(-24,17)=6w-v_0\), \(C_u=W_u\otimes W_{-u}\), \(D_j=(U\otimes U)^jD_0(U\otimes U)^{-j}\), and \(P_s\) for the stripe \(a_1-a_2=s\bmod N\), a contraction in the twisted weighted coefficient algebra. Use the same \(\Omega((a,b),(c,d))=ad-bc\) and \(W_kW_l=e^{\pi i\Omega(k,l)/N}W_{k+l}\). For complex \(t\), the native identity \(U(t)^{-1}=M^{-1}\exp(-iNtA_N)\) gives the chronological expressions using exact inverse factors:
\[
 D_{-1}(t)=\exp(-iNt\operatorname{ad}A^-_\Sigma) C_w,\qquad
 D_{-2}(t)=\exp(-iNt\operatorname{ad}A^-_\Sigma)
               \exp(-iNt\operatorname{ad}A^{--}_\Sigma) C_{w_2},
\]
where \(A^-_\Sigma=\operatorname{Ad}(M^{-1}\otimes M^{-1})A_\Sigma\) and \(A^{--}_\Sigma=\operatorname{Ad}(M^{-2}\otimes M^{-2})A_\Sigma\). Each transformed kick coefficient mass is \(<4\). Their support lengths are at most 68 and 398 respectively, since \(S^{-2}=\left(\begin{smallmatrix}17&-24\\-12&17\end{smallmatrix}\right)\) and native labels satisfy \(|a|\le1,|b|\le9\). At radius \(\rho=.05\), the combined norm is \(<4(e^{3.4}+e^{19.9})<3\cdot10^9\).

In the notation of the initial norm-gap proof, stripped conjugates \(B_1=D_{-1} C_w^{-1}, B_2=D_{-2} C_{w_2}^{-1}\) have order-\(j\) Taylor coefficient norm at radius .05 bounded by \(C^j\), with \(C=10^{17}\), uniformly in \(N\), on \(|t|\le R=10^{-24}\). Indeed each nested commutator of order \(j\) before stripping has label length at most \(82+398j\le500(j+1)\); the next \(iN\)-scaled commutator costs at most \(2\pi\cdot398\cdot500(j+1)\) times the incoming weighted coefficient. Stripping the initial Weyl leaves total weight bounded by the product of the shift weights. Division by \(j!\) and, for two exponentials, the binomial summation, give the asserted bound since \(2\pi\cdot398\cdot500\cdot3\cdot10^9<10^{17}\). This represents the actual matrix exponential by absolute convergence at finite \(N\), and the resulting series is uniformly convergent at this radius. In particular
\[
           \|B_1-I\|_{.05},\|B_2-I\|_{.05}\le2C|t| .                      \tag{2}
\]
There is no \(N\tau\ll1\) assumption.

Let \(E=P_{-8}D_{-1}=L C_w\), \(L=P_0 B_1\) as in the earlier backward anchor. The zero first derivative is exact, since a transformed native label has first coordinate \(3a-4b\), and for \(N>1000\) the zero stripe requires \(3a=4b\), hence \(a=b=0\) whose derivative is zero. Thus
\[
                  L'(0)=0,\qquad \|L-I\|_{.05}\le2C^2|t|^2.                \tag{3}
\]
The same zero derivative holds for the ordered product \(L_6=\prod_{j=0}^5\operatorname{Ad}(C_w)^j L\), with \(E^6=L_6 C_w^6\). The bare Weyl recurrence \(C_{w_2}D_0=\omega_- C_w^6\), \(\omega_-=e_N(-24)\), follows from \(\Omega(w_2,v_0)=-24\). Hence set
\[
         G_s(t)=t^{-1}P_s(D_{-1}E^{-1}-I)=t^{-1}P_s(B_1 L^{-1}-I),
 \quad   F_s(t)=t^{-1}P_s(\omega_-^{-1}D_{-2}D_0 E^{-6}-I)
                         =t^{-1}P_s(B_2 L_6^{-1}-I).
\]
These divided functions extend holomorphically to zero and their first jets there are exactly the stripes of \(B_1'(0),B_2'(0)\); no derivative of the anchor survives at any stripe. The actual inverses exist by the Neumann series. On the disk, \(\|L-I\|\le2C^2R^2=2\cdot10^{-14}\), \(\|L^{-1}-I\|\le4C^2|t|^2\) and \(\|L_6^{-1}-I\|\le100C^2|t|^2\) by multiplying six inverse factors. Using (2), even the larger bound \(4C+100C^2 R<10^{19}\) suffices for \(\|G_s(t)\|_{.05},\|F_s(t)\|_{.05}\). Cauchy's bound from the disk \(R\) therefore gives
\[
   \|G_s(\tau)-G_s(0)\|_{.05},\ \|F_s(\tau)-F_s(0)\|_{.05}<2\cdot10^{-37}.
                                                                            \tag{4}
\]

## 2. Direct stripe selectors with exact native coefficients

Recall \(A_N=\sum_k c_k W_k\), \(c_{-k}=\overline{c_k}\). The first-shore first-jet multiplier for a negative kick stripped conjugate with \(C_u\) is
\[
            -iN[1-e_N(\Omega(u,k))]c_k\longrightarrow
                  -2\pi\Omega(u,k)c_k ,
\]
obtained by differentiating \(\exp(-iNt\operatorname{ad} B)(C_u)C_u^{-1}\). The paired second-shore label \(-k\) has the *same* symplectic multiplier, since its anchor is \(-u\), and conjugate coefficient. In \(G_s(0)\) the first jets use \(A^-_\Sigma\) at \(u=w\); in \(F_s(0)\) they use \(A^-_\Sigma+A^{--}_\Sigma\) at \(u=w_2\). For all our stripes there are no modular aliases at \(N>1000\), since the transformed hop magnitudes are at most \(17+24\cdot9=233\).

**Position modes.** For \(b=1,2,7\), take stripe \(s=-4b\) in \(F_s(0)\). For \(A^-_\Sigma\) the first-shore equation \(3a-4b'=-4b\) forces \(a=0,b'=b\). For \(A^{--}_\Sigma\), the equation \(17a-24b'=-4b\) forces \(a=0\) modulo 4 and therefore \(a=0\); it would then require \(b=6b'\), impossible for \(b=1,2,7\). Thus the sole surviving paired Weyl labels are \(k=bw\) on the first shore and \(-k\) on the second, from the native pure position coefficient \(c_{(0,b)}\). Here \(\Omega(w_2,bw)=-4b\). The actual coefficients, as calculated in the \(N^{-4}\) proof, are
\[
 c_{(0,1)}=\frac1{20}-\frac{i}{200},\quad
 c_{(0,2)}=-\frac{i}{400},\quad c_{(0,7)}=\frac9{20}.
\]
Divide by the limiting first coefficient \(8\pi b c_{(0,b)}\) (modulus \(>.01\)). These three direct normalized stripe observables approximate
\[
 H_b=x^b+r_b y^b,\quad x=W_w\otimes I,\quad y=I\otimes W_{-w},\quad
 r_1=(99+20i)/101,\ r_2=-1,\ r_7=1.
                                                                            \tag{5}
\]
Powers of \(W_w\) are exactly \(W_{bw}\), since \(\Omega(w,w)=0\).

**Mixed pair separation.** Take stripe \(s=7\) in both \(G_7(0)\) and \(F_7(0)\). For \(A^-_\Sigma\), \(3a-4b=7\) uniquely selects \((a,b)=(1,-1)\): modulo 4 it requires \(a=1\). For \(A^{--}_\Sigma\), \(17a-24b=7\) uniquely selects \((-1,-1)\): modulo 24 the possibilities for \(a=-1,0,1\) are \(7,0,17\). Both transformed labels coincide at \(k_*=(7,-5)\), respectively \(S^{-1}(1,-1)=S^{-2}(-1,-1)\). Here \(\Omega(w,k_*)=-1\) and \(\Omega(w_2,k_*)=1\). Use the literal coefficients
\[
 c_{(1,-1)}=-e^{-i\alpha_0}/400,\quad c_{(-1,-1)}=-e^{i\alpha_0}/400,
 \quad \cos\alpha_0=-3/5,\quad\sin\alpha_0=4/5.
\]
The limiting first coefficients are \(\alpha=2\pi c_{(1,-1)}\) in \(G_7\) and \(\beta=-2\pi(c_{(1,-1)}+c_{(-1,-1)})=-2\pi(3/1000)\) in \(F_7\), both modulus \(>.01\). The two normalized limits are
\[
 W_{k_*}\otimes I+r\,I\otimes W_{-k_*},\qquad
 W_{k_*}\otimes I+I\otimes W_{-k_*},\qquad r=e^{2i\alpha_0},\quad |1-r|=8/5 .
\]
Thus solve the two scalar equations to isolate the single-shore Weyls \(W_{k_*}\otimes I,I\otimes W_{-k_*}\).

All first-jet coefficient errors from the finite multiplier to its limit in these selections are \(<10^{12}/N\) in radius .05: use \(|iN(1-e_N(\omega))-2\pi\omega|\le2\pi^2\omega^2/N\) (same magnitude for the negative multiplier), \(|k|_1\le49\) on the selected support, \(|\omega|\le41\cdot49\), total coefficient mass \(<8\) and \(e^{.05\cdot49}<12\). For \(N\ge10^{60}\) this is negligible in (4). Normalization and the mixed separation cost \(<10^3\), giving the five actual generated operators \(\widetilde H_b,A_1,A_2\) each within \(10^{-33}\) in radius .05 of the corresponding ideal operator in (5) or isolated mixed single-shore Weyl. No long average was used: the backward transformed native support directly selects each desired paired mode by a single exact \(P_s\).

## 3. Defects and robust joint-position separation without an exact matching assumption

Work at the literal \(\tau\). Assume \([X,D_0]=0\), and let \(e_X=\max(\|[X,D_{-1}]\|_{\rm HS},\|[X,D_{-2}]\|_{\rm HS})\). Every stripe projection contracts the commutator norm since it is an average of conjugations by \(D_0\). Thus \(\|[X,E]\|\le e_X\) and \(\|[X,E^{-1}]\|\le4e_X\) using \(\|E^{-1}\|_{\rm op}\le2\). The product rule before division bounds \(G_s,F_s\) defects by respectively \(6e_X\) and \((2^6+6\cdot2^5\cdot4)e_X=832e_X\). After division by \(\tau\), normalization and separation, all five actual extracted defects are at most \(10^{87} e_X\). Also \(E\) itself is within \(10^{-123}\) in radius .05 of \(C_w\): by (3), \(\|(L-I)C_w\|_{.05}\le2C^2\tau^2 e^{.05\cdot14}<10^{-123}\).

Let \(M_X\) be the maximum defect with the four elementary one-shore Weyls, as in the earlier proof. Every integral tensor Weyl of label \(k\) has defect \(\le |k|_1 M_X\) by unitary word telescoping. Thus each of the five *ideal* operators from §2 and the ideal \(d=C_w=xy\) has commutator defect bounded by
\[
                         B_X=10^{87} e_X+10^{-31} M_X                      \tag{6}
\]
using \(\sup_{t\ge0} t e^{-.05t}<8\), the \(10^{-33}\) approximation bound and the much smaller anchor error.

The position pointwise inequality of the earlier \(N^{-4}\) proof can now be made robust: the \(x,y\) in (5) commute and are unitary, hence have a common orthonormal eigenbasis. On each arbitrary matrix entry let the associated unit-circle eigenvalues be \(x,y,x',y'\), with \(d=xy,d'=x'y'\). There is **no** assumption \(d=d'\). Replace \(y'\) temporarily by \(y''=xy/x'\), so the pairs \((x,y),(x',y'')\) have equal product and \(|y''-y'|=|d-d'|\). The earlier exact matched estimate says
\[
 |x-x'|=|y-y''|\le100\max_{b=1,2,7}
              |(x^b+r_b y^b)-(x'^b+r_b (y'')^b)|.
\]
For completeness, in the matched case, dividing by \(|x-x'|\) when nonzero gives \(|1+u+\cdots+u^{b-1}|\,|1-r_b z^b|\), where \(u=x'/x,z=y/x'\). If \(|1-r_1z|\ge.01\), use \(b=1\). Otherwise \(z\) lies within .01 of \(z_0=(99-20i)/101\), so \(|1+z^2|\ge198/101-.02>1\). Then \(b=2\) detects if \(|1+u|\ge.01\); otherwise \(|1+u+\cdots+u^6|\ge1-21\cdot.01=.79\) and \(|1-z^7|>1-.07=.93\), since \(z_0^7=(18712692999099-105567879836140i)/107213535210701\) has \(2\Re z_0^7<1\). This proves the claimed matched estimate in all cases. For the arbitrary pairs, telescoping gives \(|(y'')^b-(y')^b|\le b|d-d'|\). Also \(|y-y'|\le|y-y''|+|d-d'|\). Therefore
\[
 \max(|x-x'|,|y-y'|)
 \le100\max_{b=1,2,7}|(x^b+r_b y^b)-(x'^b+r_b (y')^b)|+701|d-d'|.
\]
Multiply by the modulus of the corresponding entry of \(X\) and take the Euclidean norm over entries; use the triangle inequality and bound the maximum by the square root of the sum of squares. This gives
\[
 \max(\|[X,x]\|,\|[X,y]\|)
 \le100\left(\sum_{b=1,2,7}\|[X,H_b]\|^2\right)^{1/2}
                +701\|[X,C_w]\|\le1000 B_X .                                \tag{7}
\]
There is no projection onto the commutant of \(C_w\) and no division by a small spectral spacing. The correction term in (7) is controlled directly by the actual backward anchor.

## 4. Integer primitive reconstruction, absorption, and initial-state two-step loss

Now use the exact unimodular pair \(w=(-4,3)\), \(k_*=(7,-5)\): \(\Omega(w,k_*)=-1\), and
\[
                 5w+3k_*=(1,0),\qquad 7w+4k_*=(0,1).                     \tag{8}
\]
Products of powers of the two inferred single-shore Weyls therefore give each primitive Weyl exactly up to a scalar phase. This uses integral words of lengths 8 and 11, not dimension-dependent Bezout coefficients. On the second shore use the negatives; inverses have equal commutator norm. Equations (6)–(8) imply \(M_X\le10^4 B_X\), hence
\[
                     M_X\le10^{91}e_X+\tfrac12 M_X.
\]
By the primitive Weyl Parseval inequality of the first polynomial proof, \(M_X\ge2N^{-1}\|X\|\) when \(X\perp I\otimes I\). Thus
\[
               \boxed{\quad e_X\ge10^{-91}N^{-1}\|X\|,
                         \quad [X,D_0]=0,\ X\perp I\otimes I.\quad}         \tag{9}
\]
Unlike the earlier two-step argument, apply this backward-clock coercivity to the **initial** unit vector \(X\) in the actual equal-offset two-traceless range. Let \(P=\Pi_{\rm eq}\), \(V=\operatorname{Ad}(U\otimes U)\), \(\ell_1=\|(I-P)VX\|\), \(\ell_2=\|(I-P)V A X\|\). Pythagoras gives \(L=1-\|A^2X\|^2=\ell_1^2+\ell_2^2\). Also \(\|V^2 X-A^2 X\|\le\ell_1+\ell_2\) by the unitary triangle inequality. Hence
\[
 \|[X,D_{-1}]\|=\|[VX,D_0]\|\le2\ell_1,\qquad
 \|[X,D_{-2}]\|=\|[V^2X,D_0]\|\le2(\ell_1+\ell_2)\le2\sqrt{2L}.
\]
The initial vector is scalar-orthogonal, so (9) yields \(L\ge 10^{-182}/(8N^2)\). Taking square roots and a conservative constant gives (1). The argument uses the actual fixed map and two actual chronological monitor losses, without Floquet group closure, perturbative \(N\tau\) or any dimension factor in the reconstruction other than the final primitive Poincaré \(N^{-1}\).

This advances the sufficient decay scale to \(N^2\log N\), with a map-dependent constant. It does not evaluate the true pinned Heisenberg-band subtotal, does not address other transfer sectors, and is not the full BGS result.
