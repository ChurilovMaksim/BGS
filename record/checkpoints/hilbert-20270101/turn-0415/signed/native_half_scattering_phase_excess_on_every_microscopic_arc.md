# A fixed-clock signal forces excess escape phase and a nonpolynomial phase profile on every microscopic arc

**Actual sector.** At the literal odd tower N=41ⁿ, physical τ=10⁻⁸⁰, use the static sharp difference aperture P of TRACE1974, V=Q⊗Q with Q=Ad U_N, K=P V P on its retained two-traceless-tape space and S the tape swap. In its two parity sectors let K₊,K₋ be the restrictions, and write t_h=Tr K₊^h−Tr K₋^h. The parity dimension difference d_S=Tr S|ran P equals N²−1 here: all nonzero diagonal Weyl pairs are kept and the other retained ordered traceless pairs exchange. No ordinary dephasing or phase averaging of U_N is performed. This result is independent of an upper bound on the positive two-copy frame potential.

Let µ_± be the following positive finite measures on the angle circle: each eigenvalue z of K_±, counted algebraically, contributes its harmonic measure P_z(θ)dθ/(2π), P_z=(1−|z|²)/|e^{iθ}−z|² for |z|<1; a unit eigenvalue contributes a unit atom at its angle. In particular P₀=1. Write σ=µ₊−µ₋ and

    A_N(s) = σ([−s/N,s/N])/N,      0≤s<πN,

with the centered closed arc taken modulo 2π. Both measures and their difference are determined by the **actual escape flux** of this open physical transfer. The signed density need not be positive. Suppose a bounded nonnegative deterministic weight 0≤W_N(h)≤C, supported on a fixed band 0<a≤h/N≤b<∞, has limsup η>0 for its true normalized signed statistic N⁻²Σ_h W_N(h) Re t_h. This includes nonvanishing of the literal canonical half-subgroup contribution by TRACE1972/1974; the latter's possible negative part is o(1). Infinite limsup is allowed by passing to a subsequence bounded below by a finite strictly positive constant. Then, on the same such subsequence, for **every** fixed R>0:

1. There is a genuine microscopic arc of half-width s_N/N with 0≤s_N≤R, on which the **positive** excess of the net signed escape phase over the exactly uniform parity bias is order N:
   
       liminf sup_{0≤s≤R} [ A_N(s) − (d_S/N²) s/π ] > 0.             (1)

   The lower bound can depend strongly on R,a,b,C,η. It is not a two-sided absolute phase count, and it involves *balayaged* resonances (harmonic measure), not an unsupported assertion of order-N eigenvalues literally inside every R/N box.

2. More strongly, no slowly varying polynomial background of **any fixed degree** can account for the microscopic escape phase. For each integer k≥1 let O_k be the odd polynomials in s of degree ≤2k−1. Then

       liminf  inf_{p∈O_k} sup_{0≤s≤R} |A_N(s)−p(s)| > 0.             (2)

   Coefficients of p can depend arbitrarily on N and need not be bounded; they are optimized separately at each N. On symmetric arcs only the odd part of any smooth phase primitive about angle zero is observable. A possible atom at the observed angle is included. This is a true finite-physical response criterion: positive fixed-band Half failure forces nonflatness after subtracting every fixed local odd Taylor jet, even on arbitrarily small *fixed multiples* of the level-spacing arc. It is not a limit interchanging R,k and N.

## 1. Positivity on the full polynomial time tail

For 1≤h≤N² one has Re t_h≥−1−o(1) uniformly. Here one must justify more than the large-clock compact-band primitive formula. Use the actual finite unitaries at compatible twisted roots ξ∈ker(R₀^h+I), R₀=Tᵀ in TRACE1972 notation. The bare/ordinary adjoint word closed at 2h is the adjoint of the true closed physical product (the scalar chart drops), hence its trace is a squared modulus. The cut word of TRACE1972 §1 has one-step uniform operator error ε_N=2^{-ceil(64τN)}. For each cut word, character orthogonality retains the INTEGER total innovation in (T^h+I)Z², exactly the cyclic masked seam word by TRACE1972 §§2–3: the periodic Green bound and aperture no-wrap check are independent of h. The unique center is zero at **all** h by TRACE1974 (1)–(4). The finite telescoping true/cut error (TRACE1972 (6)) is ≤C N⁶(2h) ε_N(1+ε_N)^{2h}, uniformly o(1) on h≤N². This reasoning uses only exact finite twisted-matrix multiplication; it does not extend a Heisenberg-band primitive trim, an asymptotic orbit-pressure formula, or a semiclassical amplitude to h outside that band. The full actual sharp trace equals 1+t_h because of the one scalar and the zero signed mixed-block contribution. This proves the claimed all-polynomial-band pedestal; any fixed polynomial upper clock instead of N² also works. At larger h the trivial |t_h|≤N⁴ suffices below.

## 2. Escape channels, moments and phase

