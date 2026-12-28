# A fixed residual alphabet quantum gap from one adjacent-offset observation

**Registry:** BGS-TRACE-2043. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** This is a uniform norm-gap theorem at the literal fixed native kick and at a genuinely fixed, sufficiently large residual alphabet, with **one additional actual observation at an adjacent low coordinate offset**. It is not a theorem for the original single three-date chronology with only one low history. The extra observation supplies a Planck-scale commutator without changing the passive propagator, replacing the growing echo used when the alphabet diverges. We also obtain a charge-delocalization restriction on the remaining possible exceptional vectors of the original three observations.

## 1. Statement

Use the literal odd-dimensional native \(U_N=e^{iN10^{-80}A_N}M_N\), \(Z=T_N(0,1)\). Let \(K\mid N\) be odd, \(h=N/K\), \(D=Z^h\), fix allowed low offsets \(0\le b_0,b_1<h\), and set
\[
 V_0=D,\quad V_1=(U_NZ^{b_0})^*D(U_NZ^{b_0}),\quad
 V_2=(U_N Z^{b_1}U_N Z^{b_0})^*D(U_N Z^{b_1}U_N Z^{b_0}).
\]
These are the original three chronological generators of [TRACE-2001](native_fixed_residual_alphabet_discrete_group_barriers_and_conditional_gap_criterion.md). Add the single generator
\[
             V_3=Z^{-1}V_1Z=(U_NZ^{b_0+1})^*D(U_NZ^{b_0+1}).
\]
This is the actual adjacent-offset version of the first conjugated observation, even if \(b_0+1=h\): that offset is physically legitimate and equals the next high coordinate in the zero low coset. The four generators need not correspond to one successive four-date history. They can be drawn from two branching physical offset schedules; no continuously varied mark or coupling is assumed.

Fix nonnegative integers \(p,q\) with \(p+q\ge1\) and let \(R(V)=V^{\otimes p}\otimes\bar V^{\otimes q}\). For arbitrary \(c_j\in\mathbb Z/K\), set \(P_j=K^{-1}\sum_{a=0}^{K-1}e_K(-a c_j)R(V_j^a)\) and \(T=\tfrac14\sum_{j=0}^3P_j\). With \(p=q=r\), write \(\mathcal I_R\) for the actual permutation-invariant tensor space; for \(p\ne q\) use the entire representation space. Then there are \(K_0,N_0,c>0\), depending on the literal map and fixed \(p,q\), such that for every odd \(N\ge N_0\), every \(K\mid N\) with \(K\ge K_0\), and all stated offsets and residues,
\[
 \begin{aligned}
 \|T\|&\le1-c && (p\ne q),\\
 \|T|_{\mathcal I_R^\perp}\|&\le1-c/(\log N)^2 && (p=q).
 \end{aligned}
\]
On \(\mathcal I_R\), \(T\) acts by the fraction of the four residues equal to zero; hence when at least one is nonzero the balanced bound holds on the whole space, after adjusting \(c\). The equivalent projection-product norm bound (up to fixed factors in the gap) holds for the ordered product of these four actual common-frame projectors by the elementary successive projection loss inequality. No result for the triple alone follows by dropping one projector. At fixed \(K\ge K_0\) there is no \(N\)-dependent mark alphabet or high-word cutoff.

## 2. A real bounded phase from an adjacent physical offset

Use the ordinary integer-lift Weyl convention from [FM-001](fixed_model_symmetry_theorem.md) and [TRACE-1932](native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md), where \(Z=\operatorname{Op}_N e_{v_0}\), \(v_0=(0,1)\), \(e_v(z)=\exp(2\pi i v\cdot z)\). Conjugation by an actual \(V_j^m\) implements its precise classical finite-time pullback \(F_{j,N}^{m/K}\), in the consistent orientation of TRACE-2001; choosing every inverse instead only changes signs of the fixed times below. Let \(G_j^u\) be the original continuous-time period-one groups at zero low offsets, with \(G_0^u(z)=z+u e\), \(e=J v_0\) up to the common orientation sign. For any fixed smooth test \(a\),
\[
 V_j^m\operatorname{Op}_N(a)V_j^{-m}
                 =\operatorname{Op}_N(a\circ F_{j,N}^{m/K})+O_a(N^{-2})
\]
in operator norm, uniformly over actual \(m/K\) and actual low cosets. This fixed-time variant follows directly from the ordinary Weyl sine multiplier and absolute Fourier coefficient sums in TRACE-1932: the cubic sine remainder is \(C N^{-2}|k|^3|l|^3\); Duhamel applied to the fixed smooth classical transport bounds its Fourier \(\ell^1\) norm at the required orders, uniformly on the compact time/translation family. Only a fixed number of native kick factors is present in any such conjugated translation. Also products of two fixed smoothly bounded symbols differ from quantization of their ordinary product by \(O(N^{-1})\) in operator norm by the exact Weyl phase. These statements retain the usual ordinary modular aliases; the finite evaluation is a contractive algebra representation on absolutely summable coefficients.

