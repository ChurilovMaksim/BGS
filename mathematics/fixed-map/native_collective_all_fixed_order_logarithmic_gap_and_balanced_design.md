# Actual exact collective all-fixed-order logarithmic norm gap and balanced unitary-moment mixing

**Registry:** BGS-TRACE-1932. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**General-order strengthening, distinct from the fixed unmarked BGS problem.** Retain the literal actual odd-dimensional native \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), physical Weyl phase convention, and exact one-point circle groups \(G_0^s,G_1^s,G_2^s\) of the native collective classical theorem. That theorem proves a strict positive-average L² gap on the two-point diagonal action, and a punctured pair local kernel bound giving unique invariant probability off coincidence. The reviewed four-endpoint stripe/Lie result supplies the finite family of actual one-point group words approximating the sixteen ideal small shears; the reviewed two-copy log-distance proof supplies their strictly positive mean logarithmic chord stretch, the scaled Fourier test method and the discrete coherent moment identities. The all-fixed-order pairing-support theorem has already established exact multiset pairing support of all physical 2r-point limiting measures of true small-loss states. We now prove a genuine all-fixed-order gap for the larger *exact collective total-hop* monitor, not just narrow pairing histories or qualitative semiclassical support.

For fixed integer r≥1, independently of N, use \(\mathcal H_{r,N}=(\mathbb C^N)^{\otimes r}\), normalized Hilbert--Schmidt norm on its operators, \(V_{r,N}=\operatorname{Ad}(U_N^{\otimes r})\), \(Z=W_{(0,1)}\), and the exact projection
\[
 P_{r,N}=\frac1N\sum_{m=0}^{N-1}\operatorname{Ad}((Z^{\otimes r})^m),
 \qquad A_{r,N}=P_{r,N}V_{r,N}P_{r,N}.
\]
It is the exact total-hop-zero-mod-N commutant monitor, regardless of scalar Weyl phase (conjugation is period N). Let \(\mathscr P_{r,N}\) be the span, as vectors in this operator Hilbert space, of the r! actual tensor factor permutation matrices \(R_\pi\), \(\pi\in S_r\); they are linearly independent for N≥r by applying their linear combination to a standard basis tensor with r distinct indices. Let \(\Pi_{r,N}\) be its orthogonal projector. Every such permutation is fixed by all collective conjugations; therefore this span is contained in ran P and reduces A, P V, and T_N below, with identity action on it where applicable.

**Theorem.** For every fixed r there is \(c_r>0\), depending on the literal map and r but not N, such that for all sufficiently large odd N
\[
 \boxed{\quad \|A_{r,N}^2|_{\operatorname{ran}P_{r,N}\cap\mathscr P_{r,N}^\perp}\|
                       \le1-\frac{c_r}{(\log N)^2}.\quad}                   \tag{1}
\]
In particular the full balanced tensor moment of the explicitly phase-twirled native product
\[
    Y_{d,N}=Z^{m_d}U_N\cdots Z^{m_1}U_N,
        \qquad m_1,\ldots,m_d\text{ independent uniform in }\{0,\ldots,N-1\},
\]
satisfies, in ordinary induced Hilbert--Schmidt operator norm,
\[
 \left\|\mathbb E\operatorname{Ad}(Y_{d,N}^{\otimes r})-\Pi_{r,N}\right\|
                      \le e^{-c_r\lfloor(d-1)/2\rfloor/(\log N)^2}.       \tag{2}
\]
Here \(\Pi_{r,N}\) is exactly the Haar balanced moment projector (proved directly below, without an external commutant citation). Consequently
\[
   \mathbb E|\operatorname{Tr}Y_{d,N}|^{2r}
        =r!+O_r\!\left(N^{2r-1}e^{-c_r\lfloor(d-1)/2\rfloor/(\log N)^2}\right),\tag{3}
\]
so every fixed even trace moment tends to its complex standard Gaussian/Haar value uniformly at d\(\asymp N\); more generally d/(log N)^3→∞ suffices for (3). Equation (2) gives balanced moment convergence already when d/(log N)^2→∞. No unbalanced determinant moments, strong full-distribution distance, N-growing r estimate, central fixed chronological product \(U_N^d\), broad physical aperture or BGS universality is asserted.

## 1. Stable tensor spectral gap from the actual classical pair gap

