# Sharp local scalar moment ladders and superquadratic packing of genuine winding holonomies

Use the literal kicked cat, fixed \(\tau=10^{-80},\ N=41^n\), \(L=(3,-4;-2,3)\), \(B=L^{-T}\), \(H=\log(3+2\sqrt2)=\log\lambda\), and normalized trace \(\operatorname{tr}_N=\operatorname{Tr}/N\). \(W_l(\theta)=S_l(\theta)^*U_l(\theta)\) is the actual stable/unstable winding loop on the Bloch fibre \(E_\theta\); it is not the ordinary finite Weyl of index l. Set \(u_m(l)=-(B^m-I)^{-1}l\bmod1\), \(X_m=\operatorname{Fix} B^m\). Use the genuine ordered physical return \(V_{\xi,m}\) in its common gauge. Constants may depend on the fixed map and on a fixed corridor \(0<a\le m/N\le b<\infty\), not on locations or matrix tests. A simultaneous non-sharp, tapered local-cocycle approach was obtained independently by the inverse lane (`f6ebb98c`); the proof here treats exactly the requested unweighted rectangle, including every face and corner.

**Sharp local theorem.** There are fixed \(\kappa,c_*,c,D>0\), and sufficiently large \(N\), with the following conclusions. Let \(R=\lfloor N^\kappa\rfloor\), and let \(Q\) be *any translated axis-parallel rectangle of integer labels*, with both side cardinalities at least \(2R+1\). Use uniform counting on Q, including duplicate images of labels where applicable; no interior trimming, padding, reweighting, or boundary error occurs in the adjacent moment estimate. Take either of these true scalar fields:

* \(y_l=\operatorname{tr}_N(AW_l(\theta))\), for **every** \(\theta\in\mathbb T^2\) and **every** terminal matrix \(A:E_\theta\to E_\theta\) with \(\|A\|_{\rm op}\le1\). The matrix may depend on the dimension, base and rectangle, not on the loop index being averaged.
* \(y_l=\operatorname{tr}_N(V_{\eta+B^t u_m(l),m})\), \(\eta\in X_m\) arbitrary including zero, \(t\in\mathbb Z\) arbitrary, every admitted even or odd clock. This is the actual scalar return at the shifted base, not an independent holonomy product.

Writing \(M_s(Q)=\mathbb E_Q|y_l|^{2s}\), uniformly for all real \(1\le s\le c_*\log\log N\),
\[
 M_{s+1}(Q)\le \exp[-c e^{-D s}\log N]\ M_s(Q).                                      \tag{1}
\]
When \(M_s(Q)>0\), the \(|y|^{2s}\)-tilted probability of \(\{|y|\ge\exp[-c e^{-D s}\log N]\}\) is at most \(\exp[-c e^{-D s}\log N]\), after taking c smaller if necessary. In particular there are fixed \(c_1,\sigma>0\) with the stronger unweighted tail
\[
 \mathbb P_Q\{|y_l|\ge N^{-\sigma}\}\le C N^{-c_1} M_1(Q).                             \tag{2}
\]
The assertions about moments or unweighted probabilities are also valid when the denominator vanishes. No lower bound on the HS norm or rank of A is required.

**Actual near-critical high moments beyond a one-design.** Set \(K=1+10^{-62}\). If both side cardinalities of Q are at least \(d N^K\) with *any fixed* \(d>0\), then \(M_1(Q)\le C_d N^{-2}\) for both fields at every stated base. In particular
\[
 \mathbb P_Q\{|Ny_l|\ge N^{1-\sigma}\}\le C_d N^{-2-c_1},\qquad
 \mathbb E_Q |Ny_l|^{2r}\le C_{d,r}N^{2r-2-\min(c_1,(2r-2)\sigma)}\quad(r>1\text{ fixed}).       \tag{3}
\]
These are unconditioned uniform terminal tests, not only the one actual clock matrix on a complete compatible grid. For the loop field, any list of at most \(N^{2+c_1/2}\) unitary targets on this fibre misses all but \(O_d(N^{-c_1/2})\) of the physical label distribution at projective overlap \(|\operatorname{tr}_N(Z^*W_l)|\ge N^{-\sigma}\). Greedy deletion produces **at least \(c_d N^{2+c_1}\) actual winding loops in Q** with all distinct pairwise normalized trace overlaps smaller than \(N^{-\sigma}\) in modulus. These are almost orthogonal, **not** linearly independent. In particular at the fixed near-critical scale the physical law does not behave like an arbitrary exact first-moment Weyl design, which has overlap 1 with any one of its \(N^2\) elements with probability \(N^{-2}\).

