# Canonical comparable three-port relinkings: exact slide weights and signed cancellation

**BGS-TRACE-772.** This is a selected, unmarked contribution of the original pinned map \(F=\Phi_\tau L\), \(\tau=10^{-80}\), in odd dimensions and zero boundary character. Both the exact original coherent/comb coefficients and the [explicit corrected trace representation](physical_native_corrected_prequantum_bridge.md) are covered. The new steps beyond the [intrinsic free-time aperture](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md) are a covariant normalization of **both** half-density coordinates and an exact telescope across all presentations of each physical pair. The earlier aperture selected a patch on which a presentation was unique; it did not provide this canonical slide weight.

## 1. Statement

Use \(w(x)=16(1-4|x-3/2|)_+^2\), the \(N^{-2}\) band normalization, and \(m\) in \([5N/4,7N/4]\). Put
\[
 \delta=N^{-49/100},\qquad R=\sqrt N\delta=N^{1/100}.
\]
As in [the intrinsic free-time aperture, §§1–3](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md), take independent integers \(d_1,d_2\in[7m/25,3m/10]\), \(d_3=m-d_1-d_2\), a good rooted primitive source with arc order \(A,B,C\), all source anchors, the true primitive periodic target in order \(A,C,B\), and all target roots. The good-source test excludes a long self-tracking at a different source translation; choose its fixed tracking tolerance first, and the lens threshold \(\rho_0>0\) sufficiently smaller. In the normalized area-compatible product chart at the first port \(a\), write \(b=\Psi_a(u,s)\), \(c=\Psi_a(v,t)\), and let
\[
 D=u-v,\quad U=\max(|u|,|v|,|u-v|),\quad S=\max(|s|,|t|,|s-t|).
\]
The lens is \(U,S\le\rho_0\), \(D,v>0\), and \(1/10\le D/v\le10\). Section 2 defines new coordinates \(D',S',v',T'\) and areas \(J_1=D'S'\), \(J_2=v'T'\). Use nonzero nonnegative smooth masks \(\eta\) compactly supported in \((1/2,2)\) and \(\kappa\) compactly supported in \(\mathbb R^2\). They may have plateaus equal to one. Let \(\psi:[0,\infty)\to[0,1]\) be smooth nondecreasing, zero through 1 and one from 2 onward. The presentation weight is
\[
 \Omega=\eta(v'/D')\,\kappa(J_1/\delta^2,J_2/\delta^2)
             [\psi(\lambda_aD'/\delta)-\psi(D'/\delta)] .                 \tag{1}
\]
Here \(\lambda_a\) is the local unstable expansion in the normalized frame, \(5<\lambda_a<6\). Include the transpose with the transposed same real weight.

For a pair in the support, the sum of (1) over **all** its lens presentations is exactly \(\eta(v'/D')\kappa(J_1/\delta^2,J_2/\delta^2)\), independent of the presentation. The forward and transpose supports are disjoint. In particular any pair in this branch with a good eligible presentation \(U,S=O(\delta)\) in both invariant plateaus has weight one. The support includes only the comparable positive unstable gaps (and their transposes), the smooth invariant action window, and this specified relinking and timing.

Let \(A_N\) denote the sum of moduli of the exact complex orbital products with the above pair weights and band normalization. Let \(P_N,M_N\) be the weighted sums of the positive and negative magnitudes of their real parts. With \(A_\eta=\int_0^\infty\eta(y)\,dy/y\), \(L_F=\int_{\mathbb T^2}\log\lambda_a\,da>\log5\), and \(C_*=46117/4200000\), the signed sum is \(O(N^{-41/200})\), and
\[
 A_N\sim C_*L_F A_\eta \left(\int_{\mathbb R^2}\kappa\right) N^{26/25},
 \qquad
 P_N=A_N/\pi+O(N^{-41/200}),\quad M_N=A_N/\pi+O(N^{-41/200}).              \tag{2}
\]
In particular the total absolute real mass is asymptotic to \(2A_N/\pi\), not to \(A_N\). This is signed deletion on a canonically weighted physical family; it does not evaluate arbitrary hard cutoffs, degenerate gap ratios, the primitive complement, the full form factor, or CUE.

