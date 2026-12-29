# Actual closed Weyl gauge bridges of translated literal kicks: conditioned radial Gaussian and small-translation exclusion

**Registry:** BGS-TRACE-1967. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an exact physical re-expression of the independently reviewed affine-conditioned marked design (TRACE1939) into a bridge of genuinely translated literal kicks. There are no independent physical phase inserts left in the translated-kick chronology; the translations are instead a finite arithmetic Markov bridge with explicit constraints. It proves radial Gaussian trace moments for this auxiliary structured bridge, including conditioning on sparse precise gauge anchors. It does not evaluate the zero-gauge deterministic native word. Strong exact anti-concentration estimates distinguish that word and all small-translation tubes from the proved bridge law.

## 1. Exact gauge identity at literal coupling

Keep odd N, actual zero-characteristic $U_N=K_N M_N$, $ K_N=e^{iN\tau A_N}$, $\tau=10^{-80}$, and the actual finite modular Weyl system $ W_u$, $ u\in G=(\mathbb Z/N)^2$. Write its multiplication law in the consistent modular-half phase convention as
\[
        W_uW_v=e_N(\omega(u,v)/2)W_{u+v},\qquad
        M_N W_u M_N^*=W_{Cu} .                                    \tag{1}
\]
Here C is the ordinary Weyl-label symplectic automorphism of the native bare cat (the customary transpose/inverse changes only the labeling), and $1/2$ is the modular inverse of two. Use the actual primitive one-axis modulation $Z=W_{v_0}$ of TRACE1939; then $Z^b=W_{b v_0}$. The pair of columns $ v_0,Cv_0$ is a basis of G: in the native coordinate conventions its determinant has absolute value 2 or 4, both units for odd N. This fact, rather than a prime field assumption, is all the controllability needed below. Exact phases in (1) can equivalently be obtained by rephasing ordinary-half Weyls to the raw modular convention; scalar phases are kept separate from trace intensities throughout.

For time d, start with the actual marked product $Y_b=(Z^{b_{d-1}}U_N)\cdots(Z^{b_0}U_N)$, and define **exact arithmetic gauge positions**
\[
        a_0=0,\qquad a_{t+1}=C a_t+b_t v_0\pmod N\quad(0\le t<d).
\]
The closure condition $a_d=0$ is two modular linear equations. For arbitrary gauge path, direct use of (1) gives at each date
\[
 \begin{split}
       W_{a_{t+1}}^*(Z^{b_t}K_N M_N)W_{a_t}
       &=\xi_t W_{-C a_t}K_N W_{C a_t} M_N,\\
       \xi_t&=e_N(-\omega(Ca_t,b_t v_0)/2).
 \end{split}                                                       \tag{2}
\]
The scalar comes from multiplying $W_{-a_{t+1}}W_{b_t v_0}$; the right hand Weyl is the exact bare Egorov image of $ W_{a_t}$. Thus the remaining matrix is an actual translated kick $\widetilde K(a_t)=W_{-C a_t}K_N W_{C a_t}$ followed by the same bare $M_N$. Product telescoping of the Weyl gauges shows
\[
        W_{a_d}^*Y_b=\Gamma(b)\widetilde Y_a,\qquad
        \widetilde Y_a=(\widetilde K(a_{d-1})M_N)\cdots
                               (\widetilde K(a_0)M_N),\quad
        \Gamma(b)=\prod_t\xi_t.                                  \tag{3}
\]
On the closed bridge $a_d=0$, $ Y_b=\Gamma(b)\widetilde Y_a$exactly. In particular every radial trace moment agrees, at finite N,d, with the original marked product. The common unit-modulus factor $\Gamma$ is generally a quadratic phase in b (a_t is a linear function of earlier marks). We do not infer equality of unbalanced complex means after removing it. This gauge is native: it translates the **same fixed generator** in its genuine Weyl calculus at every date, not a surrogate choice of new kick coefficients. The deterministic gauge path identically zero is exactly $\widetilde Y_a=U_N^d$ and corresponds precisely to $b=0$.

## 2. Conditioned bridge design and sparse anchors

