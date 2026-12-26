# BGS: quantitative high-frame clock obstruction and polylogarithmic nuclear burn-in for nonnormal finite future transfer

**Registry: BGS-TRACE-1566.** This note isolates finite quantitative implications and a conditional sharpening of the already developed native singular-rank theorem. No native high-sector gap is proved. The finite and analytic scope is stated below.

## 0. Sources and dependencies

Pin source ancestry main 91d25a6b39052faefd2650cfec09c28cf475b730. Read:
- TRACE-1309, mathematics/fixed-map/native_finite_future_transfer_subcubic_singular_rank_and_algebraic_count.md: long-power singular rank proof, actual aperture trace, subcubic algebraic count and existing repeated-block nuclear argument.
- The positive bridge criterion and conditional compatible Heisenberg moment in mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md, Theorem 3 and Corollary 3a.
- TRACE-1554, mathematics/fixed-map/native_homoclinic_bridge_coupling_without_rare_path_loss.md §§3,5: positive adjoint-isotypic bridge gap, scalar relative word mixing, operator-to-uniform-bridge converse. This is a separate newer proved prerequisite, TRACE-1554 on the publication stack.
- TRACE-1559, mathematics/fixed-map/native_two_color_winding_panel_high_frame.md, §2–3: exact high-sector frame character and parity-Weyl ensembles. Finite lower bound and Gram identities derived below are independent of any unevaluated native two-color moment.

All native implications are conditional on the validity of the quoted actual native regularity, true polynomial winding comparisons, positive aperture trace bound and actual bridge/finite-word identities. The extension from TRACE-1309 is a close audit of its written proof, not another assumed result. It does not use PR #508's higher corrected orbit weights, nor a comparison of native Bloch returns with new corrected coefficients.

## 1. Exact necessary panel size for the strong high-frame trace criterion

On N≥3 use the degree-two high isotypic complement of the two trivial copies and four traceless adjoint copies. The character is
\[
  \chi_{\rm high}(U)=|\operatorname{Tr}U|^4
                    -4|\operatorname{Tr}U|^2+2
       =(|\operatorname{Tr}U|^2-2)^2-2\ge-2.
\]
At I its value is \(d_{\rm high}=N^4-4N^2+2\), the actual high dimension. Let the finite unitary representative word transfer use first-(v−1) future symbol states s and t-step bridge probabilities p_t(s,q). The Parry conditional path law is uniform among same endpoint paths, with J_{s,q} their number. The corresponding exact high-frame excess is
\[
 \mathscr E_{s,q}=\frac1{J_{s,q}^2}\sum_{P,P'}\chi_{\rm high}(u_P^*u_{P'})
                =\operatorname{Tr}_{high}(B_{s,q}^*B_{s,q})\ge0,
 \quad
 \overline{\mathscr E}(t)=\sum_{s,q}\pi_s p_t(s,q)\mathscr E_{s,q}.
\]
Terms with zero transition probability are omitted.

The diagonal P=P' terms alone contribute \(d_{\rm high}/J_{s,q}\), and every remaining term ≥−2. Hence the exact finite lower bound
\[
 \boxed{\mathscr E_{s,q}\ge
             \left(\frac{(N^2-2)^2}{J_{s,q}}-2\right)_+ .}       \tag{C1}
\]
Taking mean yields
\[
 \overline{\mathscr E}(t)\ge (N^2-2)^2 C_t-2,\qquad
 C_t=\sum_{s,q:p_t(s,q)>0}\pi_s\,\frac{p_t(s,q)}{J_{s,q}}.
\]
Consequently the strong sufficient criterion \(\overline{\mathscr E}(t)\le1-c\) requires \(C_t\le (3-c)/(N^2-2)^2\).

Let A be the fixed primitive symbol adjacency oriented from row initial to column terminal, λ its Perron root, r a positive right Perron vector, and \(\pi_i^{sym}\) stationary scalar symbol probabilities. The word length is v−1 (v≥2). Every allowed new symbol transition carries Parry probability \(\lambda^{-1}r_{\rm new}/r_{\rm old}\). Exactly,
\[
 \frac{p_t(s,q)}{J_{s,q}}=\lambda^{-t}
               \frac{r_{\operatorname{last}(q)}}{r_{\operatorname{last}(s)}}.
\]
Once \(t\ge v-2+\ell_*\), where a fixed primitive transition power and every later power are positive, all pairs of word endpoints are reachable (an endpoint-symbol bridge of length \(t-(v-2)\) followed by the prescribed terminal word). Then
\[
 \begin{split}
 C_t&=\lambda^{-t}
       \left(\sum_s\frac{\pi_s}{r_{\operatorname{last}(s)}}\right)
       \left(\sum_q r_{\operatorname{last}(q)}\right)\\
    &=\lambda^{v-2-t}
       \left(\sum_i\frac{\pi_i^{sym}}{r_i}\right)\left(\sum_i r_i\right)
       =C_*\lambda^{v-2-t}.
 \end{split}                                                   \tag{C2}
\]
Here the first word sum is exactly the stationary last-symbol marginal and the second is \(\mathbf1^T A^{v-2}r\). C_* is positive and independent of N,v,t and independent of the scaling of r.

