# Actual regular two-step Weyl composition: exact Hessian, signed Planck scaling, thin-window loss

Registered scope: **BGS-TRACE-956**.

Same odd-N zero-character physical model, with the original fixed tau=10^-80. This is a local branch composition theorem, including one explicit actual tracked two-large-wrap chart. It is not a statement that all Weyl entries are on this branch or that a long Heisenberg echo has been evaluated.

## 1. Exact Hessian and sharp regularity criterion

Use [the native local center phase](physical_native_weyl_local_center_phase.md) §§1–3. Thus J(q,p)=(p,-q), A=S^T=[[3,2],[4,3]], L=S^-1=[[3,-4],[-2,3]], JA=LJ, A^T J A=J. The true forward kick is C_tau, and Gamma_x(B)=J[C_tau(x-JB)-C_tau(x)] on coherent raw lifts. For fixed input label B, output label C, and one regular stationary branch, the phase s(B,C) of that actual mesh kernel satisfies

    s_B=X=x-JB/2,       s_C=-Y=-C_tau(x)+JC/2.

Take two such branches. Hold B1,C2 fixed, let Z be the intermediate raw output label divided by N, and put B2=AZ. With H(Z)=s1(B1,Z)+s2(AZ,C2), the exact derivative is H_Z=-Y1+A^T X2=L^-1 x2-y1, where y1=C_tau(x1). The lifts, the integer stationary aliases and the exact fixed endpoint sign on a fixed deck chart are as proved in the earlier note. At a tracked central critical point x2=L y1 exactly for the chosen lifts.

Put P_i=∂_x Gamma_(x_i)(B_i), Q_i=∂_B Gamma_(x_i)(B_i). Each P_i is invertible on its regular branch, and Q_i=J DC_tau(x_i-JB_i)(-J). Differentiating the first branch at fixed B1 gives ∂_Z x1=P1^-1. Differentiating the second branch at fixed C2 gives ∂_(B2) x2=-P2^-1 Q2. Hence

    H_ZZ = -DC_tau(x1)P1^-1 - A^T P2^-1 Q2 A.             (1)

The two midpoint J/2 terms cancel by A^T J A=J. At a tracked critical point the actual two-kick chord map, at fixed B1, is

    C12(x)=Gamma_(L C_tau(x))(A Gamma_x(B1)).

Its center Jacobian P12=P2 L DC_tau(x1)+Q2 A P1 satisfies exactly

    H_ZZ = -A^T P2^-1 P12 P1^-1,
    det H_ZZ = det P12/(det P1 det P2).                    (2)

This gives the sharp criterion: with the two one-step branches regular, a nondegenerate intermediate stationary phase is equivalent to P12 being nonsingular. It neither assumes nor implies regularity on arbitrary longer compositions.

## 2. Explicit matched actual chart, including literal constants

Choose B1=(1/4,0), x1=(1/4,0), Z*=Gamma_x1(B1), x2=L C_tau(x1), B2=A Z*, C2=Gamma_x2(B2). The chart is perfectly tracked by construction. At tau=0, x2=(3/4,-1/2), B2=(3/4,1), the latter congruent to (-1/4,0). The centered source for B1 is (-1/4,0); its bare forward A-lift is B1+(-1,-1). The next bare input A times the centered intermediate is near (3/4,1), distinctly wrapped to near (-1/4,0). Both true wraps persist at the actual literal perturbation and on small fixed neighborhoods. The total kick jumps there are nonzero: the leading q displacement in units tau changes by 1/500 and -7/500 respectively (the sine differences below), with O(tau^2) errors.

Write g and r as in fixed_map_path_model.md. At q=1/4, q+1/2=3/4, r=1 and its first two angular derivatives are 8 and 14; at q=3/4 these instead are -8 and 14. In the first pair p=0 to p=1/4, the change in cos(2 pi p-alpha) is 7/5, in sine is 1/5. In the second pair p=-1/2 to p=1/4, the changes are 1/5 and -7/5; the first coordinate also changes by the integer -1 in the coherent lift, irrelevant to the symbol. Thus the literal Hessian differences of the generator, evaluated at the BARE chart only for the first jet, are (2 pi)^2/500 times

    M1 = [[98,-8],[-8,-7]],       det M1=-750;
    M2 = [[14,-56],[-56,-1]],     det M2=-3150.

