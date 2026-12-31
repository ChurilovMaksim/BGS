# Exact physical localization instrument with averaged preservation of sub-Planck directional mixed near-mode constraints

**Actual scoped quantum result.** The previous moving uncertainty gates were only selected profile subspaces; inserting a packet partition into an arbitrary large-rank near-mode was not justified. Here a genuine Weyl-covariant physical localization instrument resolves every arbitrary actual entangled near-mode into spatially/phase-space localized vectors at a coarse scale N^-21/50, and preserves the actual directional holonomy constraints and fixed smooth actual chronological losses **in square-mean over its outcomes** through the extended N^-11/20 directional aperture clock. The proof uses exact Weyl translation orthogonality and normalized HS Egorov plus actual one-leg flatness. This is not a claim that arbitrary high-winding supermacro observations survive localization, nor that each output individually lies in a selected fastest-gap profile or the pair-avoiding branch. The remaining paired Fourier/line-porosity and paired-sector analysis is required for a global gap.

## 1. Exact localization instrument, global coarse physical capture

Use the actual periodic ordinary Weyl system on each physical H_N. Let w=N^-beta, beta=21/50=.42, and choose a positive Gaussian aperture A=A_iso(g_w), g_w the positive periodized plane Gaussian of width w centered at zero. Here A_iso is the exact normalized isotropic discrete coherent anti-Wick quantization, a positive contraction up to the negligible normalization of the periodized Gaussian (which can be divided out). Its physical coherent grid is the actual N² Weyl grid. Write A=sum_u a_u W_u in a fixed centered ordinary Weyl basis, a_u=(1/N)Tr(W_u^* A). The exact Weyl coefficient identity, Poisson Gaussian tails and isotropic packet overlap give ||A||_{2,N}²=sum_u|a_u|² asymp w² and normalized weights |a_u|²/||A||_{2,N}² concentrated at |u|<=w^-1 log N with arbitrary polynomially small tail. Indeed the sampled periodized Gaussian Fourier coefficients have the ordinary factor constant w² exp(-c w² |u|²), with exponentially small aliases; the isotropic characteristic multiplies by exp(-c |u|²/N) up to exponentially small deck errors. Since w^2=N^-.84 >>N^-1, these two Gaussian width scales yield the asserted normalization by elementary lattice sums. No replacement of A by a projection is made.

For every grid translation z define the positive Kraus operator

    K_z = (W_z A W_z^*)/(N ||A||_{2,N}).                         (1)

Exact Weyl twirling gives sum_z K_z^*K_z=sum_z K_z K_z^*=I: the sum of conjugates of A² is N Tr(A²) I=N²||A||²_{2,N} I. Thus the instrument is both trace-preserving and unital after forgetting the outcome. At the four physical endpoints use its tensor product K_{\mathbf z}, with entrywise conjugation in the conjugate representation factors under the true physical reflection dictionary. For every unit X, Y_{\mathbf z}=K_{\mathbf z} X are unnormalized outcome vectors with sum_{\mathbf z}||Y||²=1 exactly. Their outcome probabilities are those norms squared. No separate postselection/purification is used.

These vectors really localize physically in average, not just label space. For example let B_z be the exact isotropic positive coherent aperture outside the physical ball centered at z of radius w log N. Then

    sum_z K_z^* B_z K_z = [Tr(A B_0 A)/Tr(A²)] I = o(N^-K) I    (2)

for every fixed K. The scalarization is exact Weyl twirling (B_z is the Weyl translate of B_0), even for a non-smooth exterior cutoff on the coherent grid. To see the bound, use 0<=A<=C I, so Tr(A B_0 A)=Tr(B_0 A²)<=C Tr(B_0 A). Expand both positive AW operators into coherent packet projectors. Their squared overlap is bounded by the native periodized Gaussian kernel at physical width O(sqrt(h)), and the A weight itself is w-Gaussian. Since w>>sqrt(h), the convolution has width O(w). Summing outside w log N costs O(N w² exp(-c log² N)); divide by Tr A² asymp N w². This reasoning uses positive overlap weights, not a localizer tail of an unknown propagated state. Tensoring (2) with the other factors' exact resolutions shows the average physical isotropic Husimi mass of each normalized outcome Y/||Y|| outside its assigned cell is superpolynomially small. In particular localization works for arbitrary entangled X, independently of any microlocal profile ansatz. These cells of width N^-.42 log N are larger than Planck length but shrink with N.

