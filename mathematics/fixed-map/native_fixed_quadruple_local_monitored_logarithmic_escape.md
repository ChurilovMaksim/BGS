# Actual logarithmic two-end monitored escape at a nonpair fixed quadruple

**Registry:** BGS-TRACE-1265.

**Theorem (selected operator result).** For the four distinct actual fixed corners of native_tensor_trapped_parallelogram_noncommuting_approximants_criterion, take the exact tensor adjoint and the low-total aperture \(P_R\) with \(R_N\le 10^6\tau N\) for large N (covers the literal asymptotic jump-cut central aperture, e.g. ~\(720\tau N\); any other fixed coefficient satisfying the numerical margin below works). There is an explicit shrinking-to-fixed chart family of **actual spectral localization projectors**, starting at coherent scale around those corners and widening geometrically in both directions up to a small fixed radius, for a block of length \(2L_N\asymp\log N\). The exact chronological product, with these local projections at each date and the low-total aperture at its two endpoints, has operator norm \(\le 1-c(1+L_N)^{-3}\). This is genuine quantified escape of the selected nonpermutation microlocal block, including all coherent interference inside the monitored block. It is not a bound for vectors without the localizations, and its central four-corner coherent-scale localization has only bounded rank (large fixed constant, independent of N). It therefore does not by itself control a positive macro fraction of the whole trapped six-dimensional relation, let alone the full higher-tensor moment. No growing-time Egorov is used.

## 1. Exact local coordinate operators and a quadratic-symbol estimate

Use the actual four-copy Hilbert space of \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) with canonical signs \((+,-,+,-)\); choose forward Egorov orientation as the actual map G homotopic to S (reverse the two ends if using the inverse orientation). At four actual fixed points \(p_i=(0,0),(0,1/2),(1/2,1/2),(1/2,0)\), let
\[
 M_i=DG(p_i),\qquad
 \mu_i>1\ \text{its unstable multiplier},\quad \mu=\mu_1=\max_i\mu_i.
\]
The actual fixed multipliers are pairwise distinct by the exact rail derivative calculation in actual_hamiltonian_delay_finite_exceptions.md; the unique largest corresponds to the most negative upper-rail quadratic Hamiltonian coefficient H=-19.606 (the maintained trace convention \(6-4\kappa H\); if using raw Hessian, replace H by half of it). Inversion preserves the unordered two reciprocal eigenvalues. The fixed adapted eigenbases are uniformly close to the bare ones, so for all \(j\ge0\), \(\|M_i^{\pm j}\|\le C_M\mu_i^j\), with a safe \(C_M<10\), and \(5<\mu_i<6\).

In each endpoint fibre let \(U_a,V_a\) denote the two basic finite Weyl unitaries with phase shifts chosen at \(p_i\), so their principal symbols are \(e(x_q-p_{i,q})\) and \(e(x_p-p_{i,p})\). Their commutation scalar is \(e(\pm1/N)\), depending on that factor's symplectic sign. Define smooth real local-coordinate quantizations
\[
 X_i=(X_{i,q},X_{i,p}),\quad
 X_{i,q}=(U_a-U_a^*)/(4\pi i), \quad
 X_{i,p}=(V_a-V_a^*)/(4\pi i),
\]
and the positive exact operator
\[
 D_i= (I-\operatorname{Re}U_a)+(I-\operatorname{Re}V_a)
       =\tfrac12\big[(U_a-I)^*(U_a-I)+(V_a-I)^*(V_a-I)\big].
\]
Their symbols are \(\sin(2\pi(x-p_i))/(2\pi)\) componentwise, derivative identity at \(p_i\), and \(d_i=2-\cos2\pi(x_q-p_{i,q})-\cos2\pi(x_p-p_{i,p})\), which vanishes quadratically only at \(p_i\). They act on independent tensor factors. Exact functional calculus of each selfadjoint sine/cosine of a unitary gives \(\|X_i v\|^2\le C\langle v,D_i v\rangle\) (use \(\sin^2\theta\le2(1-\cos\theta)\) separately, so \(C<1\) suffices for the sum norm squared).