For t≤v−1 the two prescribed endpoint words determine every appended symbol without a missing interior part; any admissible bridge is unique, so \(\overline{\mathscr E}(t)=d_{\rm high}\). For the bounded transitional range between v−1 and v−2+ell_*, each admissible path family has at most a fixed number of paths, still giving large E by (C1). Thus the criterion, if true asymptotically, requires
\[
 \boxed{t\ge v-2+4\log_\lambda N-O(1).}                         \tag{C3}
\]
This is a necessary clock for the **strong high-frame trace threshold**, independent of physical dynamics. It is not a necessary clock for every weaker operator-gap criterion; a high-dimensional positive Gram can have small operator norm but large trace. It does not prove that the strong criterion is achieved after this time.

## 2. Conditional extension of TRACE-1309 to polylogarithmic nuclear burn-in

Let \(L=L_{N,v}\) be the actual finite predecessor transfer in balanced degree k, stationary scalar L² norm, with \(v=\lceil C_v\log N\rceil\) chosen as required by the source. It is a contraction. Word-space dimension d_N≤N^D for some fixed D (depending on v coefficient and fixed alphabet, k). Let
\[
 \kappa_k=2k-\alpha D_k,\qquad R_N=C_kN^{\kappa_k}
\]
be the actual certified aperture rank exponent and bound in TRACE-1309. Degree k=2 gives \(\kappa_2<3-10^{-175}<3\). We use exactly these original \(\alpha,D_k\), not a new collision-dimension value.

### 2a. Relaxation of the written singular-rank proof

TRACE-1309 states its singular rank result on positive-power lower clocks \(N^\gamma/C\le m\le C N^M\), with \(s\sqrt m/\log N\to\infty\). Inspecting its proof reveals that the positive-power LOWER bound was only used to ensure many logarithmic blocks and that the central-window loss tends to zero after division by s. In detail:

1. On the right singular subspace of \(L^m\) with threshold fixed \(s_0\in(0,1)\), the globally integrated column Gram remains between \(s_0^2 I\) and I for every t≤m by contraction. The column-normalized exact Jensen loss sum is ≤1, independent of subspace dimension.
2. Take \(h_N=\lceil C_h\log N\rceil\), C_h chosen sufficiently large to cover the source's actual polynomial winding corridor and common frame. Partition the step indices into full blocks of length \(4h_N+4\). Whenever m/h_N→∞, at least one such full block has loss \(O(h_N/m)\). Cauchy–Schwarz bounds the sum of physical covariance residuals on a central subinterval of ≤h_N dates by
   \[
    C h_N/\sqrt m+C h_N e^{-bv}.
   \]
   No derivative of the long chronological word is taken.
3. The actual small-translation estimate in the source uses only the word length v, the fixed Markov collar and true future gauge, the unit total squared column norm and a logarithmic comparison length. At shifts of size ≤N^{-K_A}, it gives error \(O(N^{-A})\), with constants unchanged at smaller observation clocks. The stable/unstable holonomy tail uses the same fixed polynomial winding labels and h_N true unitary steps in the central block. These estimates do not require m to be a positive power. The representative error and tails are uniformly small by the same sufficiently large fixed memory coefficient and h_N.
4. After the common Gram normalization the source's approximate central-section transport/holonomy parameter is
   \[
    \eta_N=O\left(\frac{h_N/\sqrt m+h_Ne^{-bv}+N^{-A}}{s_0}\right).
   \]
   All remaining source steps (one common isometric lift, averaged one-leg marginal deficiency, genuine all-twist character corridor, positive Dirichlet aperture, Bessel on the original orthonormal sections) require only \(\eta_N=o(1)\) and the existing uniform physical inputs. None requires m polynomially large from below, nor any new regularity.
