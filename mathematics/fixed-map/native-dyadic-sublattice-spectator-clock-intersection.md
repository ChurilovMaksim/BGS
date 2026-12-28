# Fixed dyadic winding sublattices, spectator-uniform phase gap and stronger independent-clock intersection pairing

**Registry:** BGS-TRACE-1809. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Literal fixed physical coupling; conditional on the specified independent subset clocks, never on an arbitrary common near-charge cluster.** We extend the actual even-winding one-copy result to fixed dyadic winding sublattices and then use its phase-uniform form with arbitrary spectator unitaries. This sharpens the opposite-sign pair conclusion in the actual clock-intersection theorem TRACE1298: the new estimate needs only the already supplied subset-clock residuals and primitive collective holonomy defects, not a common tight frame or additional independent clock on the intersection.

## 1. General fixed dyadic torsion cycles

Use the notation of the audited native-even-winding-commutator-anchor-gap.md (historical reviewed SHA e1e17f802e438a5ad5a1df7d374962534578c9dec6cb23d19604dafb4e8dd321), actual \(Q=\operatorname{Ad} U_0\), \(R_l=\operatorname{Ad}W_l(0)\), \(L= B^{-T}\), \(\tau=10^{-80}\). Fix \(M=2^s\), integer \(s\ge1\), independent of N, satisfying \(M\tau\le10^{-8}\) (this explicit margin includes every fixed small s needed for finite tensor intersections). There is \(c_M>0\) such that, for every traceless one-copy matrix A, all sufficiently large N and every unit phase z,
\[
 \boxed{\quad\|(Q-z)A\|+\sum_{i=1}^2\|(R_{M e_i}-I)A\|
                     \ge {c_M\over\log N}\|A\| .\quad}     \tag{1}
\]
As in the even-winding proof, the uniform-in-phase lower bound is logarithmically sharp: the TRACE1551 upper construction at \(z=1\) applies to the library enlarged by its fixed anchors, and the two retained winding defects sum to at most twice its maximum. There is no uniformity in M.

Normalize A to HS norm one and write d for the left side in (1). In physical chord coordinates \(u_h=h(x)-h(y)\), \(u=x-y\), the annihilator of \(M\mathbb Z^2\) is
\[
 S_M=(M^{-1}\mathbb Z/\mathbb Z)^2.
\]
It is now a **permuted** set under L because L is integral unimodular, not a pointwise fixed set. Its distinct members have torus sup separation at least \(1/M\). Choose \(\delta=\min\{1/1000,1/(100M)\}\). In particular \(\delta\ge10^6\tau\) by the stated margin, and \(7\delta+585\tau<1/(4M)\).

Fixed-word multiplicativity/inverse of the true \(R_{M e_i}\) gives all fixed \(M l\) defects bounded by \(C_{M,l}(d+N^{-\gamma})\). Apply the height-one positive product Fejér on \(M u_h\); choosing its finite degree once (depending on M and δ) makes the deficit uniformly positive off the union of δ/4 balls about \(S_M\). The squared unitary real-deficit identity and actual fixed holonomy anti-Wick comparison bound the positive Husimi mass there by \(C_M(d^2+N^{-\gamma})\). Since \(\|u_h-u\|\le200\tau<\delta/4\), the ordinary chord mass outside the union of δ/2 balls has the same bound. The exact one-copy common-translation Husimi ambiguity convolution of TRACE1296, with centered squared physical ambiguity \(O(N^{-1})\), then gives, for the orthogonal true ordinary Weyl hard masks \(P_c\) of radius δ around \(c\in S_M\),
\[
 P=\sum_{c\in S_M}P_c,\qquad
                  \|(I-P)A\|\le C_M(d+N^{-\gamma_1}).       \tag{2}
\]
This is the identical positivity-to-norm argument of the even-winding proof and does not project onto a hypothetical nonlinear chord quantum operator.

