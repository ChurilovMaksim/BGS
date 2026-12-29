# The true Heisenberg-stride spectrum in almost every generator row: almost logarithmic histograms and exact orthogonal orbit codes

**Scope.** The one-body propagator is the actual zero-twist $U=e^{iN\tau A_N}M_N$, $N=41^n$, $\tau=10^{-80}$, with no phase, ensemble, or boundary-condition change. At **individual high powers** $U^d$, for all but a vanishing fraction of clocks in any Heisenberg band, almost all exact generator states see the Haar angular histogram at almost logarithmic resolution. There is also an exactly wandering orbit of growing length at stride $d$ close to each of those generator states. These are deterministic density statements; they do not choose an ensemble for $U$, assume Haar eigenvectors, or assert information at every exceptional clock. Haar here is **uniform circle measure**, not the unitary sine point process.

The prior truthful short-power estimate is TRACE-1380 (quantitative energy-diagonal arc escape); the full initial-prefix positive Abel equivalence is the corrected TRACE-1970, ERR-143. TRACE-1987 uses fixed-order row moments at consecutive short times for phase stability. The Grothendieck checkpoint stage11 time-frequency and wandering proofs give charge-local codes at short consecutive times, including band selection. Here the original input is a true generator eigenstate, the *stride itself* can be of Heisenberg size or arbitrarily later, its growing integer multiples are controlled simultaneously, and the bandwidth is obtained by an arithmetic repeated-visit estimate, not by Egorov at these powers. No earlier short-time result is claimed as new. Compare also TRACE-2035 (full-spectrum reconstruction from multichannel cross-returns, not individual return histograms).

## 1. Precise deterministic statement

Fix any orthonormal eigenbasis $(e_i)_{i=1}^N$ of the actual generator. Define $\phi_i(h)=\langle e_i,U^he_i\rangle$ and let $\sigma_{i,d}$ be the positive spectral probability of the **actual power** $U^d$ in $e_i$, so its $k$th return moment is $\phi_i(kd)$. Angular lengths are in turns, on $\mathbb R/\mathbb Z$. Let $L=\lfloor a\log N\rfloor$ with $a>0$ the short-time constant of TRACE-1380, decreased if necessary. Let $D$ be **any interval of $B\ge L$ consecutive integers**, with no bound on its translate; in particular this holds on $[a_0N,b_0N]\cap\mathbb Z$ for any fixed $0<a_0<b_0$. An average below over $(d,i)$ is exactly $(BN)^{-1}\sum_{d\in D}\sum_i$, and its error bounds are uniform over $D$ and the generator eigenbasis. Set, for all sufficiently large $N$,
$$
 q=\lfloor\sqrt{\log\log L}\rfloor,\qquad
 m=\lfloor L^{1-4/q}\rfloor,\qquad s=\lfloor L^{1-5/q}\rfloor,
 \qquad j=\lfloor L^{1/2-4/q}\rfloor .
$$
Finite initial dimensions need no such choices. Thus $s,m=L^{1-o(1)}$, $j=L^{1/2-o(1)}$. Constants in the exponents 4,5 are inessential; we give explicit schedules, not only subsequence extraction.

1. For **arbitrary prescribed integer offsets** $b_1,\ldots,b_m$, even depending on $N,D$, but not on the variable $d$,
$$
 \mathop{\rm avg}_{d,i}\sum_{k=1}^m |\phi_i(b_k+kd)|^2=o(1).
 \tag{1}
$$
In particular for $b_k=0$ the Fejér-smoothed density $f_{i,d}=F_{m+1}*\sigma_{i,d}$ satisfies $\mathop{\rm avg}\|f_{i,d}-1\|_{L^2}^2=o(1)$. For the **unsmoothed** probabilities $p_b=\sigma_{i,d}([t+b/s,t+(b+1)/s))$, $0\le b<s$,
$$
 \mathop{\rm avg}_{d,i}\sup_t\frac1s\sum_{b=0}^{s-1}(sp_b-1)^2=o(1).
 \tag{2}
$$
Consequently the discrete entropy deficit $\log s-H(p)$ vanishes in the same averaged, uniform-in-translate sense, as does total variation from the uniform $s$-point law. The tracial spectral probability $N^{-1}\operatorname{Tr}\mathbf1_{(\cdot)}(U^d)$ obeys (2) averaged over $d$ alone by convexity. These are almost-every-clock, almost-every-row conclusions: Markov twice gives one set of $1-o(1)$ relative clock density in **each** allowed interval, on each of which $1-o(1)$ of rows satisfy the conclusions with error $o(1)$. This does not claim uniformity over every clock or row, or entropy of the unpowered spectrum at Planck resolution.