For integers \(m,a\) define the genuine word
\[
 Q_m=V_3^m V_1^{-m}=Z^{-1}V_1^m Z V_1^{-m},\qquad
 C_{m,a}=D^a Q_m D^{-a}Q_m^{-1}.
\]
Thus \(C_{m,a}\) uses six letters, each a full power of one of the four allowed observers. It contains no small-step primitive translation as a *separate* allowed letter. Its equality with the right-hand expression is the exact effect of changing one true low offset by one.

Consider a sequence \(N_i\to\infty\), \(K_i\to\infty\), with admissible offsets and choose \(m_i/K_i\to t\), \(a_i/K_i\to u\) for fixed small positive \(t,u\). The offsets in physical units tend to zero. Write, on the natural lifted torus,
\[
 \Delta_t(z)=v_0\cdot(G_1^t(z)-z),\qquad
 f_{t,u}(z)=2\pi(\Delta_t(G_0^uz)-\Delta_t(z)).
\]
The increment is smooth real periodic, since \(G_1^t\) is isotopic to the identity, and its constant translation part disappears in the difference. Direct application of the preceding fixed-symbol estimates to the **exact** quotient identity gives
\[
 \|Q_{m_i}-\operatorname{Op}_{N_i}e^{2\pi i\Delta_t}\|=o(1),\qquad
 \|C_{m_i,a_i}-\operatorname{Op}_{N_i}e^{i f_{t,u}}\|=o(1).
\]
For the first equality use the actual transported \(e_{v_0}\) before taking the parameter limit; the absolute symbol Fourier sums give \(o(1)\) for smooth parameter convergence without requiring a rate relative to \(N\). For the second, conjugate that **bounded** symbol by the actual \(D^{a_i}\), then multiply by the adjoint symbol. No multiplication of a smooth offset error by \(N\) occurs. No asymptotic approximation of \(U_N\) itself by its bare cat is used.

The function \(f_{t,u}\) can be made nonconstant with \((p+q)\|f_{t,u}\|_\infty<\pi\). Indeed the real phase of \(G_1\) is \(\theta_1=w\cdot z+\) a smooth periodic increment, with \(w=S^{-1}v_0\); its Hamiltonian vector field is \(J\nabla\theta_1\) in TRACE-1917 conventions. Consequently the mixed derivative of \(f_{t,u}\) at \((0,0)\), up to a nonzero orientation sign, is \(2\pi\partial_e^2\theta_1\). The actual Fourier stripe at \(k_*=(7,-5)\) of the periodic increment of \(\theta_1\) is nonzero by [TRACE-1917, §1, first-jet stripe (2)–(3)](native_collective_total_hop_classical_gap_quantum_delocalization.md), and \(k_*\cdot e\ne0\). Thus the corresponding Fourier coefficient of this mixed derivative is nonzero. Since \(f_{t,0}=f_{0,u}=0\), the fundamental theorem of calculus in both parameters gives \(f_{t,u}/(tu)\) tending in smooth norm to that mixed derivative as positive \(t,u\to0\). Choose these times small and fixed for the degree in question. This is a fixed nonconstant phase at the literal coupling, not a phase whose witness stripe drifts to high frequencies.

## 3. Quantum multiset pairing and unbalanced norm exclusion

We prove existence of a single sufficiently large alphabet cutoff. If the asserted unbalanced estimate failed for every cutoff and positive constant, choose a countersequence with \(N_i,K_i\ge i\) and unit \(x_i\) of loss \(\mathcal L_i=1-\langle x_i,Tx_i\rangle\to0\). If the balanced estimate failed in that same uniform sense, choose \(N_i,K_i\ge i\) and unit \(x_i\in\mathcal I_R^\perp\) with \((\log N_i)^2\mathcal L_i\to0\). Thus in either case the actual admissible coset offsets divided by \(N_i\) tend to zero. This argument proves existence of a cutoff; it does **not** claim a continuous-group law at an arbitrarily prespecified small fixed alphabet, nor assign a numerical cutoff to \(41\).

