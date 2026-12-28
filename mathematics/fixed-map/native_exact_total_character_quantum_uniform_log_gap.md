# A uniform one-step quantum norm gap for every exact total Weyl character

**Registry:** BGS-TRACE-2048. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**TRACE-2048 candidate.** For the original pinned native quantum map, a single actual nonlinear step between **any two exact two-dimensional total Weyl characters** has a uniform logarithmic norm deficit on the physical permutation complement, in every fixed balanced degree. No additional offset branching, third observation, independent clock phase or changed coupling is used. This does not claim a gap on a coherent sum or a wide interval of total characters, nor identify the fixed-map spectral point process.

## 1. Statement

Fix \(r\ge1\). On the \(r\)-factor physical operator space, identified with the balanced \(r,r\) tensor representation, use the normalized Hilbert--Schmidt norm and put
\[
 {\cal U}_N=\operatorname{Ad}(U_N^{\otimes r}),\qquad
          U_N=e^{iN10^{-80}A_N}M_N .
\]
For \(v\in(\mathbb Z/N)^2\) let \(D_{v,N}=\operatorname{Ad}(W_{v,N}^{\otimes r})\), the actual common Weyl translation. The raw scalar Weyl cocycle cancels in this balanced representation, so \(v\mapsto D_{v,N}\) is an honest finite abelian representation. Write \(P_{w,N}\), \(w\in(\mathbb Z/N)^2\), for its exact character projectors:
\[
      P_{w,N}=N^{-2}\sum_{v\in(\mathbb Z/N)^2}e_N(-w\cdot v)D_{v,N}.
\]
This is the total Weyl character convention (up to the fixed invertible quarter turn between label and character). Write \(\mathscr P_{r,N}\) for the span of all physical permutation operators on the \(r\) tensor factors. It reduces \({\cal U}_N\) and every \(P_{w,N}\), and is fixed by \({\cal U}_N\) and \(D_{v,N}\). Hence \(P_{w,N}\) is the identity on it if \(w=0\) and zero otherwise.