Positive harmonic measure gives the exact complex moments ∫e^{ihθ}dσ=t_h for h≥1. Total mass d_S accounts for h=0. This is also a local physical scattering response, not a fictional randomization: remove the reducing unit-eigenvalue spaces in each parity (a contraction's unit eigenvector is also an adjoint eigenvector, and unit eigenvalues are semisimple). On the remaining strict-spectral-radius part K_d of a parity sector and its inclusion J into the physical aperture, at z=e^{-iθ},

    ∑_{λ∈spec K_d} P_λ(θ)
      = Re Tr (I+zK_d)(I−zK_d)⁻¹
      = ||(I−P)VJ (I−zK_d)⁻¹||_F².                                    (3)

The first equality is Schur triangular trace. The real part of the resolvent product is (I−zK_d)^{−*}(I−K_d* K_d)(I−zK_d)⁻¹ by direct multiplication. Since K_d is the compression on a *reducing* subspace for K, its defect is J* V*(I−P)VJ. This proves (3) without assuming normality or inserting a resolvent bound. Equivalently P_λ is the derivative of the continuously lifted phase of (e^{iθ}−λ)/(1−conj(λ)e^{iθ}); a unit atom is a 2π step. Thus the signed measure on an arc is its net phase change divided by 2π. Formula (3) only integrates the dissipative channels; the separate atoms are mandatory if present.

## 3. Positive time tests with exactly band-limited angular response

For integer k≥0 choose p≥k+4 and a fixed ε>0 so 2pε<R, εb<π/2. With sinc(v)=sin(v)/v and sinc(0)=1, use

    g_k(t)=t^{2k} sinc(εt)^{2p}.

This explicit even nonnegative function is bounded below by c_{k,a,b,ε}>0 on [a,b]. Its tail is O((1+|t|)^{-2(p−k)}). On h≤N² add the nonnegative pedestal 1+o(1) to Re t_h before comparing W_N with Cg_k/c. The subtracted pedestal costs O(N)/N², since ∑g_k(h/N)=O(N). Beyond N², |t_h|≤N⁴ and ∑_{h>N²}g_k(h/N)=O(N^{2−2(p−k)}), so its normalized cost is O(N^{4−2(p−k)})=o(1). Therefore a positive lower bound for the stipulated signed weighted statistic gives a fixed positive lower bound for N⁻²∑_{h≥1}g_k(h/N)Re t_h, for each fixed k and R. This does not claim uniform constants in k or R.

Set ĝ(y)=∫g_k(t)e^{-ity}dt. It is real, even, continuously differentiable and supported strictly inside [−R,R]. Indeed sinc(εt) is the characteristic function of the uniform law on [−ε,ε]; its 2p-th power transforms to 2π times the 2p-fold box convolution, of class C^{2p−2}. Multiplication by t^{2k} takes (−1)^k times the 2k-th derivative of that compact kernel. For k=0, ĝ≥0 and is nonincreasing for y≥0: convolving an even unimodal nonnegative function with a centered interval preserves the property (differentiate the interval integral at y>0, obtaining f(y+ε)−f(y−ε)≤0). No monotonicity of ĝ is claimed at k>0.

Poisson summation with these conventions gives ∑_{h∈Z}g_k(h/N)e^{ihθ}=N∑_{j∈Z}ĝ(Nθ+2πNj); only the central term survives on [−π,π] for large N. Alternatively compute the Fourier coefficients of the periodic kernel by Fourier inversion; absolute convergence is guaranteed by the time decay. Pair h,−h and subtract the exact zeroth moment. One gets

    (2/N²) Σ_{h≥1} g_k(h/N) Re t_h
      = ∫₀ᴿ [−ĝ'(s)] [ A_N(s) − (d_S/N²) s/π ] ds.                   (4)

Indeed the uniform signed density d_S dθ/(2π) has zero nonconstant moments. Integrating ĝ against the remaining finite signed measure over the centered arc gives the anchored arc-count integral, valid including endpoint atoms because ĝ(R)=0 and by the fundamental theorem of calculus. For k=0, −ĝ'≥0 and ∫₀ᴿ(−ĝ')=ĝ(0)>0. Formula (4) and the positive lower bound give the **positive** signed excess in (1). For k≥1,
   
    ∫₀ᴿ (−ĝ'(s)) s^{2j+1}ds
      = (2j+1)∫₀ᴿ s^{2j} ĝ(s)ds
      = (2j+1)π(−1)^j g_k^{(2j)}(0)=0,    0≤j<k.

The last equality uses the exact zero of order 2k at t=0. Consequently (4) is unchanged if the linear baseline is replaced by **any** p∈O_k. Since ∫|ĝ'| is fixed and finite, this proves (2). In particular phase nonflatness cannot be explained merely by miscalibration of the aperture dimension or a few arbitrary smooth low-order coefficients.

## What remains open

This exact narrow angular test pulls the signed half-subgroup problem into the physically specified escape-channel spectrum of (3); it no longer asks for a full unweighted fourth design or for all individual h~N traces to be small. We have **not** evaluated this response near θ=0 for the literal K. The phase excess may come from many damped modes whose ordinary eigenvalues lie outside the microscopic arc; (1)–(2) are not raw eigenvalue counts. The companion box theorem concerns ordinary algebraic eigenvalues and has a larger O(log N/N) neighborhood. Neither theorem establishes signed Half deletion, J₂=−4/3 or weak Sine₂. The target and data are the ordinary fixed-map quantities, not a heat surrogate.
