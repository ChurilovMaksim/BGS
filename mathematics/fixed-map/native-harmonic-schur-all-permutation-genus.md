# Harmonic Schur convolution: all-permutation relative native Heisenberg entries below degree exponent 1/6

**Registry:** BGS-TRACE-1802. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new analytic theorem, for independent review.** Retain the actual weak triangular strength β, arithmetic N=41^n, full compatible deck law, and the degree-sensitive harmonic contraction in `heisenberg-harmonic-commutator-gauge-corridor.md`, historical source SHA256 `500fe11039be45daa18c45b0777322fd8dcd9d61781ddf8f4553535729d906d3`. Use the exact full-Weyl Casimir and group-intertwining Bell filtration already proved in `heisenberg-harmonic-kinetic-degree-corridor.md`, historical source SHA256 `238256ecb6795880f7139dce8a17d03ecc4653a11245308e3fa342f5e635e211`, and the positive Weingarten path formula registered in TRACE1730 and used in `heisenberg-strong-growing-genus.md`, historical SHA256 `251890eba1ab54145518fa630fdae6728845b0ac2eb022f65af89dce5472f5f9`, together with the adjacent-genus ratio from TRACE1752 (`adjacent-genus-individual-recovery.md`). The new point is a **Schur convolution on each separate harmonic degree**, not an inverse estimate of absolute partial-matching Gram paths. A degree-d auxiliary Haar insertion costs only N^{O(d)}, including preservation of the original full permutation length and Catalan leading coefficient up to that local cost. This removes the prior requirement |π| log N=o(X), even for maximal-depth permutations. The actual law and Haar auxiliary integral remain distinct; no centrality of the actual compatible-deck law assumed. Here β tends to zero under the raw gauge corridor, unlike the fixed physical strength β=Nτ→∞. No fixed physical τ, literal pin, arbitrary repeated-index relative estimate or signed cancellation theorem asserted.

## 1. Statement