2. At the same $m$, the genuine time register $W_{i,d}:u_t\mapsto U^{td}e_i$ on standard unit columns $0\le t\le m$ has
$$
 \frac{\|W_{i,d}^*W_{i,d}-I\|_{\rm HS}^2}{m+1}
 \ \le\ \max_t\|(W_{i,d}^*W_{i,d}-I)u_t\|^2
 \ \le\ 2\sum_{h=1}^m|\phi_i(hd)|^2.
 \tag{3}
$$
The RHS is $o(1)$ on the density-one set. Thus the entire register's empirical Gram spectrum concentrates at one, and there is a *single* isometry into the physical space whose every individual time column differs from the corresponding actual column by $o(1)$ in norm, uniformly in $t$. This column estimate is not claimed in operator norm for all superpositions at height $m$. For each prescribed family of chronologies $td+c_t$ with arbitrary integer $c_t$, the **normalized HS** assertion in averaged form also holds: for each fixed column sum (1) on its two sides with offsets $c_u-c_t$ and difference slopes $1,\ldots,m$; then average columns. No maximum-over-columns claim is needed for this offset variant. The density-one set may depend on the prescribed offset family; no simultaneous exceptional set over all offset profiles is asserted.

3. At the shorter height $j$ there is, for each good $(d,i)$, a single unit vector $w_{i,d}$ with $\|w_{i,d}-e_i\|=o(1)$ such that $w_{i,d},U^d w_{i,d},\ldots,U^{jd}w_{i,d}$ are **exactly orthonormal**. The change is positive scalar spectral reweighting on the same cyclic space of $U^d$, and the physical operator is unchanged. For the original generator state the Gram tends to identity even in **operator norm** at height $j$. For any input superposition of the $j+1$ clock labels the two synthesis maps are $o(1)$ apart in operator norm, not merely columnwise. Each generator state is corrected separately; different rows' corrected codes need not be mutually orthogonal.

## 2. A translated multiplicative sampling lemma

Here is the arithmetic statement which prevents a spurious loss of a full factor $m$ in sampling the multiples. Let $0\le a_h\le1$, $a_0=1$, be even and be the Fourier coefficients of a positive probability on the circle. Suppose $\sum_{h=1}^{L}a_h\le C_0$, $L\ge2$. For any integer $r\ge2$, $B\ge L$, any interval $D$ of length $B$, and any prescribed offsets $b_k$, one has
$$
 \frac1B\sum_{d\in D}\sum_{k=1}^M a_{b_k+kd}
 \le C(C_0+1)\,M\left[B^{-1}+L^{-1+1/r}
                 (1+\log(2M))^{e C_r/r}\right],
 \quad C_r=\sum_{v\ge1}((v+1)^r-v^r)2^{1-v}.
 \tag{4}
$$
The front constant is absolute and independent of $r,M,D$. For the native application use $a_h=N^{-1}\sum_i|\phi_i(h)|^2$; it is the average of Fourier coefficients of the positive autocorrelations $\sigma_{i,1}*\check\sigma_{i,1}$, and TRACE-1380 gives the required bounded sum by its $C(e^{-ch}+N^{-\eta})$ bound and $L=O(\log N)$. This use is exactly of the coherent $U^h$, not the power of a one-step stochastic transition.

First, the translated Fejér argument gives $\sum_{n=1}^{X} a_n\le C(C_0+1) X/L$ for integers $X\ge L$. Indeed every length-$L$ block fits in a translated triangle of width $2(L+1)$ with weights $\ge1/2$ at integer distance at most $(L+1)/2$ from its midpoint (choose the nearest integer). Its weighted sum has modulus at most the unshifted Fejér integral since the kernel is positive. More explicitly use $F_{L+1}$, coefficients $(1-|v|/(L+1))_+$; the central weighted sum is at most $1+2C_0$. Cover $1,\ldots,X$ by at most $\lceil X/L\rceil$ such blocks, enlarging the last block.

The same translation trick **before** arithmetic counting removes every large starting time and every offset. Using $F_{2B}(k\theta)$ with translating phase $e^{i(b_k+kc)\theta}$, $c$ the nearest integer to the midpoint of $D$, positivity and $a_h\ge0$ give
$$
 \sum_{d\in D}a_{b_k+kd}\le
 2\left(1+2\sum_{t=1}^{2B}a_{kt}\right).
$$
All phases are ordinary integer powers; this estimate does not require the translated coefficients themselves to form a positive measure. Now $n=kt\le X=2BM$ and its multiplicity is at most $d_M(n)=\#\{k\le M:k\mid n\}$. Discard extra restrictions only after restoring the nonnegative central weights. Hölder, with exponents $r/(r-1),r$, and $a_n^{r/(r-1)}\le a_n$ give
$$
 \sum_{n\le X}a_n d_M(n)\le
 \big(C(C_0+1)X/L\big)^{1-1/r}
             \left(\sum_{n\le X}d_M(n)^r\right)^{1/r}.
