# Critical modular weak-mark spectral geometry and exact occupancy or Abel transfer estimates

**Registry:** BGS-TRACE-1342.

### Critical modular innovation marking: uniform radial law and relative local angular transport

On the traceless matrix space, retain the true $Q_N=\operatorname{Ad}U_N$, the exact marker $J_N$ and its uniform ordinary Schatten $p$ bound, for fixed $p>2$. For bounded complex $\gamma$ let $$\widetilde Q_N(\gamma)=Q_N+\gamma J_N/N
                =(1+\gamma/N)Q_N((1+\gamma/N)^{-1}).$$ Write $z_i$ for its algebraic eigenvalues, $\zeta_i=z_i/|z_i|$, and $\lambda_j$ for the true unitary eigenvalues. Uniformly on bounded parameter sets, $$\sup_i \operatorname{dist}(z_i,\operatorname{spec}Q_N)=o(N^{-1}),
        \qquad
 \sup_i ||z_i|-1|=o(N^{-1}).
 \label{eq:critical-innovation-uniform-radial}$$ For real positive fixed $\gamma$, every eigenvalue of the uncompensated actual mark consequently has modulus $(1+\gamma/N)^{-1}+o(N^{-1})$.

In addition there is a single doubly stochastic true-to-compensated-mark eigenangle coupling $w_{ji}$ such that for every set $E$ of marked indices of cardinality $M$, $$\sum_{i\in E,j}w_{ji}|\lambda_j-\zeta_i|^2
                             \le C_\Gamma N^{-2}M^{1-2/p}.
 \label{eq:critical-innovation-local-coupling}$$ Let $M_*$ be the largest number of true gap angles in an arc of radius $1/N$. For any fixed $L_0,\delta>0$, both microscopic slack-count comparisons from marked angles to true angles and in the reverse direction, on all arcs of radius $L_0/N$ with buffer $\delta/N$, thus hold with the unconditional additive error $O(M_*^{1-2/p})=o(M_*)$. In particular under $M_*=O(N)$ the error is $o(N)$. The uniform radial and relative count conclusions require neither that latter occupancy assumption nor any soft stationary-excess hypothesis.

#### Compactness and fixed-label spectral atomlessness.

The uniform ordinary Weyl coefficient envelope gives the exact finite-center approximation $$\|J_N(I-P_{\le R})\|\le C((1+R)^{-\alpha}+N^{-1})$$ for the fixed ordinary label radius $R$. The image of the retained range is supported on the fixed finite set of labels $Aq$, $|q|\le R$, once $N$ is sufficiently large. Remove its scalar. Every fixed nonzero Weyl vector $V_v$ has a true $Q_N$-spectral probability measure whose fixed signed-clock Fourier moments converge by actual Egorov to the classical correlations of the ordinary character $e^{2\pi iv\cdot x}$. The true classical mixing theorem gives exponential decay of those correlations; the limiting measure is thus atomless. In particular for any small $d>0$, the supremal mass of an arc of radius $d$ has a limit superior tending to zero as $d\downarrow0$, by weak convergence and a finite arc cover.

