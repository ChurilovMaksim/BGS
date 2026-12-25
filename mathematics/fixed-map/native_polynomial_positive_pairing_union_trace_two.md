# Gram-free positive pairing-union monitor at a polynomially supercritical radius

**Registry:** BGS-TRACE-1280.

**Theorem.** Fix any \(0<a<1\). For some fixed \(\delta_0>0\), all actual native hard pairing apertures \(A=P_{N,r}\otimes P_{N,r}\) and \(B=\mathcal S_R A\mathcal S_R\) with \(0\le r\le N^{1/2+\delta_0}\) admit the following exact positive union monitor:
\[
     H=A+(I-A)B(I-A)=I-(I-A)(I-B)(I-A),\qquad
     \widetilde H=P_\pi+(I-P_\pi)H(I-P_\pi).
\]
Here \(P_\pi\) is the exact orthogonal projection onto the two known normalized identity/swap permutation invariants (not a spectral projection inferred from the unknown full statistic). Both H and \(\widetilde H\) are positive contractions. The first is the natural positive sequential OR of the two hard apertures, retaining A exactly and B on its genuinely new component after removing A; the second also fixes the known two invariant directions exactly. In general neither is the exact hard orthogonal projection onto the union span. Then the genuine selected soft-monitored map \(D=\widetilde H Q_N\) has precisely two algebraic eigenvalues in \(|z|\ge1-N^{-a}\), namely its two invariant eigenvalues at 1. In every fixed Heisenberg band \(m\asymp N\),
\[
                      \operatorname{Tr} D^m
                                    =2+O(N^4e^{-cN^{1-a}}).
\]
The radius is genuinely polynomially larger than \(\sqrt N\), beyond the true exponential conditioning obstruction of the hard synthesis Gram. This does not evaluate the hard orthogonal-union monitor at these larger radii (for that monitor the theorem through \(c_a\sqrt{N\log N}\) is separate), nor the full unmarked or wide Green native BGS statistic.

The proof bypasses nonorthogonal synthesis using an ordinary contraction F and a positive mass defect for near-unit invariant Schur subspaces. It uses the true free-cross escape in native_full_critical_coherent_pairing_union_trace_two §§1–3 and the radius-dependence tracking of §6.2 before any Gram factor. We first record explicitly why that free-cross input extends to some positive polynomial power.

## 1. Polynomial-scale free-cross estimate without Gram

Let \(s=\lfloor\sqrt N\rfloor\), \(W=\max(1,r/s)\le C N^{\delta_0}\). In the preceding critical free-cross proof, the hybrid tangent comparison (10) costs \(O(s^{-1})\) times the scaled Sobolev seminorm, valid for every compact profile meeting its central support guard. This includes precisely the refined sine error \(C|w|(|u|+|w|)^2/N^2\) controlled by the scaled \(w/s\) norm. The bounds of §6.2 for the cross input, with smoothly convolved hard boundary of scaled width \(d_N=N^{-d}\), are:
* The exact step enlargement is \(O(sW)\); the outer half-frequency rounding on the retained aperture costs \(O(W/s)\). The pre-hard exact relative Fourier band and total w band have radii \(O(sW)\). The hard-boundary approximation error has ordinary norm \(O(W^{3/2}(d_N+s^{-1})^{1/2})\), by exact per-w boundary Hilbert–Schmidt estimate.
* All fixed hybrid seminorms of the compact interpolation \(f\) are bounded by \(C_D W^{C_D}d_N^{-D_D}\) for fixed exponents. This follows by the exact interpolation Parseval, the \(O(W)\) scaled relative and total Fourier frequencies, compact relative support \(O(W)\), normalized smoothing derivatives \(O_k(d_N^{-k})\), and polynomial weights.
* After \(j\) signed cotangent steps the needed seminorms gain only \(e^{C_D |j|}\) times a new fixed power of W and \(d_N^{-1}\); the support radius is \(O(W e^{C |j|})\). This is the chain rule with scaled total derivatives and no derivative loss at each step.
* The free endpoint continuum strip estimates with relative position or Fourier output radius \(O(W)\) gain only \(W^{1/2}\) in the decay factor \(\rho^{-|j|/2}\), and initial \(L^2_\theta H^1\) norm is \(O(W^{C}d_N^{-1})\). The exact sampled position-cell estimate and the swapped output Poisson comparison (16) cost only fixed powers of W times \(s^{-1}\) and the needed seminorms. In the latter the actual half-chirp shift in sampled dual frequency is \(O(W)\), all nonzero aliases remain at distance \(\ge c s|k|\) as long as \(W=o(s)\), and the number of samples at most \(O(s^2W^2)\) adds at most one W factor after the exact prefactor \(s/N\). There is no uncontrolled total summation factor.

These are the actual estimates in the previous proof, before the Gram projection factor. Choose \(j_N=\lfloor c_0\log N\rfloor\) with sufficiently small fixed \(c_0>0\) that each fixed seminorm exponential cost is less than \(N^{1/8}\), and that \(s e^{C j_N}\ll N\) with strict power margin. Then choose a fixed \(d>0\) sufficiently small that each needed derivative cost \(N^{D_D d}\) is less than \(N^{1/8}\) and \(d<c_0\log\rho/8\). At \(W=1\) the earlier proof then has strictly negative power margins in every actual error and continuum free-decay term. Finally take \(\delta_0>0\) smaller than \(1/6\), so small that every new fixed W power preserves those strict negative exponent margins, including \(W^{3/2} N^{-d/2}\), \(W^{C}\rho^{-j_N/2}N^d\), central support \(sW e^{Cj_N}\), and \(W=o(s)\). This choice is simultaneous since there are finitely many fixed exponents, all chosen before \(\delta_0\). The true step telescope gains only a logarithm. Therefore there are fixed \(\eta>0,c_0>0\) such that uniformly over these polynomial radii, the actual cross blocks
\[
                 X=AB, BA,\ A Q_N^\pm B,\ B Q_N^\pm A
\]
satisfy the genuine inverse-power free endpoint estimate
\[
    \boxed{ \|A Q_N^{\pm j_N}X\|
                       +\|B Q_N^{\pm j_N}X\|\le C N^{-\eta}. }         \tag{1}
\]
The actual dynamic enlargement is still valid since \(r=O(N^{1/2+\delta_0})=o(N)\), with unchanged wrapped-path absolute sine control. The right-swap commutation gives both cross orientations. No uniformly invertible hard union Gram is used or inferred. This is exactly the free-cross estimate for bounded-radius endpoint pairing masks, not a claim for arbitrary states of their span.

