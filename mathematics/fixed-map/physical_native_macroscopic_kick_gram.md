# Literal bare-propagated kick Gram at arithmetic Heisenberg lags and its actual prefix readout

Registered scope: **BGS-TRACE-942**.

Keep the native U_N=K_N M_N, K_N=e^(iN·10^−80 A_N), N=41^n, and T=5N/41. All scalar products and norms below are normalized Hilbert--Schmidt; write tr_N=Tr/N. Let d=41^e|N, d²|N, C_a=M_N^(aT/d), K_a=C_a K_N C_a^*, and X_a=K_a−tr_N(K_N)I, for a modulo d. Scalar phases of the metaplectic powers do not affect K_a. For r modulo d put ord_d(r)=d/gcd(d,r), including ord_d(0)=1.

**Phase-aware stationary Gram.** For a sufficiently small fixed ε>0 and every d≤N^ε, the whole centered Gram G_N=(<X_a,X_b>) differs by o(1) in operator norm from the deterministic circulant

    G_d^0(a,b)=ord_d(a−b)^−2.                                              (1)

More precisely its error is O_τ(d³(d/√N)^α+dN^−2γ), with some α,γ>0. For a normalized DFT index ν modulo d, put r=min(v_41(ν),e), with r=e for ν=0. The comparison eigenvalue is

    Λ_ν=1+41^−1(1−41^−r)−1_(r<e)41^(−r−2).                              (2)

In particular d||d^−1Σ_a X_a||² is Λ_0+o(1)=42/41−1/(41d)+o(1). For d=41 the lags aT/41 are genuine Heisenberg separations and every off-diagonal entry tends to 1/1681. More generally with growing d there are many macroscopic differences, including the fixed separation T/41 whenever d≥41. This falsifies even phase-sensitive scalar iid/orthogonal kick decoupling uniform up to those lags, not models retaining the torsion moments. It is not a freeness claim.

**Actual chronological readout, for each fixed d.** Put R_m=M_N U_N^(m−1), z_m=tr_N(U_N^m), all integer m. Then

    <K_a^*,R_m> = ord_d(a)^−2 z_m + o(1),                                  (3)

uniformly in m. In particular (3) applies to m=11T,12T,13T,14T with the literal fully kicked prefix. If S_d=span{K_a^*}, the exact orthogonal projection obeys

    P_(S_d) R_m = z_m K_N^*+o_(HS)(1)                                 (4)

uniformly in m. These phase-aware probes are therefore collinear readouts of precisely the original unknown scalar. Their optimized Gram/Bessel inequality reduces to |z_m|≤1+o(1), not a new return bound. The polynomial-d result in (1) is only a comparison of the bare-propagated kick family; (3)–(4) are uniform m but fixed d. No unmarked canonical sign is asserted.

## 1. Exact torsion support, coefficient counts and normalization

Use the modular periodic Weyl basis D_v with exact M covariance of TRACE-786, namely physical_native_41power_two_clock_weights.md. Set Γ_d=(N/d)(Z/d)^2. The arithmetic LTE/order identity there gives L^(aT/d)≡I mod N/d. Thus C_a commutes with every D_(dw), and its Weyl expansion belongs exactly to A_d=span{D_v:v∈Γ_d}, by triviality of Weyl characters on the annihilator: ω(dw,v)=0 mod N for all w iff v∈Γ_d. More precisely write q=ord_d(a), so the kernel factor d_j of TRACE-786 (1) at j=aT/d equals N/q. Its inserted trace identity gives

    |tr_N(D_v^* C_a)| = q^−1·1_(v∈Γ_q).

This includes a=0, Γ_1={0}, so C_0=I. Thus there are exactly q² nonzero coefficients of modulus 1/q; their squared sum is 1, total absolute sum q, and the zero coefficient has modulus 1/q. At d=41 and a≠0 the count is exactly 1681 equal moduli 1/41, the normalized trace magnitude being 1/41, not 1/1681.

## 2. Uniform actual kick echo, including vanishing shifts and deck residuals

Write Φ for the real canonical flow of K_N at τ, in the sign convention of TRACE-747 (physical_native_ordered_coarse_packets.md, §1). On lifts Φ(x)=x+D(x), periodic analytic displacement D. The fixed-symbol first jet D=τ X_g+O_C^0(τ²) from the short flow integral (X_g=−J∇g/(2π) in that convention) shows both vector Fourier coefficients D_hat(e_1), D_hat(e_2) are nonzero: g_hat(1,0)=1/20−i/200 and g_hat(0,1)=(-3−4i)/1000 in the physical midpoint symbol, and X_g has the corresponding nonzero modes −iJ e_i g_hat(e_i). For example |X_g|∞≤20, Lip X_g≤1300 from TRACE-747 yield C^0 recoil ≤13000τ², far below either τ-scale coefficient. At nonzero d-grid shift c, at least one translation multiplier |e(c_i)−1| is ≥4/d; the *actual* D coefficient is already nonzero before this multiplication. Thus at d=41 the first-jet separation is on scale τ/41, safe against O(τ²); for growing d use the actual normalized translation-difference family rather than subtracting a fixed absolute O(τ²) error.

For physical torus shifts b,c corresponding to torsion labels v,w, compare

    E_{v,w}=tr_N(K_N^* D_v K_N D_w^*).

Its exact finite torus coherent-frame identity is the average, over N² packet centers x, of <K_N D_w ψ_x,D_v K_N ψ_x>, with the complex conjugation convention of the Hilbert scalar product. TRACE-747 §1 proves the exact frame average I/N, exact translations by b=−Jv/N and c=−Jw/N, and uniform O(N^−1/2) basic-marker localization for the single pure kick by its Duhamel/Gronwall calculation. Thus the respective centers differ by

    b−c + D(x)−D(x+c) mod the lattice.