**True multi-pulse coordinate law.** At any compatible background \(\eta\), choose any finite number of independent uniform label coordinates in such rectangles, and arbitrary fixed integer dates \(t_j\), without a separation condition. For the *single physical return* at \(\xi=\eta+\sum_j B^{t_j}u_m(l_j)\), (1) and (2) hold conditionally in each fresh coordinate after fixing all the others, hence also for the joint measure (integrate the moment/tail comparison); one near-critical coordinate suffices for (3). No factorization into independent unitary pulses, product of the probability gains, or claim that the generated twists exhaust the compatible group is used. This does not evaluate the all-zero label or the literal canonical \(V_N\).

## 1. Uniform small-frequency emission at every lattice point

The structural law \(\nu=h_*\mathrm{area}\), \(hF=Lh\), is a full-support Gibbs probability, invariant under \(L\) but not Haar (TRACE1297). Take the same small fixed \(\kappa\) as in `8b385907` (4). We claim for every central label \(l\in\mathbb Z^2\) there is a function \(|f_l|\le1\) on the structural torus such that, for \(F_l(k)=\int e(k\cdot x) f_l(x)\,d\nu(x)\),
\[
 F_l(0)=y_l,\qquad |y_{l+k}-F_l(k)|\le\epsilon_N\quad (|k|_\infty\le4R),
 \qquad R^3\epsilon_N=o(1).                                                         \tag{4}
\]
Here \(e(x)=\exp(2\pi i x)\). For the first field use the exact same-leaf composition TRACE1253 §6 at *arbitrary* l,k. With \(b_l=P_s^B l\bmod1\) it gives
\[
 W_{l+k}(\theta)=S_l(\theta)^* W_k(\theta+b_l) U_l(\theta).
\]
The stable real legs are collinear, as are the two unstable legs separately, so there is no omitted Weyl scalar in either composition. By cyclicity the test on the new fibre is \(A_l=U_l(\theta) A S_l(\theta)^*\), still a contraction, and \(\operatorname{tr}_N A_l=y_l\). For the second field reroot the central periodic base by \(-t\); cyclic conjugacy preserves its complex trace. The base is now \(\beta=B^{-t}\eta+u_m(l)\), the neighbor is \(\beta+u_m(k)\), and TRACE1253 (6) compares its normalized scalar to \(\operatorname{tr}_N(V_{\beta,m}W_k(\beta))\) up to \(C(\tau R+R^2/N)\lambda^{-m/2}\). Thus the same assertion is needed for a contraction in a single fibre in both cases.

Apply TRACE1308 to these *small k*, uniformly at the new base. Its scalar quadratic phase differs from 1 by \(O(R^2/N)\); this step does not assign arbitrary fibre phases. Give each translated grid cell the bounded coherent diagonal \(\langle\psi_z,A_l\psi_z\rangle\) and push the resulting function to its \(h\)-image, exactly as in `8b385907` §1 (for the second field use \(A_l=V_{\beta,m}\)). The positive frame gives the exact normalized trace at zero. The cellwise phase replacement costs \(C R N^{-\zeta}\) for the actual Hölder exponent of h; normalized HS testing the all-base comparison costs \(C N^{-\gamma}\). Choosing \(0<\kappa<\min(1/10,\gamma/10,\zeta/10)\) gives (4) including the possible periodic error. This requires no approximation of \(W_l\) at the potentially extremely large central label. For any positive integer r, the r-fold product pushes \(\prod_i f_l(x_i)\,\nu^{\otimes r}\) under addition to \(f_{l,r}\mu_r\), \(\mu_r=\nu^{*r}\), \(|f_{l,r}|\le1\). Its kth Fourier coefficient is \(F_l(k)^r\), within \(r\epsilon_N\) of \(y_{l+k}^r\).