Let \(H=L^2(M,m)\), \(M=\mathbb T^2\), Haar-normalized, and \(H_0=1^\perp\). Write \(\pi(g)\) for pullback by a one-point map from the generated group, choosing consistently an action or inverse action. The probability average over the three period-one subgroups (each Haar time, weights 1/3) is self-adjoint positive on **every** unitary representation because each full subgroup average is an orthogonal projection. The same holds for diagonal pair and tensor representations. By the actual classical pair theorem the pair average on \(H\otimes H\) has norm at most \(1-\gamma\) on constants' complement for some fixed \(\gamma>0\). In particular this holds on \(H_0\otimes\overline{H_0}\): the conjugate representation is unitarily identified with the ordinary real pullback representation by pointwise conjugation identifying the conjugate Hilbert space, so this is a subrepresentation of the pair average. We prove elementary stable gap with any spectator representation; no higher-copy controllability or higher-order mixing theorem is assumed.

For any two self-adjoint Hilbert--Schmidt operators B,C on a separable Hilbert space, using full orthonormal eigenbases (including zero eigenspaces) with eigenvalues b_i,c_j, respectively, gives
\[
 \big\|\,|B|-|C|\,\big\|_{\rm HS}^2
  =\sum_{i,j}(|b_i|-|c_j|)^2|\langle u_i,v_j\rangle|^2
  \le\sum_{i,j}(b_i-c_j)^2|\langle u_i,v_j\rangle|^2
  =\|B-C\|_{\rm HS}^2 .                                                     \tag{4}
\]
The formula follows by summing squared matrix coefficients between the two bases, and the sums converge since B,C are HS. Compactness gives the self-adjoint spectral bases; no simultaneous diagonalizability is required.

Let σ be any auxiliary unitary representation on a separable Hilbert space K and ξ a unit vector in \(H_0\otimes K\). Identify ξ with a Hilbert--Schmidt map \(B:\overline K\to H_0\), \(\|B\|_{\rm HS}=1\). The transform of ξ under \(\pi(g)\otimes\sigma(g)\) is the map \(B_g=\pi(g)B\overline{\sigma(g)}^*\); this follows directly on pure tensors using the antilinear identification K→bar K. Apply (4) to the self-adjoint dilations
\[
       D(B)=\begin{pmatrix}0&B\\B^*&0\end{pmatrix},\qquad
       D(B_g)=\begin{pmatrix}0&B_g\\B_g^*&0\end{pmatrix}.
\]
Their absolute values have diagonal blocks \((BB^*)^{1/2},(B^*B)^{1/2}\) and their transformed versions. Thus \(W=(BB^*)^{1/2}\), a unit Hilbert--Schmidt vector on H0, satisfies
\[
      \|W-\pi(g)W\pi(g)^*\|_{\rm HS}^2
              \le 2\|B-B_g\|_{\rm HS}^2
              =2\|\xi-(\pi(g)\otimes\sigma(g))\xi\|^2 .                    \tag{5}
\]
Here \(\|W\|_{\rm HS}^2=\operatorname{Tr}BB^*=1\). The pair gap, under HS identification, makes the subgroup-mixture average squared difference on W at least 2γ. Integrating (5) gives
\[
       2\gamma\le 2\int\|\xi-(\pi(g)\otimes\sigma(g))\xi\|^2,d\mu(g)
              =4\langle\xi,(I-T_{0,\sigma})\xi\rangle .                   \tag{6}
\]
Thus the norm of the positive average \(T_{0,\sigma}\) is at most \(1-\gamma/2\), uniformly for every spectator σ. This argument uses only elementary HS spectral calculus and the actual pair gap, not an external operator inequality.

Now decompose \(H^{\otimes r}=\bigotimes_{i=1}^r(\mathbb C1\oplus H_0)\) orthogonally into the 2^r invariant subspaces recording which factors are centered. Each nonconstant choice has one H0 factor; put all others in σ and apply (6) (a fixed tensor reordering is unitary). Therefore the diagonal r-point average \(T_r\) satisfies
\[
                   \|T_r|_{1^\perp}\|\le q:=1-\gamma/2<1                   \tag{7}
\]
for every r, with a classical constant independent even of r. Subsequent quantum constants will depend on r. This is stronger than multi-point ergodicity; no inference of joint independence of arbitrary singular invariant laws is made. Indeed all-r pairing support used only pairwise invariant law plus charge variance, so no additional classical invariant-probability classification is needed.

