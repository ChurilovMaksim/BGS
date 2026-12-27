# Raw Gaussian position dephasing for the literal fixed map

Registered scope: **BGS-TRACE-900**.

All statements concern the original odd-N quantum map at fixed τ=10^-80. The Gaussian mark multiplies RAW coordinate-path pairs, not unrestricted W6 orbit coefficients. This is a new smoothed channel statement, not an unmarked form-factor or exact-site meeting theorem.

## Statement

Let U_N be the literal zero-character unitary, Y_N=Ad_{U_N} acting on the N²-dimensional normalized Hilbert–Schmidt space. For fixed Gaussian strength γ>0 define
K_N(q)=Σ_{n∈Z} exp(-πγ N|q+n|²),
(D_N X)_{j,k}=K_N((j-k)/N)X_{j,k}/K_N(0).
D_N is a diagonal positive contraction and indeed a random momentum-kick channel, since the normalized Fourier coefficients of K_N form a probability. It fixes I; Y_N fixes I. Put H_0={Tr X=0} and S_N=D_N Y_N. Then there are c,C>0, depending on the fixed map and γ, such that
||S_N^ℓ|_{H_0}|| ≤ C exp(-c ℓ N^-49/50/(log N)^4).
Thus relaxation is o(N); logarithmic sharpness is not claimed. For ℓ contiguous observed dates and g further unobserved dates, the exact raw Gaussian trace is Tr_HS(S_N^ℓ Y_N^g). Its difference from 1 is at most C N² exp(-c ℓ N^-49/50/(log N)^4), uniformly in g≥0. In particular it is superpolynomially small at ℓ∼N, and tends to zero already for ℓ≫N^49/50(log N)^5. This is not a termwise identification with orbit marks.

## Hard compression and classical diagonal branches

Use position-difference coordinates X_{j,j-a}, a a centered residue. P_R retains |a|≤R, with R=floor(N^1/100). On each a block the coordinate norm is (N^-1 Σ_j|X_{j,j-a}|²)^1/2. Embed common-position data as step functions in x=j/N and label a as Fourier mode e(-a p). The scalar I maps to the function 1, exactly.

The block (a,b) of P_R Y_N P_R is U_{jk} overline{U_{j-a,k-b}}. Apply the audited four-branch discrete WKB of four_branch_parametrix.md, evaluated at real shifted lifts x-a/N,y-b/N: branch-sum gluing ensures periodic physical entries. The entrywise O(N^-3/2) error of U yields O(N^-2) product error, hence O(N^-1) per block. Leading kernel has factor (2√N)^-1 and leading amplitude 2√S_{r,xy}.

For r=s, N(S_r(x,y)-S_r(x-a/N,y-b/N))=a S_{r,x}+b S_{r,y}+O(R²/N). Thus the diagonal-branch product block is N^-1 times S_{r,xy}(x,y)e(aS_{r,x}+bS_{r,y}), up to per-block operator loss O(R²/N). Let C f=f∘F^-1 on ordinary L²(area), where F=C_τ L is the physical forward map, and P^cl_R retains p Fourier frequencies |a|≤R. The displayed sum over r is exactly the integral kernel of B_R=P^cl_R C P^cl_R. Indeed at output x, along each branch p_out=S_{r,x}(x,y), p_in=−S_{r,y}(x,y); dp_out=S_{r,xy}dy, and y+r over r=0,1,2,3 covers the p_out circle once. The exponent e(a p_out-b p_in) is precisely the block Fourier pairing. Integer-affine gluing gives full periodicity after branches sum. Common-x step-grid Riemann comparison costs O(R^C/N) in op, concretely O(R²/N) by one derivative, plus O(R³/N) after accumulating Taylor error over blocks. Both classical and quantum centered spaces are preserved.

## Off-branch cancellation at fixed literal τ

For r≠s keep Φ=S_r−S_s as the high-frequency phase. Offset factor exp(2π i N[S_s(x,y)−S_s(x-a/N,y-b/N)]) belongs in amplitude, whose C¹ norm is O(1+R), by smooth phase and shifts ≤R/N. The exact mixed derivative f=Φ_xy is analytic, real and sup<1/4 at fixed literal τ. A generic qualitative oscillatory norm is insufficient because R grows. Here there is sublevel exponent 1/2, by the explicit symbol.

At τ=0 the branch difference is affine. The first-order correction is c_{rs} τ R_0(x) sin θ with R_0=(1+cos14πx)(1−cos2πx), θ=π(y−3x)/2 + fixed phase, |c_{rs}|≥√2/(200π). Its mixed derivative, after nonzero constant scaling, is R_0′ cosθ+(3π/2)R_0 sinθ. This and its y derivative control R_0′,R_0. Its x and xy derivatives control R_0″−(3π/2)²R_0 and 3πR_0′. Each R_0 zero is quadratic: R_0″≥8π² at integers, and ≥(14π)^2(1−cos(π/7)) at the other zeros. Within 10^-6, R_0″>70 by finite Fourier third-derivative bound; outside these neighborhoods R_0≥64·49·10^-24. This supplies a nonzero directional derivative of f of order ≤2 everywhere, using ∂_{x+y}² or ∂_{x−y}² where f_xy dominates. For error, the exact-amplitude HJ phase is holomorphic on width .003. On width .002, ∂²_t F_HJ=a_p(a_Q+a_p F_{QQ}) is uniformly bounded (fixed finite symbol), so Taylor and Cauchy through 4 spatial derivatives give literal remainder <10^30 τ², far below the displayed τ first-order lower. Therefore |{|f|≤s}|≤C s^1/2 on the compact charts by one-dimensional finite-type sublevel via divided differences in a finite directional cover. Sampling adds C/N to s by the f Lipschitz bound and disjoint grid squares.

