# Second-order agreement on two Weyl generators forces weak microscopic spectral equivalence

This is a positive complement to the Planck-norm doublet obstruction, for the literal fixed native torus family U_N. Let C_N be any unitaries on the same odd-dimensional torus spaces, not necessarily sharing the eigenbasis or the exact determinant. Let W_{e_1,N}, W_{e_2,N} be the two basic ordinary integer-lift Weyl generators. Assume only
  || C_N^* W_{e_i,N} C_N - U_N^* W_{e_i,N} U_N ||_{2,N}
       <= K N^-2,   i=1,2,                                         (1)
with fixed K and normalized Hilbert--Schmidt norm. Then the original spectra of C_N and U_N have identical weak common-origin local subsequential laws, in the following strong sense: after a scalar rotation (irrelevant to the uniform common origin), they admit a label matching with mean shortest unfolded displacement tending to zero. The statement uses the actual U_N's qualitative fixed-time Egorov and classical area ergodicity, but no microscopic eigenvalue estimates, no continuum randomization and no shared eigenbasis hypothesis. In particular any other quantization of exactly the same classical map whose two generator Egorov errors are O(N^-2) in normalized HS has the same weak microscopic law, since this native finite-kick Weyl quantization itself has that order for fixed smooth tests by the exact sine expansion. O(N^-1) one-step Egorov can be insufficient by the separate Planck-order near-doublet construction. We make no assertion about the intermediate optimal error rate or uncensored factorial moments.

## 1. Exact Weyl gradient gives a microscopic phase generator compact in normalized HS Fourier space

Put D=C U^*. Conjugating the difference in (1) by U shows ||[W_{e_i},D]||_{2,N}<=K N^-2. Expand D in the normalized-HS orthonormal ordinary Weyl basis with centered labels u in {-(N-1)/2,...,(N-1)/2}^2. The exact Weyl commutation phase and orthogonality give
  ||[W_{e_i},D]||_{2,N}² =
       sum_u 4 sin²(pi Omega(e_i,u)/N) |Dhat(u)|².
The symplectic pairings with e_1,e_2 are the two coordinates up to sign. On centered representatives, |sin(pi u_i/N)|>=2|u_i|/N, and ordinary wrap signs have modulus one. Hence
  sum_{u != 0}|u|² |Dhat(u)|² <= K' N^-2.                           (2)
In particular ||D-tr_N(D) I||_{2,N}<=K''/N. Since D is unitary, 1-|tr_N D|² equals this squared centered norm exactly. For all large N take the scalar z=(tr_N D)/|tr_N D|. Then
  ||E-I||_{2,N}=O(N^-1), ||E-I||op=O(N^-1/2),  E=conj(z)D,
and tr_N E is real. The op bound follows from ordinary HS norm dominating op norm.

Define the selfadjoint H_N=(N/(2i))(E-E^*), with trace zero. The adjoint of the ordinary Weyl basis changes label u to -u, so (2) gives
  sum_{u != 0}|u|² |Hhat_N(u)|² <= C,    tr_N H_N=0.               (3)
In particular H_N has uniformly bounded normalized HS norm and its projection onto |u|_infty>R has norm <=C/R, uniformly in N. Denote by H_{N,R} the symmetric centered Fourier truncation to |u|_infty<=R, selfadjoint, trace zero and uniformly op bounded for each fixed R (finite absolute coefficient sum and unit Weyl norms).

The microscopic phase approximation is
  || exp(iH_N/N)-E ||_{2,N}=O(N^-3/2).                             (4)
Indeed H_N/N=Im(E) and E is unitary, hence both matrices diagonalize in the same basis. For each eigenvalue e^{it} of E with principal angle uniformly o(1), |e^{i sin t}-e^{it}|<=|sin t-t|<=C|e^{it}-1|² (one can also use its cubic bound). Squaring and summing gives (4) from ||E-I||op||E-I||_{2,N}. Duhamel for selfadjoint exponents gives
  || exp(iH_N/N)-exp(iH_{N,R}/N)||_{2,N}<= C/(NR).                 (5)
Combining, the normalized HS distance between z^-1 C and V_{N,R}(1)=exp(i H_{N,R}/N)U is at most O(N^-3/2)+C/(NR).

For normal unitaries A,B, spectral label matching with sum of squared chord distances at most ||A-B||HS² follows directly by expanding that distance in their two eigenbases: the weights |<e_i,f_j>|² form a doubly stochastic matrix, so a permutation costs no more. Shortest unfolded distances s_j then obey
  N^-1 sum_j s_j <= C N ||A-B||_{2,N}.                            (6)
