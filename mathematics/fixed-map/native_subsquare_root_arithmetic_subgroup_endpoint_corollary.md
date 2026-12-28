# Endpoint refinement of the native arithmetic subgroup monitor: any divisor h=o(√N)

**Registry:** BGS-TRACE-1981. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Short rate refinement of [native polynomial index arithmetic subgroup affine monitor design](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_polynomial_index_arithmetic_subgroup_affine_monitor_design.md) (frozen SHA6b9fb86a9110d646fc410af448f36926ff1eed5132bb59e3f5e6e1bc3eabfee4). Its conclusions remain valid for any prescribed envelope $\epsilon_N\to0$ and positive divisors
\[
                              h\mid N,\qquad h\le\epsilon_N\sqrt N,
                    \qquad K=N/h,                                   \tag{1}
\]
with the same arbitrary per-date low coset representatives $b_j^0<h$. Constants and eventual threshold can depend on the prescribed envelope and fixed tensor degrees, but not on the allowed individual divisor or residues at a given N. In particular every sequence h=o(√N) is covered, rather than only fixed polynomial h≤N^β with β<1/2. The resulting free subgroup alphabet K≫√N still grows; no deterministic pin transfer or arbitrary coarse-set claim follows. Only two quantitative changes are needed in the previously proved argument.

## 1. Sharp one-point Fourier bound for the high carrier, without an epsilon exponent

For each intermediate smooth phase symbol $f=e(h\psi)$in the original high-carrier Egorov proof, with uniformly bounded fixed derivatives of the lifted circle phase ψ, we have $\|f\|_{L^2}=1$and $\|f\|_{H^5}\le C(1+h)^5$. Write $H=1+h$. Split its two-dimensional Fourier sum at |k|=H. On |k|≤H, Cauchy and the O(H²) lattice point count give
\[
          \sum_{|k|\le H}(1+|k|)^3|\hat f(k)|\le C H^4\|f\|_2 .
\]
On the complement apply Cauchy with H^5 to obtain
\[
 \sum_{|k|>H}(1+|k|)^3|\hat f(k)|
       \le \left(\sum_{|k|>H}(1+|k|)^{-4}\right)^{1/2}\|f\|_{H^5}
       \le C H^{-1}\|f\|_{H^5}\le C H^4 .
\]
The reciprocal tail sum on the two-dimensional integer lattice is O(H^-2) by dyadic annuli, including the first shell. Hence the exact one-point Fourier sine/Duhamel estimate of the original §2 has residual $O(N^{-2}(1+h)^4)=o(1)$ uniformly under (1), with no extra Sobolev epsilon power. As in that proof we compare physical one-point factors and tensorize only the fixed number of endpoints; no Fourier ℓ¹ sum in the full endpoint dimension is used. The exact Weyl carrier multiplication error remains O(h/N), and the choice of subgroup time nearest t/h satisfies |hs−t|≤h²/N≤ε_N²→0. Thus the original high-carrier commutator yields the same limiting actual charge derivative constraint and actual multiset support when h→∞; bounded h uses the same fixed-character subsequence. The unbalanced uniform strict gap follows unchanged.

## 2. Adaptive low-Weyl cutoff and enough artificial mixing iterations

For the balanced proof replace the fixed exponent α by the deterministic radius
\[
                     M=\left\lfloor\min(N^{3/5},\sqrt{\sqrt N\,K})\right\rfloor .   \tag{2}
\]
Uniformly over the envelope (1), $M/\sqrt N\to\infty$, $M/K\to0$, $h/M\to0$, and $N^{-2}M^3\le C N^{-1/5}\to0$. Indeed $K/\sqrt N\ge1/\epsilon_N\to\infty$; both candidate cutoffs divided by √N diverge, while $M/K\le(\sqrt N/K)^{1/2}$up to harmless floor, and $h/M\le (h/\sqrt N)/(M/\sqrt N)$. The exact subgroup time-Fourier and coset comparison formula (13) of the original proof is unchanged. For M-low tests its main errors are $N^{-2}M^3$, $K^{-2}M^2$and $M/K$(and the same multiplied by $O((M/N)^a)$ for higher alias terms). These tend to zero uniformly, though the latter two need not have inverse-polynomial rates.

Choose the number of artificial positive average iterations to be
\[
                n_* = \left\lfloor c_*\min(\log N,\log(K/M))\right\rfloor ,        \tag{3}
\]
where fixed c_*>0 is sufficiently small for the same finitely many uniform spatial Sobolev operator bounds B≥1 (choose c_* log B<min(1/20,1/4,a/10)). Since K/M→∞ uniformly, n_*→∞; also n_*≤C log N. The telescoped comparison error tends to zero: for the N^-2M³ term use $n_* B^{n_*}N^{-1/5}\le C \log N\,N^{-3/20}$; for the M/K and (M/K)² terms use $B^{n_*}\le(K/M)^{1/4}$and $n_*\le c_*\log(K/M)$, giving O(log(K/M) (M/K)^{3/4})→0. Final actual quantum alias $N^{-a}B^{n_*}M^a$ vanishes since M≤N^{3/5}. The centered classical twisted gap drives the L² part q^{n_*}→0 uniformly. We thus recover the same low test comparison with right hand side o(1)||f||, rather than O(N^-η)||f||; no specific rate is needed for the eventual uniform norm gap.

