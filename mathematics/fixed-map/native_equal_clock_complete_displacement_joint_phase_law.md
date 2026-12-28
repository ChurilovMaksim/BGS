# Actual equal-clock complete-displacement joint phase law at exponential angular resolution

**Registry:** BGS-TRACE-1962. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Fifteenth-wave intrinsic W6 theorem.** Retain the literal fixed map and actual complex W6 coefficients at every odd N, fixed compact positive band aN≤m≤bN. With D=|G_m| and H=log λ, let r≥2 be a fixed integer (for example 2,3,…,1000), and impose the strict entropy margin
\[
             \kappa_r=rP-(r-1)H/2>0,
\tag{1}
\]
where P=P_L(p_0/2) is the true half-density pressure. In particular r=2 satisfies this by a wide margin. Sample r actual primitive roots independently with probability proportional to their original absolute half-density coefficients, and condition on their being on mutually distinct geometric orbits. Observe the **entire exact rooted displacement configuration** (y₂−y₁,…,y_r−y₁), not merely a coarse sector, and permit every bounded, complex or adaptive test of that data. The conditional joint law of their r principal physical action phases is exponentially close on a genuine exponentially fine phase grid to the product Haar phase law, averaged against the actual positive distribution of the full displacement configuration. No independence of geometric phases, random quantization, or independent choice of clock goes into this conclusion. A companion result treats their true fully corrected W6 phases on sublinear angular grid sizes. A raw mixed-charge ℓ² theorem underlies both: the raw nonzero-harmonic array over complete displacement configurations has polynomial norm even after deletion of every same-geometric coincidence.

## 1. Exact input and statement of the raw bound

Write G=Fix(L^m), D=|G|=exp(Hm+O(λ^-m)), A_m for the genuine primitive-root set, w(x)=|β_{N,m}(x)|1_{A_m}(x), and
\[
                Z=\sum_x w(x)=e^{Pm}(1+O(N^{-1})),\qquad
                B=\sum_x w(x)^2=1+O(e^{-c m}).
\]
The primitive restriction uses maintained TRACE1249, TRACE1132 and TRACE1921 (half-density pressure, actual squared amplitude pressure zero and proper-root absolute mass O(1), with proper-root squared mass exponentially small). In particular B≤C uniformly and P≥H/2−.00021 by the literal Wiener modulus bound TRACE625 §§3–4 as checked in TRACE1921 §5; this verifies (1) for the example r≤1000. On roots the same true dimension-independent winding-corrected action S_m and true full scalar log A_{N,m} from TRACE625 (W6) give, with a common unit scalar omitted,
\[
      \beta(x)=w(x)e(\theta(x))e^{i\delta(x)},\quad
      \theta=NS_m\pmod1,\quad \delta=\Im A_{N,m}.
\]
In this identity and below β is restricted to primitive roots when used with w. The omitted scalar is a fixed phase, and any restoration translates all phase observations by that phase without changing their Haar comparison.

For integer vectors k=(k₁,…,k_r) and ℓ=(ℓ₁,…,ℓ_r), define f_j(x)=w(x)e(k_j θ(x))exp(iℓ_j δ(x)). Put v₁=0, and let v=(v₂,…,v_r) range over G^{r−1}. The true raw array with distinct geometric roots is
\[
 C_{k,\ell}(v)=\sum_{x\in G}\prod_{j=1}^r f_j(x+v_j)
                1_{[x+v_i]\ne[x+v_j]\ \forall i<j}.
\tag{2}
\]
Here equality [y]=[z] means membership in the same L-cycle; the structural conjugacy identifies actual geometric cycles. There is no conjugation convention hidden in (2): a negative charge supplies the desired opposite phase. Write W(v)=C_{0,0}(v)≥0. For every k≠0 the following **raw, unnormalized bound** holds:
\[
 \boxed{\ 
 \|C_{k,\ell}\|_{\ell^2(G^{r-1};\mathrm{count})}
     \le C_r\left[N\min_{j:k_j\ne0} |k_j|e^{C|\ell_j|}+\sqrt m\right].
 \ }
\tag{3}
\]
In particular with ℓ fixed, all principal frequencies, however large but integral, cost only the smallest nonzero frequency and no Fourier cost on the other shores. The constant C depends on the compact band but not on k, ℓ. For true full phase frequencies take ℓ=k. For arbitrary complex masks V(v) one has the exact signed bound
\[
       \left|\sum_v V(v)C_{k,\ell}(v)\right|
                    \le \|V\|_2\,\|C_{k,\ell}\|_2.
\tag{4}
\]
No character summability or smoothness of V is assumed. The second norm in (3) is unnormalized counting ℓ², not a per-phase-sampled probability.