Before closure take b_t independent uniform in $\mathbb Z/N$. The map $ b\mapsto a_d$is surjective for d≥2, since its last two columns in the explicit sum $ a_d=\sum_{t=0}^{d-1} C^{d-1-t}v_0 b_t$are $ C v_0,v_0$, an invertible modular pair. More generally choose deterministic times
\[
       0=t_0<t_1<\cdots<t_k=d,\qquad t_j-t_{j-1}\ge2,
\]
and impose arbitrary anchors $a_{t_j}=A_j\in G$, requiring $ A_k=0$to close and setting $ A_0=0$. The linear map $ b\mapsto(a_{t_1},\ldots,a_{t_k})$is surjective onto $ G^k$: on each successive interval, with the earlier endpoint already chosen, its last two marks can attain any required displacement to the next endpoint by the same invertible pair. All choices of anchors are admissible, including repeated positions or all zero. Hence the conditional ensemble is uniform on a fibre of exactly $2k$ independent scalar modular equations and fibre cardinality $N^{d-2k}$. No division by a nonunit and no field rank argument is used.

Apply the actual TRACE1939 affine-conditioned marked design at these exact constraints, for any fixed radial moment order r≥1. Combining with (3), uniformly over all anchor values and schedules satisfying the spacing condition,
\[
 \boxed{\mathbb E\left[|\operatorname{Tr}\widetilde Y_a|^{2r}\mid a_{t_j}=A_j\ (1\le j\le k)\right]
    = r!+O_r\!\left(N^{2k+2r-1}e^{-c_r\lfloor(d-1)/2\rfloor/(\log N)^2}\right).}     \tag{4}
\]
Thus when $d/(\log N)^3\to\infty$ and $k=o(d/(\log N)^3)$, the actual bridge's squared trace intensity converges weakly to the standard exponential distribution of mean one (equivalently the modulus to the modulus of a centered standard circular complex Gaussian). In particular this holds on every fixed positive Heisenberg band d∼N, for closure alone or any such sparse anchored bridge, all uniform in the indicated deterministic choices. For clarity moments imply this radial conclusion without an assumption about the complex phase: tightness follows from the first moment, and for every fixed order r a higher moment bound gives uniform integrability of its power along any sequence of allowed experiments. Any weak subsequential radial intensity limit has moments r! and is uniquely exponential: the positive power-series integral of $ e^{s x}$at $0\le s<1$ sums to $1/(1-s)$, thus determines its Laplace/moment generating law near zero. No assumption of independence of marks after conditioning and no fixed-kick asymptotic law is used. Even the nonzero anchors are exact gauge positions of the original physical one-copy marked product.

## 3. Exact two-step mixing of the arithmetic gauge walk and tube probability

The unconditioned process a_t is a Markov chain on G with one-step transition from a to $Ca+bv_0$ for uniform b. In two steps the displacement from $C^2a$ is $C v_0 b_t+v_0 b_{t+1}$, the exact uniform element of G by invertibility. Therefore for **every** g≥2 its g-step transition kernel is the constant $ N^{-2}$ to each endpoint (the one-step kernel also preserves uniform measure because C is invertible). This is an exact statement about gauge *positions*, not about independence of translated physical matrices or their eigenvalues.

Condition on the above anchors. By Markov factorization the bridges inside the disjoint anchor intervals are independent, with fixed deterministic endpoints. At any list of sampled interior dates in one interval which are between its boundaries by at least two transitions and mutually spaced by at least two, their joint conditional distribution is exactly independent uniform on G: multiply the constant $N^{-2}$ g-step transition factors between successive sampled dates and endpoints, then divide by the endpoint probability $N^{-2}$. The same product law holds over all anchor intervals. In particular, if $\mathcal T$ is any such list and $B_t\subset G$ arbitrary deterministic sets, then
\[
       \boxed{\Pr(a_t\in B_t\ (t\in\mathcal T)\mid\text{anchors})
                         =\prod_{t\in\mathcal T}\frac{|B_t|}{N^2}.}            \tag{5}
\]

