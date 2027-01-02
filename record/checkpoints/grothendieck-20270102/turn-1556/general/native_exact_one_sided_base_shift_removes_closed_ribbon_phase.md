# Exact one-sided central-base displacement removes the closed-ribbon phase; separated-time corrected-equilibrium identity

**Native classical identity plus exact corrected-equilibrium transformation; no finite-grid cancellation claimed.** Retain TRACE1250's actual plus-oriented phase, its true full Gibbs/quantum correction, even m=2t, q=lambda^-m, same literal physical map in forward S chronology. Write a=-P_s n mod lattice, and c= -q P_s n/(1−q), a tiny signed pure stable vector in central bare coordinates, with n allowed to exceed sqrt N as long as |n|lambda^-t is small. Let \(\phi_n(z)\) be the actual infinite classical relative phase in turns, modulo 1 (including Q∞ and omega(z,n)), and \(\phi^{fin}_{m,n}(z)\) the actual finite classical relative phase in TRACE1250 eq(5). Then on every z in G_m,
\[
 \exp(2\pi iN\phi^{fin}_{m,n}(z))=\exp(2\pi i N\phi_n(z+c)).
 	ag{1}
\]
The same identity holds for the continuously corrected equilibrium phase formed by multiplying the infinite phase at central z by the exact closed-ribbon correction at K(S^-t z) of 80431a7e, since the base transport argument below does not need periodicity beyond the original identification of finite phase on G_m. Thus no local derivative of a cut-base correction may be combined with the central-base homoclinic derivative without this time transport.

For super-square-root radius |n|<=R=N^.55, m/L→2, replace c by the exactly homoclinic \(\delta=-qP_sn=a(S^m n)\). The extra phase costs O(N^-1.8) uniformly in n, by the mixed thin area estimate of 5c8b968d §2, independent of its later coordinate mismatch. In the exact corrected equilibrium integral, after this replacement, change bare variable z'=z+delta. Writing p=p_h, theta=theta_h, A_n=TRACE1250(4) applied to 1, the result is
\[
 \int A_n(z')\exp\left(\tfrac12[C_p(z',-\delta)+C_p(z'+a,-\delta)]\right)
 \exp\left(i[C_\theta(z'+a,-\delta)-C_\theta(z',-\delta)]\right)d\nu_h(z') + O(N^{-1.8}).\tag{2}
\]
This is a separated-time homoclinic correlation, not an unweighted Haar coefficient. The exact mean of A_n is zero but the additional weights need not be close to one.

## Proof of (1)
At central base z, put X=K(z). The cut base of 80431 is K(S^-t z). Its signed small rectangle has bare sides U=lambda^-t P_u n and S_*=-lambda^-t P_s n/(1−q). Transport that true rectangle by the actual symplectic F^t in forward S chronology; its oriented area is unchanged, and the transported physical boundary is the K-image of the bare rectangle at z with sides U0=P_u n and c=-qP_s n/(1−q). This may be a long thin lifted rectangle but its curvature integral is exact by area preservation (equivariant deck lift, no resetting of phases). The prequantum sign in TRACE1250's convention is minus its oriented area: check at zero kick,
\[
 Q_m(a_m(n))-Q_\infty(n)=q\omega(P_u n,P_s n)/(1-q)=-\omega(U_0,c).
\]
The odd half-refinement −n_qn_p/2 cancels, and common lift orientation is the same at literal kick. In particular no second bare self-phase is to be added to this area.

The full classical homoclinic phase can equivalently be defined by the exact relative parallel transports using one stable and one unstable connector from K(z) to K(z+a), with their actual deck. This is the physical connector identity identified in the independent 80431 review (compare fixed-n periodicized phases on dense sequences of longer even periodic groups; uniform contraction of tails gives the same continuous limit as TRACE1250(2),(5)). Moving the base z to z+c along the pure bare stable leaf moves both ends of the stable connector along the SAME stable leaves; its relative transport changes by its two terminal segments. The two unstable connectors at z and z+c are K-images of the parallel bare long U0 arcs. The terminal stable segments and these two unstable paths are exactly the long thin rectangle just described. The connection covariance and retracing along the same stable leaf cancel every other endpoint segment. By local (or lifted tiled) Stokes, \(\phi_n(z+c)-\phi_n(z)=-\operatorname{Area}_{or}(\mathrm{Rect}_{Kz}(U_0,c))\) in the orientation of TRACE1250; this is a finite area identity, not an infinitesimal derivative. Same sign can be checked directly on bare carrier omega(c,n). Together with exact ribbon comparison this proves (1).

The replacement c→δ can be made in the cut frame, where sides are both small: it changes only one side by extra relative thickness O(q). The true normalized coordinate changes Hölder beta in bare coordinate; one axis length O((lambda^-t R)^beta), the extra other axis thickness O((q lambda^-t R)^beta). Its area times N is O(N q^(2beta) R^(2beta)), O(N^-1.8) at the stated scales. Hence phase factor error uniform, and its integral multiplied by |A_n| costs no further factor since ∫|A_n| dν_h=∫sqrt(R_{-a})dν_h≤1 by exact RN and Cauchy.

## Proof of (2) and exact representation form
Translation of equilibrium by δ has density exp(C_p(z',−δ)) by TRACE1250(3). The additive cocycle identities give, for either f,
\[
 C_f(z'-\delta,a)=C_f(z',a)+C_f(z'+a,-\delta)-C_f(z',-\delta).
\]
Insert into the modulus and Gaussian phase; the Jacobian contributes +C_p(z',−δ), giving exact formula (2). Equivalently define
\[
 g_\delta(z)=\exp(i C_\theta(z,-\delta))\exp(C_p(z,-\delta)/2).
\]
It has L²(ν_h) norm one by RN. Then (2)'s main term is the exact matrix coefficient
\[
   \langle\mathcal U_n g_\delta,g_\delta\rangle,\qquad
 g_\delta(z)=g_a(S^{-m}z).
\]
TRACE1250's covariance U_S mathcal U_n U_S^-1=mathcal U_{S^-1 n} gives equivalently \(\langle \mathcal U_{S^{-m} n} g_a,g_a\rangle\) (for U_S f=f circ S, conjugate by U_S^m). This identity is in the actual h-dependent Hilbert representation, not an area approximation. All scales are fixed before converting the Haar spectral-type theorem; Riemann–Lebesgue for fixed g and fixed N gives no needed uniform rate at varying n,N. The g_a vector is not constant and no diagonal Haar orthogonality has been silently applied to it. The formula suggests a separated-time estimate using exact physical weights, but the critical high-frequency carrier and homoclinic window lengths remain essential.

For the centered classical derivative formulas, note the index transforms as \(n\mapsto S^{-t}n\) at the cut. In central coordinates, the long thin rectangle derivative in s combines with the original phase to give the long unstable ribbon derivative evaluated at shifted stable coordinate times its actual holonomy derivative; in u only endpoint tiny stable ribbons occur. This is the same geometric identity as (1). In cut coordinates, one homoclinic displacement component is tiny, the other very long. It is not a two-long-wave estimate in the two different coordinates simultaneously.

**Boundary.** On the finite periodic group, translation by c generally does not preserve G_m; δ gives a shifted coset, not the original weighted grid. The quasi-invariance in (2) is specifically of infinite Gibbs equilibrium, not the finite positive periodic law. Neither (1) nor (2) bounds the finite-grid alias harmonics or the full zero-character energy. At radii >>sqrt N, their actual weighted signed aggregate remains open.