## 2. A one-sided polynomial Gibbs separator in every inward quadrant

We need a substitute for the symmetric Fejer cutoff of `6b7deb73`: at a corner, symmetric shifts leave Q. Fix \(k_*\ne0\) with \(z=\int e(k_*\cdot x)d\nu(x)\), \(0<|z|<1\) from the actual strict entropy deficit and full support as in that source. Put \(b_0=-\log |z|\) and \(a_r=|z|^r\). For **each of the four coordinate quadrants** choose signs \(\varepsilon,\delta=\pm1\) so that \(k_j=\varepsilon(L^T)^{\delta t_j} k_*\) is strictly inside that quadrant for all sufficiently large positive \(t_j\). Indeed \(L^T=(3,-2;-4,3)\) has one eigendirection of strictly positive slope and the other of strictly negative slope, both irrational. Each projection of a nonzero integer \(k_*\) is nonzero. Positive or negative iterates approach one or the other signed direction, and the remaining sign reverses it. A common fixed starting time works for the four choices. Both positive and negative integer iterates remain integral.

Choose \(T=\lfloor\log R/(6H)\rfloor\); take sample dates evenly separated by \(2u+1+g\) between the fixed starting time and T, with \(u=\lceil C_1(1+r)\rceil, g=\lceil C_2(1+r)\rceil\). Let J be their count; \(J\ge c\log R/(1+r)\) for \(r\le2c_*\log\log N\). Then \(|k_j|\le C R^{1/6}\) and
\[
 S(x)=J^{-1}\sum_j e(k_j\cdot x),\qquad m_r=z_\varepsilon^r,
 \quad z_+=z,\ z_-=\bar z,\qquad |m_r|=a_r.
\]
Its means are \(m_r\) for \(\mu_r\) by invariance of each independent structural coordinate, and 0 for Haar. The complex concentration estimates are
\[
 \mu_r\{|S-m_r|>a_r/32\}+\mathrm{Leb}\{|S|>a_r/32\}
             \le C e^{-q_r},\qquad q_r=c\,a_r^2\log R/(1+r).                         \tag{5}
\]
For clarity this uses the **relative** scalar block decoupling `6b7deb73` (4) for the geometric and maximal-entropy Gibbs laws on the fixed mixing coding, not a purported uniform gap in r copies. Approximate each single-frequency character of the sum by the representatives of the r length-\((2u+1)\) cylinders at the given date; the error of each sampled complex value is \(C r\lambda^{-u}<a_r/1000\), likewise for the single Haar coordinate. Order the sampled cylinders in increasing signed time (reverse their list for \(\delta=-1\)); stationarity and the same forward relative mixing estimate bound the joint assignment law by \(\exp(Cr\vartheta^g J)\) times independent block columns. Hoeffding on the two bounded real coordinates and a union bound give \(4\exp(-c'a_r^2J)\) at the fixed indicated complex deviation, absorbing the representation and mean errors. Choose \(C_2\) so \(Cr\vartheta^g<c'a_r^2/2\), as in that source. This yields (5) with fixed constants, for all four signs.

Set \(p=\lfloor q_r/[16\log(6/a_r)]\rfloor\). Shrinking \(c_*>0\) if needed makes p tend to infinity uniformly. Use the genuine **holomorphic polynomial**, containing no conjugated samples,
\[
 P_p(w)=\sum_{j=p}^{2p-1}{2p-1\choose j}w^j(1-w)^{2p-1-j},\qquad
             g(x)=P_p(S(x)/m_r).                                                      \tag{6}
\]
The binomial identity gives \(1-P_p(w)=P_p(1-w)\) for all complex w. For \(|w|\le1/32\), \(|P_p(w)|\le [4(33/32)^2/32]^p\le (1/6)^p\); apply the identity on the disk of radius 1/32 about 1. On the whole disk \(|w|\le 1/a_r\), the binomial bound \(|P_p(w)|\le (|w|+|1-w|)^{2p-1}\le(3/a_r)^{2p}\) controls the bad sets. Thus (5), Cauchy or direct integration, and the definition of p give
\[
 \int|1-g|d\mu_r\le C e^{-Q_r},\qquad \sum_k|c_k|^2=\int|g|^2 dx\le C e^{-Q_r},
 \quad g(x)=\sum_k c_k e(k\cdot x),\quad Q_r=c' e^{-2b_0r}\log R/(1+r)^2.            \tag{7}
\]
Indeed the squared global cost is at most \((3/a_r)^{4p}\le e^{q_r/4}\); take the fixed \(c'\) small. Every nonzero monomial in (6) uses only *positive sums* of at most \(2p-1\) of the actual frequencies \(k_j\); cancellation of coefficients cannot create others. They are all in the chosen closed quadrant and have magnitude at most \(C pR^{1/6}\le R\) for large N. Parseval and the number of grid frequencies give \(\sum|c_k|\le C R\). The function need not be real or positive: the two separate estimates in (7) are exactly those needed below.

## 3. Exact rectangle packing and the adjacent-order estimate

Let \(t_r=\eta_0e^{-D r}\log R\) with \(D=2b_0+8\) and small fixed \(\eta_0>0\). Decreasing \(c_*\) ensures \(t_r\gg(\log N)^{3/4}\) through the integer range. The sparse large spectrum estimate `8b385907` (10), in the logarithmic form `6b7deb73` (8), bounds
\[
 \log(1+\#\{k\in Q_{4R}:|\widehat\nu(k)|>e^{-2t_r}/8\})
                 \le C(t_r+1)[1+\log(\log R/(t_r+1))]=:B_r.                          \tag{8}
\]
Here \(Q_{4R}=[-4R,4R]^2\cap\mathbb Z^2\). For sufficiently small fixed \(\eta_0\) and large N,
\[
 4rt_r+B_r+10t_r+O(1)\le Q_r/2,\qquad rt_r\le (\log R)/4.                            \tag{9}
\]
Indeed after division by \(Q_r\) the nonconstant costs are bounded by a fixed multiple of \(\eta_0(1+|\log\eta_0|)(1+r)^3 e^{-(D-2b_0)r}\); all quantities on the right diverge in the specified range. Choose \(\eta_0\) small enough also for the frequency cutoff hypothesis in (8).

For **each** \(l\in Q\) choose its inward sign separately on each axis, toward the farther endpoint. That side has at least R available integer steps, even at a corner. Thus all \(l+k\) from the chosen version of (6) belong to the same Q. If \(l\in E_r=\{|y_l|\ge e^{-t_r}\}\), the exact value \(F_l(0)^r\) has size at least \(e^{-rt_r}\). Insert g in its \(f_{l,r}\mu_r\)-integral by (7), then use the absolutely bounded coefficient sum to replace its components by \(y_{l+k}^r\) from (4). Total error \(C(e^{-Q_r}+rR\epsilon_N)\le e^{-rt_r}/2\) by (9). Cauchy gives
\[
 \sum_{\substack{k\in Q_R\\ l+k\in Q}} |y_{l+k}|^{2r}\ge c e^{Q_r-2rt_r}
                      \qquad(l\in E_r).                                              \tag{10}
\]
This is where a symmetric Fejer cutoff followed by simply dropping its exterior coefficients would have been invalid.

In the reverse count fix any recipient \(l'\). All candidate senders have offsets \(k\in Q_R\) with \(|y_{l'+k}|\ge e^{-t_r}\). By (4) their \(f_{l',r}\)-Fourier magnitudes are \(\ge e^{-rt_r}/2\). Choose a maximal set of these offsets such that pair differences have \(|\widehat\mu_r(k-k')|\le e^{-2rt_r}/8\). The phase-aligned \(L^2(\mu_r)\) Gram bound gives for its size J', \(e^{-2rt_r}(J')^2/4\le J'+(J')^2 e^{-2rt_r}/8\), hence \(J'\le8 e^{2rt_r}\). Every other offset differs from a packed one by zero or a large difference. Since \(\widehat\mu_r=\widehat\nu^r\), its absolute threshold in \(\widehat\nu\) is at least \(e^{-2t_r}/8\). The total number of candidate senders at \(l'\) is at most \(C\exp(2rt_r+B_r)\). This counts the original label indices, irrespective of equality among some of their torus images.