## 2. All-fixed-order low-Weyl delocalization in every permutation chart

Work on the r-copy operator Weyl space of dimension \(N^{2r}\) with normalized HS, corresponding to classical \(M^r\) of real dimension \(2r\). For a smooth classical function f write \(Q_N f=\sum_{k\in\mathbb Z^{2r}}\hat f(k) W_k\) with factorized tensor Weyls. As in the previous one/two-copy proofs the centered residue cube Weyls are orthonormal and every alias reduces to one of them times a unit scalar phase. For any fixed integer \(s>r\), partition the series into principal cube and nonzero aliases to a representative k, use Cauchy--Schwarz with weights \((1+|k+Nv|)^{-2s}\), v≠0. The sum of those weights is ≤\(C_s N^{-2s}\) uniformly in centered k, since \(|k+Nv|\ge c_r N\max(1,|v|)\), and \(2s>2r\) makes the lattice sum finite. Squaring then summing over centered k gives
\[
       \|Q_N f\|_{\rm HS}\le\|f\|_{L^2}+C_{r,s}N^{-s}\|f\|_{H^s}.       \tag{8}
\]
Any f supported inside the centered cube has exact isometric quantization. The norm on weighted Fourier spaces uses \((1+|k|^2)^{s/2}\).

Define \(D_{-j}=(U_N^{\otimes r})^{-j} Z^{\otimes r}(U_N^{\otimes r})^j\), j=0,1,2. The exact subgroup quantum average is
\[
                 T_{r,N}=\tfrac13\sum_{j=0}^2\tfrac1N
                       \sum_{m=0}^{N-1}\operatorname{Ad}(D_{-j}^{m}).     \tag{9}
\]
The classical analogue is T_r from (7). The full-power Egorov comparison extends from two copies to any fixed r with exactly the same main powers N^-2 and N^-1: the one- and two-backward groups consist of at most four products of native conjugate kicks surrounding the bare collective translation, with kick symbol equal to the sum of r one-copy finite Fourier polynomials. For fixed r its support and coefficient mass are finite and independent of N. The difference between the exact commutator sine multiplier \(-2N\sin(\pi\Omega_{2r}(k,l)/N)\) and the limiting linear multiplier is bounded by \(C_r N^{-2}|l|^3\) for each fixed kick label k. Hence the residual mapping H^{t+3}→H^t is bounded by \(C_{r,t}N^{-2}\) for all fixed t by triangle over the finite shifts. Duhamel using unitary quantum adjoints, (8) and the bounded fixed-time classical smooth composition on Sobolev spaces gives exact full grid powers comparison. The bare power's translation is exact, with no accumulation over m clocks. The classical m/N grid average differs from the time integral by \(O(N^{-1})\) in H^t using its uniformly bounded fixed-symbol time derivative in H^{t+1}, again quantized by (8). Thus
\[
\begin{split}
 \|T_{r,N}Q_Nf-Q_NT_r f\|_{\rm HS}
 \le C_{r,s}\big[&N^{-2}(\|f\|_{H^3}+N^{-s}\|f\|_{H^{s+3}})\\
                &+N^{-1}(\|f\|_{H^1}+N^{-s}\|f\|_{H^{s+1}})\big].       \tag{10}
\end{split}
\]
This is the actual integer Weyl calculus including aliases, and does not assume Nτ small. All smooth composition norms of T_r are bounded by some fixed B_r≥2 for the finitely many Sobolev orders used, since the maps are fixed smooth diffeomorphisms on the compact r-point torus. This verifies rather than assumes the fixed-dimension extension of the earlier estimate.

Set \(K=\lfloor N^{3/5}\rfloor\), and let \(L_{K,r,N}\) project onto the tensor Weyl cube \(|k|_\infty\le K\). For centered f supported on this cube, \(\|f\|_{H^t}\le C_t K^t\|f\|_2\). Put \(n=\lfloor b_r\log N\rfloor\) with b_r>0 small enough that \(B_r^n\le N^{1/20}\). Telescoping (10), with T_{r,N} a contraction and \(\|T_r^j f\|_{H^t}\le B_r^j\|f\|_{H^t}\), bounds the difference to \(Q_NT_r^n f\) by \(C_r n N^{-3/20}\|f\|_2\): indeed N^-2 K³≤N^-1/5, N^-1 K≤N^-2/5, and (K/N)^s≤1. By (7) and (8) the final norm is ≤\([q^n+C_r N^{-s}B_r^n K^s]\|f\|_2\), another negative power. Hence for some \(\eta_r>0\)
\[
                  \|T_{r,N}^n Q_N f\|_{\rm HS}\le C_r N^{-\eta_r}\|f\|_2. \tag{11}
\]

