# A predetermined negative order-one pulse of the central unmarked flight hinge on each clock parity

Keep the literal unheated FM001 map, $\tau=10^{-80}$, true zero external character on both W6 shores, $N=41^n$, $5N/4\le m\le7N/4$, $k=\lfloor m/2\rfloor$. We evaluate the **entire central block at slip one of the original once-counted flight union’s hinge expansion**, not merely one prescribed flags matrix entry. The unknown complementary slips and noncentral dates are *not* subtracted from the full union by this result. This distinction is essential even when the central contribution has a definite sign.

Use $X_*=(1/2,1/2)$ and its actual least fixed-point multiplier $\Lambda=J^u F(X_*)$ from bdfc585e. Put $H=\log(3+2\sqrt2)$, $\mathcal I=[(\log N)/(2H),2(\log N)/H]\cap\mathbb Z$,
$$
 T=\lceil\log_\Lambda N\rceil+1,\quad \kappa=N\Lambda^{-T},\quad
 e=\begin{cases}0&m\text{ odd},\\1&m\text{ even},\end{cases}\qquad
 j=2T+e-1,\quad l=(m+j)/2.                                                    \tag{1}
$$
This integer threshold is fixed *in advance* by the native multiplier, dimension and clock parity, never by the signs of the measured answers. Let $a_{N,d}$ be the true profile in 65ef97c7 (1)–(2) and put
$$
  C_{N,m}=-m^2\sum_{r,s\in\mathcal I}(r+s-j)_+
                           a_{N,1}(r)\overline{a_{N,1}(s)} .                   \tag{2}
$$
This is the contribution of the indicated labels to the genuine unmarked hinge, with its original inclusion–exclusion sign and $m^2$ placements. Equivalently replace each product by the physical signed two-flag value $B_m(1;r,s)$ with starts $(0,0),(k,k+1)$ and lengths $k+r,m-k+s-1$; the exponentially small per-entry difference after polynomial weighting/placements does not change the estimates. The distinct-primitive corrections at these two original large flags are exponentially small as well. We do not claim a new Boolean identity for a truncated register; (2) is a subtotal *in the unmarked expansion*.

On the two true stable hard intervals $I_s=I_s(X_*;c_1)$ let $[-a_-,a_+]$ be the **full** true unstable outer interval at the same fixed point, $c_1=(1-(3+2\sqrt2)^{-1})^{-1}$. In the unit-unstable, dual-stable gauge define, at the common actual sign $\epsilon=\pm1$,
$$
 P(v)=\int_{-a_-}^{a_+}\int_{I_s}
                  e^{2\pi i\epsilon(1-\Lambda^{-1})vuw}\,dw\,du,\quad
 A=P(0),\quad
 S_e(\kappa)=\sum_{q\in\mathbb Z} P(\kappa\Lambda^q)
                  \overline{P(\kappa\Lambda^{-e-q})}.                           \tag{3}
$$
Both $S_e$ are real continuous functions on $[\Lambda^{-2},\Lambda^{-1}]$ (absolute and uniform convergence); no replacement of the true sign endpoints by symmetric ones is made. Uniformly at the two *prescribed* moving half-thresholds (1) and over all clocks,
$$
 \frac{N^2}{m^2} C_{N,m}
      =-\frac{\kappa^2}{\Lambda^{1+e}}S_e(\kappa)+O(N^{-\eta_\tau}),\qquad
            \Re C_{N,m}<-10^{-4}                                                \tag{4}
$$
for some fixed $\eta_\tau>0$ and all sufficiently large $n$. The convergence need not be visible at accessible dimensions. For either chosen parity, the limiting empirical response over native $n$ is the image of $d\kappa/(\kappa\log\Lambda)$ on this same interval by the first displayed profile in (4), for the $N^2/m^2$-normalized quantity. This last assertion does not need nonconstancy of that image. Thus on the **same fixed-$d$ central block** for which 226ed1d8 gives power cancellation at the exact half ($j=0,1$), shifting the threshold by only an explicitly prescribed logarithmic number of dates gives a real negative signal of order one at every large level and both clock parities. The all-slips unmarked excursion from bdfc585e had an unknown logarithmic offset and only an unspecified power lower bound; (4) has sharper magnitude and known offset but does *not* apply to the full union.

