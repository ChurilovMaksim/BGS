# Arbitrary sparse failure-location tests for reversible-memory native short patches

**Candidate BGS-TRACE-2022.** This strengthens the exact threshold argument of [TRACE-2019](native_reversible_memory_distributed_patch_signed_deletion.md). It controls the total signed *variation over every individual low-cost failure set*, even when the final histogram target is chosen separately for each failure set. Three-date native patches and mixed arithmetic moduli suffice. It does not impose or infer a new spectral gap on a register enlarged physical system.

## 1. Literal chronology, neutral successful recording and the heterogeneous budget

Use the original fixed-pin native map, $N=41^n$, physical traceless HS space $H$, $D=N^2-1$ and $Q=\operatorname{Ad} U_N|_H$. As in TRACE-2019 fold two consecutive aligned arcs of equal length $d$ of one actual trace of length $m=2d+b_1+b_2$, with arbitrary fixed free seams $b_1,b_2\ge0$. At an aligned date write $J_{xy}=P_x\otimes P_y$ for the projectors onto the two full residues on $H\otimes H$, and propagate by $V=Q\otimes Q$. There are $B$ disjoint ordered contiguous patches $I_j$, length $h_j\ge3$ (not necessarily equal), and an arbitrary finite classical reversible register $\mathcal K$ with fixed starting state. Its updates controlled by the two current labels are the monomial unitaries of TRACE-2019. For each tested patch a partition of the register into sectors is fixed before sampling. The accept set at each date of a patch depends on the register sector before updating and is contained in the indicated mixed-sign row of fixed modulus $M_j$ for that patch. On accepted pairs the update restricted to its sector is independent of the current pair and preserves that sector. Unaccepted and unmonitored labels have arbitrary monomial updates. In particular the sector can depend on arbitrarily much earlier history when a new patch begins, but cannot distinguish the successful current labels within a patch by updating from them. The assumption and its explicit phase-erasure counterexample in TRACE-2019 are essential here.

For patch $j$, let $U_j$ denote its ordinary lifted chronology transfer with all labels allowed, and $S_j$ the transfer retaining success at every date of that patch. Fixed additional coordinate projections at any dates may also be inserted in *both* of these operators (and in the intervening chronology); this convention makes exact full-word exclusion possible. Then
\[
  \|U_j\|\le1,\qquad \|S_j\|\le1-\lambda_j,\qquad
  0<\lambda_j\le1.                                                    \tag{1}
\]
Indeed the second inequality is the direct sum per memory sector of the physical refined three-column contraction and the neutral sector register updates, as proved in TRACE-2019. For a patch of length $h_j$ using the common full or stretched-log row modulus and gap $\delta_{N,M_j}$, one may take
\[
 \lambda_j=1-(1-\delta_{N,M_j}/6)^{\lfloor(h_j-1)/2\rfloor},\quad
 \delta_{N,N}=c/\log^2N,\quad
 \delta_{N,M}=cM^{-10}
\]
at the explicit stretched-log alphabet of [TRACE-2002](native_explicit_stretched_log_signed_row_raw_congruence_deletion.md); the full gap is [TRACE-1964](native_uniform_mixed_sign_affine_collective_calendar_gap.md), with the nested estimate of TRACE-2007. One may use different allowed arithmetic moduli in different patches; no estimate for a single triple using different moduli is assumed. The mixed sign classes are singletons and have no protected invariant on this traceless pair.

Write
\[
 \rho_j=\lambda_j/4,\qquad G=\sum_{j=1}^B\lambda_j,\qquad
 L(S)=\sum_{j\in S}\log(1/\rho_j)\quad(S\subset\{1,\ldots,B\}).           \tag{2}
\]
Here $G$ is total contraction budget, and $L(S)$ is explicitly the cost of the failed patches, not an entropy assumption about when failures occur. Let $\mathbf a_S(u)$ be the sum of original signed amplitudes (including any prescribed monomial register phases) of full paired records with **exact failure set $S$**, ending in final register state $u$. This is a vector in counting $\ell^2(\mathcal K)$; no probability law for the full records is used.

## 2. Simultaneous all-mask estimates without enumerating their sizes

The following two bounds hold:
\[
 \boxed{
 \sum_{S\subset [B]}e^{-2L(S)}\|\mathbf a_S\|_2^2\le D^4e^{-G},
 \qquad
 \sum_{L(S)\le R}\|\mathbf a_S\|_2
      \le D^2\exp(-3G/8+3R/2)
 }\quad (R\ge0).                                                       \tag{3}
\]
In particular for $R\le G/12$, the second estimate is at most $D^2e^{-G/4}$. It supplies total variation in the failure-location variable with an $\ell^2$ terminal-register norm, not merely a bound on a sum grouped by failure count. Thus **every** bounded weight on exact failure sets of cost at most $R$, even a discontinuous nonlinear selection with no factorization, may be inserted. More generally the final test $f_S(u)$ may vary arbitrarily with the exact failure set if $\sup_S\|f_S\|_2\le1$ (or multiply the bound by this norm). A different specified terminal register state may be selected for each failure set, at no memory-size cost. No estimate for arbitrary bounded tests on a huge terminal register follows from (3).