Here is a useful fully elementary operator estimate for fixed smooth periodic \(R\) vanishing to second order at \(p_i\):
\[
     \|\operatorname{Op}_N(R)v\|
          \le C_R(\|D_i v\|+h\|v\|),\qquad h=(2\pi N)^{-1}. \tag{1}
\]
It holds with a constant controlled by \(C\sum_{k}(1+|k|)^3|\widehat R(k)|\); all norm or vector statements below are ordinary Hilbert norms. We give the proof instead of invoking a local ellipticity estimate.

Put \(T_1=U_a-I,\ T_2=V_a-I\), and \(D=D_i\). The commutation relation gives \(\|[U_a,V_a]\|\le C h\), and the same for inverses. In
\[
  [D,T_j]=\tfrac12\sum_i T_i^*[T_i,T_j]+[T_i^*,T_j]T_i
\]
the nontrivial commutator is a unitary monomial times an \(O(h)\) scalar. Move \(T_i^*\) through that monomial (the additional commutator is \(O(h)\)); normality of \(T_i\) gives
\(\|[D,T_j]v\|\le C h(\sum_i\|T_i v\|+h\|v\|)\).
Taking inner products in the exact identity
\[
 \sum_{i,j}\|T_iT_j v\|^2
       =4\|Dv\|^2
          +2\operatorname{Re}\sum_j\langle T_jv,[D,T_j]v\rangle
\]
and using \(\sum_i\|T_iv\|^2=2\langle v,Dv\rangle\le2\|Dv\|\|v\|\), Young's inequality yields
\(\sum_{ij}\|T_iT_jv\|\le C(\|Dv\|+h\|v\|)\). The constants are absolute. For a unitary W and signed integer a, \(W^a-I=A_a(W)(W-I)\) with \(\|A_a\|\le |a|\), and \(W^a-I-a(W-I)=B_a(W)(W-I)^2\) with \(\|B_a\|\le C a^2\), by telescoping finite signed powers. Combine this for \(U_a^{k_1}V_a^{k_2}\). Moving \(T_1\) through \(A_{k_2}(V_a)\) costs at most \(C h |k_2|^2\) using \([U_a,V_a^j]\|=O(h|j|)\). The exact Weyl harmonic differs from this ordered product by a scalar \(e(\pm k_1k_2/(2N))\), which differs from 1 by at most \(C h |k|^2\). Thus the quadratic Taylor remainder of this harmonic, after subtracting \(I+k_1 T_1+k_2 T_2\), has norm on v bounded by \(C(1+|k|)^3(\|Dv\|+h\|v\|)\). Multiply by the shifted Fourier coefficients of R; their constant and linear sums vanish because \(R(p_i)=dR(p_i)=0\). This proves (1) by absolute convergence. The same argument in the four endpoint variables gives (1) for a smooth function vanishing to second order at their joint corner, with \(D=\sum_i D_i\); the inter-factor generators commute and the same finite elementary commutator estimates apply.

For fixed-time Egorov of the actual one-step map and its inverse, the exact finite Weyl sine/Duhamel theorem yields \(O(N^{-2})\) operator error for fixed smooth symbols with all derivatives bounded (the available \(o(h)\) Egorov bound also suffices). Consequently for each i,
\[
 Q_N^{-\nu} X_i Q_N^\nu
       = M_i^\nu X_i+\mathcal E_{i,\nu},\qquad
   \|\mathcal E_{i,\nu}v\|\le C_1(\|D_i v\|+h\|v\|),\quad \nu=\pm1,
                                                               \tag{2}
\]
and
\[
               \|D_i Q_N^\nu v\|\le C_1(\|D_i v\|+h\|v\|).
                                                               \tag{3}
\]
Indeed the smooth symbol \(X_i\circ G^\nu - M_i^\nu X_i\) has zero value and derivative at its fixed point; \(d_i\circ G^\nu\) does too. Apply (1) and absorb the fixed one-step Egorov error into h eventually. There is no logarithmic-time Egorov in (2),(3).