For exact near-survivors with $L(\log N)^2\to0$the projective full-power fixing and self-adjoint test now give every permutation-chart low mass ≤$C n_*\sqrt L+o(1)=o(1)$. Choose the same capped log scale δ=M/(C_1N). Its quantum test errors $N^{-2}\delta^{-3}=O(N/M^3)$, rounded subgroup and coset error $K^{-1}\delta^{-1}=O(h/M)$and AW reference error $N^{-1/2}\delta^{-1}=O(\sqrt N/M)$all vanish by (2). The exact ambiguity lower-cap estimate also tends to zero: $N/M^2\to0$. The capped log observable has norm O(log N), so the movement error remains o(1) by L log²N→0, independent of how slowly n_* or M/√N diverges. The same actual pairing support and fixed positive drift contradiction of the original §4 therefore proves a logarithmic squared gap on the balanced permutation-complement space, uniformly over the prescribed envelope. Allowing all affine phases and low coset representatives causes no new bound because those estimates were uniform in both at every step. This argument proves the same fixed strict gap in the unbalanced representation by §1/actual support.

Finally K≫√N implies log K∼log N up to fixed factors, so the exact affine-conditioned moment theorem's same corridor d/log³N→∞, k=o(d/log³N) is unchanged; rank factor $N^{p+q}/K$ is still polynomial at fixed degrees. The complete complex Gaussian law of subgroup marked products with all low residues prescribed follows just as before. Neither this refinement nor the earlier theorem decides the critical h∼√N regime (both (5) high-phase rounding and high-carrier Egorov smallness cease to be assured there). All claims remain for the explicit marked auxiliary experiment and selected monitors, not the unmarked coherent remainder.

## 3. Closed translated-kick bridges with every low arithmetic residue prescribed

There is a direct strengthening of the genuine phase-robust closed gauge bridge. Retain the exact native Weyl gauges of [native closed weyl gauge translated kick bridge](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_closed_weyl_gauge_translated_kick_bridge.md) (final SHA8b2d79b1c44deff6097d8232d9febc18a2e52c7a7660236a67f9559b8a1d0fe8) and the independent phase-robust segment theorem (SHA891a16d06af8348ec57772bab24d8291c6463d85b9b28eb72b7cd40b929e6238). In the new setting prescribe the **entire** low-residue mark history $b_t^0\in\{0,\ldots,h-1\}$, let $b_t=b_t^0+h u_t$ with independent uniform u_t modulo K, and define the actual and deterministic reference gauge paths by
\[
        a_{t+1}=C a_t+b_t v_0\pmod N,\quad
        a_{t+1}^0=C a_t^0+b_t^0 v_0\pmod N,\quad a_0=a_0^0=0.
\]
There is a unique c_t modulo K with $a_t=a_t^0+h c_t$ modulo N, and exactly
\[
                         c_{t+1}=C c_t+u_t v_0\pmod K.              \tag{6}
\]
This follows by subtracting the two recurrences and using the bijection from $(\mathbb Z/K)^2$to the subgroup $h(\mathbb Z/N)^2$. Prescribe sparse anchor times $0=t_0<\cdots<t_k=d$with gaps≥2 and gauge positions $a_{t_j}=A_j$, $A_0=A_k=0$. Require their obvious and exact low-residue compatibility: $A_j-a_{t_j}^0\in h(\mathbb Z/N)^2$. Otherwise the conditioning event is empty (in particular closure itself demands $a_d^0=0\pmod h$). When compatible, these anchors are exactly $c_{t_j}=C_j$with uniquely determined target vectors modulo K. The constraint map on all the free coordinates u_t is surjective onto $(\mathbb Z/K)^{2k}$: the last two columns of each interval in (6) are the invertible pair $Cv_0,v_0$also modulo the odd composite K. The fibre cardinality is $K^{d-2k}$, all compatible anchor values equally probable. Neither low-residue compatibility nor the arbitrary anchor values add uncounted probabilistic factors.

