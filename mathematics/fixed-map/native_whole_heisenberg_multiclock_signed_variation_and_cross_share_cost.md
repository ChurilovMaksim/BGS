# The whole Heisenberg band: unfiltered signed variation, arbitrary clock fields and exponential cost per cross-clock share

Fix the original zero-characteristic map with literal coupling $\tau=10^{-80}$ in odd dimension $N$. Take **any** distinct integers $N<m_i<2N$ (all clocks in the band are permitted), orders $r_i\ge1$, and $R=\sum_i r_i$ with $\log(2+R)=o(N)$. This requires neither short clock separation nor the former restriction $k\log(2+R)=o(N)$ on the number $k$ of clocks. There is **no** auxiliary coloring, ensemble, spatial filter, or independence of the phases. The result gives variation of the signed expansion, not a formula for the still unknown physical trace values.

As in `native_multiclock_signed_laguerre_factorization.md`, let $z_{i\gamma}=d_\gamma\beta_{N,m_i,\gamma}$ on genuine geometric orbits whose length divides $m_i$, zero elsewhere; $S_i=\sum_\gamma z_{i\gamma}$, $A_i=\sum_\gamma|z_{i\gamma}|^2$, $x_i=|S_i|^2/A_i$. A tuple has $r_i$ positive and $r_i$ negative roots at each clock, with actual complex weights and their conjugates. For orbit counts $a_{i\gamma},b_{i\gamma}$ set
$$ j_i=\sum_\gamma\min(a_{i\gamma},b_{i\gamma}),\quad h=\sum_\gamma\min(\sum_i a_{i\gamma},\sum_i b_{i\gamma})-\sum_i j_i . $$
Let $C_{\mathbf j,h}$ be the complete signed subtotal with these counts, each tuple counted once. Put $D=C/(\prod_i r_i! A_i^{r_i})$ and
$$ P_{\mathbf j}=\prod_i \binom{r_i}{j_i}(-1)^{r_i-j_i}L_{r_i-j_i}(x_i). $$
Here $L_q(x)=\sum_{a=0}^q\binom qa(-x)^a/a!$ is ordinary Laguerre. Let $\omega_i>0$ be arbitrary external fields with $\max_i|\log\omega_i|=o(N)$ and write $\omega^{\mathbf j}=\prod_i\omega_i^{j_i}$. Let $\mu=\tfrac12\log5$, $\nu=\log5-\tfrac12\log(3+2\sqrt2)$.

**Theorem.** For any fixed $0<\alpha<\min(\nu,2\mu/3)$ and any fixed $0<c<\min(\nu-\alpha,\mu-3\alpha/2)$, eventually along every sequence above,
$$ \sum_{\mathbf j,h}\omega^{\mathbf j}e^{\alpha Nh}\left|D_{\mathbf j,h}-{\bf1}_{h=0}P_{\mathbf j}\right|
       \le e^{-cN}\sum_{\mathbf j}\omega^{\mathbf j}|P_{\mathbf j}| .        \tag{1} $$
The positive normalized signed-variation profile, even with its sign tag, is consequently within $O(e^{-cN})$ in TV of the independent product of the tilted one-clock laws proportional to $\omega_i^{j_i}\binom{r_i}{j_i}|L_{r_i-j_i}(x_i)|$, with the product of their signed tags and $h=0$. In the actual normalized variation the event $h\ge b$ has mass $O(e^{-(c+\alpha b)N})$ for *any* integer $b\ge1$. The variation in (1) is the absolute value of each actual complete signed subtotal, not the sum of absolute individual path weights. The fields change the measurement of those original signed strata without changing any coefficients. Even for $\omega_i=1$ the result covers order one at every clock simultaneously or subexponential growing orders across the whole band. We do not assert absolute entrywise approximation on a finer bin-scaled normalization for arbitrary trace inputs.

## 1. One-clock deletion stability, including Laguerre zeros

For any $A>0$, complex $S$, define the polynomial
$$ P_{p,q}(t)=\sum_{d\le\min(p,q)}\binom pd\binom qd d! [A(t-1)]^d S^{p-d}\bar S^{q-d}. $$
All sums in $d$ start at zero. It is $p!q![u^pv^q]\exp(Su+\bar S v+(t-1)Auv)$. For a polynomial use $\|g\|_w=\sum_j |[t^j]g|w^j$. Fix $r\ge1$ and $0\le p,q\le r$. With $a=2r-p-q$ and $H=32(1+w^{-1})(1+r)^{3/2}/\sqrt A$,
$$ \frac{\|P_{p,q}\|_w}{p!q!}\le H^a\frac{\|P_{r,r}\|_w}{(r!)^2}.       \tag{2} $$
In particular there is **no price at an untouched clock** ($a=0$). This locally stable deletion estimate is what avoids a factor exponential in the total number of clocks. No lower bound on an individual Laguerre entry is needed.

