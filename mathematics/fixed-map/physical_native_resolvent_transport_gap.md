# The genuine two-resolvent transport has a contraction gap across all angular resolutions

**BGS-TRACE-479 (scoped).**

Consider the literal odd-dimensional U=exp(iNτA_N)M_N at fixed τ=10⁻⁸⁰. Let V=U (forward) or V=Uᵀ (reverse), and Y_U(a)=U(I−a U)⁻¹ for |a|<1. Set
~~~
    s_i=Σ_j |Y_U(a)_(ij)|²,    t_j=Σ_i |Y_V(b)_(ij)|²,
    K̂_(ij)=Y_U(a)_(ij) conjugate(Y_V(b)_(ij))/√(s_i t_j).
~~~
All marginals are positive. Denote by Q_s the orthogonal projection off the vector (√s_i)_i, and similarly Q_t. Write Δ=min(1−|a|,1−|b|), and L_N≈c log N. There is c_τ>0, independent of a,b and all sufficiently large odd N, such that with
~~~
                 g_N(Δ)=c_τ min(Δ, Δ² L_N)
~~~
one has
~~~
    forward:   ||Q_s K̂ Q_t|| ≤ 1−g_N(Δ);
               ||K̂|| ≤ 1−g_N(Δ) min(1,|a−b|²) ;
    reverse:   ||K̂|| ≤ 1−g_N(Δ).                                        (1)
~~~
For a=b in the forward case, s=t and K̂ has the exact Perron singular mode √s, with eigenvalue 1. Equivalently, |Y_U(a)_(ij)|²/s_i is a stochastic matrix with stationary mass proportional to s_i. The first line is a nontrivial gap on its actual stationary complement. At true microscopic angular resolution Δ≈1/N, (1) gives a positive, though small, lower bound of order log(N)/N² on that singular gap. It gives no microscopic spectral pair estimate.

At a fixed radius r<1, or for equal radii |a|=|b|=r_N with (1−r_N)log N/loglog N→∞, the uncentered reverse and centered forward statements hold with gap ≥c_τ(1−r_N) for the simpler raw normalization (1−r_N²)Y_U(a)∘conjugate(Y_V(b)), using ordinary projection off the constant density. Here ∘ is entrywise multiplication. These estimates are about the true resolvent transfer of the unmodified matrix at fixed τ, not a phase-averaged return. They do **not** make the unnormalized I+T⁺ from the [time-gap renewal](physical_native_disjoint_renewal_bridge.md) accretive or zero-free. A [literal finite counterexample](physical_native_resolvent_nonaccretivity.md) even has a genuine radial zero inside the unit disks.

## Exact sandwich and a two-sided Dirichlet bound

Put g=min(1−||P−J||,1−||B||)>0 uniformly eventually, where P_ij=|U_ij|², B_ij=U_ij conjugate(U_ji), J is the uniform projection. This is the established pair of actual [position and reversal gaps](physical_native_equal_occupation_ramp.md). Also δ_N=max_i |U_ii|≤A/√N by [native flatness](fixed_power_plane_comb_flatness.md). No resolvent commutation with a diagonal weight is assumed.

For any diagonal matrices D,E with entries d_i,e_i define G=DU−VE and C=aE−bD. Direct multiplication gives
~~~
       (I−bV)(D Y_U(a)−Y_V(b) E)(I−aU) = G+VCU.                         (2)
~~~
Because V_ii=U_ii in both branches, cyclicity and unitarity give the exact Hilbert–Schmidt cross term
~~~
       Tr(G* V C U) = Σ_i (conjugate(d_i)−conjugate(e_i)) C_ii U_ii.       (3)
~~~
In the forward case let d̄,ē be the unweighted means, d'=d−d̄1, e'=e−ē1. The native gap gives
~~~
 ||G||_F²≥g(||d'||₂²+||e'||₂²)+N|d̄−ē|² .
~~~
Indeed the cross term on d',e' is ⟨d',P e'⟩. In the reverse branch it is the entrywise conjugate of B instead of P; thus ||G||_F²≥g(||d||₂²+||e||₂²). Both give ||d−e||₂²≤(2/g)||G||_F². Therefore the magnitude of (3) is at most δ_N√(2/g)||G||_F||C||_F. Once δ_N√(2/g)≤1/2, (2) implies
~~~
 ||D Y_U(a)−Y_V(b) E||_F² ≥ (||G||_F²+||C||_F²) /
                                  [2(1+|a|)²(1+|b|)²].                    (4)
~~~
Everything in (2)–(4) is finite-dimensional, with *no blowup* in the sandwich as a,b approach the unit circle.

For arbitrary input/output vectors f,g₁ take d_i=f_i/√s_i, e_j=g₁_j/√t_j. The left side of (4) is ||f||²+||g₁||²−2 Re⟨f,conjugate(K̂)g₁⟩. Conjugating both test vectors recovers K̂ with the same singular norms; the stated positive marginal vectors are real. This formula alone gives ||K̂||≤1. If f⊥√s then Σ s_i d_i=0 and
~~~
 ||f||²=min_λ Σ_i s_i |d_i−λ|² ≤(max_i s_i)||d'||² .
~~~
The analogous right-hand bound holds for g₁⊥√t. Thus writing M=max(max s_i,max t_j), (4) bounds the forward projected deficit below by c_τ/M in singular norm, and the same for the full reverse norm without centering.