For clarity numerical margins can be extremely conservative here. In real turn coordinates the analytic finite symbol has \(|k|_1\le10,\sum|g_k|<2\). On a complex strip of width \(10^{-4}\) the actual map \(G^\nu\) differs from its bare linear part by \(O(10^6\tau)\) and maps into a strip of width \(10^{-2}\), by the elementary short Hamiltonian ODE Cauchy bounds already used in the literal map's fixed-point derivative and chord FIO proofs. Therefore the finitely many functions \(X_i\circ G^\nu,d_i\circ G^\nu,X_i,d_i\) admit a complex-strip sup bound at most 10 on width \(10^{-4}\) (using the exact trigonometric functions and bare integer matrix with norm <7). Their Fourier weighted \(\sum (1+|k|)^3 |\widehat f(k)|\) is bounded by \(10^{30}\), very conservatively (exponential Fourier tail \(10e^{-2\pi10^{-4}|k|_1}\), dimension two). The explicit elementary commutator/telescoping constants in (1) are below \(10^6\) with \(h=(2\pi N)^{-1}\), including the factor \(2\pi/N\) for each commutation and the two directions. Thus we may use \(C_1<10^{38}\) in (2),(3) after taking N large enough for fixed-step Egorov error \(<h\). Much better constants follow from real sixth derivatives, but they are unnecessary. The joint-corner total test in §3 is a fixed finite trigonometric polynomial on four endpoint tori, with weighted Fourier norm below \(10^6\); its version of (1) uses fixed dimension eight and constants below \(10^{10}\). No large growing-time analytic strip is invoked. Phase/momentum conventions change only symplectic signs in bracket calculations.

## 2. Actual moving projectors; moment-controlled comparison of monitored forward/backward evolutions

Fix \(C_*=20\). Later choose a fixed \(0<r_* \ll1\) with \(\tau\ll r_*\) satisfying the explicit margins in §3. Define
\[
 r_j=C_*\sqrt h\,\mu^j,\qquad
 L=L_N=\left\lfloor\frac{\log(r_*/(C_*\sqrt h))}{\log\mu}\right\rfloor .
\]
For large N, \(L\to\infty\) and \(r_*/\mu\le r_L\le r_*\). On the four-copy Hilbert space put the exact orthogonal localization
\[
             \mathcal P_j=\prod_{i=1}^4 1_{[0,r_j^2]}(D_i),
                           \qquad 0\le j\le L.
\]
The factors commute because they act on independent endpoints. These are positive distance² spectral projectors at actual nonpermutation fixed corners, not arbitrary smooth phase-space symbols. Their shrinking initial localization is nonempty for large N: a standard periodized coherent state at each fixed endpoint has expectation of \(D_i=O(h)\) with universal Gaussian constant less than \(C_*^2 h\), so at least one eigenvector of each D_i falls in the indicated spectral range. (Nonemptiness is not needed for the upper norm bound.)

Take a unit \(\psi\in\operatorname{Ran}\mathcal P_0\). For each sign \(\nu=\pm1\) define the actual monitored evolution and its discarded pieces
\[
 v_0^\nu=\psi,\qquad v_j^\nu=\mathcal P_j Q_N^\nu v_{j-1}^\nu,
 \qquad e_j^\nu=(I-\mathcal P_j)Q_N^\nu v_{j-1}^\nu,\quad
 \delta_j^\nu=\|e_j^\nu\|^2 .
\]
Orthogonality gives \(\sum_{j=1}^L\delta_j^\nu=1-\|v_L^\nu\|^2\). As \(r_j\ge\sqrt h\), (2) on \(v_{j-1}^\nu\) gives error \(\|\mathcal E_{i,\nu}v_{j-1}^\nu\|\le C r_{j-1}^2\). Each \(D_i\) commutes with the joint \(\mathcal P_j\), so (3) gives \(\|D_i e_j^\nu\|\le C_1(r_{j-1}^2+h)\le C r_j^2\). Consequently exact Cauchy–Schwarz and the sine-coordinate inequality yield
\[
              \|X_i e_j^\nu\|
                       \le C\sqrt{C_1}\, r_j(\delta_j^\nu)^{1/4}.
                                                               \tag{4}
\]
This gains a fourth root of the actual discarded norm mass and does not need an approximate commutator between \(X_i\) and the localization projectors.

