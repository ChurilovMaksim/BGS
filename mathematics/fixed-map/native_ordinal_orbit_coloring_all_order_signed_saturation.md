# Exponentially sparse negative interference at every order of the native W6 expansion

**What is evaluated.** For the fixed literal coupling, all odd dimensions and the whole band of integers $N<m<2N$ simultaneously, there is one deterministic coloring of geometric orbits for which true unmatched interference cancels the true hard-matched mass, separately in *every* color profile and for every order $r$ with $\log(2r)=o(N)$. This includes the actual pair moment $r=1$ at every clock. The color-multiset predicate is an unweighted indicator on original tuples, not an ensemble, a trace-replacing variable, or a complex sign assigned to the tuple. It occupies an exponentially small fraction of the raw absolute product mass. The coloring uses the **ordinal order of the genuine W6 phase angles** and their moduli, not a phase-blind symbolic orbit type; it does not calculate the unfiltered distinct-orbit remainder. All results are deterministic existence and construction, not efficient evaluation claims.

## 1. Statement

For odd $N$, fix $\tau=10^{-80}$, the original zero characteristic, and the band $N<m<2N$. For every true geometric orbit $\gamma$ of period $d\mid m$, put $z_{m\gamma}=d\beta_{N,m,\gamma}$, where $\beta$ is the actual W6 rooted coefficient, constant on rotations, in a fixed W6 phase convention. Write
$$ S_m=\sum_\gamma z_{m\gamma},\qquad A_m=\sum_\gamma |z_{m\gamma}|^2,\qquad B_m=\sum_\gamma |z_{m\gamma}|. $$
A common phase convention has no effect on any evaluated subtotal; if desired a deterministic cut for phase ordering can be anchored to a nonzero phasor. The trace formula gives $|S_m|=|\operatorname{Tr}U_N^m|\le N$. The native modulus, diagonal and small-atom estimates in `native_true_all_order_permutation_matching_cooling_and_negative_unmatched_saturation.md`, §1, give $A_m=m(1+O(e^{-c m}))$ and $|z_{m\gamma}|\le C d\,5^{-m/2}\le C m5^{-m/2}$, including all proper repeats. Orbit counts of exact period $d$ are at most $C\lambda^d/d$, $\lambda=3+2\sqrt2$, by the topological conjugacy and $|\det(L^d-I)|\le C\lambda^d$. In particular $B_m\ge\sqrt{A_m}$. No upper bound sharp enough for an unsigned triangle estimate is assumed on $B_m$.

There are constants $\kappa,c>0$ such that with $K=\lceil e^{\kappa N}\rceil$, a **single** coloring $\chi_N(\gamma)\in\{1,\ldots,K\}$ of all geometric orbits occurring anywhere in the band satisfies the following uniformly in $m$. Let $S_{mc},A_{mc},B_{mc}$ denote the respective sums restricted to color $c$ (when $c$ is used as a color index it is not the decay exponent). Color phases are never rerandomized, even on an orbit occurring at more than one clock. Then
$$
 \max_j K|S_{mj}-S_m/K|+\max_j K|B_{mj}-B_m/K|=O(e^{-cN}),\qquad
 \max_j |K A_{mj}/A_m-1|=O(e^{-cN}).                             \tag{1}
$$
Indeed the first comparison holds for all bounded-variation angular tests: for $z\ne0$ multiply $|z|$ by $f(\arg z)$ in place of its original phase, where $\|f\|_\infty+\operatorname{Var}_{[0,2\pi]}f\le1$, using a single fixed convention at the cut. In particular every single phase arc is balanced to this additive precision, uniformly in its endpoints. This is stronger than merely annihilating the finitely many sums $S_m$.

For an ordered balanced $r$-by-$r$ tuple of roots, match the **multisets** of its colors on the two shores, counting the tuple only once. For a profile $\mathbf n=(n_1,\ldots,n_K)$ with $\sum n_j=r$, require both color multisets to have precisely this profile. Denote the actual signed subtotal on the profile by $T_{m,\mathbf n}$, the true hard geometric-multiset-matching part by $M_{m,\mathbf n}$, and their difference by $R_{m,\mathbf n}$. All roots are summed, including rotations, repetitions and proper periods. For $r\ge1$, $\log(2r)=o(N)$, uniformly over *all* profiles and clocks,
$$
 \begin{split}
 M_{m,\mathbf n}&=(1+o(1))\,r! A_m^r\,\frac{r!}{\prod_j n_j!}K^{-r},\\
 0\le T_{m,\mathbf n}&\le e^{-cNr}M_{m,\mathbf n},\qquad
 R_{m,\mathbf n}=-M_{m,\mathbf n}+T_{m,\mathbf n}.                 \tag{2}
 \end{split}