For the bad cutoff |f|≤2s, unnormalized HS norm of the N×N scalar block is O((s+C/N)^1/4), since each kernel entry is O(N^-1). On the good set partition into O(s^-2) rectangles of side c s, enlarged so |f|≥s/2 with constant sign wherever a partition member meets the good cutoff. Each block amplitude C¹ is O(R/s). For two supported rows distance d, phase difference ψ has |ψ_y|∈[sd/2,d/4], same sign. Discrete increments satisfy that bound and total variation O(d), therefore reciprocal of (e(Δ)-1) has variation O((s²d)^-1). Discrete summation by parts gives normalized TT* offdiag entry O(||amp||C¹²/(N² s² d)) and diagonal O(||amp||∞²/N). Schur gives rectangle norm O(||amp||C¹ s^-1 √(log N/N)). Summing rectangles and the O(R) blocks in a row of blocks, total off-branch operator bound is
C R² s^-4 √(log N/N) + C R (s+C/N)^1/4.
Take s=N^-1/10. Both terms vanish polynomially with R=N^1/100. Including the diagonal comparison yields ||embedded P_R Y_N P_R−B_R||≤C N^-c0, c0>0. All large-N onset constants may depend severely on τ; no shrinking-coupling or τ=0 extension is claimed.

## Centered hard and soft contraction

B_R and its adjoint map L² to C^α with norm polynomial in R, from the integral kernel and finitely many p Fourier modes. The fixed area-preserving F is mixing Anosov, with area its Hölder Gibbs equilibrium. Parry–Pollicott, Astérisque 187–188 (1990), Prop. 2.4 pp. 29–30 provides norm-uniform exponential decay of correlations for two-sided Hölder tests; use the actual mixing coding/volume equilibrium as in weighted_periodic_equidistribution. Therefore ||B_R C^T B_R||_{centered}≤1/4 for T=C_0 log R.

For ||f||=1 centered put v=B_R f and compare (P^cl_R C)^T v to C^T v. The sum of squared lost components is ||v||²−||(P^cl_R C)^T v||². Exact telescope and Cauchy give
||B_R^{T+2}f|| ≤ 1/4 + √[T(1−||B_R^{T+2} f||²)].
Either left ≤3/4 or squared deficit ≥1/(4T), so classical hard norm ≤1−c/T. Telescoping the op comparison costs O(T N^-c0), hence quantum hard norm ≤1−c'/T. A further initial P_R Y_N puts any centered vector in P_R, so ||(P_R Y_N)^{T+3}||_{H_0}≤1−c'/T.

Now on HS difference a, d_N(a)=K_N(a/N)/K_N(0)∈[0,1]. For |a|>R, loss 1−d_N(a)²≥η=cγ R²/N by direct Gaussian and exponential image tails. Diagonal inequality (D_N−P_R)^2≤η^-1(I−D_N²) also holds inside P_R. Let L=T+3, E=1−||S_N^L f||² for centered unit vector. Along true soft iterates the sum of step losses is E. Exact telescope against (P_R Y_N)^L f then costs ≤√(L E/η). Either soft norm≤1−c'/(2T) or this comparison forces E≥c''η/T³. Block iteration gives ||S_N^ℓ||_{H_0}≤C exp[−c ℓ R²/(N(log N)^4)]. Scalar I contributes 1 to mixed trace and centered dimension ≤N². This gives the stated result, including one such noisy window with arbitrary scalar-preserving contractions outside it.

## Context and optional scope

D_N equals averaging integer momentum kicks of variance Θ(N), not modifying τ. The same proof permits Gaussian strength γ≥N^-β for fixed β<1/50, including nonautonomous strengths with such a lower bound during the observed window. The uniform loss bound is η≥c min(1,γ R²/N), with uniformly exponentially small image tails. The unsaturated equivalence η≈γ R²/N is used only while γ R²/N is bounded; otherwise use the saturated loss, or the common lower loss c N^-β R²/N. The telescoping comparison then uses the minimum loss throughout the window. It does not reach A=0 or determine the unmarked trace. A simple opposite literal bound is logarithmic: with Weyl weight V(v)=1+|v|_torus, exact cat permutation gives ||VY_M f||≤C||Vf|| and [V,iN ad_A] bounded by C V since kick Weyl steps finite and coefficients N sin(πσ/N)≤C|v|_torus. Gronwall gives ||V Y_N^t f||≤C^t for a fixed centered Weyl f. Since ||(D−I)Y^t f||≤C C^t/√N, telescoping yields centered norm near 1 for t≤c log N. The upper is polynomial-o(N), not claimed sharp.

The classical and quantum relaxation regime in Fannjiang–Nonnenmacher–Wołowski, Ann. Henri Poincaré 7 (2006), arXiv:math-ph/0406055, is useful context, but not invoked for this fixed partially degenerate Gaussian. The proof here uses exact one-step branch compression, then classical projection loss and soft damping. It does not infer a uniform long-time Egorov estimate.