Let \(X\in\operatorname{ran}P_{r,N}\), \(\|X\|_{\rm HS}=1\), and L=1−||A_{r,N}²X||². The exact all-power loss bound is independent of r:
\[
       \|\operatorname{Ad}(D_{-j}^m)X-X\|_{\rm HS}\le2\sqrt{2L}
                                   \qquad j=0,1,2,\ m\in\mathbb Z .        \tag{12}
\]
To see it, the two squared losses to the orthogonal complement of P telescope to L; compare \(V_{r,N}^j X\) to \(A_{r,N}^j X\), with difference bounded by the two individual loss norms' sum ≤√(2L). The latter commutes with every power of Z collective. This compares entire powers, not m individual defects. Hence \(\|(I-T_{r,N}^n)X\|\le2n\sqrt{2L}\). The average is self-adjoint, so (11) gives
\[
    |\langle X,Q_N f\rangle|\le C_r(\log N\sqrt L+N^{-\eta_r})\|f\|_2 .     \tag{13}
\]
For X⊥I this bounds its full low-cube projection, using exact cube isometry and testing centered f; the scalar coefficient is zero. Right multiplication by any tensor permutation R_π is a Hilbert--Schmidt unitary commuting with P, V, all subgroup adjoints and thus the two-step losses, since R_π commutes with every Y^⊗r. If X⊥\(\mathscr P_{r,N}\), then XR_π⊥I for every π (inverses also among permutations). Consequently simultaneously in every chart
\[
          \|L_{K,r,N}(X R_\pi)\|_{\rm HS}
                   \le C_r(\log N\sqrt L+N^{-\eta_r}) .                   \tag{14}
\]
There are only r! charts for fixed r. This is a fixed-order extension of the two-chart delocalization, not yet a full norm gap.

## 3. Native shear words and capped logs in all physical pairing charts

Use the previously independently reviewed actual sixteen one-point words F_a, finite products of original groups at fixed real parameters chosen only from the literal map. In adapted unimodular coordinates \(w=(-4,3),k_*=(7,-5)\), they are fixed C² approximations of the sixteen ideal shears. Their derivative log stretch average is strictly positive uniformly in base point, tangent direction. More specifically the reviewed two-copy proof derives ideal average ≥s0²/16−3s0⁴>s0²/32 at s0=10^-3, approximation derivative error <10^-10 via the native stripe/Lie fields (including degree-two bracket modes), and obtains positive g and common bi-Lipschitz B≥2 with, for any sufficiently small nonzero chord d, average log length ratio ≥g. The words are fixed and finite, not an N-dependent approximation requiring a uniform long-word derivative bound. Let r_0>0 be a fixed small radius for this property, reducible later. For a list of any r chords at arbitrary base points with combined length \(R=(\sum|d_i|^2)^{1/2}\in(0,r_0]\), the same average log ratio ≥g follows by concavity of log for each word applied to the weighted sum of squared stretch ratios with weights |d_i|²/R², ignoring zero chords, and then averaging. This extends the reviewed two-chord inequality with no dependence on higher interpolation rank.