$$
The signed remainder on that profile is thus negative for all sufficiently large $N$, regardless of the native trace. This simultaneous *relative* statement survives arbitrary unions of profiles without multiplying the error by their number. Summing all profiles gives $R=-(1+o(1))r!m^r$. In contrast to the unrestricted large-order dimension bound in the cited antecedent, no lower bound $r\gtrsim N^2/m$ is needed here, but the colors are essential. Under independently sampled raw absolute roots on both shores with probabilities proportional to $|\beta|$, the fraction with matching color multisets is
$$ (1+o(1))\,r!/K^r.                                                \tag{3} $$
This is a deterministic statement about a ratio of total absolute masses, not an independence assumption about physical phases.

In particular for **any** nonempty subset $J$ of colors, the pair subtotal from distinct geometric orbits having the *same* color in $J$ is
$$ -\big(1+O(e^{-cN})\big)\, A_m |J|/K .                           \tag{4} $$
For all colors this is $-A_m+O(e^{-cN})$ even in absolute error, by (1) and $|S_m|\le N$. The canonical $N^{-2}$-weighted sum of this raw distinct-geometric sector therefore tends to **$-4$** because $\int t w(t)\,dt=4$. A preset $\lfloor K/3\rfloor$ of the colors gives $-4/3$ as a *selected subtotal only*; choosing half gives $-2$, for example. This tunability shows why matching a constant on a restricted signed family cannot settle the full canonical question.

## 2. A constructive simultaneous balance

If $d=m$ or $d=m/2$ call the occurrence of $\gamma$ at clock $m$ its owner. An orbit can have at most one owner among $N<m<2N$: the two possible period ranges $(N,2N)$ and $(N/2,N)$ are disjoint, and the clock is determined by $d$ within either range. Nonowner occurrences have $d\le m/3$, irrespective of whether that orbit was assigned a color elsewhere. At one clock their total absolute mass is bounded by
$$ E_m\le C5^{-m/2}\sum_{d\mid m,\ d\le m/3}\lambda^d
       \le C e^{-\eta m},\qquad \eta=\tfrac12\log 5-\tfrac13\log\lambda>0 . \tag{5} $$
Here the factor $d$ in $z$ cancels the orbit-count denominator, and the sum over all integers up to $m/3$ is geometric. Double repeats cannot simply be put in this error. Choose, for example, $\kappa=\eta/16$, $\epsilon=e^{-\kappa N}$ and $q=e^{-\epsilon}$. Take $Z_m=Cm5^{-m/2}$ dominating the largest coefficient. All finite choices can instead use the actual largest modulus. Divide the nonzero owner moduli into bins $(q t_i,t_i]$, $t_i=Z_m q^i$, $i\ge0$. Every nonzero owner belongs to precisely one bin; the sum of *all* bin ceilings is $Z_m/(1-q)$, regardless of how many tiny coefficients occur. Zero coefficients may receive any fixed color.

For each owner list in a modulus bin, put the orbits in increasing argument order, with deterministic tie breaking. Read all orbits once in that order. Assign the next modulus to a color of least accumulated **positive** mass in this bin (ties by increasing color index). For every prefix and every color the absolute deviation from the prefix mean per color is at most $t_i$: initially zero, and adding a number $\le t_i$ to a least-loaded color keeps the difference of largest and smallest loads at most $t_i$. This uses no coherent sums, trace estimates or selected test functions in choosing the color. An orbit with no owner anywhere receives any deterministic color. These instructions define one coloring of the physical orbits and do not split any atom.

If $d_h$ is the discrepancy of cumulative mass in a prefix, the discrepancy for a tested sum in one bin is $d_H f_H+\sum_{h<H}d_h(f_h-f_{h+1})$. Repeated angles do not add variation. Therefore the discrepancy for a single color on any bounded-variation angular test is at most $t_i(\|f\|_\infty+\operatorname{Var}f)$. Sum the geometric ceilings and add all nonowners irrespective of their assigned colors: the error is at most $C (Z_m/\epsilon+E_m)(\|f\|_\infty+\operatorname{Var}f)$. At the chosen $K,\epsilon$, its product with $K$ decays exponentially. This proves the first part of (1), including $f=1$ and $f=e^{i\theta}$ after harmless rescaling.