To prove the statement, replace the lifted transfer of each entire patch by
\[
 M_j(z_j)=S_j+z_j(U_j-S_j).
\]
Leave all interpatch factors unchanged. Compose these in their actual chronological order and take the vector-valued physical partial trace against the swap closure and the fixed register input, exactly as in TRACE-2019. Denote the resulting polynomial by $P(z_1,\ldots,z_B)$. Its coefficient of $\prod_{j\in S}z_j$ is *exactly* $\mathbf a_S$. Indeed on the unique deterministic register trajectory of a full pair word the ordinary label contribution in each patch cancels from $U_j-S_j$ if and only if all its success predicates hold. Otherwise it occurs exactly once in that difference, with its original sign and final register state. The predicates are evaluated on each word using its ordinary register update throughout; no observed outcome is changed by the expansion. Equivalently, on expanding the difference in each selected factor, the coefficient multiplier is the product over successful-required patches of their success indicators and over failed-required patches of one minus their success indicators. This holds irrespective of dependencies between register sectors and past failures. A general quantum superposition readout without unique register paths would not justify this Boolean interpretation.

On the multivariate contour $|z_j|=\rho_j$ for all $j$, using (1) gives
\[
 \|M_j(z_j)\|\le1-\lambda_j+
        {\lambda_j\over4}(2-\lambda_j)\le1-\lambda_j/2 .
\]
The remaining factors have norm at most one. The physical partial trace over $H\otimes H$ costs at most $D^2$ in vector norm. Therefore
\[
       \sup_{|z_j|=\rho_j}\|P(z)\|_2\le D^2e^{-G/2}.                    \tag{4}
\]
Measure the contour angles independently with normalized circle measures. Orthogonality of all the distinct multilinear monomials in this finite-dimensional Hilbert space gives *exactly*
\[
 \int\|P(\rho_1e^{i\theta_1},\ldots,\rho_Be^{i\theta_B})\|_2^2
       \prod_j{d\theta_j\over2\pi}
     =\sum_S\|\mathbf a_S\|_2^2\prod_{j\in S}\rho_j^2 .
\]
With (4), this proves the first inequality of (3). Cauchy--Schwarz and the elementary partition function estimate
\[
 \sum_{L(S)\le R}e^{2L(S)}
 \le e^{3R}\sum_{S\subset[B]}e^{-L(S)}
 =e^{3R}\prod_j(1+\rho_j)\le e^{3R+G/4}
\]
then give the second inequality. This is a simultaneous absolute variation on the failure sets; there is no factor equal to the a priori number of allowed failure layouts. We have used a contour of an auxiliary polynomial marking failures in existing exact amplitudes, not a phase average of the fixed native map.

One can also bound the signed vector for arbitrary **failure-count** test with a sharper constant without using the multivariate averaging. Put $w_j=\lceil\log_2(4/\lambda_j)\rceil$ and take $z_j=z^{w_j}$ on $|z|=1/2$. Then $\|P(z^{w_1},\ldots,z^{w_B})\|_2\le D^2e^{-G/2}$ by the same patch estimate; its coefficients $\mathbf b_q$ sum original exact failure sets with integer cost $\sum_{j\in S}w_j=q$. Cauchy's coefficient bound and the geometric sum show that
\[
 \sum_{q\le J}\|\mathbf b_q\|_2
       \le 2D^2 e^{-G/2}2^J.                                         \tag{5}
\]
This groups sets having equal integer cost, unlike (3); in general one cannot separate their arbitrary location-dependent tests from (5). For common $\lambda=\delta_N/6$, one may instead take every $z_j=z$ on the contour $|z|=\delta_N/24$, obtaining
$\sum_{q\le J}\|\mathbf b_q\|_2\le2D^2e^{-B\delta_N/12}(24/\delta_N)^J$.

## 3. Exact global occupation targets chosen separately for every mask

Use the pure additive histogram register, starting at zero, from TRACE-2019. Thus each date increments by $e_{\pi_t(x\bmod M)}-e_{\pi_t(y\bmod M)}$ in the finite abelian group $\mathcal G=(\mathbb Z/(2d+1)\mathbb Z)^M$, where the alphabet and the prescribed relabelings are fixed for the whole histogram. The case $\pi_t=\mathrm{id}$ gives ordinary reduced histograms. When $\pi_t$ varies the same argument concerns the explicitly time-relabelled records, not generally the original occupation histograms. In this example success masks are fixed independently of the group register, and the increments are constant over their respective accept sets; in the common zero-difference case all successful increments are zero. With different patch moduli the histogram alphabet may be any common coarser divisor, or a more general finite abelian increment whose neutrality is verified at each accepted patch. There is no claim of neutral full-resolution occupation increments on coarse equality rows without additional restrictions.