In the actual one-copy collective Taylor cut \(Q_c^{\rm cut}\) (the superscript indicates the cut, not the torsion center), the one-step ordinary Weyl support is bare cat plus physical innovation \(585\tau\), with true operator remainder \(\epsilon=2^{-\lceil64\tau N\rceil}\). Thus the entire cut image of \(P_c\) is in the enlarged ball of radius \(7\delta+585\tau\) around \(Lc\). These enlarged balls are mutually disjoint, including their torus seam representatives, by the separation margin. Put \(A_c=P_cA\), all traceless as before. Since L permutes \(S_M\),
\[
 Q_c^{\rm cut}P A-zPA=\sum_{c\in S_M}
                                (Q_c^{\rm cut}A_c-zA_{Lc}).
\]
The complete summand supports in the enlarged destination balls are orthogonal; this is stronger than merely no cross-block outputs within the small masks. As in (2), its norm is bounded by \(d+2\|(I-P)A\|+\epsilon\). Restoring true Q on each summand proves
\[
            \|QA_c-zA_{Lc}\|\le C_M(d+N^{-\gamma_1}).       \tag{3}
\]
This is a genuine free-time relation between pieces, not a projected recurrence. In particular for every signed integer \(j\), true unitary telescope along the permutation orbit gives
\[
            \|Q^jA_c-z^j A_{L^jc}\|
                      \le C_M |j|(d+N^{-\gamma_1}) .        \tag{4}
\]

The same actual translated cutoff-square comparison TRACE1317/1613 and TRACE1703 applies at the moving centers \(L^jc\): take the fixed cutoff zero near δ with a margin larger than \(200\tau\), and one outside \(r_4=1/20\). Its transported squared observable approximates \(b(L^j(u_h-c))^2\) in AW operator norm for \(|j|\le J_0=\lceil C_0\log\log(3N)\rceil\), after reducing a fixed exponent. Translating the cutoff adds Fourier phases only; no fractional quantum Weyl conjugation is used. Because \(A_{L^j c}\) lies in its true hard mask, (4) and the true cutoff annihilation bound give the cutoff norm on \(Q^jA_c\) at most \(C_M(N^{-\gamma_2}+|j|(d+N^{-\gamma_1}))\). Apply the same positive first-exit inequality on \(u_h-c\):
\[
 |e(l\cdot v)-1|^2\le C_l\left(\lambda^{-2J_0}
       +\sum_{|j|\le J_0}\lambda^{-2|j|} b(L^j v)^2\right).
\]
Its geometric proof uses exact small lifts within the fixed r4 ball and the two-sided hyperbolic endpoints; summing squared residuals in (4) costs only \(\sum_j j^2\lambda^{-2|j|}<\infty\). The native scalar holonomy comparison and exact phased real-deficit identity therefore give for both actual fixed nonzero-mean anchors \(l_1=(7,0),l_2=(0,1)\)
\[
 \|(R_l-e(l\cdot c))A_c\|
       \le C_M(d+o((\log N)^{-2}))=:\varepsilon_N .         \tag{5}
\]
Here \(C_0\) is chosen sufficiently large; all labels and torsion cycles are fixed before N goes to infinity. Thus (3) also has right side at most \(C_M\varepsilon_N\).

## 2. Cyclic modulus removal with a discrete Fourier transform

If d is not already bounded below, (2) ensures some \(c\) with \(a_c=\|A_c\|\ge 1/(2M)\). If \(c=0\) then \(Lc=c\) and (3),(5) give the ordinary phase-uniform joint gap with both nonzero-mean anchors; apply TRACE1551 directly to traceless \(A_0\).

For a nonzero c, let \(c_0,\ldots,c_{t-1}\) be its exact L cycle with \(c_{j+1}=Lc_j\) modulo t, \(t\le M^2\) fixed. Write
\[
 B_j=|A_{c_j}|,\quad B'_j=|A_{c_j}^*|,\qquad
 G_j=(I-P_{\rm sc})B_j,\quad G'_j=(I-P_{\rm sc})B'_j .
\]
The elementary selfadjoint-dilation HS modulus inequality used in the even-winding theorem implies
\[
 \|QG_j-G_{j+1}\|+\|QG'_j-G'_{j+1}\|
       \le C_M\varepsilon_N,\qquad
 \|(R_l-I)G_j\|+\|(R_l-I)G'_j\|\le C_M\varepsilon_N .
\]
Indeed absolute values remove the free phase z and the winding phase in (3),(5), and the scalar projection commutes with the true unitary conjugations. Importantly, Q sends moduli to the next cycle piece, not necessarily back to the same modulus.