## 2. True positive OR and its invariant correction

Since A,B are orthogonal projections, \(H=A+(I-A)B(I-A)\) is positive, and \(I-H=(I-A)(I-B)(I-A)\ge0\); thus \(0\le H\le I\). Let \(P_\pi\) be the exact two-dimensional orthogonal permutation-invariant projector, Q fixes it and its complement. Then \(\widetilde H\) is an exact positive contraction, equals the identity on \({\rm ran}\,P_\pi\), and is block diagonal with respect to that orthogonal decomposition. Therefore \(D=\widetilde H Q\) contracts, and both invariant directions are exactly fixed.

The invariant correction is an inverse-power ordinary perturbation here:
\[
                  \|\widetilde H-H\|\le C(1+r)/N.                  \tag{2}
\]
In fact \(H I_{\rm norm}=I_{\rm norm}\) for the normalized scalar tensor in A. For the normalized Swap S in B, \((I-B)S=0\), so
\[
   \|(I-H)S\|
      =\|(I-A)(I-B)(I-A)S\|
      \le\|AS\|\le C(1+r)/N.
\]
The last formula follows from its exact normalized Weyl expansion \(N^{-1}\sum_u W_u\otimes W_u^*\): all w=0 and the retained u set has cardinality \(O((1+r)^2)\). The two normalized invariants have inner product \(1/N\), so their two-vector orthogonalization is uniformly conditioned and \(\|(I-H)P_\pi\|\le C(1+r)/N\). Expand \(\widetilde H-H\) in the block projection \(P_\pi\) to obtain (2) by this and its adjoint norm. No assumption about other eigenvalues is needed.

On the orthogonal external direct sum of the two hard ranges define ordinary maps to the physical space
\[
   F(x,y)=x+(I-A)y,\qquad {\cal E}(x,y)=x+y .
\]
Then \(F F^*=H\) and \(F^*\xi=(A\xi,B(I-A)\xi)\). In particular \(\|F\|\le1\) (also seen from orthogonality of its two output terms), while \(\|{\cal E}\|\le\sqrt2\). Unlike the hard orthogonal union identity, no inverse Gram is involved. Put
\[
   Z=F^*QF,\quad
   Z_0={\cal E}^*Q{\cal E},\quad
   D_0=\operatorname{diag}(AQA|_A,BQB|_B),\quad C=Z_0-D_0 .
\]
Here C consists exactly of the two dynamic off-diagonal cross restrictions, and \({\cal E}-F=(0,AB|_B)\).

## 3. Actual physical near-unit subspace: free leakage, soft residence and cross smallness

Let \(E\) be the orthogonal projection onto the generalized invariant spectral subspace of \(D=\widetilde H Q\) for \(|z|\ge1-\varepsilon\), \(\varepsilon=N^{-a}\); denote \(M={\rm rank}\,E\). Since the range is invariant under D, Schur triangularization gives \(\|D E\|_{\rm HS}^2\ge(1-\varepsilon)^2 M\). From genuine positivity of \(\widetilde H\) and unitarity of Q,
\[
       \|(Q-D)E\|_{\rm HS}^2
       =\|(I-\widetilde H) Q E\|_{\rm HS}^2
       \le {\rm Tr}\,E Q^*(I-\widetilde H^2)Q E
       \le 2\varepsilon M .                                  \tag{3}
\]
Thus the free \(Q\) forward leakage \(\|(I-E)QE\|_{\rm HS}\le\sqrt{2\varepsilon M}\), since DE is in E. Exactly the same bound holds for inverse Q by the identity \(M-\|EQE\|_{\rm HS}^2\) of both squared leakages. The exact signed free telescope yields \(\|Q^j E Q^{-j}-E\|_{\rm HS}\le2|j|\sqrt{\varepsilon M}\) as in the earlier Schur argument, and its trace norm is at most \(C |j|\sqrt\varepsilon M\) since its rank is at most \(2M\).

Also \(I-\widetilde H\le I-\widetilde H^2\) gives \({\rm Tr}(Q E Q^*(I-\widetilde H))\le2\varepsilon M\) by the same Schur lower bound. The just-proved trace norm projection shift bound for j=1, and (2), imply
\[
         {\rm Tr}(E(I-H))\le C(\sqrt\varepsilon+(1+r)/N)M
                                      =: \sigma_N^2 M.          \tag{4}
\]
In particular \(\|(I-H) E\|_{\rm HS}\le \sigma_N\sqrt M\), and the same bound holds for \(\|(I-H)^{1/2}E\|_{\rm HS}\); this is an averaged loss statement, not a uniform individual eigenvector claim.

