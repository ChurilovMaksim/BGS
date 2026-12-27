# Literal 41^30 full canonical excess through quadratic Cartan collision control

**BGS-TRACE-806.** On the original unmodified U=e^{isA}M, s=τN, fixed τ=10^-80, zero phase, at N=41^30 the full canonical squared tent is >21.19, against finite Haar CUE <8/3. At each exact bare revival m=kT, k=11,12,13,14, T=5N/41, the actual normalized squared trace is >1−.024². This extends the four levels 26..29 of the one-Abel scalar proof; no result for n≥31 or an infinite subsequence follows, and the alternative smoothed clock weight is not treated.

## Complete earlier one-Abel estimate at 41^26–41^29 (27 December independent reconstruction)

Let \(s=N/10^{80}\), \(a=1.151\), and \(L=\lfloor1/s\rfloor\le T\). The nonscalar Weyl tracks have no repetition within each such block, so every prefix \(q\le L\) obeys \(\|\sum_{j<q}A_j\|_{2,\mathrm{norm}}\le a\sqrt q\). For \(B_j=e^{isA_j}-I\) the Taylor remainder is at most \(a^2s^2/2\) in operator norm. Thus the prefix sum \(H_q=\sum_{j<q}B_j\) satisfies
\[
  \|H_q\|_{2,\mathrm{norm}}\le as\sqrt q+\tfrac12 a^2s^2q.
\]
The ordered product \(P_l\) of its first \(l\le L\) unitary factors satisfies \(P_l-I=\sum_{j<l}P_jB_j\). Summation by parts with \(\|P_{j+1}-P_j\|\le as\), \(\sum_{q<L}\sqrt q\le2L^{3/2}/3\), and \(\sum_{q<L}q\le L^2/2\) gives, uniformly for every shorter block,
\[
  \|P_l-I\|_2
  \le as\sqrt L(1+2asL/3)+\tfrac12a^2s^2L(1+asL/2)
  \le2.04s\sqrt L.
\]
Here \(sL\le1\), \(\sqrt{s}<10^{-16}\), and the strict constant is bounded by rational arithmetic. Concatenating at most \((m+L)/L\) blocks by exact unitarity and \(m\le70N/41\) yields distance from identity bounded by
\[
  2.04\bigl[(70/41)Ns^{3/2}/\sqrt{1-s}+\sqrt{s}\bigr]<.003
\]
for \(N=41^n\), \(26\le n\le29\), using the exact rational squared check \(N^2s^3/(1-s)<(845\cdot10^{-6})^2\). At the same four scalar bare clocks, the normalized squared trace is therefore greater than \(1-.003^2\). Multiplying by the exact total canonical weight \(16\cdot2228/1681\) gives \(V_N>21.2\). These are four finite dimensions, not a bound on an infinite sequence or on the next levels. The exact arithmetic and the independent derivation are archived in [TRACE802–808 audit](../../record/audits/legacy_batch50_20261227/trace802808.md).

## Local quadratic collision bound

Use the modular midpoint Weyl basis, in which Egorov is exact. The two split Cat coordinate multipliers are λ and λ^−1, with λ=3+2√2 (or inverse), √2 chosen as 17 mod 41 and lifted by Hensel. λ has order T_w=5·41^(w−1) modulo 41^w, via the exact S^5−I=41[[82,116],[58,82]] quotient invertible modulo p=41. Every nonzero native Fourier mark has both split coordinates units at p=41: its norm is a unit because in the (horizontal, vertical) Weyl convention the invariant is p_mark²−2q_mark², |p_mark|≤1, |q_mark|≤9, and none of twice the squares 1..9 is 1 mod41. Scalar mark, if any, may be removed from A; it only changes a global phase. Fourier mass is a<1.151, as in TRACE-672's strengthened finite section.

Fix any two native nonscalar marks and an interval of L≤T kick slots, with L chosen below. Write their transported split coordinates as (X,C_a/X) and (Y,C_b/Y), with norms C_a,C_b units and the first coordinates proportional to λ^i, λ^j. Product Weyl has label (X+Y,C_a/X+C_b/Y) and scalar phase of modulus 1. Its squared-colllision count over the interval square bounds the squared normalized HS norm of the sum over ANY subset of pairs, including each triangular prefix needed below. To collide with a pair (X',Y') put X'=X+D, Y'=Y−D. If d=i'−i=0 then X'=X, Y'=Y, giving exactly L² choices. Otherwise the second-coordinate equality is
    D [C_a Y(Y−D)−C_b X(X+D)] ≡ 0 mod N.