Each projection defect satisfies \(\|(I-P_j)x_i\|\le2\sqrt{\mathcal L_i}\); hence every full power \(R(V_j^m)\) acts on \(x_i\) up to its appropriate scalar with error at most \(4\sqrt{\mathcal L_i}\), uniformly in \(m\). Products of fixed word length telescope. For the genuine commutator \(C_{m_i,a_i}\) of §2 the scalar phases **cancel exactly**, even when the chosen affine residues of \(V_1\) and \(V_3\) differ. Therefore \(\|(R(C_{m_i,a_i})-I)x_i\|\to0\).

Take a subsequential positive physical Husimi marginal limit \(\nu\) on the \(p+q\) endpoint tori, using the tensor ordinary coherent frame with incoming transpose as in [TRACE-1939](native_uniform_affine_collective_calendar_and_linearly_conditioned_design.md) and the pairing proof of [TRACE-1999](native_arbitrary_integer_weight_polynomial_affine_gap_harmonic_kernel_isolation.md). Fixed smooth tests have the same limits as ordinary Weyl quantization. For each fixed time approximate it by a grid power of each of the **original** \(V_0,V_1,V_2\). Their projective defect tends to zero, so fixed-test Egorov and smooth convergence of the actual maps show that \(\nu\) is invariant under every common classical group \(G_j^t\) (first apply to rational \(t\), then continuity). No invariance under the continuously varying observers is inferred for a sequence whose alphabet stays bounded. From §2 and the same fixed-test correspondence in the genuine mixed tensor representation,
\[
                  \int \exp\!\left(i\sum_\ell n_\ell f_{t,u}(z_\ell)\right)d\nu=1,
\]
where \(n_\ell=1\) for outgoing factors and \(-1\) for incoming factors; an overall orientation reversal is harmless. Unit modulus and the strict range bound force the real signed sum to be zero \(\nu\)-almost surely.

Condition \(\nu\) on each of its finitely many exact endpoint equality patterns of positive mass. These strata are invariant for the common maps. The continuous groups have the actual invariant distinct-pair rigidity used in TRACE-1999/2000: every distinct pair of class representatives has product Haar law and each representative has Haar law. The one-point conclusion follows also by taking its product with Haar, which has zero coincidence mass. Thus on a normalized stratum the variance of the signed sum equals
\[
               \operatorname{Var}_{\mathrm{Haar}}(f_{t,u})
                         \sum_E\left(\sum_{\ell\in E} n_\ell\right)^2 .
\]
This identity uses pairwise Haar only, not independence of three or more endpoints. The nonconstant phase has strictly positive variance. Every equality class must therefore be charge-balanced. If \(p\ne q\), their total charge cannot be zero, a contradiction to the unbalanced countersequence. If \(p=q=r\), this proves actual multiset matching support, including every coincidence intersection, for the weak limit of the balanced countersequence.

## 4. Balanced complement: use the actual finite words, not continuous rounding at the Planck scale

Take \(1/2<\alpha<2/3,\ M=\lfloor N^\alpha\rfloor\). For the original three observers the uniform finite-alphabet classical gap of [TRACE-2005](native_finite_alphabet_stable_classical_pair_gap.md) and its low-Weyl corollary apply. The proof of that corollary uses only projective all-power defects \(\le C\sqrt{\mathcal L_i}\), not any exact initial projector once these defects have been established. Equivalently apply it directly by telescoping the positive average of the original three projectors (the fourth is not used in that estimate). The same holds for \(x_i\) right-multiplied by every physical factor permutation, which commutes with the collective observations. Thus in every permutation-pairing chart \(\pi\) its centered Weyl cube of radius \(M\) has norm
\[
               O(\log N\sqrt{\mathcal L_i}+N^{-\eta})=o(1).
\]
Here the finite-grid classical comparison retains the exact offsets and phases. No error \(M/K\) from a dense continuous time grid is used. It is the finite-grid estimate of TRACE-2005's companion, not the continuous approximation estimate at growing \(K\) of TRACE-2000.

Use the finite symmetric common word list of positive mean short-chord log stretch \(g>0\) and bounded bi-Lipschitz constant from [TRACE-1931](native_collective_total_hop_logarithmic_distance_drift.md), as in TRACE-2005. For each geometry word round each time to the actual residual grid, with the actual coset offsets. These **actual** words \(F_{w,i}\) have uniformly bounded fixed smooth seminorms, and by smooth parameter convergence their average tangent log stretch at every point/direction remains at least \(g/2\) for large \(i\). Uniform Taylor control then gives a positive short-chord log drift at all sufficiently short nonzero chords, also for the combined Euclidean chord length in any pairing chart by concavity of log. No comparison of these words with limiting words on a rapidly varying test is made.