For each exact failure set $S$ let $f_S:\mathcal G\to\mathbb C$ be an arbitrary specified function of the final memory value. Set
\[
 H_0=\sup_{L(S)\le R}\sum_\chi|\widehat f_S(\chi)|,\qquad
 \widehat f_S(\chi)=|\mathcal G|^{-1}
                  \sum_{u\in\mathcal G}f_S(u)\overline{\chi(u)} .
\]
There is the stronger Fourier readout consequence
\[
 \boxed{\quad
  \sum_{L(S)\le R}\left|\sum_u f_S(u)\mathbf a_S(u)\right|
     \le H_0 D^2 \exp(-7G/16+3R).
 \quad}                                                               \tag{6}
\]
For $R\le G/12$ this is at most $H_0D^2e^{-3G/16}$. In particular *every failure set may choose a different target histogram difference or subgroup coset of differences*; there is no factor for either class labels or the number of such choices. The proof must not use a fixed character average and then interchange the supremum of the Fourier weights with the sum over characters without justification.

Indeed, fix a character $\chi$. Insert its per-date character factor in each physical paired path. The factor is a diagonal unitary modification of the unrestricted physical step and is constant resulting in a unit scalar at each accepted date, so every patch bound (1) holds, uniformly in $\chi$. Because the masks are independent of group memory, this computes the scalar polynomial $P_\chi(z)$ whose coefficients are $\sum_u\chi(u)\mathbf a_S(u)$. It obeys (4) as a scalar bound. Single-coefficient Cauchy on the same multivariate contour gives for all $S,\chi$
\[
 \left|\sum_u\chi(u)\mathbf a_S(u)\right|
             \le D^2e^{-G/2+L(S)}.
\]
Use the Fourier expansion of the *particular* $f_S$ and then sum; the correct weight estimate is
\[
 \sum_{L(S)\le R}e^{L(S)}
 \le e^{3R}\sum_{S\subset[B]}e^{-2L(S)}
 = e^{3R}\prod_j(1+\rho_j^2)
 \le e^{3R+G/16},
\]
where $\lambda_j^2\le\lambda_j$. This proves (6). A coset indicator has normalized Fourier-Wiener norm one, including an exact terminal group value or the subgroup of all values, so all these tests are indeed allowed. For arbitrary memory-dependent predicates in §1 the vector estimates (3),(5) still apply; the scalar Fourier argument (6) requires the stated translation-invariant additive memory setup.

## 4. Native times, sieves and limitations

After inserting exact full-residue coordinate filters both $U_j$ and $S_j$ continue to satisfy (1), so all estimates hold unchanged. The linear inclusion--exclusion of the four entirety-of-word events (first arc zero, second arc zero, equal arcs, opposite arcs) after the complete exact failure-set selection costs at most the factor $16$ in the variation bounds (and in square-root form for the first bound of (3)). The scalar line omitted in $H$ is supported only on the unique full identically zero record of the original End trace (including free seams). For the nonzero sign-distinct selection that contribution is exactly excluded. It must otherwise be counted separately.

For illustration choose consecutive disjoint three-date patches, so $B=\lfloor d/3\rfloor$, $d\asymp N$. At one fixed allowed modulus $M$ use $\lambda_j=\delta_{N,M}/6$; then $G=B\delta_{N,M}/6$. The rigorous low-cost family $R=G/12$ includes **all** exact failure sets with
\[
 |S|\le {B\delta_{N,M}\over72\log(24/\delta_{N,M})}.
\]
Full-residue arithmetic permits order $N/(\log^2N\log\log N)$ arbitrarily located failed three-date patches. At stretched-log resolution the allowed count is of order $N/(M^{10}\log M)$. In both cases $G/\log N\to\infty$ and the estimates are superpolynomial uniformly on the fixed positive Heisenberg band (for bounded final-test norms, or subexponential cost in $G$). There need not be a single consecutive success interval of length $\gg\log^3N$ in the full-residue case: failures can be spaced about $O(\log^2N\log\log N)$ dates apart, while still satisfying the budget with suitable constants. This is a deterministic statement about the selection, not about how often the native path has such a failure pattern. Mixed patch resolutions have their own distinct costs (2).

The proof requires the genuine neutral-success hypothesis, actual disjoint patches, and low aggregate failure cost. It is not a high-entropy deletion theorem for the unrestricted unmatched complement. The general Fourier test cannot be inferred merely from a terminal $\ell^2$ bound, nor can a finite register freely store the common hidden successful label without changing the contraction (see the exact counterexample in TRACE-2019). No lower bound on mass or cancellation of the omitted failure sets is given, and no determination of the unmarked original signed scalar or of BGS/Sine₂ follows.

**Dependencies and verification scope.** Main inputs TRACE-2019, TRACE-2007, TRACE-1964 and TRACE-2002 in their precise reviewed row, chronological and invariant scope. The new proof is the exact multivariate failure polynomial, dimension-free partial trace contour bound, Hilbert-valued torus orthogonality, and weighted sparse-mask/Wiener estimates. Its finite algebra and nonnative replays verify the failure-vector coefficients and adversarial mask-dependent terminal choices, partition-function inequality and normalization. Their scope is not a formalization of the native analytic gaps or the asymptotic assertion.
