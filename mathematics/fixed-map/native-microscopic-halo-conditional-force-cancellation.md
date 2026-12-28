# Force-resolved total-variation cancellation after revealing almost all raw native positions

**Companion to syndetic unequal-occupation compensation, exact source `b07187312a8fb4eb96bb969e8493e68f0cf81b16bbad0bd364395a8643d8135f`.** There are two separate statements: a general relative path-fibre theorem, valid for arbitrary exterior positive/conjugate paths, and an absolute-total-variation theorem on the native syndetic collection. Neither is an assertion about all complete native force fibres outside that collection.

## Local conditional estimate at the actual position kernel

Let the physical one-step kernel be $U$, $P_{ij}=|U_{ij}|^2$. Suppose $|NP^g_{pq}-1|\le\epsilon<1/2$ at some fixed integer $g\ge2$ (actual TRACE473/FM021). At isolated selected dates $j$ the center labels $x_j=a_j,y_j=b_j$ are revealed. On all $2g$ **interior halo** dates $j-g,\ldots,j-1,j+1,\ldots,j+g$ the two words are required to agree; their labels can vary freely. The boundary labels at $j-(g+1),j+(g+1)$ are also common, revealed, and denoted $p,q$. Apart from these slots the two words can be arbitrary, not necessarily common. Selected centers are separated by at least $2(g+1)$ cyclically, so halos have disjoint free variables (shared *fixed* boundary labels are allowed). Reveal every other label of both words. This fixes a record $R$, including the two center labels at every selected date, and leaves no constraint on the hidden common-label choices. A bounded predicate of this record can be arbitrary; no Fourier/Wiener bound is required.

Summing the exact physical path over the two free halos at one center gives
$$ H_{ab}(p,q)=
   \Big(\sum_u P^g_{pu} U_{u,a}\bar U_{u,b}\Big)
   \Big(\sum_v U_{a,v}\bar U_{b,v} P^g_{vq}\Big). $$
The corresponding *actual* total of the absolute path weights is obtained by taking absolute values **inside** both sums. For $a\ne b$ the flat $1/N$ part of each signed endpoint sum is zero by unitarity, so its modulus is bounded by $\epsilon/N$ times the sum of the endpoint magnitudes. Its positive partner is at least $(1-\epsilon)/N$ times the same magnitude sum. Hence at every record, counting $s(R)$ selected centers with $a_j\ne b_j$,
$$
  |Z(R)|\le [\epsilon/(1-\epsilon)]^{2s(R)} A(R),
  \qquad A(R)=\sum_{(x,y):\,\operatorname{rec}(x,y)=R}|f(x)\bar f(y)|.
  \tag{1}
$$
This remains true if one of the absolute leg sums vanishes (both contributions are zero); unchanged centers cost no factor. Cyclic seams and noncommon exterior labels leave a fixed complex prefactor whose modulus is identical in signed and positive comparisons. The same proof gives one power per eligible *one-sided* freely common buffer. The record may be coarsened in any way on which a minimum number of changed centers is guaranteed. In particular this is a relative conditional estimate for every raw center alphabet and frozen exterior, not merely a bound on the final scalar trace or on a force-character transform.

## Exponential absolute TV, with microscopic opposite signs still present

Fix any $\eta>0$. Use the companion's actual compulsory-active/calendar families and the same $L$ (at least one swap in every $L$ ordinary pairs), $B\asymp m$ main blocks and $R_0+1\asymp m/\log N$ mandatory disjoint-label anchors. Choose the integer $g$ sufficiently large in terms of $L$, and then enlarge the companion's constant grid spacing $D$ so that $D\ge2(g+1)$ and $2g/D<\eta/2$. This only changes its fixed constants. All primitive/clean/deck, extensive syndetic support, large modular total force and histogram inequalities still hold. The raw ungated union is exactly the same selection rule with enlarged spacing; denote its signed measure by $\mu$. The original positive-dominant microphase-restricted family and its complement are denoted $\mu_+,\mu_-$.