For $p\ge1$, termwise differentiation gives $p S P_{p-1,q}=pP_{p,q}-(t-1)P'_{p,q}$: the multiplier on the $d$-th term is $p-d$. The corresponding $q$ identity uses $\bar S$. Since $\|P'\|_w\le \deg(P)\|P\|_w/w$ and $\|t-1\|_w=1+w$, deletion of either slot costs at most $(2+w^{-1})/|S|$ in ordinary polynomial norm. If $x=|S|^2/A>1/(2r)$, iterate, then use $(r!)^2/(p!q!)\le r^a$ to obtain (2).

For $x\le1/(2r)$, evaluation at $t=-w$ gives
$$ P_{r,r}(-w)=[-(1+w)A]^r r! L_r(x/(1+w)). $$
The latter Laguerre factor differs from one by at most $e^{rx/(1+w)}-1\le e^{1/2}-1<1$. A direct triangle bound, with $B=(1+w)A$, gives
$$ \|P_{p,q}\|_w\le B^{(p+q)/2}\sqrt{p!q!}\exp(2\sqrt{rx/(1+w)}). $$
Indeed use $\sqrt{p!q!}/d!\le r^{(p+q-2d)/2}$ and bound the remaining positive sum over indices $(p-d,q-d)$ by the full product of two exponential series. This includes $S=0$ with the usual zeroth-power convention. Thus the raw polynomial norm ratio is at most $12 A^{-a/2}$ when $a>0$, since $B\ge A$ and $\sqrt{p!q!}\le r!$; for $a=0$ it is exactly one. Inserting the same factorial quotient gives (2). In detail the numerical constant $e^{\sqrt 2}/(2-e^{1/2})<12$.

## 2. A weighted coefficient-algebra bound, not a boundary supremum

On power series in $u_i,v_i,t_i,s$ use the sum of absolute coefficients times monomial weights given by radii $H_i,H_i,\omega_i,e^{\alpha N}$, respectively, with $H_i$ as in (2) for $r_i,A_i,\omega_i$. This is a submultiplicative norm by convolution. For fixed finite $N$ there are only finitely many variables and geometric orbits. The exact generating factor of one orbit is
$$ f_\gamma=\sum_{\mathbf a,\mathbf b\ge0}\left[\prod_i \frac{(z_{i\gamma}u_i)^{a_i}(\bar z_{i\gamma}v_i)^{b_i}}{a_i!b_i!}\ t_i^{\min(a_i,b_i)}\right] s^{\min(\sum_i a_i,\sum_i b_i)-\sum_i\min(a_i,b_i)} . $$
In $F=\prod f_\gamma$, multiplying $[\prod u_i^{r_i}v_i^{r_i}t_i^{j_i}s^h]F$ by $\prod(r_i!)^2$ gives $C_{\mathbf j,h}$ by independent ordering of each original shore. Put
$$ F_0=\prod_i\exp(S_i u_i+\bar S_i v_i+(t_i-1)A_i u_i v_i),\quad
 \delta_\gamma=2\sum_i H_i\sqrt{\max(1,\omega_i)}\,|z_{i\gamma}|. $$
Both min exponents are bounded by half the total corresponding degree; in particular each total degree $d$ part of $f_\gamma$ has weighted norm at most $(e^{\alpha N/2}\delta_\gamma)^d/d!$. The native bounds give $A_i\asymp N$, $\max |z_{i\gamma}|\le C N e^{-\mu N}$. Hence $\max\delta_\gamma\le e^{-\mu N+o(N)}$, and $\sum_\gamma\delta_\gamma^2\le(2\sum_iH_i\sqrt{\max(1,\omega_i)A_i})^2=e^{o(N)}$ by Minkowski and $k\le R$. Consequently
$$ \sum_\gamma (e^{\alpha N/2}\delta_\gamma)^3\le e^{-(\mu-3\alpha/2)N+o(N)}. $$
Since every $e^{\alpha N/2}\delta_\gamma=o(1)$, the absolutely convergent logarithm series for $f_\gamma=1+u$ has cubic-and-higher tail in this very coefficient norm bounded by $C(e^{\alpha N/2}\delta_\gamma)^3$. To see this directly, the degree-$\ge3$ tail of $u$ has that bound, the degree-$\ge3$ part of $u^2$ has it by multiplying its degree-$\ge2$ tail by $O(\|u\|)$, and all powers starting at three have total norm $O(\|u\|^3)$. The degree-one terms of $\sum\log f_\gamma$ equal the ones in $\log F_0$; all pure-shore quadratics cancel, same-clock mixed terms equal $(t_i-1)A_i u_i v_i$, and unequal-clock terms equal $(s-1)\sum_{i\ne l}A_{il}u_i v_l$, $A_{il}=\sum_\gamma z_{i\gamma}\bar z_{l\gamma}$.