If r=v_p(D)≥1, the allowed nonzero lags d are multiples of T_r, at most 2L/T_r. Modulo p^(n−r) the resulting quadratic in Y has unit derivative 2Y−D on units, hence ≤2 root residues. An orbit interval visits each such residue at most 1+L/T_(n−r) times. There are L choices of X; summing r=1..n−1 gives at most L²+270 n L³/N, using Σ_r (1/T_r)≤41/200 and T_r T_(n−r)=25N/41².

If D is a unit, let t=λ^d and c=C_b/C_a. The quadratic discriminant is X² f(t), f(t)=(t−1)²+4ct, again by direct completion of square. If c≡1 mod p, f(t)=(t+1)² mod p is nonzero as t belongs to an odd order-5 group. Otherwise the discriminant 16c(c−1) of f is a unit, so f has at most two simple roots modulo each p^w, w≥1. For a fixed lag d, a p^n square root of the discriminant has multiplicity ≤2 p^(v/2), v=min(n,v_p f(t)), allowing possibly zero solutions. Bound p^(v/2) by Σ_(w=0)^v p^(w/2). At most 2(1+2L/T_w) lags |d|<L have v≥w. Summing the geometric series gives ≤20L+6√N candidate Y roots over all these lags: the w=0 term is ≤4L; the √N term is ≤4√N/(1−1/√41)<6√N; the remaining term is (8/5)L Σ_(w≥1)41^(1−w/2)<13L. Each root mod N occurs at most once in the interval, and X has L choices. Hence the unit-D count is ≤20L²+6L√N.

For √N≤L<10^-10 N and n=30, total collisions are <36L². Thus by triangle over the finite Fourier list with l1 mass a, for any subset of pair slots,
    ||Σ_(i,j in subset) A_i A_j||_{HS,norm} ≤6 a² L <8 L,
where A_i=M^i A M^-i. This is a true matrix bound and requires no approximating commutativity. Also ||Σ_i A_i||_2≤a√L when summing a block by the no-repetition of each Weyl track. All estimates apply uniformly to shorter sub-blocks or prefixes using the same containing interval L and corresponding upper bounds.

## Exact double Abel summation and the finite bound

Fix an ordered block (indices relative to its start), let B_i=e^(is A_i)−I and let P_i be its first i exact unitary factors, P_0=I. Identity by expanding P_j−I once:
    P_L−I = Σ_i B_i + Σ_i P_i D_i,      D_i=B_i Σ_(j>i)B_j.
Use ||B_i||≤a s and ||B_i−isA_i||≤a²s²/2. For every prefix q, the collision lemma applied to pairs i<q, j>i gives ||Σ_(i<q)D_i||_2≤8s²L+2s³ L², since each B_i B_j differs from −s²A_iA_j by ≤a³s³ in operator norm. Abel in i and ||P_{i+1}−P_i||≤a s prove the block bound
    Δ≤a s√L + a²s²L/2 + (1+a sL)(8s²L+2s³L²).
A shorter block obeys the same Δ; it uses only the corresponding smaller sums, bounded by the containing L. For m steps concatenate at most (m+L)/L such blocks and use unitarity to telescope their distances, giving (m+L)Δ/L. No Magnus convergence assumption is made, and no truncation error grows with the full turn.

Let D=10^80, N=41^30, s=N/D, x=2^20, and L=floor(xD/N). Exact rational guards: √N<L≤T, L<10^-10N, Ns^(3/2)<9.1, Ns²<1.42·10^-15, m+L<1.708N for all four clocks, sL≤x and sL≥x−1>1023². The contribution from the first term in (m+L)Δ/L is therefore <1.151·1.708·9.1/1023<.0175. The rest is <1.708·1.42e−15 [ .663+(1+1.151x)(8+2x)] <.00614. Sum <.024. Since M^m is scalar at these clocks, the exact unitary chord gives the stated trace squares. With the four canonical clock weights summing to 16·2228/1681, positivity of all other summands gives V_N>(1−.024²)16·2228/1681>21.19.

Reproduce the exact dimension and comparison guards with `replay_rare_scalar_cartan.py`. Earlier finite baseline: [TRACE-786](physical_native_41power_two_clock_weights.md). Native Fourier mass and the first Abel step: [TRACE-672](physical_native_plateau_deficit_7power.md). The result is not uniform as dimension grows at fixed coupling.

