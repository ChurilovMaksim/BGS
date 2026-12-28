# Quantitative joint compatible matrix-entry law from positive moments and exact finite Haar block density

**Registry:** BGS-TRACE-1805. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Weak triangular compatible-deck modulus law.** Retain `native-harmonic-schur-all-permutation-genus.md` (historical reviewed SHA256 `2027f7205cfdfc3a770299022901d1ae406229e5054be1c4abd05ee69b54c35e`) and its repeated/positive entry companion `native-harmonic-schur-repeated-diagram-companion.md` historical reviewed SHA `b93deca6595689667e596a859a81f43e2601d02fe276dd775f4cfb7d257f489f`, in the actual weak triangular cumulative-gauge compatible-deck corridor on N=41^n. Use the already reviewed elementary global one-variable polynomial brackets of `native-harmonic-relative-cdf-trace-law.md` historical reviewed SHA `9513c1bb53ec4a87cb31c1376430662c3cd25fe40842824c253e4dc40653e3aa`, *only* as an approximation construction on the exponential comparator, not as a native matrix-entry theorem. The new mechanisms are factorial coefficient stability for separable positive polynomials, a direct sequential-sphere proof of exact Haar block density and its deterministic Gaussian comparison, and a product CDF bracket on the actual joint cell distribution. In particular we compare actual mixed moments directly to **Haar** before its Gaussian comparison to avoid amplifying the algebraic k²/N entry correction in the high-degree polynomial approximation. This modulus theorem does not determine an absolute complex-phase law, the fixed physical pin, full N²-entry independence, or eigenangle correlation.

## 1. Statements

Let X=Nβ² satisfy X/log N→∞ and the gauge raw corridor of the primary Schur theorem, with total native balanced integral degree r=r_N→∞, so r=o(N^{1/6}). Fix a>0, actual compatible deck h and time m≥aN. Let l=l_N≥1 distinct matrix-coordinate locations (a_j,b_j), which may move with N and share arbitrary rows/columns, and write
\[
        Z_j=N|V_{a_j b_j}|^2,\qquad j=1,\ldots,l .                         \tag{1}
\]
V is the one actual sampled compatible endpoint matrix. Let P denote their joint law and E the law of l independent Exp(1) variables. Let q_N=N^{49}e^{-c_a X}, where c_a>0 is the fixed native relative constant in the primary/companion Schur estimate, and choose an absolute constant C_*>1 from §2. Put
\[
          K=\min\{r,\lfloor c_a X/(4\log C_*)\rfloor\},\qquad
          D=\lfloor K/l\rfloor,\qquad \tau_N=C_a q_N C_*^K .              \tag{2}
\]
Then K→∞, and the error parameter τ_N (not the physical coupling) decays faster than any power of N. In the statements requiring convergence suppose \(l^3/K\to0\), so D→∞. For a rectangle \(\mathcal R=\prod_{j=1}^l I_j\) of intervals of [0,∞) with arbitrary open/closed endpoints (finite or infinite upper endpoint), uniformly every such rectangle, location and actual h,m,
\[
 \boxed{|P(\mathcal R)-E(\mathcal R)|
             \le C_a\left(l^{3/2}/\sqrt K + l^3/N +\tau_N\right).}         \tag{3}
\]
This is a simultaneous rectangular distribution bound, not convergence in total variation of the generally finite compatible law to a continuous product.

There is a relative version for rectangles with strictly positive comparator mass. Write p_j=E(I_j)>0 and p=∏p_j. Let a_j^*≥0 now denote the *numeric lower endpoint of interval I_j* (not the row label a_j in (1)), with a_j^*=0 if unbounded to the left on [0,∞). Put T_+=∑ a_j^*. For each interval define \(\Delta_j\) as the sum of the following positive bracket-error bounds at its finite effective endpoints (use zero for endpoints not needing approximation, e.g. [0,∞)):
\[
 \Delta_D(t)=\begin{cases}
     C(e^{-t}\sqrt{t/D}+D^{-1}),&0\le t\le A\lfloor D/3\rfloor,\\
     (D/t)^D,&t>A\lfloor D/3\rfloor,
 \end{cases}                                                              \tag{4}
\]
with the fixed large A of the preceding CDF bracket proof. There are at most two terms per interval. Any harmless upper constant enlargements in Δ_D are permitted. If
\[
               S_{\rm rel}:=\sum_j\Delta_j/p_j\longrightarrow0,
            \qquad \frac{(l^2+T_+)^2}{N}\longrightarrow0,                  \tag{5}
\]
then
\[
                         \boxed{P(\mathcal R)/E(\mathcal R)\to1}           \tag{6}
\]
uniformly with the displayed parameters and errors. More explicitly the relative error is bounded by an absolute constant times
\[
     \frac{l^3+(l^2+T_+)^2}{N} +\tau_N(1+S_{\rm rel}e^{S_{\rm rel}})
                     + S_{\rm rel}e^{S_{\rm rel}}                         \tag{7}
\]
for large N with l≤r, D≥12. The factor involving T_+ is the finite Haar-to-Gaussian **relative** conditioning cost, and does not have inverse event-probability amplification. Conditions (5) may thus be useful even when p→0 extremely fast.