5. Thus at
   \[
      m_1=\lceil(\log N)^2\ell_N\rceil,\qquad
      \ell_N\longrightarrow\infty
   \]
   slowly (e.g. \(\ell_N=\log\log N\)), the proof gives the same
   \(\#\{j:\sigma_j(L^{m_1})\ge s_0\}\le R_N\) eventually. Here m1/h_N→∞ and \(\eta_N=O(\ell_N^{-1/2})+o(1)\). The original polynomial UPPER clock bound is respected. This restricted extension for m1 and fixed s0 suffices below; a broader variable-s extension need not be claimed.

This is conditional on the actual source proof and its inputs. To be completely rigorous in integration, audit the source line-by-line for any hidden positive-power lower-clock dependence, especially the normalized Frobenius column small-translation bound and fixed-constant choice of v. The displayed proof contains no such dependence.

### 2b. Schatten Hölder removes the repeated-block rank multiplier

Let \(A=L^{m_1}\). Since \(\|A\|\le1\) and at most R_N singular values exceed s0, the elementary finite Schatten Hölder inequality gives for every positive integer q
\[
 \|A^q\|_1\le \prod_{j=1}^q\|A\|_q
            =\sum_i\sigma_i(A)^q\le R_N+d_Ns_0^q.             \tag{S1}
\]
This is valid for nonnormal A and does not require common singular vectors of successive factors. Choose \(q=\lceil(D+2)\log N/|\log s_0|\rceil\). Then \(d_Ns_0^q\le N^{-2}\). For every \(m\ge m_0=q m_1\), the remainder power is a contraction, so
\[
 \boxed{\|L^m\|_1\le C R_N,\qquad
        \|L^m\|_{\rm HS}^2\le \|L^m\|\|L^m\|_1\le C R_N,
 \quad
 m_0=O((\log N)^3\ell_N).}                                   \tag{S2}
\]
The same estimates hold on the invariant high/complementary block, by restriction (in fact orthogonal reducing decomposition). One may obtain an operator-norm tail via the older product singular inequality at index \(qR_N+1\), but (S1) avoids that extraneous repeated-block rank multiplier in the nuclear norm.

This sharpens the existing physical nuclear estimate from positive-power lower scales to a polylogarithmic O(log³N loglog N) burn-in, with the SAME subcubic exponent and NO log factor in the trace norm. It is a consequence of relaxed clock use in the actual earlier proof plus a finite Schatten inequality, not a new physical spectral gap. No claim is made at logarithmic clocks shorter than this burn-in.

A conservative alternative requiring no relaxation of the stated TRACE-1309 theorem at all: apply its original statement to any fixed positive-power clock \(m_1=\lfloor N^\gamma\rfloor\) and fixed s0, then apply (S1) with q≈log N; obtains (S2) at \(m_0=O(N^\gamma\log N)\). Or use threshold \(N^{-\beta}\), \(0<\beta<\gamma/2\), and fixed q sufficiently large, giving \(m_0=O(N^\gamma)\). Hence the further quantitative consequences in §3 can be used with a provable o(N) burn-in even if the polylog extension is not yet accepted.

## 3. Quantitative bridge/frame/trace converse with the reduced rank coefficient

Restrict L to the high isotypic sector in degree two and write it L_H. Let
\[
 h_s(t)=\lambda_{\min}(H_{s,t}|_{\rm high}),\qquad
 \bar h(t)=\sum_s\pi_s h_s(t).
\]
The bridge gap matrix \(H_{s,t}=I-\sum_q p_t(s,q)B_{s,q}(t)^*B_{s,q}(t)\) is positive contraction. Let scalar Doeblin preparation length J=v+O(1) give backward minorization c_D>0 uniform N. The abstract positive bridge theorem gives
\[
 \|L_H^{a}\|^2\le1-\delta,\qquad
 a=t+J,\quad \delta=c_D\bar h(t).
\]
All powers contract; hence \(\|L_H^u\|^2\le(1-\delta)^{\lfloor u/a\rfloor}\).

Once scalar word mixing is relatively accurate, \(|p_m(s,q)/\pi_q-1|\le\eta<1\). With \(K_{q,s}=p_m(s,q)B_{s,q}\), the exact weighted predecessor transfer HS identity and exact frame sum are
\[
 \|L_H^m\|_{\rm HS}^2=\sum_{s,q}\frac{\pi_s}{\pi_q}
              \operatorname{Tr}_{\rm high}(K_{q,s}^*K_{q,s}),\qquad
 \overline{\mathscr E}(m)=\sum_{s,q}\frac{\pi_s}{p_m(s,q)}
              \operatorname{Tr}_{\rm high}(K_{q,s}^*K_{q,s}).
\]
These follow by weighted orthonormal word coordinates and path probability identity. Positivity gives
\((1-\eta)\overline{\mathscr E}(m)\le\|L_H^m\|_{\rm HS}^2\le(1+\eta)\overline{\mathscr E}(m)\).
At m≥m0 in (S2), scalar mixing error is already tiny (e.g. η≤1/2) for the primitive chain. With \(j=\lfloor(m-m_0)/a\rfloor\), Schatten ideal inequalities and (S2) yield
\[
 \boxed{
 \overline{\mathscr E}(m)\le C R_N(1-\delta)^j,\qquad
 |\operatorname{Tr}L_H^m|\le C R_N(1-\delta)^{j/2}.
 }                                                            \tag{Q}
\]
Indeed factor off \(L_H^{m_0}\), bound HS² of product by HS² of that factor times squared operator norm of the remaining power, and bound nuclear trace by nuclear norm times operator norm. This handles the complete high nonnormal transfer without diagonality, eigenbasis conditioning or a false orthogonality assumption on its spectral vectors.

Quantitative converse: if \(j\ge1\) and \(\overline{\mathscr E}(m)\ge b_0>0\), (Q) and \(1-\delta\le e^{-\delta}\) force
\[
 \boxed{\bar h(t)\le
       \frac{\log(C R_N/b_0)}{c_D\,\lfloor(m-m_0)/(t+J)\rfloor}.}       \tag{Q1}
\]
If instead \(|\operatorname{Tr}L_H^m|\ge b_0>0\), the same bound holds with extra factor two. No trace sign assumption is necessary. For m~N, m0=o(N) and t+J=o(N), this is \(O((t+J)\log N/N)\) with leading coefficient \(\kappa_2/c_D\) for frame, \(2\kappa_2/c_D\) for trace (for fixed b0 and uniform constants, or their precise logarithm in Q1). It improves the explicit exponent constant relative to the much larger ambient polynomial word-space dimension; it does not remove the logarithm in the sufficient clock scale.

Conversely, an averaged high bridge gap bounded below by a fixed positive number at some t gives arbitrarily small polynomial high-frame excess after \(m_0+O((t+J)\log N)\) clocks. In fact (Q) gives the quantitative form for any positive \(\delta\), including decaying sequences. Thus a singular/bridge gap gives the strong trace criterion after controlled logarithmic repetitions, with the polylogarithmic burn-in (S2). The converse direction from small high-frame trace to positive bridge gap is immediate from the earlier character criterion \(\bar h(t)\ge(1-\overline{\mathscr E}(t))_+\); alternatively relative mixing gives \(\|L_H^t\|^2\le\|L_H^t\|_{\rm HS}^2\le(1+\eta)\overline{\mathscr E}(t)\) and the TRACE-1554 §5 operator-to-uniform-bridge converse with logarithmic additional length.

There is also a direct half-time readout. For m large enough for relative scalar mixing at \(u=\lfloor m/2\rfloor\),
\[
 |\operatorname{Tr} L_H^m|
  =|\operatorname{Tr}(L_H^u L_H^{m-u})|
 \le\|L_H^u\|_{\rm HS}\|L_H^{m-u}\|_{\rm HS}
 \le\|L_H^u\|_{\rm HS}^2
 \le(1+\eta)\overline{\mathscr E}(u).
\]
Thus \(\overline{\mathscr E}(\lfloor m/2\rfloor)=o(1)\) suffices for high trace o(1), without first achieving a short-clock <1 threshold. Conversely nonzero high trace implies a nonzero high-frame excess at half clock.

At a genuine native positive Heisenberg band, provided the separately proved adjoint-isotypic bridge gap of TRACE-1554 holds for the same actual representative family, the full trivial contribution is 2+o(1), adjoint contribution o(1), and the finite relative high trace reads the true compatible Bloch fourth moment minus two up to o(1) by the earlier exact finite-word periodic trace and boundary approximation. Under those explicit conditions the half-clock implication and (Q1) are actual native compatible-moment diagnostics. They do not give a lower bound for \(\bar h\) at any useful native clock, do not assert frame excess converges, and do not read out an individual zero-twist return.

## 4. Why rank plus repeated powers still cannot prove the desired native high gap

Use the odd-dimensional parity-Weyl rare-gate foil of the previous draft, but now inspect its powers. Let P_W be the degree-two Weyl twirl projector onto total-zero Weyl labels, rank N². Let \(A_0=\rho_2(J_{\rm par})P_W\) where \(J_{\rm par}\) is parity. It normalizes the Weyl family and maps the total-zero subspace to itself. Thus \(A_0\) is unitary on this subspace and zero on its complement. On the high part its rank is \(N^2-2\) and it is an actual unitary there. Every positive power of A_0 has the same rank.

Take rare-gate mixture with weights \(1-2\varepsilon,\varepsilon,\varepsilon\), \(\varepsilon=e^{-N}\), and gates \(J_{\rm par}T_a,J_{\rm par}G T_a,J_{\rm par}F T_a\), uniform internally, where G diagonal powers dense in determinant-one torus and F scalar-calibrated Fourier. Its degree-two average A is a contraction and
\[
 \|A-A_0\|\le4\varepsilon,\qquad
 \|A^m-A_0^m\|\le4m\varepsilon
\]
by unitary convexity and exact product telescope. This ensemble still has exact one-design, full projective generated group and one-color fourth incompressibility as proved in the earlier foil. On every polynomial clock it simultaneously has:
- \(N^2-2\) high singular values at least \(1-4m\varepsilon\);
- rank-\((N^2-2)\) high power approximation with any fixed inverse-polynomial accuracy;
- high nuclear norm \(O(N^2)\), stronger than the subcubic \(R_N=N^{\kappa_2}\) rank/trace cap;
- high Gram gap at most \(8m\varepsilon\) on the extra Weyl-invariant subspace, and high frame excess at least \((N^2-2)(1-4m\varepsilon)^2\).

For complete finite transfer interpretation take a one-state scalar chain with parallel unitary edge choices given these independent draws. Its scalar stationary weight is one, mixing/minorization exact, same-endpoint word average after m steps is A^m, and \(H_{s,m}=I-(A^m)^*A^m\). Thus every abstract finite bridge inequality and low-rank-power control can coexist with large high survival. This example does not have the literal native winding panels or the actual Parry geometry; its role is solely to defeat inferences from the listed norm/count/one-design/group-generation conditions alone. Repeated powers do not defeat the rare gates until exponential time.

A separate purely abstract nonnormal warning: the unilateral nilpotent shift on R=⌊N²⌋ coordinates has \(\operatorname{Tr} L^m=0\) for every m>0 and exact rank bound R, but \(\|L^m\|=1\) for m<R, with R−m unit singular values and large HS energy. Any such finite contraction is the average of two unitaries via its singular value decomposition and diagonal factors \(D\pm i\sqrt{I-D^2}\), so it can be modeled as a one-state parallel-unitary-edge transfer. This is NOT a balanced-degree-two native example. It proves only that scalar traces (even exactly zero), rank bounds and finite contraction alone cannot conversely guarantee small frame excess or a singular gap. The stronger parity foil above remains within the collective degree-two representation.

## 5. Audit and replay scope

- Exact character (C1) check by completing square and counting J equal-index pairs; scalar endpoint sum (C2) is exact once primitive reachability holds. Explicitly handle shorter unique-bridge clocks and bounded transitional range.
- For (S2) independently follow every TRACE-1309 proof step at m1=log²N ell_N with ell_N→∞. Confirm the only vanishing comparison parameter needed is \(h_N/(s_0\sqrt{m_1})\to0\), with real packet and aperture inputs unchanged, fixed memory length and dimension constants. If any hidden positive-power lower bound is found, use the conservative positive-power variant rather than claim polylog improvement.
- Independently verify finite Schatten Hölder in trace norm and no commutation/singular-basis assumption; check HS²≤operator norm times trace norm for contractions. Repeated block count q must pay actual polynomial word-space dimension. No rank multiplier in (S1).
- Verify comparison factors 1±η for frame vs weighted HS from p_m(s,q)/π_q; positive contraction and minorization of the high block are exactly earlier finite inequalities, not a new native estimate.
- Verify Q,Q1 constants and floors, separate frame from trace (factor two). Half-time HS argument does not assume normality.
- Verify parity foil repeated powers by actual norm telescope and singular-value perturbation; distinguish finite abstract mixture from literal native panels. Do not misuse a rank upper bound as a bound excluding unit singular values.
- No new executable checks or Lean compilation claimed for this preservation note. Previously independently checked exact Parry endpoint telescoping and parity-Weyl label identities are recorded in the earlier draft/audit. Finite Schatten/trace/bridge inequalities can be independently formalized without claiming any new geometric holonomy proof.

The genuine native high relative two-color moment remains open. This note gives a necessary clock barrier, a shorter conditional nuclear burn-in, quantitative frame/gap/trace implications, and a precise reason the rank theorem does not itself close BGS.
