# Actual noncommuting smooth tensor trap constraints and exact conditional quantum sandwich criterion

**Registry:** BGS-TRACE-1261.

**Geometric theorem and exact conditional quantum criterion, not the full aperture contraction.** The actual conjugacy-defined 6D parallelogram relation is genuinely trapped in the \(O(\tau)\) physical total-chord aperture for all times, and includes nonpermutation configurations. However its smooth finite-time stable/unstable coordinate approximants do **not** form the commuting total constraints of the bare cat: their Poisson bracket is nonzero at an explicit actual nonpermutation trapped fixed quadruple, and on an open subset of the relation for any sufficiently large finite approximation length. The nonlinearity mechanism is the distinct actual fixed-point multipliers, not a genericity assumption. Moreover an exact operator Robertson estimate makes this observation a quantitative sufficient criterion for uniform contraction of a two-end low-total aperture sandwich microlocalized near such a quadruple, if its actual evolved commutator has the predicted localized lower bound at a logarithmically growing block. The latter Heisenberg/Ehrenfest commutator bound is not claimed here; the criterion identifies a precise new noncommuting relative-label gate that can be tested or attacked microlocally. No inference from Haar-typical geometric visits to every quantum state is made.

## 1. Actual trapped relation and smooth finite-time bare coordinate approximants

Use the literal classical forward stationary map \(G=\chi S\chi^{-1}\) on the physical torus (equivalently the inverse of the actual path-map orientation in the maintained W4–W5 physical homoclinic proof), \(S=(3,4;2,3)\), \(\lambda=3+2\sqrt2\), actual structural conjugacy \(\chi\) homotopic and uniformly close to I. Fix real lifts
\[
 \widetilde\chi(z)=z+u(z),\quad
 \widetilde G\,\widetilde\chi(z)=\widetilde\chi(Sz),
 \quad \|u\|_\infty\le C\tau,
\]
where u is periodic. Choose the lift of G fixing 0 (the literal fixed rails below), which gives the exact lift covariance by continuity, and the corresponding lift of χ fixing 0. Write \(\epsilon=(1,-1,1,-1)\). The actual tensor product phase-space symplectic form is the alternating \(\Omega_4=\sum_i\epsilon_i\omega_i\), because two adjoint copies each have one forward and one conjugate factor. Define the actual trapped relation
\[
 \mathcal R_\chi=\{(x_i)_{i=1}^4:\ x_i=\chi(z_i),\
                    z_1-z_2+z_3-z_4=0\pmod{\mathbb Z^2}\}.
\]
It is parametrized homeomorphically by three bare torus coordinates, invariant by \(G^{\times4}\), and contains every exact permutation cancellation but many additional quadruples. In the actual physical total chord its distance to zero at every integer date is at most \(4C\tau\), directly from \(\sum_i\epsilon_i S^j z_i=0\) modulo integers and periodic corrections u. Thus a bare equality or low-total aperture alone does not imply a permutation pairing.

Take the fixed real unstable/stable row covectors \(\ell_u,\ell_s\) of S, normalized so that
\(\ell_u S=\lambda\ell_u,\ \ell_s S=\lambda^{-1}\ell_s,\ \det(\ell_u,\ell_s)=1\) (rescale and choose a sign). For positive integer L introduce smooth real lift coordinates
\[
 f_L^u(x)=\lambda^{-L}\ell_u\widetilde G^L(x),\qquad
 f_L^s(x)=\lambda^{-L}\ell_s\widetilde G^{-L}(x).
\]
Their derivatives are globally periodic; at an integer lift change x↦x+n they change by the constants \(\ell_u n,\ell_s n\). They approximate the exact bare conjugacy coordinates uniformly:
\[
 f_L^u(\chi z)=\ell_u z+\lambda^{-L}\ell_u u(S^Lz),\qquad
 f_L^s(\chi z)=\ell_s z+\lambda^{-L}\ell_s u(S^{-L}z).
                                                               \tag{1}
\]
On \(\mathcal R_\chi\) choose lifts of the z_i with exact signed sum zero (change one lift by an integer), and use corresponding physical lifts. Then both signed sums \(A_L=\sum_i\epsilon_i f_L^u(x_i)\), \(B_L=\sum_i\epsilon_i f_L^s(x_i)\) obey
\[
                   |A_L|+|B_L|\le C'\tau\lambda^{-L}.       \tag{2}
\]
Unlike the original fixed-width physical total chord, these smooth finite-time constraints shrink exponentially with L. Their local real lifts and their derivative brackets are independent of the allowed integer representative changes.

