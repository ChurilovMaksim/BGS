# Mesoscopic near-pair tensor escape by rescaled exact Weyl-chord semiclassics

**Registry:** BGS-TRACE-1262.


**Theorem.** For the literal physical kick \(K_N=\exp(iN\tau A_N)\), the tensor \(T_K=(\operatorname{Ad}K_N)^{\otimes2}\), and a relative Weyl shell \(r\le |v_1|_\infty\le2r\), \(r=r_N\to\infty,\ r\le cN\), one obtains a uniform one-step leakage from a *shrinking* total aperture \(|v_1+v_2|\lesssim \tau\epsilon r\), for exact low-total input \(|v_1+v_2|_\infty\le R\) having positive chord-center separation mass ≥epsilon. This covers the near-pair macroscopic chord limit \(r/N\to0\) even below the ordinary coherent \(\sqrt N\) scale, and \(R\lesssim_\epsilon\log r/\log\log r\) grows. The proof uses chord-space squeezed coherent windows and a rescaled exact finite Weyl calculus with effective parameter \(1/r\). It does not cover bounded relative labels, the intersection where both separations vanish, low-total inaccessible parts of the tensor transfer, or give the full unmarked canonical limit.

## 1. Exact chord-space generator and a rescaled quantization

Use the literal orthonormal Hilbert–Schmidt Weyl basis \(W_v\) of \(\operatorname{End}\mathbb C^N\), \(v\in G_N=(\mathbb Z/N)^2\), with centered integer representatives. The ordinary integer-lift Weyl product is \(W_kW_v=e([k,v]/(2N))W_{k+v}\), \(J(q,p)=(-p,q)\) in this label convention, \([k,v]=k\cdot Jv\). Integer aliases have unit signs, as in TRACE-659. Away from the centered residue seam the physical adjoint kick generator is exactly
\[
       N[A_N,W_v]=\sum_k 2iN g_k\sin(\pi[k,v]/N) W_{v+k}.  \tag{1}
\]
The finite generator support has \(|k|_1\le10\). On chord half-density variables \(a=v/r\), \(\theta\in\mathbb T^2\) conjugate to the chord label, set \(\eta=r/N\). Define
\[
       H_\eta(a,\theta)=\eta^{-1}
           [g(\theta+\eta J a/2)-g(\theta-\eta J a/2)] .    \tag{2}
\]
Its kth Fourier coefficient in θ is \(2i\eta^{-1}g_k\sin(\pi\eta[k,a])\), so (1) is \(r\,\mathrm{Op}_{r,N}(H_\eta)\) on the nonseam portion. All derivatives of (2) on fixed compact \(a\)-sets extend uniformly to \(\eta=0\) by a real divided difference; \(|H_\eta|\), \(|\partial_\theta H_\eta|\le C|a|\) everywhere, and every derivative involving at least one a derivative has a uniform global bound for \(0<\eta\le1\). Identical statements apply to the sum of the two Hamiltonians for the two chord factors, with the eight-dimensional rescaled phase-space variables \((a_1,a_2,\theta_1,\theta_2)\).

For any smooth symbol \(s(a,\theta)\) compactly supported in \(|a|\le A\) (here d=2 or d=4 chord coordinates) and periodic in θ, define its rescaled ordinary midpoint quantization on \(\ell²(G_N^d)\) by the shifts
\[
   \mathrm{Op}_{r,N}(s)e_v
      =\sum_{l\in\mathbb Z^d}s_l((v+l/2)/r)e_{v+l\bmod N},
      \quad s(a,\theta)=\sum_l s_l(a)e(l\cdot\theta) .       \tag{3}
\]
The tails with \(|l|_\infty>N/10\) are negligible in operator norm to arbitrary powers of N by smoothness and the norm bound for each weighted permutation. Thus one may choose any consistent unit alias signs on those tails; for the main part all nonzero coefficients are far from the seam when \(r\le cN,\ Ac<1/100\). In (3) this main part agrees with the exact centered chord convention without any alias phase. The full generator (1) is not compactly supported but has finite shifts and norm \(\le C N\); its exact alias actions outside this central region will not enter the main commutator terms.

