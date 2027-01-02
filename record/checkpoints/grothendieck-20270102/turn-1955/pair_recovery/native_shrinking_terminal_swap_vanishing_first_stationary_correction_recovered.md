# Shrinking true-contact terminal swap: vanishing first stationary correction and o(N^-1) operator error

**Recovery after executor reset.** This is the complete mathematical argument of previous exact source b9fe9f6e, which was frozen and finite-checked before the reset but is absent from remote turn-1940 checkpoint 54ed090a. Its earlier finite evidence SHA6262427a (6 high-precision nonlinear conjugated-leaf vanishing coefficients, max residual 1.0948e−47; 6 raw rank-one and 6 adverse rank-two swap examples, normal/OO identical) and bounded Lean SHA0ab48c5f were reported before reset. Those exact files are not presently available; the mathematical source is reconstructed here, not claimed byte-identical.

Maintain 13a6ff9f actual finite ordinary-column local swap composition, 9aa62b43 exact terminal mixed-action half-density, e108d114 global terminal cutoff Bessel/completeness and true canonical rectangle composition (root 0c767033 / pair 3c31a952). In shrinking output contact |x_1−x_2|≤C r_N and input physical label |k_i|/N≤C r_N, r_N→0, the leading local comparison strengthens to

    || χ_N[(𝒜⊗𝒜)J−R(𝒜⊗𝒜)] Θ_N ||_(ℓ²→L²(area²)) = o(N^-1).   (1)

Here 𝒜 is the fixed-small-macro cutoff exact nonlinear terminal frame; J is the exact ordinary Hilbert right-swap matrix; R is the true four-corner half-density pullback with negative rectangle phase and bounded unit feedback; χ_N,Θ_N are bounded output and diagonal input cutoffs on the indicated local supports within fixed chart and macro margins. This is stronger than the O(N^-1) leading operator comparison of 13a6; it pays o(N) error against two ordinary two-copy coefficient vectors of norm O(N), hence o(1) normalized by N for the *complete framed cross pairing*. It does not evaluate the exceptional scalar mixed cubic.

## 1. Partial Fourier phase of terminal marks factors over true leaf endpoints

In the actual physical (q,p) position-momentum coordinates both invariant leaves are graphs of momentum over q on the relevant local chart, with transverse uniformly separated slopes (actual near-bare cone). Write x=(u,s), stable and unstable graph momenta p_s(u,Y), p_u(s,Z), and physical chart area density ρ(u,s)>0. Terminal action s_T(x,ξ) has exact midpoint m and chord endpoints y,z= y+Jξ, where y on true stable and z on true unstable leaf of x. Use Jξ=(ξ_p,−ξ_q). Thus with Y=q_y, Z=q_z,

    ξ_p=Z−Y, q=(Y+Z)/2=m_q,
    ξ_q=p_s(u,Y)−p_u(s,Z).

For fixed x define the partial Fourier Legendre phase φ=s_T−q ξ_q, eliminating ξ_q at m_q=q. The slope difference d=p_{s,Y}−p_{u,Z} is nonzero and ∂_{ξ_q}m_q=1/d. From the exact midpoint envelope ds_T=m_q dξ_q+m_p dξ_p,

    d_{Y,Z}φ=m_p(dZ−dY)−ξ_q(dY+dZ)/2
             =−p_s(u,Y)dY+p_u(s,Z)dZ.

Hence on this connected local endpoint box,

    φ(x,Y,Z)=Φ_u(s,Z)−Φ_s(u,Y)+Γ(x),                         (2)

with true leaf momentum primitives and a base gauge. There is no flat approximation.

Write A=∂_u p_s(u,Y), B=∂_s p_u(s,Z). At fixed ξ, differentiate ξ_q relation to get Y_u=−A/d, Y_s=B/d; m_p=p_s(u,Y)−ξ_q/2. Then det D_(u,s)m=−AB/d and Jac H_{Jξ}=−AB/(ρ d)>0. The exact Van Vleck amplitude of 9aa gives the partial Fourier stationary principal amplitude

    sqrt(Jac H_{Jξ}/|∂_{ξ_q} m_q|)
       = ρ(x)^−1/2 sqrt(|A(u,Y)|) sqrt(|B(s,Z)|).            (3)

This factors over the two endpoints. Smooth endpoint-parameter dependence at each fixed x follows also from the actual analytic terminal parameter construction: ξ↔(Y,Z) is a uniform local analytic diffeomorphism because d≠0, and the half-density is the actual analytic relative scalar factor. No high pure x differentiability is required.

## 2. Rank-one WKB comparison pins the first stationary coefficient at coincident base and zero labels

For fixed x, let ζ_s(Y),ζ_u(Z) be smooth compact cutoffs in the small endpoint intervals, equal one near q(x). Construct the continuum comparison kernel

    K̃_x(Y,Z)=ρ(x)^−1/2 [ζ_s(Y)sqrt(|A(u,Y)|)]
                         [ζ_u(Z)sqrt(|B(s,Z)|)] e(Nφ(x,Y,Z)),

e(t)=exp(2πit). By (2) this is exactly rank one as an endpoint kernel, with a scalar depending on x harmless. Define its partial Fourier row

    F̃_N(x,ξ)=√N c_M∫ K̃_x(Y,Y+ξ_p)
                       e(N ξ_q(Y+ξ_p/2)) dY,

