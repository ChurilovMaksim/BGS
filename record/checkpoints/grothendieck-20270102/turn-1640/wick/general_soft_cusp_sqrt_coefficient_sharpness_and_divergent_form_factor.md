# The exact soft cusp and natural square-root induced coefficient cap are jointly sharp but do not control form factor

**General information obstruction.** This is not a counterexample to the literal physical BGS map. Construct a finite deterministic unitary with commuting positive aperture observable on cyclic time motifs. It realizes the stronger entire abstract hard-induced chain of 18e7725b, the soft Schur bridge 08984e0f, the boundary cusp (indeed stronger than 9d1f5634a), and the natural physical signed coefficient bound 9cb55550. Yet its canonical form factor can diverge with simple spectrum, or equal zero. In fact the O(sqrt(r)) active occupation coefficient cap is attained in this model. Thus no improvement to o(sqrt(r)) follows from these abstract data.

## 1. Return motif and soft aperture

Take the de Bruijn roof motif from 5a1a1e0c / 18e7725b, but replace integer rounding by max(2,round(...)), so every gap n_i≥2. This changes roof scaling by at most another O(1/b) in W1 and preserves all finite joint Exp and all-growing-q LLN proofs. Motif physical length T odd (one extra unit if necessary), d milestones, α=d/T→0. Repeat p times on each M=pT-cycle and take c odd copies, total N=cM. Each copy U_l=e^{iφ_l/M} S_M with φ_l=l N^-2/c, gives simple eigenphases. Choose p large so T≪logN if desired. Define hard P at milestones and soft positive diagonal C by value 1 at each milestone, 1/2 at its immediately following site (allowed by gaps ≥2), and zero elsewhere. Per motif there are exactly d unit and d half entries. Then a=tr_N C=3d/(2T)=(3/2)α, effective r=Na, while hard rank is Nα. The transition observable B=C(I−C) has mean α/4=a/6 exactly. The relative time-average averages of both C and B over T steps are **exact** scalar identities (and over any much longer window operator-relative error O(T/window)), unchanged by arbitrary diagonal phase tilts. Thus every abstract assumption of soft process equivalence and near-phase time-average concentration holds more strongly than required. The exact A=(I−C)U is nilpotent, since a unit milestone kills every complete excursion. Hard-induced de Bruijn and dual occupation chain unchanged; tiny block phases do not affect proper/partial delays.

## 2. Exact soft occupation polynomial and sharp signed coefficients

Write K_w=((I−C)+wC)U. It remains a weighted forward shift on each cycle, with per-motif product [w(1+w)/2]^d. If M does not divide m, the diagonal of K_w^m is zero. If m=jM, put n=j p d so a m=3n/2. Then exactly
    F_m(w)=Tr K_w^m=(Tr U^m) w^n ((1+w)/2)^n.
This is a complex signed trace identity, not an absolute envelope. On |w|=1, |F_m(e^{iθ})|≤N |cos(θ/2)|^n≤N exp(−c m a θ²) on principal angles (valid for all θ and zero m as well). At proportional clocks the coefficient at k=n+l is (Tr U^m) 2^-n binom(n,l), 0≤l≤n; all coefficients elsewhere zero. Thus
    sup_k |[w^k] F_m(w)|≤C N/√(ma)≤C√(N/a).
This equals the 9cb55550 scaling, without any positive orbit counting approximation. At divisible m in the band, |Tr U^m|/N→1 uniformly as in 18e7725b. The central coefficient l=floor(n/2) has magnitude asymptotic N sqrt(2/(π n)); k=3n/2+O(1)∼am∼r. By exact soft Schur trace identity (08984e0f (4)),
    |[z^m]Tr S(z)^k|=(k/m)|[w^k]F_m(w)| ≍ √r
at these clocks. Thus the natural cap can be saturated even with all abstract dynamical assumptions.

The physical weighted-shift product also satisfies an exact full soft guide loss over any observation window containing one motif: its operator norm on |w|≤1 is at most |w(1+w)/2|^d, hence squared deficit ≥c min(1,d[(1−|w|²)+|1−w|²]), in particular ≥c[(1−|w|²)+|1−w|²]. This follows by the two scalar factors and 1−|(1+w)/2|²=((1−|w|²)/2)+|1−w|²/4, using elementary monotonicity. Since each path traverses one complete motif, no semiclassical assumption enters. Take observation block length T≪log N, satisfying the abstract near-phase contraction used in cusp.

## 3. Exact stronger spectral cusp and failure of pair UI

The soft Schur return S(z) is contractive by the exact block proof of 08984e0f. At |z|=1, any nonzero eigenvalue ξ gives w=ξ^-1=ρ e^{-iψ}, ρ≥1, for which det(I−zK_w)=0. On some cycle this means the product of its weights around the cycle has modulus 1:
    |w(1+w)/2|^{p d}=1,
hence ρ|1+w|=2. Squaring,
    ρ²(ρ²+2ρ cosψ+1)=4.
As ρ≥1 and |1+w|≥ρ−1, necessarily ρ≤2. Rewrite as
    [ρ²(ρ+1)²−4]=2ρ³(1−cosψ).
The left factors as (ρ−1)(ρ+2)(ρ(ρ+1)+2), whose latter two factors are bounded above on [1,2]. Therefore
    1−|ξ|=(ρ−1)/ρ ≥ c(1−cosψ)
uniformly, even stronger than the cusp with J loss. Eigenvalue zero is trivial. All spectral confinement is thus present.

However the actual original spectrum is unchanged from the multi-cycle comparator: simple clusters, |Tr U^m|/N→1 uniformly when M divides m in canonical band, zero other m. Consequently V_N∼c ∫w=(8/3)c→∞ if c→∞. Under uniform microscopic origin weak law is empty while mean intensity is one, hence no pair UI. The single-cycle version c=1 has V_N=0 on the same band and rigid spectrum; it satisfies the same local/global return laws and soft coefficient upper bound (there are no divisible clocks in this band, so saturation here refers to the many-cycle comparator).

All assumptions used by the general Schur bridge, operator loss/cusp conclusions, relative averaging, and signed coefficient cap are therefore compatible with radically nonuniversal spectra. The actual native BGS map has additional geometry and noncommuting Weyl structure not reproduced by this model. It is that model-specific repeated closed-word interference—not the abstract roof data or the cap—that must yield a further cancellation.