## 2. Fixed-time rescaled Egorov, with uniform \(O(r^{-2})\) operator error

For the commutator of generator (1) with (3), the term of shifts k,l at ordinary final midpoint \(a=(v+(k+l)/2)/r\) is, after division by r in the generator,
\[
 H_{\eta,k}(a+l/(2r))s_l(a-k/(2r))
       -H_{\eta,k}(a-l/(2r))s_l(a+k/(2r)).
\]
For \(|l|\le N/10\), nonzero coefficients in either order keep all visited grid labels near the central residue chart because the symbol is compact and k bounded. Thus the displayed formula uses the exact physical generator, not an approximation of its aliases. Multiplication by \(ir\) and odd Taylor subtraction gives leading
\(i[l\cdot\partial_a H_{\eta,k}\,s_l
       -k\cdot\partial_a s_l\,H_{\eta,k}]\).
The error is bounded by
\[
       C r^{-2}(1+|l|)^4
                   \|s_l\|_{C_a^3}
\]
uniformly in a,η: in the Taylor paths a remains in a fixed compact neighborhood whenever a derivative of s_l is nonzero, all positive a derivatives of H are bounded, and the possible value of H at \(a\pm l/(2r)\) grows at most \(C(1+|l|)\). Smoothness supplies a summable Fourier bound. The omitted large-l contribution is \(O(N^{-M})\) for any fixed M after multiplication by the true generator norm CN, using additional Fourier derivatives. The leading bracket tails are as small. Identical estimates in d=4 follow with the finite set of shifts acting in either factor. This gives the full \(O(r^{-2})\) commutator remainder in operator norm by summing shift norms, uniformly \(r\le cN\).

For orientation, \(e(l\cdot\theta)\) in (3) shifts the chord-position argument by \(-l\); the physical state-map bracket for \(U=\exp(i\tau r\,\mathrm{Op}H)\) comes from differentiating \(U^*\mathrm{Op}s\,U\), hence is **minus** the displayed \(ir[\cdot,\cdot]\) coefficient. Under the physical coordinates \(z_\pm=\theta\pm\eta J a/2\), the signed two-copy symplectic form pulls back to \(-\eta\sum_i da_i\wedge d\theta_i\), and \(g(z_+)-g(z_-)=\eta H_\eta\). Thus this is exactly the actual pair classical kick \((\Phi_\tau,\Phi_\tau)\) in these coordinates, with \(\Phi_\tau\) the same state-map orientation as the literal positive-exponent kick in TRACE-1177. Equivalently this follows directly from the two left/right Bopp symbols \(g(\theta\pm\eta J a/2)\) in (1). Swapping the two chord orientations and replacing J by its negative consistently has no effect on aperture magnitudes or the mixed-difference argument below. All physical pair differences have magnitude \(\eta|a|\).

Denote by \(C_\eta\) the classical map on the rescaled \((a,\theta)\) coordinates so obtained (and by its product the two-factor map). For fixed times \(|t|\le\tau\) its flow and every fixed derivative on compact a-sets are uniformly bounded in \(0\le\eta\le1\), including η=0, by smoothness and the bounds \(|\dot a|\le C|a|,\ |\dot\theta|\le C\). A compactly supported symbol pulled along the flow stays in one fixed compact a-set. Choose c small enough for the above no-seam argument on these sets. Integrate the commutator residual by Duhamel and exact unitarity. Therefore for every fixed compact smooth symbol and its uniformly bounded propagated family,
\[
       \|T_K^*\mathrm{Op}_{r,N}(s)T_K
             -\mathrm{Op}_{r,N}(s\circ C_\eta^{\times2})\|
                                  \le C_s r^{-2}.          \tag{4}
\]
This is a fixed-time estimate at the effective chord scale r, not an ordinary \(1/N\) Egorov bound applied to symbols with uncontrolled \(N/r\) derivatives. No assumptions on primality are used.

## 3. Squeezed finite chord coherent windows