Fix $c>0$, and allow arbitrary complex $z$ at distance at least $c/N$ from the true traceless spectrum. The scaled resolvent multiplier $(z-\lambda)^{-1}/N$ has modulus at most $1/c$. When $1/2\le|z|\le2$, outside a fixed angular $d$-neighborhood of the angle of $z$ it is $O_d(N^{-1})$; outside that annulus the same bound is immediate everywhere. The fixed-Weyl spectral mass estimate, first with $d$ fixed and then decreasing $d$, proves $\|(z-Q_N)^{-1}V_v/N\|=o(1)$ uniformly throughout the indicated region. It therefore holds in ordinary operator norm on the fixed finite retained marker range. On the marker tail use the bound $1/c$ for the scaled resolvent and its arbitrarily small operator norm. Taking $N\to\infty$ and then $R\to\infty$ gives $$\sup_{\operatorname{dist}(z,\operatorname{spec}Q_N)\ge c/N}
          \|(z-Q_N)^{-1}J_N/N\|=o(1).$$ The exact factorization $$z-\widetilde Q_N(\gamma)
          =(z-Q_N)\big[I-(\gamma/N)(z-Q_N)^{-1}J_N\big]$$ and the Neumann criterion exclude perturbed eigenvalues from this whole region. Homotopy along $t\gamma$, $0\le t\le1$, preserves algebraic counts on any contour in it; in particular the annulus between the two circles of radius $1\pm c/N$ retains the whole spectrum. Let $c\downarrow0$ after the large-dimension limit; this proves [\[eq:critical-innovation-uniform-radial\]](#eq:critical-innovation-uniform-radial){reference-type="eqref" reference="eq:critical-innovation-uniform-radial"}. The omitted scalar is exactly $1+\gamma/N$ before undoing the compensation. Nearest-spectrum inclusion and separated-contour counts do not by themselves bound angular drift within chains of consecutive nearby eigenvalues.

#### A single coupling from restricted Schur columns.

Use one full orthonormal Schur form $R=V^*\widetilde Q V=Z_{\rm rad}+\mathcal N$, $Z=\operatorname{diag}(\zeta_i)$, with strict upper triangular part $\mathcal N$. The inverse-adjoint defect $$\widetilde Q^{-1}-\widetilde Q^*
                         =\widetilde Q^{-1}(I-\widetilde Q\widetilde Q^*)$$ has ordinary Schatten $p$ norm $O_\Gamma(N^{-1})$: the inverse is bounded by a Neumann series around the true unitary, and expanding the quadratic defect gives mixed terms bounded by $|\gamma|\|J_N\|_{\mathfrak S_p}/N$, and a smaller quadratic term. Thus the restricted row and column Hilbert--Schmidt norms of the defect on any rank $M$ projection are $O_\Gamma(N^{-1} M^{1/2-1/p})$. In the Schur chart its strict lower triangle is $-\mathcal N^*$ and its diagonal is $1/z_i-\bar z_i$. Deleting entries from restricted Frobenius norms bounds $\|\mathcal N E\|_{\rm HS}$ (use the restricted rows for the adjoint triangle) and the diagonal radial error $\|(Z_{\rm rad}-Z)E\|_{\rm HS}$ by exactly the same quantity for every index projection $E$. For the radial error use $|1/z_i-\bar z_i|=|1-|z_i|^2|/|z_i|$, with moduli bounded above and below. The restricted perturbation $\gamma V^*J_NV E/N$ also has this bound by Schatten Hölder. Consequently for $Q'=V^*Q_NV$, $$\|(Q'-Z)E\|_{\rm HS}
                             \le C_\Gamma N^{-1}M^{1/2-1/p}.$$ The squared overlaps of the orthonormal eigenbasis of this single true unitary with the Schur coordinate basis give a doubly stochastic coupling. Its restricted squared chord cost is exactly the left side squared, proving [\[eq:critical-innovation-local-coupling\]](#eq:critical-innovation-local-coupling){reference-type="eqref" reference="eq:critical-innovation-local-coupling"} for every subset simultaneously.

A fixed local marked arc containing $M$ points sends at most $CM^{1-2/p}$ mass outside its true enlargement by $1/N$. Since the enlargement has rank $O(M_*)$, this gives $M=O(M_*)$, absorbing its sublinear term for large M. The outgoing slack error for any fixed $\delta/N$ is then $O(M_*^{1-2/p})$. For the reverse direction partition marked angles outside an enlarged true arc into rings of width $\delta/N$, at distance at least $k\delta/N$, $k\ge1$, each comprising at most two arcs. Each contains $O(M_*)$ marked angles; use [\[eq:critical-innovation-local-coupling\]](#eq:critical-innovation-local-coupling){reference-type="eqref" reference="eq:critical-innovation-local-coupling"} to bound its incoming mass by $C M_*^{1-2/p}/k^2$, and sum. This proves both relative count inequalities with the same coupling.

### Scaled-resolvent occupancy control of all finite weak innovation coefficients

Retain the compensated canonical polynomial response $G_N(\gamma)$ and its nonnegative coefficients $a_{N,k}$, $a_{N,0}=V_N$, from the finite marker interpolation. For each fixed $k\ge1$ the following sharper bound holds: $$0\le a_{N,k}\le C_{k,\mathsf w}\,
                            M_*^{(1-k/p)_+}/N .
 \label{eq:critical-innovation-coefficient-occupancy}$$ Consequently if $M_*^{1-1/p}=o(N)$, and in particular if the unmarked local pair populations are $O(N)$, then $G_N(\gamma)=V_N+o(1)$ uniformly on bounded $\gamma$ sets. Thus the actual compensated result at a single fixed critical positive mark suffices in that conditional situation, without a soft stationary-excess input. The needed occupancy and marked evaluation are not established.

Indeed write $R(z)=(I-zQ_N)^{-1}$. The exact finite determinant factorization and its local logarithmic expansion in $\gamma$ yield $$-\log\det(I-zQ_N-\gamma zJ_N/N)
 =-\log\det(I-zQ_N)+\sum_{k\ge1}\frac{\gamma^k}{k}
                              \operatorname{Tr}[(z/N)R(z)J_N]^k .$$ Coefficient comparison with the power trace series gives $$a_{N,k}=N^{-2}\sum_m m\,\mathsf w(m/N)[z^m]\,
                  \frac1k\operatorname{Tr}[(z/N)R(z)J_N]^k.$$ Take the extraction circle $|z|=r=e^{-1/N}$. For each fixed $q>1$ the true unitary spectral theorem and separation into angular rings of width $1/N$ give $$\|R(z)/N\|_{\mathfrak S_q}^q\le
              C_q M_*\sum_{h\ge0}(1+h)^{-q}\le C'_q M_* .$$ Its op norm is uniformly bounded. For $1\le k<p$ choose $q=pk/(p-k)>1$ and use the true $\|J_N\|_{\mathfrak S_p}=O(1)$ to obtain $$|\operatorname{Tr}[(z/N)R(z)J_N]^k|
                \le\|(z/N)R(z)J_N\|_{\mathfrak S_k}^{\,k}
                \le C_k M_*^{1-k/p}.$$ For $k\ge p$ place $p$ factors in Schatten $p$ and the others in operator norm to obtain $O_k(1)$. The coefficient extraction kernel $\sum_m m\,\mathsf w(m/N)e^{m/N}e^{-im\theta}$ has normalized circle $L^1$ norm $O(N)$: its coefficients are the samples of $N t\,\mathsf w(t)e^t$, with absolute sum $O(N^2)$ and second difference absolute sum $O(1)$ by bounded variation of the scaled derivative. Twice summation by parts gives the smaller bound $CN^2$ or $C|1-e^{i\theta}|^{-2}$, whose integral is $O(N)$. Inserting these estimates on the exact contour proves [\[eq:critical-innovation-coefficient-occupancy\]](#eq:critical-innovation-coefficient-occupancy){reference-type="eqref" reference="eq:critical-innovation-coefficient-occupancy"}.

Under the stated occupation condition every retained positive-degree coefficient tends to zero; the already proved finite weak Poisson tail is uniformly negligible. Even without it, for an even $p$ the borderline coefficient $k=p/2$ already tends to zero from the actual coarse short-clock cap $M_*=O(N^2/\log N)$. Neither these conditional canonical statements nor the unconditional relative angular transport determine the entire unmarked angular law.

## Compact innovation markers and the centered Abel obstruction {#sec:compact-modular-abel}

Write $Q=\operatorname{Ad}U_N$ and let $J=L_0$ be the exact zero modular innovation weighted permutation. The preceding short-kick estimate gives, for some fixed $\alpha>0$, $$|k_N(q)|\le C_\tau(1+|q|)^{-\alpha}+C_\tau N^{-1}.$$ In particular $J$ has uniformly bounded ordinary Schatten $p$ norm for a fixed integer $p>\max(2,2/\alpha)$, and $\|J\|\le1$. The physical coupling remains fixed in these constants. Both $Q$ and $J$ are completely positive trace-preserving, so every chronological word in them has a nonnegative real matrix-space trace.

Retain the original *shifted* canonical weight $w(t)=16(1-4|t-3/2|)_+^2$ and the corresponding statistics $$V_N=N^{-2}\sum_m w(m/N)\operatorname{Tr}Q^m,\qquad
 G_N(\gamma)=N^{-2}\sum_m w(m/N)\operatorname{Tr}(Q+\gamma J/N)^m.$$ The second expression is the exact mark at $(1+\gamma/N)^{-1}$ after compensating each clock by $(1+\gamma/N)^m$. For a fixed $\Gamma>0$ choose $c>2\Gamma+2$ and put $$r=e^{-c/N},\qquad B=(1-r)(I-rQ)^{-1},\qquad
 A_N(c)=N^{-1}\operatorname{Tr}|B|^2.$$ All traces and operator ideals below are ordinary unnormalized matrix-space traces and Schatten norms.

::: theorem
[]{#thm:compact-modular-abel label="thm:compact-modular-abel"} Uniformly on $|\gamma|\le\Gamma$, $$\label{eq:compact-modular-abel-bound}
 |G_N(\gamma)-V_N|\le C_{\Gamma,\tau}
 \left(N^{-1/p}A_N(c)^{1-1/p}+N^{-2/p}A_N(c)^{1-2/p}\right).$$ In particular $A_N(c)=o(N^{1/(p-1)})$ suffices for every fixed compensated critical mark to agree with the original canonical statistic up to $o(1)$. This estimate is unconditional, whereas the indicated centered Abel estimate for the original map remains an additional hypothesis.
:::

::: proof
*Proof.* Let $C_{m,k}$ be the sum of the traces over all chronological words at clock $m$ with exactly $k$ marked factors. Every summand is nonnegative, by the Kraus trace identity. Exact cyclic invariance gives, for $1\le k\le m$, $$\label{eq:compact-modular-cyclic-gap}
 C_{m,k}=\frac{m}{k}
 \sum_{a_1+\cdots+a_k=m-k,\ a_i\ge0}
 \operatorname{Tr}(JQ^{a_1}\cdots JQ^{a_k}).$$ Indeed, distinguish one of the $k$ marks and rotate it to the first position. The ordered gaps and the original position of this distinguished mark describe the word with its distinguished mark bijectively. There are $m$ possible original positions, including when the word is periodic; the count is on distinguished words, not cyclic equivalence classes.

On the canonical support, $m\le 7N/4$ and $w(m/N)\le C_c r^m$. For $k\ge2$, use positivity to extend the bound on the gap sums to all $m\ge k$. The exact geometric series then implies $$N^{-2-k}|\gamma|^k\sum_m w(m/N)C_{m,k}
 \le \frac{C_c}{Nk}
 \left(\frac{|\gamma|r}{N(1-r)}\right)^k\operatorname{Tr}(JB)^k.$$ The trace on the right is nonnegative by expansion of the resolvent; $\|J\|,\|B\|\le1$ by unitarity of $Q$ and the contraction property of $J$. Thus $|\operatorname{Tr}(JB)^k|\le\|JB\|_{\mathfrak S_2}^2$ for $k\ge2$. The geometric ratio is bounded by $3/4$ for all sufficiently large $N$ with our choice of $c$. Summing yields $C_{\Gamma,c}N^{-1}\|JB\|_{\mathfrak S_2}^2$.

For a single mark, $C_{m,1}=m\operatorname{Tr}(JQ^{m-1})$ exactly, so the differentiated geometric series gives $$N^{-3}|\gamma|\sum_m w(m/N)C_{m,1}
 \le C_c|\gamma|N^{-3}
     \left|\operatorname{Tr}\bigl(rJ(I-rQ)^{-2}\bigr)\right|
 \le C_{\Gamma,c}N^{-1}|\operatorname{Tr}(JB^2)|.$$ Consequently $$|G_N(\gamma)-V_N|\le \frac{C_{\Gamma,c}}{N}
     (|\operatorname{Tr}(JB^2)|+\|JB\|_{\mathfrak S_2}^2).$$ These bounds also hold for complex $\gamma$ by applying positivity to the original word coefficients before taking the absolute value.

As $B$ is normal with $\|B\|\le1$, Schatten Hölder gives $$\begin{aligned}
 |\operatorname{Tr}(JB^2)|
 &\le\|J\|_{\mathfrak S_p}\|B^2\|_{\mathfrak S_{p/(p-1)}}
 \le C(\operatorname{Tr}|B|^2)^{1-1/p},\\
 \|JB\|_{\mathfrak S_2}^2
 &\le\|J\|_{\mathfrak S_p}^2\|B\|_{\mathfrak S_{2p/(p-2)}}^2
 \le C(\operatorname{Tr}|B|^2)^{1-2/p}.
\end{aligned}$$ This proves [\[eq:compact-modular-abel-bound\]](#eq:compact-modular-abel-bound){reference-type="eqref" reference="eq:compact-modular-abel-bound"}. An elementary alternative avoiding the Schatten interpolation splits $J$ at the true centered labels $|q|\le R$: the first term has rank $O(R^2)$ and unit norm, and the second norm is $e_R\le C_\tau(R^{-\alpha}+N^{-1})$. It gives the weaker bound $C(R^2/N+(e_R+e_R^2)A_N(c))$, hence $C N^{-\alpha/(2+\alpha)}(1+A_N(c))$ on taking $R=\lfloor N^{1/(2+\alpha)}\rfloor$. ◻
:::

The Abel mass is an independent centered observable. Indeed the exact unitary spectral identity is $$\label{eq:compact-modular-abel-exact}
 A_N(c)=\frac{1-r}{1+r}N^{-1}
 \left(N^2+2\sum_{m\ge1}r^m|\operatorname{Tr}U_N^m|^2\right).$$ It is therefore comparable, up to fixed positive constants, to one plus the complete centered Abel clock statistic. A finite centered window also controls it. For integer $L\asymp N$, set $K_L(\theta)=\sum_{|m|\le L}(1-|m|/L)_+^2e^{im\theta}$. The second-difference Fejér decomposition gives exactly $$K_L(\theta)=\frac{2\sum_{j=1}^{L-1}\sin^2(j\theta/2)+\sin^2(L\theta/2)}{L^2\sin^2(\theta/2)}.$$ For centered $\theta$ with $|\theta|\ge C/L$, a geometric cosine sum with sufficiently large fixed $C$ leaves numerator at least a fixed multiple of $L$. For $|\theta|\le C/L$, restrict the sum to $j\le L/(2C)$ and use $|\sin(j\theta/2)|\ge c j|\theta|$; summing $j^2$ gives $K_L(\theta)\ge c_C L$, also at zero by continuity. Thus $K_L(\theta)\ge c L/(1+L^2\theta^2)$, whence $A_N(c)\le C_c N^{-2}\operatorname{Tr}K_L(Q)$. The original shifted weight, in contrast, has an oscillatory Fourier kernel and does not give this inequality.

Even global Haar convergence of a simple spectrum cannot substitute for the centered bound. The following comparator is purely spectral, not the literal map. On $N=41^n$ choose fixed $\alpha_0,\beta_0>0$ with $2\alpha_0+\beta_0<1$, take $M=41^{\lfloor\beta_0n\rfloor}$ and $K=N/M$, and assign the $N$ phases $$\theta_{r,s}=2\pi r/M+c_0sN^{-1-\alpha_0},
 \qquad 0\le r<M,\quad 0\le s<K,$$ where $0<c_0<1$ is fixed. They are simple, and their empirical measures converge to Haar because the equally spaced cluster centers tend to dense uniform measure and cluster widths are $O(N^{-\alpha_0}/M)$. The complete trace vanishes unless $M\mid m$, in which case it is $M$ times a geometric sum of $K$ terms. At clocks in the original canonical support the geometric denominator is comparable to $N^{-\alpha_0}$, so the trace is $O(M N^{\alpha_0})$. Counting the $O(N/M)$ possible nonzero clocks gives $V_N=O(N^{\beta_0+2\alpha_0-1})\to0$. Conversely, for the order $N^{\alpha_0}$ positive multiples of $M$ with $m\le c_1 M N^{\alpha_0}$, for small fixed $c_1>0$, all summands lie in a common small arc and the trace has modulus at least $cN$. These clocks are $o(N)$ and their Abel factors tend uniformly to one. Equation [\[eq:compact-modular-abel-exact\]](#eq:compact-modular-abel-exact){reference-type="eqref" reference="eq:compact-modular-abel-exact"} implies $A_N(c)\ge c' N^{\alpha_0}$. Hence global Haar convergence and a simple spectrum alone yield no comparison of the required centered mass with $1+V_N$. No assertion about the actual fixed-map canonical limit follows from this comparator.