For instance, take any mixture of lower orthants at thresholds 0<t_j≤1 and upper orthants at thresholds 0≤t_j≤A floor(D/3), with either endpoint convention. The relative bracket contributions in (5) may respectively be bounded by
\[
       C[(Dt_j)^{-1/2}+(Dt_j)^{-1}],\qquad
       C[\sqrt{t_j/D}+e^{t_j}/D].                                         \tag{8}
\]
Together with the finite Haar conditioning cost this gives simultaneous relative lower/upper cell probabilities when their sum tends to zero. For lower-only bounds T_+=0. At fixed l, X=(log N)^2 and r=⌊N^γ⌋ for 0<γ<1/6, K has order (log N)^2 and the absolute joint rate is O((log N)^−1); relative lower thresholds can tend to zero with t_j (log N)^2→∞, upper thresholds can reach log K−ω_N with ω_N→∞. Growing l=o((log N)^{2/3}) is allowed in (3) in that polylog-strength example. More generally with r=⌊N^γ⌋, X=N^u satisfying the strict gauge inequalities, K has power min(γ,u); any l=⌊N^δ⌋ with 0≤δ<min(γ,u)/3 obeys the absolute theorem. For γ,u both just below 1/8 all four inequalities are strict, so every fixed δ<1/24 is possible. This is a true polynomial number of joint matrix cells. No complexity claim for a much larger full matrix sample.

## 2. Positive mixed moments transfer separable polynomial products directly to their Haar law

For the same cell list (distinct coordinates, arbitrary shared rows and columns), let H denote the corresponding squared-modulus variables of a Haar U(N). The repeated positive companion's (3),(12),(13) give the following refinement of its printed (7): for every nonnegative integral polynomial monomial multi-index m=(m_1,…,m_l) with total degree ≤r,
\[
 \left|\mathbb E_P\prod_j Z_j^{m_j}-\mathbb E_H\prod_j Z_j^{m_j}\right|
                             \le C_a q_N\prod_j m_j! .                   \tag{9}
\]
Indeed (3) multiplies D0(F) by the geometric ∑ q_N^d≤2q_N; in the positive repeated-coordinate case (12) gives D0(F)≤C |H_{\rm stab}|N^{-k}, with stabilizer size ∏m_j! and total degree k. Multiplying by N^k gives (9). For the zero multi-index both sides equal one. This uses precisely the **actual-minus-Haar** error rather than O(k²/N+q_N) actual-minus-factorial approximation. This prevents the finite Haar correction from being multiplied by exponential polynomial coefficients.