In d=4 chord-position coordinates use \(\gamma_r(v)=c_r\exp(-\pi |v_c|²/r)\) normalized in \(\ell²(G_N^d)\). Its width is \(O(\sqrt r)\) labels and its momentum width \(O(r^{-1/2})\). For \(u\in G_N^d,\ t\in N^{-1}G_N^d\) put \(\gamma_{u,t}(v)=e(-t\cdot v)\gamma_r(v-u)\). Exact finite shift/modulation commutation gives the tight frame \(N^{-d}\sum_{u,t}|\gamma_{u,t}\rangle\langle\gamma_{u,t}|=I\) (equivalently sum modulations first). Define \(\mathrm{AW}_{r,N}(s)=N^{-d}\sum s(u/r,t)|\gamma_{u,t}\rangle\langle\gamma_{u,t}|\). It is positive for sampled nonnegative s. For a fixed compact smooth symbol as in (3),
\[
            \|\mathrm{AW}_{r,N}(s)-\mathrm{Op}_{r,N}(s)\|
                                    \le C_s r^{-1/2}.       \tag{5}
\]
Here is the direct comparison without presuming an external rescaled Weyl theorem. In the matrix element v+l,v, Fourier summation in t gives
\(\sum_u s^{\mathrm{disc}}_l(u/r)\gamma_r(v+l-u)\gamma_r(v-u)\),
where the discrete Fourier coefficient is the ordinary s_l plus all N aliases, bounded uniformly to arbitrary powers of N for \(|l|_\infty\le N/10\). We may restrict this l range throughout at negligible operator cost since the large centered l coefficients of the smooth symbol are rapidly decreasing (also for the discrete coefficients). Because u is in the compact a support, when v is far from the central chart one window factor is exponentially small \(e^{-cN²/r}\), even after summing u and all l. Otherwise the small-l terms use ordinary real centered coordinates with no wrap (take |v|≤N/4 and the small c above). Replace the coefficient s_l(u/r) by its value at the final midpoint \((v+l/2)/r\). The norm error per shift is at most
\[
  \|\nabla_a s_l\|_\infty
      \sum_u |u-v-l/2|\,|\gamma_r(v+l-u)\gamma_r(v-u)|/r
           \le C\|\nabla_a s_l\|_\infty(1+|l|)/\sqrt r .
\]
This follows by Cauchy-Schwarz, the Gaussian second moment \(O(r)\), and the triangle inequality; Gaussian extensions beyond the central chart cost the negligible tails just bounded. The remaining overlap differs from 1 by at most \(C|l|/\sqrt r\) by the scalar Gaussian unit-shift norm \(O(r^{-1/2})\) and telescoping (the centered endpoints at the wrap have exponentially small magnitude). These two errors are summable over l by the fixed smooth Fourier moments, giving (5). The same proof applies to any family with uniformly compact support and uniformly bounded seminorms, including (4).

In this chord representation, physical common translations of the four points are simultaneous center shifts \(t_1\mapsto t_1+t,\ t_2\mapsto t_2+t\) on these product squeezed windows (with possible fixed J/sign on the common grid, immaterial). Exactly the same total-character decomposition argument as §4.3 of native_relative_tensor_trapped_translation_orbit_rigidity holds: on input \(P_R\), each sampled Husimi probability along the common translation grid agrees with a nonnegative trigonometric polynomial in t of coordinate frequency ≤\(2R\), because the common translation acts diagonally by the total chord characters. This is exact for these squeezed windows by their plain shift/modulation definition; no product of ordinary physical coherent packets is needed.

## 4. Classical mixed-difference escape at the rescaled chord shell

