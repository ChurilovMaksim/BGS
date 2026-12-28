# Signed date-resolved Poisson calendar for every native balanced permutation

**Registry:** BGS-TRACE-1935. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to `native_every_balanced_static_calendar_survival.md`, exact base SHA 7f34df4b3818fc8106bd15d2fd8368f6393eda097eeddf90c966ecc58b0378ff.** The previous normalized marked Schur trace gave coefficientwise fixed-count convergence for longer balanced cycles. Here independent variables for every date and a Wiener coefficient-norm estimate give the stronger joint **absolute signed coefficient** comparison for the entire microscopic collision calendar, despite there being no positivity for the constituent path weights of a general balanced permutation. In particular all fixed isolated-switch masses are evaluated relative to the protected weak pole.

## 1. Fixed weak sector and its tilted slow basis

Use the base theorem's literal static S, r fixed, derangement π, weak assignment space W, compressed contraction T=T_W, uniform unit vector y, bare one-body pmax p_N=O(N^-α), and allowed cross-label equality types E_e, e in a fixed index set of size J=binom(r,2)−r+n_2(π). Let C=union E_e. Base (10),(11) give uniform stationary coordinate mass |C|/|W|=O_r(1/N), each allowed collision type has mass 1/N+O_r(N^-2), pairwise intersections O_r(N^-2), and
\[
 \|1_CT\|,\ \|T1_C\|=O_r(\sqrt{p_N}),\qquad
 |(Ty-y)_x|,\ |(T^*y-y)_x|\le C_r\sqrt{p_N}\,y_x.             \tag{1}
\]
The base theorem proves one simple real λ∈[1−C_r/N,1], centered block D=Q_cTQ_c has norm ≤ρ_0<1 on y^⊥, and the off-diagonal constant-to-centered block norms O_r(N^-1/2). Let r_0 and l_0 denote right eigenvectors of T and T* for λ, respectively, normalized initially to have y coefficient one. This is possible by centered-block elimination: if an exterior eigenvector had zero y coefficient its eigenvalue would be in the centered spectrum. The Schur equations give
\[
 r_0=y+u,\quad l_0=y+v,\quad u,v\perp y,\quad
 \|u\|,\|v\|=O_r(N^{-1/2}),
\]
using the resolvent of λ−D or λ−D*. Set ℓ=l_0^*/(l_0^*r_0), so ℓr_0=1 and ℓT=λℓ. The normalizing denominator is 1+O_r(N^-1). Crucially the vectors are closer to uniform *on the rare coordinates*, by the exact eigen-equations and (1):
\[
 \begin{split}
 \|1_C(r_0-y)\|&\le\lambda^{-1}\big(\|1_C(Ty-y)\|
                       +|1-\lambda|\|1_Cy\|+\|1_C T\|\|u\|\big)\\
                 &=O_r(\sqrt{p_N}/\sqrt N+N^{-3/2}),\\
 \|(\ell-y^*)1_C\|&=O_r(\sqrt{p_N}/\sqrt N+N^{-3/2}).          \tag{2}
 \end{split}
\]
The second uses T* and the normalization factor. These estimates would not follow from a centered spectral gap alone; the base rare row-and-column projection norm matters.

Make a fixed change of basis on Cy⊕y^⊥ by W_0(a,z)=a r_0+(I−r_0ℓ)z. Under the original orthogonal coordinates W_0=I+O_r(N^-1/2), hence invertible with W_0^-1=I+O_r(N^-1/2). The first row of W_0^-1 is ℓ and first column of W_0 is r_0. Both summands are invariant for T. Thus W_0^-1 T W_0=diag(λ,D_0), with ||D_0||≤ρ_0+O_r(N^-1/2). In the case J=0 no marks exist and the result below is exact except for unmarked trace spectral tail.

## 2. Independently dated marks in coefficient norm

For m in the fixed positive band aN≤m≤bN, independently mark every date t=0,...,m−1 and each equality type e by a formal variable z_{t,e}. Let F_t=diag prod_e z_{t,e}^{1_{E_e}(x)}, acting on W. Work with finite polynomials in all mJ variables and the scalar coefficient norm ||f||_A=Σ_β |f_β|. For a matrix or row/column vector polynomial use ||M||_A=Σ_β ||M_β||, where the inner norm is operator (or Hilbert vector) norm. These norms are submultiplicative for compatible factors by coefficient convolution and triangle inequality. If B is a D-dimensional square polynomial matrix, ||Tr B||_A≤D||B||_A. No dimension factor is needed for resulting scalar block products. These are exact finite algebra inequalities, including when variables of distinct dates are different.