Identify X with its normalized physical vectorization \(\operatorname{vec}(X)/N^{r/2}\), r outgoing and r incoming legs. On incoming legs use transpose of one-point Weyl symbols so the classical group action is on the *same* phase coordinates (the complex-conjugate physical unitary gives exactly transposed conjugation). For π in S_r let
\[
    R_\pi(z)=\left(\sum_{i=1}^r |z_i-z_{r+\pi(i)}|^2\right)^{1/2}
\]
with adapted Euclidean torus distances. Each F_a acts on all 2r legs identically and is globally B-bi-Lipschitz in this metric; combined distance thus obeys the same B bounds. Put \(\chi\) smooth nonincreasing, equal to one on [0,1/2] and zero on [1,∞), and define
\[
 f_\delta(R)=-\int_\delta^{r_0}\chi(R/h)\frac{dh}{h},\qquad
                  a_\delta(z)=\sum_{\pi\in S_r} f_\delta(R_\pi(z)).       \tag{15}
\]
It equals log R−log r_0 plus a constant for \(R\in[\delta,r_0/2]\), is constant at \(R\le\delta/2\), zero at \(R\ge r_0\), and its log-derivative is between zero and one. For each chart's capped log the change under any F_a is bounded by log B; thus the sum of r! changes is bounded by r! log B uniformly, including overlap of many charts. The symbol is smooth because it is radial constant near zero and vanishes before any torus seam in relative coordinates.

We detail the dimension dependence in its scaled operator comparison. For an integrand \(b_h=\chi(R_\pi/h)\), or its pullback by any of the fixed intermediate group maps in these words, use common coordinates c=(z_1,…,z_r) of dimension 2r and relatives \(d_i=z_{r+\pi(i)}-z_i\), an invertible integer coordinate transform. The support has \(|d|\le C h\) by the fixed inverse Lipschitz bound. On rescaling d=h b, the relative quotient for any intermediate map is \([F(c_i+h b_i)-F(c_i)]/h=\int_0^1 DF(c_i+t h b_i)b_i\,dt\) in a local lift. Its fixed smooth seminorms on compact b-support are uniform in h including zero. Periodizing in b gives ordinary Fourier coefficients \(h^{2r}\widetilde b_{n,h j}\), \(n,j\in\mathbb Z^{2r}\), with arbitrarily rapid uniform decay in (n,hj) from smoothness/compact support. Consequently for every fixed integer t≥0
\[
                      \sum_l(1+|l|)^t|\hat b_h(l)|\le C_{r,t} h^{-t}.    \tag{16}
\]
Indeed sum \(h^{2r}(1+|n|+|hj|)^{-M}\) uniformly for M>4r+t with each weight costing at most C h^-t; the fixed integer coordinate change only changes constants. Smooth dependence of fixed intermediate words on their finitely many time parameters gives the same estimate for a parameter difference with an extra O(|Δs|), by differentiating the rescaled quotient. This proof works in physical dimension 4r without an h-dependent prefactor loss from a general C^k Fourier bound.

For the physical 2r-leg tensor quantization \(\operatorname{Op}_N\) with transpose on incoming legs, the operator-norm bound is the Fourier ℓ¹ norm. The exact kick commutator/Egorov sine residual is bounded by \(C_r N^{-2}\sum_l|l|^3|\hat b_h(l)|\), since each kick is a fixed finite sum of one-point terms; transpose reverses both operator orientation and conjugate kick and hence gives the same classical flow of its symbol. Duhamel per fixed kick and exact bare translations apply even across integral alias signs. Approximate each fixed real group parameter by a grid time m/N, using smooth parameter bound from (16) with cost at most \(C_r N^{-1}h^{-1}\), a safe upper bound. Integrating dh/h and summing the fixed finite number r! of charts proves
\[
 \|\mathcal F_{a,N}^*\operatorname{Op}_N(a_\delta)\mathcal F_{a,N}
          -\operatorname{Op}_N(a_\delta\circ F_a^{\times2r})\|
               \le C_r(N^{-2}\delta^{-3}+N^{-1}\delta^{-1}),              \tag{17}
\]
where \(\mathcal F_{a,N}\) is the exact quantum word on vectorized physical space with the orientation chosen consistently (inverse words if needed). Also \(\|\operatorname{Op}_N(a_\delta)\|\le C_r|\log\delta|\) by (16) at t=0. All the word lengths are fixed, independent of N; no repeated-clock Egorov estimate is hidden here.