For unequal forward complex energies, the means in ||G||²+||C||² supply N(|d̄−ē|²+|a ē−b d̄|²). The 2×2 matrix with rows (1,−1), (−b,a) has determinant a−b and norm ≤2; hence this term is at least N|a−b|²(|d̄|²+|ē|²)/4. Together with the centered native gap, the forward full deficit is bounded below by c_τ min(1,|a−b|²)/M. These singular norm bounds follow from the bilinear inequalities by separately choosing phases on any two unit test vectors. If a=b and V=U the full mode cannot contract: Y_U(a) is normal so its individual squared row and column sums agree, K̂√s=√s and K̂*√s=√s.

**Abstract comparison.** The same sandwich gives the full exact-marginal estimate for any two unitary matrices U,V in specified bases for which ||U∘conjugate(V)||≤1−g and max_i(|U_ii|,|V_ii|) is small compared to √g. Equality of their diagonals is not needed in this fully gapped case: the cross term is Σ_i[conjugate(d_i)V_ii−conjugate(e_i)U_ii]C_ii, bounded by √2 δ (||d||²+||e||²)^(1/2)||C||_F. Thus the same proof gives a full singular deficit ≥c g/M, even for two different unitaries. Any upper bound on their individual row/column Poisson masses may then be inserted. The forward self branch retains the stronger explicit mean-mode separation above. This abstract version is conditional on the specified one-step gap; no gap is inferred for an arbitrary companion map.

## Marginal control at microscopic and mesoscopic scales

Let μ_i be the spectral probability of U in coordinate i. The same probabilities apply to Uᵀ because all its power diagonals are identical. Its nth Fourier coefficient has modulus |(U^n)_ii|≤min(1,A^|n|/√N) for n≠0. Choose L=⌊c log N⌋ so that Σ_(1≤n≤L)A^n/√N≤C N^(−1/4) for a sufficiently small c>0. The order-L Fejér kernel is ≥c'L on an angular interval of radius 1/L and has Fourier coefficients of size ≤1 and mean 1. Its convolution with μ_i is uniformly bounded there and everywhere by 1+O(N^(−1/4)). Covering arcs gives μ_i(I)≤C(|I|+1/L), uniformly also when the arc shrinks below the Fourier scale.

The marginal s_i is ∫|1−a exp(iθ)|⁻² dμ_i. For r=|a|≥1/2, the denominator is bounded below by c[(1−r)²+dist(θ+arg a,2πℤ)²]. Split at length 1−r and use dyadic angular intervals in the last arc estimate. This gives
~~~
       s_i≤ C[(1−r)^(-1)+(L (1−r)²)^(-1)] .
~~~
The same bound for t_j holds with |b|, and r<1/2 is covered by the trivial estimate 4. Thus 1/M≥c min(Δ,LΔ²), proving (1) at all resolutions. The auxiliary matrices may be ill-conditioned near eigenangles; exact marginal normalization is part of the theorem.

For the unweighted result use the uniformly convergent Poisson Fourier series to compare α_i=(1−r²)s_i to 1:
~~~
        max_i |α_i−1| ≤ C[N^(−1/4)+r^(L+1)/(1−r)] .
~~~
There is the same bound on β_j=(1−r²)t_j. For fixed r this is o(1); for the given mesoscopic condition it is o(1−r) (equivalently the exponentially small second term may be compared directly to (1−r)², before division). The raw transfer is diag(√α) K̂ diag(√β); also the projectors off √α,√β differ from the ordinary constant complement by O(max|α−1|+max|β−1|). Substitution into (1) gives the advertised raw estimates, uniformly in the two angles. There is also a sharp description of the one forward density mode. For arbitrary a,b let r=max(|a|,|b|), ε_N(r)=C[N^(−1/4)+r^(L+1)/(1−r)], and let K̃ denote the raw kernel with normalization sqrt((1−|a|²)(1−|b|²)). Set χ=sqrt((1−|a|²)(1−|b|²))/(1−a conjugate(b)). Commuting resolvents of U give the exact identity
~~~
 (1−a conjugate(b))Y_U(a)Y_U(b)* = (I−aU)⁻¹ + (I−conjugate(b) U*)⁻¹ − I .
~~~
Row and column sums of K̃ are both χ times 1+O(ε_N(r)), uniformly in coordinate: they are diagonal entries of the displayed product or its reordered commuting form. It follows with Q=I−J that
~~~
             ||K̃−χ J−Q K̃ Q|| ≤ C ε_N(r).
~~~
Consequently |χ|−Cε_N≤||K̃||≤max(|χ|,1−c_τ(1−r))+Cε_N in the fixed/mesoscopic raw regime. Here 1−|χ|²=|a−b|²/|1−a conjugate(b)|² exactly. In particular for fixed energies with |χ|>1−c_τ(1−r), the top singular value tends to the explicit |χ|, and the rest are uniformly separated from it by this strict margin (singular value perturbation for a rank-one orthogonal block). An analogous conclusion holds in shrinking windows whenever the margin dominates ε_N. A coincidence of energies leaves χ=1. The raw bulk spectrum is not identified by this observation.

This does not assert invertibility or accretivity after multiplying the kernel by r²/(1−r²) inside the unnormalized renewal determinant. No assertion about a Heisenberg-time trace or the unmodified BGS conjecture follows.