For clarity fix one chart with combined multiset-pairing chord length \(R_\pi\). Put \(\delta=M/(C_1N)\) with large fixed \(C_1\), and use the capped logarithm \(a_{\pi,\delta}=f_\delta(R_\pi)\) at fixed small upper cutoff \(r_0\), as in [the polynomial native pairing proof, §§3–4](native_polynomial_index_arithmetic_subgroup_affine_monitor_design.md). Its operator norm is \(O(\log N)\). The actual word has projective movement \(O(\sqrt{\mathcal L_i})\), hence its expectation drift for that operator is \(o(1)\). The smooth cap may be compared with the positive Husimi frame and the **actual** pullback using precisely the previously proved ordinary scaled Fourier errors \(O(N^{-2}\delta^{-3})\) and \(O(N^{-1/2}\delta^{-1})\). They tend to zero for the chosen \(\alpha>1/2\). Their constants are uniform for these actual smooth words. Thus the average expected capped-log drift in the positive Husimi measure is \(o(1)\). The lower-cap event \(R_\pi\le B\delta\) is negligible by the previously proved exact Gaussian relative-Weyl law: its mass is bounded by the squared low-cube norm plus \(O(N/M^2)=o(1)\). No estimate of the full high Weyl complement is assumed here.

On \(B\delta<R_\pi<r_0/(2B)\) the averaged actual drift is positive, say at least a fixed \(g'>0\), with no contribution for \(R_\pi>B r_0\), and a uniform lower bound \(-C_r\log B\) elsewhere. There is no need for a quantitative conditional two-point law in order to handle the upper transition annulus. After taking the putative countersequence limit \(\nu\), choose the fixed \(r_0>0\) so small that every chart's \(\nu\)-mass on \(0<R_\pi\le2B r_0\) is arbitrarily small: continuity from above of a probability gives this without a rate. Portmanteau controls the upper closed transition annulus \([r_0/(2B),B r_0]\); the open set \(R_\pi<r_0/(2B)\) has liminf mass at least \(\nu(R_\pi=0)\). Remove the already negligible lower cap. Summing over the finitely many charts, the liminf drift is then at least a positive multiple of \(\sum_\pi \nu(R_\pi=0)\) minus an arbitrarily small error. By §3 this sum is at least one. This contradicts zero average drift and proves the balanced norm estimate.

For the product-of-projections interpretation, if a unit vector has total squared product loss \(L\), the sum of its squared distances to the four ranges is at most \(10L\): for the \(j\)-th projection use the triangle inequality with the previous \(j\) losses and Cauchy–Schwarz. Thus a gap of the positive average gives a comparable squared product loss. The common permutation space reduces all the operators, so the argument restricts to its complement. This equivalence concerns the stipulated four common-frame tests, not the original chronology with only three.

## 5. A necessary microscopic charge spread for exceptional vectors of the original triple

Let \(x\) be a unit vector in the same relevant complement for the original three projectors \(P_0,P_1,P_2\). Let \(L_3=1-\langle x,\tfrac13(P_0+P_1+P_2)x\rangle\) and
\[
         d_Z(x)=\min_{|\lambda|=1}\|(R(Z)-\lambda)x\|.
\]
Choose the added affine phase of \(V_3\) equal to that of \(V_1\). Its exact character projector is \(P_3=R(Z)^*P_1R(Z)\). Consequently
\[
       \|(I-P_3)x\|\le\|(I-P_1)x\|+d_Z(x)
\]
by unitary conjugation and contraction. The four-observer loss is therefore at most \(C(L_3+d_Z(x)^2)\). The proved norm estimates imply \(L_3+d_Z(x)^2\ge c'\) for unequal degrees and at least \(c'/(\log N)^2\) on the balanced permutation complement, with the same large-alphabet scope. For instance an original unequal-degree near-survivor must possess a strictly positive microscopic total-Weyl phase spread even if its residue modulo \(K\) is exact. This restriction is not an exclusion of all such broadly spread original near-survivors.

**Boundary.** The extra observation can be implemented physically at the one-coordinate-shifted low offset; no proof is given that it is quantitatively synthesized by words in the original single three-observer group. Exact group density at every algebraic time does not supply such a synthesis rate. Consequently the literal fixed-pin spectral limit, the original three-observer fixed-alphabet gap, and the canonical signed value \(8/3\) are not claimed. The result isolates a concrete additional bounded-length phase mechanism that suffices to bypass the fixed-grid echo calibration obstruction and replaces the separate conditional pair near-coincidence hypothesis by a direct limiting annulus argument.