Distinct clocks in $(N,2N)$ never divide one another; common orbit periods divide their gcd and hence are at most $\min(m_i,m_l)/2$. The actual toral determinant count and $|z_{i\gamma}|\le C d_\gamma 5^{-m_i/2}$ imply $\sum_\gamma|z_{i\gamma} z_{l\gamma}|\le C N e^{-\nu N}$, as in §1 of the cited multiclock proof (sum at most $C d\lambda^d 5^{-(m_i+m_l)/2}$ over such periods, $\lambda=3+2\sqrt2$). Therefore the entire cross-quadratic has norm at most $e^{-(\nu-\alpha)N+o(N)}$. Exponentiation of the two error bounds in this submultiplicative norm yields
$$ \|F/F_0-1\|\le e^{-cN}.                                          \tag{3} $$
Any strict gap in the stipulated $c$ absorbs fixed constants and $o(N)$ losses. Nothing here bounds $\|F_0\|$ by a useful uniform number or estimates any physical $S_i$.

## 3. Recovering a full product of arbitrarily many clock profiles

Write $G=F/F_0-1$. For a fixed $u,v$ coefficient, take the indicated weighted coefficient norm only in the mark variables $t_i,s$. A contribution of $[\mathbf u^{\mathbf a}\mathbf v^{\mathbf b}]G$ to the desired $[\prod_i u_i^{r_i}v_i^{r_i}]F_0G$ involves the product of one-clock polynomials $P_{r_i-a_i,r_i-b_i}/((r_i-a_i)!(r_i-b_i)!)$. The contribution is zero if any index is negative. Otherwise (2) bounds the product of the mark norms by the unshifted product norm times $\prod_i H_i^{a_i+b_i}$. The unshifted polynomial is a product of disjoint-variable polynomials, whose weighted absolute coefficient norm equals the product of their norms **exactly**. Summing all contributions now costs at most (3). The mark norm of the target coefficient of $F_0$ is nonzero, since the top-degree mark selecting $j_i=r_i$ has positive coefficient at every clock. Finally,
$$ [t^j]P_{r,r}(t) = r! A^r\binom rj (-1)^{r-j}L_{r-j}(|S|^2/A) $$
by the binomial theorem in the defining sum. Divide both arrays by the same positive factor to obtain (1). Their total unweighted-in-$h$ norms differ by at most the right hand side of (1). Positive/negative tagging on a real subtotal preserves absolute difference across the two signs exactly, also at zeros; normalization and dropping the tags are contractive up to the displayed relative norm error. This gives the asserted probability statement and the exponential cost per extra cross-share.

## 4. Local control of the extreme complete matching (without tilting)

The preceding variation inequality does not by itself give a relative approximation at every single small atom. Nevertheless the global hard geometric multiset match has the following **local**, unfiltered bound. Let $M=\prod_i r_i! A_i^{r_i}$. The mass of the true per-clock fully matched tuples is $M(1+O(R^2e^{-c'N}))$ for some $c'>0$: the elementary formula in `native_true_all_order_permutation_matching_cooling_and_negative_unmatched_saturation.md` §1 gives one correction factor at each clock at least $1-\binom{r_i}2\max_\gamma |z_{i\gamma}|^2/A_i$, and at most one. These contributions are nonnegative and factor across clocks, even when some labels might occur at more than one clock.

The entire absolute mass of globally fully geometrically matched tuples that fail this per-clock match is at most $M O(R^2e^{-c'N})$, shrinking $c'$ if necessary. Indeed every such tuple has a bijection of positives to negatives with at least one mismatched clock. For a fixed witness permutation its unsigned sum factors into overlaps $\sum_\gamma|z_{i\gamma}z_{l\gamma}|$, equal to $A_i$ on matching clocks. After extracting $\prod_i A_i^{r_i}$ by square-root normalization, each misplaced slot costs at most $e^{-c'N}$ by the overlap estimate. For exactly $b$ misplaced slots, choose their positions in $\binom Rb$ ways, overcount their images by $R^b$, and complete the remaining same-clock partial permutations in at most $\prod_i r_i!$ ways (if the numbers are incompatible, none exist). Summing $b\ge1$ costs at most $(1+R e^{-c'N})^R-1=O(R^2e^{-c'N})$. Overcount is harmless for this upper bound; the positive main contribution was counted once. This local estimate also holds for all clocks at once, with no smallness requirement on $k\log R$.

**Boundary.** The product distribution uses the actual still-unknown $x_i$. It is a conclusion about absolute values of complete signed W6 strata and time coincidences, not independence of unmarked eigenphases, positivity of the W6 signing, a value of the unfiltered canonical statistic, or the Sine$_2$ conjecture. The weighted polynomial deletion argument is algebraic; no random replacement for the array is made.