For any complex polynomial g(x)=∑ b_i x^i define its factorial coefficient norm \(\|g\|_{\rm fac}=\sum_i|b_i|i!\). We prove for every real polynomial g≥0 on [0,∞), degree D_g,
\[
          \|g\|_{\rm fac}\le C_*^{D_g}\int_0^\infty g(x)e^{-x}dx            \tag{10}
\]
with one universal C_* (e.g. C_*=100 suffices by the estimates below). For nonnegative constants degree zero the equality is exact. Use ordinary orthonormal Laguerre L_j with coefficient list already established in the previous radial theorem. For i,j≥0, expansion and binomial bound give
\[
 \|L_i L_j\|_{\rm fac}\le\sum_{a\le i,b\le j}\binom ia\binom jb (a+b)!/(a!b!)
            \le 3^{i+j},                                                  \tag{11}
\]
since binom(a+b,a)≤2^{a+b}. For x times the product and i,j≤k, multiply the RHS bound by (2k+1), from the (a+b+1) factorial ratio. Let p=∑_{i=0}^k a_i L_i. Triangle inequality and Cauchy-Schwarz give
\[
 \||p|^2\|_{\rm fac}\le\Big(\sum_i|a_i|3^i\Big)^2
      \le \frac{9^{k+1}}8\ \int|p|^2e^{-x}dx .                            \tag{12}
\]
For x|p|² use the factor (2k+1) times (12); the finite Laguerre Hardy inequality from the radial CDF theorem gives \(\int|p|²e^{-x}\le(k+1)\int x|p|²e^{-x}\). Thus
\[
 \|x|p|^2\|_{\rm fac}\le(2k+1)(k+1)\frac{9^{k+1}}8\int x|p|²e^{-x}dx .    \tag{13}
\]
Every real polynomial g nonnegative on [0,∞), degree n, splits as |p|²+x|q|² with deg p≤floor(n/2), deg q≤floor((n−1)/2) by factorization of g(t²)=|f(t)|² and even/odd averaging, as proved in the radial theorem. Apply (12),(13) to the two terms. For k≥1, 2k+1≤3^k and k+1≤2^k, so the weighted factor is ≤(9/8)54^k; the unweighted factor ≤(9/8)9^k. For degree-zero square terms use their exact constant norm, and for x times degree-zero square exact factorial norm equals its Exp mean. All factors are bounded by C_*^n for n≥1, e.g. 100^n. This proves (10) uniformly even for N-dependent polynomial coefficients with tiny integral; no lower bound on that integral needed except positivity for nonzero g.

Now if g_j≥0 are real one-variable polynomials and ∑_j deg g_j≤K, expand their separable product using (9) and the product factorial coefficient norm, which factors exactly across distinct variables. Hence
\[
 \left|\mathbb E_P\prod_j g_j(Z_j)-\mathbb E_H\prod_j g_j(Z_j)\right|
 \le C_a q_N\prod_j\|g_j\|_{\rm fac}
 \le\tau_N\prod_j\mathbb E_{\rm Exp}g_j .                                 \tag{14}
\]
The final product equals E expectation by *comparator* independence. The actual law and Haar joint entries are not assumed independent. An identically zero factor gives an exact zero; no division occurs. Nonnegative constants contribute no artificial factor C_*. Since K≤c_a X/(4 log C_*), \(\tau_N\le C_a N^{49}e^{-3c_aX/4}\), faster than any power by X/log N→∞. Positive polynomial products, or sums of such products by triangle inequality, are the only higher-dimensional tests needed below; no coefficient estimate for general signed multivariate polynomials asserted.

## 3. Self-contained Haar block density upper and relative Gaussian comparison

Take p distinct row labels and q distinct column labels used by the l cells, p,q≤l. Haar row/column permutations send this block to the first p rows and first q columns with arbitrary fixed ordering. Distinct cells have distinct coordinates inside that block. Because l≤r=o(N^{1/6}) in the intended ranges, eventually p+q≤N/2. Let Z_block be this unscaled complex p by q block, and Y=√N Z_block. The exact density of Y relative to a p by q matrix of independent standard complex Gaussian entries (density π^-1e^{-|z|²} per entry) is
\[
 \mathscr R_N(Y)=c_{N,p,q}\exp(\operatorname{Tr}Y^*Y)
           \det(I_q-Y^*Y/N)^{N-p-q}\,1_{Y^*Y< N I_q},                     \tag{15}
\]
where determinant factors with zero eigenvalues are one, and
\[
                    c_{N,p,q}=\prod_{j=1}^q\prod_{i=1}^p
                                         (1-(i+j-1)/N).                   \tag{16}
\]
For clarity we derive it rather than import a new Haar truncation theorem.

For a uniform unit vector in C^D the first p coordinates have Lebesgue density
\[
          \frac{\Gamma(D)}{\pi^p\Gamma(D-p)}(1-\|z\|^2)^{D-p-1}
                                   1_{\|z\|<1},                          \tag{17}
\]
for integers D>p. Indeed normalize a standard complex Gaussian vector by its Euclidean length: direction is uniform by unitary invariance. The sums of its first p and remaining D-p squared coordinates are independent gamma variables of integer shapes p,D-p, by convolution of Exp variables. Their ratio to the total is beta(p,D-p), by the elementary two-variable Jacobian; independent uniform direction in C^p gives (17) by polar integration \(\int h(\|z\|^2)dz=\pi^p/(p-1)!\int_0^\infty h(u)u^{p-1}du\). The polar normalization follows by Gaussian integral or unit ball volume. All powers use complex dimension, not the real-sphere exponent.

