# A genuine cold environment with an atomless posterior for the shared tag, and the sharp number of probes needed to read a window

Two genuine independent opening spectra determine the arbitrary cold environment **in distribution** (the two-row triple-return theorem); measuring two attenuation levels at one port can calibrate a whole marked field. Can the true integer multiplicities or the nonvacuum escaped Hilbert tag of one realization be read *pathwise* from any fixed finite number of such probes? In general, no. We give deterministic finite unitary input arrays with no loss of limiting mean density, uniformly bounded block counts, and a stationary nonvacuum cold limit in which even the complete calibrated fields leave the tag's conditional law atomless. For reading many integer multiplicities there is an exactly solvable sharp replica threshold. This concerns arbitrary prescribed unitary arrays, not the specific native propagator or the Sine target.

## The arrays and the observable experiment

Use the unwrapped radian coordinate of circumference $2\pi N$. Take $L=2^d+1$, $N=3L$ (thus odd). Place two sites in each length-$6\pi$ block, at $6\pi j$ and $6\pi j+2\pi$. Give them respective multiplicities $(2,1)$ for bit $+$ and $(1,2)$ for bit $-$. This supplies exactly $N$ labels, realized as a diagonal unitary. Choose cyclic binary de Bruijn words of order $d$ and insert one additional prescribed symbol to reach length $L$. For completeness the order-$d$ words are edges in the balanced, connected directed graph of $(d-1)$-words, prefix to suffix; an Euler tour reads each such word once. Inserting one symbol changes frequencies of fixed-length windows by $O_h(2^{-d})$ (and the length normalizer by the same order). A common uniform origin thus yields in the limit a uniform block phase $V\bmod 6\pi$ independent of fair iid block bits. The two gap lengths $2\pi,4\pi$ distinguish the ordered sites pathwise from the support itself. Conditional on $V$ write the ordered sites $x_j=V+6\pi j$, $y_j=x_j+2\pi$, for $j\in\mathbb Z$. The intensity, with multiplicity, is $1/(2\pi)$.

Let $k\ge1$ independent complex Haar openings of the same matrix be made at the shared origin. At a site of multiplicity $m$ its unnormalized weight in row $i$ is $G_{i,t}\sim\Gamma(m,1)$, mutually independent conditional on the sites and bits. In this example the whole limiting calibrated row $H_i$ is a measurable function of **just** the visible residue array $G_i$ and $V$; there is no further boundary scalar carrying a code for the bits. To see the point, put $\mu=3/2$. Exactly in the limit,
\[
 H_i(z)=H_*(z)+2i\sum_{j\in\mathbb Z}\left[
        \frac{G_{i,x_j}-\mu}{z-x_j}+\frac{G_{i,y_j}-\mu}{z-y_j}\right],
 \qquad H_*(z)=\frac i2\left[\cot\frac{z-V}{6}+\cot\frac{z-V-2\pi}{6}\right].
 \tag{1}
\]
Sum symmetrically in whole blocks. To check this from the finite arrays, the unfolded normalized angular kernel is $K_N(w)=(i/N)\cot(w/(2N))$. In each row the entire unnormalized sum $\sum G_{i,t}K_N(z-t)$ is divided by $\sum G_{i,t}/N\to1$ in probability. The uniform baseline $\mu$ on both period-$6\pi$ lattices sums *exactly* to $H_*$ by the finite cotangent sum. Subtract the baseline and split $G-\mu=(G-m)+(m-\mu)$. The random centered tail outside circular block distance $R$ has conditional variance $O(\sum_{j>R}j^{-2})=O(1/R)$ uniformly in $N$, using $m\le2$ and $|K_N(z-t)|\le C/(1+|j|)$ for distant blocks indexed by their signed circular representatives. The two deterministic coefficients $m-\mu$ in a block are opposite. Their paired tail is therefore $O(\sum_{j>R} j^{-2})$ by the derivative bound on $K_N$, including the antipodal region (choose a whole-block lift, shifting by one full circumference costs zero). The bounds are uniform on fixed compact subsets of the upper half-plane; Cauchy's integral formula on slightly larger sets controls the centered supremum in mean square. Convergence of any fixed finite block window, then $R\to\infty$, proves (1) jointly for any fixed row count and any subsequence of the chosen dimensions. The infinite centered sum converges conditionally in mean square and almost surely at each argument, with meromorphic continuation across finite off-site intervals by summable derivative tails. These arguments avoid conditioning on a hypothetical independent escaped constant.

Conversely, calibrated $H_i$ exhibits the full site set as its boundary poles and returns $G_{i,t}$ by its residues $2iG_{i,t}$. Hence observing $k$ calibrated fields is exactly equivalent, up to null events in the limit experiment, to observing $V$ and the $k$ arrays of independent Gamma marks with the indicated hidden common bits. For $k\ge2$ the phase-free interior zeros of the $k$ actual openings are equivalent here too: the two-row triple-return theorem calibrates the first two (or any other jointly rooted pair) and the site set, and evaluating each remaining row's normalized Blaschke function at one recovered site calibrates its phase. The observation of the original closed boundary eigenvalues or finite compression boundary multiplicities is **not** permitted; those could reveal the hidden bits directly. The equivalence is a result after the genuine local cold limit, not a simultaneous limit in $k,N$.

