# Actual bivariate secular coefficient concentration at a mesoscopic radial clock

**Native scope, not a canonical mixed-seam estimate.** For the true hard aperture P of caf44741 and unchanged native U_N, let α=r/N, D(z,w)=det(I−z(Q+wP)U_N), c_{a,i},h_{p,q} its determinant and reciprocal coefficients as in 575147c4. There is a common σ_N→0 for relative time-average QE of P under ALL unit aperture twists U_φ=e^{iφP}U_N, φ on the circle. For mesoscopic radial s=s_N→0 with σ_N/s→0, R=1−s, and any fixed ε>0, the squared coefficient mass weighted by R^{2a} concentrates relatively within |i−αa|<εr with tail at most exp(−c ε² r s²), and analogously for reciprocal h. This is a genuine structural native constraint: each far mixed quadrant with |a+b−N|≥εN requires at least one such off-line numerator coefficient. It does NOT control the absolute signed raw secular aggregate on the canonical physical clock m~N, because this radial weighting and relative norms cannot be discarded. The explicit obstruction 575147c4 concerns exactly the missing near-seam and unweighted sign information.

## 1. Uniform relative QE under all unit aperture twists
Use caf44741 thin AW ball A=AW(f_η), threshold P=1_[t_N,1](A), t_N=log^-4, η=log^-B with B sufficiently large fixed. The thin-bump error ||P−A||₂=e_N is inverse-polylog with arbitrarily large fixed power after increasing B (the h polylog term remains negligible). For real bounded φ,

 e^{iφ P}=I+(e^{iφ}−1)P,
 Op(e^{iφ f_η})=I+(e^{iφ}−1)AW(f_η)+O_{2,N}(sqrt(δ η))+O(h polylog).