The positive discrete Gaussian-frame anti-Wick probability \(\nu_N\) of the normalized 2r-leg state may replace these operator tests with error ≤\(C_r N^{-1/2}\delta^{-1}\). For clarity the one-leg finite coherent frame uses the centered periodized Gaussian (discrete Fourier transform another periodized Gaussian, by Poisson summation); position and Fourier centered second moments are O(N) in integer coordinates, so each elementary Weyl shift/multiplication has reference vector defect O(N^-1/2). Telescoping Weyl words, and bounding their scalar multiplication phases by C|l|²/N for |l|≤√N (trivial bound for larger labels), gives defect O(|l|/√N). Discrete covariance and character orthogonality make the anti-Wick quantization of each exact character its Weyl multiplied by the reference coherent expectation, with the corresponding transpose on incoming legs. This statement is exact including aliases; for large labels the two quantizations have norm≤1 and the trivial bound is enough. Thus by tensorization over fixed 2r and (16) at t=1 the integrand/coherently pulled-back integrand costs O_r(N^-1/2 h^-1), integrate dh/h. The Gaussian identities hold uniformly for all odd N and are not restricted to the earlier 41-power example.

Take \(\delta=K/(C_1N)\asymp N^{-2/5}\) with fixed C_1 large. All errors in (17) and anti-Wick comparison tend to zero: N^-2δ^-3=O(N^-4/5), N^-1δ^-1=O(N^-3/5), N^-1/2δ^-1=O(N^-1/10). For true near-survivors with \(L_N\log^2 N\to0\), each exact word's vector displacement is O_r(√L_N) by (12) telescoped over its fixed number of subgroup elements. Consequently the bounded observable expectation drift satisfies
\[
       \int\left[\tfrac1{16}\sum_a a_\delta(F_a^{\times2r}z)-a_\delta(z)\right]
                                   d\nu_N(z)=o(1),                       \tag{18}
\]
since the observable norm is O_r(log N) and all-scale comparison errors vanish.

## 4. Lower caps excluded simultaneously in every permutation chart

The exact finite paired coherent covariance identity applies to any r paired endpoint coordinates, including arbitrary entangled coefficients: independently sum simultaneous common translations of each pair. The distinct residues of the corresponding paired Weyl coefficient expansion of XR_π acquire distinct translation characters per pair. Independent finite orthogonality kills all cross terms except identical full r-label tuples. The marginal of the measured r difference labels is therefore exactly the convolution of the squared paired Weyl coefficient law of XR_π with the product of r reference ambiguity probabilities \(\pi_u=N^{-1}|\langle\psi_0,W_u\psi_0\rangle|^2\). Each is a probability by finite Weyl Parseval. Its position marginal, by summing the modulation index, is exactly the convolution of two centered position probabilities of the reference vector; analogously the Fourier marginal. Centered second moment is O(N) by cyclic triangle inequality and the reference centered moments from §3. These identities are the independently reviewed single-pair covariance and its prior two-pair tensorization; the independent common translation proof explicitly extends to arbitrary fixed r without independence of the *true* coefficient law. Adapted coordinates differ from Weyl labels divided by N by a fixed invertible rotation/integer linear transform.

Choose C_1 so large (fixed r and B) that \(R_\pi\le B\delta\) implies all r measured difference labels in their centered Weyl cube of radius K/2. If a true label tuple is outside radius K, this event needs some centered ambiguity displacement ≥K/2, by the cyclic triangle inequality. Chebyshev and a union over r give, using (14),
\[
       \nu_N\{R_\pi\le B\delta\}
             \le \|L_{K,r,N}(XR_\pi)\|^2+C_r N/K^2=o(1).                 \tag{19}
\]
If the chosen permutation convention maps chart π to π^-1, simply relabel the finite set; every chart is covered. Thus the union of all r! lower-cap exceptions has probability o(1) whenever X⊥\(\mathscr P_{r,N}\) and L_N log²N→0. This is a positive actual Husimi estimate at scale δ above the N^-1/2 coherent width, not an identification of a classical position difference with an exact Weyl label.

## 5. Upper transition caps and the all-order contradiction

Assume contrary to (1) that along a sequence of large odd N there are unit X_N∈ran P_{r,N}⊥\(\mathscr P_{r,N}\) with \(L_N\log^2N\to0\); this follows from failure of every uniform positive asymptotic gap constant. Extract a weak subsequential Husimi limit ν. The independent all-fixed-order pairing-support theorem provides physical multiset pairing: for ν-a.e. z at least one R_π(z)=0. It also proves that upon restriction to each positive-weight exact equality pattern and normalization, every pair of distinct class representatives has pair product Haar law. This follows by invariant pattern restriction and actual punctured pair invariant probability uniqueness, not by assuming the joint representative law is product. Each pattern is balanced in outgoing/incoming counts; the number of distinct representatives is at most r.