The nonselective localized physical marginal of endpoint i equals the channel sum_z K_z rho_i K_z^*, since all other instruments preserve trace. If ||rho_i-I/N||_1<=d_N, the aggregate localized marginal obeys the same bound: the channel is positive trace-preserving and unital, hence contracts the trace norm on Hermitian differences and fixes I/N. This exact aggregate flatness, not flatness of each outcome, will be essential.

## 2. Exact square-sum commutator identity and true directional library control

For an arbitrary one-leg matrix T with ||T||<=C, exact Fourier orthogonality of ordinary Weyl conjugation phases gives

    sum_z ||[T,K_z]||²_{2,N}
       = (sum_u |a_u|² ||[T,W_u]||²_{2,N}) / (sum_u |a_u|²).     (3)

Indeed expand (1) in the actual Weyl basis, K_z=(N||A||_{2,N})^-1 sum_u a_u chi_z(u) W_u; then sum squared normalized HS over z, killing distinct labels. This identity is in the actual finite periodic system, not an independence statement. Also

    0 <= sum_z [T,K_z]^*[T,K_z] <=4 C² I,                      (4)

by (R-S)^*(R-S)<=2R*R+2S*S, positivity and both relevant exact instrument budgets. Therefore on a vector X whose ith physical marginal is within d_N of I/N, the square-mean commutator acting in that factor is bounded by the RHS of (3) plus 4C²d_N, by trace norm duality. There is no factor equal to the number of cells.

Apply (3) to T=H_l for the actual directional lists l=B^±j e_i, both signs of the fixed axes and 0<=j<=J_N=floor((11/20) log N/log lambda). In the directional squeezed-aperture source SHA f32095aa we proved the actual normalized HS Egorov intermediate approximation

    ||H_{B^-j e_i}-Op_N(f_{i,N} composed with F^j)||_{2,N}=O(N^-c),
    ||f_{i,N} composed with F^j||C^k <= C_k N^{.561 k},        (5)