On closure $a_d=0$the same exact Weyl gauge telescope holds, regardless of low residues or free subgroup size: the genuine translated-kick word $\widetilde Y_a$has the modulus of the arithmetic-coset marked product $Y_b=(Z^{b_{d-1}}U_N)\cdots(Z^{b_0}U_N)$, differing only by the actual scalar Weyl cocycle. The subgroup theorem and endpoint refinement above therefore give radial moments r!+o(1) of $\operatorname{Tr}\widetilde Y_a$on the compatible anchored bridge if $d/(\log N)^3\to\infty$and $k=o(d/(\log N)^3)$.

For full complex moments use the reviewed segment theorem's phase-robust Haar coefficient argument, which requires only the balanced operator-norm moment design of each independent segment. In any interval of length ℓ≥2 with endpoints now fixed in the prescribed reference cosets, (6) gives two surjective endpoint equations modulo K. The subgroup theorem on that segment, with its own deterministic low-residue sequence, supplies balanced operator error $\le K^2\exp[-c_r\lfloor(\ell-1)/2\rfloor/(\log N)^2]$, uniformly over all compatible endpoint values. Exact gauge scalar removal and deterministic endpoint Weyl unitaries preserve this Haar balanced error. Thus for each fixed p≠q, using the multiplicity-safe irrep coefficient estimate in the phase-robust segment theorem at balanced order p+q, any such segment with $\ell\ge L_N=\lceil A_{p,q}(\log N)^3\rceil$has conditional unbalanced moment operator norm ≤$\sqrt{2/N}$, taking A sufficiently large. This bound permits the actual local scalar phase stripping; the phase need not be independent of that segment's random gauge path.

Partition each original anchor interval into consecutive length-L_N segments and a final remainder if necessary. Refine the conditioning by all actual sampled intermediate gauge positions; condition only on realized compatible lists. The free variables in disjoint intervals of (6), conditional on these endpoints, are independent uniform bridges, by exact linear fibre factorization. A length-one remainder need only be compatible and has trivial norm≤1. The number of long segments is $J_N\ge d/L_N-k\to\infty$. Their ordered conditional representation moments multiply and satisfy, uniformly over refined lists, the full unbalanced trace moment upper bound $N^{p+q}(2/N)^{J_N/2}=o(1)$. Averaging back over these lists causes no loss. Together with the radial moments already proved, tightness, higher-even-moment uniform integrability and Gaussian moment determinacy give
\[
       \boxed{\operatorname{Tr}\widetilde Y_a
           \Longrightarrow\mathcal N_{\mathbb C}(0,1)
              \quad\text{on every such compatible prescribed-coset
                                    closed bridge}.}               \tag{7}
\]
This is the actual translated-kick word without its correlated Weyl scalar phase; neither the actual kick nor this scalar has been randomized independently of the gauge. Only local phase separation by segments is used, not robustness to an arbitrary global phase depending on the entire product. The conclusion and bounds are uniform over all prescribed low residues, compatible sparse anchors and allowed subgroup divisors (for the fixed envelope in (1)).

**Actual physical translation tube remains extremely rare.** The exact two-step transition of c_t in (6) is uniform on $(\mathbb Z/K)^2$by the same invertible columns, so its independent-sample bridge law from the preceding gauge theorem holds with K in place of N. Thus at any eligible two-spaced sampled interior dates, away from anchors by at least two transitions, the actual a_t are independent uniform in their deterministic translated cosets $a_t^0+h(\mathbb Z/N)^2$, each of size K². Any prescribed centered modular physical translation square of side cardinality \(s_N=2\lfloor R_N\rfloor+1\) intersects such a coset in at most $(s_N/h+1)^2$ labels (each one-dimensional residue class modulo h has at most ceil(s_N/h) entries in that arc). The uniform coset sampling probability is therefore at most
\[
                  \min(1,((s_N+h)/N)^2).                            \tag{8}
\]
The same cardinality bound applies to square constraints on actual kick translation labels C a_t, by invertibility and preservation of the subgroup cosets. If R_N=o(N), the right hand side tends to zero under (1), even at bounded or zero R_N. Splitting eligible interior samples into their two parity classes and union bounding just as in the original closed bridge theorem shows that for d∼N, k=o(d/log³N), the probability of hitting any such prescribed squares at a fixed positive fraction η of all d dates is at most
\[
                  \exp[-c_\eta d\log(N/(2R_N+1+h))].                \tag{9}
\]
For full occupation of the tube the same bound follows immediately from one of the parity classes of size (d−O(k))/2. Incompatible target squares can make probabilities zero, which only strengthens the upper bound. In particular with all low residues zero and every anchor zero, the identically zero gauge path (the deterministic literal U_N^d) occurs with exact conditional probability $K^{-(d-2k)}$; nonzero prescribed low residues or anchors make that path inadmissible. Thus even prescribing all low residues and sparse exact positions cannot transfer the bridge moment law (7) to the zero-gauge pin. Equations (8)–(9) are exact finite cardinality bounds, not asserted moment estimates after conditioning on a rare tube.
