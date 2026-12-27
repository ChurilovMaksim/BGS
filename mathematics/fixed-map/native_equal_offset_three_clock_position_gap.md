# A three-step \(N^{-4}\) native equal-offset norm gap from the backward clock and position odd modes

**Companion to BGS-TRACE-1902.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate prospective improvement, not a replacement of the earlier \(N^{-22}\) and \(N^{-6}\) two-step proofs.** Retain their exact literal native odd-\(N\) operator, \(\tau=10^{-80}\), equal-coordinate-offset two-traceless range, chronological generators \(D_j\), and compression \(A\). Use the exact Weyl phases, twisted Fourier algebra, and first-jet comparison in §§1–3 of [the polynomial \(N^{-22}\) proof](native_equal_offset_polynomial_norm_gap.md), and the controlled long polar conjugation and exact Fourier selector of §§1–2 of [the \(N^{-6}\) proof](native_equal_offset_polar_Fourier_gap.md). No changed kick, effective noise, or approximate monitor is introduced.

**Theorem.** For all sufficiently large odd \(N\),
\[
                 \boxed{\quad \|A^3\|\le1-10^{-200}N^{-4}.\quad}             \tag{1}
\]
In particular \(\|A^m\|\le\exp(-10^{-200}N^{-4}\lfloor m/3\rfloor)\). This is a true three-step norm contraction, not a two-step estimate. It is still much weaker than Heisenberg-time decay. The improvement uses the additional *backward* chronological conjugate to recover the zero-hop stripe to first order, then exploits the actual position odd modes to eliminate the second sequential polar Fourier average. Thus only one factor of \(N\) is spent in propagating defects before the final primitive Poincaré inequality.

## 1. Backward anchor with vanishing first-order zero stripe

Use \(v_0=(0,1)\), \(v=(4,3)\), \(v_2=(24,17)=6v-v_0\) as in the earlier two proofs, and put \(v_{-1}=S^{-1}v_0=(-4,3)=6v_0-v\). Write \(C_w=W_w\otimes W_{-w}\), \(D_j=(U\otimes U)^jD_0(U\otimes U)^{-j}\), and \(P_s\) for the stripe \(a_1-a_2=s\bmod N\). For complex \(t\) define the chronological expressions using exact inverse factors at the complex parameter. The native identity \(U(t)^{-1}=M^{-1}\exp(-iNtA_N)\) gives
\[
 D_{-1}(t)=\exp(-iNt\,\operatorname{ad}A^-_\Sigma)(C_{v_{-1}}),
 \qquad A^-_\Sigma=\operatorname{Ad}(M^{-1}\otimes M^{-1})A_\Sigma .
\]
The support length of this transformed kick is at most 68 since the entrywise absolute values of \(S^{-1}\) and \(S\) agree, and coefficient mass is \(<4\). The same nested-commutator estimate in §1 of the \(N^{-22}\) proof gives the stripped Taylor coefficients of \(B_-(t)=D_{-1}(t)C_{v_{-1}}^{-1}\) at \(\rho=1/4\) bounded by \(C^j\) in order \(j\), with \(C=10^{14}\), on \(|t|\le R=10^{-20}\). The initial label length \(14\le82\) satisfies precisely the previous support bound.

Set \(E^-_0=P_{-8}D_{-1}(t)=L^- C_{v_{-1}}\), \(L^-=P_0 B_-(t)\). Then
\[
                     (L^-)'(0)=0,\qquad
                  \|L^- -I\|_{.25}\le2C^2|t|^2.                           \tag{2}
\]
Indeed the first derivative of the stripped expression consists of single-shore transformed kick labels, with hop \(3a-4b\) for native labels \(|a|\le1,|b|\le9\) (and the negative stripe sign for the second shore). For \(N>200\), zero stripe requires \(3a=4b\), hence \(a=b=0\). The constant Weyl term has zero commutator. This proves the exact vanishing of the first derivative, not only its limiting value. The Taylor bound summed from order two proves (2).

