# Signed, quantitative half-filling certificates at the literal kick

**BGS-TRACE-464 (scoped).**

For odd prime \(p\) and \(m=(p-1)/2\), let
\[
  \mathcal C_{p,m}(\tau)
  =\sum_{\substack{x,y\ \mathrm{rooted\ cyclic\ words}\\
                   x,y\ \mathrm{simple},\ \operatorname{ran}x\cap\operatorname{ran}y=\varnothing}}
       \prod_{i\bmod m} U_{x_i,x_{i+1}}(\tau)\,
                    \overline{U_{y_i,y_{i+1}}(\tau)},\qquad
       U(\tau)=e^{ip\tau A_p}M_p .
\]
This is the actual **unnormalized coherent subtotal in** \(|\operatorname{Tr}U^m|^2\), not the square of a subtotal or a phase-averaged quantity. It equals \(p^{-m}S_{\max}(p\tau)\) in the normalization of [the prime unit-charge theorem](physical_native_prime_unit_charge_nonvanishing.md). Exchange of \(x,y\) makes it real.

At the **literal** \(\tau=10^{-80}\), the following endpoints are certified rational bounds, rounded outwards:

| \(p\) | \(m\) | Lower bound for \(\mathcal C_{p,m}(10^{-80})\) | Upper bound |
|---:|---:|---:|---:|
| 13 | 6 | \(-0.267660179431100908\) | \(-0.267660179431100907\) |
| 17 | 8 | \(-0.022757786855457150\) | \(-0.022757786855457149\) |
| 19 | 9 | \(0.004307075012670187\) | \(0.004307075012670188\) |
| 23 | 11 | \(0.011317447991843642\) | \(0.011317447991843643\) |

In particular the sector can be negative, and the two positive examples are bounded strictly away from zero at their stated dimensions. These are finite signed certificates, not a claim about a growing-dimension bound, the net contribution of other sectors, or the full form factor.

## 1. Free translation with the omitted site as anchor

The bare entries have the phase \(p^{-1/2}\zeta^{-\bar8(3x^2-2xy+3y^2)}\), where \(\zeta=e^{2\pi i/p}\); a common phase factor cancels between the two words. Write \(Q(x)\) for the phase exponent of a closed word. The same completed-square shift as in the unit-charge theorem gives
\[
 Q(x+u)-Q(y+u)=Q(x)-Q(y)-u\left(\sum_i x_i-\sum_i y_i\right)\quad(\bmod p).
\]
Simultaneous translations act freely, and there is exactly one omitted site because \(2m=p-1\). Anchor that site at zero. Summing the translation orbit is zero unless the barycentres agree, and contributes a factor \(p\) otherwise. At this anchor the occupied sets are ordered complementary \(m\)-subsets \(A,B=\mathbb F_p^\ast\setminus A\), and \(\sum A+\sum B=0\). Thus equal barycentres are equivalent to \(\sum A=0\). If \(N_d\) counts rooted pairs in this anchored balanced quotient with action difference \(d\), then
\[
           \mathcal C_{p,m}(0)=p^{1-m}\sum_{d\bmod p}N_d\,\zeta^d. \tag{1}
\]
As an independent check, the number of admissible first sets is
\(\big[\binom{p-1}{m}+(p-1)(-1)^m\big]/p\).
Indeed the size-\(j\) subsets of \(\mathbb F_p\) have uniformly distributed sums for \(1\le j<p\) by translation. The number of their zero-sum subsets containing 0 is the preceding zero-sum count for size \(j-1\) excluding 0. This gives the formula recursively. The total rooted count in (1) is the displayed set count times \((m!)^2\).

## 2. Exact cycles, not Monte Carlo

For each set \(A\), anchor the first position of a cyclic ordering at its least label. There are exactly \(m\) distinct rotations, all with the same action, so this fixes the root without identifying orientations. The phase action reduces to
\[
              Q(x)=\bar4\sum_i x_i x_{i+1}-3\bar4\sum_{a\in A}a^2
                     \quad(\bmod p).
\]
Let \(H_{S,y}\) count anchored paths as an action histogram modulo \(p\), using edge weights \(\bar4uv\), where the visited non-anchor set is \(S\) and the last site is \(y\in S\). For anchor \(a_0\) the initial histogram is a point mass at \(\bar4 a_0 y\), and
\[
 H_{S,y}(e)=\sum_{v\in S\setminus\{y\}}
              H_{S\setminus\{y\},v}(e-\bar4vy).
\]
At the full subset, shift each last-site histogram by its closing edge \(\bar4y a_0\), sum, and apply the constant diagonal shift. The resulting integer histogram \(H_A\) has mass \((m-1)!\). For the complementary \(B\), the histogram of difference actions is \(\sum_t H_A(t)H_B(t-d)\). Restoring both roots multiplies it by \(m^2\).