The one-point Jacobian \(J_L(x)=\{f_L^u,f_L^s\}(x)=\det(Df_L^u,Df_L^s)\) is real analytic periodic. With the alternating product symplectic form, the two total constraints have bracket
\[
                     \{A_L,B_L\}_{\Omega_4}=\sum_i\epsilon_i J_L(x_i).
                                                               \tag{3}
\]
Indeed the two signed factors and the inverse sign in each product Poisson bracket multiply to one \(\epsilon_i\), not to one globally.

## 2. Explicit actual nonpermutation trapped fixed point where this bracket is nonzero

Use the exact four fixed points and multipliers in actual_hamiltonian_delay_finite_exceptions.md §1. In radians, on the two rails u=0,π the full \(dg\) is zero, so the four points \(p=(u,p_{\rm mom})\in\{0,\pi\}^2\) are fixed by the exact kick and by the cat (S≡I mod2). Their Taylor quadratic coefficients in the u coordinate are \(H_i\) (the raw Hessian entry is twice the coefficient in the quadratic convention); upper-rail coefficients \(-19.6+.01 h(p_{\rm mom})\), lower-rail coefficients \(24.6+.49h(p_{\rm mom})\), \(h(p_{\rm mom})=-.6\cos p_{\rm mom}+.8\sin p_{\rm mom}\). Thus the four values \(-19.606,-19.594,24.306,24.894\) are distinct exactly. In the inverse physical orientation the derivative trace is \(6-4\kappa H_i\) with fixed \(\kappa>0\) proportional to the literal \(\tau\), absorbing the factor of two according to the already audited Taylor-coefficient convention; the forward map has the same trace/eigenvalues. All unstable multipliers \(\mu_i>1\) are distinct, with unique maximum at (0,0). They are exact actual multipliers, not first-order numerical estimates. The four actual fixed points agree with their bare counterparts (χ identifies them by its small sup displacement and the total count of four fixed points).

Choose the **distinct four-point** quadruple in turn coordinates
\[
   z_1=x_1=(0,0),\quad z_2=x_2=(0,1/2),\quad
   z_3=x_3=(1/2,1/2),\quad z_4=x_4=(1/2,0).
\]
It is a nonpermutation point of \(\mathcal R_\chi\), since \(z_1+z_3=z_2+z_4\) exactly and the unordered pairs are disjoint. Label each actual fixed derivative matrix \(M_i=DG(x_i)\) and its eigenprojections \(P_{u,i},P_{s,i}\). They are uniformly close to the bare projections by the near-linear derivative and fixed spectral separation. Thus at x_i
\[
 \begin{split}
 D f_L^u &=\lambda^{-L}
           (\mu_i^L\ell_u P_{u,i}+\mu_i^{-L}\ell_u P_{s,i}),\\
 D f_L^s &=\lambda^{-L}
           (\mu_i^L\ell_s P_{s,i}+\mu_i^{-L}\ell_s P_{u,i}).
 \end{split}
\]
Taking the determinant, the cross terms vanish identically since either two row covectors belong to the same one-dimensional eigencovector line. This gives
\[
 J_L(x_i)=\lambda^{-2L}(c_i\mu_i^{2L}+d_i\mu_i^{-2L}),
 \quad c_i=\det(\ell_uP_{u,i},\ell_sP_{s,i})=1+O(\tau)>0,     \tag{4}
\]
with \(d_i=\det(\ell_uP_{s,i},\ell_sP_{u,i})=O(\tau^2)\); the latter smallness is not needed. Since \(\epsilon_1=1\) and \(\mu_1\) is uniquely largest, for every sufficiently large fixed L,
\[
 \{A_L,B_L\}_{\Omega_4}(x_1,x_2,x_3,x_4)
                    \ge c(\mu_1/\lambda)^{2L}>0.            \tag{5}
\]
Indeed divide the signed sum by \((\mu_1/\lambda)^{2L}\); all other distinct ratios exponentially tend to zero, and the limit is \(c_1>0\). The onset can be astronomically late because the actual τ is tiny. This is a rigorous physical point, not a claim of uniform brackets at all trapped configurations.