The second comparison follows because outside the thin transition annulus f_η=0 or1, so e^{iφ f_η}−1−(e^{iφ}−1)f_η vanishes; its L² norm is O(sqrt(δη)) uniformly |φ|≤2π, and exact AW HS contraction plus ordinary Weyl/AW fixed-order comparison give the displayed quantum estimate. The real-phase symbol has modulus one and thin fixed derivatives bounded by powers of logN. Its ordinary Weyl quantization is O(h polylog) in operator norm from its polar unitary W_φ, by the Weyl product estimate on a modulus-one symbol. Thus U_φ is within e_N+O(sqrt(δη))+O(h polylog) in normalized HS of W_φ U_N, uniformly φ. Both are exactly unitary. Finite power telescoping at T=⌊(logN)^1/2⌋ incurs O(T e_N')=o(α) in normalized HS after choosing B large, with e_N' this total approximation error.

Compare P to the coarse smooth AW ball f_c of caf44741 (transition physical width δ^4): ||P−AW(f_c)||₂=o(α), derivative bounds δ^-C=(logN)^o(1). The actual order-zero smooth phase guide W_φ U_N has the SAME principal canonical map F. For ordinary smooth-observable Egorov through T dates, multiplication by W_φ before or after a step changes the transported symbol only by O(h polylog times its fixed derivative seminorm), because its scalar principal symbol is unit modulus; the polar comparator changes O(h polylog) in norm. At t≤T all true physical transported derivatives cost e^{C t}polylog=N^{o(1)} and the same finite product law estimates as ordinary native Egorov apply uniformly φ. Hence the normalized HS time average of the coarse AW symbol is compared to the same classical area average under F with power-small error. Classical exponential mixing gives variance ≤C δ^-C/T=o(α²), as in caf44741. Scalar means agree up to o(α). Thus

 σ_N=sup_{φ∈[−π,π]} α^-1 ||T^-1 Σ_{j<T} U_φ^{-j}P U_φ^j−αI||₂→0.       (1)

In particular no dark state/eigenphase simplicity assumption enters this relative norm. In an arbitrary eigenbasis ψ_j(φ) of U_φ, set a_j(φ)=⟨ψ_j,Pψ_j⟩. The diagonal compression of (1) gives Σ |a_j(φ)−α|≤ r σ_N uniformly φ. This is an actual all-unit-aperture phase **relative** statement, not just small φ crossing condition.

## 2. Centered radial deformation and analytic mean-square tilt
Choose R=1−s, s=s_N→0 with σ_N/s→0 and e.g. s not smaller than a fixed inverse polylog power. For real u with |u|≤c s (fixed small c), consider deformed arguments z=R e^{iθ−αu}, w=e^{iφ+u}. Then

 D(z,w)=det(I−R e^{iθ} e^{u(P−αI)}U_φ).

The nonunitary matrix K_u=e^{u(P−αI)}U_φ has norm≤e^{|u|}, so R||K_u||≤1−s/2 and the determinant is nonzero throughout this complex-angular torus and radial path. This holds equally for reciprocal 1/D. Along the radial path, the exact finite logarithmic derivative is

 ∂_u log D = −Tr[(P−αI) R e^{iθ} K_u (I−R e^{iθ} K_u)^−1].

At u=0, use the actual U_φ eigenbasis: the trace is Σ(a_j−α) times the scalar resolvent multiplier bounded by 1/s. Thus its absolute value ≤r σ_N/s. The deformed multiplier differs from u=0 in operator norm by ≤C |u|/s², using resolvent identity, ||K_u−K_0||=O(|u|) and both resolvents O(1/s). Also ||P−αI||_1=2r(1−α)≤2r. Hence the log modulus derivative differs from its u=0 value by ≤C r|u|/s², and integrating along either sign of u gives

 |log |D(R e^{iθ−αu},e^{iφ+u})| − log |D(R e^{iθ},e^{iφ})||
       ≤ C r(|u|σ_N/s+u²/s²).                                  (2)

The derivative and integration can be taken via the real log modulus or a continuous logarithm along the nonvanishing path; no branch issue. Since reciprocal log modulus is the negative, exactly the same bound holds for 1/D.

Parseval in the independent auxiliary θ,φ for these finite/analytic generating functions gives from (2)

 Σ_{a,i}|c_{a,i}|² R^{2a} e^{2u(i−αa)}
   ≤ exp(C r(|u|σ_N/s+u²/s²)) Σ_{a,i}|c_{a,i}|² R^{2a},            (3)

and identically with h_{p,q}. The reciprocal series converges on these tori because ||R e^{−αu}(Q+e^{u+iφ}P)U||<1; expand its analytic Neumann/log germ, and use Parseval (or slightly interior radii then monotone limit). All quantities in (3) are finite. These are arithmetic Fourier coefficient norms of the actual determinant functions, not a new randomization of the original spectrum.

Take fixed ε∈(0,1), u=±c' ε s² with c'>0 sufficiently small once. Eventually σ_N/s is smaller than a fixed multiple of ε. Markov's inequality for the weighted positive coefficient sum (3) then gives

 Σ_{|i−αa|≥εr}|c_{a,i}|² R^{2a}
    ≤2 exp(−c ε² r s²) Σ |c_{a,i}|² R^{2a},                      (4)

and similarly Σ_{|q−αp|≥εr}|h_{p,q}|² R^{2p}. With this slow rank fraction and any reasonable slow s, r s² diverges. This is relative exponential concentration, not an absolute bound on the Hardy masses on the right.

## 3. Far mixed quadrant and exact limitation
If a+b≤N−εN but i+j>r, then (i−αa)+(j−αb)>εr, so one numerator degree deviation has |i−αa|≥εr/2 or |j−αb|≥εr/2. The opposite mixed quadrant a+b≥N+εN, i+j<r similarly forces a negative off-line deviation. Thus far mixed pairs have exponentially small RELATIVE product squared numerator coefficient mass on this mesoscopic radial torus, by (4) and Cauchy/union. This actual constraint is not provided by global bivariate reflection alone. Near mixed quadrant |a+b−N|=o(N) remains, exactly the place of the comparator 575147c4 (there the logical clock deficit is one cycle, relative error→0).

Crucially (4) does not by itself furnish the canonical signed estimate. At physical clock m~N, removing the R^{2m} weighting incurs exp(O(sN)), whereas the suppression r s² has ratio r s²/(sN)=α s→0. Moreover the total determinant/reciprocal Hardy masses in (3) may be exponentially large and have not been compared to the natural canonical trace energy. Thus neither relative concentration nor a formal substitution of off-mean C_{m,k} estimates justifies summing absolute raw products at unit radius. The known central native signed interference still requires joint numerator/denominator cancellation or a microscopic analogue where these exact costs are controlled. No actual far-mixed unweighted canonical bound, J₂, or Sine₂ is claimed.