No other terms of g enter these differences, since the shifts are vertical modulo the torus. This uses the established forward generator Z_g=(-g_p,g_q)/(2 pi)=-J ∇g/(2 pi), so

    P_i=tau (2 pi/500) M_i+O(tau^2)

with the sign displayed, not its inverse-map sign.

For a deliberately conservative quantitative guard, ||Z_g||<64, ||DZ_g||<478, ||D^2 Z_g||<31831 by the native explicit model estimates. For |t|<=10^-8, ||DC_t-I||<=500 |t|; integrate DZ_g(C_t)DC_t and use the position shift <=64 |t| to get ||DC_t-I-t DZ_g||<=10^7 t^2. The A,L norms are <7, so actual x2 and B2 differ from their bare values by <=448 tau and <=896 tau respectively. The two P_i remainders above are each bounded by 10^9 tau^2. Each R_i=(2 pi/500) M_i has ||R_i^-1||<20, and the elementary Neumann estimate gives ||P_i^-1-tau^-1 R_i^-1||<8·10^11 at the literal tau (or uniformly all sufficiently small positive tau). With the near-identity D C and Q bounds, (1) now has operator remainder <10^16 from its tau^-1 jet.

The exact arithmetic is

    M1^-1 + A^T M2^-1 A = -(1/15750)[[7648,5738],[5738,6028]],
    D_Z^2 H(Z*) = (1/(63 pi tau))[[7648,5738],[5738,6028]] + E,
    ||E||<10^16.

The integer matrix has determinant 13177500, max row sum 13386, and positive diagonal. Hence all actual Hessian eigenvalues at the displayed point lie between 4/tau and 70/tau. Also

    P12=tau (2 pi/500)[[432,-262],[202,168]]+O(tau^2),
    det [[432,-262],[202,168]]=125500.

All these bounds persist on small fixed chart neighborhoods (one may bound tau H_ZZ between 3 and 80 there). Regular one-kick signatures are zero since their Hessian determinants are negative. The intermediate Hessian has signature +2.

## 3. Exact half-density and one localized signed stationary composition

For the pure kick mixed phase Θ(q,p), the true leading plane-wave amplitude is a(q,p)=sqrt(Θ_pq(q,p)). Indeed the positive branch transports a^2 by the continuity equation in the output q with fixed input p; the inverse configuration Jacobian ∂q_in/∂q_out obeys the same equation and has initial value 1. This also follows directly by differentiating the short HJ transport. At a critical point of the (q,p) Weyl pairing phase Φ of the earlier note, let J_+=Θ_pq on the positive shore and J_-=Θ_pq on the negative shore. The Hessian relation there is

    -J P dx=e_p dΦ_q-DC_tau(x_+) e_q dΦ_p.

The coordinate x=(Q_-,p) has Jacobian determinant J_- relative to (q,p). The matrix on the right, with columns e_p and -DC_tau(x_+) e_q, has determinant ∂q_out/∂q_in at fixed positive input p, which is 1/J_+. Thus exactly

    det Φ''=(det P) J_+ J_-.

Its stationary-phase amplitude is a_+ a_-/sqrt(|det Φ''|)=1/sqrt(|det P|), times the appropriate Maslov phase; no unrelated weighting or random phase enters.