Write P_B for the coordinate projection of assignments with precisely the incident types in B⊂[J]. Then
\[
 F_t-I=\sum_{\varnothing\ne B\subset[J]}(z_{t,B}-1)P_B,
       \qquad z_{t,B}=\prod_{e\in B}z_{t,e},\quad P_B\le1_C.   \tag{3}
\]
The finite number of terms is independent of N and m. In particular (1) gives ||(F_t-I)T||_A=O_r(√p_N), and any pointwise or vector estimate using support C can be applied to this expansion with fixed coefficient cost. Let
\[
 W_0^{-1} F_t T W_0=\begin{pmatrix}a_t&c_t\\b_t&D_t\end{pmatrix}.
\]
The unmarked blocks are diagonal in this new basis. Using (2),(3), a_t=λℓ F_t r_0, and the uniform-coordinate collision mass count from the base theorem, we get
\[
 \begin{split}
 q_t&=1+N^{-1}\sum_e(z_{t,e}-1),\\
 \|a_t-\lambda q_t\|_{\mathcal A}&=O_r(\sqrt{p_N}/N+N^{-2}),\qquad
 \|a_t\|_{\mathcal A}\le1+C_r(\sqrt{p_N}/N+N^{-2}),\\
 \|b_t\|_{\mathcal A}&=O_r(N^{-1/2}),\qquad
 \|c_t\|_{\mathcal A}=O_r(\sqrt{p_N}/\sqrt N),\qquad
 \|D_t\|_{\mathcal A}\le\rho_1<1                              \tag{4}
 \end{split}
\]
for fixed ρ_1 and all large N. To justify the scalar error, in each term of (3) compare ℓP_B r_0 with y^*P_B y. Both vectors have rare-coordinate norm O(N^-1/2), and their rare-coordinate deviations are (2), giving error O(√p_N/N+N^-2). Under uniform W the polynomial E[f_t−1] differs from N^-1 Σ(z_e−1) coefficientwise in A norm by O_r(N^-2), since every term with at least two types requires a pairwise intersection; there are a fixed number of terms. q_t has nonnegative coefficients (N≥J) summing to one. The column bound comes from (F_t−I)Tr_0=λ(F_t−I)r_0 and (2). The row bound comes from ℓ(F_t−I)T on the image of the centered W_0 block, using ||ℓ1_C||=O(N^-1/2) and ||1_C T||=O(√p_N). Finally D_t−D_0 is a subblock of W_0^-1(F_t−I)T W_0, with A norm O_r(√p_N); combine with the strict D_0 contraction. This establishes every bound in (4) in coefficient norm, not just sup norm of evaluation on unit circles.

## 3. Uniform full-calendar coefficient comparison

Consider the trace polynomial Z(z)=Tr(F_{m-1}T⋯F_0T), exactly the original signed weak-matching closed-word expansion with one destination mark per date. In the slow/centered basis expand its trace over binary block paths, with scalar or centered state at each date cyclically. The all-scalar term is prod_t a_t. The all-centered term has A norm ≤|W|ρ_1^m. A mixed cyclic path has k≥1 excursions from scalar into center and back, where each excursion uses one b and one c, and for center run length h≥1 has h−1 intermediate D factors. By (4) the norm budget of its excursion contraction is at most ε_N ρ_1^{h−1} with ε_N=C_r√p_N/N. Cutting at any scalar state computes the trace as a product of scalar factors and scalar excursion contractions; no rank factor is incurred. The at most m remaining a factors contribute a bounded product, by (4) and m≤bN.

For fixed k, each actual binary cyclic path is specified by its k entry dates into the centered state and the positive lengths of the center runs. Counting all binom(m,k) choices of entry dates and all positive lengths, even inconsistent overlapping ones, only enlarges the bound on the sum of A norms. Summing the geometric estimates gives
\[
 \sum_{\text{mixed paths}}\|\text{trace term}\|_{\mathcal A}
 \le C_{r,b}\sum_{k=1}^m\binom mk
             \left(\frac{\varepsilon_N}{1-\rho_1}\right)^k
       =O_{r,b}(\sqrt{p_N}).                                  \tag{5}
\]
The cyclic trace expansion is over exact binary block sequences, not a division by the number of cuts. The unique entry-date set and run lengths give the bound directly even when a run crosses the cyclic starting date. This is the reason no extraneous factor m is paid for mixed traces.

