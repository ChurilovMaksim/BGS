# Unmeasured escape from adaptive bare spectral registers at Heisenberg time

**Status.** Original literal propagator, zero twist and fixed $\tau=10^{-80}$, on $N=41^n$. All chronological powers below are the *unmeasured* $U_N^m$. There are only input/output projectors; between these endpoints there is no instrument, dephasing, ensemble, time-dependent coupling or altered propagator. This whole-band result does not determine $|\operatorname{Tr}U_N^m|^2$ or its unrestricted canonical sum. The two endpoint sectors and the coherent cross terms in the trace square are different objects.

## Theorem and bare comparison

Let $P_s$ denote the full bare eigenphase projectors of $M_N$, with ranks $d_s$; no eigenbasis inside a tooth is chosen. Put
$$
 a_{ts}(m)=\|P_t U_N^m P_s\|_{\rm HS}^2,\qquad
 K_{N,k}(m)=N^{-1}\sum_{s,t}a_{ts}(m)^k\quad(k\ge2\text{ integer}).
$$
Both marginals of $a$ are $d$, so $a/N$ is the joint probability of the two bare register readings with maximally mixed input. These readings here describe matrix blocks of the actual unmeasured power. For each fixed $k\ge2$, $K_{N,k}$ is the Fourier transform of an exact positive finite **physical** spectral measure; this measure converges weakly to $c_k$ times uniform measure on the circle, where
$$
 c_k=\frac5{41}\frac{40}{41}\sum_{j\ge0}41^{-j}[8(j+1)]^k,\qquad c_2=42/5.
$$
At bare strength the corresponding measure is instead $c_{k,N}\delta_0$, with $c_{k,N}=N^{-1}\sum_s d_s^k\to c_k$. This is a fixed-strength distinction in the very same bare register, not a measured-channel gap that holds for both propagators.

For *any* lengths $L=L_N\to\infty$, fixed degree $r\ge1$ and fixed nonzero integer leading coefficient $b$, write $p(j)=b j^r+\sum_{h<r}b_h j^h$ with **arbitrary integer lower coefficients**, possibly $N$-dependent. Then uniformly over those coefficients,
$$
 L^{-1}\sum_{j=1}^L K_{N,k}(p(j))=o(1).                                      \tag{1}
$$
In particular interval starting dates can be arbitrary, including far beyond Heisenberg; no lower bound relating $L$ to $N$ is imposed. A nonzero leading coefficient growing with $N$, one prescribed date, and a single sparse calendar of $o(L)$ selected dates are not covered. For every fixed $C$, allow at each sampled date an arbitrary data-dependent set $E_j$ of at most $CN$ ordered bare-register cells, with no row or column constraint. Uniformly under the same polynomial clocks,
$$
 \frac1{LN}\sum_{j=1}^{L}\sum_{(t,s)\in E_j}\sqrt{d_t d_s}\,a_{ts}(p(j))=o(1).             \tag{2}
$$
Consequently optimal adaptive matching, or even the best $CN$ entries anywhere in the full matrix, captures vanishing transition probability on a density-one set in every such window. These are simultaneous maxima (not a separately selected exceptional set for each mask). By contrast at bare strength just the diagonal cells capture *all* probability, at every date. A non-effective diagonal selection allows $C=C_N\uparrow\infty$ sufficiently slowly for a prescribed sequence of windows/degrees; there is no specified growth rate.

For the actual canonical clock weights $w_m=w(m/N)$ and $z_s(m)=N^{-1}\operatorname{Tr}(P_sU_N^m)$ one has the additive **canonical-scale** bound
$$
 \sum_m w_m\sum_s|z_s(m)|^2=o(1),\qquad
 \sup_{\sup_m\|H_m\|\le1}\left|\sum_m w_m\,z(m)^*H_m z(m)\right|=o(1).             \tag{3}
$$
Here even complex data-dependent contractions may mix all bare labels, without any restriction to fixed, sparse, or positive matrices. The first bare expression, in precisely the same normalization, tends instead to $(8/3)(42/5)=112/5$. For any family $E_m$ as in (2), put $x_{ts}=N^{-1}\operatorname{Tr}(B_{st,m}P_t U_N^m P_s)$ with *arbitrary* block contractions $B_{st,m}:P_t\mathcal H\to P_s\mathcal H$; the same bounds (3) hold with $z$ replaced by these adaptive vectors on $E_m$. Coherence with the all-ones matrix of norm $\#\{s\}=5N/41$ is not bounded by (3). The positive bare comparison is not the bare *total* $157511996/7245215$ of TRACE899 and neither number is a claim for the full literal scalar.