For every such fixed pattern, a diagram π with R_π≠0 has at least one chord between distinct representatives. If every pair of distinct representatives has adapted distance >2B r_0, then every nonzero R_π exceeds 2B r_0. Under pair product Haar, each distinct representative pair has probability O(B²r_0²) of lying within 2B r_0; union over at most r(r−1)/2 pairs and mixture over finitely many patterns gives a bad limiting mass ≤C_r B²r_0². The complete coincidence class has no such pair and is not bad. Thus on a set of limiting mass ≥1−C_r B²r_0², every diagram distance is either zero or >2B r_0, with at least one zero. The open set where every diagram distance is either \(<r_0/(2B)\) or \(>B r_0\), and at least one is in the first range, contains that good limiting set. Its finite-N liminf mass is at least the same by weak convergence.

Discard also the union of lower-cap exceptions (19). At every remaining point, all small diagram distances are in \((B\delta,r_0/(2B))\), retained within [δ,r_0/2] under each word, so the change of their capped log is exactly the change of the ordinary log radius. The r-chord average stretch from §3 is ≥g for each such diagram, with at least one small diagram. Every large diagram distance is >Br_0, remains >r_0 after every word and contributes exactly zero. On all omitted points the sum of capped-log changes is bounded below by −r! log B. Hence
\[
 \liminf_N\int\left[\tfrac1{16}\sum_a a_\delta(F_a^{\times2r}z)-a_\delta(z)\right]d\nu_N
        \ge g(1-C_r B^2 r_0^2)- r!\log B\, C_r B^2 r_0^2>g/2              \tag{20}
\]
by reducing fixed r_0 sufficiently before taking N→∞. All permutation charts, including any number of diagrams meeting at a repeated representative pattern, are treated symmetrically by the sum of logs. There is no selection of a dominant pairing, no inference from fixed-scale support alone to subcoherent-scale localization, and no loss from overlapping chart ambiguity. This contradicts (18). Therefore infimum of \(L_N\log^2 N\) on the stated unit complement is bounded below eventually; taking square roots of the two-step squared norm establishes (1), with a smaller positive constant. The same proof covers r=1, with only one chart and zero upper-transition bad mass.

## 6. Balanced moments and exact positive trace consequence

Since each Z^m is uniform independent at each step, the chronological average of balanced conjugations of Y_{d,N} is exactly \((P_{r,N}V_{r,N})^d\), without a phase replacement of U_N. The factor P V maps the whole operator space to ran P and is a contraction. On permutation span all maps equal identity and on its orthogonal complement they remain there, since adjoints also fix all permutations. Each subsequent step on ran P equals A. Thus (1) gives (2) for d≥1. For a fully Haar-distributed Y, its same balanced average is the orthogonal projection onto the common fixed space of all collective conjugations: invariance of Haar measure gives self-adjointness, idempotency, and range exactly the invariant vectors. Such a common fixed vector is fixed in particular by every Z^m and U_N and hence by P V. By (1) or (2) it lies in permutation span. Conversely each permutation commutes with every Y^⊗r. Hence the Haar average equals exactly \(\Pi_{r,N}\) and has rank r! for N≥r, with no imported representation theorem needed. This is convergence in the actual induced operator norm of the balanced moment, not a claim of full Haar total-variation mixing or unbalanced higher moment convergence.

The trace of \(\operatorname{Ad}(Y^{\otimes r})\) is exactly \(|\operatorname{Tr}Y|^{2r}\), by vectorization. Also P has rank N^{2r−1}: the coordinate basis of r outgoing/r incoming labels diagonalizes conjugation by Z collective and its equality is the single sum-difference linear congruence modulo N, with coefficient ±1 in any solved coordinate. Thus \((PV)^d-\Pi\) has rank at most N^{2r−1} for d≥1, and its trace error is bounded by that rank times the operator norm in (2), giving (3). This is an actual positive trace-moment theorem for the explicitly phase-twirled native product. For r=2 it contains the preceding total-hop positive matching trace; for arbitrary fixed r it provides every balanced moment at a rate uniform in N on the chosen clocks. **Crucially the independently phased chronological products are not the unmarked deterministic product U_N^d.** The broad physical low-total aperture is not this exact congruence either. No replacement of the actual fixed-map target or conclusion about BGS is made.
