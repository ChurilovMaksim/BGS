# Harmonic multiplicity counting gives relative factorial trace moments and polynomial-scale moderate deviations

**Registry:** BGS-TRACE-1788. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new consequence of the harmonic kinetic theorem** `heisenberg-harmonic-kinetic-degree-corridor.md`, final SHA 238256ecb6795880f7139dce8a17d03ecc4653a11245308e3fa342f5e635e211. Same actual compatible same-return matrix law, ordinary uncentralized gauge, 41-adic arithmetic tower, triangular weak real β with X=Nβ². No claim for fixed physical τ, no conditional-to-pin transfer, no evaluation of the canonical deterministic trace, and no assertion about complex argument distribution. The new ingredient is exact partial matching multiplicity accounting, taking advantage of the harmonic-degree-dependent exponential rate rather than a single worst operator norm multiplied by the entire fibre dimension.

## 1. Statements

Assume the harmonic kinetic hypotheses
\[
 X\to\infty,\qquad Xr^4=o(\sqrt N),\qquad Xr^3(1+n)^2=o(\sqrt N),\qquad N=41^n .
                                                                            \tag{1}
\]
For every d∈[1,r], let H_d=∩ker P^0_{ij} be the harmonic balanced mixed tensor degree-d subspace, where P^0_{ij} projects onto the normalized zero-Bell vector on left/right slots i,j. Its Haar projection vanishes under these hypotheses for all sufficiently large N. The previously proved genuine weighted full-cover harmonic rate is
\[
 \|\mathcal M_{h,m}^{(d)}|_{\mathcal H_d}\|
                       \le C e^{-c\beta^2d(m-1)},                          \tag{2}
\]
with absolute c,C, all compatible h, all m≥1. Let P_{N,r} be the ordinary Haar projection. Then the following refined ordinary trace-norm inequality holds:
\[
 \boxed{\|\mathcal M_{h,m}^{(r)}-P_{N,r}\|_1
 \le C\sum_{d=1}^r\binom rd^2(r-d)!\,N^{2d}e^{-c\beta^2d(m-1)} .}           \tag{3}
\]
This remains true uniformly for all positive lower degrees. In particular let V be the actual compatible endpoint matrix, and Z=|Tr V|² (unnormalized trace). For sufficiently large N, r≤N, and for each k∈[1,r], m≥aN with a>0 fixed,
\[
 \boxed{\left|\frac{\mathbb E_{h,m} Z^k}{k!}-1\right|
       \le C\{\exp(kN^2e^{-c_aX})-1\}.}                                    \tag{4}
\]
An improved Bessel-form RHS C[I_0(2√(kN²e^{-c_aX}))−1] is also valid, with the usual I0. In particular **X/log N→∞ suffices for relative factorial moments uniformly across every k≤r**, without the former r log N=o(X) requirement for controlling these trace moments. For example X=(log N)^2 and r=floor(N^γ) for any γ<1/8 satisfy (1) and this premise, even though X ≪ r log N. Thus relative moments of the actual compatible trace magnitude extend to proportional polynomial degrees all γ<1/8. This does not claim relative individual Weingarten entries at these parameters if their stronger tiny scales are not controlled.

**Polynomial-scale moderate deviations.** Suppose additionally X/log N→∞ and r=r_N→∞. For a fixed 0<η<1, any real sequence x_N→∞ with x_N≤(1−η)r_N eventually satisfies
\[
 \boxed{\sup_{h\ {\rm compatible},\ m\ge aN}
  \left|\frac1{x_N}\log\mathbb P_{h,m}\{Z\ge x_N\}+1\right|\to0.}           \tag{5}
\]
Equivalently the modulus tail on this mesoscopic **trace magnitude** scale has the unit complex-Gaussian squared-radius exponential rate. This is not a local eigenphase scale estimate. For X=(log N)^2 it includes every power threshold x_N=N^δ with 0<δ<1/8 (choose γ strictly between δ and 1/8). The probability is for the actual finite compatible-return sampling, not for unmarked evolution at the pin; it is not dimension-density or time-density normalization. No tail estimate beyond the available growing moment degree is inferred.

## 2. Exactly enumerate partial Bell insertions and use their collective polar isometry