As record retain (i) every center label in both colors, including those unchanged, and (ii) every other physical label outside the deterministic free halos. This reveals both words on $\ge (1-\eta)m$ times (there are at most $m/D$ selected centers). Even the complete difference word on **all** dates, its force $r$, and the full occupation *difference* vector can be reconstructed from the centers alone, since the two words are equal elsewhere. Consequently these may be included in the record exactly. Individual full occupancy histograms, as opposed to their difference, are not asserted measurable because the forgotten common positions can alter each.

We claim that the sum of the absolute actual signed weights over the entire record space satisfies
$$
     \|\mu\|_{\rm TV,count} := \sum_R |Z(R)| \le e^{-c m}.                 \tag{2}
$$
Thus the absolute signed subtotal remains exponentially small for **any** joint test bounded by one on the entire record, including nonproduct, nonlinear and adaptively chosen tests on the exact force, histogram difference, or almost all raw positions. This is stronger than pointwise per-force, normalized mean-square, or bounded-complexity tests. The basic absolute mass input for (1) here is
$$
 \sum_R A(R)\le(1+\epsilon)^{2n_c}(2^L)^B 2^{R_0+1},\qquad
 n_c\le(2L+8)B,                                                         \tag{3}
$$
where $n_c$ is the actual number of scheduled centers. To check (3), replace each $P^g$ attachment in the *positive* unrevealed total by the entrywise upper bound $(1+\epsilon)J$. At evaluated and unevaluated ordinary/anchor centers the resulting fixed-endpoint factors are independent of exterior boundary values. All exterior segments, when their labels and fixed endpoints are now summed, are positive Markov links $P^k$ (if $k=0$, the endpoints coincide). There is one such segment between consecutive centers and $\sum_{p,q}(P^k)_{pq}=N$, allocating back one $N$ per center. Before this allocation the two attachments supplied $N^{-2}$ per center, so the resulting normalization is exactly the *one* flat $N^{-1}$ per center of the companion's integrated pair/anchor absolute bounds, not $N^{-2}$ or an extra factor of $N$. Equivalently, concatenate the $J$ links and unobserved positive exterior segments using $JP^kJ=J$. Each main block costs at most $2^L$, even after restricting to at least one exchange, and each true anchor at most 2. This proves (3) without assuming an upper bound on the total variation of the unconstrained raw trace on other histories.

Every realization here has $s(R)\ge2B$ changed centers from the compulsory true swaps alone. Equations (1) and (3) give (2) after selecting the fixed $g$ with $[\epsilon/(1-\epsilon)]^4(1+\epsilon)^{2(2L+8)}2^{L+2}<e^{-1}$. Enlarging $D$ also retains the companion's genuine-bridge matched positive lower bound $\mu_+(1)\ge e^{c'm}$. The single step kernel, physical time and projectors are never replaced in the observable.

On the exact same microscopic record space this yields the more precise **within-record** phase compensation
$$
 \sum_R |Z_+(R)+Z_-(R)|\le e^{-cm},\qquad
 \sum_R\min(|Z_+(R)|,|Z_-(R)|)\ge e^{c'm}-e^{-cm}.                     \tag{4}
$$
Indeed $|Z_-(R)|\ge|Z_+(R)|-|Z(R)|$ and $\sum_R|Z_+(R)|\ge|\mu_+(1)|$. Per-record projections may be complex and need not themselves be positive. Equation (4) makes no such assumption. In particular (2),(4) still hold on grouping by the complete force vector or by any coarser deterministic readout of the record, with the same argument and the same scalar lower bound. This is a true extensive compensation **after resolving all forces and all recorded outside labels**; a test that probes the forgotten $O(g)$-neighbor contexts of changed dates can distinguish the exponentially large opposite signed sectors. It neither evaluates absolute signed weights of entire force fibres with all other histories added, nor controls any new piece of the native Sine2 limit beyond this explicitly prescribed family.