Dilation \(A\mapsto uA\) acts by scaling the exponent by \(u^2\). It may move the chosen least-site anchor, which does not matter because each cyclic order has exactly one such anchor. Thus it suffices to do the Held–Karp recurrence at one representative per dilation orbit; the replay accounts for every distinct image exactly once and tests consistency for nontrivial stabilizers. It packs a histogram into one nonnegative integer, using residue digits of fixed bit width \(\operatorname{bitlength}((m-1)!)\). Since every intermediate count and the total final histogram mass are at most \((m-1)!\), additions cause no carries between digits. Each edge shift is a cyclic rotation of those digits. This changes neither the recurrence nor its normalization.

For an independent check at \(p=13\), the replay directly enumerates every anchored Hamilton cycle on every eligible set and computes the pair histogram without dilation. At each of the larger moduli it also enumerates the complete anchored cycle list on one actual full-sized representative, including \(10!=3\,628\,800\) cycles at \(p=23\), using the original edge action.

Dilation implies that \(N_d\) is constant within each nonzero square class; exchanging the two words gives \(N_{-d}=N_d\). For the entries below, \(n_R,n_D\) mean **per individual exponent** in the respective classes.

| \(p\) | Admissible first sets | Dilation orbits | \(N_0\) | \(n_R\) | \(n_D\) |
|---:|---:|---:|---:|---:|---:|
| 13 | 72 | 9 | 2,817,504 | 2,864,160 | 2,887,056 |
| 17 | 758 | 53 | 72,482,213,888 | 72,486,533,120 | 72,488,492,544 |
| 19 | 2,558 | 145 | 17,728,610,661,360 | 17,728,537,511,880 | 17,728,537,511,880 |
| 23 | 30,670 | 1,395 | 2,124,699,265,201,447,616 | 2,124,698,796,359,061,472 | 2,124,698,796,359,061,472 |

## 3. Exact bare values and transfer to the true matrix

For \(p\equiv3\pmod4\), exchanging words equates the two nonzero classes, and the cyclotomic sum in (1) is \(N_0-n_R\). For \(p\equiv1\pmod4\), it is \(N_0-(n_R+n_D)/2+(n_R-n_D)\sqrt p/2\). The replay independently fixes the sign convention of the Gauss sum: it is real by conjugation symmetry, its absolute square is \(p\) by the invertible substitution \((x,y)\mapsto(x-y,x+y)\) in the square of \(\sum_x\zeta^{x^2}\), and rational alternating cosine bounds give a positive lower bound at \(p=13,17\). The latter use rational Machin enclosures for \(\pi\) from the two alternating arctangent series; no numerical root approximation enters. Inserting the integer counts gives
\[
\begin{array}{c|c}
 p&\mathcal C_{p,(p-1)/2}(0)\\ \hline
 13&(-116208-22896\sqrt{13})/(2\cdot13^5)\\
 17&(-10597888-1959424\sqrt{17})/(2\cdot17^7)\\
 19&73149480/19^8\\
 23&468842386144/23^{10}.
\end{array}
\]

The native generator is Hermitian. Its diagonal has absolute value at most
\(1+4/10+4/100+1/10=77/50\) since \(0\le r(q)\le4\), and each of the only two off-diagonals has magnitude at most \(4/200=1/50\). Thus \(\|A_p\|\le79/50<2\) by the absolute row sum. The spectral theorem gives
\[
 |\sqrt p\, (U(10^{-80})-M_p)_{xy}|\le\sqrt p\,p\,10^{-80}\|A_p\|
           <\epsilon_p:=2p^2\,10^{-80}.
\]
After scaling each factor by \(\sqrt p\), the bare entries have modulus one and the true ones have modulus at most \(1+\epsilon_p\). Telescoping any ordered pair of products, including conjugate factors, bounds its change by \(2m\epsilon_p(1+\epsilon_p)^{2m-1}\). At these dimensions \((1+\epsilon_p)^{2m-1}<2\) by the binomial sum bound \((1-(2m-1)\epsilon_p)^{-1}\). There are exactly \((p)_{2m}=p!\) rooted disjoint simple pairs, and the bare barycentre filter is **not** applied to the perturbation. Therefore
\[
         |\mathcal C_{p,m}(10^{-80})-\mathcal C_{p,m}(0)|
                      <4m\,p!\,\epsilon_p/p^m < 10^{-67}.
\]
The replay uses this rational bound, checks the endpoints of its rational square-root intervals by squaring, and rounds the final intervals outwards. No continuity argument lacking a quantitative error, and no algebraic nonannihilation theorem alone, is used to infer a sign.

[Exact replay](../../computations/verification/replay_native_half_filling_intensity.py) · [Receipt](../../evidence/executions/20261211/native-coherent-arithmetic/native_half_filling_intensity_receipt.json)
