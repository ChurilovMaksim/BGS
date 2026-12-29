# Actual cyclic signed deletion at the full low-entropy threshold for fixed factorial languages

Inherit the actual low-entropy moving-aperture and all-cyclic categorical union theorems, including the original explicit TRACE-765 corrected weights, fixed Gevrey small-box partition of unity, unchanged corrected transfer, and per-date actual operator attenuation rate
$$
                  c_*=\frac13\log(5.5)-\log(1.001).
$$
A factorial language $\mathcal F$ over the finite aperture alphabet $\mathcal A$ is a fixed collection of finite words closed under taking contiguous subwords. In particular it may be the language of any fixed subshift, without a finite-type, Markov-order or sofic hypothesis. Let $p_j=|\mathcal F\cap\mathcal A^j|$. If some $p_j=0$, all sufficiently long words are excluded and the claim below is trivial. Otherwise $p_{j+k}\le p_j p_k$ by injection into the ordered prefix/suffix pair, so the entropy is $h_{\mathcal F}=\inf_{j\ge1}j^{-1}\log p_j$ (equivalently the limit, by the elementary division into fixed-length blocks). Assume $h_{\mathcal F}<c_*$. Let $\mathcal L_r\subseteq\mathcal F\cap\mathcal A^r$ be arbitrary subfamilies, which may depend on $N,m,r$. Form the exact smooth cyclic union $R_{\mathcal L,m,r}(x)$ of the assigned patterns with categorical probabilities $\chi_a(F^j x)$ at each orbit date, as in the all-cyclic union theorem.

**Theorem.** For every fixed $A>0$ there is $C_A$ such that uniformly at integer clocks $5N/4\le m\le7N/4$ and $C_A\log N\le r\le m$,
$$
            \sum_{F^m x=x}\beta_{m,x}(N)R_{\mathcal L,m,r}(x)=O(N^{-A}).
$$
This strengthens the arbitrary-language sufficient threshold $h<c_*/2$ to the full $h_{\mathcal F}<c_*$ for all fixed factorial languages. It includes every finite directed grammar but also genuinely infinite-memory subshifts. It does not assert deletion of the full actual Markov language, or any result at entropy $c_*$ and above.

## 1. Fixed memory scale, not an assumption of finite memory

Choose $c<c_*$ and a fixed integer $K\ge2$ such that $h_K=(\log p_K)/K<c$. This exists by the entropy hypothesis: if a small block length achieves it, take an arbitrarily large multiple, using submultiplicativity. For all sufficiently large $N$ we have $r>2K$. We use only the fixed collection of permitted $K$-blocks and the fact that every length-$K$ subword of any pattern belongs to it.

For a fixed selected set of cyclic starts in the inclusion-exclusion expansion, group starts into clusters as follows. Keep neighboring starts in the same cluster if their cyclic forward gap is at most $r-K+1$, and break at every larger gap. Thus windows in the same cluster overlap in at least $K-1$ dates; consecutive different clusters can overlap in at most $K-2$ dates (or not at all). If there is a break, choose a cut there and unwrap the clusters into linear intervals, retaining their endpoints. In one cluster every length-$K$ block in the entire assigned interval is contained in at least one of its original selected length-$r$ windows. Indeed, take the last selected start no later than the beginning of that $K$-block. If its window does not reach the block's end, the next start must be no later than the block's beginning by the gap bound, a contradiction. At the ends of the interval the block is inside by definition. Thus its every $K$-block lies in $\mathcal F\cap\mathcal A^K$, even though we do not presume the whole assigned interval is a word of the original factorial language. In a cyclic no-break cluster the same proof is applied after periodically lifting all starts and labels, as every cyclic gap is within the bound.

For an assigned interval of length $\ell$, segment it into disjoint length-$K$ blocks plus a remainder of length less than $K$. Its number of possible label words is at most
$$
              |\mathcal A|^{K-1}p_K^{\lfloor \ell/K\rfloor}
                    \le C_K e^{h_K\ell}.
$$
The same count applies to any fixed length-$m$ linearization of the full cyclic no-break case. The word language may have infinite memory: no concatenation property of its finite words has been used.

## 2. Overlap between clusters: exact coefficient control and trimming