There are \(c_r>0\) and \(N_r\) depending on the literal map and fixed \(r\) such that at every odd \(N\ge N_r\), for **all** exact \(w,w'\) at that dimension,
\[
  \left\|P_{w',N}{\cal U}_N P_{w,N}\big|_{\mathscr P_{r,N}^{\perp}}\right\|
             \le 1-\frac{c_r}{(\log N)^2}.
\]
When at least one of \(w,w'\) is nonzero this holds on the entire operator space, since the invariant component of the block is zero. When both are zero the displayed finite permutation space is exactly the unit singular subspace. This includes characters \(w/N,w'/N\) tending to zero at arbitrary relative rates; no separation from a macroscopic exceptional center is needed.

In particular for a prescribed calendar of \(d\) successive exact total-character projections, the actual chronological product with a single native \({\cal U}_N\) between each pair has norm on the complement at most \((1-c_r/(\log N)^2)^{d-1}\). The invariant part is exactly the permutation projector if all characters are zero and zero otherwise, with the appropriate endpoint convention. This is a true contraction for deterministic exact character calendars, not an estimate of the unrestricted sum of their amplitudes.

## 2. A classical twisted positive average and its exact finite Weyl comparison

In this section classical symbols have \(r\) ordinary Weyl-center torus factors, not the \(2r\) physical endpoint torus factors used in §3. Choose the consistent orientation of the ordinary Weyl Egorov formula; write \(R(F)\) for the corresponding diagonal classical Koopman isometry on \(L^2((\mathbb T^2)^r)\) and \(R(T_t)\) for common translation by \(t\in\mathbb T^2\). The theorem of [TRACE-2047](native_classical_all_degree_total_character_uniform_gap.md) is invariant under the alternative bare-conjugacy or inverse convention, with characters relabeled to match.

For any pair of integer characters \(w,w'\in\mathbb Z^2\), write \(P_w^{\rm cl}\) for the continuous common-translation character projector,
\[
 P_w^{\rm cl}=\int_{\mathbb T^2}e(-w\cdot t)R(T_t)\,dt,\quad
 Q_{w'}^{\rm cl}=R(F)^*P_{w'}^{\rm cl}R(F),
 \qquad T_{w,w'}^{\rm cl}=\tfrac12(P_w^{\rm cl}+Q_{w'}^{\rm cl}).
\]
These two projectors reduce mean-zero functions. TRACE-2047 supplies a uniform norm bound \(\theta_r<1\) for their compression \(Q_{w'}^{\rm cl}P_w^{\rm cl}\) there. Their positive average has norm at most \((1+\theta_r)/2\) there. Indeed for any two orthogonal projectors \(P,Q\), the map \(x\mapsto(Px,Qx)\) has squared norm \(\|P+Q\|\); its product with its adjoint on \(\operatorname{ran}P\oplus\operatorname{ran}Q\) has identity diagonal blocks and off-diagonal blocks of norm at most \(\|PQ\|\). The norm bound follows by the scalar two-block quadratic inequality. On constant functions the average acts by \(\tfrac12({\bf1}_{w=0}+{\bf1}_{w'=0})\). Thus there is \(\rho_r<1\) bounding the average on mean-zero at zero pair, and on the whole symbol space when at least one of the characters is nonzero. These are uniform bounds over all integer \(w,w'\).

Use the true quantum positive average
\[
 T_{w,w',N}=\tfrac12(P_{w,N}+{\cal U}_N^*P_{w',N}{\cal U}_N).
\]
Take centered integer representatives of both finite characters, so \(|w_i|\le(N-1)/2\). For any fixed nonnegative integer \(b\) and integer \(a>1\), the following exact-grid alias estimate holds for either of the two continuous classical translation actions \(G_t=R(T_t)\) or \(G_t=R(F)^*R(T_t)R(F)\):
\[
 \left\|N^{-2}\!\!\sum_{v\in(\mathbb Z/N)^2}e_N(-w\cdot v)G_{v/N}f
                    - \int_{\mathbb T^2}e(-w\cdot t)G_tf\,dt\right\|_{H^b}
       \le C_{a,b}N^{-a}\|f\|_{H^{a+b}}.                              \tag{1}
\]
To see this take the \(H^b\)-valued Fourier coefficients \(f_\ell\) of the smooth parameter map \(t\mapsto G_tf\). The exact finite weighted sum minus the integral is \(\sum_{k\in\mathbb Z^2\setminus\{0\}} f_{w+Nk}\). Cauchy--Schwarz with weight \((1+|\ell|^2)^a\) bounds its \(H^b\) norm by \(C_a N^{-a}\|t\mapsto G_tf\|_{H^a_tH^b}\): for \(k\ne0\) the centered \(w\) gives \(|w+Nk|_\infty\ge N|k|_\infty/2\), and \(\sum_{k\ne0}|k|_\infty^{-2a}<\infty\). The group parameter derivatives and spatial derivatives of the fixed smooth maps, including \(F^{\pm1}\), are bounded on their compact parameter spaces. The chain rule and the volume-preserving composition bound give \(\|t\mapsto G_tf\|_{H^a_tH^b}\le C_{a,b}\|f\|_{H^{a+b}}\). This derivation does not differentiate the varying character weight and never compares its finite character to a small fixed integer. Absolute Fourier summation in \(H^b\) follows from the same estimates. Smooth inputs suffice below.

Let \(\operatorname{Op}_N\) be the actual ordinary integer-lift Weyl quantization on these \(r\) factors. Use the reviewed ordinary finite Weyl norm bound of TRACE-1932,
\[
 \|\operatorname{Op}_N f\|_{2,N}
       \le\|f\|_2+C_s N^{-s}\|f\|_{H^s},\qquad s>r,
\]
from absolute control of residue aliases by the weighted square-sum. For fixed smoothly parameterized quantum words in \(D_{v,N}\) and \({\cal U}_N^{\pm1}\), the one-body sine cubic remainder and its tensor version in [TRACE-1932, §2](native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md) give the discrete individual Egorov error in normalized Hilbert--Schmidt norm bounded by
\[
                   C_s N^{-2}(\|f\|_{H^3}+N^{-s}\|f\|_{H^{s+3}}).
\]
Here only one fixed map and its inverse are needed to compare the conjugated translation. Actual grid translations are exact. All seminorms are uniform in the compact parameter family. Combining this step **termwise at the exact grid**, with (1) at \(b=0,s\), yields
\[
 \begin{split}
 \|T_{w,w',N}\operatorname{Op}_N f-\operatorname{Op}_N(T_{w,w'}^{\rm cl}f)\|_{2,N}
 \le C_{a,s}\big[&
 N^{-2}(\|f\|_{H^3}+N^{-s}\|f\|_{H^{s+3}})\\
 &+N^{-a}(\|f\|_{H^a}+N^{-s}\|f\|_{H^{a+s}})\big].                    \tag{2}
 \end{split}
\]
This is uniform in the two finite characters. The classical representatives on the right are fixed as centered integers for that dimension, including when a character is exactly zero. The weighted average has bounded operator norm on every fixed Sobolev space because its scalar coefficient magnitudes are one and each compact group composition has fixed Sobolev bounds; the same is true of its iterates with bound \(B^n\) at finitely many required orders. No bound on \(w,w'\) besides the centered representative convention in the alias sum is used.

Fix \(1/2<\alpha<2/3\), \(M=\lfloor N^\alpha\rfloor\), and choose small \(b_*>0\) with \(n_*=\lfloor b_*\log N\rfloor\). For any unit \(L^2\) input \(f\) supported on the centered Weyl cube of radius \(M\), its derivatives through fixed order \(j\) have norms \(O_j(M^j)\). On the mean-zero subspace if both characters vanish, and on the whole space otherwise, telescope (2), using the contraction of the true quantum positive average and the uniform classical Sobolev growth. The accumulated error is bounded by
\[
 C n_* B^{n_*}\big(N^{-2}M^3+(M/N)^a\big)(1+(M/N)^s),
\]
and the alias cost at the final classical iterate is at most \(CB^{n_*}(M/N)^s\). All tend to zero polynomially by choosing \(b_*\) with \(b_*\log B\) smaller than half the positive exponents \(2-3\alpha,a(1-\alpha),s(1-\alpha)\). The classical norm decays as \(\rho_r^{n_*}\). Thus for some \(\eta>0\),
\[
      \|T_{w,w',N}^{\,n_*}\operatorname{Op}_N f\|_{2,N}
                            \le C N^{-\eta}\|f\|_2.                    \tag{3}
\]
Only the artificial observation average is iterated logarithmically; no long consecutive Egorov of the native dynamics is invoked.

In testing the theorem take a unit \(x\in\operatorname{ran}P_{w,N}\) with squared output loss \(L=\|(I-P_{w',N}){\cal U}_Nx\|^2\). Then \(\|(I-T_{w,w',N})x\|\le\sqrt L/2\). By self-adjointness, telescoping \(n_*\) such differences and dualizing (3) gives for the exact orthogonal projection \(L_M\) onto the centered Weyl cube
\[
                 \|L_Mx\|\le C_r(\log N\,\sqrt L+N^{-\eta}).            \tag{4}
\]
At the zero-character pair the only excluded low test is the scalar, whose coefficient is zero if \(x\perp\mathscr P_{r,N}\). The same bound holds for every \(xR_\pi\), where \(R_\pi\) is a physical tensor place permutation: right multiplication commutes with the two collective conjugations and all Weyl translations, preserves loss, and makes the constant coefficient zero in that same case because \(x\perp\mathscr P_{r,N}\). At a nonzero-character pair the entire low cube is allowed. Equation (4) is a norm bound on the whole low cube, not a bound for one selected Weyl label.

## 3. Actual physical endpoint support of a bad sequence

Suppose the asserted uniform logarithmic norm gap fails. Choose \(N_i\to\infty\), arbitrary exact character pair \(w_i,w_i'\), and unit \(x_i\in\operatorname{ran}P_{w_i,N_i}\cap\mathscr P_{r,N_i}^{\perp}\) for which \(L_i(\log N_i)^2\to0\). The squared loss formulation is equivalent to the claimed norm deficit up to universal constants. The exact character-to-character support theorem of [TRACE-2040, §4](native_all_degree_translation_group_rigidity.md) applies to the actual \(2r\) endpoint Husimi measures: after a weakly convergent subsequence their probability limit \(\nu\) is supported on actual multiset matching of the \(r\) outgoing and \(r\) incoming endpoint positions. The quantum theorem in that source uses the exact total signed center constraint of \(P_{w_i}\) and its target, and the two genuine translation groups obtained by torsion-grid rounding. It is not a classical compactness argument on the ordinary \(r\)-factor Weyl-center symbol. Endpoint signs and transpose of incoming operators are as in TRACE-2040.

We also need a finite list of actual group words with positive logarithmic chord stretch. TRACE-2040 §2, or the stronger derived-group closure in TRACE-2047 §2, proves that the smooth closure of translations and \(F^{-1}\)-conjugated translations contains every smooth Hamiltonian flow. In particular approximate the sixteen fixed ideal sinusoidal shear flows of [TRACE-1931, §1](native_collective_total_hop_logarithmic_distance_drift.md), whose averaged log tangent stretch is uniformly strictly positive. Choose the approximating words as exact inverse pairs, by simultaneous smooth approximation of each chosen positive flow and continuity of inversion. The finite family \(\mathcal W\) so obtained has strictly positive averaged log stretch at every point/direction, bounded fixed derivative seminorms and a common bi-Lipschitz bound \(B\). For each \(N_i\), round every time/translation parameter to the actual \(N_i\)-torsion grid. The resulting **actual** word maps converge smoothly to the fixed words; their uniformly bounded derivatives and their uniformly positive averaged tangent stretch therefore hold at every sufficiently large \(i\). Uniform Taylor expansion and the usual concavity bound for combined Euclidean lengths give a fixed positive mean logarithmic stretch on every sufficiently short nonzero actual pairing chord vector (including a finite list of individual chords in any prescribed permutation chart). This uses the real area-preserving F and does not posit a common quantum shear control.

## 4. The compensated logarithmic drift removes the Planck-scale pairing neighborhoods

For an exact torsion translation the hypothesized \(x_i\) is a scalar eigenvector. For a conjugated translation \({\cal U}_{N_i}^*D_v{\cal U}_{N_i}\), its distance from the prescribed scalar action is at most \(2\sqrt{L_i}\): decompose \({\cal U}_{N_i}x_i\) into its exact target phase projection and orthogonal error. Thus every implemented fixed-length word of §3 moves \(x_i\) up to a scalar with error \(O_\mathcal W(\sqrt{L_i})\). The phase of every word is immaterial for expectation comparisons. This is the exact two-observer projective loss mechanism, involving every full torsion power but no growing word length.

Let \(R_\pi\) denote the combined physical chord length pairing the outgoing endpoints to the incoming endpoints in one permutation chart. Set \(\delta=M/(C_1N)\) with large fixed \(C_1\) and choose a small fixed upper cutoff \(r_0\). Use the same capped log test as [TRACE-1932, the pairing drift argument](native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md) and [the polynomial native pairing proof, §§3–4](native_polynomial_index_arithmetic_subgroup_affine_monitor_design.md),
\[
 a_{\pi,\delta}=f_\delta(R_\pi),\qquad
          f_\delta(R)=-\int_\delta^{r_0}\chi(R/s)\,ds/s,
\]
with smooth fixed \(\chi\) equal one up to \(1/2\), zero from one onward. Its Weyl operator norm is \(O_r(\log N)\) by the previously proved ordinary periodic scaled-smooth Fourier coefficient bound. Consequently each actual implemented word's expectation movement is \(O_r(\sqrt{L_i}\log N_i)=o(1)\). Compare this operator and its pullbacks by the **actual rounded smooth words** directly with their positive physical Husimi tests. The ordinary scaled Weyl/Egorov and Gaussian-frame errors in those cited proofs are
\[
            O_r(N^{-2}\delta^{-3})+O_r(N^{-1/2}\delta^{-1})=o(1)
\]
for our choice of \(\alpha>1/2\); fixed smooth word constants are uniform. These estimates apply to the actual conjugated translations as fixed finite kick/bare/translation products, telescoped by unitarity, with the true pullback in the comparison. No error of comparing a limiting diffeomorphism to a microscopic-scale test is inserted. Therefore the word-averaged capped-log drift in the original positive Husimi measures tends to zero.

In each chart the lower-cap event \(R_\pi\le B\delta\) is negligible. The exact finite relative Gaussian ambiguity law of TRACE-1932 in the chart obtained by right multiplication by \(R_\pi\) bounds its probability by the low cube mass squared plus \(O_r(N/M^2)\); choose \(C_1\) large so the cap maps inside the half-radius \(M\) relative Weyl ball apart from this Gaussian tail. Both terms vanish by (4) and \(\alpha>1/2\). No estimate of the mass in high Weyl modes themselves is being claimed.

On \(B\delta<R_\pi<r_0/(2B)\) the actual word average increases the capped log by at least a fixed \(g'>0\), on \(R_\pi>B r_0\) it contributes zero, and globally the drift is bounded by the fixed log bi-Lipschitz constant (with an inessential fixed small-cutoff constant). By the multiset support of §3, \(\sum_\pi\nu(R_\pi=0)\ge1\). After taking this weak limit choose the fixed \(r_0\) so small that \(\nu(0<R_\pi\le2B r_0)\) is arbitrarily small for all finitely many charts, by continuity from above of finite measures. The closed upper transition annulus is then negligible in limsup by Portmanteau; the open upper cap contains liminf mass at least \(\nu(R_\pi=0)\), and the lower cap has already been removed. Hence summing the averaged drifts over all charts has a strictly positive liminf, contrary to its \(o(1)\) value. This proves impossibility of the hypothesized countersequence, uniformly over all exact characters at odd dimensions. The argument does not require quantitative distinct-representative near-coincidence rates; it works also with coincidences of many paired labels.

Taking square roots of the resulting squared deficit adjusts the fixed positive constant in the stated norm inequality. The common permutation space reduces both operators exactly, and when either character is nonzero the product vanishes there. Finally multiplication of the same uniform norm bounds shows the asserted deterministic calendar consequence, with no interpolation of character projectors or assumptions about signs of their summed amplitudes.

**Boundary.** The proof closes the near-unit exceptional subspace for individual exact total Weyl character blocks of the actual one-step balanced evolution, including the zero block after removing actual permutation tensors. It uses no random nearby map, no extra branch choice, and no selected weak-symbol approximation on the claimed full block. Its hypotheses do not cover a coherent superposition of many total characters or a broad aperture projecting on their union; bounds for individual blocks do not imply a bound for their coherent aggregate. Consequently this is not a solution of the original all-order signed Heisenberg discrepancy, the canonical value \(8/3\), or the microscopic BGS limit.