To make the scale precise set Λ=N tau, normalized intermediate Z=B1+tau v and normalized final displacement d=(C2-A B1)/tau. The functions Φ_i/tau, in fixed local q,p and (B,d_i) charts where each kick displacement is tau d_i, extend smoothly to tau=0. This follows directly by dividing the affine part and S_tau by tau in the exact phase formula (the action has S_0=0). Their local stationary Hessians divided by tau are uniformly regular by §2 and the exact Hessian relation. The reduced phases s_i/tau and stationary coefficients likewise extend smoothly on compact charts by implicit inversion. Therefore

    Ψ(v)=[s1(B1,B1+tau v)+s2(A B1+tau A v,A B1+tau d)]/tau

has D_v^2 Ψ=tau H_ZZ uniformly positive near v*. The map from the actual curved central ray to nearby outer data has an open chart: at the displayed values ∂vΨ vanishes and its Jacobian in v is invertible, so the intermediate critical point persists with nearby B1,d. This includes actual N-grid outer endpoints sufficiently close in these scaled variables whenever Λ is large; no exact rationality of the displayed centers is assumed.

Choose fixed smooth q,p branch cutoffs equal one near the critical points, and a smooth compact v cutoff χ in a small convex neighborhood of v*, equal one at v*. On this neighborhood the Poisson aliases in the intermediate v sum with lattice step Λ^-1 are nonstationary except zero, since ∇_v Ψ is kept below 1/4 in max norm. For actual finite branches as defined by the exact localized mesh sum, their WKB/Poisson stationary expansion has principal factor Λ^-1 e(Ns_i) tilde b_i, tilde b_i=tau/sqrt(|det P_i|), and smoothly expandable corrections in powers of Λ^-1. Constants can be taken uniform over a fixed sufficiently small positive tau range and compact normalized outer charts as just described. Indeed short-time WKB has uniform fixed-order N^-j remainders on the compact time interval, noncentral q,p aliases are suppressed at frequency N, and N^-j=tau^j Λ^-j. Expand the branches through Λ^-2 and retain the smooth corrections: they too gain a Λ^-1 in the intermediate normalized stationary integral; the absolute product error from O(Λ^-3) entry remainders is O(Λ^-2) because the support has O(Λ^2) intermediate grid labels. Consequently the **signed** composed branch is

    sum_Z χ(v) T2^branch(C2,AZ) T1^branch(Z,B1)
      = i χ(v*) e(N H(Z*)) / (N sqrt(det P12)) + O((N tau)^-2).    (3)

A fixed unit real deck sign multiplies both sides when returning coherently lifted endpoint labels to centered ones. In (3) the single-kick Maslov factors are 1 and the intermediate one is i. The two one-step principal factors and the stationary determinant reduce exactly by (2). In the explicit chart the leading modulus is (approximately 0.2246)/(tau N), with formula 500/(2 pi sqrt(125500)) for the tau→0 leading constant. This is a finite original-matrix local asymptotic as N tau→infinity, not a perturbative extrapolation for the earlier finite N with N tau small. The entire signed N^-1 scaling is obtained by actual composition rather than counting plausible center codes.

## 4. Explicit nonzero Planck annulus and a thin branchwise-tracking obstruction

The coherent intermediate scale in the **normalized Weyl label** Z is sqrt(tau/N). In fact fix a smooth compactly supported ψ on R^2, put W=sqrt(N/tau)(Z-Z*) and replace χ by ψ(W) near the same regular chart. Use the shifted W grid, mesh Λ^-1/2. Uniform Taylor gives

    N[H(Z)-H(Z*)] = (1/2) W^T (tau H_ZZ(Z*)) W + O(Λ^-1/2)

on this compact W support; amplitudes also vary by O(Λ^-1/2). Elementary shifted Riemann sums plus the uniform one-step expansion yield

    sum_Z ψ(W) T2^branch T1^branch
      = e(NH(Z*)) (tilde b1 tilde b2/Λ)
        integral ψ(w) e((1/2)w^T(tau H_ZZ(Z*))w) dw + O(Λ^-3/2),    (4)

where the positive tilde b_i are at the critical point, and the same fixed deck sign is understood. This gives a concrete nonzero signed annulus: choose ψ>=0, not identically zero, supported 1/100<|w|<1/50. With tau H_ZZ<=80, the demodulated real integral is at least cos(.032 pi) times integral ψ, strictly positive. Formula (4) uses no cancellation across different stationary branches.

