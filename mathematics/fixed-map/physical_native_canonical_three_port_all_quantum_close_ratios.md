# A canonical smooth umbrella for all quantum-close three-port unstable orderings

**BGS-TRACE-773.** This concerns the actual unmarked original pinned map \(F=\Phi_\tau L\), \(\tau=10^{-80}\), odd dimensions and zero boundary character. Both the exact physical coherent/comb coefficients and the [explicit corrected unmarked amplitudes](physical_native_corrected_prequantum_bridge.md) are covered. It extends the [canonical comparable branch](physical_native_canonical_comparable_relinking.md), which uses bounded positive ratios and a particular cyclic order. Here the exact coordinates allow polynomially skew gaps, either sign of each stable coordinate, and either resonance axis. A single smooth selection includes every prescribed inner close pair apart from negligible absolute exceptions. The signed result is for that **smooth umbrella**, not for the hard inner set alone; its outer part can compensate the inner part.

## 1. Statement

Use the [free timing and good-source construction](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md): \(5N/4\le m\le7N/4\), independent lengths \(d_1,d_2\in[7m/25,3m/10]\), \(d_3=m-d_1-d_2\), source and target arc orders \(A,B,C\) and \(A,C,B\), true primitive periodic target, all anchors and target roots, and the transposed pairs. Use \(w(x)=16(1-4|x-3/2|)_+^2\) and \(N^{-2}\) band normalization. Set
\[
 \delta=N^{-49/100},\qquad R=\sqrt N\delta=N^{1/100},\qquad A=3.
\]
Let \(\eta_N:[0,1]\to[0,1]\) be smooth, supported in \([N^{-A},1-N^{-A}]\), equal to one on \([2N^{-A},1-2N^{-A}]\). Its derivatives of each fixed order are polynomial in \(N\); for example use the product of two fixed smooth step functions of \(N^Ay\) and \(N^A(1-y)\). Choose a fixed nonnegative \(\kappa\in C_c^\infty(\mathbb R^2)\), equal to one on a sufficiently large box for the prescribed inner scale \(K\delta\). Let \(\psi:[0,\infty)\to[0,1]\) be smooth nondecreasing, zero through 1 and one from 2 onward.

With the invariant coordinates \(P,y,z_1,z_2\) defined below, each physical pair selected in one orientation, and its transpose, has total weight \(\eta_N(y)\kappa(z_1,z_2)\), between zero and one if \(\kappa\le1\) is chosen. It is the exact sum over that pair's lens presentations. Every weighted pair has an \(O(\delta)\)-close presentation. Every prescribed \(K\delta\)-close pair of this topology and timing has weight exactly one except for bad/primitive exclusions and the two separate raw unstable collars: **total span** at most \(\delta N^{-3}\), or **smaller gap / total span** less than \(4N^{-3}\). These exceptions have total absolute band weight \(o(1)\). Both good shores are imposed in this inclusion statement.

Let \(A_N\) be the exact weighted complex modulus mass, and \(P_N,M_N\) the positive and negative magnitudes of its real part. With \(L_F=\int_{\mathbb T^2}\log\lambda_a\,da\) and \(C_*=46117/4200000\), the signed sum is \(O(N^{-41/200})\), and
\[
 A_N\sim 3C_*L_F\left(\int_{\mathbb R^2}\kappa\right)N^{26/25},\qquad
 P_N=A_N/\pi+O(N^{-41/200}),\quad M_N=A_N/\pi+O(N^{-41/200}).              \tag{1}
\]
No conclusion is asserted about the signed hard \(K\delta\) subset, nonlocal pairs, other topologies, the original full form factor, or CUE.

## 2. Exactly covariant density on a larger product domain