Write K_r=H^{⊗r}⊗bar H^{⊗r} with H=C^N and ρ_r(U)=U^{⊗r}⊗bar U^{⊗r}. For each integer d∈[0,r], a partial matching P consists of r−d distinct left slots, r−d distinct right slots, and a bijection between the selected slots. The remaining d left and d right slots retain their increasing natural order. The exact number of such matchings is
\[
                       M_{r,d}=\binom rd^2(r-d)! .                        \tag{6}
\]
For any P, let E_P:K_d→K_r insert the unit normalized Bell vector Ω=N^-1/2∑_a e_a⊗bar e_a on each matched pair and retain the other slots in their natural order. These insertions are disjoint, so the resulting map does not depend on the order in which the matched pairs are inserted. It is isometric and intertwines the full U(N) representation. In fact (U⊗bar U)Ω=Ω and the free slots are acted on exactly by ρ_d(U). Restrict E_P to the reducing harmonic subspace H_d (H_0=K_0 trivial).

The entire fibre is spanned by the images of these maps:
\[
                         \mathcal K_r=\sum_{d=0}^r\ \sum_{P} E_P\mathcal H_d.  \tag{7}
\]
Proof by induction on r. For r=0 it is trivial. The harmonic theorem's exact one-insertion decomposition is K_r=H_r⊕(∑_{i,j} E_{ij}K_{r−1}), since H_r is the intersection of kernels of the adjoint single-pair insertions. Substitute the induction statement into each K_{r−1}. Composing the outer single-pair insertion with any inner matching insertion gives precisely a disjoint partial matching on r left/right slots with the remaining free labels in natural order. Every such partial matching can also be generated by this procedure if nonempty, by removing any one of its pairs. Multiple insertion orders produce the same map, and (7) only lists each map once. This proves (7) with the exact upper multiplicities (6). No assertion that images are independent or orthogonal is needed. In particular the degree-zero part may itself consist of overlapping images.

Let E denote the row map from the orthogonal direct sum
\[
                   \widetilde{\mathcal K}_r=\bigoplus_{d=0}^r
                               \bigoplus_{P}\mathcal H_d
\]
to K_r, adding the indicated E_P vectors. This finite-dimensional map is surjective by (7), group intertwining, and EE^*>0 on K_r. The polar map J=E^*(EE^*)^-1/2 is an **isometric** group intertwiner into the direct sum. This follows exactly as for one insertion in the harmonic theorem: EE^* commutes with ρ_r(U), hence so does its inverse square root. In particular J^*J=I; no singular-value lower estimate or condition-number factor occurs. For any complex finite measure on the actual unitary matrix space, if A_r is its group average at degree r, then
\[
                  A_r=J^*\left(\bigoplus_{d,P}A_d|_{\mathcal H_d}\right)J.    \tag{8}
\]
The same measure must be used at each degree, as it is for the actual compatible conditional law and for Haar. Formula (8) applies to their difference as well. Since J,J^* have operator norm one, the ordinary Schatten-1 ideal inequality gives
\[
                 \|A_r\|_1\le\sum_{d=0}^r M_{r,d}\,\|A_d|_{\mathcal H_d}\|_1 .
                                                                            \tag{9}
\]
This is a multiplicity count, not the potentially much larger number of insertion **orders**. It does not depend on whether a group-theoretic irreducible decomposition is explicitly known.