Sum (10) over \(l\in E_r\) with the uniform rectangle probability and reverse the finite sum. Equations (8)–(9) give the strong comparison
\[
                       \mathbb P_Q(E_r)\le e^{-Q_r/2} M_r(Q).                         \tag{11}
\]
On its complement \(|y|^{2r+2}\le e^{-2t_r}|y|^{2r}\), and on the event \(|y|\le1\). This yields \(M_{r+1}(Q)\le e^{-t_r}M_r(Q)\) and the tilted tail estimate. For real s use \(r=\lceil s\rceil\) and the monotonicity of both \(M_{s+1}/M_s\) and the tilted probability of any *fixed* upper threshold with respect to s, by nonnegative covariance of increasing functions of \(|y|^2\) (when the moments are positive). As \(t_r\ge c e^{-Ds}\log N\), the ceiling only changes c. With r=1 choose \(0<\sigma<\eta_0 e^{-D}\kappa\), and use (11) for (2).

## 4. True all-base near-critical local second energy

We give the base-uniform control because the source `409f0374` stated its final loop design at zero only. The physical common-mark Fejer estimate in that source (6) is *uniform in the center* on the compatible group, at any fixed corridor clock M; with \(q=\lfloor\lambda^{M/2}/(100N^K)\rfloor\) it reads
\[
 D_M^{-1}\sum_{\xi\in X_M}\mathcal F_q(\xi-\eta)|\operatorname{Tr}(D_\xi V_{\xi,M})|^2
       =\operatorname{tr}_N D_0D_0^*+O(N^{-10^{-65}}\|D_0\|^2).                       \tag{12}
\]
The matrices \(D_\xi\) carry the same ordinary centered Weyl coefficients as \(D_0\). Formula (12) also follows for scalar marks from `e97f243a` (1). Its positive kernel satisfies \(\mathcal F_q(v)\ge c q^2\) for \(|v|_\infty\le1/(2q)\).