$$
Expanding the divisor moment and counting multiples of each least common multiple proves
$$
 \frac1X\sum_{n\le X}d_M(n)^r\le
 \sum_{k_1,\ldots,k_r\le M}\frac1{\operatorname{lcm}(k_1,\ldots,k_r)}
 \le \prod_{p\le M}\left[1+\sum_{v\ge1}
          ((v+1)^r-v^r)p^{-v}\right]
 \le (1+\log(2M))^{e C_r}.
$$
The inner multiplicity counts nonnegative exponent tuples with maximum $v$; dropping the upper bounds on prime powers enlarges the positive sum. For the last bound $p^{-v}\le p^{-1}2^{1-v}$. With $z=1+1/\log(2M)$, $p^{-1}\le e p^{-z}$ for $p\le M$, and the elementary Euler product and integral comparison give $\sum_{p\le M}1/p\le e\log\zeta(z)\le e\log(1+\log(2M))$. Substitution proves (4).

Finally $C_r\le(Cr)^r$ with an absolute $C$: bound $(v+1)^r$ by $[2r/(e\log2)]^r2^{(v+1)/2}$ using the maximum of $x^r2^{-x/2}$, then sum a geometric series. At $r=q=\lfloor\sqrt{\log\log L}\rfloor$, for $1\le M\le L$ the extra factor satisfies
$$
 \log\big[(1+\log(2M))^{e C_q/q}\big]=o(\log L/q).
$$
In fact $\log C_q=O(q\log(q+1))=o(\log\log L)$, and $(\log L)^{o(1)}\log\log L=o(\log L/q)$. Thus the right side of (4) is at most $C'M L^{-1+1/q+o(1/q)}$. Take $M=m$ to prove (1), with $O(L^{-3/q+o(1/q)})$ in place of $o(1)$. Taking $M=2j$ and Cauchy over rows, clocks, and harmonics gives
$$
 \mathop{\rm avg}_{d,i} \sum_{k=1}^{2j}|\phi_i(kd)|
 \le \sqrt{2j\,\mathop{\rm avg}_{d,i}\sum_{k=1}^{2j}|\phi_i(kd)|^2}
 \le Cj L^{-1/2+1/(2q)+o(1/q)}=o(1).                         \tag{5}
$$
Fejér positivity is essential for uniform late intervals. Bounding a separate dilated progression by $k$ times an all-clock mean loses the near-logarithmic height of (1). No equidistribution of divisors, or independence of the quantum coefficients, was assumed.

## 3. Unsmoothing, genuine clock registers, and exact moment reweighting

Parseval for the mean-one nonnegative kernel $F_{m+1}$ gives $\|f_{i,d}-1\|_2^2\le2\sum_{k\le m}|\phi_i(kd)|^2$. To pass to the **true hard bins** without claiming hidden high-harmonic control, independently convolve an angle from $\sigma_{i,d}$ with a shift from $F_{m+1}$. The probability $\epsilon$ of shift larger than $t_0=(ms)^{-1/2}$ in circular distance is $O((mt_0)^{-1})$ by the geometric-sum envelope $F_{m+1}(x)\le C[(m+1)\operatorname{dist}(x,\mathbb Z)^2]^{-1}$. For a bin $I_b$ let $I_b^+$ be its $t_0$-enlargement. Then $(1-\epsilon)p_b\le\int_{I_b^+} f_{i,d}$. Because $s/m\to0$, the enlargements have multiplicity at most three eventually, independently of grid rotation and endpoints. With $x_b=sp_b-1$ and $D_f=\|f_{i,d}-1\|_2$, Cauchy on each enlarged interval yields
$$
 \frac1s\sum_b (x_b)_+^2\le C[(\epsilon+s t_0)^2+D_f^2]:
$$
indeed the constant part of the integral contributes $(1+2s t_0)/(1-\epsilon)-1$, and $s\sum_b(\int_{I_b^+}|f-1|)^2\le3(1+2s t_0)D_f^2$. Since $0\le (x_b)_-\le1$ and $\sum_b x_b=0$, the mean negative square is bounded by the square root of the mean positive square. This proves (2), even after supremum in the grid and averaging, by (1). The relative entropy bound follows from $\log x\le x-1$ and the convention $0\log0=0$; total variation follows by Cauchy. No untested Fourier tail or nonexistent pointwise density is inserted.

For each row the time Gram has entries $\phi_i((v-u)d)$, proving (3). Extend the polar isometry of $W_{i,d}$ to an isometry $S$ on its whole domain, possible since $m+1\le N$. Then $W=S\sqrt{W^*W}$ and $(\sqrt{G}-I)^2\le(G-I)^2$ by spectral calculus, so (3) bounds the squared error of **each column**. This orthogonalized list at height $m$ need not itself be a single $U^d$ orbit.