## 1. Inputs, rank tails, and overlap refinement

The only model-specific inputs are the native fixed-word joint tracial convergence of $(M_N,U_N)$ to free Haar unitaries (TRACE993, `native_fixed_word_free_haar.md`) and the exact split bare arithmetic (TRACE1458; also TRACE1998, §1 of `native_bare_depth_resolved_cayley_factorial_canonical_window.md`). The latter is eight dilation cycles of each length $5\,41^{l-1}$, $1\le l\le n$, and one fixed point, up to unitary basis change and a common phase. In particular with $T=5\,41^{n-1}$ and $0\le s<T$ the ranks are
$$
 d_s=8(1+\min(v_{41}(s),n-1))+\mathbf1_{s=0},\qquad v_{41}(0)=\infty .
$$
For each $0\le j<n-1$ the number of $s$ with valuation $j$ is $T(1-41^{-1})41^{-j}$. At depth $n-1$ there are just five exceptional top teeth. This proves $c_{k,N}\to c_k$ and uniform integrability of the rank tails $N^{-1}\sum_{d_s>D}d_s^k$ for every fixed $k$; the five top teeth cost $O_k(n^k/41^n)$. More explicitly, enlarging the level wraps the previous teeth with increment eight on all $T$ sites. The previous rank sum is $N/41$ (at level zero the bare space is one dimensional); the new sum of squares is therefore the old sum plus $64T+16N/41=336N/41$. At every level $\sum d_s^2=(42N-37)/5$.

Fix $h\in\mathbb Z\setminus\{0\}$ and set $R_s=U_N^h P_s U_N^{-h}$. Then $a_{ts}(h)=\operatorname{Tr}(P_t R_s)$. The essential refinement functional is
$$
 F(\mathcal P,\mathcal R)=N^{-1}\sum_{t,s}\operatorname{Tr}(P_t R_s P_t R_s)\ \ge0 .
$$
It *decreases* under refinement of either register: for fixed $P_t$, the terms are the squared HS norms of $P_tR_sP_t\ge0$, whose mutual HS products have nonnegative trace. One uses cyclicity to reverse the roles of the registers before refining the other. In particular this argument does **not** square a normalized first-moment joint law; that would be insufficient.

Group the bare points into $J$ fixed equal arcs of the unit circle, grouping the $R_s$ by the same bare arcs. For fixed $h\ne0$, the limiting generators $v$ and $u^h v u^{-h}$ are free Haar: every centered alternating Laurent monomial reduces to a nonidentity free-group word. Arc functions may be used in place of Laurent polynomials by bounded approximation in normalized $L^2$: approximate an indicator with its Fejér means (bounded by one), apply the fixed macroscopic Haar law at the finitely many endpoints to its squared continuous-except-at-the-boundary error, and use tracial Cauchy--Schwarz/telescoping. The order of limits is $N$, approximation degree, then $J$. No uniform short-word rate is assumed. For free projections $P,R$ of traces $p,q$, expanding about their means and using the centered alternating relation gives
$$
 \tau(PRPR)=p^2q+pq^2-p^2q^2.
$$
Hence the *coarse* sum tends to $2/J-1/J^2$. Refinement implies $F(\mathcal P,\mathcal R)\to0$ for the **entire fine** register. On cells with both ranks at most $D$, the elementary rank--trace inequality gives $a_{ts}^2\le D\operatorname{Tr}((P_tR_sP_t)^2)$. There $a_{ts}^k\le D^{k-2}a_{ts}^2$. On cells with a high endpoint use row and column sums and $a_{ts}\le\min(d_s,d_t)$: their total $k$th power is at most $2\sum_{d_s>D} d_s^k$. Sending $N\to\infty$ then $D\to\infty$ proves $K_{N,k}(h)\to0$ at **every fixed nonzero** integer $h$.

## 2. Positive spectral lift and moving polynomial clocks

