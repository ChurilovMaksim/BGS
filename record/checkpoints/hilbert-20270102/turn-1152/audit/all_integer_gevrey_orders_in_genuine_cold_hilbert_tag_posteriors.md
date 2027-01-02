# Every integer Gevrey order occurs in a genuine, full-intensity cold tag posterior

No finite Gevrey class bounds the regularity of all calibrated cold-tag posteriors, even among examples whose supports, local counts, hidden correlations and external tails are explicitly controlled. For each integer $r\ge2$ construct deterministic odd-dimensional diagonal unitaries; in their actual cold common-origin limits the posterior law of the unobserved scalar $c$ after any fixed $k\ge1$ independent complex Haar marked fields has exact Gevrey order $r$ at both extreme endpoints. The unknown integer multiplicities in different blocks are still resolved by an explicit sharp replica risk. These are comparison arrays, not the prescribed BGS propagator. Non-Gevrey here means failure of any fixed *smaller bounding class* across the family, not failure of smoothness for an individual example.

## Balanced moment construction and cold compactification

Let $n=r-1$, $m=2^n$, $J=m/2$ and $s_l=(-1)^{\operatorname{popcount}(l)}$ for $0\le l<m$. The elementary finite-difference identity
\[
     \sum_{l=0}^{m-1}s_l e^{lu}=\prod_{h=0}^{n-1}(1-e^{2^h u})
          =(-1)^n 2^{n(n-1)/2}u^n+O(u^{n+1})
\]
gives $J$ signs of each orientation, zero moments of orders below $n$, and $\sum s_l l^n=(-1)^n n!2^{n(n-1)/2}$. These equal-power-sum signs are the classical Prouhet–Thue–Morse construction, not a new identity.

The $m$ variable sites of each block are spaced by $d=2\pi$. At each give mass $(3+\xi_j s_l)/2$, where $\xi_j=\pm1$ is the single hidden fair bit for that block. The total is $3J$. If $3J$ is even add one extra nonvariable site of mass one at $dm$; otherwise do not. Let the resulting odd total mass per block be $m_0$, take block period $P=2\pi m_0$, and fill $2^h+1$ successive blocks by the deterministic order-$h$ cyclic de Bruijn word with one extra fixed symbol exactly as in 3b091314, letting $h\to\infty$. The dimension $N=m_0(2^h+1)$ is odd, and the large gap distinguishing adjacent blocks is unique in each block. Under a common origin the limiting phase $V\bmod P$ is uniform, independent of the iid fair bits, and observable from the pole support. Unmarked intensity is exactly $1/(2\pi)$.

To verify no additional tag information in a calibrated field, take the baseline weight $3/2$ at each variable site and one at an optional fixed site. Its finite periodic cotangent sum is the explicit field
\[
              H_*(z)=\frac i{m_0}\sum_{l}\mu_l\cot\frac{z-V-dl}{2m_0},
\]
where the finite index set includes the optional site. For the actual unnormalized Gamma variables $G_{i,t}$ at the sites, the calibrated field is $H_*+2i\sum (G_{i,t}-\mu_t)/(z-t)$ in whole-block order. As in 3b091314, normalization by $\sum G_{i,t}/N$ tends to one. The independent $G-m_t$ tail has mean-square error $O_r(1/R)$ outside the nearest $R$ blocks. All charges $m_t-\mu_t$ in one block sum to zero, giving deterministic tail $O_r(1/R)$ by the first derivative of the cotangent kernel. Consequently the compactified fields are determined by $V$ and the Gamma arrays alone, and these arrays are recovered from their poles and residues. Products of any fixed finite number of rows follow by the same tail bound. These steps do not require a regulator independent of the bit sequence.

Pair the $J$ positive and $J$ negative sites in any fixed matching. Their marks in each row are independent, with shapes $(2,1)$ for the $+$ bit and reversed for the $-$ bit. The optional fixed site has the same law for both bits. The posterior hence factors across blocks, and at one block its log odds $D_{kJ}$ has exactly the law of the simple $kJ$-row log odds from 3b091314. In particular the best possible probability of reading all $M$ prescribed distinct block bits is $(1-p_{kJ})^M$, with the exact formula and sharp threshold of that source. Conditional inference from full interior zero lists is equivalent for $k\ge2$ by the two-row triple-return mechanism; no phase-free single-row realization claim.

## Exact tag-tail order and the full endpoint law