More generally \(J_L\) is nonconstant for every sufficiently large L from (4). If (3) vanished on all of \(\mathcal R_\chi\), the continuous function \(f(z)=J_L(\chi z)\) would satisfy
\(f(z)+f(z+a+b)=f(z+a)+f(z+b)\) for all z,a,b on the bare torus. Taking z=0 implies \(f-f(0)\) is continuous additive into \(\mathbb R\), thus zero since the torus is compact, contrary to the distinct values. Hence the noncommutation is intrinsic to the actual nonlinear relation and not a coordinate artefact localized to a choice of fixed-point lifts.

For any one sufficiently large fixed L, the strict bracket gate (5) persists on an open subset of the relation by continuity. The measure on \(\mathcal R_\chi\) obtained from Haar on the three independent bare label coordinates is invariant and mixing under \(G^{\times4}\), because it is conjugate to \(S^{\times3}\). Its typical orbit meets this gate infinitely often. In fact the probability (under this **specified Haar-induced relation measure**) of avoiding a smaller fixed open gate over M consecutive dates is \(O(e^{-c_L M})\): choose a nonempty finite symbolic cylinder inside its preimage under the product of the fixed mixing cat Markov codings, and apply the fixed admissible-word avoidance bound for the product Haar Gibbs measure as in weighted_periodic_equidistribution.md §4. This does not assert such visits for arbitrary invariant measures or singular quantum states on the trapped set.

## 3. Exact quantum test: a noncommuting two-end aperture sandwich criterion

Use the Hilbert space of the genuine two-copy adjoint \(Q_N=\operatorname{Ad}(U_N)^{\otimes2}\), normalized HS Weyl basis on each copy, viewed as four endpoint factors with the alternating symplectic signs above. The physical phase-space chord of a Weyl label w is \(-Jw/N\) in the chosen convention (or its consistent global sign); the total physical chord is the corresponding sum for w₁+w₂ modulo integers. A real periodic function of this total chord quantizes **exactly** to the diagonal Weyl-label multiplier with that function evaluated at the total residue. One checks this first for a character by the exact Weyl conjugation law on both copies, and then by Fourier expansion for a smooth function. Equivalently, the four factor character is left multiplication by a Weyl on each positive leg and right multiplication on each negative leg, with the usual commuting tensor factors.

Choose fixed smooth real periodic functions of the total chord \(Z\in\mathbb T^2\), \(g_u(Z),g_s(Z)\), agreeing with \(\ell_u Z,\ell_s Z\) in a fixed centered near-zero box, and bounded globally. Let their exact diagonal multipliers be \(M_u,M_s\), and let \(P_R\) denote the actual physical finite total Weyl residue aperture of the higher-tensor problem, \(R_N\le C_R \tau N\). For the literal tiny τ and fixed \(C_R\) such that this aperture is within the chosen near-zero box,
\[
            \|M_a P_R\|\le C \tau,\quad \|M_a\|\le C,
                           \qquad a=u,s.                   \tag{6}
\]
Here and below C can depend on the fixed aperture constant. Define the exact selfadjoint two-end observables
\[
 \widehat A_{N,L}=\lambda^{-L}Q_N^{-L} M_u Q_N^L,\qquad
 \widehat B_{N,L}=\lambda^{-L}Q_N^{L} M_s Q_N^{-L}.          \tag{7}
\]
The Egorov orientation is chosen so that the corresponding principal symbols on the four factor endpoint space at fixed L are \(A_L,B_L\) on the local neighborhood where both total chords at times \(+L,-L\) are in the near-zero box. If the convention for \(Q_N\) pulls the opposite direction, exchange the signs of L in (7) and the analogous survival times, leaving the criterion unchanged. Equation (7) is an exact finite quantum construction; no growing-time Egorov approximation is used to define it. For any unit test vector ψ put
\[
   a_+=\|(I-P_R)Q_N^L\psi\|,\qquad
   a_-=\|(I-P_R)Q_N^{-L}\psi\|.
\]
By unitarity and (6),
\[
 \|\widehat A_{N,L}\psi\|\le C\lambda^{-L}(\tau+a_+),\quad
 \|\widehat B_{N,L}\psi\|\le C\lambda^{-L}(\tau+a_-).        \tag{8}
\]
Thus the **exact operator** uncertainty tradeoff is
\[
  |\langle i^{-1}[\widehat A_{N,L},\widehat B_{N,L}]\psi,\psi\rangle|
         \le 2C^2\lambda^{-2L}(\tau+a_+)(\tau+a_-).        \tag{9}
\]
This follows immediately by selfadjointness and Cauchy–Schwarz. It holds at arbitrary L and N; it does not require replacing exact quantum conjugation by its principal symbol.

