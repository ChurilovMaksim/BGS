# Exact physical off-diagonal chord current and dual stationary splitting of the sewn word

Companion to 5053821b (loss-phase detector), 17fc293a (actual fixed-order magnetic stationary sewing), and the actual critical relative amplitude and history sewing. This source gives a direct exact signed current in the off-diagonal chord directions, identifies the opposite stationary geometry, and establishes the true short-clock endpoint bound. It does not evaluate the long-clock signed independent-root residual.

## 1. Pure chord perturbation versus broad diagonal absorption

For any Hermitian generator G, define D_M(G)=∂ε∂φ |Tr[(exp((−ε+iφ)G)U)^M]|² at zero. The same cyclic second-order product expansion as 505382 yields

    D_M(G)=2M Im{[Σ_(m=1)^(M−1) Tr(GU^m G U^(M−m))+Tr(G²U^M)] overline(p_M)}. (1)

Unlike P_x, G may be indefinite; (1) is a polynomial directional quadratic form. For independent actual coherent translates v_c,v_d of a normalized physical vector, put A=v_c v_c*, B=v_d v_d*, X=v_d v_c*, H_α=e^(iα) X+e^(−iα)X*. Four-phase averaging of (1) gives

    E_α Tr(H_α U^m H_α U^n)
      =(v_c*U^m v_c)(v_d*U^n v_d)+(v_d*U^m v_d)(v_c*U^n v_c).

The same identity with m=0 handles H_α². Independent center resolution E A=E B=I/N therefore gives exactly

    E_(c,d,α) D_M(H_α) = (4M/N²) Im(A_M overline(p_M)),               (2)

where A_M=Σ_(m=1)^(M−1)p_m p_(M−m). In particular exchange c↔d, α↔−α preserves the two terms, rather than conjugating their phases. If a positive physical absorption port is required, H_α is accessed exclusively through the positive P_{v_c+e^(iα)v_d}=A+B+H_α: phase averaging annihilates its mixed term with A+B by quadraticity, so

    E_α D_M(H_α)=E_α D_M(P_{v_c+e^(iα)v_d})−D_M(A+B).

For independent centers the cross diagonal part of D_M(A+B)−D_M(A)−D_M(B) has exactly zero expectation: each of the two ordered factors Tr(A U^m B U^n), Tr(B U^m A U^n) averages to p_M/N²; the similar one-cycle terms from AB+BA average to p_M/N² each. This yields a strict physical contrast between two off-diagonal chords and ordinary broad diagonal absorption. Replacing the chord response by its diagonal parts would eliminate precisely the desired scalar term, not estimate it. No Gaussian or Haar assumptions are used.

## 2. Exact crossed Weyl twirl

Ordinary Weyl orthogonality and irreducible conjugation twirl supply two different scalar identities (any odd N, all m,n):

    N^-1 Σ_k Tr(W_k U^m) Tr(W_k* U^n) = p_(m+n),             (3)
    N^-1 Σ_k Tr(W_k U^m W_k* U^n) = p_m p_n.                (4)

All k range over one complete N² grid; continued lift signs cancel in each formula. Equation (3) is the original stationary sewing of two marked words into one joined word. Equation (4) is the dual stationary split of a single word with two opposite impulses. It is the chord term in (2) exactly, not a Hilbert–Schmidt replacement: E Tr(H_α U^m H_α U^n)=2N^-3 Σ_k Tr(W_k U^m W_k* U^n). The orientation of the extra target factor overline(p_M) is unchanged.

## 3. Actual dual critical geometry and stability determinant

Use the actual native map F and physical displacement v=Jξ of the ordinary mark W_k (which closes a segment with shift −v in the native convention). For an actual continued root of W_k U^m W_k* U^n, choose a local lift and consecutive positions

    x --F^n--> y --(+v)--> z --F^m--> w --(−v)--> x.