For the exact orbit use $\sigma=\sigma_{i,d}$, a good pair from (5), and put $\delta=2\sum_{k=1}^{2j}|\phi_i(kd)|=o(1)$. Let $C_h=\int z^h\,d\sigma$ and the Hermitian Toeplitz matrix $T_{h,u}=C_{h-u}$ on $-j,\ldots,j$. Its $\ell^1\to\ell^1$ distance to identity is $\le\delta$, by the column sums; no extra factor $j$ occurs. Solve $Ty=e_0$ by the Neumann inverse. Then $\sum |y_u-1_{u=0}|\le\delta/(1-\delta)$, and reflection-conjugation symmetry gives $y_{-u}=\bar y_u$. Thus $g(z)=\sum y_u z^{-u}$ is real, positive and $\|g-1\|_\infty=o(1)$. By construction $\int z^h g(z)\,d\sigma=1_{h=0}$ for $|h|\le j$. Set $w=\sqrt g(U^d)e_i$ using functional calculus. Its norm is exactly one and its first $j$ return amplitudes under $U^d$ vanish exactly. Also $\|w-e_i\|\le\|\sqrt g-1\|_\infty=o(1)$. The synthesis-map difference from the original orbit is $(\sqrt g(U^d)-I)W_{i,d}^{(j)}$; the old Gram on $0,\ldots,j$ has operator norm $\le1+\delta$ by the absolute row sums. This proves the claimed all-superposition estimate. This corrects the actual **input state**, not its propagation or its operator's eigenphases.

## 4. Endpoint obstruction and relation to the original BGS question

The near-linear power of $L$ in the squared-return/histogram statement cannot in general be replaced by **any fixed positive fraction** of the truthful short-return horizon using that input alone. For any fixed $c>0$ let $N\to\infty$ (even along the same odd tower), $L\asymp\log N$, choose a fixed integer $p>8\max(1,1/c)$ and take $P$ to be the least multiple of $p$ strictly larger than $L$. Assign $N$ eigenphases to the $P$ equally spaced root centers with multiplicities differing by at most one; take a Fourier eigenbasis relative to the observation rows. Split all coincident eigenphases by distinct angular shifts of size $\le N^{-4}/(2\pi)$ turns, retaining a simple spectrum. Every row then has the same spectral weights $1/N$. For $1\le h\le L$, the absolute amplitude is at most $P/N+hN^{-4}$ by the zero geometric sum and the multiplicity rounding error. Hence these examples satisfy even an inverse-power short-return bound on the entire input horizon. For the positive fraction of $d\in[N,2N]$ divisible by $p$, $k=P/p\le cL/4$ eventually, and $kd$ is a multiple of $P$. The row amplitude satisfies $|\phi_i(kd)|\ge1-kd N^{-4}=1-o(1)$. Thus (1) fails at $m=\lfloor cL\rfloor$, and the normalized Gram HS conclusion fails since this $k$ is far from the right endpoint. Moreover after powering, all centers occupy at most $P/p$ locations. Even after the small splitting, all the true angles lie in $P/p$ short arcs of lengths $O(N^{-3})$. At most $2P/p$ of $\lfloor cL\rfloor$ equal bins are hit, uniformly in grid rotation, so the histogram total variation and entropy deficits cannot vanish. This is a counterexample to an inference from the short-return input, **not** to the literal map.

A native finite boundary check is available without pretending to evaluate a large-$N$ asymptotic: at $N=41$ the exact bare Weyl action has projective order $5$ since $S^5=I$ modulo $41$ with no lower positive power equal to identity (also TRACE-1449). Raw odd Weyl covariance and irreducibility make $M_{41}^5$ scalar. For the literal kick, telescoping gives $\|U_{41}^{45}-M_{41}^{45}\|\le 45\cdot41\,10^{-80}\|A_{41}\|$, so *every* generator row's return at the single Heisenberg date 45 has modulus within that amount of one. Native exceptional individual dates are not ruled out by the density theorem.

Finally (2) is a folded, not unfolded, density law; raising to $d\asymp N$ wraps angles around the full circle. Even unconditional (1) normalizes $|\operatorname{Tr}U^h|^2$ at $N^2$, not the order-$N$ BGS form factor. Neither the absolute order-one weighted microscopic mass from TRACE-1970, the full signed compensation $-4/3$, nor the Sine-two local limit has been proved. A feasible fundamental application is to distinguish coherent multi-return mechanisms that would occupy a **positive density** of Heisenberg strides and generator rows; at the scales in (1) these are rigorously excluded, with prescribed offsets. Exact wandering capacity for charge-local packets at consecutive short dates does not alone give the dilate estimate (4).