For each t-th root of unity \(\omega\), take the normalized finite DFT \(Y_\omega=t^{-1/2}\sum_{j=0}^{t-1}\omega^{-j}G_j\). Then
\[
 (Q-\omega)Y_\omega=t^{-1/2}\sum_j\omega^{-j}(QG_j-G_{j+1}).
\]
The anchor residuals have the same transform without the index shift. Each \(Y_\omega\) is traceless. Apply the phase-uniform one-copy anchor gap TRACE1551 at its own phase \(\omega\), square by Cauchy--Schwarz, and sum over \(\omega\); cyclic Parseval gives
\[
 \sum_j\|G_j\|^2\le
 C\log^2N\sum_j\left(\|QG_j-G_{j+1}\|^2+
                        \sum_l\|(R_l-I)G_j\|^2\right)
 \le C_M\log^2N\,\varepsilon_N^2 .
\]
Repeat for the primed family. Hence for each c in this cycle both positive moduli have traceless norm at most \(C_M \log N\,\varepsilon_N\). They both have norm \(a_c\). Positivity of their scalar coefficients and the same trace-ideal Hölder estimate yield
\[
 \left\|A_c^*A_c-\frac{a_c^2}N I\right\|_1+
 \left\|A_c A_c^*-\frac{a_c^2}N I\right\|_1
             \le C_M a_c\log N\,\varepsilon_N.
\]