Sample the first q Haar columns sequentially, each uniform on the unit sphere in the orthogonal complement of earlier columns of dimension D_j=N-j+1. This conditional rule follows from invariance of the Haar frame under the unitaries fixing its earlier columns; equivalently the iterative uniform-sphere frame construction is left-unitary invariant and equals the Haar frame law by uniqueness of the invariant probability on the frame space. If the top p components of earlier columns form Z_{j-1}, the linear map from that complement to the first p rows has row Gram matrix \(C_{j-1}=I_p-Z_{j-1}Z_{j-1}^*\). It depends only on the already observed upper block; the random projected unit vector has covariance \(C_{j-1}/D_j\). For C_{j-1}>0 its composition with C_{j-1}^-1/2 is a coisometry; extending its orthonormal rows gives a unitary basis in the complement. Thus the conditional upper vector z_j has the law of C_{j-1}^{1/2} times the first p coordinates of a new uniform sphere in C^{D_j}. Formula (17), complex Jacobian det C_{j-1}, gives conditional density
\[
 \frac{\Gamma(N-j+1)}{\pi^p\Gamma(N-p-j+1)}(\det C_{j-1})^{-1}
          (1-z_j^* C_{j-1}^{-1}z_j)^{N-p-j},                              \tag{18}
\]
on the positivity ellipsoid. The determinant lemma gives det C_j=det C_{j-1}(1-z_j^* C_{j-1}^{-1}z_j), so the powers of every earlier det C_{j-1} telescope between consecutive conditional densities. Positive definiteness holds almost surely inductively by (18), starting C0=I_p. Thus joint unscaled density on I_p-Z_qZ_q^*>0 is product of its constants times det(C_q)^{N-p-q}. By the equality of nonzero spectra of ZZ^* and Z^*Z, use I_q-Z^*Z. Rescale Y=√N Z_block (Jacobian N^{-pq}) and divide by iid complex Gaussian density; the gamma ratios become exactly (16), proving (15). No external matrix-integral normalization assumed.

Since each factor in (16) lies in (0,1], c≤1; and p+q≤N/2 implies log c≥−C l³/N by log(1−u)≥−2u for 0≤u≤1/2 and summation over i,j. Let λ_i≥0 be eigenvalues of Y^*Y in support. With a_0=p+q and c_0=N-a_0≥N/2, the elementary bound log(1−v)≤−v-v²/2 gives per eigenvalue
\[
 \lambda_i+c_0\log(1-\lambda_i/N)
       \le a_0\lambda_i/N-c_0\lambda_i^2/(2N^2)
       \le a_0^2/(2c_0).
\]
Summing ≤q a_0²/(2c_0)≤C l³/N. Thus the density ratio is **globally** bounded above (including outside support):
\[
                   0\le\mathscr R_N(Y)\le 1+\theta_N,\qquad
                  \theta_N=e^{C l^3/N}-1=O(l^3/N).                        \tag{19}
\]
The constants absolute for l≤r. Since both laws are normalized, total variation in the event-sup convention is ≤θ_N; indeed positive part of density difference integrates ≤θ_N, and negative part same mass. Therefore all selected squared coordinate laws satisfy
\[
 |H(\mathcal R)-E(\mathcal R)|\le\theta_N,\qquad
                   \mathbb E_H g\le(1+\theta_N)\mathbb E_E g              \tag{20}
\]
for any nonnegative measurable selected-cell function g, including the unbounded positive polynomial brackets. Independence of the comparator E follows from the underlying iid Gaussian block squared moduli.

