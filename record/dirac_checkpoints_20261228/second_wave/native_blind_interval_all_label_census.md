# All-label occupation census, collision moments and signed profile tests

**Companion to BGS-TRACE-2012.** Use the fully resolved, centered native cyclic record of [the main theorem](native_blind_interval_pointwise_relative.md), on $c_1N\le d\le c_2N$ dates of $N=41^n$. Thus $\mu(z)=|Z^\circ(z)|^2/Z_{\rm tot}$, $\sigma(z)=Z^\circ(z)^2$, $\lambda=d/N$ and $g=\lceil(\log N)^4\rceil$. One may let each date use any prescribed, possibly different, permutation $\pi_t$ of its offset alphabet; identity permutations give the original offsets. Set
\[
 C_a=\#\{t:\pi_t(z_t)=a\},\qquad H_j=N^{-1}\#\{a:C_a=j\},\qquad
 p_j=e^{-\lambda}\lambda^j/j!\quad(j\ge0).
\]
These are all $N$ labels, not a census of a small monitored set. We have deterministically $\sum H_j=1$, $\sum jH_j=\lambda$. The estimates below are uniform in the deterministic relabelings; the relabelings may not be chosen after inspecting the sampled word.

**Theorem.** For $\gamma=1/100$ put $\eta_N=gN^{-2\gamma}+\sqrt{g/N}+1/N$. On the native positive energy law,
\[
 \mathbb E_\mu\|H-p\|_{\ell^2}^2\le C\eta_N,\qquad
 \mathbb E_\mu\|H-p\|_{\ell^1}\le C\sqrt{\log N\,\eta_N}+O_A(N^{-A}).
 \tag{C1}
\]
For every fixed integer $r\ge1$, writing $(j)_r=j(j-1)\cdots(j-r+1)$ for $j\ge r$ and zero otherwise, one also has
\[
 M_r:=N^{-1}\sum_a(C_a)_r,\qquad
 \mathbb E_\mu|M_r-\lambda^r|^2
       \le C_r\,[g^{2r}N^{-2\gamma}+g/N].                              \tag{C2}
\]
Consequently under *any* coupling of the native positive record laws along the tower, for every fixed integer $s\ge0$, simultaneously almost surely and also in mean,
\[
 \sum_{j\ge0}(1+j)^s|H_j-p_j|\longrightarrow0.                         \tag{C3}
\]
No cross-level independence or limit of $d/N$ is required: the comparator at each level uses its own $\lambda=d/N$. The empirical population of a letter seen at a uniformly selected date, *excluding that date*, thus tends in total variation to $\mathrm{Poisson}(\lambda)$. More generally the same holds after choosing uniformly among all ordered $r$-tuples of distinct dates carrying one and the same relabeled letter, and excluding those $r$ visits, for any fixed $r$. These are profiles for each sampled record, not a claim that different dates of its complete address are independent.

For any uniformly bounded, uniformly Lipschitz tests $f_N$ on the unweighted $\ell^1$ profile,
\[
 \left|\sum_z f_N(H(z))\,Z^\circ(z)^2\right|
 \le C\operatorname{Lip}(f_N)\sqrt{\log N\,\eta_N}
       +O_A((\|f_N\|_\infty+\operatorname{Lip}(f_N))N^{-A}).            \tag{C4}
\]
Uniformly bounded tests uniformly Lipschitz in any fixed polynomially weighted $\ell^1$ metric have signed expectation $o(1)$ as well. The full signed measure pushed onto *arbitrary* discontinuous tests of the exact census is not asserted small.

## Proof of the census and its all-order tails

For a fixed label $a$ observe $E_t=\{\pi_t^{-1}(a)\}$; for a distinct pair $a,b$ observe the union of both inverse labels and restore their prescribed names at each date. The total-variation estimate (5) of the main result and the mapping theorem for discrete laws compare $C_a$ to $\mathrm{Poisson}(\lambda)$ and $(C_a,C_b)$ to independent such variables with error at most $C\eta_N$, uniformly. Hence for distinct $a,b$,
\[
 \left|\Pr(C_a=C_b)-\sum_jp_j^2\right|\le C\eta_N,\qquad
 \left|\mathbb E\,p_{C_a}-\sum_jp_j^2\right|\le C\eta_N .
\]
Expand $\sum H_j^2=N^{-2}\sum_{a,b}\mathbf1_{C_a=C_b}$ and $\sum H_j p_j=N^{-1}\sum_a p_{C_a}$. The diagonal costs at most $1/N$; the two displays give the first part of (C1). For $R=\lceil\log N\rceil$, the expected tail $\mathbb E\sum_{j>R}H_j$ is at most $\Pr(\mathrm{Pois}(\lambda)>R)+C\eta_N$ by the one-label TV bound. The Poisson tail is $O_A(N^{-A})$ for bounded $\lambda$ (for instance sum the factorial series from $R+1$ using the ratio at most $c_2/(R+2)$ and $(R+1)!\ge((R+1)/e)^{R+1}$). On $j\le R$, Cauchy--Schwarz contributes at most $\sqrt{(R+1)\,\mathbb E\|H-p\|_2^2}$. The $O(\eta_N)$ tail error is smaller than the displayed rate. This proves (C1).

One must **not** deduce convergence of unbounded collision moments solely from the total-variation comparison of a few letters. We give their independent control. Fix $k\ge1$. Expanding any joint factorial moment of finitely many distinct colors with $k$ slots yields a sum over ordered tuples of $k$ dates, with a prescribed color in each slot. Dates coincide neither within a factorial power nor between distinct colors on a nonzero summand. In case of one color this is $(C_a)_k$. Several prescribed slots may use the same color. Formulae below are uniform in the calendar, the colors, and $d$ in the stated band.