Scalar telescoping using (4) and m=O(N) yields ||prod_t a_t−λ^m prod_t q_t||_A=O_r(√p_N+N^-1). Therefore, putting Z_0=Tr T^m=λ^m+O_r(N^r(ρ')^m) with fixed positive lower bound from the base theorem, we obtain
\[
 \boxed{\left\| Z(\mathbf z)/Z_0-\prod_{t=0}^{m-1}
       \left[1+\frac1N\sum_e(z_{t,e}-1)\right]\right\|_{\mathcal A}
       =O_{r,a,b}(\sqrt{p_N}+N^{-1}+N^r\rho_2^m),\quad\rho_2<1.} \tag{6}
\]
This is the absolute sum of the signed coefficient discrepancies over ALL date-resolved calendars: the number of dates/variables grows at Heisenberg scale and no growing-variable Fourier inversion loss is used. It is not a bound for the sum of absolute individual microscopic path amplitudes. The target polynomial is the genuine independent categorical process over dates, with no collision probability 1−J/N and each single type probability 1/N. The exact equality calendar within this weak sector is determined by the incident type subset at each date (the labeled classes merge accordingly), so (6) is also a total variation estimate, in the sense of ℓ1 absolute complex signed mass discrepancy, on exact equality calendars themselves. The original signed coefficients may not be nonnegative; probability terminology applies only to the target, except for complete-transposition matchings where the actual weak sector is positive.

## 4. Consequences and precise scope

The categorical target has no multiple-type collision date. Its chance of any two adjacent collision dates including cyclic last-to-first is at most m(J/N)^2=O(N^-1). Thus (6) proves that the sum of **absolute signed exact calendar scores** of these exceptional classes is o(1) after normalization by the positive weak trace, even when individual microscopic weights are complex. Every other collision date merges exactly two distinct original two-leg balanced classes and is isolated, giving two cyclic partition switches. The date count j has binomial law Bin(m,J/N) in the target; the multitype totals have independent Poisson comparison in total variation as follows. A product of J independent Pois(1/N) at each date differs from the categorical probabilities by O_r(N^-2) in ℓ1 (expand e^-J/N; total probability of count≥2 is O_r(N^-2) by second factorial moment). Tensor telescoping for probability vectors over m dates gives O_r(m/N²)=O(N^-1). Taking totals then yields independent Pois(m/N) per type. Pushforward cannot increase ℓ1 discrepancy. Consequently every fixed j≥0 has actual once-counted signed score within this weak matching of j nonbalanced dates and exactly 2j cyclic switches equal to
\[
      Z_0\ e^{-Jm/N}\frac{(Jm/N)^j}{j!}+o(1),                 \tag{7}
\]
and the whole vector of such normalized count masses is ℓ1-close to the indicated Poisson probabilities. This extends the positive transpose-pair switch result to arbitrary fixed balanced cycles including longer ones, up to their actual weak near-one pole. Exact constant survival is the j=0 case (base theorem (16)).

There is also a once-counted all-derangement comparison on exact equality calendars. Membership in another weak balanced matching is determined by the equality partition at each date, and if two distinct matching constraints hold together, at least one cross-class collision must occur at every date of the first matching (their generated partition merges two old classes). By (6), the ℓ1 norm of signed calendar scores in such an overlap, normalized by the first weak trace, is bounded by the error in (6) plus (J/N)^m from the target. Each weak trace is uniformly bounded, and the number of derangements is fixed. Thus the once-counted union differs in ℓ1 by o(1) from the sum of the individual exact-calendar signed distributions; the latter is in turn ℓ1-close to the positive mixture of the categorical target calendar laws weighted by their respective Z_0. Here the stronger overlap estimate follows from (6) on exact calendars, not from small total signed overlap alone. A path outside every weak balanced matching, any pairing calendar not lying in one such sector, singleton-rich histories, and the full signed unmarked static trace are not evaluated. This theorem concerns simultaneous cyclic closed replicas, not open block tensor products closed by arbitrary seams or replica permutations.

Dependencies are exactly those of the base balanced-survival theorem and elementary finite polynomial convolution and Hilbert block algebra. Finite tests and Lean kernels below verify only constituent facts, not the full static asymptotic.