**Relative conditioning estimate.** Suppose rectangle R has p_R=E(R)>0 and numeric lower endpoints a_j^* as above. Under iid Gaussian conditional on these distinct-cell squared moduli events, the selected squared entries remain independent truncated exponentials. A truncated Exp conditioned to an interval with lower endpoint a_j^* is stochastically dominated by a_j^*+Exp(1), by memorylessness and upper truncation; open/closed endpoints irrelevant to the continuous comparator. The other untested entries retain their independent Exp laws. Thus W=Tr Y^*Y conditioned on R is stochastically dominated by \(T_++\Gamma(pq,1)\) and
\[
                         \mathbb E_G[W^2\mid R]\le C(T_++l^2)^2 .          \tag{21}
\]
Here G denotes the iid Gaussian block law, Γ the sum of pq Exp variables. One can verify the domination by independent scalar quantile couplings and gamma's second moment pq(pq+1). On W≤N/2 each λ_i≤N/2; log(1−v)≥−v−v² for 0≤v≤1/2 by summing the residual power series. Consequently (15), log c≥−C l³/N and Σλ_i²≤W² give
\[
            \mathscr R_N(Y)\ge\exp[-C l^3/N-W^2/N]\qquad(W\le N/2).        \tag{22}
\]
Use e^{-u}≥1−u and Markov outside W≤N/2, then (21):
\[
 \frac{H(\mathcal R)}{E(\mathcal R)}=\mathbb E_G[\mathscr R_N(Y)\mid R]
    \ge1-C\{l^3+(T_++l^2)^2\}/N .                                     \tag{23}
\]
The probability of W>N/2 is at most 4 E[W²|R]/N², absorbed. Upper ratio ≤1+θ_N from (19). This is a uniform finite **relative** comparison for arbitrarily small positive rectangle mass, not a division of a total-variation bound by that mass. It is important later for relative small joint probabilities.

## 4. Positive polynomial brackets for every coordinate interval

Use the self-contained radial CDF theorem's explicit Fejer-cube convolution and shifted-square positive correction and polynomial tail extension (its §§3–4), with its approximation degree K replaced here by J=floor(D/3)≥4 and D large. For a one-variable lower threshold t with 0≤t≤b_D=A J, its construction produces real polynomials Q_t^+,Q_t^- of degree ≤3(J−1)≤D such that on all x≥0,
\[
 Q_t^-\le1_{x\le t}\le Q_t^+,qquad Q_t^+\ge0,quad Q_t^+-Q_t^-\ge0,
 \quad \mathbb E_E(Q_t^+-Q_t^-)\le C(e^{-t}\sqrt{t/D}+D^{-1}).            \tag{24}
\]
This is purely a deterministic polynomial approximation against Exp, with global positive polynomial tail ensuring the pointwise bracket beyond b_D. The same proof holds for the **open** lower event x<t: its convolution is unchanged (endpoints measure zero in angle), and pointwise discrepancy bound at an endpoint is explicitly the δ=0 kernel tail bound, regardless of whether its indicator value is zero or one. At t=0 singleton/empty event handled by that same bound; whole-circle edge t=b_D likewise. This preserves applicability to a finite actually possibly atomic law. For t>b_D take simply Q_t^+=1, Q_t^-=1-(x/t)^D; this brackets closed or open lower events globally and has nonnegative gap with Exp mean D!/t^D≤(D/t)^D. This proves the claimed finite Δ_D bound (4) for all thresholds, and uniformly Δ_D(t)≤C D^-1/2.

Upper orthant x>t (or x≥t) is the complement of the corresponding closed (or open) lower threshold. Bracket by 1−Q_t^-, 1−Q_t^+, respectively; its upper polynomial is nonnegative, gap same. For an interval of [0,∞) with finite endpoints and chosen included/excluded convention, express its indicator as the appropriate difference of two lower indicators (e.g. x≤b minus x<a for [a,b]). Bracket by upper at b minus lower at a, and lower at b minus upper at a. The upper remains pointwise ≥indicator≥0 and the gap is the sum of its two nonnegative lower/upper threshold gaps. Degree ≤D, Exp gap ≤sum of two Δ_D values. If an endpoint is ineffective, omit its bracket (constant polynomials); empty interval or whole halfline may use exact constants. The singleton interval uses the difference between closed and open lower indicators at equal endpoint, which remains a valid bracket even if actual distribution has atoms. Let U_j≥I_j indicator≥L_j and G_j=U_j−L_j≥0 denote these polynomials for each interval, and put
\[
 u_j=\mathbb E_{\rm Exp}U_j,\quad g_j=\mathbb E_{\rm Exp}G_j\le\Delta_j,
 \quad p_j=\mathbb E_{\rm Exp} I_j,\quad 0\le u_j-p_j\le g_j .            \tag{25}
\]
Here I_j denotes indicator and Δ_j its promised upper bound; both U_j and G_j are nonnegative on the entire nonnegative domain, not only compact support.

## 5. Tensor product bracket controlled by positive separable expectations alone