For A_r=M_{h,m}^{(r)}−P_{N,r}, the d=0 block is zero. At d>0 the Haar projection on H_d vanishes by the proportional harmonic spectral gap (the harmonic theorem's §3). Thus (2), and the trivial dimension bound dim H_d≤N^{2d}, imply (3) by (9). This proof uses only (2) for the actual native conditional matrices, with its degree-dependent d in the exponent intact.

## 3. Relative moments without a total-degree logarithmic cost

The exact balanced trace identity is Tr_{K_k}ρ_k(V)=|Tr V|^{2k}, hence Tr_{K_k}M_{h,m}^{(k)}=E Z^k. For Haar and k≤N, Tr P_{N,k}=k! (equivalently the k! permutation operators are independent and span the Haar commutant; this is the same exact registered Haar fact used in the prior strong-genus theorem). Since (1) implies r=o(N^1/8), k≤N eventually. Apply (3) with k in place of r and use absolute trace ≤ordinary trace norm. The elementary factorial ratio is exactly
\[
 \frac{\binom kd^2(k-d)!}{k!}=\frac{(k)_d}{(d!)^2},\qquad
                 (k)_d=k(k-1)\cdots(k-d+1).                               \tag{10}
\]
At m≥aN, for large N, cβ²(m−1)≥c_a X with positive c_a independent of k,d,h,m. Let z=kN² e^{-c_a X}. Bounding (k)_d≤k^d and extending the finite nonnegative sum gives
\[
 \left|\frac{\mathbb E Z^k}{k!}-1\right|
       \le C\sum_{d=1}^k \frac{(k)_d}{(d!)^2}(N^2e^{-c_a X})^d
       \le C\sum_{d=1}^\infty\frac{z^d}{(d!)^2}
       \le C(e^z-1).                                                      \tag{11}
\]
The middle series is I_0(2√z)−1. If X/log N→∞ and k≤r=o(N^1/8), z→0 uniformly (indeed faster than any power of N), so the relative error tends to zero uniformly and can be bounded by a fixed ε_N→0 independent of k,h,m. This proves (4). The refined ordinary trace-norm (3) is also useful beyond trace moments; absolute trace-norm convergence requires its actual total bound (e.g. r! z→0 suffices), not merely z→0. No statement replacing (3) by a vanishing full norm under X≫log N is made.

## 4. Moderate deviations using positive integer moments only

Write M_k=E Z^k. From (4), for every k≤r and all the stated compatible observations,
\[
                    M_k=k!(1+\epsilon_{k,N}),\qquad
                    |\epsilon_{k,N}|\le\epsilon_N\to0 .                    \tag{12}
\]
The moments are strictly positive for all k once N large. No complex trace argument moments or density assumption on the finite matrix sampling enter the following argument.

**Upper tail.** For x=x_N→∞ with x≤(1−η)r, choose integer k=floor x≥1. Markov's inequality and Stirling's formula give, uniformly in h,m,
\[
 \log\Pr(Z\ge x)\le\log M_k-k\log x
            = k\log k-k-k\log x+O(\log k)+o(1)=-x+o(x).                    \tag{13}
\]
**Lower tail.** Fix an arbitrary small constant δ>0 with (1+δ)(1−η)<1. Choose k=ceil((1+δ)x), so k+2≤r eventually. Define a tilted probability on the actual finite observation space by dP_k=Z^k dP/M_k. It has mean and second moment
\[
 \mathbb E_k Z=\frac{M_{k+1}}{M_k}=(k+1)(1+O(\epsilon_N)),\qquad
 \mathbb E_k Z^2=\frac{M_{k+2}}{M_k}=(k+1)(k+2)(1+O(\epsilon_N)).           \tag{14}
\]
Thus E_k[(Z/k−1)^2]=O(1/k+ε_N) uniformly in h,m. For the event I_k={k(1−δ/2)≤Z≤k(1+δ/2)}, Chebyshev implies P_k(I_k)→1 uniformly at each fixed δ. With 0<δ<1, k(1−δ/2)≥(1+δ)(1−δ/2)x>x. Undoing the positive tilt on I_k, where Z is strictly positive and bounded above by k(1+δ/2), gives
\[
 \Pr(Z\ge x)\ge\Pr(I_k)\ge \frac{M_k}{[k(1+\delta/2)]^k} P_k(I_k).         \tag{15}
\]
In particular the finite probability on the left is positive for all sufficiently large N, uniformly h,m. Taking logs, substituting (12) and Stirling, dividing by x, gives the uniform bound
\[
 \liminf_N\ \inf_{h,m\ge aN}\frac{\log\Pr(Z\ge x_N)}{x_N}
                  \ge -(1+\delta)[1+\log(1+\delta/2)].                     \tag{16}
\]
Since δ may be fixed arbitrarily small subject to the stated η, let δ↓0 after the N limit. Combine (13) with (16): this gives (5) with uniform sup of absolute difference. No moment interpolation or exchange of positive N and k limits other than the quantified uniform (12) is needed. This is a genuine logarithmic moderate-deviation result, not a sharp prefactor or an asymptotic formula at the extreme largest possible trace N.

## 5. Scope and verification targets

The only new analytic ingredients beyond the already reviewed harmonic theorem are (7)–(9) exact partial matching surjectivity and isometric polar compression, the exact factorial ratio (10) and positive series, and elementary positive moment tilting. The Haar k! fact is already registered and only used for k≤N. Verify exact matching cardinalities, order-independence of disjoint insertion and spanning on small fibres, the Schatten trace bound without count-order overestimate, the factorial ratio and bounds, and the moment-tilt formulas. A finite/Lean gate can check combinatorial counts, ratio after clearing denominators and abstract arithmetic; it does not formally prove harmonic weighted native dynamics or the analytic large-N tilt. No external novelty claim for Bell tensor contractions, polar decomposition, Stirling or the moment tilt argument.
