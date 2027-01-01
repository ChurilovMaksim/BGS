# Planck-Gaussian colors on the actual corrected W6 lift: dimension-free local nuclear blocks and exact first-return colored determinant

**Scope.** The exact original TRACE765 corrected prequantum lift E_N of the fixed odd physical matrix, not a new scalar stationary approximation. Analytic colors at spatial Planck scale N^-1/2 can be inserted as genuine bounded multipliers on this lift without a small derivative Taylor expansion. Each local colored block is uniformly trace class in N, and the complete first-return/fermionic color determinant is exact in all short and repeated flights. This gives a route to one-shore signs for unrelated orbit profiles, preserving the original unmarked corrected determinant (whose actual spectral comparison is known). It does not show the color-resolved corrected primitive amplitudes equal the literal W6 color amplitudes termwise, or the full canonical universality.

## 1. Exact split and Gaussian weighted coefficient lemma

Use TRACE765 B,D. Physical multiplication by e(d·x) factors exactly in the guiding N-dimensional space and transverse/vertical packet space as W_d⊗D_d⊗I_v, D_d=exp(ε S_d), ε=N^-1/2. For all d∈Z² (not only the finite kick harmonics), D_d is the real oscillator Weyl displacement by O(ε|d|) in packet coordinates. The packet norm is the weighted L² coherent-transform norm with multiplier exp{θ(⟨p⟩−⟨q⟩)+δ(⟨p⟩+⟨q⟩+|m|)}, θ=.1, |δ|≤.02. Weyl covariance of coherent packets is exact up to unit phase, and the logarithmic weight has uniformly bounded Lipschitz constant in (q,p). Consequently

    ||D_d||_(Hδ→Hδ)≤exp(C ε|d|).                           (1)

This is a linear exponential displacement bound, no derivative expansion and no artificial holomorphic oscillator exponentiation. For fixed two packet radii δ2>δ1, the radius inclusion J=I_N⊗j is HS with transverse/vertical ||j||_HS finite independent N (TRACE765 D). Consider a physical multiplier b with Fourier coefficients satisfying

    Ω_N(b)=Σ_(d∈Z²)|b̂(d)| exp(C|d|/√N)<∞,
    Γ_N(b)=N Σ_(r∈(Z/N)²)(Σ_(d≡r modN)|b̂(d)| exp(C|d|/√N))². (2)

By (1), ||M_b||≤Ω_N(b) on every fixed Hδ. Its localization relative to the radius gap enjoys the stronger exact Hilbert–Schmidt estimate

    ||M_b J||_HS² ≤ ||j||_HS² Γ_N(b).                      (3)

Indeed ordinary odd Weyls form an exact orthogonal basis in HS on guiding space, norm²=N, with aliases d≡r modN differing by unit signs. Group the absolutely convergent Weyl/packet sum by residue and use orthogonality first, then the triangle inequality for the transverse HS grouped aliases, controlled by (1). This removes the guiding dimension from a local aperture, not a heuristic number of Planck cells.

Use a fixed small positive constant σ (independent of N) and translated periodized positive Gaussian

    b_c(x)=Σ_(n∈Z²) exp(−π N |x−x_c−n|²/σ²).