On the actual tensor power set $S_k=\sum_s P_s^{\otimes k}$ (an orthogonal projector), $W=U_N^{\otimes k}$ and write $E_\alpha$ for its phase projectors with angles in turns. Exactly
$$
 K_{N,k}(m)=N^{-1}\operatorname{Tr}(S_k W^m S_k W^{-m})
  =\int e^{2\pi i m x}\,d\nu_{N,k}(x),\quad
 \nu_{N,k}=N^{-1}\sum_{\alpha,\beta}\|E_\alpha S_k E_\beta\|_{\rm HS}^2\delta_{\alpha-\beta} .
$$
All coefficients are nonnegative both in time and in this spectral representation. The zero coefficient is $c_{k,N}$. The fixed nonzero coefficient limits above and trigonometric polynomial density give $\nu_{N,k}\Rightarrow c_k\,dx$. Bare $W$ commutes with $S_k$, giving the asserted point mass. Weak convergence at this stage is for a **specific four- or higher-leg positive measure**, not for the local original eigenphase process.

For linear polynomial clocks, $|L^{-1}\sum_{j=1}^L e^{2\pi i p(j)x}|\le\min(1,1/[L|\sin\pi b x|])$, uniformly in the offset. To include every fixed degree, here is the required uniform Weyl argument. With $H$ a fixed integer and $e(y)=e^{2\pi i y}$, shifting a bounded sequence by $h=1,\ldots,H$, applying Cauchy--Schwarz and expanding gives
$$
 |L^{-1}\sum_{j=1}^{L}f_j|^2\le O(1/H+H/L)+\frac{2}{H}\sum_{h=1}^H |L^{-1}\sum_{j=1}^{L-h} f_{j+h}\bar f_j| .
$$
Apply this inequality $r-1$ times to $f_j=e(p(j)x)$, using Cauchy--Schwarz for the finite averages between squarings. The resulting bound for the $2^{r-1}$ power of the original modulus is $O_r(1/H+H/L)$ plus $O_r(1)$ times a finite average of linear-sum moduli. The nonconstant slopes in those sums are $r!b\,h_1\cdots h_{r-1}x$, $1\le h_i\le H$; all dependence on the lower coefficients is in a unit scalar at this final step. Endpoint shortening costs $O_r(H/L)$. Off any fixed neighborhoods of the finite set where one of these slopes is integral, these linear moduli are $O_{H,r,b,\mathrm{neighborhoods}}(L^{-1})$. Choose the neighborhoods as finite unions of arcs with arbitrarily small Lebesgue measure. Their $\nu_{N,k}$ mass converges to $c_k$ times that measure. Integrating the modulus against $\nu_{N,k}$, first take $N\to\infty$ along the given $L_N\to\infty$, shrink the neighborhoods for fixed $H$, then let $H\to\infty$. This proves (1), including translated intervals and unrestricted integer lower coefficients. One may also keep any subset of the dates of fixed positive relative density, since the *time coefficients* are nonnegative.

## 3. Adaptive cells, positive mass, and the canonical additive bound

For $|E|\le CN$, Cauchy--Schwarz gives $N^{-1}\sum_E a_{ts}(m)\le\sqrt{C K_{N,2}(m)}$. To insert the rank weight, truncate both endpoint ranks at $D$, pay a factor $D$ there, and charge every other cell to its larger endpoint. For example, cells charged to a row of rank $d_t>D$ contribute at most $d_t \sum_s a_{ts}=d_t^2$; columns are identical. Thus the remainder divided by $N$ is at most $2N^{-1}\sum_{d_s>D}d_s^2$, even with no degree bound. Average, apply Cauchy--Schwarz and (1), and remove the truncation. This proves (2). For arbitrary Hilbert-block contractions in the statement, Schatten Cauchy--Schwarz bounds the squared block trace by $\min(d_s,d_t)a_{ts}(m)\le\sqrt{d_sd_t}\,a_{ts}(m)$. In the true Heisenberg band $L\asymp N$ and weights $w$ are bounded. Equation (2) therefore gives the *absolute* $o(1)$ sum of squared normalized block traces. $|x^*H_m x|\le\|x\|_2^2$ finishes (3), with no positivity assumption on $H_m$. At bare strength $|z_s(m)|=d_s/N$, and $N^{-1}\sum_m w(m/N)\to\int w=8/3$. This proves the claimed finite-strength contrast.