For each of the static and dynamic cross blocks X, positivity decomposition of H and the free endpoint estimate (1) for X or its adjoint give
\[
  \|H Q^{\pm j_N}X\|
       \le 2\|A Q^{\pm j_N}X\|+\|B Q^{\pm j_N}X\|
       \le C N^{-\eta}.
\]
Indeed expand \(B(I-A)\) and use contractivity of the projections. Thus also \(\|XQ^{j_N}H\|\le C N^{-\eta}\) by the opposite signed adjoint. Apply the signed free Schur projection shift, then insert \(H+(I-H)=I\) on E, using (4):
\[
 \begin{split}
 \|X E\|_{\rm HS}
  &\le \|X Q^{j_N} E Q^{-j_N}\|_{\rm HS}
                      +2\|X\|j_N\sqrt{\varepsilon M}\\
  &\le \|X Q^{j_N}H E\|_{\rm HS}
                         +\|XQ^{j_N}(I-H)E\|_{\rm HS}
                         +2j_N\sqrt{\varepsilon M}\\
  &\le C(N^{-\eta}+\sigma_N+j_N\sqrt\varepsilon)\sqrt M
                   =:\omega_N\sqrt M .                         \tag{5}
 \end{split}
\]
Here \(\|X\|\le1\), and \(\omega_N\) is an inverse power of N up to a logarithm, for fixed \(a,\delta_0\). This step requires only the true positive residence defect of E and the two separate free endpoint projections; no hard union Gram or hard union microlocality is assumed. Also, by (3) and invariance of DE, for each such X
\[
                    \|X Q E\|_{\rm HS}
                        \le (\omega_N+\sqrt{2\varepsilon})\sqrt M.       \tag{6}
\]

## 4. Gram-free restricted intertwining with the two individual monitored blocks

We prove the exact approximate intertwining on the physical invariant range:
\[
                  \|(F^*D-D_0 F^*)E\|_{\rm HS}
                                        \le C\omega_N\sqrt M.           \tag{7}
\]
First, \(({\cal E}-F)F^*E=AB(I-A)E=AB E-A BA E\), bounded by \(C\omega_N\sqrt M\) by (5) for AB and BA. Moreover \(({\cal E}^*-F^*)QF F^* E\) has its only nonzero component \(BA QH E\), bounded by
\(\|BA Q E\|_{\rm HS}+\|(I-H)E\|_{\rm HS}\le C\omega_N\sqrt M\) by (4),(6). Consequently the exact difference
\[
    (Z_0-Z)F^* E
      ={\cal E}^*Q({\cal E}-F)F^* E
                         +({\cal E}^*-F^*)QF F^* E
\]
has the same small bound, since the auxiliary ordinary norm of \({\cal E}\) is at most \(\sqrt2\). The dynamic off-diagonal C satisfies
\[
      C F^*E=(A Q B(I-A)E,\ B Q A E),
\]
whose first component is \(AQB E-AQ BA E\), both small by (5); its second is the other dynamic cross on E. Hence \((Z-D_0)F^*E\) is small. Finally
\[
             (F^* D-Z F^*)E
               =F^*(\widetilde H-I)Q E+F^*Q(I-H)E ,
\]
so (3),(4) and \(\|F\|\le1\) make this small as well. Combining proves (7). All maps have their exact finite Hilbert domains; no cancellation was inferred by inverting a nearly singular overlapping synthesis.

The individually hard monitored pairing block estimate from native_critical_pairing_hard_chord_monitors_exact_trace §5.1–2 remains valid in this polynomial range. Indeed its actual discrete/classical one-step comparison costs \(O((1+r)^3/N^2)=O(N^{-1/2+3\delta_0})\), negligible because \(\delta_0<1/6\). The exact classical mixing and free-loss projection telescope therefore give \(L=O(\log^2(2+r))\) with
\[
                        \|D_0^L(I-P_0)\|\le\zeta
\]
for any fixed chosen \(\zeta>0\), where \(P_0\) is its external orthogonal rank-two invariant projector. Increase the fixed multiple of the classical block length to get e.g. \(\zeta=1/20\). Thus D_0 and D are ordinary contractions and E is D-invariant. Iterating the intertwining (7) by the true exact telescope with \(D_0\) on the left and \(D^j E\) on the right gives
\[
                       \|F^*D^L E-D_0^L F^*E\|_{\rm HS}
                                          \le C L\omega_N\sqrt M .
\]
Since \(\|F^*\|\le1\) and the external rank-two invariant contribution has HS norm at most \(\sqrt2\), the right-hand monitored block implies
\[
                       \|F^*D^L E\|_{\rm HS}
                              \le\sqrt2+\zeta\sqrt M+C L\omega_N\sqrt M.
                                                                    \tag{8}
\]
On the other hand \(F F^*=H\), and \(D^L E=E D^L E\) is a contraction with range in E. Thus (4), the positivity of \(I-H\), and the Schur lower bound on the Lth power give
\[
 \begin{split}
       \|F^* D^L E\|_{\rm HS}^2
          &= \|D^L E\|_{\rm HS}^2
                        -\|(I-H)^{1/2}D^L E\|_{\rm HS}^2\\
          &\ge \big((1-\varepsilon)^{2L}-\sigma_N^2\big)M .        \tag{9}
 \end{split}
\]
All quantities \(\sigma_N,L\omega_N,L\varepsilon\) tend to zero uniformly in the stated ranges. Thus (8),(9) with \(\zeta=1/20\) contradict \(M\ge3\) for all sufficiently large N. The two exact invariant directions ensure \(M\ge2\), proving the algebraic count exactly two.

Summing the algebraic eigenvalue powers gives the claimed soft monitored trace, with all other moduli \(<1-N^{-a}\). No ordinary power-norm convergence or spectral gap of the hard orthogonal-union projection at the polynomial radius is asserted. The difference of the positive union H and the hard union projector can be large on the near-coincident Gram directions; the present argument purposely avoids magnifying their tiny anti-common components. This is a genuine positive monitoring mechanism of the actual map, not a deformation of the coupling or a replacement by random matrices.



## 5. Full Green near-unit spectral modes cannot all be almost entirely paired