Its exact Fourier coefficients are σ²/N · e^(−πσ²|d|²/N)e(−d·x_c) in ambient unit torus coordinates. For any fixed C, Ω_N(b_c)≤C_σ and Γ_N(b_c)≤C_σ, uniformly centers and N. Proof: complete the square in the Gaussian times exp(C|d|/√N) and sum over lattice scale √N, giving Ω bound. For Γ aliases, take centered residues r; the Gaussian tail of d=r+Nn, n≠0, is exp(−cN|n|²) (boundary residue magnitude near N/2 still exp-small). One may bound weighted alias sum by Cσ²/N exp(−c|r|²/N+C'|r|/√N), uniform N, by gaussian decay and fixed σ. Sum its square over residues, multiply by N; the total is O(1). This includes both directions and all ordinary parity aliases, not an independence statement. Thus Planck aperture multiplier is bounded with localized radius-gap HS norm O(1) even though its jth derivatives grow N^(j/2).

## 2. Exact positive Gaussian color partition and uniform frame maps

Choose integer L=ceil(√N/a), with fixed a>0 sufficiently small relative to σ and the fixed displacement-weight constants in (1). Take chart centers on the full torus grid (1/L)Z², M=L²=O(N) colors; define b_c as above and

    S_N(x)=Σ_c b_c(x)^2,   d_c(x)=b_c(x)/√S_N(x),  χ_c=d_c².

These are genuine positive analytic functions with Σ χ_c=1 exact, not orthogonal hard cells. Constant S0=∫S_N ≍L² σ²/N≍σ²/a² (strictly positive fixed). The Fourier series of S_N has only d divisible by L in each axis, by exact grid translation. Coefficients of b_0² are convolution of Gaussian coefficients, so for a uniform c>0,

    |(b_0²)^hat(d)| ≤ Cσ²/N · exp(−cσ²|d|²/N).

Its constant term ≥c'σ²/N (Gaussian square integral or Fourier square norm). Hence the weighted Wiener norm Ω of S_N/S0−1 is bounded by a fixed Gaussian sum over nonzero d=L n, tending to zero as a→0 even after exp(C|d|/√N); choose a sufficiently small so this norm <1/2 (including all packet constants). The inverse square root S_N^−1/2 therefore has uniformly bounded weighted Wiener norm by its convergent binomial series, and only Fourier labels divisible by L. The weighted alias-ℓ² norm in (2) obeys the ordinary convolution estimate

    Γ_N(fg)^(1/2) ≤ Ω_N(f) Γ_N(g)^(1/2),                  (4)

by grouping weighted absolute Fourier sequences mod N and finite Young ℓ¹−ℓ². Therefore Ω_N(d_c),Γ_N(d_c) bounded uniformly again. Their Fourier series are translates of one symbol d_0, since denominator is grid periodic. Moreover the **grid-scale** grouped ℓ² bound

    M Σ_(r∈(Z/L)²) (Σ_(d≡r modL)|d̂_0(d)| e^(C|d|/√N))² ≤ C   (5)

holds by the same Gaussian alias estimate for b_c now stride L~√N/a, and by weighted convolution with denominator Fourier support on LZ². More explicitly take centered residues r∼[-L/2,L/2]²; gaussian aliases in d=r+Ln are summable with uniform constants depending on a,σ, and weighted absolute sums bounded by C/N exp(−c'|r|²/N), after completing squares and shrinking c'. Multiplying squared sum by M~N gives constant. The denominator multiplier scales by its bounded Ω factor in this grouped algebra, preserving estimate (5).

Define V:Hδ→⊕_c Hδ by (Vv)_c=M_(d_c)v, and W:⊕ Hδ→Hδ by W(v_c)=Σ M_(d_c)v_c. Exact physical multiplier identity gives WV=I. Both maps have operator norms O(1) independent N (not the crude √M bound): for V, expand center phases and use exact finite grid Parseval

    Σ_c ||M_(d_c)v||² = M Σ_(r modL)||Σ_(d≡r modL) d̂_0(d) W_d D_d v||²
                 ≤ C ||v||²

by (1),(5). For W apply same argument to adjoint analysis using (W_dD_d)*, whose operator norm has the same bound; center phases conjugate but Parseval unchanged. These are bounded maps on the **actual adapted packet Hilbert space**; W need not be V* in this norm and no contraction property claimed. Their oblique range projector VW has uniformly bounded norm, exact idempotent. This is stronger than treating M many colors as separate O(√M) costs per return.

The corrected E_N has a uniform positive radius gain by the actual bare+small-kick proof TRACE765 D (choose two smaller separated intermediate radii inside its gain). Factor a local mark A_c=M_(χ_c)E_N=M_(d_c)M_(d_c)E_N through two such gains. Apply (3) for each M_(d_c) times its radius inclusion and the uniform bounded E_N into higher radius. This proves

    ||A_c||_1 ≤C,   Σ_c A_c=E_N,   ||E_N||_1=O(N).        (6)

Also the block V_i E_N W_j=M_(d_i)E_N M_(d_j) has HS/nuclear bounds obtained by radius inclusions; for the diagonal block trace norm O(1), cyclically factor both localized marks across gaps (for off-diagonal use analogous bounds, or simply choose compatible gain placement). Uniform O(1) for A_c is the central new estimate; not claiming every off-diagonal independently small or local rank exactly one. It comes from exact Weyl HS normalization, not Planck Taylor derivative estimates from previous smooth-mark results.

## 3. Exact colored corrected primitive determinant and all-return Schur resummation

Define corrected colored transfer E(t)=Σ_c t_c A_c on original lift for commuting formal variables t_c. It is trace class for each finite N and any fixed variables, and its exact periodic-root trace is the original corrected vertical-inclusive trace weight times chronological scalar product ∏_(j=0)^(m−1) Σ_c t_c χ_c(F^j x). This follows by the TRACE765 G graph trace with inserted base multipliers: their real L² multiplication and bounded packet realizations coincide on Hermite core by absolutely convergent Fourier series; vertical fibre is unchanged; trace heat regularization is exactly the same fixed-N argument. There is NO smallness or bounded derivative assumption needed here, since it is an exact fixed-N trace identity and (2) ensures bounded packet multiplier. For all colors t=1, E(t)=E_N exactly. Thus the Fredholm determinant D(z,t)=det(I−zE(t)) is an exact signed one-shore *color-occupancy refinement* of the original corrected primitive pseudo-orbit generator, including proper repeats, vertical factors and arbitrary disconnected numerator cycles. The mixed numerator ratio D(C,t)/D(A,1) and any lower-shore factors uses arbitrary such color variables; summing all colors at t=1 recovers the original unmarked corrected determinant with its established actual U_N comparison. No literal true W6 termwise color identity or small transverse perturbation falsely inferred.

Use V,W of §2 on color direct sum, and diagonal color operator T=diag(t_c). Sylvester gives exactly

    D(z,t)=det(I−z T V E_N W),                            (7)

since W T V=Σ t_c M_(χ_c) and det(I−AB)=det(I−BA). Put ℰ=V E_N W; note its nonzero band is similar to E_N by exact WV=I, and complement kernel oblique. Its blocks are M_(d_i)E_N M_(d_j). For any selected set of colors P and Q its complement, the exact Fredholm Schur determinant splitting as germs is

    D(z,t)=det_Q(I−z T_Q ℰ_QQ)
                det_P[I−z T_P ℱ(z,t_Q)],              (8)
    ℱ(z,t_Q)=ℰ_PP+ z ℰ_PQ (I−z T_Q ℰ_QQ)^−1 T_Q ℰ_QP.

The latter resolvent sums all exact open return paths through Q, including all short flights and repeated intermediate colors, in original time order. It retains all physical scalar/vertical corrections of the corrected lift. This is precisely an exact induced first-return determinant of the corrected color transfer; it does not rely on identifying clean long-flight source libraries or trimming near-boundaries. Its expansion in numerator color visit counts supplies exact fermionic sign cancellation across all reconnections at operator level, independent of any lower shore. On the other hand ℰ is not a unitary colligation in this adapted Hilbert norm; (8) alone does not give a dimension-free Schur contraction. That additional bound must be proven or replaced by an exact physical unitary lift, not assumed from bounded V,W.

As one rigorous consequence of (6), the exact signed color coefficient estimate is

    |[t^r] det(I−zΣ_c t_c A_c)| ≤ |z|^|r| Π_c ||A_c||_1^r_c / r_c!. (9)

Proof expand the trace-class determinant in alternating exterior tensors or its polarization (finite-rank approximation then trace norm limit). The rank-one nuclear expansions of each A_c give the usual product volume estimate for the alternating determinant, and multinomial factor |r|!/Πr_c! cancels determinant's factorial. Thus each local numerator occupancy has its own uniform factorial, **before** any absolute sum over classical trajectories. This coefficient statement is valid even for long repeated flights and arbitrary unrelated lower-shore records. It is not by itself enough to bound the complete positive ratio at microscopic radii: denominator inverse and sum over O(N) colors can still be large, and one must retain actual signed mixed-degree cancellations or obtain a suitable induced Schur contraction. Nor does an O(1) nuclear norm imply local rank-one at a sub-Planck chart (uncertainty and transverse coupling matter). In particular generic rigid-clock unitary comparators also have a coherent-state color expansion; local nuclear bounds alone cannot force Sine₂.

The central new literal-corrected bridge is thus exact Planck-scale smooth color occupancy on the actual W6 lift, with bounded local blocks and bounded global analysis/synthesis maps, and exact all-return determinant on those colored blocks. It goes beyond previous smooth marks requiring small derivative expansions; it still leaves the decisive actual coherent Schur/generic unmatched cancellation and full spectral universality open.