One further consequence is informational: on a density-one set of the stated dates, the average conditional Shannon entropy of the output register given its input tends to infinity (no rate). For column $s$ put $p_{t|s}=a_{ts}/d_s$, and draw the input with probability $d_s/N$. Jensen twice, first on the probability column and then on the input distribution, gives
$$
 \sum_s(d_s/N)H(p_{\cdot|s})\ge -\log\big( N^{-1}\sum_{st}a_{ts}^2/d_s\big)\ge-\log K_{N,2}(m).
$$
The mean of $K_{N,2}$ vanishes on the windows; Markov gives the density-one assertion at every finite entropy threshold. Bare conditional entropy is exactly zero.

## 4. Sharpness of the qualitative information and exact scope

Even keeping the actual eigenvectors and the exact reference $M_N$, fixed-word and register escape cannot preclude sharp revivals. Round every physical eigenangle in its own eigenbasis to a nearest $T$th root ($T=5N/41$), producing a comparison $\widetilde U_N$ with $\|\widetilde U_N-U_N\|\le\pi/T$. Every fixed-word native limit persists by telescoping in operator norm. Thus this same theorem applies verbatim to $\widetilde U_N$ relative to exactly the same bare $P_s$. Yet $(\widetilde U_N)^{qT}=I$ and the four canonical revivals $q=11,12,13,14$ alone give $V(\widetilde U_N)\ge35648/1681>21$ (TRACE899). Eigenvectors may be kept but multiplicities need not be. This uses the known Planck rounding obstruction, here to check that the new *unmeasured* whole-band distinction still cannot settle $V_N$.

Nor can a prescribed superlinear number of adaptive transport cells be excluded from fixed-word freeness alone. Given any diverging $b_N$, choose a tower divisor $d=41^{l_N}\le b_N$ with $d\to\infty$ and $d\mid N$ (for finitely many initial levels ignore this asymptotic construction). Sort a bare eigenbasis by phase representatives in $[0,1)$ at dimension $N$. Partition it into $q=N/d$ interleaved classes, each containing sorted indices $i+jq$, $0\le i<q$, $0\le j<d$. The bare empirical eigenangle measures tend to Haar on the circle, also on the cut interval since the seam has zero limit mass. Their distribution functions therefore converge uniformly to the uniform CDF (a finite fine partition and monotonicity prove uniformity), so their sorted phases satisfy $\sup_i|\theta_{N,i}-i/N|\to0$, in turns. The same holds at dimension $d$. In each interleaved block the diagonal restriction of the *actual* bare $M_N$ thus differs in op norm by $o(1)$ from the sorted diagonal $M_d$, uniformly over blocks, since $|i/N|\le1/d$. In that same basis take a new physical comparator equal to a direct sum of $q$ copies of the smaller genuine $U_d$ expressed in the corresponding sorted eigenbasis of $M_d$. Its fixed joint moments with $M_N$ differ by $o(1)$ from the genuine smaller dimensional pair; all free Haar word limits hold. But every power is exactly block diagonal on those $q$ groups. Each group links at most $d^2$ ordered **bare tooth** pairs, even if a repeated bare eigenvalue occurs in several groups. The union of at most $Nd\le Nb_N$ actual cells holds its full transition mass at *every* date. Hence a prescribed superlinear adaptive budget cannot follow from these inputs alone. This is a sharpness example for the general reasoning, not for the unknown quantitative rate of the literal matrices.

**Attribution and boundary.** TRACE748 previously gave a fixed-matching block transport estimate on the seven-power tower and a distinct marked primitive comparison. This result uses a different two-copy fine-register refinement, pays the full rank tails and allows arbitrary clock-adaptive $O(N)$ cells, polynomial sampling and every fixed tensor collision order on the literal 41 tower. TRACE1463 gives a polynomial estimate for a different object, the fixed small-time kick tensor projected on bare-adjoint charges. TRACE2336's lossless measured gap also holds for the bare map; it is not used here. All propagations in (1)--(3) are actual unmeasured powers. The endpoint decomposition is not an estimate of all cross-channel interference: a growing-norm coherent all-label sum, including exceptional revival dates, still remains. Neither $J_2\to-4/3$ nor weak Sine$_2$ is proved. No absolute literature priority is asserted.