for a smooth mollification of the actual fixed holonomy symbol. The inverse clock has the same bounds. The rate follows from the native cubic sine HS remainder and the actual derivative ceiling; no operator norm of the intermediate Weyl matrix is used. Conjugation of the exact Weyl matrix by W_u translates its symbol in the physical torus by J u/N. For |u|<=N^.42 log N the mean-value bound gives the translated symbol difference in L² at most C N^{.561+.42-1} log N=o(1) at a power, and the same alias Cauchy estimate of that source gives negligible additional HS tail through arbitrarily many fixed derivatives (translation does not change those derivative bounds). The actual unitary HS error in (5) costs at most twice its norm by exact unitary conjugation. Thus

    sup_{l in directional list, |u|<=N^.42 log N} ||[H_l,W_u]||_{2,N}=O(N^-c'),     (6)

for some fixed c'>0. This uses the growth margin .561+.42<1. The tails of the weights in (3) are superpolynomially small and H_l is unitary; (3)-(4) therefore give the same fixed positive power square-mean commutator bounds for the directional H_l on the actual X with flat marginals. The same applies to the actual negative labels separately, tensor conjugations, and reversed clocks. It does NOT assert the corresponding bound for arbitrary supermacro l in the full polynomial library, whose operators may have true macroscopic noncommutativity.

On the four physical endpoints E_l is the actual tensor of appropriate H_l,H_-l and conjugate operators. Tensor telescope the commutator [E_l,K_{\mathbf z}]. In each of the four summands one factor is [H,K_z] (or its reflected version); preceding factors are H K_z, succeeding factors K_z H. Squaring the sum costs at most four times the individual squares. Exact summation over the three spectator outcomes cancels them to identities since both sum (H K_z)^*H K_z and sum(K_z H)^*K_z H equal I. Thus (3)-(6) imply

    sum_{\mathbf z} ||[E_l,K_{\mathbf z}] X||²=O(N^-c''+d_N).  (7)

For a near-mode phase e(l·y) with actual defect delta_N=O(N^-1/2 polylog(N)),

    sum_{\mathbf z} ||(E_l-e(l·y))Y_{\mathbf z}||²
       <=2||(E_l-e(l·y))X||²+2 sum_{\mathbf z}||[E_l,K_{\mathbf z}]X||²
       =O(N^-c''+d_N+delta_N²).                                (8)

This is the desired actual localization/near-constraint compatibility in square mean, with all cell outcomes included, not a product of selected projections or a rank-specific estimate. A fixed positive deficiency rate d_N is sufficient; the actual one-design gives the stated near-mode flatness.

## 3. Localized ensemble retains the two positive squeezed directional apertures

Use the exact normalized squeezed frame A_hat_+ of SHA f32095aa, with its HS approximation of H_l and op norm one on the whole forward directional list; separately A_hat_- for the reverse list. For a one-leg difference D with bounded op norm, the localized ensemble obeys

    sum_{\mathbf z} ||D^{(i)} Y_{\mathbf z}||²
       =Tr(rho_i^loc D*D) <=||D||²_{2,N}+||D||² d_N,           (9)

by the exact aggregate channel identity of §1. Thus the HS symbol transfers of that source tensor-telescope in this averaged norm, using (9) on each endpoint. Together with (8) and the exactly normalized positive frame, they imply that the outcome-weighted positive squeezed Husimi probabilities of the Y/||Y|| retain the directional mixed phase tests of the original near-mode with uniformly polynomially small error:

    sum_{\mathbf z} ||Y_{\mathbf z}||² ∫ |e(l·v)-e(l·y)|² dnu^+_{\mathbf z} =O(N^-c),
                     l=B^-j e_i, 0<=j<=J_N.                  (10)

The inverse list holds with nu^- analogously. Outcome vectors of zero norm are omitted. For the actual zero center y=0 apply the same exact first-exit along the structural L recurrence in that source on each positive outcome probability, then sum: union-bound costs O(log N) and remains a power. Hence

    sum_{\mathbf z} ||Y_{\mathbf z}||² nu^+_{\mathbf z}{|P_u v|>C N^-11/20 or not in centered box}=O(N^-c'),
    sum_{\mathbf z} ||Y_{\mathbf z}||² nu^-_{\mathbf z}{|P_s v|>C N^-11/20 or not in centered box}=O(N^-c').   (11)

Together with (2) this is actual physical coarse localization of arbitrary near-mode vectors *while preserving directional sub-Planck structure* in averaged positive probabilities. It avoids an unjustified assertion that projecting to a selected Planck packet leaves an arbitrary high-rank state invariant under the broad monitor. A normalized outcome is not claimed to have one-leg flatness on its own; exact aggregate flatness is what justifies (9). Markov gives that outcomes of total probability 1-o(1) satisfy the same requirements with slightly reduced rates, if desired. Neither a joint phase-space distribution at both sub-Planck widths nor a canonical coordinate transformation of h is assumed.

## 4. Preservation of fixed smooth chronological losses and near-pair observables through the directional clocks

Let Q be the actual common four-endpoint tensor evolution. Let B=b_N be any fixed smooth ordinary total chord multiplier supported outside the true P (or a fixed smooth physical four-endpoint product-symbol test quantized in the appropriate tensors, with uniformly convergent smooth Fourier expansion). For the ordinary chord multiplier, its exact finite Weyl character formula expresses it as an absolutely summable linear combination of tensor products of four ordinary physical Weyls and their exact conjugates, with signs fixed by their physical difference coordinates. The ordinary Fourier coefficients of a fixed smooth b decay faster than every power. The same is true of a fixed smooth four-endpoint test when expanded as product Fourier monomials. Both classes have uniformly bounded op norms by their absolute Fourier sums.

For |t|<=J_N set B_t=Q^-t B Q^t, the exact conjugated test. Truncate its original fixed symbol Fourier expansion to |k|<=N^kappa with kappa=.003 and fixed degree. The omitted absolute sum is arbitrarily polynomially small, also in square-sum commutator form by (4) and tensor Minkowski. For each retained product monomial the one-leg evolved Weyl is the actual U^-t W_k U^t or its inverse/conjugate. The same uniform cubic HS Egorov remainder as in (5), now initial character frequency at most N^.003, gives a smooth-symbol intermediate with C^r growth exponent <=.559 (take .565 conservatively) and normalized HS error at a fixed positive power. Equations (3)-(6) apply unchanged because .565+.42<1. Tensor telescope and Minkowski over the fixed absolute Fourier coefficients therefore give uniformly for all these t

    sum_{\mathbf z} ||[B_t,K_{\mathbf z}] X||²=O(N^-c+d_N).    (12)

For true broad exterior losses assume in addition the actual common-clock defect ||(Q-e(theta))X||<=delta_N and X in P, as for the static half-clock tapered near-mode. Then B X=0 exactly (smooth diagonal loss supported outside sharp P), and ||B_t X||<=C |t|delta_N by exact unitarity telescoping. Thus

    sum_{\mathbf z} ||B_t Y_{\mathbf z}||²=O(N^-c+d_N+t² delta_N²)  (13)

uniformly on the logarithmic directional clocks. Even a bounded positive smooth physical product loss test annihilating X up to the corresponding error has the analogous estimate. One can express such losses in the initial directional squeezed frame for t in its expanding sign: for each retained monomial, smooth f_k composed with F^t has the same derivative growth bounds, and the physical anisotropic Gaussian comparison (6) of SHA f32095aa gives its HS approximation by the corresponding A_hat_{sq}. Use (9) and the fixed absolute Fourier tails to obtain the aggregate error. Hence actual coarse-localized outcome ensembles also retain the positive *classically propagated* fixed smooth test expectations through the same sign's physical directional frame, uniformly up to the clock J_N. This is not a proof of a growing-time hard projection Egorov theorem.

For example let b_delta be a fixed smooth nonnegative test of a delta-neighborhood of a full opposite-sign pairing diagram in the four physical endpoint torus, with arbitrary fixed delta>0. If X has the common-clock defect, its expectation under the true B_t differs from the t=0 expectation by O(|t|delta_N), by unitarity. The directional squeezed ensemble thus sees the same average b_delta expectation at every date |t|<=J_N in its corresponding sign frame. If an initial invariant limiting Husimi law has small mass of that fixed neighborhood, Markov bounds the average fraction of such near-pair dates on the localized directional classical outcome trajectories. It does not show zero visits over the whole growing horizon (a union bound of a fixed small probability would not suffice), nor does localization preserve an arbitrary shrinking non-smooth pair mask. Such pair-near visits and compulsory all-scale line holes remain the genuine issue for applying the previous actual no-flat-line trapped-branch result.

**Boundary.** This is an exact positive localization-instrument and mean-square commutator estimate built from the true Weyl representation, actual cubic HS Egorov and actual one-leg Choi-frame flatness. It permits a physically coarse localized high-rank ensemble with directional sub-Planck constraints and smooth chronological losses, a concrete capture bridge absent from selected fixed/moving Hermite gates. It does not prove a global FUP in the nonstationary leaf charts or automatic microlocal boundedness of every outcome at sharp sub-Planck scales; it does not exclude mass on near-paired branches or force pair avoidance at all scales. No signed static seam estimate o(N), full-period residual or BGS/J2 closure is inferred.
