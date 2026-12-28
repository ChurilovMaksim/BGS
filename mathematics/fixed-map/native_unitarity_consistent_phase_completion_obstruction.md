# Unitary-consistent completions of the exact native short trace prefix with distinct paired laws and exponentially close rooted phases

**BGS-TRACE-2044. Scope.** This is an obstruction to a proposed proof mechanism, not a second quantization of the literal kicked cat, and not a counterexample to its BGS conjecture. The short trace prefix and determinant below are exactly those of the actual fixed map. The two comparison spectra are genuine simple unitary spectra, with every Newton and self-inversive identity holding simultaneously across all clocks. On the entire range up to any fixed multiple of dimension, their scalar traces admit rooted completions on the *actual* structural root sets with exactly the *actual* moduli and same-orbit products. On the canonical band they are exponentially pointwise close in phase to the actual rooted arrays and preserve the noncentral physical packet harmonics of TRACE-685 at exponential absolute precision. Thus adding abstract unitarity/Newton identities to those local phase-precision and modulus controls still does not determine the pinned limit. The crucial extra constraint must concern the actual winding action or quantum evolution across clocks, not merely the existence of some unitary with the scalar traces.

## 1. Exact short moments by a small spectral diffeomorphism

Write \(p_k=\operatorname{Tr}U_N^k\), where \(U_N\) is the original odd-dimensional native operator at \(\tau=10^{-80}\), zero characteristic, and let \(P>0\) be the actual classical half-density pressure. [TRACE-651, (L1)](physical_native_raw_leclerc_pressure_prefix.md) supplies fixed \(a,b>0\) and a bound
\[
        |p_k|/N\le C N^{-b},\qquad
        1\le k\le L:=\lfloor(1/P+a)\log N\rfloor .                  \tag{1}
\]
Take either of the following deterministic, initially unperturbed spectra on \(N=41^n\): \(p=41\), \(J=N/p\), unfolded coordinates \(p h+c_j\), \(0\le h<J\), \(0\le j<p\). Set \(c_j=j\) (model A) or \(c_j=j/2\) (model B). The two spectra are simple and all their normalized power traces at \(0<|k|<J\) vanish. Rotate each entire spectrum to match the actual \(\det U_N\) exactly; this preserves those zero moments. Let \(\theta_i^0\) denote the rotated angular labels on the circle of length \(2\pi\). In particular all their nonzero moments below \(2L+1\) vanish for large \(N\).