The bare Weyl recurrence is \(C_{v_{-1}} C_v=\omega'_N D_0^6\), \(\omega'_N=e_N(-24)\) since \(\Omega(v_{-1},v)=-24\). Consequently the true generated matrix
\[
 E_v=\omega'_N(E^-_0)^{-1}D_0^6=J_v C_v,
 \qquad J_v=\operatorname{Ad}(C_{v_{-1}}^{-1})(L^-)^{-1}
\]
has \(\|J_v-I\|_{.25}\le4C^2|t|^2\), with \(J_v'(0)=0\), by the Neumann series and (2). In contrast to the earlier forward zero-stripe anchor, this expression has *no* first-order position contamination. All inverse operations are actual algebra inverses.

## 2. First-order full stripe observables

Define
\[
 G_s^{\rm all}(t)=t^{-1}P_s(D_1 E_v^{-1}-I),\quad s=-1,0,1,
 \qquad
 F_s^{\rm all}(t)=t^{-1}P_s(\omega_N^{-1}D_2D_0 E_v^{-6}-I),\quad s=\pm1 ,
\]
where \(\omega_N=e_N(24)\), so \(C_{v_2}D_0=\omega_N C_v^6\). These functions extend holomorphically to zero and have coefficient norm \(<10^{16}\) at radius .25 on the disk \(R\). In detail \(D_1 E_v^{-1}=B_vJ_v^{-1}\), with \(\|J_v^{-1}-I\|\le8C^2|t|^2\). For the second expression let \(J_6=\prod_{j=0}^5\operatorname{Ad}(C_v)^j J_v\) in order, so \(E_v^6=J_6 C_v^6\); its stripped expression is \(B_{v_2}J_6^{-1}\). The inverse product bound gives \(\|J_6^{-1}-I\|\le100 C^2|t|^2\) by multiplying six factors, since \(8C^2 R^2=8\cdot10^{-12}\). Now use \(\|B_v-I\|,\|B_{v_2}-I\|\le2C|t|\) from the earlier proof; divide the product increment by \(t\). Even the larger bound \(100C^2 R+4C<10^{16}\) suffices. All bounds are at radius .25.

Because \(J_v'(0)=J_6'(0)=0\), the first jets are exactly the stripes of the native \(D_1,D_2\) stripped derivatives (finite \(N\)). Thus for \(s=\pm1\), the limiting paired modes and transformed-support calculation of §§2–3 of the \(N^{-22}\) proof apply unchanged; at \(k_*=(-1,-1)\) the two families yield
\[
 \alpha(W_{k_*}\otimes I+r\,I\otimes W_{-k_*}),\qquad
 \beta(W_{k_*}\otimes I+I\otimes W_{-k_*}),
 \quad |\alpha|>.01,\quad|\beta|>.1,\quad|1-r|=8/5.                         \tag{3}
\]
For \(s=0\) the native first jet has only pure position labels \(k=(0,b)\), \(|b|\le9\). At each nonzero \(b\) the paired limiting coefficient on the first shore is \(2\pi\Omega(v,k)c_k=8\pi b c_k\), and on the second shore \(8\pi b c_{-k}\), where \(c_{-k}=\overline{c_k}\). (The opposite-shore conjugation uses \(-v\) and its paired label is \(-k\).) Directly from the actual native kick Fourier coefficients, in particular
\[
 c_{(0,1)}=\frac1{20}-\frac{i}{200},\quad
 c_{(0,2)}=-\frac{i}{400},\quad
 c_{(0,7)}=\frac9{20}.                                                     \tag{4}
\]
All three first coefficients \(8\pi j c_{(0,j)}\), \(j=1,2,7\), have modulus \(>.01\). Write \(x=Z\otimes I\), \(y=I\otimes Z^{-1}\). Their normalized selected leading operators are
\[
        H_j=x^j+r_j y^j,\qquad
        r_1=(99+20i)/101,\quad r_2=-1,\quad r_7=1.                          \tag{5}
\]

Use the *forward* anchor \(E_0=P_8D_1=L_0 C_v\) to define the same exact unitary polar \(U_0=P(E_0)\) and the long Fourier average
\[
 \mathcal Q_{(s,b)}(O)=N^{-1}\sum_{m=0}^{N-1}
            e_N[-m(4b-3s)]\operatorname{Ad}(U_0)^m(O).
\]
Its comparison with the bare \(C_v\) average at radius .15 costs \(<8\cdot10^{-46}\) for the present functions, by §2 of the \(N^{-6}\) proof: their radius-.20 norm is the same \(<10^{16}\), the anchor logarithm bound is \(\le4\cdot10^{-65}\), and the long-power lemma is uniform for \(m<N\). The bare average is precisely the desired paired-mode selector at \(t=0\) since all first-jet labels in their respective stripes have distinct \(4b-3s\bmod N\) for \(N>200\). Taylor Cauchy on the disk \(R\) costs \(<2\cdot10^{-44}\) in radius .15 for substitution \(t=\tau\) by zero. The remaining finite-\(N\) first-jet coefficient difference from its limit is \(<10^9/N\) there (the selected support \(|k|_1\le10\), total coefficient mass \(<8\), \(|\Omega|\le410\), exactly as previously, with the harmless factor \(e^{1.5}\)). For \(N\ge10^{60}\) the total error is \(<3\cdot10^{-44}\).

Normalize the two selected expressions in (3) and solve the two equations to get \(A_1,A_2\) within \(10^{-39}\) in radius .15 of \(W_{k_*}\otimes I,I\otimes W_{-k_*}\) respectively. Normalize the three selected \(s=0\) expressions as in (4) to get \(\widetilde H_j\) within \(10^{-39}\) in the same norm of \(H_j\). These five actual generated observables require only the single level of exact long Fourier averages.

## 3. Exact defect costs for the five extracted operators

At literal \(\tau\), suppose \([X,D_0]=0\), and put \(e_X=\max_{j=-1,1,2}\|[X,D_j]\|_{\rm HS}\). Stripe projection commutes with the \(X\)-commutator and contracts its norm (unitary average). Thus \(\|[X,E^-_0]\|,\|[X,E_0]\|\le e_X\). All \(E^-_0,E_v,E_0\) and their inverses have matrix op norm \(\le2\) by the stripped estimates and exact unitary bare Weyls. The inverse rule gives \(\|[X,E_v]\|\le4e_X\) and \(\|[X,E_v^{-1}]\|\le16e_X\). The product rule before division bounds the \(G_s^{\rm all}\) commutator by \(18e_X/|\tau|\). For \(F_s^{\rm all}\), a conservative bound before division from the six-factor inverse product and the \(D_2,D_0\) factors is \((2^6+6\cdot2^5\cdot16)e_X=3136e_X\). In particular all these commutators are \(<10^{85}e_X\). The same estimates hold for adjoints by applying them to \(X^*\), which has precisely the same generator defects for unitary \(D_j\).

The forward anchor polar has \(\|[X,U_0]\|\le10e_X\) by §1 of the \(N^{-6}\) proof. Hence the defect of each actual Fourier average is at most
\[
             \|[X,O]\|+2N\|O\|_{\rm op}\|[X,U_0]\|
                          <10^{86}N e_X .
\]
The coefficient normalizations and linear separation in (3) increase this bound by a factor \(<10^3\). All five extracted operators therefore obey
\[
          \|[X,A_1]\|,\|[X,A_2]\|,\|[X,\widetilde H_j]\|
                             \le10^{89} N e_X.                            \tag{6}
\]
This is the only dimension factor in the reconstruction.

## 4. A pointwise position separation on every exact equal-offset block

The special three position-mode phases (5) imply a uniform quantitative separation avoiding a second long average. On matrix entries of \(X\) in the physical coordinate basis, its exact commutation with \(D_0=xy\) means that nonzero entries can occur only between diagonal values \((x,y),(x',y')\) on the unit circles with \(xy=x'y'\). Temporarily using the same symbols for these scalar values, put \(u=x'/x\) and \(z=xy/(xx')\). Then
\[
 \Delta_j=(x^j+r_j y^j)-(x'^j+r_j y'^j)=(x^j-x'^j)(1-r_j z^j).
\]
For \(x\ne x'\), the exact quotient gives
\[
   \frac{|\Delta_j|}{|x-x'|}=
       |1+u+\cdots+u^{j-1}|\,|1-r_j z^j|.                                 \tag{7}
\]
If \(|1-r_1z|\ge1/100\), the \(j=1\) difference detects \(|x-x'|\). Otherwise \(z\) lies within .01 of \(z_0=r_1^{-1}=(99-20i)/101\). Then
\[
          |1+z^2|\ge 2|\Re z_0|-.02=198/101-.02>1 .
\]
If additionally \(|1+u|\ge .01\), use \(j=2\). In the remaining case \(u\) lies within .01 of \(-1\), so
\[
       |1+u+\cdots+u^6|\ge1-21\cdot .01=.79
\]
by telescoping the six powers relative to \(-1\). Also
\[
 z_0^7=(18712692999099-105567879836140i)/107213535210701,
 \qquad |1-z_0^7|>1
\]
(the strict bound follows from unit modulus and twice the numerator's real part being smaller than the denominator). Thus \(|1-z^7|\ge|1-z_0^7|-.07>.93\), and \(j=7\) detects the position difference. The case \(x=x'\) is automatic. Since \(xy=x'y'\), also \(|y-y'|=|x-x'|\). The resulting uniform pointwise inequality is
\[
     |x-x'|=|y-y'|\le100\max_{j=1,2,7}|\Delta_j|.
\]
Summing its square times the squared matrix entries of \(X\) gives the exact Hilbert–Schmidt estimate for the ideal diagonal operators:
\[
    \max(\|[X,Z\otimes I]\|,\|[X,I\otimes Z^{-1}]\|)
         \le100\left(\sum_{j=1,2,7}\|[X,H_j]\|^2\right)^{1/2}.            \tag{8}
\]
Crucially this uses the information on the *exact* equal-offset blocks; it would not be a pointwise inequality for arbitrary unrelated pairs of two-shore positions.

## 5. Absorption, primitive Poincaré and the three-step monitor

Let \(M_X\) be the maximum commutator defect with the four elementary one-shore position/momentum Weyls. Every integral tensor Weyl of label \(k\) is a phase times their word of length \(|k|_1\), so its commutator defect is \(\le |k|_1M_X\). At radius .15, all five approximation errors \(<10^{-39}\) in §2 therefore have commutators \(<10^{-37}M_X\), since \(\sup_{t\ge0}t e^{-.15t}<3\). By (6), each ideal operator \(H_j,W_{k_*}\otimes I,I\otimes W_{-k_*}\) has commutator defect at most \(B_X=10^{89}N e_X+10^{-37}M_X\). Apply (8) to obtain the position primitive defects \(\le200B_X\). Multiplying the mixed primitive by its shore's position primitive gives its momentum primitive up to an exact phase:
\[
 W_{(-1,-1)}W_{(0,1)}=e^{-\pi i/N}W_{(-1,0)},\qquad
 W_{(1,1)}W_{(0,-1)}=e^{-\pi i/N}W_{(1,0)} .
\]
Their defects are \(\le201B_X\); signs can be reversed since a unitary and its inverse have identical commutator norms. Thus \(M_X\le 201 B_X\le10^{93} N e_X+\frac12M_X\). Primitive-Weyl Parseval for scalar-orthogonal \(X\), exactly as in §4 of the \(N^{-22}\) proof, gives \(M_X\ge2N^{-1}\|X\|\). We conclude
\[
  \boxed{\quad e_X\ge10^{-93}N^{-2}\|X\|,
                \qquad [X,D_0]=0,\quad X\perp I\otimes I.\quad}             \tag{9}
\]

For a unit vector \(X\) of the actual equal-offset two-traceless range let \(Y=A^2 X\) and define the three actual orthogonal-projection losses
\[
 \ell_j=\|(I-\Pi_{\rm eq})V A^{j-1} X\|,\quad j=1,2,3,\qquad
 L=1-\|A^3X\|^2=\ell_1^2+\ell_2^2+\ell_3^2 .
\]
As in the previous two-step monitor proof, \([Y,D_0]=0\), \(Y\perp I\otimes I\), and the first two losses imply \(\max(\|[Y,D_1]\|,\|[Y,D_2]\|)\le5\sqrt L\). The third loss supplies the *additional backward clock*,
\[
           \|[Y,D_{-1}]\|=\|[VY,D_0]\|
            \le 2\|(I-\Pi_{\rm eq})VY\|=2\ell_3\le2\sqrt L .
\]
If \(L\le1/2\), then \(\|Y\|\ge\|A^3X\|\ge1/\sqrt2\). Equation (9) yields \(5\sqrt L\ge 10^{-93}N^{-2}/\sqrt2\), hence \(L\ge 10^{-188}N^{-4}\). The other case is immediate. Taking a square root and retaining a conservative constant gives (1).

This is a norm-power estimate on the actual native compression. It improves the sufficient polynomial scale to \(N^4\log N\) (with a map-dependent constant), not the Heisenberg scale. In particular no estimate for the full pin or tensor holonomy is asserted, and the previous two-step claims remain as stated.