Put s=β², X=Ns, r≥1 integral, and use the exact gauge corridor
\[
 X\longrightarrow\infty,\qquad \frac XN r^2 M_N(H_N)\longrightarrow0,
 \qquad H_N=\sqrt N\max(r^2,r(1+n)^2),                         \tag{1}
\]
where \(M_N(L)=L^{4/5}+(1+n)^2\sqrt N+N^{1/4}L^{1/2}+(1+n)^{1/4}L^{3/4}\). Assume additionally \(X/\log N\to\infty\). For every fixed a>0, all compatible h and clocks m≥aN, and every balanced matched-distinct-index monomial
\[
 F(U)=\prod_{i=1}^r U_{a_i b_i}\overline{U_{a_i' b_i'}},\qquad
 \{a_i\}_{i=1}^r=\{a_i'\}_{i=1}^r,\quad
 \{b_i\}_{i=1}^r=\{b_i'\}_{i=1}^r,
\]
with the four tuples separately distinct, let α,ζ in S_r be the unique matching of positive to negative row and column slots. Use \(\pi=\alpha^{-1}\zeta\), whose length is \(|\pi|=r-\#\operatorname{cycles}(\pi)\). The Haar integral is the single \(\mathrm{Wg}_{N,r}(\pi)\) (the convention with its inverse or conjugate equivalent). Let \(p_0(\pi)=\prod_{C\text{ cycle}}\mathrm{Cat}(|C|-1)\). For sufficiently large N there are constants C_a,c_a>0, **independent of r,d,π,h,m,N**, such that
\[
 \boxed{\frac{N^{r+|\pi|}}{p_0(\pi)}
  \left|\mathbb E_{h,m}F(V)-\mathrm{Wg}_{N,r}(\pi)\right|
 \le 2 C_a\sum_{d=1}^r \left(N^{49}e^{-c_a X}\right)^d .}           \tag{2}
\]
(The exponent 49 is only a generous universal exponent from elementary counting, not optimized.) Thus (2) tends to zero faster than any power of N uniformly **over every permutation**, including |π|=r−1. For the individual genus normalized residual, use the same path counts p_G(π)>0, \(x_N=C_W r^3/N^2\), and
\[
 A_{G,\pi,h,m}=\frac{N^{2G}}{p_G(\pi)}
       \left[(-1)^{|\pi|}N^{r+|\pi|}\mathbb E_{h,m} F(V)
        -\sum_{g<G}p_g(\pi)N^{-2g}\right].
\]
Then the positive adjacent-genus ratio gives
\[
 \boxed{|A_{G,\pi,h,m}-1|\le\frac{x_N}{1-x_N}
          +2 C_a N^{2G}\frac{p_0(\pi)}{p_G(\pi)}
                  \sum_{d=1}^r (N^{49}e^{-c_a X})^d .}              \tag{3}
\]
In particular uniform **all-permutation** individual relative genus recovery holds whenever \((G+1)\log N=o(X)\), with no additional condition involving |π| or r log N. The first is a statement about entry scalar coefficients in the actual uncentralized compatible conditional law; not relative control of an arbitrary signed sum or of an absolute full superoperator trace norm.

Every fixed 0<γ<1/6 is allowed for r=⌊N^γ⌋ and X=(log N)^2, with any G=o(log N) (or G=0) and all π. At γ=0, r=1 and only G=0 has nonzero path count. Growing polynomial genus can also be taken independently of the degree provided r=⌊N^γ⌋ with γ>0, X=N^u, G≤N^δ, 0≤δ<u and the strict raw gauge inequalities \(u+18\gamma/5<3/5,\ u+2\gamma<1/2,\ u+3\gamma<1/2,\ u+7\gamma/2<5/8\). For example γ=1/7, u=1/25, δ=1/30 satisfy these and give full-depth permutations with degree exponent >1/8, not merely shallow permutations. This improves the previously proved uniform all-permutation individual genus corridor; not a new mixing model or Haar path theorem.

## 2. Distinct harmonic degrees are disjoint by the central complete Weyl Casimir

Write H=C^N, \(\mathcal K_j=H^{\otimes j}\otimes\bar H^{\otimes j}\), and \(\rho_j(U)\) for the corresponding balanced mixed unitary representation. Let \(\mathcal H_j\) be the harmonic intersection of kernels of all normalized one-Bell contractions; \(\mathcal H_0=\mathcal K_0=\mathbb C\). The finite Weyl Casimir in degree j is
\[
 \mathcal C_j=N^{-2}\sum_{v\bmod N} C_{v,j}^* C_{v,j}
       =2jI+\frac2N(\sum S^{LL}+\sum S^{RR})-2\sum_{i,k}P^0_{ik}.       \tag{4}
\]
The exact identity is the already audited full-Weyl Casimir formula. It is central for the group representation: the complete raw Weyls form an orthonormal basis for matrices in normalized HS, and conjugation by any U sends this basis to another orthonormal basis. The complex-linear extension of the degree-j Lie differential intertwines conjugation; hence the sum of differential adjoint-times-differential operators in (4) is unchanged by \(\rho_j(U)\). Also a group intertwiner between degrees intertwines the complex-linear differential and therefore (4) (intertwines adjoints by unitarity, or use real Lie differential and complex linear extension). On \(\mathcal H_j\) every P^0_{ik} vanishes, and there are j(j−1) same-side swaps each of norm one, so
\[
 \operatorname{spec}(\mathcal C_j|_{\mathcal H_j})
 \subset I_j=[2j-2j(j-1)/N,\ 2j+2j(j-1)/N].                \tag{5}
\]
For j=0 the spectrum is {0}. By (1), since \(M_N(H_N)\ge\sqrt N r\), we have \(Xr^3/\sqrt N\to0\), and hence r=o(N^{1/6}). The intervals I_j for 0≤j≤r are pairwise disjoint eventually, because their half-widths are ≤2r²/N=o(1). Same irreducible representation in two degrees has the same scalar Casimir (centrality and intertwining), so the sets of irreducibles appearing in distinct harmonic degrees are disjoint. This argument needs no individual harmonic irreducible classification and no orthogonality of partial matching images at the same degree.

For clarity, the exact group reduction is as follows. Normalized Bell insertion \(E_{ik}:\mathcal K_{s-1}\to\mathcal K_s\) intertwines the full group. Orthogonal complement of the sum of its ranges is \(\mathcal H_s\). Recursively expanding the lower spaces gives a surjective row of intertwining maps \(E_P:\mathcal H_d\to\mathcal K_r\) over all partial matchings P of r−d disjoint left/right pairs, across all 0≤d≤r. Disjoint insertions compose exactly up to the natural free-slot permutation, so this is a finite spanning row. Write W_d for the sum of images of \(\mathcal H_d\) in degree r. Each is reducing for group operators and its Casimir eigenvalues lie in I_d by intertwining. Thus by (5) these W_d are mutually orthogonal and
\[
                    \mathcal K_r=\bigoplus_{d=0}^r W_d .                \tag{6}
\]
Every irreducible of W_d occurs in \(\mathcal H_d\), e.g. polar isometry of that degree's surjective intertwiner embeds W_d into direct sum of harmonic copies. W_0 is exactly the invariant part, since the nonzero harmonic bands exclude zero and every trivial representation has zero differential. The prior harmonic theorem and exact full compatible law at all degrees give
\[
 A_d:=\left.\mathbb E_{h,m}\rho_d(V)\right|_{\mathcal H_d},\qquad
                       \|A_d\|\le C_a e^{-c_a X d}\quad(d\ge1).        \tag{7}
\]
No dimension prefactor in (7); constants uniform. The Haar average vanishes on each nonzero harmonic degree. The target moment difference on W_d is the corresponding group integral, not a product of separate conditional averages.

## 3. Exact auxiliary Haar convolution of a native harmonic block

Fix one actual deck and m. The following finite-dimensional compact-group calculation is general. Decompose each unitary representation into irreducibles using orthogonality of invariant complements; write the source \(\mathcal H_d\) as \(\bigoplus_\lambda V_\lambda\otimes\mathbb C^{m_{d,\lambda}}\), with \(D_\lambda=\dim V_\lambda\) and m_{d,λ}≥1 on that support. Since A_d is a group integral, it acts as \(A_\lambda\otimes I_{m_{d,\lambda}}\) in each block. Crucially this does **not** make A_λ scalar: the actual measure need not be central. Define B_d on \(\mathcal H_d\) by
\[
  B_d|_\lambda=\frac{D_\lambda}{m_{d,\lambda}} A_\lambda\otimes I_{m_{d,\lambda}},
 \qquad B_d=0\text{ on }\mathcal H_d^\perp\subset\mathcal K_d.       \tag{8}
\]
It is an auxiliary linear operator, not a probability density, and
\[
            \|B_d\|\le N^{2d} C_a e^{-c_a Xd}.                          \tag{9}
\]
This follows just from D_λ≤dim \(\mathcal K_d\)=N^{2d} and m≥1; no lower bound for multiplicities needed.

Set \(b_d(U)=\operatorname{Tr}_{\mathcal K_d}(B_d\rho_d(U)^*)\) (ordinary trace). Then
\[
 \boxed{\int_{U(N)}\rho_r(U)b_d(U)\,dU
       =\left(\mathbb E_{h,m}\rho_r(V)\right)P_{W_d}\quad(d\ge1).}    \tag{10}
\]
Indeed Schur orthogonality for orthonormal bases of distinct inequivalent unitary irreducibles says \(\int\rho_\mu(U)_{ij}\overline{\rho_\lambda(U)_{uv}}dU=0\) if μ≠λ and \(\delta_{iu}\delta_{jv}/D_\lambda\) if equal. It follows directly by averaging a matrix unit between the two representations, applying Schur's lemma and computing its trace. In particular \(\int\rho_\lambda(U)\operatorname{Tr}(B_\lambda\rho_\lambda(U)^*)dU=B_\lambda/D_\lambda\). The ordinary trace from source copies contributes m_{d,λ}; (8) cancels both multipliers. Thus (10) holds on every irreducible in degree r, since the support of harmonic labels in d is disjoint from all other W_e by (5)–(6). The actual matrix law is the same at every degree, so A_λ in the source is exactly the same group integral on each target copy. No arbitrary change of target block, no inverse Gram amplification and no scalar multiplication of hidden signed spectra. For the scalar balanced matrix coefficient F as in §1, summing (10) yields
\[
             \mathbb E_{h,m}F(V)-\mathbb E_H F(U)
              =\sum_{d=1}^r\int F(U)b_d(U)dU.                         \tag{11}
\]
The auxiliary Haar integrals here are exact representation-theoretic *evaluation kernels* for the actual error, not replacement of actual dynamics by Haar. All normalizations use ordinary trace and unit tensor basis, so a degree-d matrix entry of ρ_d is a balanced product of 2d original U entries with no N factor. Extending B_d by zero permits expansion in that ordinary product basis even when harmonic vectors are entangled.

## 4. Local auxiliary insertion preserves long permutation length and leading Haar weight

Let d≥1, R=r+d, eventually R≤N. Each coefficient of ρ_d(U)^* is the conjugate of one balanced entry monomial with d positive and d negative factors, possibly repeated labels. Multiplying by F yields a balanced monomial of degree R with original r positive and r negative slots first, auxiliary d slots last on each side. In the exact Haar formula at degree R, a row permutation σ is compatible iff each positive row label matches its negative row label at σ(i); similarly a column permutation θ. Write \(\hat\alpha,\hat\zeta\in S_R\) for the padded original unique matchings α,ζ fixing auxiliary slots, and \(\hat\pi=\hat\alpha^{-1}\hat\zeta\). If i≤r and σ(i)≤r, uniqueness of the original distinct-index row matching implies σ(i)=α(i). At most d original slots can instead map into auxiliary slots. Thus σ differs from \(\hat\alpha\) on at most d original slots and at most d auxiliary slots, altogether ≤2d. The analogous statement holds for θ versus \(\hat\zeta\), with no distinctness assumption for auxiliary labels. Consequently
\[
         |\hat\alpha^{-1}\sigma|\le2d,\qquad
         |\hat\zeta^{-1}\theta|\le2d.                            \tag{12}
\]
A permutation supported on k slots has transposition length at most k, by its cycle decomposition. Counting possible exceptional original slots and then an arbitrary permutation of them and the d auxiliary slots, we obtain the generous bound
\[
 \#\{\text{compatible }\sigma\}
 \le\sum_{j=0}^d \binom rj(j+d)!\le(d+1)R^{3d}\le R^{4d},         \tag{13}
\]
using d≤r, R≥2, d+1≤R^d; same for θ. This counting may overcount, harmless. Write π̃=σ^-1 θ. From \(\tilde\pi=(\hat\alpha^{-1}\sigma)^{-1}\hat\pi(\hat\zeta^{-1}\theta)\) and (12), it differs from \(\hat\pi\) by at most 4d ordinary transpositions, so
\[
                        |\tilde\pi|\ge|\pi|-4d .                 \tag{14}
\]
Padding does not change length or p0, since fixed-point Catalan factor is one. This is the essential distinction from a brute-force normalization costing N^{|π|}.

We also need stable leading coefficient, not just length. For any cycle length p define Catalan \(C_{p-1}=\mathrm{Cat}(p-1)\). The elementary binomial inequalities
\[
       \frac{4^j}{(j+1)(2j+1)}\le\mathrm{Cat}(j)\le4^j            \tag{15}
\]
follow because the central binomial is the largest of the 2j+1 coefficients summing to 4^j. Multiplying a permutation by one transposition merges two cycles (lengths p,q) or splits one into p,q, with p+q≤R. The ratio p0 after/before for merge or split is bounded by 16R^4: for merge use \(4^{p+q-1}/[4^{p+q-2}/(pq(2p-1)(2q-1))]\le16R^4\); for split use \((p+q)(2(p+q)-1)/4\le R^2\). Since R≥2, 16R^4≤R^8. Iterating at most 4d transpositions gives
\[
                     p_0(\tilde\pi)\le R^{32d}p_0(\pi).          \tag{16}
\]
This elementary polynomial-per-transposition bound requires no cancellations, and costs only d, not |π|.

By the previously audited Haar genus/path estimate at total degree R≤N, with \(C_W R^3/N^2\to0\) uniformly R≤2r, the absolutely convergent positive expansion gives
\[
  |\mathrm{Wg}_{N,R}(\tilde\pi)|
    \le 2\,N^{-R-|\tilde\pi|}p_0(\tilde\pi)
    \le 2\,\frac{p_0(\pi)}{N^{r+|\pi|}}\,N^{3d}R^{32d}.         \tag{17}
\]
The bound holds even if |π|<4d, because (14) remains a lower bound (possibly negative). The row-column compatible pair count ≤R^{8d} from (13) therefore gives, for **every** auxiliary product-basis coefficient f_d(U) of ρ_d(U), repeated auxiliary labels allowed,
\[
 \left|\int F(U)\overline{f_d(U)}dU\right|
 \le 2\,\frac{p_0(\pi)}{N^{r+|\pi|}} N^{3d} R^{40d}
 \le 2\,\frac{p_0(\pi)}{N^{r+|\pi|}} N^{43d}.                \tag{18}
\]
Here the conjugate simply swaps which auxiliary factors are positive and negative. The original matching slots remain as stated. Haar formula on R is an independent static integral, so no native degree-2r hypothesis required, only r-level actual contraction (7). No growing-degree perturbative estimate on actual law at R used.

## 5. Finish relative all-depth transfer

In the normalized product basis of \(\mathcal K_d\), with N^{2d} unit vectors, expand ordinary trace exactly:
\[
        b_d(U)=\sum_{I,J}(B_d)_{I,J}\overline{\rho_d(U)_{I,J}} .          \tag{19}
\]
There are N^{4d} terms, every matrix entry magnitude ≤||B_d||. By (9),(18),
\[
 \left|\int F(U)b_d(U)dU\right|
   \le 2 C_a\frac{p_0(\pi)}{N^{r+|\pi|}}N^{(43+4+2)d}e^{-c_a Xd}.       \tag{20}
\]
No need to optimize the exponent 49. Summing d in (11) gives (2). Because X/log N→∞, the base \(N^{49}e^{-c_a X}\) is ≤N^-M for every fixed M eventually; sum over any growing r bounded by that geometric series. This is the promised uniform all-permutation relative leading entry transfer, despite the old coarse full-degree error having a relative factor N^{r+|π|}.

For nonzero p_G, Haar adjacent-genus comparison (TRACE1752) bounds the normalized omitted tail after genus G by \(x_N/(1-x_N)\), with x_N→0. Multiply the actual error (2) by N^{2G}p0/p_G, use \(p_G\ge p_0\) for r≥2 by prepending G fixed two-step solid backtracks to each minimal Haar path (injective), and obtain (3). At r=1 only nonzero G=0 is relevant. The native geometric term is O(N^{2G+49} e^-c_aX), uniformly h,m,π, hence tends to zero under (G+1)log N=o(X). Power ranges follow (1) exactly as in the earlier gauge theorem; no extra comparison at r+d actual degree. The improvement is a relative individual entry/genus result, not a complete strong norm theorem: summing many signed entries, coherent contractions or repeated-index cancellations needs other controls.

## 6. Scope and verification targets

The new mechanism avoids ill-conditioned partial-matching inverse bounds and their potentially factorial absolute path losses: central Casimir separation and Schur convolution recover the native harmonic block exactly, then a short auxiliary degree perturbs the full Haar matching permutation by only O(d) transpositions. The Haar Catalan ratio and counting are elementary; previous Haar path formula and actual harmonic decay remain explicit prerequisites. The result substantially enlarges the all-permutation relative native corridor (degree exponent <1/6, separate genus growth) but does not touch the literal fixed-strength pin or derive eigenangle BGS. Suitable independent finite tests: compact-group multiplicity Schur factor, explicit small-N d=1 harmonic Bell image and exact Haar r+1 contraction, exhaustive matched original and arbitrary auxiliary index cases, permutation support and Catalan ratios, finite rational exponent guards. Lean may certify narrow finite counting/arithmetic kernels, not full compact group representation theory or native harmonic decay.