Let $R_N\to\infty$ with $R_N=o(N)$ (the bounds also hold for bounded nonnegative R_N), and $B_t$ be arbitrary translated centered modular squares of side cardinality at most $2\lfloor R_N\rfloor+1$ in each coordinate. Use $p_N=((2\lfloor R_N\rfloor+1)/N)^2=o(1)$ as an upper bound on the uniform square probability. At most $4k+2$ dates can be excluded by requiring the sampled interior dates to be at least two transitions away from both adjacent anchors, including the anchors themselves and neighbors; this coarse bound suffices. Color the remaining dates in each interval into its two parity classes, combining the same parity class across intervals. Each class meets the sample condition of (5). In particular one class has at least $(d-O(k))/2$ dates. Hence the probability that **every** gauge position lies in its specified square is at most
\[
                      p_N^{(d-O(k))/2}.                             \tag{6}
\]
Endpoint/anchor square incompatibility only decreases this probability further. More strongly, for any fixed $\eta>0$, the event that at least $\eta d$ gauge positions lie in their prescribed squares, among dates 0,…,d−1, must occupy at least $\eta d-O(k)$ of the eligible interiors, hence one of the two parity classes has at least $\lceil(\eta d-O(k))/2\rceil$ successes. For either independent sample, union over subsets of that many positions and apply (5); the at most $2^d$ choices and two classes give
\[
  \Pr(\#\{t:a_t\in B_t\}\ge\eta d\mid\text{anchors})
       \le 2^{d+1}p_N^{\max(0,\lceil(\eta d-O(k))/2\rceil)} .                 \tag{7}
\]
The O(k) can for example be replaced by $4k+2$ in both bounds. Whenever d∼N and k=o(d/log³N), any such event has probability at most $\exp[-c_\eta d\log(N/(2R_N+1))]$ for all sufficiently large N (reduce the constant; the logarithm diverges). These estimates are uniform over time-varying square centers, arbitrary anchors and schedules. By a fixed invertible C the same claim applies to small physical translation *regions of cardinality at most* $(2\lfloor R_N\rfloor+1)^2$, after preimage under C, so both a_t and the actual kick translation label C a_t are covered. In fact (5)–(7) use only set cardinality, not square geometry.

Thus the Gaussian radial bridge above remains genuinely different from its deterministically fixed origin even if sparse actual kicks are prescribed at zero translation. For anchor values all zero the completely zero gauge path has exact conditional mass $N^{-(d-2k)}$, since $ b=0$ is its unique word in the affine fibre. With nonzero anchors it is absent. Equations (6)–(7) give much stronger occupation/tube exclusion than excluding this one point. No assertion is made for conditional moments after imposing a small-tube event; it is nonlinear and its tiny probability is outside the available controlled affine experiment.

## 4. Native small translation comparison and its limitation

For the same literal finite Fourier generator, direct Weyl conjugation multiplies each fixed generator coefficient at Weyl label l by a character of $C a_t$. With centered modular lifts, $|1-e_N(\omega(l,Ca_t))|\le C_l |a_t|_{1,N}/N$ (using the appropriate unit-modulus phase convention). Fixed support and bounded coefficients give
\[
       \|W_{-C a_t} A_N W_{C a_t}-A_N\|
                  \le C |a_t|_{1,N}/N .
\]
Because both translated and original generators are Hermitian, exact unitary Duhamel gives $\|\widetilde K(a_t)-K_N\|\le C\tau |a_t|_{1,N}$. The real-clock product then obeys the elementary deterministic comparison
\[
 \|\widetilde Y_a-U_N^d\|
       \le \min(2,C\tau\sum_{t<d}|a_t|_{1,N}),\qquad
 |\operatorname{Tr}\widetilde Y_a-\operatorname{Tr}U_N^d|
       \le N\min(2,C\tau\sum_{t<d}|a_t|_{1,N}).                    \tag{8}
\]
This is an exact native phase-family comparison, not a proof of closeness at all marks: $\tau$ is held fixed and the sum in (8) need not be small for d∼N even if every nonzero position is bounded independently of N. The full bridge typically samples widely separated translations by (5)–(7). Neither the Gaussian radial ensemble nor generic comparison estimates transfer to the deterministic zero word without new signed cancellation. The quadratic scalar factor in (3) and arithmetic bridge correlations must also be retained if any unbalanced trace law is sought.

**Dependencies.** Exact bare modular Weyl covariance and phase conventions (the exact odd trace and algebraic rigidity proof, §§2 and 5, and TRACE483), literal finite Weyl generator, actual TRACE1939 affine-conditioned all-fixed-order design. The gauge telescope, surjectivity, finite bridge law and occupation bounds above are exact finite algebra/probability; the only mixing input for the radial trace law is the established native marked design. No assertion about deterministic unmarked BGS, arbitrary conditional tube statistics or a new weak-law transfer is made.