## Exact decoding risk and its threshold

At one block the log likelihood ratio of bit $+$ against $-$ given $k$ rows is
\[
         D_k=\sum_{i=1}^k(\log G_{i,x}-\log G_{i,y});
 \qquad \Pr(+\mid\mathcal H_k)=(1+e^{-D_k})^{-1}.
 \tag{2}
\]
Indeed $\Gamma(2,1)$ density is $u e^{-u}$, and $\Gamma(1,1)$ density is $e^{-u}$. Even given the fields on the **entire real line** the posterior bits are independent across blocks, conditionally on the observations, with probabilities in $(0,1)$.

Write $p_k$ for the unconditional one-block MAP error, $\rho=\pi/4$, $v=\pi^2-8$ and $\lambda=\log(4/\pi)>0$. Then
\[
 p_k=\frac{\rho^k}{4\pi}\int_{\mathbb R}
      \frac{[(1+4s^2)/\cosh(\pi s)]^k}{s^2+1/4}\,ds
 \sim \frac{2}{\sqrt{2\pi v k}}\,\rho^k .
 \tag{3}
\]
In particular $p_1=1/4$. For the proof, the geometric-mean density of the two one-row hypotheses integrates to $\Gamma(3/2)^2=\rho$, and after normalization both coordinates have independent $\Gamma(3/2,1)$ laws. Under this tilted law the characteristic function of the single-row log ratio is
\[
 \phi(s)=|\Gamma(3/2+is)/\Gamma(3/2)|^2=(1+4s^2)/\cosh(\pi s).
\]
The last identity is Euler's reflection formula at $1/2+is$ and the gamma recurrence. The smaller of the two likelihoods equals their geometric mean times $e^{-|D_k|/2}$. Fourier inversion of $e^{-|d|/2}$ yields (3). Since the tilted log ratio has a continuous positive density, $|\phi(s)|<1$ off zero; its tails decay exponentially. Near zero $\phi(s)=1-vs^2/2+O(s^4)$. Dominated Gaussian scaling for $s=O(k^{-1/2})$, and exponentially small tails beyond any fixed neighborhood, give the stated prefactor. For one row, $\Pr(\Gamma(2,1)<\Gamma(1,1))=\mathbb E e^{-\Gamma(2,1)}=1/4$ independently.

For any $M$ prescribed distinct whole blocks (their indices may depend on $V$, not the marks), the optimal probability of exact simultaneous decoding is **exactly** $(1-p_k)^M$: the posterior maximum factors and its expectation factors across blocks. Let $M\to\infty$. Below or above the threshold according as $k\lambda-\log M+\tfrac12\log\log M\to-\infty$ or $+\infty$, the success probability tends to zero or one, respectively. If this centered quantity tends to finite $b$ along an integer subsequence, success tends to
\[
      \exp\!\left[-\frac{2\sqrt\lambda}{\sqrt{2\pi v}}e^{-b}\right].
\]
This is an exact simultaneous-reading threshold for the specified cold model, not an obstruction to recovery of its *law* by two probes.

## Nonvacuum tag: a diffuse posterior even when every marked analytic phase is known

In the standard regularization the unmarked Herglotz field is $H^0(z)=ic+2i\sum_t m_t[(z-t)^{-1}+t/(1+t^2)]$, so $c=\Im H^0(i)$. Take (1) with $G=m$ to obtain, writing $B_j=+1$ for $(2,1)$ and $-1$ otherwise, and $f(t)=t/(1+t^2)$,
\[
       c=\Im H_*(i)-\sum_{j\in\mathbb Z} B_j[f(x_j)-f(y_j)] .
       \tag{4}
\]
The sum converges absolutely by block cancellation. For all sufficiently large positive $j$ its coefficients are nonzero, of order $j^{-2}$. For fixed $k$, the independent block observations have positive probability that the posterior parameter (2) belongs to a fixed interval $[a,1-a]$ with $0<a<1/2$. Almost surely infinitely many positive blocks have this property. Conditional on all observations choose a measurable increasing subsequence of those blocks such that the absolute value of each next coefficient is less than one quarter of its predecessor's. This is possible because the coefficients tend to zero through nonzero values. The absolute tail after each chosen coefficient is then at most one third of it. Conditional additionally on every unselected bit, each value of the remaining series therefore has at most one sequence of chosen signs, by the first differing term. That sequence has conditional probability at most $\lim_n(1-a)^n=0$, since the posterior remains a product even after this observation-dependent choice of *indices*. Conditioning down gives a nonatomic conditional distribution of $c$ given the full calibrated fields. Consequently no measurable pathwise tag decoder can be correct with positive probability. The distinction between joint-law identifiability and realization-wise recovery is thus strict on a genuine, full-intensity, nonempty stationary cold example, not merely on vacuum.