The key comparison is with *unmonitored* linear observable transport, so no projector commutator is incurred. Indeed by (2) exactly
\[
 X_i v_j^\nu
 =Q_N^\nu\big(M_i^\nu X_i v_{j-1}^\nu+
                      \mathcal E_{i,\nu}v_{j-1}^\nu\big)-X_i e_j^\nu.
\]
Iterate this vector-valued recursion with \(Q_N\) unitary and fixed powers of the 2×2 matrix \(M_i^\nu\); at most one factor \(C_M\) arises with each power in the resulting sum, not a new factor at each date. Using \(\mu_i\le\mu\), (4), and \(\sum r_{j-1}^2\mu^{L-j}\le C r_L^2\), one obtains
\[
 \|X_i v_L^\nu-Q_N^{\nu L} M_i^{\nu L} X_i\psi\|
 \ \le C_2\left[r_L^2+
                  r_L L^{3/4}\left(\sum_{j=1}^L\delta_j^\nu\right)^{1/4}
            \right].                                      \tag{5}
\]
The loss term uses \(\sum_j(\delta_j^\nu)^{1/4}\le L^{3/4}(\sum\delta_j^\nu)^{1/4}\). The estimates are on *actual monitored norm-loss* trajectories, not a fictitious unchanged free history; all phase errors of the evolved states are irrelevant. The crude explicit constants in §1 allow \(C_2<10^{40}\) (the matrix norm and geometric-series factors are small absolute constants).

## 3. Exact local Robertson contradiction at the quantum scale

Add the true low-total physical aperture \(P_R\) at the last date of each directional block. Define endpoint loss \(\delta_{\rm end}^\nu=\|(I-P_R)v_L^\nu\|^2\) and total directional loss \(\Delta_\nu=\sum_j\delta_j^\nu+\delta_{\rm end}^\nu\).

For the total chord \(Z=\sum_i\epsilon_i z_i\) (modulo \(\mathbb Z^2\)), let the two global smooth trigonometric total observables be the eigenrow combinations of \(\sin(2\pi Z_q)/(2\pi)\) and \(\sin(2\pi Z_p)/(2\pi)\), denoted \(M_u^{\rm tot},M_s^{\rm tot}\). They quantize exactly to diagonal total-Weyl residue multipliers, as in the main criterion proof. Each is bounded, and \(\|M_a^{\rm tot}P_R\|\le C R_N/N\le C10^6\tau\). At the specified four corners \(\sum_i\epsilon_i p_i=0\) mod integers. Hence the symbol difference between \(M_a^{\rm tot}\) and \(\sum_i\epsilon_i\ell_a X_i\) vanishes to second order at the joint corner: both have zero value and identical first derivatives there. It is a fixed finite trigonometric polynomial, so the four-factor form of (1) on \(v_L^\nu\) gives error \(C r_L^2\). Taking a=u for \(\nu=+1\), a=s for \(\nu=-1\), this proves
\[
  \left\|\sum_i\epsilon_i\ell_a X_i v_L^\nu\right\|
              \le C \big(10^6\tau+r_L^2+\sqrt{\delta_{\rm end}^\nu}\big).
                                                               \tag{6}
\]

Define the actual initial selfadjoint **linearized coordinate combinations**
\[
  A_{\rm lin}=\lambda^{-L}\sum_i\epsilon_i\ell_u M_i^L X_i,\qquad
  B_{\rm lin}=\lambda^{-L}\sum_i\epsilon_i\ell_s M_i^{-L} X_i.
\]
These are fixed linear combinations (for each N,L) of smooth physical initial torus coordinates, not assumed classical approximations to the whole quantum unitary. Combining (5),(6) and unitarity gives
\[
 \|A_{\rm lin}\psi\| \le C_3\lambda^{-L}
     [10^6\tau+r_L^2+r_L L^{3/4}\Delta_+^{1/4}+\sqrt{\Delta_+}],
 \quad
 \|B_{\rm lin}\psi\| \le C_3\lambda^{-L}
     [10^6\tau+r_L^2+r_L L^{3/4}\Delta_-^{1/4}+\sqrt{\Delta_-}].
                                                               \tag{7}
\]
Use \(C_3<10^{42}\) by the preceding crude estimates.