Define the nonnegative product upper polynomial and nonnegative correction sum
\[
              U=\prod_j U_j,qquad
     H_1=\sum_j G_j\prod_{i\ne j}U_i\ge0 .                              \tag{26}
\]
Pointwise on the full l-dimensional nonnegative space,
\[
                      U-H_1\le 1_{\mathcal R}\le U .                      \tag{27}
\]
Indeed U dominates product indicators. Telescope the difference U−∏I_j into nonnegative factors (U_j−I_j) times products of earlier indicators and later U_i; replace (U_j−I_j) by G_j and the earlier indicators by U_i to obtain ≤H_1. This does not multiply signed lower brackets and makes no statement of relative expectation for signed polynomials. Every product in (26) has degree sum ≤lD≤K, so the actual-vs-Haar bound (14) applies to U and each positive product term in H_1. Writing p_R=∏p_j and
\[
              u=\prod_j u_j,\qquad \Gamma=\sum_j g_j\prod_{i\ne j}u_i,
                       \quad 0\le u-p_R\le\Gamma,                         \tag{28}
\]
where the final inequality telescopes similarly on deterministic numbers, the comparator E expectations of U,H_1 are u,Γ. Equation (14) gives |E_P U−E_H U|≤τ_N u and |E_P H_1−E_H H_1|≤τ_N Γ. The second follows by triangle inequality over the positive sum. By global Haar domination (20), E_H U≤(1+θ_N)u and E_H H_1≤(1+θ_N)Γ. Hence pointwise bracket and H event comparison give
\[
 \begin{split}
 P(R)&\le E_P U\le(1+\theta_N+\tau_N)u,\\
 P(R)&\ge E_P U-E_P H_1\ge H(R)-(1+\theta_N)\Gamma-\tau_N(u+\Gamma).
 \end{split}                                                              \tag{29}
\]
The Haar event lower bound uses E_H U≥H(R) pointwise, not an approximation of arbitrary signed polynomial. In particular by (20), |H(R)−p_R|≤θ_N. Since u≤p_R+Γ≤1+Γ, (29) yields absolute error bounded by C[(θ_N+τ_N)(1+Γ)+Γ]. Set S=ΣΔ_j. Then u_j≤1+Δ_j and
\[
                       \Gamma\le S e^S,\qquad S\le C l/\sqrt D .          \tag{30}
\]
Under l³/K→0, D≥K/(2l) eventually, hence S=O(l^{3/2}/√K)→0. Substituting θ_N=O(l³/N), τ_N from (2) proves (3), uniformly locations and intervals (halfline or bounded). No union-number growth beyond the explicit degree allocation and total gap costs. This gives genuine quantitative joint distribution under number-of-cells constraint, not just fixed finite-dimensional moment determinacy.

For positive p_R, write δ_j=Δ_j/p_j. Then u_j≤p_j(1+δ_j) and (28) implies Γ/p_R≤S_rel e^{S_rel}. Use (23) for H(R)/p_R and (29), divide by p_R: upper ≤(1+θ_N+τ_N)(1+Γ/p_R); lower ≥1−C[l³+(T_++l²)^2]/N−(1+θ_N)Γ/p_R−τ_N(1+2Γ/p_R). This proves (7) and (6). The argument avoids any division of the absolute total variation error by the tiny comparator probability. Specifically for lower orthant 0<t≤1, p=1−e^-t≥(1−e^-1)t, so from (24) Δ/p≤C[(Dt)^−1/2+(Dt)^−1]; for upper orthant t≤b_D, p=e^-t gives Δ/p≤C[√(t/D)+e^t/D], proving (8). For mixed lower/upper, use corresponding p_j and T_+ sum of upper thresholds only. No independence of the actual cells even after conditioning is assumed. The power and logarithmic examples follow from the strict gauge conditions and (2)–(3): for powers γ,u admissible K=N^{min(γ,u)+o(1)}, while for X=log²N and any power r, K=(const+o(1))log²N. All convergence is conditional on the actual same-matrix compatible law.

**Audit and finite-check boundary.** New proof uses exact Schur repeated positive actual-minus-Haar moments at degree≤r, standard sphere density derived directly here, and previously proved deterministic one-variable positive brackets. Suitable independent finite controls: exact factorial product coefficient norms and univariate factorization bounds, telescoping positive multivariate bracket on arbitrary endpoint labels, normalized complex sphere Gram density prefactor, upper ratio/conditional energy algebra and exponent choices. No external new Haar density formula is needed for this derivation; standard compact Haar invariance already internal. A narrow Lean gate may formalize the arithmetic coefficient product or scalar positive-product bracket, not the full matrix density, native dynamics or joint limit. No pinned spectral or BGS universality conclusion inferred.