There is also a consequence for the **entire literal Green compression**, not only the selected positive OR. Let \(P_G\) be the fixed physical low-total Green aperture, \(D_G=P_G Q P_G\), and \(E\le P_G\) the orthogonal projection onto any generalized invariant spectral subspace of \(D_G\) whose eigenvalues have moduli \(\ge1-N^{-a}\), with algebraic rank \(M\ge3\). At every paired radius in the polynomial range of the preceding theorem the positive OR \(H=A+(I-A)B(I-A)\) obeys
\[
                       \frac{\operatorname{Tr}E(I-H)}{M}
                             \ge \frac{c}{(1+\log(2+r))^4}.           \tag{10}
\]
In particular the right side is at least \(c'/\log^4 N\) for the whole polynomial radius range. This deficit refers to the precise positive soft OR, not necessarily to the hard-union orthogonal complement (the two monitors can differ on nearly coincident normalized differences). It gives a constraint on any third and further full Green near-unit mode, including nonnormal algebraic subspaces; it is not a count or exclusion of those full Green modes altogether.

Indeed since \(E\le P_G\) is \(D_G\)-invariant, \(\|D_GE\|_{\rm HS}\ge(1-\varepsilon)\sqrt M\) with \(\varepsilon=N^{-a}\) and
\(\|(Q-D_G)E\|_{\rm HS}=\|(I-P_G)Q E\|_{\rm HS}\le\sqrt{2\varepsilon M}\) by unitarity as before. Thus the same signed free Schur projection leakage and HS shift estimates hold for this E. Define
\(\sigma^2=M^{-1}\operatorname{Tr}E(I-H)\) (\(0\le\sigma\le1\)), without assuming any prior smallness. Then \(\|(I-H)E\|_{\rm HS}\) and \(\|(I-H)^{1/2}E\|_{\rm HS}\) are each at most \(\sigma\sqrt M\) by positivity. Repeating (5),(6) using the true polynomial free-cross bound (1) proves that every static/dynamic cross \(X E\) and \(XQ E\) has HS norm at most
\(C(N^{-\eta}+\sigma+j_N\sqrt\varepsilon)\sqrt M\).

The exact Gram-free intertwiner calculation of §4 is unchanged, except that its final difference of maps is now
\[
          (F^*D_G-Z F^*)E
                      =F^*(D_G-Q)E+F^*Q(I-H)E .
\]
Both terms are controlled by the just-established leakage/defect. Thus in the same \(L=O(\log^2(2+r))\),
\[
       \|F^*D_G^L E-D_0^L F^*E\|_{\rm HS}
                 \le C L(N^{-\eta}+\sigma+j_N\sqrt\varepsilon)\sqrt M ,
\]
using true \(D_G\)-invariance and contractivity on E. The Schur lower bound and \(FF^*=H\) then give exactly
\[
 \sqrt{(1-\varepsilon)^{2L}-\sigma^2}\sqrt M
      \le \sqrt2+\tfrac1{20}\sqrt M+
                      C L(N^{-\eta}+\sigma+j_N\sqrt\varepsilon)\sqrt M
\]
whenever the square root is nonnegative; if not, the desired positive lower bound for \(\sigma\) is automatic. Since \(M\ge3\), \(L\varepsilon=o(1)\), and \(L(N^{-\eta}+j_N\sqrt\varepsilon)=o(1)\), a sufficiently small fixed c with \(\sigma<c/(L+1)\) makes the left divided by \(\sqrt M\) arbitrarily close to one within this fixed small margin, whereas the right is at most \(\sqrt{2/3}+1/20+C c+o(1)<1\) by a strict fixed margin. This is impossible. Therefore \(\sigma\ge c/(L+1)\), proving (10). No approximation to the full Green spectral radius follows from this statement alone.

## Independent physical bandlimited polynomial free-cross proof

**Theorem.** For the literal native \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) and exact genuine hard pairing apertures \(P_A=P_{N,r}\otimes P_{N,r}\), \(P_B=\mathcal S_R P_A\mathcal S_R\) of the earlier reviewed union theorem, there exist fixed \(\delta_0>0,c_0>0,c_1>0\) such that uniformly over \(0\le r\le C_0 N^{1/2+\delta_0}\) for any fixed \(C_0\), at \(j_N=\lfloor c_0\log N\rfloor\),
\[
          \|P_B Q_N^{\pm j_N}P_A\|
           +\|P_A Q_N^{\pm j_N}P_B\|=O(N^{-c_1}).          \tag{1}
\]
Moreover for all the exact static/dynamic hard cross blocks
\(X\in\{P_AP_B,P_BP_A,P_AQ_N^{\pm1}P_B,P_BQ_N^{\pm1}P_A\}\),
\[
            \|P_A Q_N^{\pm j_N}X\|
                     +\|P_B Q_N^{\pm j_N}X\|=O(N^{-c_1}). \tag{2}
\]
This is an independent proof of the reviewed native_full_critical_coherent_pairing_union_trace_two free-cross input, using classical Koopman and bandlimited local density rather than hybrid critical cotangent sampling. It additionally covers a **slightly supercritical radius**, but only the individual two output projections: the true union projection can be controlled by their sum when its Gram inverse is uniformly bounded (all fixed \(r\le C\sqrt N\)); we make no such assumption or conclusion at growing supercritical radii. At critical radii (2) can replace the hybrid free-cross proof in the exact near-unit Schur synthesis argument, yielding the same algebraic critical union trace2. These are genuine free powers, not arbitrary repeatedly monitored powers.

### 1. Exact finite full-map comparison to the classical Koopman on growing but sub-Ehrenfest free times