For the true scalar field at any m, reroot by \(j-t\), \(j=\lfloor m/2\rfloor\). The labels in the small square about any central label give displacements \(v_m(k)=B^j u_m(k)\) from a common compatible midpoint. With real lifts and \(c_m=\lambda^{-m/2}/(1-\lambda^{-m})\),
\[
 v_m(k)=c_m\,[\lambda^{m/2-j}P_s^B-\lambda^{j-m/2}P_u^B]k.                            \tag{13}
\]
The bracket and its inverse are uniformly bounded, also for odd m. For \(|k|_\infty\le d_0 N^K\) with fixed small \(d_0>0\) these real lifts lie in the stated kernel core, are distinct and have no torus coincidences (differences are small and (13) is invertible). By positivity, (12) with identity terminal and \(D_m/q^2\asymp N^{2K}\), the **sum** of the unnormalized squared traces on that square is \(O(N^{2K})\), uniform in the center.

For the loop field first take even \(M=2j\asymp N\) and some period-M base \(\beta\in X_M\). Set \(\eta=B^j\beta\), \(P=V_{\beta}^{(j)}\). Center the square of k at zero temporarily. The exact seam identity TRACE1255 (7), with the arbitrary periodic background and same two fractional comparisons of TRACE1253 §2, is
\[
 T_{v_M(k)}^* V_{\eta+v_M(k),M}T_{v_M(k)}
      =P W_{k,M}(\beta)V_{\beta,M} P^*,\quad
 \|W_{k,M}(\beta)-W_k(\beta)\|\le C(\tau |k|+|k|^2/N)\lambda^{-M/2}.                 \tag{14}
\]
Here \(T_v:E_\eta\to E_{\eta+v}\) is the actual fractional transport. Namely the two positive/negative half comparisons at \(\beta\) use the identical middle translation \(T_{B^ju_M}=T_{v_M}\) by TRACE1253 (4); conjugation of the exact shifted cyclic return by the shifted first half yields (14) as in TRACE1255. This reasoning does not replace a general background by zero. Choose the coefficient field in (12) by specifying \(D_\eta=P V_{\beta,M}^* A P^*\); it is a contraction. Transporting its coefficients back to \(E_0\) changes their phases by the fractional Dirichlet multipliers in `409f0374` (4)–(5). Thus \(\|D_0\|\le C\log^2(2N)\), \(\operatorname{tr}_N D_0D_0^*\le1\), so the entire left side of (12) is bounded by an absolute constant. In the small chart, \(T_v^* D_{\eta+v}T_v-D_\eta\) has normalized HS norm \(O(|v|)\), since centered coefficient phases differ by at most \(C|v|\) and their squared sum is at most one. Testing (14) now gives
\[
 |\operatorname{Tr}(D_{\eta+v} V_{\eta+v,M})-\operatorname{Tr}(A W_k(\beta))|
    \le C N[|v|+(\tau |k|+|k|^2/N)\lambda^{-M/2}].                                  \tag{15}
\]
On our polynomial square this is exponentially small. The operator order follows from \(\operatorname{Tr}(V_{\beta,M}^* A W_{k,M}V_{\beta,M})=\operatorname{Tr}(A W_{k,M})\). Equations (12)–(15) give the same unnormalized squared-trace sum \(O(N^{2K})\).