## 1. Two real calendar differences force an actual anti-diagonal

We recall the precise parts of the precursor theorems used here. On $\mathcal I^2$ the true $N^2 B_m(1;r,s)$ differs from $W(r)\overline{W(s)}$ by $O(N^{-.24})$ in the sum of all entrywise absolute errors (1243d214). For each of the four physical fixed points $X$, write $L_X=J^uF(X)$, $c_X=1-L_X^{-1}$, let $A_X(N)$ be its unit true inverse prequantum holonomy, and define $P_X$ as in (3) at that root. Put $D_X(t)=v_X(t)P_X(v_X(t))$, $v_X(t)=NL_X^{-t}$. The first tiling of 226ed1d8 (4)–(5) gives for the calibrated full extension
$$
 W(t)=\sum_X\frac{A_X(N)}{\sqrt{L_X}}[D_X(t)-D_X(t+1)] .
$$
It is the *inner unstable endpoint after a real step* that gives the exact difference, not a differentiation of the perturbation parameter. For fixed roots $|D_X(t)|\le C\min(v_X(t),1/v_X(t))$ by the explicit full-unstable, hard-stable integral and nonstationarity on the two stable intervals. The calibrated terms outside $\mathcal I$ have $\sum_{t\notin\mathcal I}(1+|t|)|W(t)|=O((1+\log N)N^{-.499})$; all terms have $\sum|W|=O(1)$ and $\sum |tW|=O(1+\log N)$. We extend only these calibrated sums beyond $\mathcal I$, not the physical approximation to large negative dates. The hinge weight on $\mathcal I^2$ is $O(\log N)$ and everywhere is at most $1+|r|+|s|+|j|$. Thus both the original matrix replacement and this calibrated extension, after $N^2/m^2$ normalization, cost $O(N^{-.23})$.

For $h_D(w)=(w-D+1)_+$, the exact lower differences are $h_D(w)-h_D(w-1)=1_{w\ge D}$ and $h_D(w)-2h_D(w-1)+h_D(w-2)=1_{w=D}$. Set $D=1+j=2T+e$. Two summations by parts, justified by the preceding geometric tails even with a linear weight, therefore leave the sum
$$
 -\sum_{X,Y}\frac{A_X(N)\overline{A_Y(N)}}{\sqrt{L_X L_Y}}
             \sum_{r\in\mathbb Z}D_X(r)\overline{D_Y(D-r)}.                      \tag{5}
$$
This is a reflected convolution, **not** a positive norm. In particular positivity at a single total duration may not be deduced by deleting the complex conjugation or by a Gram argument.

For $t_X^0=(\log N)/(\log L_X)$ we have $|D_X(r)|\le C e^{-(\log L_X)|r-t_X^0|}$. Every $L_X$ other than $\Lambda$ is strictly larger at the fixed physical kick. For each $(X,Y)\ne(X_*,X_*)$ we consequently have $\Delta=D-t_X^0-t_Y^0\ge c_\tau\log N-O(1)$ with $c_\tau>0$. The convolution of the two exponential majorants is bounded by $C(1+|\Delta|)e^{-(\log\Lambda)|\Delta|}$, by partition at the two centers. Thus every such entire pair contributes $O(N^{-\eta_\tau})$ after decreasing the fixed positive power. This bounded four-point comparison requires neither knowing phases nor assuming they generally dephase. The surviving original relative holonomy is $|A_{X_*}(N)|^2=1$. Put $r=T-q$, $D-r=T+e+q$ in (5); the product of the two frequency factors is exactly $\kappa^2\Lambda^{-e}$, giving (4)'s profile. The log-uniform law follows as in bdfc585e §3 from the irrationality of $\log41/\log\Lambda$; continuity on the compact interval follows by the same uniform geometric majorant.