Let $f(t)=t/(1+t^2)$ and $a_j=\sum_{l=0}^{m-1}s_l f(V+Pj+dl)$. The signed term of block $j$ in $c$ is $-\xi_j a_j$. Set $b_j=2|a_j|$. The first nonzero term in the Laurent expansion of $\sum s_l f(x+dl)$ is $n!2^{n(n-1)/2}d^n/x^r$: in the leading $1/(x+dl)$ expansion all lower moments vanish, and terms from $1/(x+dl)^3$ and higher odd inverse powers only involve lower moments through order $x^{-r}$. Hence, on both tails,
\[
      b_j\sim B_r |j|^{-r},\qquad
      B_r=2n!2^{n(n-1)/2}d^n/P^r>0 .
\]
At either extremal endpoint $e_\pm=\Im H_*(i)\pm\sum|a_j|$, the inward deficit is a sum of conditionally independent Bernoulli costs $b_jE_j$. On each tail the posterior parameters $q_j$ have common law $Q_{kJ}$ of the logistic $(1+e^{-D_{kJ}})^{-1}$ under the fair prior, unchanged when signs reverse. Define
\[
 K_{r,k}=2\int_0^\infty\mathbb E_{Q_{kJ}}
       [-\log(1-q+q e^{-B_r/u^r})]du,\qquad
 G_{r,k}=(r-1)(K_{r,k}/r)^{r/(r-1)} .
\]
These quantities are positive and finite. For almost every observation, at either endpoint,
\[
 \lim_{\epsilon\downarrow0}\epsilon^{1/(r-1)}
       \log\Pr(|c-e_\pm|\le\epsilon\mid\mathcal H_k)=-G_{r,k},
 \qquad
 \lim_{k\to\infty}G_{r,k}/(kJ)=(B_r/(r-1))^{1/(r-1)}.                  \tag{1}
\]
Thus the posterior has the same deterministically phased finite union of interval supports for every observation at fixed $V$, and a smooth compactly supported density of exact Gevrey order $r$ at either extreme. At $r=2$ this reduces to the $1/(9\pi)$ and one-field zeta-edge formulas of e5065a4b.

Here are the changes in the proof of e5065a4b so the parameter ranges are explicit. Interval support follows because each large absolute coefficient is $O(j^{-r})$ whereas the one-sided remaining tail is comparable to $j^{1-r}$. At frequency $t$, use $j\in[c_1|t|^{1/r},c_2|t|^{1/r}]$ where $|t|b_j$ stays strictly inside $(\pi/2,\pi)$. The quenched mean of $q_j(1-q_j)$ tends to a strictly positive constant by the prefix strong law. The Bernoulli characteristic product then has modulus at most $C\exp(-c|t|^{1/r})$. Its $n'$th Fourier derivative bound for the density is $C A^{n'}\Gamma(rn'+r)\le C'(A')^{n'}(n'!)^r$ by the elementary multinomial bound. This proves the Gevrey upper bound.

For the conditional deficit, let $L(t)$ be its Laplace transform. The independent sum of $h(q_j,tb_j)=-\log(1-q_j+q_j e^{-tb_j})$ divided by $T=t^{1/r}$ tends to $K_{r,k}$ by the proportional-window strong law on $\delta T\le |j|\le BT$ and Riemann sums. Tails normalized by $T$ are $O(\delta)$ by $h\le-\log(1-q)$ with finite mean, and $O(B^{1-r})$ by $h\le t b_j$. Thus $\log L(t)\sim-K_{r,k}t^\alpha$, $\alpha=1/r$. Optimizing $t\epsilon-K_{r,k}t^\alpha$ gives (1)'s upper bound. For the lower bound tilt by $e^{-tX}/L(t)$, with $X$ the inward deficit. Under this probability $X/(\alpha K_{r,k}t^{\alpha-1})\to1$ in probability: for either side at relative distance $\eta>0$ the log Chernoff bounds divided by $t^\alpha$ are $K_{r,k}[1-(1-h)^\alpha]-h(1+\eta)\alpha K_{r,k}$ and $K_{r,k}[1-(1+h)^\alpha]+h(1-\eta)\alpha K_{r,k}$, both negative for small fixed $h>0$. Undo the tilt on this interval, take $\epsilon=(1+\eta)\alpha K_{r,k}t^{\alpha-1}$, and then $\eta\downarrow0$. This recovers $(1-\alpha)K_{r,k}(\alpha K_{r,k})^{\alpha/(1-\alpha)}=G_{r,k}$ as asserted. Taylor flatness for any local Gevrey $s<r$ would give an edge mass decaying at least as fast as $\exp(-c\epsilon^{-1/(s-1)})$ when $s>1$, or identically zero at an analytic edge. Both contradict (1).

Finally integration by parts with $z=B_r/u^r$ yields $K_{r,k}=2 B_r^{1/r}\int_0^\infty z^{-1/r}\mathbb E(1+e^{z-D_{kJ}})^{-1}dz$. Rescale $z=kJv$. Conditional on the fair bit, $D_{kJ}/(kJ)\to\pm1$ in probability and its second moments are uniformly bounded. On $v>1$ the mean logistic is bounded by $C/v^2+e^{-v/2}$; at zero $v^{-1/r}$ is integrable. The scaled integral thus tends to $\tfrac12\int_0^1 v^{-1/r}dv=r/[2(r-1)]$. Substitution gives (1). The prescribed $r$ and the cold limit are fixed before the precision limit, and $k$ grows only in the last assertion; no dimension-uniform growing-probe limit is asserted.