The commutator of these initial linear combinations has a direct exact leading expectation, without growing derivatives of symbols. In each endpoint, the fixed sine coordinate commutator is \(i\epsilon_i h\,\operatorname{Op}(\cos(2\pi(q-p_q))\cos(2\pi(p-p_p)))+O(h^2)\) by the exact finite Weyl product (indeed the sine remainder is better). The cosine product minus 1 vanishes quadratically at p_i, so (1) on \(\mathcal P_0\) bounds its expectation difference from one by \(C(r_0^2+h)=O(h)\). All cross-factor coordinates commute. Thus on a unit \(\psi\in\operatorname{Ran}\mathcal P_0\),
\[
 \begin{split}
 \langle i^{-1}[A_{\rm lin},B_{\rm lin}]\psi,\psi\rangle
 &=h\sum_i\epsilon_i\lambda^{-2L}
             \det(\ell_u M_i^L,\ell_s M_i^{-L})
       +O\!\left(h^2(\mu/\lambda)^{2L}\right)\\
 &\ge c_* h(\mu/\lambda)^{2L}                              \tag{8}
 \end{split}
\]
for all sufficiently large N (choose \(c_*=1/4\), after normalizing the eigenrow determinant to one, by exact formula (4) and dominance of the unique largest actual multiplier (5) of the noncommuting approximants note). Sign of the alternating form can be fixed by ordering A,B oppositely; take absolute value if necessary. The coefficient growth occurs only in front of the fixed initial-coordinate commutator remainders, so their relative size in (8) is \(O(h)\), not a global growing-symbol Egorov error.

Robertson/Cauchy gives \(2\|A_{\rm lin}\psi\|\|B_{\rm lin}\psi\|\ge c_* h(\mu/\lambda)^{2L}=c_* \lambda^{-2L}r_L^2/C_*^2\). Insert (7). Choose for instance \(r_*=10^{-48}\). Because \(\mu<6\), \(r_L\ge r_*/6\); the nonlinear comparison cost \(C_3r_L^2\) with \(C_3<10^{42}\) is much smaller than \(\sqrt{c_*/2}\,r_L/(4 C_*)\), since \(C_3r_*<10^{-6}\). Crucially, the aperture term must use its own much smaller coefficient, not the coarse moment constant \(C_3\): the \(10^6\tau\) term in (7) arises solely from the norm of the actual diagonal total sine multiplier on the aperture, multiplied by fixed eigenrow norms, and does not pass through the linearization or moment constants. Its coefficient is at most \(C_{\rm ap}<10^{10}\) (the eigenrow norms and the fixed J/coordinate length comparisons suffice). We may therefore use the separated bound
\[
 \lambda^L\|A_{\rm lin}\psi\|\le
 C_{\rm ap}\tau+C_3(r_L^2+r_L L^{3/4}\Delta_+^{1/4}+\sqrt{\Delta_+}),
                                                               \tag{9}
\]
and analogously B, with the true aperture constant \(C_{\rm ap}<10^{10}\) including the \(10^6\). Then \(C_{\rm ap}\tau/r_L\le6\cdot10^{-22}\), ample. The stated constants are deliberately kept separated for this reason: the τ-term is a simple exact scalar norm from the final physical aperture, not a bound from quantized quadratic division.

If \(\Delta_++\Delta_-\le c_4(1+L)^{-3}\) with sufficiently small fixed \(c_4>0\), the two loss terms in (9) are each smaller than \(\sqrt{c_*/2}\,r_L/(4C_*)\) after \(C_3\), because \(r_L\ge r_*/6\) and \(L^{3/4}\Delta_\nu^{1/4}\le c_4^{1/4}\). Choose the constants strictly (for example reduce \(c_4\) to meet both inequalities at \(L=1\)). The combined bounds then contradict (8). Therefore
\[
                   \Delta_+ +\Delta_-
                           \ge c_4(1+L)^{-3}.             \tag{10}
\]
No dimension-uniform onset is claimed; the distinct literal multipliers only dominate when L is sufficiently large, potentially astronomically large N.