## 2. A sign certificate for the *whole* reflected series, not just its central term

The eight true endpoint comparisons of 179051c3 §1 at fixed $d=1$ give: $5.82<\Lambda<5.84$, $a_\pm\in(.73,.75)$, $|a_+-a_-|<4.1\cdot10^{-61}$, $|w|\in(.11,.71)$ on both stable intervals, and $1.65<A<1.8$. These bounds follow directly from the bare outer widths $a=c_1\sqrt{3/2}/2$, $b=c_1/\sqrt3$, stable inner $b/\lambda$, and the $2\cdot10^{-61}$ error per endpoint; they do not replace the true long multipliers.

For all $v>0$,
$$
 |P(v)|\le A,\quad |\Im P(v)|<10^{-59},\quad
 \Re P(v)\ge-A/4,\quad |P(v)|\le4/v^2 .                                     \tag{6}
$$
Indeed at each $w$ the symmetric part of the full unstable interval cancels the imaginary part, leaving at most $|a_+-a_-|$. For the real part the two intervals from zero yield $a_+\operatorname{sinc}(2\pi c v a_+ w)+a_-\operatorname{sinc}(2\pi c v a_- w)$ with $c=1-\Lambda^{-1}$ and $\operatorname{sinc}(y)=\sin(y)/y$ including its value at zero. Globally $\operatorname{sinc}\ge-1/4$: use nonnegativity up to $\pi$, $|\sin y|\le y-\pi$ from $\pi$ to $4$, and $|\sin y|\le1$ beyond $4$. To prove the $v^{-2}$ inequality, integrate first in $u$ exactly. Each of the two endpoint terms then has the factor $(2\pi c v)^{-1}$ times an integral of $e(\epsilon c v a_\pm w)/w$. Integration by parts on each stable sign interval bounds this by $2/[2\pi c v a_\pm\min|w|]$, using monotonicity of $1/w$. Summing the four terms costs at most $8/[(2\pi c)^2(.73)(.11)]<4$. Moreover $\Re P(v)\ge0$ for $v\le1$ since $2\pi c(.75)(.71)<\pi$, and $\Re P(v)>.96A$ for $v\le\Lambda^{-1}$ since the argument magnitude is $<.48$ and $\operatorname{sinc} y\ge1-y^2/6$ in this range.

Pair the terms of $S_e$ by $q\leftrightarrow-e-q$. For $e=0$ the central $q=0$ term exceeds $.92 A^2$. For $e=1$ the $q=0,-1$ pair has real part exceeding $1.84 A^2-2\cdot10^{-118}$. For either parity the next pair, indexed by $q=1$, has both real factors nonnegative ($\kappa\Lambda\le1$), hence contributes at least $-2\cdot10^{-118}$. The $q=2$ pair contributes at least $-A^2/2-2\cdot10^{-118}$, since its second real factor is positive and at most $A$. All remaining pairs together cost in absolute value at most
$$
 2A\sum_{q\ge3}\frac4{\kappa^2\Lambda^{2q}}
 \le \frac{8A}{\Lambda^2-1}<.15 A^2,                                        \tag{7}
$$
where $\kappa\ge\Lambda^{-2}$ is indispensable. Thus $S_0>.26A^2$, $S_1>1.18A^2$. The minus sign in (5) now matters. Using $m^2/N^2\ge25/16$, $\kappa^2\ge\Lambda^{-4}$, and the strict constants above gives a margin over $10^{-4}$ at both indicated thresholds, even after the uniform $o(1)$ error.

**Scope.** The nonzero answer is unavoidable on the central slip-one portion of the true once-counted hard-threshold expansion at (1), even though this same central portion cancels at the exact half. This is not a sign assertion for other slips, the exterior calendar portion, the complete union at either moving threshold, the exact pin at $j=0,1$, or the unheated BGS statistic.