Fix \(\epsilon>0\). Consider \(|a_1|_\infty\in[1/2,3]\), rescaled total \(a_1+a_2=0\), and center separation \(\operatorname{dist}(\theta_2-\theta_1,0)\ge\epsilon\). Take \(\eta\le c\) small so the physical first chord \(d=\eta J a_1\) has no seam and \(|d|\asymp\eta\). The physical points are \((x+d,x,y,y+d)\), where \(x=\theta_1-d/2,\ y=\theta_2-d/2\) so \(b=y-x=\theta_2-\theta_1\). After the physical kick the ordinary small-lift total chord is
\[
   \tau[\Delta_d B(x)-\Delta_d B(y)]
       =-\tau\Delta_d\Delta_b B(x),\qquad B=(\Phi_\tau-\mathrm{id})/\tau .
\]
It has norm \(O(\tau\eta)\) uniformly. The actual finite Fourier certificate for B at \(D=\{e_1,e_2,e_1+e_2\}\) is already in TRACE-1177: coefficients of \(B_0\) are \(-i J k g_k\) with \(|g_k|\ge1/400\), \(B-B_0\) has tiny fixed C⁰ bound. Thus \(|\widehat B(k)|\ge1/500\) for each label. Among those three labels at least two character deviations for d are ≥\(c_0\eta\), and at least two for b ≥\(c_0\epsilon\), by the unimodular-pair argument in the prior translation-orbit note. There is a common label. Hence the physical total chord *divided by η*, as a vector function of a common translation t, has an ordinary Fourier coefficient of magnitude ≥\(c_1\tau\epsilon\), and its sup norm is ≤\(C_2\tau\) by a bounded first derivative of B. Its L² norm is therefore at least \(c_1\tau\epsilon\), so a Haar set of translations of measure at least \(c_3\epsilon²\) has magnitude ≥\(c_1\tau\epsilon/2\). This is a one-step analytic physical statement, not a long-time conjugacy derivative assertion.

Choose fixed small \(\delta_{\rm out}=c_1\tau\epsilon/8\). A q-output cutoff with \(0\le q_o\le1\) equal to one near zero and supported in \(\{|a_1+a_2|<\delta_{\rm out}\}\) thus loses one on that positive translation fraction. This conclusion holds also for input \(|a_1+a_2|\le\delta_{\rm in}\) with \(\delta_{\rm in}>0\) sufficiently smaller than \(\delta_{\rm out}\): adjust \(a_2\) to \(-a_1\); the rescaled classical map (2) has a uniformly bounded derivative, so the rescaled output total changes by \(O(\delta_{\rm in})\), while the center separation is unchanged. All normalized coordinates stay in a fixed compact a-set. Let \(\chi_o\) be a smooth compact \(0\le\chi_o\le1\) in \(a_1,a_2\), identically one on all these output a-values. Then the classical loss \(s_o=\chi_o(1-q_o(a_1+a_2))\) is nonnegative, and **equals one** on the same translation fraction. Its pullback by the actual kick is uniformly smooth in the rescaled variables and η by §2, so sampling the translation set to the N-grid gives ≥\(\eta_\epsilon N²\) grid points with loss ≥1/2, uniformly on the entire input set just described. This uses the same Lipschitz and nearest-cell argument as §4.1 of the preceding note.

## 5. Uniform near-pair quantum leakage

Let \(\psi\) be a normalized two-chord state with exact centered \(|v_1|_\infty\in[r,2r]\), total character \(|v_1+v_2|_\infty\le R\), and \(R/r\to0\). Here all labels in these supports can be treated as ordinary integer representatives when \(r\le cN\); in particular v2 is near -v1. Use a smooth compact input cutoff \(\chi_i(a_1,a_2)\), identically one on these input labels eventually, supported where \(1/2\le|a_1|_\infty\le3,\ |a_1+a_2|\le\delta_{\rm in}\). Then its exact midpoint quantization is a diagonal multiplier equal to one on ψ, and (5) shows the initial squeezed Husimi mass outside this region is \(O_\epsilon(r^{-1/2})\). Let \(\beta_\epsilon(\theta_2-\theta_1)\in[0,1]\) be a fixed smooth center-separation test supported where distance ≥epsilon, and denote its positive squeezed anti-Wick operator by \(B_{\epsilon,r,N}\). No comparison for this globally noncompact symbol is needed.