### Proof of (3)

The actual one-root all-character bound (TRACE1227 and TRACE1894, or direct W6 auxiliary comparison) is, for arbitrary integer k≠0 and ℓ and χ∈Ĝ,
\[
 \left|\sum_x w(x)e(kNS_m(x))e^{i\ell\delta(x)}\chi(x)\right|
                      \le C|k|N\exp(C|\ell|).
\tag{5}
\]
Indeed compare at true integer auxiliary dimension M=|k|N, conjugate if k<0. The positive real reference in the exact logarithmic amplitudes A_{N,m} and A_{M,m} is the same S_m^{sum}a_0. By TRACE625 (W3–W6), their deviations from it in the bare Wiener algebra are O(m/N+.22^m), O(m/M+.22^m), respectively, and the Wiener norm of Im A_{N,m} is O(1) on the band. The multiplying log for the comparison is Re A_{N,m}+iℓ Im A_{N,m}−A_{M,m}, or the conjugate counterpart. It costs O(1+|ℓ|) in Wiener norm. Restriction to G does not increase that norm; exact finite Fourier cap M on each true auxiliary rational-twist return gives (5) on all roots. Removing imprimitive roots costs O(1) because the removed modulus is exactly the original half-density weight. This argument retains full transverse scalar correction and does not continue the principal action to a nonintegral charge. Each f_j, charged or not, has exact ℓ² norm √B.

Temporarily omit distinctness in (2) to define T_{k,ℓ}. Use the unnormalized finite Fourier transform on G, F_j(χ)=Σ_x f_j(x)overline{χ(x)}. Its transform in the r−1 variables is
\[
 \widehat T(\chi_2,\ldots,\chi_r)
    =F_1((\chi_2\cdots\chi_r)^{-1})\prod_{j=2}^r F_j(\chi_j).
\tag{6}
\]
This follows immediately by replacing every v_j by y_j−x in the defining sum. Rebase the displacement configuration at any one of the r roots: the bijective change of variables v_i' = v_i−v_a (with omitted root a set to zero) permutes G^{r−1} and preserves counting norm. Thus choose index 1 to be any charged root with the best bound in (5). By Parseval in (6),
\[
 \begin{split}
 \sum_v|T(v)|^2
  &=D^{-(r-1)}\sum_{\chi_2,\ldots,\chi_r}
       |F_1((\chi_2\cdots\chi_r)^{-1})|^2
                      \prod_{j=2}^r|F_j(\chi_j)|^2\\
  &\le\|F_1\|_\infty^2 B^{r-1}.
 \end{split}
\tag{7}
\]
In particular the remaining r−1 root factors need no cancellation hypotheses.

To excise all geometric coincidences without sacrificing this bound, fix one offending pair i,j, rebase at i, and write A_x(v_j)=w(x)w(x+v_j)1_{[x]=[x+v_j]}. For fixed v_j the absolute array restricted to that offending pair is Σ_x A_x(v_j) times the translated products of weights on other independent displacement coordinates (inside the sum over x). Each translated product has counting ℓ² norm B^{(r−2)/2}. The triangle inequality in ℓ² over the remaining coordinates therefore bounds that restricted array's norm by B^{(r−2)/2} a(v_j), where a(v_j)=Σ_x A_x(v_j). The nonnegative same-geometric pair array a satisfies a(v_j)≤B by Cauchy–Schwarz, and Σ_{v_j}a(v_j)=mB by exact reroot modulus invariance and primitive period m. Hence ||a||₂≤√m B. Sum over the at most binom(r,2) offending pairs using the nonnegative union majorant; it bounds the absolute difference T−C and has norm at most binom(r,2)√m B^{r/2}. Combining with (7) proves (3). There is no double-counting in the defined distinctness event; overcounting occurs only in a positive upper bound. For r=2 this recovers the known q=1 relative-phase raw ℓ² estimate of physical_dense_winding_mass_and_sign_20261202 (§1) but now for every mixed phase vector and exact fixed feedback factors. For r≥3 it treats arbitrary full displacement configurations and all pairwise orbit exclusions.

## 2. Conditional mixed phase and arbitrary full displacement observations