## 2. Exact covariant, triangular half-density coordinates

Use the normalized chart in [TRACE-599 §2(4)](physical_native_four_switches_intrinsic_cell.md#2-a-real-four-corner-identity-for-phase-and-half-density). Its density \(\rho_a\) satisfies \(\rho_a(U,0)=\rho_a(0,S)=1\) and its tangent frame at the origin is the adapted symplectic frame. Charts and densities have uniform bounds and a fixed positive Hölder exponent jointly in the center and local coordinates. Since \(F\) preserves the foliations, its chart map to the chart at \(Fa\) has separated components \((f(U),g(S))\). Area preservation gives
\[
 \rho_{Fa}(f(U),g(S))f'(U)g'(S)=\rho_a(U,S).
\]
Restricting to each axis makes both derivatives constant. Their values at zero are \(\lambda_a,\lambda_a^{-1}\). Thus on local overlaps
\[
 F\Psi_a(U,S)=\Psi_{Fa}(\lambda_aU,\lambda_a^{-1}S),\quad
 \rho_{Fa}(\lambda_aU,\lambda_a^{-1}S)=\rho_a(U,S).                      \tag{3}
\]
The lens is fixed small enough that the rectangles needed for coordinate inversion, inverse evolution and the first step beyond either end of the lens are included in these overlaps. No bare constant expansion is substituted for \(\lambda_a\).

Write \(j_a(x,y)=\int_0^x\int_0^y\rho_a(\xi,\zeta)\,d\zeta\,d\xi\). By [the intrinsic three-seam identity, §3](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#3-exact-isolated-three-seam-phase-and-half-density), the action is the area of the broken leaf loop, with its exact prequantum deck factors and no Planck-scale linearization. Its two components and classical paired measure are
\[
 J_1=j_a(v+D,s)-j_a(v,s),\quad J_2=j_a(v,t),\qquad
 A(v,D,s)B(v,t)\,dD\,ds\,dv\,dt,
\]
where \(A=\sqrt{\rho_a(v+D,s)\rho_a(v,s)}\) and \(B=\sqrt{\rho_a(v,t)}\). The forward phase is \(e(-N(J_1+J_2))\), \(e(x)=e^{2\pi ix}\); changing the holonomy convention conjugates it. The two areas are separately invariant by (3).

Fix \(a,v,J_1\) and find \(s_r\) from \(J_1=j_a(v+r,s_r)-j_a(v,s_r)\). For \(r\) between \(D\) and \(v\), \(\partial_sJ_1\in[r/2,2r]\); the inverse remains on the enlarged chart by \(|s_r|\le 2|J_1|/r\) and the bounded ratio. Define
\[
 G_a(v,r,J_1)=\frac{A(v,r,s_r)}{\partial_sJ_1(v,r,s_r)}-\frac1r,\qquad
 D'=D\exp\!\left(\int_v^D G_a(v,r,J_1)\,dr\right),\quad S'=J_1/D'.        \tag{4}
\]
At fixed \(v,J_1\), \(\partial_D\log D'=A/\partial_sJ_1>0\). Changing \(s\) to \(J_1\), then \(D\) to \(\log D'\), gives \(A\,dD\,ds=d(\log D')\,dJ_1=dD'\,dS'\) as positive measures. In particular this is valid for both signs of \(J_1\), including zero. Since \(G=O(|s_r|^\alpha/r)\) for some uniform \(\alpha>0\), \(D'/D\) lies in \([.99,1.01]\) after shrinking the lens, and is \(1+O(\delta^\alpha)\) on the shrinking support. Under (3), inverse \(s_r\) contracts and \(G_{Fa}(\lambda_av,\lambda_ar,J_1)=\lambda_a^{-1}G_a(v,r,J_1)\). Because the reference \(v\) also scales by \(\lambda_a\), \((D',S')\mapsto(\lambda_aD',\lambda_a^{-1}S')\) exactly. A fixed reference independent of \(v\) would not give this covariance.

For the next change, hold \(D',J_1\) fixed. Find \(t_r\) from \(J_2=j_a(r,t_r)\) for \(r\) between \(D'\) and \(v\), and set
\[
 v'=v\exp\!\left(\int_{D'}^{v}
    \left[\frac{\sqrt{\rho_a(r,t_r)}}{\partial_t j_a(r,t_r)}-\frac1r\right]\,dr\right),
 \qquad T'=J_2/v'.                                                      \tag{5}
\]
The solver and its positivity have the same bounds since \(D'/v\) stays bounded. Now \(\partial_v\log v'=B/\partial_tj_a>0\) at fixed \(D',J_2\). Therefore the **combined** positive measure is exactly
\[
 A B\,dD\,ds\,dv\,dt
   =d(\log D')\,d(\log v')\,dJ_1\,dJ_2
   =dD'\,dv'\,dS'\,dT'.                                                 \tag{6}
\]
The ordering is important: the second Fubini change is conditional on the *new* \(D'\), not the old \(D\). No transverse differentiation of the chart is needed. The reference \(D'\) has the covariance already proved, so \(v'\mapsto\lambda_av'\) and \(T'\mapsto\lambda_a^{-1}T'\). Consequently \(v'/D'\), \(J_1\), and \(J_2\) are exact slide invariants. At \(J_i=0\) the corresponding integrand vanishes and the change is nonsingular.

For the support in (1), \(D'\in[\delta/6,2\delta]\), \(v'/D'\in[1/2,2]\), and \(|J_i|\le C_\kappa\delta^2\). Every such set of transformed coordinates has an inverse: first solve (5) at fixed \(D',J_2\) over \(v/D'\in[1/4,4]\), then (4) at fixed \(v,J_1\) over \(D/v\in[1/10,10]\); positive derivatives and the near-identity ratios give strict endpoint margins. The recovered \(u,v,s,t=O(\delta)\) lie in the interior of the lens. With a fixed enlargement the scaled functions have polynomial-in-\(\delta^{-1}\) Hölder moduli. Indeed each area inverse loses at most \(C/\delta\), all denominators are \(\gtrsim\delta\), all endpoints are comparable to \(\delta\), and the underlying charts and \(\lambda_a\) are uniformly Hölder. This suffices for Gibbs transfer; it does not assert high transverse derivatives of the original coordinates.

## 3. Exact slide multiplicity on physical pairs

For a fixed rooted physical pair, recover the translations of source time relative to target time on the three matched arcs. In target order they are \(c_0,c_0+d_2,c_0+d_1+d_2\), with positive cyclic gaps \(d_2,d_1,d_3\) and unique largest gap \(d_3\). Compare two presentations by overlaying their arcs. By the good-source rule, an interval of overlap of length \(B=\lceil100\log N\rceil\) forces equality of the two translations; every macroscopic arc has an overlap that long. Hence the translation set agrees, its largest gap recovers \(c_0,d_1,d_2\), and only a common shift of the two anchors is possible. The arc for \(c_0\) has length \(d_1<m/2\); its overlap with its shift by \(|E|\le m/2\) is \((d_1-|E|)_+\), and at most three mismatched pieces have length \(<B\). Thus \(|E|<3B\). This puts all presentations on one short lift of the cyclic clock.

At each seam, the earlier outgoing and later incoming forecasts both follow the physical target within the fixed lens shadow tolerance during this common shift. At the final endpoint extend the incoming forecast by one exact step when necessary. The three port gaps therefore stay in a common enlarged product chart throughout. By (3), \(U\) increases forward, \(S\) decreases, and the signs and \(D/v\) are preserved. Between two lens endpoints every intermediate date is in the lens. Its reordered prediction uses only forecasts from the two old descriptions at each date, so its unique true shadow is the **same** physical target by expansivity; these are not different relinkings. Conversely a one-step extension that remains in the lens changes predictions only by \(O(\rho_0)\), and gives the same target by the same expansivity argument. The slides are therefore one maximal integer interval \([i_-,i_+]\) of presentations of this pair. It cannot reach \(B\) consecutive dates of simultaneous port tracking, by the good-source exclusion. Its forward failure is \(U_{\mathrm{next}}>\rho_0\), hence \(U_{i_+}\ge\rho_0/6\); its backward failure is \(S_{\mathrm{prev}}>\rho_0\).

On any nonzero presentation, the immediately preceding date remains inside the lens for large \(N\) and has \(D'\le2\delta/5\). So \(\psi(D'_{i_-}/\delta)=0\). At exit \(D'_{i_+}\asymp U_{i_+}\) by the positive comparable branch, hence both its pulse and the one-step-forward pulse equal one. By (3)–(5) the bracket in (1) is exactly the *next minus current* pulse. It sums to one, and the masks are invariant at each step. If an eligible pair has only a known \(O(\delta)\) presentation in the invariant plateaus, the backward exit still requires \(\gtrsim\log(\rho_0/\delta)\) steps since \(S\) can grow by at most 6 per step. The backward contraction of \(D'\) by at least 5 puts its entry below \(\delta\); forward exit is as before. It is counted once even if the known presentation is not itself in the crossing support.

For the transpose, at an admitted forward date the inverse order is \(B,A,C\), with reference ports exponentially close to \((u,0),(0,t),(v,s)\) in the forward chart. Their unstable labels have ordering \(0<v<u\) and separations comparable to \(\delta\). Changing to another appropriately centered chart changes the unstable leaf label by an increasing separated coordinate; the sign is stable under exponential tracking errors. In the inverse order the two differences \(v_{\rm inv}\) and \(D_{\rm inv}\) are both negative. If a positive reverse presentation existed its source would also be good. Overlay it with the obvious inverse tracking: the same translations and synchronized slide are forced, and both forecasts remain in the enlarged charts. Signs cannot flip under (3). Thus there is no overlap with the transpose. Conjugation of the product here is simply the pair swap, not an antiunitary identification. Good-source exclusions and imprimitive targets cost negligible weighted mass by the displacement-density and fixed-schedule shadow injectivity estimates in [the intrinsic proof, §2](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#2-source-regularity-primitive-pairs-and-unrestricted-timing-count). A same-orbit target with one translation would also force a forbidden long incorrect match.

## 4. Exact Fourier factor and physical error

At fixed \(a\) put \(x=D'/\delta\), \(y=v'/D'\), \(z_i=J_i/\delta^2\). Equation (6) becomes \(\delta^4(dx/x)(dy/y)\,dz_1\,dz_2\). The phase is \(e[-R^2(z_1+z_2)]\); no other dependence on the \(z_i\) remains outside \(\kappa\). The pulse mass is
\[
 \int_0^\infty[\psi(\lambda_ax)-\psi(x)]\,\frac{dx}{x}=\log\lambda_a
\]
by changing variables in a truncated integral and using the exact end plateaus. With \(\widehat\kappa(\xi)=\int\kappa(z)e(-\xi\cdot z)\,dz\), the classical fixed-center multiplier is **exactly**
\[
 \delta^4\log\lambda_a\,A_\eta\,\widehat\kappa(R^2,R^2).                 \tag{7}
\]
The transpose gives the conjugate, and the absolute version replaces the transform by \(\int\kappa\). Smoothness gives arbitrary polynomial decay \(O_L(R^{-2L})\) in (7).

For clarity, transfer the exact oscillatory integral rather than multiplying a pointwise \(O(1/N)\) error by the large absolute family. On the nonzero support the finite-to-isolated action and half-density errors are exponentially small in \(m\), including after multiplication of the action by \(N\). The corrected scalar feedback has a \(1/2\)-Hölder graph and ratio error \(O(\delta^{1/2}/N)\) across the matched strings. For the original implicit coefficients the first physical jet is \(C^{.99}\) by [TRACE-599 §4](physical_native_four_switches_intrinsic_cell.md#4-the-actual-scalar-phase-through-the-first-physical-jet); the order-\(h^2\) terms cost \(O(N^{-2}\log N)\) by separating the \(O(\log N)\) seam dates from the decaying tracking tails. The good roots and physical shadow estimates are the ones in [the intrinsic proof, §§2–3](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#2-source-regularity-primitive-pairs-and-unrestricted-timing-count). This transfer uses neither equality of the original and corrected scalar jets nor an individual replacement on macroscopic orbits.

As in [the intrinsic proof, §5](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#5-quantum-correction-uniform-gibbs-transfer-and-the-full-canonical-window), centered words of length \(O(\log N)\) approximate this test to any fixed polynomial precision; the polynomial Hölder bounds after (6) apply also to the pulse and the scaled phase. The compact masks vanish outside the interior of the enlarged support of volume \(O(\delta^4)\). Relative cyclic three-block Gibbs transfer gives exponentially small mixing errors for these macroscopic gaps. For the original implicit amplitudes use the relative short-cylinder comparison to the pressure-zero \(h=0\) state (TRACE-599 (17)), at cost \(O(\delta^4 N^{-2}\log N)\) per placement. The outside pressure factor \(e^{mP_h}=1+O(1/N)\) multiplies the already-canceled main term. At \(h=0\) the independent mark measure is physical area, so integration of (7) in \(a\) gives \(L_F\). These same relative estimates apply to the bounded Lipschitz tests below.

After \(N^{-2}\) normalization there are \(O(N^3)\) weighted placements across the band: \(m^2\) anchor/root choices, \((m/50+O(1))^2\) independent lengths, and the sum over \(m\). Thus the signed bound is
\[
 O_L\!\left(NR^{4-2L}+R^4\delta^{1/2}+R^4\log N/N\right)
       =O(N^{-41/200})
\]
with \(L=64\). Rooted source summation already counts all source roots. The transpose doubles the nonoscillating coefficient; using \(\int x^4w(x)\,dx=46117/3360\) gives \(2\cdot 50^{-2}\cdot46117/3360=C_*\). With \(\delta^4=N^{-49/25}\) this proves the \(A_N\) assertion in (2). The same estimates prove the signed bound for either amplitude convention.

## 5. Positive and negative mass of the real part

Because the pair weights are nonnegative, passing from presentations to their exact summed pair weight commutes with taking positive or negative parts of the real product. The two periodic functions \(\max(\cos\theta,0)\), \(\max(-\cos\theta,0)\) each have mean \(1/\pi\). Subtract this mean. Their Fourier coefficients are \(O((1+|n|)^{-2})\) by bounded variation of the piecewise smooth first derivative. For every nonzero harmonic the same exact integral (7) now has \((nR^2,nR^2)\) in the transform. The absolutely summable harmonic estimate recovers the same arbitrary power decay. Positive part, negative part and modulus are Lipschitz in the complex product, so the localized scalar, orbit-tracking and relative Gibbs errors of §4 apply to the differences from \(A_N/\pi\). Transposition preserves the real part and the modulus. This proves both estimates in (2) within the same pair selection, with no change of masks or counting rule.

[Finite verification receipts](../../evidence/research/20261215_canonical_comparable_relinking/README.md) distinguish the analytic statement from exact finite and numerical checks.