For squares, write $L_i,L_{ij}$ for the absolute masses in a bin and in its color $j$, and $Q_i,Q_{ij}$ for the corresponding sums of squares. Because every modulus lies in $(qt_i,t_i]$, $qt_iL_{ij}\le Q_{ij}\le t_iL_{ij}$ and $qt_iL_i\le Q_i\le t_iL_i$. Using $|L_{ij}-L_i/K|\le t_i$ gives
$$ |Q_{ij}-Q_i/K|\le (q^{-1}-1) Q_i/K+t_i^2. $$
Nonowner squares have total at most $Z_m E_m$. Since $\sum t_i^2=Z_m^2/(1-q^2)$, one obtains
$$ |A_{mj}-A_m/K|\le C\epsilon A_m/K+C Z_m^2/\epsilon+C Z_m E_m . $$
With $A_m\asymp m$ this proves the second claim of (1). The argument is insensitive to an arbitrary choice of phase cut and deterministic geometric tie breaks; the *specific partition* need not be invariant under changing them.

## 3. Exact profile calculus and an adversarial control

Write $s_j=S_{mj}$, $a_j=A_{mj}$. For a single color define $M_{j,k}$ as the once-counted hard geometric matched mass on $k$ slots per shore, with $M_{j,0}=1$. For $k\ge1$ sample $k$ independent orbit labels with probabilities $p_\gamma=|z_{m\gamma}|^2/a_j$ in that color and let $h_\gamma$ be their occupancies. Counting the distinct orders of a fixed multiset on the negative shore yields the exact identity
$$ M_{j,k}= k!a_j^k\,\mathbb E\left[(\prod_\gamma h_\gamma!)^{-1}\right]. $$
It lies between $k!a_j^k(1-\binom{k}{2}\max p_\gamma)$ and $k!a_j^k$. All $a_j$ are uniformly positive for large $N$ by (1), and $\max_{j,\gamma}p_\gamma\le C KZ_m^2/A_m\le e^{-c_1 N}$. Choices of the color slots on both shores give
$$ T_{m,\mathbf n}=\binom r{\mathbf n}^2\prod_j |s_j|^{2n_j},\qquad
 M_{m,\mathbf n}=\binom r{\mathbf n}^2\prod_j M_{j,n_j}. $$
Products of all expectation factors are $1+O(r^2 e^{-c_1N})$, by a union bound, even if all slots are in one color. Products of $a_j^{n_j}/(A_m/K)^{n_j}$ are $1+O(r e^{-c_2N})$. Finally (1) gives $|s_j|^2/a_j\le C N^2/(K A_m)\le e^{-c_3N}$ since $|S_m|\le N$. Substitution proves the uniform (2), decreasing $c_3$ once to absorb the harmless multiplicative factor. The case $r=1$ directly gives (4); for all colors, $\sum_j |s_j|^2=|S_m|^2/K+\sum_j|s_j-S_m/K|^2=O(e^{-cN})$.

For (3) let $v_j=B_{mj}/B_m$. Under the product of absolute root weights the probability in question is $\sum_{|\mathbf n|=r}\binom r{\mathbf n}^2\prod v_j^{2 n_j}$. Repeat the once-counted identity above with weights $v_j^2$, not $v_j$: it equals $r!(\sum v_j^2)^r$ times a correction between $1-\binom r2\max v_j^2/(\sum v_j^2)$ and one. Since $B_m\ge\sqrt{A_m}$, (1) gives $v_j=K^{-1}(1+O(e^{-cN}))$ uniformly and the maximum rescaled square is $O(K^{-1})$. Both corrections tend to zero uniformly for $\log(2r)=o(N)$. This proves (3).

The phase-order input must not be discarded. For example take $K$ even colors with the same $H\ge2$ atoms of equal modulus in each color and equal moduli in the entire problem. Giving every atom in half the colors phase $0$ and all the rest phase $\pi$ has global sum zero and within-color distinctly paired signed sum $K H(H-1)>0$. Giving half the atoms of each even-sized color phase $0$ and the other half phase $\pi$ has the identical global sum and modulus data, but its within-color distinctly paired sum is $-KH$. These are finite control arrays, not claims about the physical map. No phase-blind fixed partition, local Markov name test, model of random orbit phases, or unfiltered pin follows from our construction. The aggregate outside the color-multiset predicate is the remaining coherent problem.