Let
\[
 Z_r=\sum_v W(v),\qquad p(v)=W(v)/Z_r .
\]
The deleted absolute mass is bounded by binom(r,2)mB Z^{r−2}, by summing each possible same-geometric pair first and the other roots independently. Thus
\[
           Z_r=Z^r(1+O_r(m/Z^2))=e^{rPm}(1+O_r(N^{-1})),
\tag{8}
\]
and Z_r>0 for large N. Define the actual conditional probability ρ_v on the r-circle of principal phases θ(x+v_j), by weighting allowed x in (2) by the true product w(x+v_j)/W(v). If W(v)=0 define it arbitrarily; this set has zero p-mass. Fourier coefficients are C_{k,0}(v)/W(v) up to sign convention. For fixed ℓ, the same statement applies to the complex signed conditional measure including exp(iΣℓ_j δ(x+v_j)). Taking counting ℓ¹ by Cauchy in (3) gives
\[
 \boxed{\quad
 \sum_v p(v)\left|\widehat\rho_v(k)\right|
       \le C_r N\min_{j:k_j\ne0}|k_j|e^{-\kappa_r m},
                    \quad k\ne0.\quad}
\tag{9}
\]
For the true full-phase conditional probabilities (θ+δ/(2π)) replace the factor |k_j| by |k_j|e^{C|k_j|}; for signed frozen feedback use |k_j|e^{C|ℓ_j|}. Formula (9) is a conditional, simultaneous estimate in the precise sense of its counting sum: it dominates all bounded tests of the complete displacement, even if selected after computing the actual data. For conditioning on an arbitrary event of probability p_* in displacement data, divide its right side by p_*; hence exponentially rare displacement events remain admissible provided their positive mass exceeds the displayed error scale. A per-individual-v statement of uniform exponential precision is **not** inferred.

## 3. Exponentially fine TRUE joint principal-phase grid law

Let J≥2 be any integer and consider the J^r equal angular box partition on the r-torus, with coordinates allowed arbitrary independent angular grid origins, even chosen separately for every v. Denote the box distribution of ρ_v by ρ_v^{[J]} and the product uniform table by u_J. We prove that for any fixed
\[
              0<\eta<\frac{\kappa_r}{r/2+1},
              \qquad J\le e^{\eta m},
\tag{10}
\]
\[
                  \sum_v p(v)\|\rho_v^{[J]}-u_J\|_{TV}
                                \le C_{r,\eta}e^{-c_{r,\eta}m}.
\tag{11}
\]
There is an analogous mean conditional rectangle-discrepancy bound, uniform over every rectangle even chosen as a function of v. For the actual fully corrected W6 angles the corresponding conclusion is
\[
             \sum_v p(v)\|\rho_{v,\mathrm{phys}}^{[J]}-u_J\|_{TV}
                      \le C_r(e^{-c_r m}+\sqrt{J/m}),
                       \qquad J=o(m).
\tag{12}
\]
These use true probabilities of the point phases, not signed complex orbit measures. There is no claim of total variation convergence to continuous Haar for a finite atomic law.