Contrast this with a branchwise center tracking window delta_N=N^-1+eta, eta<1/2, or a nearby exact mesh condition implying d(x2-L y1,Z^2)<=C_tau delta_N on the chosen branch. On the fixed chart the control D^2 H>=c/tau and the integer alias chosen as zero imply by the mean value inequality that every such Z is within O_tau(delta_N) of Z*. There are O_tau(N^(2eta)) intermediate grid points; each pair of localized one-kick branch amplitudes is O_tau(N^-2). Even arbitrary additional masks of bounded modulus inside this window therefore have total O_tau(N^(2eta-2))=o(N^-1). In contrast (3) has nonzero order N^-1 for fixed tau, and the Planck annulus (4) lies fully outside this window for all large N. This is a genuine literal two-step obstruction to recovering this coherent branch using only thin center tracking. It is not an assertion that the full multibranch existential mask of the other theorem equals the branchwise window, and does not compare the total echo to a random model.



The exact finite control derives both angular Hessian matrices from the literal ordinary midpoint Fourier coefficients and checks the rational determinant and annular phase-sector inequality. This is independent of the analytic stationary-phase argument.


## 5. Excluding the ENTIRE existential two-consecutive-wrap mask on the annulus

This qualitative generic refinement removes the possible alternative-mesh-center ambiguity for the two-step event, not for longer spans. Hold the displayed B1 at a fixed real value. The original FULL torus map

    F_B(x)=Gamma_(L C_tau(x))(A Gamma_x(B))

has invertible derivative in the explicit tracked chart by §2. Its local image is open. By Sard choose C2 arbitrarily close to the displayed value in that image that is a regular value of this FULL map, so other remote preimages are not silently excluded. The whole fiber is now finite, all preimages simple, and persists as a finite union of smooth inverse branches for nearby outer B,C2. More explicitly take disjoint neighborhoods of the finitely many exact preimages, use the inverse function theorem with the external B parameter in each, and use compactness on the complement to get a positive uniform lower bound for the distance of its image from C2. In these neighborhoods inverse Lipschitz bounds are uniform over nearby outer data.

Let delta=N^(-1+eta), eta<1/2, and consider the broadest graph-and-tracking condition of two consecutive LARGE wraps in the graph-tracking theorem. Given an intermediate Z, suppose ANY a1,a2 on the center mesh satisfy the two graph tolerances and d(a2,L C_tau(a1))<=C_* Lambda_Lip delta. No derivative regularity of these two candidate mesh centers is assumed here. Since d(Z,Gamma_a1(B))<=delta and d(C2,Gamma_a2(AZ))<=delta, Lipschitz bounds first in B then in x give d(F_B(a1),C2)<=C_tau delta. By the regular-value argument, a1 is within O_tau(delta) of some exact preimage x_j(B,C2), and the admissible Z is within O_tau(delta) of Gamma_(x_j)(B). Thus the entire existential two-step mask is contained in finitely many thin disks of intermediate labels, without any preferred-center rule or sheet selection.

Take N-grid outer endpoints approximating the chosen real pair B,C2 to O(1/N) in raw normalized coordinates. The chosen stationary branch and its Planck-annulus theorem persist. Each alternative exact intermediate disk center either differs from our chosen limiting Z* by a positive fixed distance, or coincides in the limit and differs from the selected N-dependent Z* by O_tau(1/N), since there are finitely many smooth inverse branches. Hence none of these disks meets the shrinking annulus of (4), for all large N, since both delta and 1/N are o(sqrt(tau/N)) at the literal tau. Its nonzero LOCAL single-branch subtotal is therefore wholly outside even the full existential two-consecutive-wrap tracking mask, not just outside a chosen preimage branch's tracking window. This does not claim that summing OTHER stationary branch amplitudes over this annulus could not cancel the localized subtotal.