Because \(M\) is dyadic, 7 is invertible modulo \(M\). Thus for every nonzero \(c\in S_M\) one of \(l_1,l_2\) gives \(\alpha=e(l\cdot c)\ne1\), with \(|1-\alpha|\ge2\sin(\pi/M)>0\). Both actual normalized trace means \(|m_l|>0\) are established at literal \(\tau\) in TRACE1296. Use the same exact trace identity
\[
 \operatorname{Tr}(W_l A_c A_c^*)-\alpha\operatorname{Tr}(W_l A_c^*A_c)
  =\operatorname{Tr}((W_l A_c-\alpha A_cW_l)A_c^*).
\]
The right side is at most \(C_M a_c\varepsilon_N\) by (5); replacing both positive factors on the left by their scalar mass costs at most \(C_M a_c\log N\,\varepsilon_N\). The surviving scalar difference has modulus \(a_c^2|1-\alpha|\,|\operatorname{tr}_N W_l|\ge c_M a_c^2\) eventually. Since the selected \(a_c\ge1/(2M)\), we conclude \(d\ge c'_M/\log N\). This proves (1) on every cycle. There is no need to identify the scalar moduli of distinct cycle pieces or assume their norms exactly equal.

## 3. Spectator clock uniformity

Let \(\mathcal E\) be an arbitrary finite spectator Hilbert space, with any unitary V (dimension and spectrum may depend on N). For \(Y\in\mathcal K_N^0\otimes\mathcal E\) the same phase-uniform estimate holds for \((Q\otimes V,R_{M e_1}\otimes I,R_{M e_2}\otimes I)\). Precisely, diagonalize V with orthonormal eigenbasis and phases \(\nu_j\), write \(Y=\sum_j A_j\otimes f_j\), and apply (1) squared to each A_j at phase \(z\bar\nu_j\). Summing j yields
\[
 {c_M^2\over 3\log^2N}\|Y\|^2
 \le\|(Q\otimes V-z)Y\|^2+
        \sum_i\|(R_{M e_i}\otimes I-I)Y\|^2 .               \tag{6}
\]
The factor 3 is squared Cauchy--Schwarz on the three terms. The invariant one-copy scalar projection commutes with all these actions, so for arbitrary Y the same bound applies to its traceless first-factor projection with residuals bounded by the original ones. No common one-design or density estimate on spectator or physical leg is needed.

## 4. Independent subset-clock intersection pairing with improved rate

Use the true balanced tensor degree \(r\), vectorized physical space of r outgoing U factors and r conjugate incoming U factors. For a subset \(J\) of endpoints, let \(Q_J\) be the actual unitary clock on precisely J, and \(R_v^J\) its corresponding holonomy product on precisely J. Write \(R_v=R_v^{\rm all}\). Fix a nonempty finite list \(J_1,\ldots,J_s\) and unit phases \(z_1,\ldots,z_s\). Let \(A=J_1\cap\cdots\cap J_s\) be exactly one opposite-sign pair (one outgoing and one incoming). Let \(M=2^s\) with the fixed margin above. For any unit vector X set
\[
 b_N=\sum_{i=1}^2\|(R_{e_i}-I)X\|
                 +\sum_{j=1}^s\|(Q_{J_j}-z_j)X\|
                 +N^{-\beta}
\]
for a sufficiently small fixed \(\beta>0\) from the native fixed-word multiplicativity comparisons. Then
\[
 \boxed{\quad
   \|(I-P_{{\rm sc},A})X\|\le C_{r,J_1,\ldots,J_s}
                                     \log N\, b_N. \quad}  \tag{7}
\]
Here \(P_{{\rm sc},A}\) is the normalized identity-line projection in the selected adjoint pair, tensored with identity on all other factors. No independent quasimode condition on \(Q_A\) is assumed.

For clarity recall the exact extraction already proved in TRACE1298 (native-clock-intersection-extraction). If a unitary \(V\) has norm defect \(\epsilon_V=\|(V-I)X\|\) on \(X\), conjugating by \(Q_{J_j}\) gives defect at most \(\epsilon_V+2\|(Q_{J_j}-z_j)X\|\). Multiplying by the inverse of the original unitary adds at most \(\epsilon_V\). The resulting product of collective or partial holonomies cancels exactly outside the intersection of the current subset with \(J_j\). Exact covariance on the intersection changes the winding vector \(v\) to \(Bv\). True fixed-winding subcritical multiplication and inverse comparisons (TRACE1297; source native_holonomy_subcritical_multiplicativity_and_critical_curvature, theorem native-subcritical-multiplicativity) replace the product by winding \((B-I)v\) with inverse-power error, in the same fixed scalar calibration as that actual subset theorem. Since \((B-I)/2\) is integral unimodular, from the two primitive windings induction through the s subsets gives on their intersection
\[
                    \|(R_{M e_i}^A-I)X\|\le C b_N .
\]
All fixed words have bounded length as N varies. This is precisely TRACE1298's established extraction, not an independent-legs Markov assumption or an extraction of \(Q_A\) from arbitrary charge clustering.

View the selected opposite-sign pair A as \(\mathcal K_N\) and the remaining endpoints as spectator \(\mathcal E\). Choose *any* given \(J_j\) (it contains A by definition). Then \(Q_{J_j}=Q\otimes V_j\) with true unitary spectator \(V_j\) acting on the other endpoints of that subset, and its original approximate phase residual is at most \(b_N\). The independently extracted two holonomies on the intersection act as \(R_{Me_i}\otimes I\). Apply (6) to the projection of X onto the traceless first factor; its norm is exactly the left side of (7). This proves the claimed improvement. The argument does not require that \(Q_A\) alone fixes or approximately fixes X, nor any tight-frame defect term. Compared with the prior opposite-sign intersection estimate TRACE1298 with \(O((\log N)^2 b+(\log N)d+(\log N)^{-P})\), the new fixed-list bound is directly \(O(\log N\,b_N)\).

In degree two a useful special case is one prescribed matched opposite-sign pair A with clock residual \(r_A\), and the true common clock \(Q_{\rm all}\) with residual \(r_{\rm all}\) at their respective unit phases. The complementary opposite-sign pair C has \(Q_C=Q_{\rm all}Q_A^*\), hence approximate phase residual at most \(r_{\rm all}+r_A\). Apply (7) with s=1 separately to A and C, using the same two primitive collective defects. The projections \(P_{{\rm sc},A}\) and \(P_{{\rm sc},C}\) commute, with joint scalar line the chosen genuine place-permutation vector (identity in the ordered pairing, swap in the crossed pairing). Their outside squared norms sum to an upper bound for the outside-intersection squared norm. Thus if X is orthogonal to the full permutation invariant space, on at least one such matched pair its individual clock mismatch, collective primitive defects or common clock residual must have total size at least \(c/\log N\), for all large N. This is a true quantitative conditional obstruction on near-charge candidates whose single chosen opposite-sign pair phase is additionally narrow. It makes no claim that common total phase localization supplies such a matched subset clock.

The same coordinate-phase spectator argument applies across any fixed balanced degree under the stated supplied-clock and dyadic-margin hypotheses. It is not a proof of the outstanding arbitrary common near-charge cluster gap, broad two-copy monitored half-loss or fixed pinned BGS law.