where c_M is the fixed unit Maslov scalar cancelling the one-dimensional stationary signature. The stationary Y equation is exactly p_s(u,Y)−p_u(s,Y+ξ_p)=ξ_q, its Hessian −d uniformly nondegenerate. In a neighborhood of ξ=0 the stationary point lies in ζ_s=ζ_u=1. By (2)–(3) ordinary one-dimensional smooth parameter stationary phase yields

    F̃_N(x,ξ)=F_N^0(x,ξ)+N^-1 e(N s_T(x,ξ)) c_1(x,ξ)+O(N^-2),

where F_N^0=e(Ns_T)sqrt(Jac H_{Jξ}) is the actual terminal mark with only its bounded feedback phase exp(B_v/N) removed. The remainder is uniform in the fixed small parameter region after factoring phase, with the needed fixed parameter derivatives. The leading amplitude follows by dividing (3) by sqrt|d|. No value of c_1 is needed.

Exact continuum Fourier orthogonality for this rank-one kernel gives

    N∫_{R²} F̃_N(x,ξ)F̃_N(x,−ξ)dξ = F̃_N(x,0)^2.           (4)

Indeed integrating ξ_q forces Y'=Y+ξ_p in the other integral by N∫ exp(2π i N ξ_q(Y−Y'+ξ_p))dξ_q=δ(Y−Y'+ξ_p). The remaining endpoint product K̃_x(Y,Y+ξ_p)K̃_x(Y+ξ_p,Y) equals K̃_x(Y,Y)K̃_x(Y+ξ_p,Y+ξ_p) exactly. Changing variables to these independent endpoint positions gives (4), with same prefactor N c_M². Compact smooth endpoint amplitudes justify ordinary Fourier Plancherel, not signed orbit averaging.

The endpoint supports can be chosen small enough that all possible stationary ξ lie in the same fixed small parameter box. Outside, ξ_p support is compact and nonstationary Y integration makes the row rapidly decreasing in ξ_q and arbitrarily power-small in N. On the local box the outer phase s_T(x,ξ)+s_T(x,−ξ) has Hessian close to twice the fixed bare Hessian, signature zero; its unique critical point is ξ=0 (near-linear gradient and exact evenness). Retain a smaller parameter cutoff equal one there; outer nonstationary phase and the uniform inner stationary expansions remove the complement to all fixed orders. Thus only the local stationary coefficient at ξ=0 occurs in (4).

Compare (4) with the actual finite ordinary swap column of 13a6 at output (x,x) and input k1=k2=0: its exact S coefficient is N^-1, l_2=−l_1, bilinear phase zero. Poisson gives exactly the same principal continuum integral N∫F_N^0(x,ξ)F_N^0(x,−ξ)dξ near zero, with nonzero aliases arbitrarily small. The leading determinant and signature factors at this coincident critical point are one by 13a6, and F_N^0(x,0)=1. Substituting F̃ expansion in (4), the inner first corrections contribute exactly 2 c_1(x,0)/N on the left through the leading outer stationary evaluation. On the right they contribute exactly the same 2 c_1(x,0)/N. Therefore the FIRST outer stationary coefficient for the pure actual terminal column itself vanishes exactly at (x,x;0,0). This does not claim F_N^0 is globally a rank-one Weyl symbol, only the stated local coefficient via a legitimate rank-one comparison. Ordinary finite grid parity is already accounted for in 13a6's exact coefficient and Poisson reduction, not inferred from continuum Fourier conventions.

The actual unit feedback B_v vanishes at v=0 by the relative scalar definition. The splice four-corner feedback D_b vanishes at coincident roots. Their first h corrections also vanish at the same coincident zero-label point.

## 3. Upgrade leading operator estimate on shrinking physical supports

Retain 13a6's parameter-stationary expansion through its first order, expanding the bounded phases exp(B_v/N),exp(D_b/N) to that order. The difference from the physical R pullback has first reduced-phase synthesis

    N^-1 e(N S_*(x,u)) b_1(x,u)

plus O(N^-2) operator remainder on the fixed small macro box, where u=k/N. The fixed coefficient b_1 is continuous in the real output variables and smooth in u with all needed bounded fixed parameter derivatives. This follows from the uniform stationary branch construction, analytic terminal parameter estimates and their continuity in x; no pure x differentiability is used. Section 2 proves b_1(x,x;0,0)=0 uniformly on the fixed chart atlas.

Therefore on χ_N relative support |x_1−x_2|≤C r_N, sup|b_1(x,0)|→0. For the input support |u|≤C r_N, write exactly

    b_1(x,u)=b_1(x,0)+Σ_j u_j ∫_0^1∂_{u_j}b_1(x,t u)dt.

The first term is a uniformly small output multiplication times the reduced-phase synthesis, and the second has an input diagonal multiplier of norm O(r_N) with a uniformly bounded smooth-parameter amplitude synthesis. The four-dimensional TT* Schur estimate of 13a6 §4 bounds those syntheses uniformly on the fixed larger boxes: the reduced phase midpoint gradient is bi-Lipschitz in the true output variables, all fixed higher input derivatives have Lipschitz differences by e108's holomorphic mixed derivative control. Apply the shrinking cutoffs solely as bounded multiplication/diagonal operators; no derivative of a shrinking cutoff enters. Hence the first term has o(N^-1) operator norm, and O(N^-2) remainder is smaller. This proves (1).

The resulting o(N^-1) leading local nonlinear conjugacy also transfers to positive periodic source pairs or proportional two-date measures by the Gram-entry polynomial Hölder transfer of 13a6. No estimate of the actual signed dual coherent-vector projection follows. In particular a complete Parseval-framed cross pairing and a scalar exceptional identity-coefficient product are different contractions; one must not substitute the former for the latter.