For a genuinely testable sufficient condition, suppose a microlocal orthogonal projector \(\mathcal P_{N,L}\) in the four-endpoint tensor space satisfies the signed actual commutator lower bound
\[
 \mathcal P_{N,L}\,i^{-1}[\widehat A_{N,L},\widehat B_{N,L}]\,
        \mathcal P_{N,L}
      \ \succeq\ c_0 h(\mu_1/\lambda)^{2L}\mathcal P_{N,L},
                     \qquad h=(2\pi N)^{-1}.              \tag{10}
\]
Reverse the order of the two observables if the Poisson sign convention is opposite. At the fixed quadruple in §2, (5) gives exactly this principal-symbol candidate, with positive c0. This is a specific finite operator commutator criterion, not an assumed mixing property. If (10) holds for a sequence \(L=L_N\) with \(h\mu_1^{2L}\ge c_1>0\) and \(\tau<\sqrt{c_0c_1/(8C^2)}\) after fixing the constants, then (9) forces
\[
       \max(a_+,a_-)\ge d_0:=
                       \sqrt{c_0c_1/(2C^2)}-\tau>0
                 \quad \text{for every unit }\psi\in\operatorname{Ran}\mathcal P_{N,L}.
                                                               \tag{11}
\]
Constants may be weakened so \(d_0\le1\). In particular a uniform strict contraction of the exact **two-end** projected sandwich follows:
\[
       \|P_R Q_N^L\mathcal P_{N,L} Q_N^L P_R\|
                       \le \sqrt{1-\eta_0}<1,              \tag{12}
\]
for some fixed \(\eta_0>0\) depending on \(d_0\), but not N. To see this rigorously, for any input unit vector in \(\operatorname{Ran}P_R\) set \(\psi_0=\mathcal P_{N,L}Q_N^L f\). If \(\|\psi_0\|^2\le1-\eta\), the product norm bound follows. Otherwise \(\psi=\psi_0/\|\psi_0\|\) satisfies
\(a_-\le\sqrt\eta/\sqrt{1-\eta}\), since \(Q_N^{-L}\psi_0=f+Q_N^{-L}(\mathcal P-I)Q_N^Lf\) and f belongs to \(P_R\). Choose fixed \(\eta>0\) small so this is <d0. Then (11) forces \(a_+\ge d_0\), and applying the final P_R costs at least \(d_0^2\) of the squared norm of the unit-test forward output. Taking \(\eta_0=\min(\eta,d_0^2)\) proves (12). This is exact conditional contraction even with arbitrary coherent relative excursions between the two endpoints. It does not presuppose return to exact total-zero at intermediate dates.

**What can and cannot presently be checked for (10).** At any fixed L, fixed-size microlocal perturbations near the explicit quadruple in §2 have positive bracket of their principal symbols by fixed-time Egorov and the ordinary Weyl commutator. With a slightly smaller fixed smooth localization inside that region, the symbol-level sign yields positive expectation by positivity of the usual semiclassical anti-Wick limit, with \(o(h)\) commutator remainder; this establishes the fixed-L version on such microlocalized sequences. But at fixed L, \(h\mu_1^{2L}\to0\), below fixed \(\tau^2\); (11) is useful only when \(L\) grows on the logarithmic scale \(\log N/(2\log\mu_1)\) up to constants. The required **uniform localized** commutator lower bound at that scale is not a consequence of fixed-time Egorov. In addition verifying a family of actual orthogonal physical localization projectors or replacing them by controlled microlocal cutoffs, with coverage of surviving tensor mass, is still open. Do not infer it from derivative convergence of χ or from (5) alone. The near-fixed local multiplier calculation suggests attacking (10) by exact Heisenberg evolution of the total coordinate multipliers (7), or by an appropriate finite-time FIO normal form at the four distinct hyperbolic fixed points. The physical noncommutation, its quantitative scale, and exact sandwich consequence are established; its needed logarithmic quantum estimate and extension across all nonpermutation channels remain open.
