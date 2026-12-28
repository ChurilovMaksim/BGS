# Actual sharp spectral bands and actual coarse charge implement complementary discrete Fourier measurements

Use the one-body physical zero-twist setting, H≈c log N, true charge instrument, near-full aggregate rank collection of charge cells j, actual inclusions J_j and repaired isometries J'_j from 49f4aeb4217bc81b5ab304c045c13e85e3bcc8d2675b0a7691406b8f4c4b1849. In particular |h|≤H have distinct coarse labels f_h(j), D_j(|h⟩⊗ξ)=U^h J'_jξ is exactly isometric on that register, one time-zero true coarse Lüders reading there approximates reporting f_h(j) while leaving the underlying U^h J'_jξ unchanged, in coherent isometry operator norm O(N^-ν). The true spectral law μ(A)=J_j^*Q_A J_j has arc discrepancy ≤C/T, T≈log N. The statements below use a fixed retained j at a time; constants are uniform in j and its logical dimension. No independent clock or twist randomness is supplied.

Choose any integer p≥2, any angular center α and equal-width bands I_b=I_0+b/p, b=0,…,p−1, of width 0<w≤1/p with wT→∞, where I_0 is centered at α. For touching bands use a consistent half-open partition. Write Q_b for the corresponding *true spectral projectors*. The physical encoding on a p-level band register and the entire native logical space E_j is the exact isometry
$$ K(|b\rangle\otimes\xi)=S_b\xi,\qquad
       S_b=Q_b J_j\mu(I_b)^{-1/2}.                                      \tag{1}$$
Reading the original spectral PVM {Q_b,remainder} measures b perfectly and leaves its selected state in S_b E_j. The following **second measurement** on exactly the same encoded states is physically different: make a single readout of the ordinary positive-square-root coarse charge instrument M(C). If C=f_h(j), |h|≤H, report t=h mod p, undo the true U^h on the system by U^-h, and decode the logical space J'_j by its isometric inverse (arbitrary trace-preserving completion off its range). Use an arbitrary trace-preserving fallback at other outcomes. Then, as a channel to **reported t plus retained quantum logical data**, its diamond distance from the ideal p-point Fourier projective measurement with deletion of the measured register is
$$ O((wH)^{-1/2}+N^{-\nu}),                                               \tag{2}$$
uniformly in p, α, j, ancilla dimension and every coherent/entangled input. For input Σ_b |b⟩⊗ξ_b (ξ_b may include the reference), the ideal subnormalized block at t is the pure outer product of
$$ \widehat\xi_t=p^{-1/2}\sum_{b=0}^{p-1}e^{-2\pi i bt/p}\xi_b. $$
One does not need to implement the decoder to get the Fourier *outcome probabilities*. In particular every p=o(log N) is admitted (e.g. w=1/p). There is no sqrt(p) or p loss in (2). The native charge measurement acts like the complementary Fourier instrument on this actual spectral code; it is not an assertion that the whole physical spectrum is a Fourier lattice.

**Dimension-free coherent comparison.** Let P_b=1_{I_b}*K_H, where K_H is the nonnegative mean-one degree-H Jackson kernel in 49f4aeb4. For e_b=1_{I_b}−P_b, disjointness and positivity give Σ_b |e_b(θ)|≤2 pointwise. Uniformly each b, the operator bound ||∫ |e_b|dμ||≤C/H follows from the same boundary-shell proof as for the squared error: the first-power envelope is O((1+H dist(θ,∂I_b))^-3), still dyadically summable against the arc cap. For any coefficients ξ_b with Σ_b||ξ_b||²=1 use the actual spectral atom projections Q_θ and pointwise weighted Cauchy:
$$ \begin{split}
 \left\|\sum_b e_b(U) J_j\xi_b\right\|^2
 &=\sum_\theta\left\|\sum_b e_b(\theta) Q_\theta J_j\xi_b\right\|^2\\
 &\le 2\sum_b\sum_\theta |e_b(\theta)|\|Q_\theta J_j\xi_b\|^2
 \le C/H .
 \end{split} $$