In normalized product charts \(\Psi_a(x,s)\), the [axis normalization and evolution of the comparable branch](physical_native_canonical_comparable_relinking.md#2-exact-covariant-triangular-half-density-coordinates) give, on uniform local overlaps,
\[
 F\Psi_a(x,s)=\Psi_{Fa}(\lambda_a x,\lambda_a^{-1}s),\qquad
 \rho_{Fa}(\lambda_a x,\lambda_a^{-1}s)=\rho_a(x,s),\quad 5<\lambda_a<6.
\]
The densities are one on both axes and uniformly Hölder, with exponent \(\alpha>0\). Fix a comparison rectangle of radius \(b>0\) whose factor-six enlargement is in the chart. If \(0<|xs|\le b^2/100\), choose an integer \(j\) with \(x_j=\Lambda_j(a)x,\ s_j=s/\Lambda_j(a)\) both of size at most \(6\sqrt{|xs|}\). Here \(\Lambda_j\) is the corresponding cocycle of \(\lambda_a\), also for negative \(j\); take the first time \(|x_j|\) reaches or exceeds \(\sqrt{|xs|}\). Define
\[
 \widetilde\rho_a(x,s)=\rho_{F^j a}(x_j,s_j),\qquad
 \widetilde\rho_a(x,0)=\widetilde\rho_a(0,s)=1.                           \tag{2}
\]
The comparison times with \(|x_j|,|s_j|\le b\) form a contiguous integer interval because their magnitudes vary oppositely. Between neighboring comparison times the original chart identity applies. Thus (2) is independent of the comparison time, agrees with the original density on the physical smaller chart within the product domain, and has exact covariance under \((a,x,s)\mapsto(Fa,\lambda_ax,s/\lambda_a)\). Shrinking \(b\) gives
\[
 \tfrac12\le\widetilde\rho\le2,\qquad
 |\widetilde\rho_a(x,s)-1|\le C |xs|^{\alpha/2}.                         \tag{3}
\]
The extension is only a coordinate device: it is not substituted for the physical area in the seam action or half-density evaluated at a physical lens point.

Only polynomial approximation scales are needed for densities on this skew domain, not global smoothness there. Given \(|x|,|s|\le N^{L_0}\) and error target \(N^{-L_1}\), choose \(L_2\) so (3) is smaller than \(N^{-L_1}/4\) when \(|xs|<N^{-L_2}\). For two inputs both below this threshold use (3). Otherwise the input with larger product has each coordinate \(\ge N^{-L_2-L_0}\) in absolute value, so its balancing time has size \(O(\log N)\). For inputs within \(N^{-T}\), with \(T\) sufficiently large, both can use that same time: the balanced larger input has uniform comparison margin on the fixed smaller product domain used here, and the base iterates, cocycle products and inverses have polynomial Hölder bounds for \(|j|=O(\log N)\). The latter follow from the fixed Lipschitz bounds on \(F^{\pm1}\), the Hölder bound on \(\log\lambda\) and geometric bounds on \(\Lambda_j^{\pm1}\). Comparison in the original bounded chart gives error at most \(N^{-L_1}\) after increasing \(T\). This handles approaches to either axis as well.

## 3. Homogeneous flattening for the full polynomial ratio range

In the orientation and chart order specified below let \(b=\Psi_a(u,s)\), \(c=\Psi_a(v,t)\), \(u>v>0\), \(D=u-v\). By [the intrinsic three-seam identity, §3](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#3-exact-isolated-three-seam-phase-and-half-density), the action is \(J_1+J_2\), and the half-density times the physical port measures is \(A_1 B_1\,dD\,ds\,dv\,dt\), where
\[
\begin{split}
 J_1&=\int_v^{v+D}\int_0^s\rho_a(x,\zeta)\,d\zeta\,dx,&
 A_1&=\sqrt{\rho_a(v+D,s)\rho_a(v,s)},\\
 J_2&=\int_0^v\int_0^t\rho_a(x,\zeta)\,d\zeta\,dx,&
 B_1&=\sqrt{\rho_a(v,t)}.
\end{split}
\]
Take the comparable construction with references \(v\) and then \(D'\), using (2) in the *normalizing integrals* for the potentially skew intermediate shapes. In the first integral find \(s_r\) from \(J_1=\int_v^{v+r}\int_0^{s_r}\widetilde\rho_a\) for \(r\) between \(D\) and \(v\). Indeed, on the full trial interval \(|s_r|\le 2|J_1|/r\) and \(v\le x\le v+r\), the product \(|x s_r|\le2(v+r)|J_1|/r\) is \(O(\delta^2)\): for \(D\ge v\) use \(r\ge v\), and for \(D<v\) use \(r\ge D\), \(|J_1|\le2D|s|\), and the bound \(\max(D,v)(|s|+|t|)=O(\delta^2)\). The same bound holds between zero and the trial endpoint in the integral. The slope in \(s_r\) is at least \(r/2\), so the inverse exists for either sign of \(J_1\) and at zero. At fixed \(v,J_1\), put
\[
 D'=D\exp\!\int_v^D\!
      \left[\frac{\sqrt{\widetilde\rho_a(v+r,s_r)\widetilde\rho_a(v,s_r)}}
                   {\int_v^{v+r}\widetilde\rho_a(x,s_r)\,dx}-\frac1r\right]\,dr.
\]
The logarithm of \(D'/D\) is \(O(\delta^\alpha\log N)\) on any fixed polynomial raw ratio range, by (3). The derivative in \(D\) of \(\log D'\) is positive and equals \(A_1/\partial_sJ_1\) at the physical endpoint. Thus \(A_1\,dD\,ds=d(\log D')\,dJ_1\) under Fubini. The formula uses genuine \(\rho_a\) at the endpoint by (2).

Next hold \(D',J_1\) fixed, find \(t_r\) from \(J_2=\int_0^r\int_0^{t_r}\widetilde\rho_a\) for \(r\) between \(D'\) and \(v\), and put
\[
 v'=v\exp\!\int_{D'}^v\!
      \left[\frac{\sqrt{\widetilde\rho_a(r,t_r)}}{\int_0^r\widetilde\rho_a(x,t_r)\,dx}
                    -\frac1r\right]\,dr.
\]
Here \(|x t_r|\le 2|J_2|\) for \(0\le x\le r\) on the trial interval. Thus the same slope bound and \(O(\delta^\alpha\log N)\) estimate for \(\log(v'/v)\) apply. The derivative in \(v\) of \(\log v'\) equals \(B_1/\partial_tJ_2\) at the physical endpoint, giving the second triangular Fubini change. Both references co-scale under (2), and \((D',v')\mapsto(\lambda_aD',\lambda_av')\) exactly. Areas \(J_i\) are invariant. At zero area the respective correcting integrand vanishes. All auxiliary endpoints have at most polynomial size since \(r\gtrsim\delta N^{-C}\) throughout the relevant ranges and \(J_i=O(\delta^2)\). The precision argument of §2, slopes \(\ge r/2\), and integration over polynomial ranges give polynomial input precision for the full port test. No derivative in a transverse coordinate of (2) is invoked.

Define \(P=D'+v'\), \(y=v'/P\), and \(z_1=J_1/[(1-y)\delta^2],\ z_2=J_2/[y\delta^2]\). Then \(P\) scales by \(\lambda_a\), and \(y,z_1,z_2\) do not change under simultaneous slides. The exact combined volume is
\[
 A_1 B_1\,dD\,ds\,dv\,dt
   =d(\log D')\,d(\log v')\,dJ_1\,dJ_2
   =\delta^4\frac{dP}{P}\,dy\,dz_1\,dz_2.                                \tag{4}
\]
The first log-coordinate Jacobian in \((P,y)\) is \(1/[P y(1-y)]\); the conditional area Jacobian at fixed \(P,y\) is \(y(1-y)\delta^4\). Their cancellation in (4) is exact through the entire skew range. There is no \(N^A\) or \(\log N\) loss in support volume.

The presentation weight is
\[
 W=\eta_N(y)\,\kappa(z_1,z_2)\,[\psi(\lambda_aP/\delta)-\psi(P/\delta)].    \tag{5}
\]
Every point of its prospective support has a physical inverse. Indeed \(P\in[\delta/6,2\delta]\), \(y,1-y\ge N^{-A}\), and \(|z_i|\le C_\kappa\). Set \(D'=(1-y)P,\ v'=yP,\ J_1=(1-y)\delta^2z_1,\ J_2=y\delta^2 z_2\). At fixed \(D',J_2\) invert \(v\mapsto v'\) in the trial range \([v'/2,2v']\) with monotone slope and strict near-identity endpoint margins. The physical solver gives \(t=O(\delta)\) since \(J_2/v=O(\delta)\), and the intermediate products are in the extended domain. At fixed resulting \(v,J_1\) invert \(D\mapsto D'\) over \([D'/2,2D']\), where \(s=O(\delta)\) and the two-case estimate for intermediate products applies. One can perform both inversions on the enlarged raw window \(N^{-2A-4}\le D/v\le N^{2A+4}\). Thus the physical crossing ports are \(O(\delta)\)-close and strictly inside the fixed small lens. This coverage includes arbitrarily polynomial skew on (5), not merely a perturbation of fixed comparable ratios.

## 4. Orientation, physical multiplicity, and the two thin collars

The timing port \(A\) is always the arc following the unique largest time gap \(d_3\). The reversed timing exchanges \(d_1,d_2\), which remain in the same box. Independently of this timing label, use the leftmost unstable port as the **phase-chart anchor** \(a\); select the cyclic order (leftmost, rightmost, middle). Re-centering close product charts induces a strictly increasing separated unstable-label map, so order is independent of chart. Two distinct ports on a primitive cycle cannot have equal unstable labels in the small chart: they would share a local stable leaf, and their forward separation tending to zero contradicts distinct periodic positions. Cyclic reindexing does not alter the relinking rule: it conjugates the order-three permutation of outgoing heads by its own power. Hence the selected cyclic ordering has \(u>v>0,\ D>0\) in its phase chart. The three timing choices of phase anchor are disjoint, and their independent three-port area integrals coincide by cyclic relabeling. This supplies a factor three, not a factor of the number of roots.

In the isolated relinking each bracket port has the unstable label of its outgoing old port. Target cyclic unstable order is therefore reversed. On polynomial-gap crossings, exponentially small finite-to-isolated discrepancies cannot change that order. Translation overlay with the obvious inverse, as in [the comparable branch, §3](physical_native_canonical_comparable_relinking.md#3-exact-slide-multiplicity-on-physical-pairs), forces any alternate reverse presentation to be a common short slide. The forecasts keep all local gaps in charts during that slide, and exact positive scaling cannot reverse their signs or order. The two orientations (selected and transpose) are thus disjoint. If the original eligible inner description starts in ascending order, use its descending inverse instead.

To make this last inclusion quantitative, require both shores good. The bad-target estimate is the bad-source estimate after fixed-schedule shadow injectivity into a specified target root and comparison of the two squared amplitudes by a bounded ratio on \(O(\delta)\)-close geometry. Require both shores primitive as in [the intrinsic free-time proof, §2](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#2-source-regularity-primitive-pairs-and-unrestricted-timing-count). Before reversing order on the inner aperture, remove **both** the total-span collar \(D+v\le\delta N^{-A}\) and the ratio collar \(\min(D,v)/(D+v)<4N^{-A}\), using the raw gaps in a leftmost chart regardless of order. Remaining component gaps are at least \(4\delta N^{-2A}\), so all relative shadow errors are exponentially small. Under close re-centering the unstable label has a derivative uniformly Hölder and bounded away from zero (the product charts are uniformly \(C^{1,\alpha}\)). By the mean value theorem, every subgap / total-span ratio changes by a factor \(1+O(\delta^\alpha)\) since the common derivative scale cancels. The homogeneous normalization changes comparable-to-raw ratios by \(1+O(\delta^\alpha\log N)\), even at polynomial skew. There is therefore room from the raw threshold \(4N^{-A}\) to the plateau threshold \(2N^{-A}\), in either orientation.

Use a fixed small lens with \(U,S\le\rho_0\) (maxima of absolute differences in the unstable and stable labels), the enlarged raw polynomial ratio window, and the additional bound \(\max(D,v)(|s|+|t|)\le C_0\delta^2\). That product, both gap signs, and the raw ratio are exactly invariant along local slides. The physical translation overlay recovers both lengths and forces the same common short slide as in the comparable branch. The simultaneous forecasts keep the three port comparisons in an enlarged chart including the seam endpoints. There \(U\) grows and \(S\) contracts, so two admissible descriptions are connected through admissible slides of the same physical pair by expansivity; any admissible one-step continuation is likewise the same shadow. The interval ends only at fixed stable radius backward and fixed unstable radius forward. The phase anchor is unchanged along the slide. On any nonzero presentation in (5), its predecessor stays in the lens, with \(P_{\rm prev}\le2\delta/5\). At forward exit \(U\ge\rho_0/6\) and \(P\asymp U\) even at skew ratios, so the final pulse is one. The bracket in (5) is precisely next minus current pulse. Summing it over the maximal interval gives one, not a hard first-hit selection. Invariant factors remain fixed, hence the summed physical weight is exactly \(\eta_N(y)\kappa(z_1,z_2)\).

For an admissible \(K\delta\)-close presentation not initially in the crossing support, backward iteration contracts \(P\) below \(\delta\) before the stable radius can leave the lens, since reaching the fixed radius from \(O(\delta)\) requires \(\gtrsim\log(\rho_0/\delta)\) steps. Forward exit again gives the unit pulse. In the inner geometry \(P=O(K\delta)\), \(|J_1|\le C D K\delta\), \(|J_2|\le C v K\delta\). Thus \(|z_i|\le C K^2\), also after re-centering the inverse. The chosen \(\kappa\)-plateau and the preceding ratio bounds put every remaining inner pair in both plateaus, with total weight identically one.

The two excluded collars have different absolute bounds. For a fixed leftmost center at scale \(K\delta\), the raw change \((D,v)=(p(1-r),pr)\) with total span \(p=D+v\) and \(r=v/p\) gives unstable volume \(p\,dp\,dr\). The ratio collar has unstable volume \(O(\delta^2N^{-A})\), while \(p\le \delta N^{-A}\) has unstable volume \(O(\delta^2N^{-2A})\). Stable volume is \(O(\delta^2)\) in both cases. Local periodic-source-to-target tracking gives uniformly bounded absolute product relative to the source positive measure. Use the same relative cyclic Gibbs comparison on the three macroscopic mark windows, with polynomial resolution finer than \(\delta N^{-2A}\) and negligible boundary enlargement. Allowing all presentations is an upper bound, so no uniqueness is required for either collar. With the \(O(N^3)\) normalized outer count, the resulting absolute bounds are \(O(N^{26/25-A})\) and \(O(N^{26/25-2A})\), respectively. Both tend to zero at \(A=3\), as do bad/primitive exclusions. In particular a tiny raw ratio cannot be justified only by a small transformed \(y\) without the separate raw **total spread** test.

## 5. Uniform cancellation and physical errors

By (4), at fixed \(a\) the spatial multiplier in the orientation with phase \(e[-N(J_1+J_2)]\) is exactly
\[
 \delta^4\log(\lambda_a)\int_0^1
     \eta_N(y)\,\widehat\kappa(R^2(1-y),R^2y)\,dy .                       \tag{6}
\]
The pulse integral in \(P\) is \(\log\lambda_a\) by the exact end plateaus; \(\widehat\kappa(\xi)=\int\kappa(z)e(-\xi\cdot z)\,dz\). In (6) the Euclidean frequency length is at least \(R^2/\sqrt2\) for every \(y\), even at the two ratio endpoints. Thus the transform has \(O_L(R^{-2L})\) decay without differentiating in \(y\) or requiring any uniform derivative bound for \(\eta_N\) beyond polynomial mark precision. Replacing the transform by \(\int\kappa\) gives the absolute multiplier; \(\int_0^1\eta_N\,dy=1+O(N^{-A})\).

For (6) to control the original coefficients, apply [the intrinsic free-time transfer, §5](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#5-quantum-correction-uniform-gibbs-transfer-and-the-full-canonical-window) at every crossing. The physical three slots are \(O(\delta)\)-close; finite-to-isolated action and half-density errors are exponentially small, including the factor \(N\) multiplying the action error. For the explicit corrected amplitudes the local \(1/2\)-Hölder feedback difference is \(O(\delta^{1/2}/N)\). For the exact original coefficients the [first physical jet and localized remainders](physical_native_four_switches_intrinsic_cell.md#4-the-actual-scalar-phase-through-the-first-physical-jet) give \(O(\delta^{1/2}/N+N^{-2}\log N)\) relative error. The exact source pressure state is compared with the \(h=0\) area state on short cylinders, with relative \(O(N^{-2}\log N)\) cost; the \(e^{mP_h}\) factor is kept outside the already-canceled main term. Polynomial approximation scales of §§2–3 and polynomial mask derivatives suffice for inverse-power accuracy with \(O(\log N)\)-length marked words. The positive support volume is \(O(\delta^4)\) by (4), so those relative errors cause neither a loss in \(N^A\) nor in \(\log N\) beyond the displayed remainder. There is no identification of the original and corrected scalar jets.

After the \(O(N^3)\) normalized timing count the total error is
\[
 O_L\!\left(NR^{4-2L}+R^4\delta^{1/2}+R^4\log N/N\right)=O(N^{-41/200})
\]
with \(L=64\). The same timing coefficient \(C_*\) as for the comparable branch already includes transpose; multiply it by the three disjoint phase anchors. The exact absolute multiplier in (6) then gives (1). For positive and negative real masses, subtract the mean \(1/\pi\) from each half-wave of cosine, as in [the comparable branch, §5](physical_native_canonical_comparable_relinking.md#5-positive-and-negative-mass-of-the-real-part). The nonzero harmonics have Fourier coefficients \(O((1+|n|)^{-2})\) and frequencies of length at least \(|n|R^2/\sqrt2\). These functions and the modulus are Lipschitz, so the same physical transfer and bound apply. In particular the cancellation is in the same weighted support, not a balancing of arbitrary disjoint hard subsets.

[Finite verification receipts](../../evidence/research/20261215_canonical_three_port_all_quantum_close_ratios/README.md) distinguish the analytic statement from exact finite and numerical checks.