Use the exact inclusion-exclusion polynomial over categorical labels. Every compatible intersection assigns each date just once (incompatible label assignments give zero). Group terms by the specified cluster intervals and their labels, enforcing label agreement on any overlap between intervals. The endpoint starts of each cluster are fixed. Within each cluster the permissible starts form a fixed increasing list of locations at which the assigned length-$r$ word belongs to $\mathcal L_r$. The signed chain recurrence of the all-cyclic union theorem now uses the predecessor condition $x_i-x_t\le r-K+1$ instead of $x_i-x_t<r$. The predecessor indices remain a contiguous suffix. The cumulative coefficients are again in $\{0,-1\}$, so the absolute coefficient of each linear cluster is at most one. Once interval labels and endpoints are fixed, consistency across the overlaps no longer depends on the internal start choices; the breaks are determined by the endpoint start distances. Thus the product of cluster coefficients is still exact, up to the union's one common sign. No multiplication of duplicate mark values is introduced by this grouping. In the full cyclic no-break case, fixing the smallest selected start and imposing the wrap condition via a suffix gives the same absolute coefficient bound $m$, independent of the number of overlaps.

Here is the precise operator calendar for the break case. For successive clusters $i,i+1$, let $d_i$ be the gap from the last start of cluster $i$ to the first start of cluster $i+1$. The last date of the former is its last start plus $r-1$. Thus if they overlap, their shared interval has length
$$
                  o_i=\max(0,r-d_i)\le K-2.
$$
Write the full assigned length of cluster $i$ as $\ell_i\ge r$. The next cluster begins at offset at least $\ell_i-(K-2)$ from its beginning. Since $\ell_i\ge r>2K$, non-neighbor clusters in the unwrapped calendar cannot intersect: the second succeeding interval begins at least $\ell_i+\ell_{i+1}-2(K-2)>\ell_i$ dates later. This also applies cyclically by repeating the unwrapped list. When there are just two clusters, possible overlap on both sides is at disjoint ends because each length is larger than $2(K-2)$. When there is one cluster with a break at its wrap gap $d_1$, its unwrapped covered length is $\ell_1=m+r-d_1$; if $d_1<r$ the interval repeats only its first/last $o_1$ dates on the circle. The assigned labels there agree by categorical compatibility. When $d_1\ge r$ there is an actual gap of length $d_1-r$ instead. This accounts also for $r=m$.

In the break case assign each shared date to the preceding cluster by trimming the first $o_{i-1}$ dates of cluster $i$ (with indices cyclic). The remaining contiguous labeled words are mutually disjoint and enumerate exactly the marked union of the circle, with unmarked gaps of length $\max(0,d_i-r)$ between them. The case of a one-cluster self-overlap is included: trimming its initial repeated dates leaves a single full circular calendar of length $m$. Every trimmed cluster length $\ell_i'=\ell_i-o_{i-1}$ is at least $r-(K-2)>0$. The exact chronological operator product for the compatible polynomial monomial is therefore the product of the trimmed cluster words and unmarked powers; no operator for an overlapping date occurs twice.

## 3. Entropy budget and unmodified graph trace

Apply the actual uniform chronological operator attenuation (1) of the all-cyclic union theorem with the chosen $c<c_*$. Taking one unmarked step in nuclear norm if there is one, otherwise one marked step in nuclear norm and its remaining contiguous cluster word in operator norm, gives an absolute trace bound
$$
       CN(CN)^k\exp\!\left[-c\sum_i\ell_i'\right]
       \le CN(C_K' N)^k\exp\!\left[-c\sum_i\ell_i\right].
$$
The inequality uses at most $K-2$ trimmed dates per cluster. Multiplying by the permitted label-word counts and the absolute coefficient bound of Section 2 yields $CN(C_K''N)^k e^{-(c-h_K)kr}$. Each cluster is specified by its beginning date on the circle and its unwrapped length, at most $m+K-2$ (a linear cluster with a wrap break may be slightly longer than $m$); hence there are at most $(C_Km^2)^k$ enumerations of $k$ intervals. Consequently the entire break-case expansion is bounded by the geometric series
$$
          CN\sum_{k\ge1}
                 \left(C_K''' N m^2e^{-(c-h_K)r}\right)^k
                     =O(N^{-A})
$$
when $C_A$ is chosen sufficiently large. Constants can depend on the fixed $K$ and entropy margin but not the number of clusters, language restriction or dimension. For a full cyclic no-break cluster, use at most $C_K e^{h_Km}$ assigned words, coefficient at most $m$, and take one marked step in nuclear norm and the rest in operator norm. This gives $O(N^2 m e^{-(c-h_K)m})$, exponentially small.

Finally the exact union polynomial in the actual corrected graph trace, including all overlaps, is the very same polynomial as in the previous all-cyclic union theorem. The algebraic grouping above merely changes how it is summed. The common graph factor is unchanged and the original Fourier truncations may be removed by the whole-polynomial categorical product $\ell^1$ telescope of that theorem: the true probability lies in $[0,1]$, the truncated union differs superexponentially, and the original vertical/geometric factor can be removed at cost $O(.54^m)$ after summing the polynomial. This yields the original explicit TRACE-765 rooted coefficient and the stated signed bound. No sharp indicator, implicit W6, full high-entropy residual or BGS conclusion is inferred.