Sort the distinct dates cyclically, and call neighboring chosen dates close if there are fewer than $g$ **intervening unobserved dates**. For each fixed $k$ and large $N$ some cyclic gap has at least $g$ intervening dates because $kg=o(d)$. If no pair is close, the relative multigap estimate (4) of the main result bounds the normalized cyclic probability by $1+O_{k,A}(N^{-A})$ times the product of the exact (possibly time-dependent) single-letter probabilities $(N-\mathbf1_{a_t=0})/D$, where $a_t$ is the relevant inverse-image offset and $D=N^2-1$. Each factor is $N^{-1}(1+O(1/N))$. Among the $(d)_k$ distinct ordered tuples, at most $O_k(d^{k-1}g)$ contain a close pair; for $k=1$ the only gap is the whole complement and there is no such pair. The separated contribution is consequently $\lambda^k+O_k(g/N)+O_{k,A}(N^{-A})$.

When some neighboring dates are close, cut at all the long gaps. There are $j<k$ contiguous clusters, at least one with two or more marks. There are $O_k(d^j g^{k-j})$ placements, by choosing the first date of each cluster, the bounded chronological ordering of the labeled slots and the at most $g$ positive cyclic spacings between consecutive marks of a cluster. One can cut the cyclic word at any long gap for this count. Compare the joint event with the product of stationary Born block events by (4), before summing over nonprescribed labels within each cluster. The relative factor is bounded by $2$ for all large $N$, since the fixed number of separating gaps all have length at least $g$. A singleton block costs $O(1/N)$. In each nonsingleton drop all but the first two required marks: the stationary Born probability is at most $C N^{-1-2\gamma}$ by (6),(7) of the main proof, including the sharper adjacent estimate. Dropping other marks is legitimate for these *positive* block probabilities, and no Markov property of offset letters is needed. Thus the product for any such tuple is $O_k(N^{-j-2\gamma})$, counting the power gain even just once. The entire clustered portion is $O_k(g^k N^{-2\gamma})$. We have shown
\[
 \mathbb E_\mu\prod_{i=1}^{h}(C_{a_i})_{r_i}
 =\lambda^{\,k}+O_k(g^k N^{-2\gamma}+g/N),
 \qquad a_i\ {\rm distinct},\quad \sum_i r_i=k.                        \tag{C5}
\]
This only uses fixed total order; no constant uniform in growing $k$ is implicit.

By (C5), $\mathbb E M_r=\lambda^r+O_r(g^rN^{-2\gamma}+g/N)$. For $a\ne b$, (C5) at order $2r$ gives the corresponding joint estimate for $(C_a)_r(C_b)_r$. At $a=b$, $\mathbb E (C_a)_r^2=O_r(1)$ by the fixed-degree polynomial expansion in the falling factorials of degree at most $2r$ and the one-color case of (C5). In the second moment $N^{-2}\sum_{a,b}$ of $M_r$ the latter terms cost only $O_r(1/N)$. Subtract $2\lambda^r\mathbb E M_r-\lambda^{2r}$ and use bounded $\lambda$ to obtain (C2).

The right sides of (C1),(C2) are summable along $N=41^n$ (for every fixed $r$). Markov's inequality and first Borel--Cantelli give $\|H-p\|_1\to0$ and $M_r-\lambda^r\to0$ simultaneously for countably many $r$ almost surely under any cross-level coupling. For fixed $s$, expanding $(1+j)^{s+1}$ in falling factorials shows its empirical moment is bounded along almost every sequence; it also has uniformly bounded expectation by (C5). On $j>R$ bound the weighted $s$-tail by $(1+R)^{-1}$ times that $(s+1)$ moment, for both the empirical and the bounded-mean Poisson law. On $j\le R$ use $(1+R)^s\|H-p\|_1$. Let first $N\to\infty$, then $R\to\infty$, pathwise and in mean, proving (C3).

The physical conditional count law for the number $j$ of other visits following selection of an ordered equal-letter $r$-tuple is
\[
 P_r(j)=\frac{(j+r)_r H_{j+r}}{M_r}\quad(j\ge0),\qquad
 (j+r)_r p_{j+r}=\lambda^r p_j .                                      \tag{C6}
\]
Indeed each letter contributes exactly $(C_a)_r$ ordered tuples, not $C_a^r$ tuples with repeated dates. In particular for $r=1$ the normalizer is exactly $M_1=d/N$. For any fixed $r$, $M_r-\lambda^r\to0$ almost surely and $\lambda\ge c_1>0$, so $M_r>0$ eventually. At the exceptional finite records on which $M_r=0$ set $P_r$ to any probability. Equations (C3),(C6) give $\|P_r-p\|_1\to0$ almost surely and also in mean since it is bounded by two. This explains the tagged-date and higher collision interpretations.

Finally $|\sigma|=Z_{\rm tot}\mu$ pointwise as measures, $Z_{\rm tot}=1+O_A(N^{-A})$, and $|\sum_z\sigma(z)|\le D^2\epsilon_d=O_A(N^{-A})$ by TRACE-2007. Add and subtract $f_N(p)$ in the signed expectation to obtain (C4) and its weighted qualitative version. This is a genuine test of the full all-label census, with no discarded dates, not a claim about a fixed unknown deterministic word or about eigenvalue spacings. In particular neither signed one-copy cancellation nor fixed-pin BGS follows.