Thus z=y+v, w=x+v, with any continued integer deck choices kept on the local chart. The true two-mark phase envelope is the DIFFERENCE of the two ordinary marked midpoints, because the two covectors have opposite sign. Its derivative in ξ is g=(w+x−y−z)/2=x−y (up to a fixed deck integer; choose contact lifts). A stationary contact g=0 on the torus therefore has y=x, w=z: the actual two segments are independent closed n- and m-roots, respectively, and their connecting physical chord is v=z−x. Conversely any such actual independent root pair determines exactly this stationary translated source with that chord and its continued deck. The connectors are inverse paths along one chord; their ordinary magnetic factors and transports cancel as in the actual inverse-chord sewing, yielding exactly the SUM of the independent root pure actions. Exchanging the chord orientation exchanges the two roots and their clocks, and does NOT change this sum to its negative.

At a stationary pair let A=DF^n(x), B=DF^m(z). The two genuine linearized equations are dz=A dx+dv and B dz=dx+dv. In the actual maintained near-bare hyperbolic cone BA−I is invertible, yielding dx=(BA−I)^−1 (I−B)dv. Since dg=(I−A)dx and dv=Jdξ, the actual stationary Hessian is

    H_split=(I−A)(BA−I)^−1(I−B)J,
    det H_split=det(A−I)det(B−I)/det(BA−I)<0.                         (5)

Symmetry follows from the actual real envelope; the strict negative determinant follows from the maintained expanding positive hyperbolic multipliers of the actual A,B,BA. This is the reciprocal of the two-root sewing Hessian determinant, without assuming A and B commute. Its signature is (1,1), and the two-dimensional stationary magnitude combines with the actual joined corrected positive half-density exactly as

    |det H_split|^-1/2 |det(BA−I)|^-1/2
        = |det(A−I)det(B−I)|^-1/2.                                  (6)

The prefactor in (4) is N^-1 times N² grid density; normalized continuum stationary magnitude N^-1 cancels it. Hence the principal stationary amplitude is exactly the product of the two independent source half-densities, with true relative vertical reset logs and retained marks still required. Those scalar logs differ only at the two connection seams by the actual cyclic exponential graph contraction (the same relative-segment argument as the forward critical sewing); their exp(O(1/N)) factor is relative, not a license to sum absolute root weights. No global discrete dual alias-removal or dual marked signed remainder is assumed here. Formula (4) already identifies the exact complete quantum scalar twirl. The local geometry (5)-(6) shows why the forward real sewing normalization of the *different* arrangement (3) does not impose an orientation sign on (4)'s exceptional scalar. Both arrangements yield real stationary Gaussian signatures, but their independent source vs joined target pure phases are different.

## 4. True native endpoint estimate, remaining signed term

On a fixed proportional M interval, the actual short physical trace bound |p_k|≤Cρ^k for k≤c log N and the actual arc discrepancy O(1/log N) give Σ_(M≤bN)|p_M|²≤C_b N³/log N (positive Fejér bound, see 374f7e). For any K→∞ with Σ_(k≤K)ρ^k=o(log N) and bounded radial weights,

    N^-3 Σ_M w_M Σ_(min(m,M−m)≤K) p_m p_(M−m) overline(p_M)=o(1).

This follows from Cauchy on the shifted proportional clock intervals, each short k contributing O(ρ^k/log N). For instance K=o(loglog N). By (2) the corresponding true short-duration physical chord current is negligible in the aggregate (1/N²)Σ_M (N/M) w_M E D_M(H_α). No estimate of the two-proportional-flight contribution follows. The dual stationary split shows this contribution consists of actual independent primitive ordinary root phases against the independently joined target phase. The hitherto proved forward stationary sewing and the signed local history corrections restore correct phase and amplitude for (3), but do not evaluate this independent-root current of (4). A cancellation for its scalar exceptional part would require an additional native signed estimate, not merely reordering the two chord marks or using the real signature of one stationary Hessian. J₂ and Sine₂ remain open.