On each sampled point in the input shell region and center separation ≥epsilon apply the discrete band-limited translation estimate (8) of the prior note to the exact squeezed Husimi polynomial of §3 and the positive translation set of §4. This initial region is translation invariant. Sum over all such grid points, averaging the common translations using their exact grid bijections, then include the remaining nonnegative masses. The resulting expectation is
\[
  \langle\psi,\mathrm{AW}_{r,N}(s_o\circ C_\eta^{\times2})\psi\rangle
     \ge\kappa_{R,\epsilon}\langle\psi,B_{\epsilon,r,N}\psi\rangle
                        - C_\epsilon r^{-1/2},
 \qquad
 \kappa_{R,\epsilon}\ge\exp[-C(1+R)\log(C(1+R)/\eta_\epsilon)] .
\]
This is the same elementary discrete Lagrange/Remez lemma, with \(R\le c_\epsilon N\), not a new continuous weight assumption. The error is from discarding the small initial Husimi leakage only. Use (4),(5). The symbol \(s_o\) is independent of θ and compact in rescaled labels, so its quantization is exactly a positive diagonal multiplier bounded by \(I-Q_{\rm out}\), where \(Q_{\rm out}\) is the exact total-residue multiplier \(q_o((v_1+v_2)_{\rm centered}/r)\). Indeed within the compact physical chart there is no sum seam; outside it \(s_o=0\). We conclude
\[
  \boxed{\quad
   \langle T_K\psi,(I-Q_{\rm out})T_K\psi\rangle
     \ge \kappa_{R,\epsilon}\langle\psi,B_{\epsilon,r,N}\psi\rangle
                            - C_\epsilon r^{-1/2} .\quad} \tag{6}
\]
In particular for \(R\le c_\epsilon'\log r/\log\log r\) and small fixed \(c_\epsilon'\), \(\kappa_{R,\epsilon}\ge r^{-1/8}\) for large r. This gives a positive quantitative leakage for a sequence of states carrying fixed positive center-separation mass, even for \(r/N\to0\) far below the ordinary \(N^{-1/2}\) physical chord resolution. The output total aperture is proportional to r with a very small fixed constant depending on \(\tau,\epsilon\); it is parametrically larger than the logarithmic input aperture. This is not escape from a fixed macroscopic total aperture of size O(N). It can be applied to the full actual step by taking ψ to be the state after the exact bare metaplectic relabeling; that map sends chord labels and total label by the exact invertible integer linear map, changing a fixed shell/range by bounded factors (one may use finitely many comparable shells or state the incoming-before-kick hypothesis directly). No arbitrary multi-step contraction is asserted from one shell estimate, and no estimate is given for the simultaneous near-both-pairing intersection or bounded r.



## 6. Full logarithmic input strip and exact incoming-bare extension

Use the independently audited improved discrete Remez bound of native_discrete_remez_logarithmic_total_aperture_sharpening.md to replace the original coefficient lower bound by \(c_\epsilon e^{-C_\epsilon R}\). Its hypotheses hold unchanged for the exact squeezed coherent translation polynomials, which have the same finite N-grid degree \(2R\); no dependence on the window width enters that purely finite estimate. Therefore in (6) the full range \(R\le a_\epsilon\log r\) (small enough fixed positive coefficient) already gives \(\kappa\ge r^{-1/8}\), still larger than the \(O_\epsilon(r^{-1/2})\) error. (Here the sampling grid remains N; it is the effective semiclassical **error** that determines the use of \(\log r\).)

The input relative shell can be taken between any fixed positive bounds \(c_1r\le |v_1|\le C_1r\) rather than [r,2r], by adjusting the fixed compact a support, small \(c\) in r≤cN, and the quantitative lower bound proportional to the minimum \(|a_1|\) in §4. In particular the exact one-step bare metaplectic permutation may be incorporated for the full \(T_N=(\operatorname{Ad}U_N)^{\otimes2}\): its relative and total covectors transform by one fixed invertible integer linear map, preserving comparable shell bounds and changing the input logarithmic total bandwidth by at most a fixed factor in the central no-wrap regime. Apply the enlarged-shell theorem to the post-bare, pre-kick input as a **single state**, with the positive center-separation test defined in that incoming kick chart (or its exact bare pullback). This avoids any summation of separate comparable shell components and their interference. The full-step output is exactly the kick output in (6).