**Proof.** For integer K≥2 use independent additive angular jitters, each with normalized squared Fejér (Jackson) density j_K(t) of degree <2K, with j_K(t)≤C K(1+K||t||)^{-4}; see the maintained TRACE1894 §2 elementary sine quotient proof. Its Fourier multipliers have modulus at most one by positivity/normalization. Put ρ_v^K=ρ_v*j_K^{⊗r}. By Parseval on the torus and Cauchy for probability density versus Haar,
\[
 \begin{split}
 \Delta_K&:=\sum_v p(v)\|\rho_v^K-\mathrm{Haar}^{\otimes r}\|_{TV}\\
 &\le (2Z_r)^{-1}\sum_v
         \left(\sum_{0<\|k\|_\infty<2K}|C_{k,0}(v)|^2\right)^{1/2}\\
 &\le \frac{D^{(r-1)/2}}{2Z_r}
         \left(\sum_{0<\|k\|_\infty<2K}\|C_{k,0}\|_2^2\right)^{1/2}\\
 &\le C_r N K^{r/2+1}e^{-\kappa_r m}.
 \end{split}
\tag{13}
\]
Here the finite sums over v with W(v)=0 vanish by definition, and no Markov/union loss in the number of phase cells is paid. For full phases insert ℓ=k into (3), giving the same last bound with extra exp(C'K).

For completeness transfer this smoothed estimate to the actual hard finite angular table, with a uniform argument valid for arbitrary grid origins depending on v. Conditional on v, couple a phase sample X with Y=X+independent jitters, so Y has law ρ_v^K. For 0<d≤1/(4J) the probability any coordinate jitter has size >d is ≤C_r(Kd)^-3 by the density tail. If all coordinate jitters have size ≤d and X,Y land in different boxes, Y is within distance d of some coordinate grid boundary. Haar volume of that collar is ≤2r Jd, so its probability under Y is ≤2rJd+TV(ρ_v^K,Haar^r). The box TV of the two laws is bounded by this coupling's mismatch probability, and the box TV of Y to uniform is ≤TV(ρ_v^K,Haar^r) by pushforward. Averaging proves
\[
  \sum_v p(v)\|\rho_v^{[J]}-u_J\|_{TV}
       \le 2\Delta_K+C_r(Jd+(Kd)^{-3}).
\tag{14}
\]
Take d=(JK)^-1/2 when K≥16J, and otherwise use the trivial bound one. For principal phases choose K=⌊e^{σm}⌋ with η<σ<κ_r/(r/2+1); (13),(14) prove (11), including arbitrary grid translations and unions of any boxes chosen separately for each displacement. For full phases choose K=⌊c m⌋ with c>0 sufficiently small that C' c<κ_r/2; (13),(14) give (12). For an arbitrary coordinate rectangle, replace the collar size 2rJd by at most 4rd; repeat the coupling against its box event. This proves mean conditional rectangle discrepancy at the same exponential principal rate (and O(m^-1/2) full-phase rate) uniformly when rectangles depend on v. Markov's inequality then also gives exponentially small bad displacement mass for a slightly weakened principal exponent, or vanishing bad mass at any slower full-phase error threshold.

## 4. Dense pairs, raw scales, and the remaining fixed pin

For r=2 the genuine half-density pair population after deleting all independent-reroot long blanks of length L=⌈C_D log(2m)⌉ has probability 1−O(m²e^{-2PL}) under the pair law (TRACE1888), with C_D sufficiently large. The principal hard-grid conclusions in (11) already allow conditioning on every subset of COMPLETE displacement data without any Wiener cost. A particular all-reroot dense event need not be determined by the single rooted displacement. It can still be transferred to that additional event with **additive normalized error** O(m²e^{-2PL}) by discarding its positive exceptional mass once (including change of displacement marginal); with L=(log(2m))² this is superpolynomial but not exponential in m. No incorrect exponential precision for that all-alignments event at logarithmic threshold is claimed. Alternatively choose threshold L=εm to retain exponential precision for this dense event in normalized units. For any event of positive conditional probability p_* depending solely on actual complete displacement data, (11) yields exactly the same bound divided by p_*; thus even many exponentially rare or high-complexity individual displacement selections admit a fine conditional joint phase law.

All of the preceding oscillatory estimates refer to the real literal unmarked W6 roots and their true amplitudes, with no phase reassignments. However the conditional positive half-density population has exponential total absolute weight e^{rPm}. Normalized conditional phase cancellation does not determine the raw scalar pin: conversion from (9) to the raw sum over all displacement configurations costs Z_r and permits a remaining scale of order N D^{(r−1)/2}. Even the true pair k=(−1,1) and unweighted mask V≡1 needs a stronger coherent sum bound; (3) provides a useful polynomial raw norm, but (4) pays the cost of the full exponential displacement space. It is not permissible to use the fine positive grid approximation (11) as an O(1) raw unmarked estimate or claim the canonical retained signed compensation −4/3. The full BGS/Sine₂ theorem remains open.

**Dependencies and controls.** Exact W6 TRACE625(W3–W6), true auxiliary all-integer-level Fourier cap (primitive diagonal phase/modulus input §1, TRACE1227 and TRACE1894), TRACE1249 pressure-zero modulus and TRACE1132 signed/absolute repeat estimates, TRACE1921 half-density pressure, physical_dense_winding_mass_and_sign_20261202 §1 pair raw q=1 special case, TRACE1888 all-reroot positive blank rarity. The present multi-root displacement Parseval, exact collision exclusion in counting ℓ², adaptive observation bound and grid-TV proof are finite Fourier/elementary arguments. The accompanying finite controls check these algebraic constituents, not the native W6 analytic inputs; Lean certificates concern narrow finite inequalities only.