For a general base \(\theta\), (13) at even M gives a compatible \(\beta\) with \(\theta=\beta+v\), \(|v|\le C\lambda^{-M/2}\), by rounding the inverse linear map on a real lift. The following explicit continuity check avoids any uncontrolled dimension-dependent chart modulus. In the finite positive J-step stable comparison, conjugate both departing products at displacement v by \(T_{B^i v}\) at each date. The exact one-step comparison TRACE1253 (2)–(3) and unitary telescoping cost \(C\tau \lambda^J|v|\) per product after summation; the middle transport's commutation costs a scalar of size at most \(C|k||v|/N\) from the identity \(\omega(B^J P_s^B k,B^J v)=\omega(P_s^B k,v)\). The negative J-step unstable comparison has the same two bounds using the lift \(-P_u^B k\). Removing the two finite holonomy tails costs \(C\tau |k|\lambda^{-J}\). Consequently comparison of the loops in the common source chart costs, in operator norm,
\[
 \|T_v^*W_k(\theta)T_v-W_k(\beta)\|
  \le C[\tau\lambda^J|v|+|k||v|/N+\tau |k|\lambda^{-J}].                              \tag{16}
\]
Intermediate target transports cancel in \(S^*U\); scalar factors caused by collinear-path commutation are already covered by the middle bound. Take \(J=\lfloor M/8\rfloor\); the error is exponential on the small square. Apply the periodic-base bound to the transported terminal contraction. A square about an arbitrary label is handled **exactly** by the composition in §1 with its shifted base and unitarily transported test. Cover any of the stated near-critical rectangles by \(O_d(|Q|/N^{2K})\) such small squares (allow padding only for this positive upper bound); hence \(M_1(Q)\le C_d N^{-2}\). This padding is not used in (1), (2) or (11).

Finally combine (2) with the last upper bound and split the unnormalized \(2r\)th moment into \(|y|<N^{-\sigma}\) and its complement to obtain (3). The covering and greedy claims follow by applying its first inequality to each fixed target: at each greedy selection remove the at most \(C_dN^{-2-c_1}|Q|\) labels at or above the indicated overlap from the selected unitary. A physical scalar sum over independent winding coordinates satisfies the stated conditional assertions simply by fixing the other coordinates, which leaves an actual compatible background. No independence of the *matrices* is involved, and no multiplying of conditional probabilities from distinct coordinates is legitimate for the same event. No estimate here decides the single prescribed scalar among these polynomially many labels, asserts a unitary tensor 2-design, a Haar moment, or evaluates the literal BGS/Sine2 limit.