## 4. Exact chronological selected block contraction and rank limitation

Let \(B_\nu=P_R\mathcal P_L Q_N^\nu\mathcal P_{L-1}\cdots Q_N^\nu\mathcal P_0\). On the central localization \(\mathcal P_0\), the squared norm deficit is exactly \(\Delta_\nu\) by the orthogonal projected chronology. The physical forward chronological block from the localized negative end to the positive end is \(B_+ B_-^*\). Its norm is bounded by
\[
                \|B_+ B_-^*\|\le
                     \sqrt{1-c_5(1+L)^{-3}}.               \tag{11}
\]
Indeed for any unit input f, \(x=B_-^*f\in\operatorname{Ran}\mathcal P_0\), \(a=\|x\|\le1\). If \(a^2\le1/2\) the conclusion follows with smaller \(c_5\). Otherwise use \(\psi=x/a\): \(\|B_-\psi\|\ge|\langle f,B_-\psi\rangle|=a\), so \(\Delta_-\le1-a^2\), while \(\|B_+\psi\|^2=1-\Delta_+\). Equation (10) implies
\(1-\|B_+ B_-^* f\|^2=1-a^2+a^2\Delta_+\ge a^2 c_4(1+L)^{-3}\).
This is the claimed exact operator norm estimate for the selected forward chronological product with localizations at every date and the two endpoint total apertures. No growing-time FIO error or conjectural smooth stable manifold regularity has been used.

**Rank and scientific scope.** The center localization consists of product spectral cutoffs to coherent-scale \(D_i\le C_*^2 h\). Its dimension is bounded independently of N by an elementary finite uncertainty argument. For a single endpoint every unit vector in \(1_{D_i\le C_*^2 h}\) has both \(1-\operatorname{Re}U_a\) and \(1-\operatorname{Re}V_a\) expectations ≤\(C_*^2h\). Choose position and momentum bands of centered circle distance ≤\(A/\sqrt N\) around that corner, with fixed large A. On the complement of either band the corresponding cosine defect is at least \(c A^2/N\), so each excluded squared mass is ≤\(C C_*^2/A^2\). Take A so both excluded norms ≤1/4. Thus \(\|P_pP_qv\|\ge1/2\) for every such unit vector. Both band ranks are at most \(O(A\sqrt N)\); the finite Fourier matrix has every entry of modulus \(N^{-1/2}\), so \(\|P_pP_q\|_{\rm HS}^2=\operatorname{rank}(P_p)\operatorname{rank}(P_q)/N=O(A^2)\). Summing the lower bound \(1/4\) over an orthonormal basis of the spectral range bounds its dimension by \(O(A^2)\), fixed. The tensor product range has likewise fixed bounded rank. A growing-rank claim is not needed for (11). Thus this addresses an actual nonpermutation coherent-scale trapped sector, not a positive macro fraction of the six-dimensional relation. The geometry of §2 of the approximant note persists on an open relative subset, but extending (11) to macro neighborhoods or uncontrolled tensor inputs would require local moment monitoring/coverage along many non-periodic trajectories. The nonlinear mismatch of the four actual fixed multipliers is essential in (8), and a bare cat with all multipliers equal gives canceling total commutators. Direct trace significance requires a separate proof that actual higher-tensor excursions hit these local projections at positive enough frequency or a substantially larger family. This theorem gives a rigorously excluded *monitored local sector*, not the unmarked fourth moment or entire total-aperture contraction.



## 5. Anisotropic local radii give genuinely growing full monitored rank