The following deterministic moment fitting works for *any* such base spectrum, not just these two. For \(u=(u_1,\ldots,u_L)\in\mathbb C^L\) put
\[
 \varphi_u(\theta)=\sum_{k=1}^L (u_ke^{-ik\theta}+\bar u_ke^{ik\theta}),
 \qquad \|u\|_1=\sum_k|u_k|.
\]
The trigonometric polynomial is real, with \(\|\varphi_u\|_\infty\le2\|u\|_1\), \(\|\varphi'_u\|_\infty\le2L\|u\|_1\). For \(1\le k\le L\) define
\[
 F_k(u)=(ikN)^{-1}\sum_i e^{ik(\theta_i^0+\varphi_u(\theta_i^0))} .
\]
Its linearization at zero equals \(u_k\) exactly: the base moment at zero is one, and every other moment used in \(e^{ik\theta}\varphi_u(\theta)\) has magnitude of frequency at most \(2L\) and vanishes. Thus \(F(u)=u+R(u)\). For \(\|u\|_1,\|v\|_1\le r\), the real-variable identity \(\partial_t(e^{ikt}-1-ikt)=ik(e^{ikt}-1)\) and \(|e^{ikt}-1|\le k|t|\) give
\[
       |R_k(u)-R_k(v)|\le4 k r\|u-v\|_1,
       \qquad \|R(u)-R(v)\|_1\le C L^2 r\|u-v\|_1 .
\]
The target vector \(y_k=p_k/(ikN)\) has \(\|y\|_1\le C N^{-b}(1+\log L)\) by (1). On the closed ball of radius \(r=2C N^{-b}(1+\log L)\) the map \(u\mapsto y-R(u)\) preserves the ball and is a strict contraction for all sufficiently large \(N\), since \(R(0)=0\), \(L^2r=o(1)\). Its fixed point fits all the actual prefix traces **exactly**, not just to polynomial error. Moreover \(T(\theta)=\theta+\varphi_u(\theta)\) is an orientation-preserving circle diffeomorphism with \(\|T'-1\|_\infty=o(1)\). The deformed determinant is unchanged because \(\sum_i\varphi_u(\theta_i^0)=0\), again by the exact base moment zeros. The fitted eigenangles in either model remain simple.

Denote the corresponding unitary matrices by \(\widetilde U_N^A,\widetilde U_N^B\); any fixed orthonormal eigenbasis may be assigned. Their full traces \(\widetilde p_m^A,\widetilde p_m^B\) obey the unitarity and Newton identities with the actual determinant, and equal \(p_m\) at every \(0\le |m|\le L\). They are not asserted to have the native matrix-entry propagator estimates, Egorov identities or exact winding action. In particular these matrices need not quantize the native Hamiltonian.

## 2. Different microscopic laws and canonical energies survive the fitting

In unfolded coordinates, every circular pair-distance of the fitted period differs from its original circular distance by a relative \(o(1)\), uniformly (both complementary directed lengths are multiplied by factors between \(1-o(1)\) and \(1+o(1)\)). Thus the local densities stay bounded uniformly on fixed-length windows, and successive gaps differ from the original gaps by \(o(1)\) uniformly. The original gaps in model A are one, whereas model B has \(p-1\) gaps of length \(1/2\) and one gap of length \((p+1)/2\) per unfolded period of length \(p\). For a finite period with gaps \(g_i\), its unit-interval common-origin void probability equals \(N^{-1}\sum_i(g_i-1)_+\): the eligible origins in a gap form an interval of that length, up to endpoints of measure zero. Consequently the two fitted void probabilities tend respectively to zero and \(20/41\). More generally they have their respective original periodic point-process laws in the common-origin weak limit. For example couple a uniform original unfolded origin \(X\) to \(T(X)\) in the same unfolded circle; its law differs from uniform by total variation \(o(1)\) and corresponding local displacements on any fixed compact window are \(o(1)\). Compact support and the uniform local count bound then transfer bounded Lipschitz local statistics. Neither claimed point-process limit requires an ensemble of passive maps.

For the canonical energy use the even periodic kernel
\[
 K_N(x)=N^{-1}\sum_{m\ge1}w(m/N)\cos(2\pi m x/N),\qquad
 V_N=N^{-1}\sum_{i,j}K_N(x_i-x_j),
 \quad w(t)=16(1-4|t-3/2|)_+^2 .
\]
Uniformly in \(N\), \(|K_N(x)|\le C/(1+|x|_N^2)\) and \(|K_N'(x)|\le C\). The derivative bound follows by termwise differentiation and the compact clock support. The tail bound follows by two discrete differences of the compact sequence \(w(m/N)\): its sum of absolute second differences is \(O(1/N)\) since \(w'\) has finite total variation, and \(|1-e(x/N)|\ge4|x|_N/N\), where \(e(t)=e^{2\pi it}\). Combine this bound with the trivial compact-support estimate near zero. For any label the pair-tail sum outside distance \(R\) is then \(O(1/R)\), by the uniform upper count in every unfolded unit interval, before the averaging by \(N\). For bounded distances \(R\), the pair arguments change (with suitable circular lifts) by at most \(o(1)R\) and the number of such pairs per label is bounded by \(O(R+1)\). First let \(N\to\infty\) at fixed \(R\), then \(R\to\infty\). This proves that the fitting changes the original canonical energy by \(o(1)\).

In model A the undeformed energy is zero, since only multiples of \(N\) have nonzero trace and none belongs to the window. In model B only the integer clocks \(m=kJ\) can contribute. Its undeformed energy is the finite constant
\[
 v_* =\sum_{5p/4<k<7p/4}w(k/p)\left|\frac1p\sum_{j=0}^{p-1}e^{\pi i k j/p}\right|^2>0 .              \tag{2}
\]
At \(k=61\), the inner normalized modulus is \(2/(p|1-e^{\pi i61/p}|)\ge1/p\), giving the explicit lower bound \(w(61/41)/41^2\). Rotation does not affect energy. Therefore the two fitted energy limits are zero and \(v_*>0\). They both have uniform upper bounds for every fixed local positive factorial moment (uniform counts on bounded windows), so those estimates cannot remove the counterexample. No use is made of the true native unknown energy in this calculation.

## 3. Complete-unitary trace sequences lifted to actual native modulus arrays

Use the native exact W6 rooted coefficient \(\beta_{N,m}(x)\) on \(G_m\), including its true common phase. It is cyclically invariant, \(\sum_x\beta_{N,m}(x)=p_m\). Keep every coefficient at \(m\le L\) unchanged. At other clocks we give two completions, one for each of the above fitted spectra. Set \(a_m=\widetilde p_m-p_m\), so \(|a_m|\le2N\) by the **true** unitary trace bound for both matrices. The following construction works uniformly for \(L<m\le HN\), for every fixed \(H>0\). Use only primitive roots, leaving all imprimitive terms unchanged. Let \(b_x=|\beta_{N,m}(x)|\), \(\zeta_x=\beta_{N,m}(x)/b_x\), and \(Z_m=\sum_{x\text{ primitive}}b_x\).

For that range the exact real-Planck Wiener formula, [TRACE-625, (W3)--(W7)](physical_native_exact_wiener_sector_harmonics.md), gives \(\beta_{K,m}=c_{K,m}\lambda^{-m/2}e(K\mathcal S_m)\exp A_{K,m}\) with \(|c|=1\), \(\|A_{K,m}-S_m^{\rm sum}a_0\|_{\mathcal A}\le C(m/K+.22^m)\), and \(a_0\) real. The all-character auxiliary bound at integer \(K\), used in TRACE-1894 (8), holds also at even \(K\). The classical inverse-stability positive sums have half-pressure \(P\) in [TRACE-1249 §1](native_exact_quantum_modulus_pressure_zero_bloch_transfer.md), [TRACE-1921 §2](native_half_density_winding_reciprocal_barrier.md); the all-period absolute weight comparison gives \(Z_m\ge c_H e^{Pm}\) for our range. For clarity, write \(r_m(x)=\lambda^{-m/2}e^{S_m^{\rm sum}a_0(x)}\). Its full sum is \(e^{Pm}(1+O(e^{-cm}))\) by the periodic half-pressure estimate, \(\sum_{G_d}r_d^2\le C\), and \(\max r_d\le e^{-c d}\). For a proper repeated period \(d\mid m\), \(r_m=r_d^{m/d}\); hence the absolute sum over all proper periods is bounded by \(C\sum_{d\le m/2}e^{-c(m-2d)}=O(1)\). The W6 relative factor is bounded above and below uniformly for \(m\le HN\). This proves the claimed primitive lower bound, including the logarithmic left endpoint where \(Z_m/N\ge c_H N^{aP}\). The auxiliary-dimension \(2N\) one-character cap and the same Wiener comparison give
\[
       \left|\sum_{x\text{ primitive}} b_x\zeta_x^2\right|\le C_H N .          \tag{3}
\]
Indeed compare the weight \(b_x\zeta_x^2\) with \(\beta_{2N,m}(x)\): their common principal action is exactly \(e(2N\mathcal S_m)\); the remaining log is \(\Re A_{N,m}+2i\Im A_{N,m}-A_{2N,m}\) of Wiener norm \(O_H(1)\) because the real zero-Planck potential cancels. The imprimitive subtraction costs \(O_H(1)\). Formula (3) is about the original amplitudes, not a random phase model.

For a complex parameter \(s\), \(|s|\le3N\), let
\[
  \eta_x(s)=\operatorname{Arg}\left(1+\frac{2s\bar\zeta_x}{Z_m}\right)
\]
on primitive roots and zero otherwise. The branch is well-defined for large \(N\), uniformly in the chosen range, since \(N/Z_m\to0\). It preserves all cyclic equalities. Analytic expansion of the normalized phase \((1+w)/|1+w|\) near \(w=0\), or the real Taylor expansion of its argument followed by the unit modulus exponential, gives
\[
 \begin{split}
 \sum_x\beta_{N,m}(x)(e^{i\eta_x(s)}-1)
    &=s-\frac{\bar s}{Z_m}\sum_{x\text{ primitive}}b_x\zeta_x^2+R_m(s),\\
 R_m(0)&=0,\qquad \operatorname{Lip}_{|s|\le3N}R_m\le C N/Z_m .
 \end{split}                                                            \tag{4}
\]
The derivative remainder comes from a uniform pointwise real derivative bound \(C|s|/Z_m^2\) multiplied by \(b_x\) and summed. By (3), the entire right side minus \(s\) has Lipschitz constant \(O_H(N/Z_m)=o(1)\) and is zero at zero. Thus solving it equal to \(a_m\) is a contraction on the radius-\(3N\) disc. For the resulting modified arrays \(\widetilde\beta_{N,m}=\beta_{N,m}e^{i\eta_x(s)}\) we have exactly
\[
   \sum_x\widetilde\beta_{N,m}(x)=\widetilde p_m,\qquad
   |\widetilde\beta_{N,m}(x)|=|\beta_{N,m}(x)|,
   \qquad \|\eta\|_\infty\le C_H N/Z_m .                            \tag{5}
\]
This last bound is \(o(1)\) immediately after the retained prefix and exponentially small at every fixed positive macroscopic clock. In particular the entire weighted diagonal by geometric orbit (including reroot multiplicities) is exactly unchanged, as are all absolute-value masks. At every such clock distinct-geometric signed contributions must absorb exactly the chosen change of the complete spectral trace intensity.

## 4. Canonical-band noncentral phase packets and signed structural packets

At each canonical clock replace (4) by the stronger construction of [TRACE-685, J1--J3](physical_native_local_phase_precision_barrier.md), applied with its allowed scalar increment \(a_m\), \(|a_m|\le2N\). The hypotheses concern the actual fixed odd-dimensional rooted coefficients in this band; its additional split-line graph consequences only on \(7\)-powers are **not** used. In particular its construction leaves all moduli and all imprimitive coefficients unchanged, achieves the same exact scalar target \(\widetilde p_m\), and its angle change is \(O(N5^{-m/2})\). For every nonzero physical Fourier label \(n\) and every integer \(k\) in the ranges \(|n|_1\le e^{\delta m}\), \(|k|\le\delta m\), it gives
\[
 \sum_x b_x((\widetilde\zeta_x)^k-\zeta_x^k)e(n\cdot H_{\rm st}(x))
                      =O(e^{-cm}).                                  \tag{6}
\]
At frequency zero the only allowed first-order changes are the prescribed target at \(k=1\) and its conjugate at \(k=-1\), with the original error estimates of J2. The two fitted spectra therefore have genuine scalar traces **across all clocks**, not merely individually altered canonical traces with every earlier clock retained. Their root lifts in (5),(6) have the literal native half-density and diagonal controls at every clock \(m\le HN\), and their very fine noncentral physical Fourier data are as in J2 on the canonical band. One can use the same completions for every fixed \(H\) eventually by taking sufficiently slowly increasing cutoffs and diagonalizing the uniform-in-range existence estimates; no bound uniform in unbounded \(m/N\) is claimed. The phase changes at distinct clocks are chosen to match one fixed unitary per dimension, not claimed to arise from one dynamical action perturbation.

The structural signed-packet result TRACE-2027 is also not a scalar-selection principle among these completions. Its Fourier averaging proof in §2 uses only the exact squared masses, cyclic orbits and random carrier orthogonality at each clock. It applies without alteration to each of the two new arrays, and one carrier array works simultaneously for the actual array and both comparisons by the finite union bound on the same estimates. The imprimitive absolute mass is \(O(1)\), and the fitted canonical energies are bounded by §2, so replacing their full scalar trace energies by primitive trace energies costs \(O(N^{-1/2})\) by Cauchy--Schwarz. For the true array the maintained analogous error is \(O((\log N)^{-1/2})\). Thus every translated normalized structural packet, after subtracting the unchanged same-orbit term \(4+o(1)\), reconstructs its respective distinct correction, but those corrections in the two comparison families differ by \(v_*+o(1)\). This application only uses the estimate as a transport identity; it does not pretend the packet values themselves agree between the arrays.

The obstruction is stronger than the original pointwise J1 tuning with all earlier traces frozen: that construction alone cannot obey Newton if every first \(N\) trace remains unchanged, whereas the completions here fit the **entire known logarithmic consecutive literal trace prefix** through the improved pressure clock and share its exact determinant. They modify the unknown subsequent traces coherently at the scalar level so that every Newton/self-inversive identity of one unitary now holds exactly. They are still deliberately not valid substitute solutions of the original W6 dynamics: in particular the full rational-twist all-character unitarity cap, exact shared principal action, actual physical operator recurrence, and mixed quantum trace identities are not guaranteed. Neither the literal native microscopic law nor its scalar limiting energy follows from this obstruction. The constructive proof isolates which full phase-level dynamical constraints must do additional work.