On the complement of center mismatch ≤ρ, move the separated Weyl marker across the packet overlap; this bounds it by C_τ/(ρ√N). For c=0, b≠0, the mismatch is constant and ≥1/d, so outside this scale there is no exceptional set. For c≠0 use centered representative c∈[−1/2,1/2]^2 and define

    Y_c(x)=[D(x+c)−D(x)]/η(c),    η(c)=max_i |e(c_i)−1|.

This vector family has compact analytic closure on a smaller fixed complex strip. The integral divided difference in direction c/||c|| controls all derivatives since η(c)≥4||c||∞; a sequence c→0 has as limit the directional derivative of D divided by 2π times the maximum absolute coordinate of the unit direction. There is no constant member or limit: one of its two basis Fourier modes has vector modulus exactly |D_hat(e_i)| (or this property along a subsequence), by the definition of η(c). Thus for every x and parameter some positive directional derivative of some real component is nonzero. Compactness gives a finite covering by boxes and a uniform lower bound for some derivative order ≤r and a finite set of directions. One-dimensional divided differences in those directions bound any level sublevel set by C t^(1/r), uniformly in the level, as in TRACE-747 §3. Choose centered b,c for deck wraps; b−c+D(x)−D(x+c) stays in a fixed bounded box, so only O(1) integer wraps enter. For each such integer, mismatch ≤ρ implies a component of Y_c lies within C dρ of a level, since η(c)≥4/d. Thickening each good mesh point to its disjoint mesh square enlarges the divided-difference threshold by O(1/N) using uniform first derivatives of Y_c. The good fraction is ≤C_τ(dρ+1/N)^(1/r). When d≤√N select ρ=d^−1(d/√N)^(r/(r+1)); combining with C/(ρ√N) bounds every nontrivial torsion pair by

    |E_{v,w}|≤C_τ(d/√N)^α,    α=1/(r+1)>0.                              (5)

At (v,w)=(0,0) the overlap is exactly 1. This is a uniform correlation estimate for the actual literal kick, not just individual Weyl coefficient spreading or fixed shifts.

## 3. Gram, weighted modes, and exact sums

The exact scalar product <K_a,K_b> is tr_N(K^* C_(b−a) K C_(b−a)^*), including cyclic metaplectic scalars which cancel. Expand C in Γ_d. The zero/zero contribution equals |tr_N C|²=ord_d(b−a)^−2; all other pairs use (5). The two coefficient l1 costs total at most d² (or exact order²), so entry error is O_τ(d²(d/√N)^α). Schur whole-Gram error adds one d factor. Centering subtracts the all-ones matrix times |tr K|², of norm d|tr K|². The polynomial bound |tr_N K|=O(N^−γ) follows from TRACE-787 (M) at j=1 and v=0, since U_N M_N^−1=K_N (physical_native_uniform_mixed_trace_and_return_deletion.md). Thus choose ε<min{α/[2(3+α)],2γ,1/2}; the claimed operator norm error tends to zero.

To compute the exact comparison eigenvalues, group a∈Z_d by order 41^j. The DFT eigenvalue is 1+Σ_(j=1)^e 41^−2j c_(41^j)(ν), where c_(p^j)(ν)=p^j 1_(p^j|ν)−p^(j−1)1_(p^(j−1)|ν) by subtracting nonunits. The positive terms sum to 41^−1(1−41^−r) and there is a single negative term −41^(−r−2) if r<e. This gives (2). For any complex weights α, the squared norm of Σ α_a X_a is Σ_ν Λ_ν |hat α_ν|²+o(1)||α||², with unitary DFT. Thus it is a phase-sensitive whole-Gram statement, not an entry test standing in for a large matrix. The centered Gram remains nondiagonal even away from the zero DFT mode, e.g. unit ν have eigenvalue 1−1/1681.

## 4. Actual chronological prefix and why it does not yield scalar suppression

Use K_a R_m=C_a K_N C_a^* K_N^* U_N^m exactly. Each nonconstant torsion term in the expansion is of form E=D_v K_N D_w^* K_N^*. Since K_N=U_N M_N^−1 and bare covariance maps the same fixed torsion group to itself, E is exactly a two-translation echo D_v U_N D_(−L_equiv^−1 w) U_N^*; equivalently, its U_N^* conjugate has the form E^N_(b,c) in §1 of TRACE-804 (physical_native_critical_directed_sector_profile.md). For fixed d, TRACE-804 proves the commutant projection of every nonzero echo tends to zero in normalized HS: at every fixed nonzero adjoint lag the echo is graph-separated from its conjugate, so its fixed R-slot Cesàro average has squared norm tending to 1/R, then R→∞. The reason is the nonidentity analytic, area-preserving and identity-isotopic echo map and the prior no-identity-isotopic-centralizer-of-F^j argument; no quantum estimate for time m is involved. Hence uniformly in m, |tr_N(E U_N^m)|≤||projection_(commutant)E||₂=o(1). The (0,0) term is exactly |tr_N C_a|² z_m. Finite coefficient sums at fixed d give (3).

For (4), the inverse Gram for the actual K_a^* is bounded for fixed d: use (1) before centering, since the positive lower bound in (2) is at least 1−1/1681. The vector of inner products of R_m against K_a^* in (3) is z_m times the first limiting Gram column. The inner products of z_m K_N^* against this same frame are the same up to o(1) by §3. Invert this fixed positive Gram to get (4). In particular Cauchy/Bessel of these signed actual-prefix probes can cost only the already known scalar norm, since K_N^* is an actual vector in their span and saturates the putative inference. A genuinely non-collinear chronological probe or late spectral input is missing. Nothing here compares the deterministic V_N to CUE.