The preceding proof applies to polynomially growing rank of the *entire* initial localized spectral subspace, not just a single packet. Keep the same largest multiplier \(\mu=\mu_1\), \(L\), and \(r_L=C_*\sqrt h\mu^L\) (\(C_*=20\)). Replace each common local radius at step j by
\[
         r_{i,j}=r_L\mu_i^{j-L},\quad 0\le j\le L,
        \qquad P_j=\prod_{i=1}^4 \mathbf 1_{D_i\le r_{i,j}^2}.
\]
In both time directions the spectral localizers at date j are identical. For i=1 this is the original radius r_j. All other radii satisfy \(r_{i,0}\ge C_*\sqrt h\) and tend to zero, since \(L\to\infty\); indeed \(r_{i,0}\asymp h^{\log\mu_i/(2\log\mu)}\), with constants independent of N.

Every one-step estimate in §3 remains valid with the radius of the corresponding factor. In the geometric deterministic error sum use \(\sum_{j=1}^{L}\mu_i^{L-j}(r_{i,j-1}^2+h)\le C(r_L^2+h\mu^L)\); and the discarded piece sum uses the exact equality \(\mu_i^{L-j}r_{i,j}=r_L\). Hence the same endpoint errors, with the same harmless universal bounds on constants, hold in (9). All final radii equal r_L. The initial commutator proof in §4 now has individual covariance errors \(O(r_{i,0}^2+h)=o(1)\); the largest-multiplier coefficient still dominates and the Robertson lower bound is unchanged. Therefore there exists the same positive c (or a smaller fixed constant) such that the actual two-sided monitored block satisfies
\[
                    \|B_+B_-^*\|\le(1-cL^{-3})^{1/2}.
\]
The proof is uniform over **all** vectors in the enlarged full orthogonal initial P_0, including entangled vectors.

Here is an elementary explicit lower bound on rank. On a single factor write r=r_{i,0}; in the physical position basis choose a contiguous cyclic interval of J=\(\lfloor Nr/(2\pi)\rfloor\) sites centered as closely as possible at the position of p_i. These widths satisfy J→∞ and J/N→0. Choose the cyclic coordinate seam away from this interval (multiply by the fixed fibre character on a wrap as necessary). On these sites take the span of the first
\[
                  K_i=\left\lfloor\frac{N r^2}{4\pi^2}\right\rfloor
\]
Dirichlet discrete sine modes, zero outside. Apply the scalar modulation by the physical momentum of p_i, so its momentum-cosine form is the ordinary nearest-neighbor difference form. The finite shift's boundary phase has no effect because the vectors vanish near the seam. For all such vectors of norm one the position term of D_i is at most \(2\pi^2(J/(2N)+2/N)^2\le r^2/4\) eventually, by \(1-\cos x\le x^2/2\). The momentum term equals one half of the squared norm of the ordinary first difference, bounded by one half of the largest selected Dirichlet eigenvalue, hence by
\[
                \frac{\pi^2K_i^2}{2(J+1)^2}\le \frac{r^2}{8}
\]
because J+1≥Nr/(2π). Both forms are positive. Thus the mean of D_i is strictly less than r² on the entire K_i-dimensional subspace; the min-max principle gives \(\operatorname{rank}\mathbf1_{D_i\le r^2}\ge K_i\). Since \(N r_{1,0}^2=C_*^2/(2\pi)>4\pi^2\) and \(r_{i,0}\ge r_{1,0}\), every K_i≥1 and \(K_i\ge N r_{i,0}^2/(8\pi^2)\). Consequently
\[
 \operatorname{rank}P_0\ \ge\ c'\prod_{i=1}^4 N r_{i,0}^2
              \ \ge\ c'' N^{\epsilon_*},
       \qquad \epsilon_*=
               \sum_{i=2}^4\left(1-\frac{\log\mu_i}{\log\mu}\right)>0 .
\]
This exponent may be extremely small at the literal coupling, but strictly positive by the actual distinct multiplier theorem; it is not a finite-size numerical claim. The projector is still concentrated at the selected fixed quadruple; it is not a positive fraction of the whole tensor space. This is an actual growing-rank *monitored* uncertainty gate and complements the larger-rank free-block theorem based on exact local Moser normal coordinates. It supplies neither a capture bound nor a full fourth-moment estimate.