This is valid after tensoring every system map with an ancillary identity. With ordinary Lebesgue measure the same estimate holds for the vector-valued L² difference of the sharp/smoothed frequency profiles. On the other hand, Σ_b S_bξ_b and Σ_b Q_bJ_j ξ_b/√w differ in norm by O(1/(wT)), with no factor p because each error remains in its orthogonal band. Thus K's physical encoded state is within O((wH)^−1/2+N^-ν) of
$$ \sum_{|h|≤H}U^h J'_j c_h,\qquad c_h=\sum_b \widehat{P_b}(h)\xi_b/\sqrt w . $$
Indeed the previous Cauchy estimate controls sharp versus smoothed at relative normalization √w. For J_j→J'_j, sum the column error via √(2H+1)(Σ||c_h||²)^1/2. This last ℓ² norm is ≤1 by vector-valued Parseval and positive mean-one convolution on the sharp profile Σ_b 1_{I_b} ξ_b/√w, of squared L² norm exactly one. This comparison need not normalize the small error away and does not assume a common logical input in different bands.

By vector-valued Parseval and the Lebesgue bound above, c_h (extended by zero outside its clock) is within C/√(wH) in ℓ² of the infinite exact coefficient list
$$ d_h=\frac{\widehat{1_{I_0}}(h)}{\sqrt w}\sum_b e^{-2\pi i b h/p}\xi_b
       =\sqrt p\,\frac{\widehat{1_{I_0}}(h)}{\sqrt w}\widehat\xi_{h\bmod p},\qquad \sum_h\|d_h\|^2=1 .$$
For each |h|≤H the physical coherent charge read and controlled inverse U^-h, logical isometry inversion send the ideal column to |h mod p⟩ and J'_j-decoded c_h, with the original h retained as an auxiliary (discarded) result. The single-read column-operator estimate in 49f4aeb4 bounds its error uniformly on all such superpositions before dephasing. The resulting ideal output blocks are Σ_{h≡t}|c_h⟩⟨c_h|. Replacing c by d costs at most C/√(wH) in trace norm after dephasing and summing, by the ℓ² vector estimate and contraction of trace norm; the ideal infinite list here is only a comparison space, no physical branches at |h|>H are invoked.

Finally for every residue t,
$$ \sum_{h\equiv t\;(p)} |\widehat{1_{I_0}}(h)|^2/w =1/p. $$
Its finite discrete Fourier transform at l is the normalized Lebesgue overlap of I_0 with I_0+l/p by Fourier Parseval for a translated indicator. This overlap equals 1 at l=0 and zero at all other residues since w≤1/p. Absolute convergence and finite Fourier inversion give the displayed identity including touching endpoints. Therefore the exact d-block at t is |ξ̂_t⟩⟨ξ̂_t| with its full quantum logical/reference content. The uniform purification trace bound gives (2) also for mixed inputs. For p=2, coherent in-phase versus opposite-phase combinations of two disjoint half-turn-translated bands yield respectively even versus odd physical orbit offsets with probability 1−o(1); an incoherent mixture gives identical spectral intensities but has the corresponding mixed parity. This is actual charge interference of sharp-band amplitudes, not a phase-dependent alteration of the PVM.

**One physical Floquet step drives the effective logical phase.** With Z_p|b⟩=e^{2π i b/p}|b⟩, for any integer s,
$$ \|U^s K-e^{2\pi i s\alpha}K(Z_p^s\otimes I)\|_{op}
        \le \min(2,\pi |s|w). $$
Each S_b range lies inside the actual arc of angular half-width w/2, and the band ranges are mutually orthogonal both before and after U^s; sum squared norms. If p=o(T), one may choose w=(pT)^−1/2, so wT→∞ and p w→0. Uniformly through a full p-date cycle, actual U then realizes the corresponding cyclic shift of the Fourier coordinate up to o(1), while commuting exactly with the true spectral readout. This is a specially prepared spectrally sparse observable qudit on a native code, not a p-periodic approximation of the whole Floquet propagator or an inference about microscopic energy spacings.