The bound follows from the angle-chord inequality and Cauchy--Schwarz; the factor N is the unfolded scale. Equations (4)-(6) imply that the scalar-rotated original C and V_{N,R}(1) have a matching with mean unfolded displacement <=C/R+o(1).

## 2. Interpolated quantum ergodicity kills the centered phase drift

Fix R, and put V(t)=exp(it H_{N,R}/N)U, 0<=t<=1. Since H_{N,R} is uniformly op bounded, V(t)-U=O_R(N^-1) in op uniformly in t. For every fixed finite date and fixed smooth test a, qualitative Egorov for U transfers uniformly in t by a telescope. We only need the following uniform mean-square diagonal bound for the actual H_{N,R} along this path:
  sup_{t in [0,1]} sup_{orthonormal eigenbasis (v_j) of V(t)}
        N^-1 sum_j |<v_j,H_{N,R}v_j>|²  -> 0.                     (7)
To prove it, for any integer L define the operator average B_{N,L}(t)=L^-1 sum_{l=0}^{L-1}V(t)^(-l) H_{N,R} V(t)^l. Its diagonal in any such basis is the diagonal of H_{N,R}, including all degeneracies. Thus the left diagonal mean square is at most ||B_{N,L}(t)||_{2,N}². Write H_{N,R}=Op_N(h_{N,R}) with centered Fourier polynomial h_{N,R} supported in a fixed finite set and bounded coefficients. For fixed L, the transferred Egorov and normalized HS trace law imply
  ||B_{N,L}(t)||_{2,N}
      <= ||L^-1 sum_{l<L} h_{N,R} composed with F^l||_{L²}+o(1),
uniformly in t and all these bounded coefficients: finite expansion in the fixed set of Fourier monomials suffices. Classical area ergodicity makes the L² mean ergodic averages of every centered fixed Fourier mode tend to zero. Since the set here is finite and coefficients uniformly bounded, the supremum of the right-hand main term tends to zero as L->infinity. First let N->infinity at fixed L, then L->infinity to prove (7). No single eigenvector equidistribution or microscopic gap bound was assumed.

The unitary analytic path V(t) admits locally real analytic eigenangle branches and eigenvectors, even at degeneracies: near any t_0 select a seam avoiding its finite spectrum, use the resulting local analytic Hermitian logarithm and the finite-dimensional Rellich theorem for a real analytic Hermitian matrix depending on one parameter. Finite neighborhoods cover the compact time interval, and continuous angle branches can be followed by label permutations and lifted across seams. On each analytic branch the velocity identity follows by differentiating V(t)v_j(t)=exp(i theta_j(t)) v_j(t) and multiplying by v_j(t)^*:
  theta_j'(t)=N^-1 <v_j(t), H_{N,R} v_j(t)>.
At switching endpoints use continuity; no contribution to integrated variation. Consequently the branch matching from V(0)=U to V(1) has mean unfolded displacement at most
  (2pi)^-1 integral_0^1 sum_j |theta_j'(t)|dt
    <= (2pi)^-1 sup_t [N^-1 sum_j |<v_j,H_{N,R}v_j>|²]^(1/2)
    ->0                                                             (8)
by (7). The factor N converting angles to unfolded units cancels the 1/N label average. This conclusion is independent of the choices of branches through degeneracies.

## 3. Spectral equivalence and exact scope

Compose the two matchings (6) and (8) and use the triangle inequality for circular geodesic distance. For each fixed R the limsup mean unfolded matching cost between z^-1 C and U is <=C/R. Let R->infinity to obtain zero. The optimal matching cost therefore vanishes; selecting actual optimal permutations at each N realizes the claimed sequence.

For a fixed smooth compactly supported test f, couple both periodically unfolded local processes by this common uniform origin, and periodize f at circumference N. The expected absolute difference of integrals is at most ||f'||L¹ times the mean unfolded matching distance, since the L¹ distance on the circle between translates by geodesic s is at most s times the derivative L¹ norm. The exact intensity-one processes are locally tight and joint tightness plus a countable smooth determining family forces every joint weak subsequential limit of this coupling to lie on the diagonal. Removing the scalar rotation has no influence on either common-origin marginal. This proves weak local spectral equivalence as asserted.

This theorem identifies an actual sufficient rigidity input stronger than the O(N^-1) FM016-scale Egorov bound used in the near-doublet comparator: agreement at O(N^-2) for the two fixed ordinary Weyl generators already suffices for the weak law when the native reference has ergodic classical Egorov. It does not give a different, simpler quantum sequence meeting (1) with a known Sine-two law, and provides no bound on uncensored close-pair moments or the canonical signed scalar. The semiclassical spectral equivalence rests on a microscopic compact phase generator and uniform quantum ergodic velocity averaging, not on topology of abstract rough centralizers.