Identify ordinary centered two-Weyl coefficient vectors with Fourier coefficients of \(L²(\mathbb T^4)\), center variables \((\theta_1,\theta_2)\), with the usual Lebesgue measure and Fourier Parseval. Thus a vector in \(P_A\) is represented exactly by a trigonometric polynomial \(f\) of individual label frequencies \(|v_i|_*\le r\). Let \(J_N f\) be the projection of ordinary infinite Fourier coefficients onto the actual finite centered individual Weyl labels, viewed in the ordinary finite basis. It has norm at most 1. The tensor native classical Koopman \(T_{\rm cl}\) is the pullback by the exact area-preserving smooth actual base map, in both factors, in its previously verified ordinary observable orientation. For the literal kick, the exact finite Fourier sine generator has linear limit the genuine Poisson differential operator: replace \(2N\sin(\pi[k,v]/N)\) by \(2\pi[k,v]\) with the same fixed signs in each factor. This is the actual classical nonlinear Hamiltonian pullback group, not the bare cat or a first-order-in-\(\tau\) approximation.

We verify the following centered comparison on arbitrary \(H^3\) functions, not merely already compressed intermediate states:
\[
             \|Q_N^{\pm1}J_N f-J_N T_{\rm cl}^{\pm1} f\|
                                    \le C N^{-2}\|f\|_{H^3}.           \tag{3}
\]
For the kick generator, restrict first to input ordinary Fourier labels of both factors of magnitude \(\le cN\), with c a fixed suitable small positive constant. Their finitely many elementary native generator shifts remain central, so the actual finite ordinary Weyl products have no alias signs there. Each finite frequency-shift coefficient differs from its classical linear sine limit by at most \(C N^{-2}|v_i|^3\), by the global cubic sine remainder inequality. Sum the fixed number of elementary shift norms to get \(C N^{-2}\|f\|_{H^3}\). The tail outside the central input region has sampled \(\ell²\) norm \(\le C N^{-3}\|f\|_{H^3}\); the true full finite generator has norm \(C N\), so its action on this tail costs at most the same \(C N^{-2}\|f\|_{H^3}\). For the classical first-order differential generator the high-input tail has \(H^1\) norm \(\le C N^{-2}\|f\|_{H^3}\), and projecting its output costs no norm. Thus the entire finite generator comparison is valid even with all actual seam actions. Duhamel between the true finite unitary kick generator and the projected classical kick flow gives the bound for the actual kick exponentials, since the fixed smooth classical flow for \(|t|\le\tau\) is uniformly bounded on \(H^3\) (area preservation and chain rule). For the exact bare Weyl permutation the same centered truncation comparison costs only \(C N^{-3}\|f\|_{H^3}\): all central inputs sufficiently far from the seam are mapped by exactly the ordinary bare integer permutation, others are in the high Fourier tail. Composing gives (3), also for the inverse ordering and negative time. This is a direct finite-centered comparison, avoiding use of an infinite-to-finite folding isometry at large labels.

Let \(\Lambda=\lambda+10^{-25}\) for the reviewed uniform derivative norm bound of the actual map and its inverse, \(\lambda=3+2\sqrt2\). On each fixed \(H^q\), the chain-rule derivative estimates and volume-preserving change of variables give
\[
                \|T_{\rm cl}^{\pm j} f\|_{H^q}
                      \le C_q\Lambda^{q j}\|f\|_{H^q},
                                    \qquad j\ge0.
\]
Indeed each fixed derivative of the base j-step map is bounded by \(C_q\Lambda^{qj}\) in its fixed adapted norm, as proved in the reviewed near-unit Green tube estimate; splitting a derivative among composed arguments gives total order at most q. On \(P_A\), \(\|f\|_{H^q}\le C_q(1+r)^q\|f\|_2\) by exact Fourier support. Summing (3) along free actual and classical evolution, using exact finite unitarity at each step, yields
\[
  \|Q_N^{\pm j}J_N f-J_N T_{\rm cl}^{\pm j} f\|
           \le C N^{-2}(1+r)^3\Lambda^{3j}\|f\|_2.        \tag{4}
\]
The geometric sum is bounded by its last term up to a fixed constant. This comparison will be used at \(j=j_N=c_0\log N+O(1)\), with c_0 and the supercritical exponent chosen sufficiently small.

For later finite Fourier grid comparisons put \(p=1/2+\delta_0\), \(r_*= C(1+N^p)\) with fixed C absorbing \(C_0\) and coordinate choices. Every \(P_A\) polynomial has coordinate frequencies bounded by \(r_*\). For any fixed \(\omega>0\) such that \(p+c_0\log\Lambda+\omega<1\), the ordinary centered projection of \(f_j=T_{\rm cl}^{\pm j_N} f\) to individual frequencies \(\le R'_N=N^{p+c_0\log\Lambda+\omega}\) (enlarge by fixed factors if desired) loses \(O_D(N^{-D\omega})\) in vector norm by its \(H^D\) estimate. The same high-frequency truncation loss holds for actual evolved vectors up to (4). Moreover if \(p+c_0\log\Lambda<1\), the full \(f_j\) and its centered Fourier polynomial differ on the finite grid even in sup norm by arbitrary inverse powers of N after choosing one sufficiently large fixed Sobolev order: their ordinary Fourier tail has \(\ell¹\) bound
\[
       C_D N^{2-D}\|f_j\|_{H^D}
           \le C'_D N^{2-D(1-p-c_0\log\Lambda)}\|f\|_2
\]
in dimension four. Normalized grid \(L²\) error is at most this sup error. The finite unitary Fourier transform of the centered coefficients is exactly the normalized grid sampling of that centered Fourier polynomial, by residue orthogonality.

### 2. Thin hyperbolic image tubes and a bandlimited local-density bound, both continuous and finite sampled

We give the uniform geometric estimate needed below. Let \(\mathscr G\) be either of the actual inverse/forward base maps in \(T_{\rm cl}\). Both are uniformly hyperbolic area-preserving. There are fixed \(\varrho>1,c,C>0\) such that the larger singular value of \(D\mathscr G^{\pm j}(x)\) is \(\ge c\varrho^j\) uniformly (apply the actual invariant expansion direction), so the smaller singular value is \(\le C\varrho^{-j}\) by determinant one. Their second derivatives are bounded by \(C\Lambda^{2j}\) as above. For \(v>0\) define
\[
       E_v=\{(\theta_1,\theta_2):
                     \operatorname{dist}(\theta_1-\theta_2,0)\le v\}
\]
in the two center tori. All fixed equivalent flat norms are harmless. If \(\Lambda^j v=o(1)\), for each fixed first endpoint x of \(\mathscr G^{\pm j,\times2}E_v\), its second endpoint y lies in the image of a v-ball around \(\mathscr G^{\mp j}x\). Use a short real lift. Taylor expansion around this input center gives
\[
          y-x=D\mathscr G^{\pm j}(\mathscr G^{\mp j}x)d
                         +O(\Lambda^{2j}v^2),\qquad |d|\le C v.
\]
The possible y therefore lie in a strip of half-width
\[
                          W(v,j)=C(v\varrho^{-j}+\Lambda^{2j}v²)
\]
about some line through x, of orientation allowed to depend arbitrarily on x. All such images have small periodic diameter \(O(\Lambda^j v)\); in coordinate boxes near a torus seam use finitely many corresponding lifts with the same bound. The strip's intersection with any square of side \(O(1/r_*)\) has area \(\le C W(v,j)/r_*\) whenever \(r_*W(v,j)\le1\), by projecting that square onto the narrow and long axes. By Fubini in the first endpoint, every four-dimensional coordinate cube of side \(O(1/r_*)\) therefore has volume of this image tube \(\le C r_*^{-4} (r_*W(v,j))\), uniformly in x. There is no averaging assumption on the tube orientations.

For clarity the following elementary local-density uncertainty holds on \(\mathbb T^4\). If f is any trigonometric polynomial with coordinate Fourier magnitudes \(\le r_*\), and a positive measure \(\mu\) satisfies
\[
     \mu(B)\le C r_*^{-4}d
\]
on every coordinate cube B of side \(O(1/r_*)\) with arbitrary center (fixed comparable constants), then
\[
                            \int |f|²\,d\mu\le C' d\|f\|_2² .          \tag{5}
\]
Choose a smooth compact Fourier cutoff \(\varphi\) on \(\mathbb R^4\), equal to 1 on the frequency cube and scaled to cutoff r_*. Its exact torus convolution kernel \(K(z)=\sum_k\varphi(k/r_*)e(kz)\) reproduces f. Poisson summation gives \(|K(z)|\le C_M r_*^4(1+r_*\operatorname{dist}(z,0))^{-M}\) for any fixed M>4; its L¹ norm is uniformly bounded. Cauchy-Schwarz in the exact identity \(f(z)=\int K(z-y)f(y)dy\), followed by the cube count in summable shells about each y, gives (5). In particular it applies to ordinary Lebesgue restriction to the above thin image tube with \(d=r_*W(v,j)\).

It also applies to the measure of **mapped actual output grid samples** in a tube, which we verify directly rather than replacing them by a continuum integral. Take the physical product \(N^{-1}\)-grid in the four center coordinates, and the output grid points \(z\in E_v\). Put point mass \(N^{-4}\) at each \(\mathscr G^{\pm j,\times2} z\). The disjoint half-open physical \(1/N\) grid cells centered at these output points are contained in \(E_{v+C/N}\), and their images have the same volume \(N^{-4}\) by actual volume preservation. Every point of an image cell is within \(C\Lambda^j/N\) of its mapped center. Therefore for mapped centers lying in any cube of side \(O(1/r_*)\), these disjoint image cells lie within a cube of the same comparable side if \(r_*\Lambda^j/N=o(1)\), and all lie in the slightly enlarged image tube at \(v+C/N\). Their total volume counts exactly their point mass. Applying the preceding volume estimate to this enlarged cube and tube proves the local density hypothesis of (5) with \(d=r_*W(v+C/N,j)\). As long as \(v\gg N^{-1}\) and the stated smallness conditions hold, this is bounded by a fixed multiple of \(r_*W(v,j)\). Consequently
\[
 N^{-4}\sum_{z\in E_v\ {\rm grid}}
                    |f(\mathscr G^{\pm j,\times2} z)|²
                      \le C r_* W(v,j)\|f\|_2² .          \tag{6}
\]
This argument handles the actual discrete center samples, even though their images are not a uniform grid.

### 3. Exact finite swap output and direct free cross decay from a whole pairing range

Use the exact ordinary swap formula
\[
 S_w=J_w M_w^*\mathcal F_J M_w J_w,\qquad
             (M_w g)(u)=e([w,u]/(2N))g(u)
\]
in relative/total coordinates \(u=v_1,w=v_1+v_2\), as proved in the previous alias-free swap theorem. The relative Fourier matrix \(\mathcal F_J\) has entries \(N^{-1}e([u,u']/N)\) and \(J_w=1\) when both ordinary labels remain central. It is important that this is the ordinary gauge, not the modular half applied without its parity.

For \(v=Q_N^{\pm j_N}P_A v_0\) with unit input, by (4) and the Fourier tail estimates in §1 we may restrict to individual centered label radii \(R'_N=o(N)\), paying \(O(N^{-c})\) for some c>0 by our small exponents below. The projection \(P_B\) commutes with total w; computing its norm as \(\|P_A S v\|\) forces \(|w|=O(r)\), since its output is in \(P_A\). On these total blocks and the retained \(R'_N\) individual support, both inner and outer seam gauges used in this formula are exactly 1. The outer M phase is harmless because \(P_A\) is diagonal; round the *inner* \(M_w\) on this retained support to nearest grid modulation, at most \(C R'_N/N=O(N^{-c})\) operator error. Its integer two-dimensional Fourier frequency is \(O(1+|w|)\), so the action of the subsequent finite symplectic Fourier and projection to \(|u'|\le C r\) extracts only relative center Fourier positions \(b\) of magnitude \(\le C r_*/N\) in the exact center grid. Discarding the total w restriction or the second label restriction can only enlarge this Fourier projection's norm. Thus
\[
       \|P_B v\|\le
            \|\mathbf1_{|b|\le C r_*/N}(\widehat b)\,v\|
                                      +O(N^{-c}).         \tag{7}
\]
Here the notation on the right is the exact relative discrete Fourier **multiplier** of the center variable b conjugate to u. The integral relabel \(v_1=u,v_2=w-u\) is exactly dual to \(\theta_1-\theta_2=b,\theta_2=x\); normalized finite Fourier inversion gives its squared norm as the corresponding normalized physical center-grid sum of the coefficient polynomial. These are exact ordinary characters; the fixed J rotation or phase direction in the finite Fourier output only changes the fixed bound C.

Apply (7) to the actual free output from \(P_A\), substitute its centered classical comparison (4), and then full classical grid samples by the §1 tail bound. Equation (6) with \(v=C r_*/N\) now gives directly
\[
              \|P_B Q_N^{\pm j_N}P_A\|
                     \le C [r_* W(C r_*/N,j_N)]^{1/2}
                                      +O(N^{-c}).         \tag{8}
\]
The opposite cross follows by exact S commutation with Q. This proves (1) once the scales below are chosen. Note this bounds the entire free transfer between opposite pairing ranges, not just a cross source.

### 4. Whole actual cross-source free escape also at the same-pair output

Let \(\widetilde r=C_*(1+r)+C_{**}\log N\) be the audited actual one-step aperture enlargement valid for both signs of Q (the absolute elementary sine Dyson bound). It suffices to analyze \(Y=P_A S P_{A,\widetilde r}\) on arbitrary inputs, because \(P_AP_B\) is this form with \(\widetilde r=r\) followed by S, and
\(P_A Q_N^{\pm1}P_B=P_A P_{B,\widetilde r}Q_N^{\pm1}P_B+O(N^{-10})\)
by that actual enlargement. The other crosses are their exact S conjugates. The range of Y is in \(P_A\), so opposite-pair free output is already bounded by (8).

For the same-pair free output we use actual input center localization and duality. Set \(s=N^{-1/2+\delta_0+\eta}\) with small fixed \(\eta>2\delta_0\). In the shrinking cross proof, only its exact relative boundary half-moment estimate is needed: for a smooth relative center lowpass \(d_s(b)=d(b/s)\), equal to one near zero and compactly supported in \(|b|\le C s\), one has
\[
 \|(I-d_s(\widehat b))Y\|
 \le C\frac{1+\widetilde r}{N}
                [(1+r)^{1/2}s^{-1/2}+s^{-1}]
                       +C\frac{1+r}{N}.                 \tag{9}
\]
This applies with \(r,\widetilde r=O(r_*)\) even slightly supercritical: the underlying exact hard boundary commutator was
\(C(1+\widetilde r)N^{-1}[(1+r)(1+|l|)+(1+|l|)^2]^{1/2}\) on the actual relative Fourier band, and the smooth \(d_s\) has half-power/first absolute Fourier moments \(O(s^{-1/2}),O(s^{-1})\). The exact band from S has centered physical radius \(O(\widetilde r/N)=o(s)\), and nearest grid rounding on the left support costs \(O(r/N)\). All ordinary support labels remain central for \(r_*=o(N)\). Thus (9) is \(O(N^{-c})\) because its leading exponent is \(\delta_0-\eta/2<0\); the second term from \(s^{-1}\) has exponent \(-\eta\). No full-diagonal multiplier or critical Gram inverse is used here.

An input \(Yv_0\) is an actual \(P_A\)-supported Fourier polynomial f, \(\|f\|_2\le1\). The left side of (9) is exactly the normalized grid \(L²\) norm of \((1-d_s(b))f(\theta_1,\theta_2)\) by the above relative character identity. Its continuous \(L²\) norm differs by arbitrary inverse powers of N: truncate the smooth \(d_s\)'s ordinary torus Fourier coefficients at e.g. N/20, whose sup tail is \(O_D((sN)^{-D})\) for any fixed D by scaled Schwartz summation; the remaining product with f is wholly within a central N-grid frequency Fourier cube since \(r_*=o(N)\), so both norms are equal by exact finite character orthogonality. The omitted tail multiplies f by sup \(O_D((sN)^{-D})\), whose ordinary and normalized grid norms of f agree. Thus (9) implies that f has continuous \(L²\) mass outside \(E_{Cs}\) of norm \(O(N^{-c})\), since \(d_s=0\) there.

For its true classical free evolution \(f_j=T_{\rm cl}^{\pm j_N}f\), this small outside mass persists on the appropriate image/preimage of that tube by exact volume preservation. For any unit test polynomial g in \(P_A\), use the **continuous** thin image local-density bound of §2, applied to g on that image tube:
\[
   |\langle g,f_j\rangle|
       \le C[r_* W(Cs,j_N)]^{1/2}+O(N^{-c}).
\]
Indeed split the integral on and off the tube, using Cauchy-Schwarz and \(\|f_j\|_2\le1\) there; the g mass on the tube is bounded by (5). This controls the full projected classical same-pair output norm by duality. Substituting the actual finite comparison (4) proves
\[
                      \|P_A Q_N^{\pm j_N}Y\|
                         \le C[r_* W(Cs,j_N)]^{1/2}+O(N^{-c}).          \tag{10}
\]
The opposite output for Y came from (8). The reduction at the start of this section now gives (2), uniformly over all the stated cross blocks.

### 5. Compatible parameters and precise scope

Choose the small positive c_0 first so \(3c_0\log\Lambda<1/8\). Choose \(\eta>0\) sufficiently small but with \(\eta<c_0\log\varrho/4\); choose \(\delta_0>0\) sufficiently smaller than η so \(2\delta_0<\eta\), \(2\delta_0+\eta<c_0\log\varrho/2\), and \(3\delta_0<1/8\). By reducing all these small constants further if necessary, ensure
\[
                     -1/2+3\delta_0+2\eta+2c_0\log\Lambda<0 .
\]
Take \(\omega>0\) with \(p+c_0\log\Lambda+\omega<1\). All choices are possible simultaneously with fixed positive exponents. Then the true comparison error in (4) at \(r\le C r_*\) is \(O(N^{-1/2+3\delta_0+3c_0\log\Lambda})\), an inverse power. All stated central and Fourier alias errors are also inverse powers (increase fixed Sobolev order when needed). The conditions for the hyperbolic image lift and mapped grid cells hold since \(\Lambda^{j_N} s=o(1)\), \(r_*\Lambda^{j_N}/N=o(1)\). Finally for \(v=s\) (which dominates the smaller \(r_*/N\) of §3) the density bound has the two terms
\[
             r_* W(s,j_N)
       \le C\left[
         N^{2\delta_0+\eta-c_0\log\varrho}
          +N^{-1/2+3\delta_0+2\eta+2c_0\log\Lambda}
                                      \right],
\]
both inverse-power small. This verifies every direct free estimate (1),(2) with a common fixed c_1>0, including both negative and positive times and all bounded/growing r in the range.

At \(r\le C\sqrt N\), the previously audited uniform inverse critical Gram gives \(\|P_U v\|²\le C(\|P_A v\|²+\|P_B v\|²)\), so (2) supplies the complete free-cross escape in the independently reviewed exact critical union trace proof. Thus it is an alternate proof of its genuinely full near-unit algebraic count and trace2 after applying that same restricted Schur synthesis; no norm gap is deduced solely from the free estimate. For \(r\) beyond every fixed multiple of \(\sqrt N\), the separate free-cross estimates (1),(2) remain as proved here, but the uniform synthesis Gram assumption is absent. It is a real additional issue: near coincidence of subspaces can make their span contain normalized differences not controlled by either original projection. We do not infer the supercritical union trace or insert any other hard observation into these true free blocks.



### 6. Explicit polynomial enlargement through \(r\le C_0 N^{0.53}\)

The conservative smallness hierarchy in §5 is sufficient but not necessary. The actual explicit inequalities in the proof give the concrete choice
\[
      \delta_0=0.03,\qquad p=0.53,\qquad
      \eta=0.063,\qquad c_0=0.13/\log\Lambda ,
\]
where \(\Lambda=\lambda+10^{-25}\), \(\lambda=3+2\sqrt2\). For the thin image geometry take \(\varrho=5.7\). This lower exponential expansion does not require differentiating the invariant directions: in the fixed adapted bare eigenframe both actual signed derivative maps are within \(O(10^{30}\tau)\) of their literal bare maps. Take the fixed narrow expanding cone about the respective bare expanding axis, e.g. contracting/expanding coordinate ratio at most \(1/100\). The near-diagonal derivative maps preserve that cone and grow its expanding coordinate by at least \(\lambda-.01>5.7\) at each step (the error is uniformly many orders smaller than .01). For the inverse use the other bare axis and the same derivative closeness. Thus the largest ordinary singular value is at least \(c\,5.7^j\) after fixed norm equivalence, and determinant one gives the smaller singular value \(\le C\,5.7^{-j}\), exactly as required in §2.

Here is the complete numerical exponent check, with strict margins. Since
\[
         0.13\frac{\log 5.7}{\log(3+2\sqrt2+10^{-25})}>0.128 ,
\]
the first thin-tube density exponent in §5 is
\(2\delta_0+\eta-c_0\log\varrho<0.060+0.063-0.128=-0.005\).
The Taylor-width density exponent is
\(-1/2+3\delta_0+2\eta+2c_0\log\Lambda
=-0.5+0.09+0.126+0.26=-0.024\).
The full native/Classical \(H^3\) free comparison (4) has exponent
\(-1/2+3\delta_0+3c_0\log\Lambda=-0.5+0.09+0.39=-0.02\).
The shrinking cross-input boundary rate (9) has exponent
\(\delta_0-\eta/2=0.03-0.0315=-0.0015\), and its other terms have more negative exponents. Choose \(\omega=0.1\): then \(p+c_0\log\Lambda+\omega=0.76<1\), so every central input/output support guard and the \(R'_N/N\) chirp rounding error hold with margin; high Fourier tails are controlled to the needed inverse powers by a sufficiently high fixed Sobolev order. The image tube is in a short real chart since \(\Lambda^{j_N}s\) has exponent \(0.13-0.5+0.03+0.063=-0.277\). The mapped grid cell enlargement is negligible at cube size \(1/r_*\) since \(r_*\Lambda^{j_N}/N\) has exponent \(0.53+0.13-1=-0.34\). Also \(sN\to\infty\), \(s\gg r_*/N\), and the same continuous-to-grid Fourier comparison at the lowpass d_s uses only a superpolynomial Schwartz tail. All exponents remain valid under arbitrary fixed coordinate constants and fixed \(C_0\).

Thus (1),(2) hold uniformly all \(r\le C_0 N^{0.53}\) with a concrete positive power, for example an \(\eta_{\rm result}>0\) strictly smaller than \(10^{-3}\) after absorbing fixed constants and floors, decreasing it harmlessly if desired. This explicit range uses the elementary classical \(H^3\) comparison, thin tube and relative Fourier endpoint argument, not a claim of hybrid cotangent convergence at a larger exponent without checking its derivative powers. In particular it is available as the free-cross input for the **positive soft** union-monitor trace-two theorem at \(r\le C_0 N^{0.53}\): its separate hard-pair classical one-step error is \(O(r^3/N^2)=O(N^{-0.41})\), so its logarithmic-square monitored comparison and the same Gram-free Schur argument still apply. The ordinary hard **orthogonal span** projection at this polynomial range remains unproved, exactly as before.
