# Linear-memory local all-Bloch trace bounds and the full-word compression barrier

**Registry:** BGS-TRACE-1311.

## Linear memory, local cylinder kernels, and the full-word obstruction {#sec:native-linear-memory-local-cylinder}

The singular-rank argument admits an extension to memory length proportional to the clock. At this resolution the finite word space may have exponential dimension, so an operator error times the word-space dimension is not an appropriate trace estimate. Instead, a probability-normalized kernel bound and a low-rank middle-power factorization control relative local traces. At full-period word resolution there is a complementary exact obstruction to that method.

::: theorem
[]{#thm:native-linear-memory-singular-rank label="thm:native-linear-memory-singular-rank"} Use the actual finite future transfer $\mathcal L_{N,v}$, the fixed degree $k$, the uniform all-twist character corridor exponent $\alpha<b_\tau$, and the signed-additive collision dimension $D_k$ of Theorem [\[thm:native-future-singular-rank\]](#thm:native-future-singular-rank){reference-type="ref" reference="thm:native-future-singular-rank"}. For fixed polynomial clock bounds $N^\gamma/C\le m\le CN^M$ with $\gamma>0$, and any fixed $0<\vartheta<1$, take $C_v\log N\le v\le\vartheta m$. If $$\frac{s\sqrt{m-v}}{\log N}\to\infty,
                    \qquad 0<s\le1 ,$$ then uniformly in the stated memory and clock ranges, $$\#\{j:\sigma_j(\mathcal L_{N,v}^{m})\ge s\}
                       \le C_kN^{2k-\alpha D_k}.$$ This is independent of the possibly exponential word-space dimension.
:::

::: proof
*Proof.* The key replacement in Theorem [\[thm:native-future-singular-rank\]](#thm:native-future-singular-rank){reference-type="ref" reference="thm:native-future-singular-rank"} is the following uniform finite-word smoothing estimate. For a word function $f$ of length $v-1$ and $t\ge v$, $$\label{eq:native-linear-memory-smoothing}
       \|\mathcal L_{N,v}^t f\|_\infty
          +[\mathcal L_{N,v}^t f]_\theta\le C\|f\|_2 ,$$ where $\theta<1$ is the fixed weakened symbolic metric parameter and the constant is independent of memory, time and quantum dimension. Indeed the probability of a past prefix $w$ of length $t$ given terminal initial symbol $i$ is $\mathbb P(w,i)/\pi_i\le
\mathbb P(w)/\pi_{\min}$ by the stationary scalar Markov law. The input $f$ is determined by this prefix. Unit norm of all products and Cauchy--Schwarz give the supremum bound. If terminal futures agree for $r$ symbols, their predecessor lists and weights are the same, and at date $j$ a common prefix followed by these futures has matching length at least $t-j+r$. The uniform cocycle Hölder modulus and exact unitary telescope bound the product difference by $C\sum_{j<t}\theta^{t-j+r}\le C'\theta^r$. The same conditional Cauchy--Schwarz proves the seminorm bound. The unitary cylinder representatives have this uniform Hölder modulus for every $v$: representatives of agreeing $r$-cylinders still agree for $r$ symbols, unless they are identical already.

For a right singular family use the exact global Gram, Jensen energy budget and true physical section construction of Theorem [\[thm:native-future-singular-rank\]](#thm:native-future-singular-rank){reference-type="ref" reference="thm:native-future-singular-rank"}. Choose its low-loss central window now among full blocks of length $4h_N+4$, $h_N=C_h\log N$, contained in the step range after $v$ and before $m$. One such block has loss $O(h_N/(m-v))$. Every section in the comparison window is at an iterate $t\ge v$. Thus [\[eq:native-linear-memory-smoothing\]](#eq:native-linear-memory-smoothing){reference-type="eqref" reference="eq:native-linear-memory-smoothing"}, applied to each column and summed in normalized Frobenius norm, gives uniform sup and symbolic Hölder bounds on those sections. The true unitary physical gauge preserves the sup bound and its fixed uniform symbolic modulus. In particular the physical small-translation estimate is now $$\|F_t(\xi+u)-T_u^{(k)}F_t(\xi)\|_{2,d}^2
                  \le C\theta_1^{2J}+C|u|\lambda^J.$$ On the matching-itinerary set use the uniform smoothed Hölder modulus, and on its complement the uniform sup bound and the fixed Markov-boundary area estimate. There is no exponential word-cylinder cap and no condition $J\ge v$. Taking $J=C_J\log N$ gives arbitrarily small inverse-power translation error for sufficiently small polynomial $u$.

Normalize the central global column Gram as before. The forward and backward true unitary telescopes over $h_N$ dates use the actual preexisting column sections at $t_0+h_N$ and $t_0-h_N$, both after time $v$. Their summed covariance error and the small contracted-base translation error give, for polynomial windings and bounded real displacements, the normalized column $L^2$ holonomy defects of order $$\frac{O(h_N/\sqrt{m-v}+h_N e^{-bv}+N^{-A_1})}{s}
                                  =o(1).$$ Choose the fixed comparison constants to absorb the inverse-power terms on the stated clock range. The uniform all-starting-twist character and common-weight one-design estimates then give exactly the same adaptive-base Fubini selection, averaged marginal comparison and positive aperture Bessel inequality as in Theorem [\[thm:native-future-singular-rank\]](#thm:native-future-singular-rank){reference-type="ref" reference="thm:native-future-singular-rank"}. These steps depend on the normalized transport errors rather than the word-space dimension. Hence the same aperture trace bounds the singular count, proving the theorem. ◻
:::

::: theorem
[]{#thm:native-linear-memory-local-kernel label="thm:native-linear-memory-local-kernel"} For every fixed $A_0>0$ there is a fixed $\vartheta_{A_0}>0$ such that uniformly for $m\asymp N$ and $C_v\log N\le v\le\vartheta_{A_0}m$, the actual finite future power has a rank $O_{A_0}(N^{2k-\alpha D_k})$ approximation in operator norm with error $N^{-A_0}$, and its trace norm satisfies $$\|\mathcal L_{N,v}^m\|_1
                              \le C N^{2k-\alpha D_k}.$$ In addition the probability-normalized word kernel defined by $$(Tf)(x)=\sum_{y\in\mathcal W_v}
                                p_y K_T(x,y) f(y)$$ on admissible words $\mathcal W_v$ of length $v-1$, with probabilities $p_y$, satisfies the uniform local bound $$\label{eq:native-linear-memory-local-kernel}
                \sup_{x,y}\|K_{\mathcal L_{N,v}^{m}}(x,y)\|_1
                                \le C N^{2k-\alpha D_k}.$$ The kernel trace norm is on the quantum tensor fibre. For any subset $C$ of these word labels, with indicator multiplication $M_C$, consequently $$\label{eq:native-linear-memory-local-marker}
           |\operatorname{Tr}(M_C\mathcal L_{N,v}^m)|
                       \le C N^{2k-\alpha D_k}\mathbb P(C).$$ The factor $\mathbb P(C)$ is included even for exponentially small cylinders.
:::

::: proof
*Proof.* Let $E_x$ denote evaluation at the word $x$. Its weighted Hilbert adjoint sends a fibre vector $a$ to the function $a/p_x$ at $x$ and zero elsewhere. Thus $K_T(x,y)=E_x T E_y^*$ exactly.

For $t\ge v$, group the predecessor histories in the formula for $\mathcal L^t$ by their input word $y$ of length $v-1$. The sum of their conditional probabilities, given terminal first symbol $i$, is $\mathbb P(y\mid i)\le p_y/\pi_{\min}$. Every product is unitary. Hence $$\label{eq:native-linear-memory-kernel-cap}
 \sup_{x,y}\|K_{\mathcal L^t}(x,y)\|\le\pi_{\min}^{-1},
 \qquad
 \sup_x\|E_x\mathcal L^t\|,\ 
 \sup_y\|E_y(\mathcal L^t)^*\|\le\pi_{\min}^{-1}.$$ The last two bounds follow by probability Cauchy--Schwarz for this kernel and its adjoint, with no regularity assumption on adjoint word functions. In addition the weighted-word orthonormal basis gives $$\label{eq:native-linear-memory-hs-cap}
       \|\mathcal L^t\|_{\rm HS}^2
         =\sum_{x,y}p_xp_y
                       \|K_{\mathcal L^t}(x,y)\|_{\mathrm F}^2
                          \le C N^{2k},\qquad t\ge v .$$ This bound is independent of the number of admissible words.

Fix $0<\beta<1/2$ and $q$ sufficiently large that $q\beta>A_0+2k+2$. Choose $\vartheta_{A_0}$ smaller than $1/(4q+8)$, put $h=v$ and $m_{\rm mid}=m-2h$. Split the middle clock into $q$ blocks of length $t=\lfloor m_{\rm mid}/q\rfloor$ and a remainder less than $q$. Each $t$ is in a fixed positive Heisenberg band and $t-v$ is a fixed positive fraction of $N$. Theorem [\[thm:native-linear-memory-singular-rank\]](#thm:native-linear-memory-singular-rank){reference-type="ref" reference="thm:native-linear-memory-singular-rank"} at threshold $N^{-\beta}$ bounds their singular ranks by $r_N=\lceil C N^{2k-\alpha D_k}\rceil$. The same $q$-factor singular product inequality used above gives $s_{q r_N+1}(\mathcal L^{m_{\rm mid}})\le N^{-q\beta}$. Truncate its SVD to a contraction $M$ of rank at most $q r_N$ with error at most $N^{-q\beta}$. Then $$\mathcal L^m
   =\mathcal L^h M\mathcal L^h+
     \mathcal L^h(\mathcal L^{m_{\rm mid}}-M)\mathcal L^h.$$ The first term is a contraction of rank at most $q r_N$; the second has operator norm at most $N^{-q\beta}$ and, by [\[eq:native-linear-memory-hs-cap\]](#eq:native-linear-memory-hs-cap){reference-type="eqref" reference="eq:native-linear-memory-hs-cap"}, trace norm at most $C N^{2k-q\beta}$. This gives the operator and trace approximation without multiplying the error by the word dimension.

For the kernel of the first term, use $E_x\mathcal L^h M\mathcal L^h E_y^*$. Both endpoint operator norms are bounded by [\[eq:native-linear-memory-kernel-cap\]](#eq:native-linear-memory-kernel-cap){reference-type="eqref" reference="eq:native-linear-memory-kernel-cap"}. Its fibre rank is at most $q r_N$ and its fibre operator norm uniformly bounded. The error kernel has operator norm at most $C N^{-q\beta}$ by the same endpoint bounds, and trace norm at most $C N^{2k-q\beta}$ by the physical fibre dimension. This proves [\[eq:native-linear-memory-local-kernel\]](#eq:native-linear-memory-local-kernel){reference-type="eqref" reference="eq:native-linear-memory-local-kernel"}. Finally the diagonal weighted-word trace is exactly $\sum_{x\in C}p_x\operatorname{Tr}K_{\mathcal L^m}(x,x)$, giving [\[eq:native-linear-memory-local-marker\]](#eq:native-linear-memory-local-marker){reference-type="eqref" reference="eq:native-linear-memory-local-marker"}. ◻
:::

::: corollary
[]{#cor:native-exponentially-fine-cylinder-moment label="cor:native-exponentially-fine-cylinder-moment"} There is a fixed $\vartheta_0>0$ such that on a fixed Heisenberg band with $v=\lfloor\vartheta_0 m\rfloor$, for every nonempty admissible length-$(v-1)$ cylinder $C$, the actual periodic-twist conditional tensor moment satisfies $$\frac1{D_m(C)}
   \sum_{\xi\in\operatorname{Fix}B^m\ {\rm in}\ C}
          |\operatorname{Tr}U_{\xi,m}|^{2k}
                     \le C_k N^{2k-\alpha D_k}+o(1).$$ Here $D_m(C)$ is the actual number of selected periodic twists and is comparable to $D_m\mathbb P(C)$ under the fixed Markov coding, with any fixed boundary coding choice. The estimates are uniform in $C$.
:::

::: proof
*Proof.* Choose $\vartheta_0$ below the constant in Theorem [\[thm:native-linear-memory-local-kernel\]](#thm:native-linear-memory-local-kernel){reference-type="ref" reference="thm:native-linear-memory-local-kernel"} and small enough that the fixed exponential Markov boundary error remains negligible relative to $\mathbb P(C)$. The exact finite periodic predecessor trace formula with diagonal marker $M_C$ is the normalized periodic symbolic word sum, now restricted to the prescribed starting word. The normalized predecessor factors around a closed path telescope to $\lambda^{-m}$; this is the same exact periodic trace identity with an indicator at the initial word. Equation [\[eq:native-linear-memory-local-marker\]](#eq:native-linear-memory-local-marker){reference-type="eqref" reference="eq:native-linear-memory-local-marker"} therefore bounds this restricted normalized sum.

For a prescribed starting word $C$ of length $v-1$, the remaining periodic path is a bridge of length $m-v+O(1)$ between two fixed vertices of the primitive finite adjacency matrix. The Perron--Frobenius estimates on its large powers give uniformly upper and lower counts comparable to $\lambda^{m-v+O(1)}$. The stationary Parry probability is comparable to $\lambda^{-(v-1)}$, uniformly over admissible words. Thus the number of selected periodic paths is comparable to $\lambda^m\mathbb P(C)$. Replacing the approximate unitary products in their traces by the true cocycle costs $O(mN^{2k}e^{-bv})$ per trace by ordinary unitary telescoping. With the restricted count, the error relative to $\mathbb P(C)$ in the normalized sum is still $O(mN^{2k}e^{-bv})=o(1)$.

The established fixed Markov coding's boundary-exception correction has absolute normalized count $O(e^{-b'm})$ for some fixed $b'>0$. Restricting to a word cannot increase this absolute count discrepancy. Since the trace cap is $N^{2k}$, after division by $\mathbb P(C)$ its contribution is at most $C N^{2k} e^{-b'm+v\log\lambda}=o(1)$ for sufficiently small $\vartheta_0$. The same count comparison at tensor degree zero, and $D_m/\lambda^m=1+O(\lambda^{-m})$, give $D_m(C)\asymp D_m\mathbb P(C)$ and show that boundary coding choices affect only the negligible relative error. This proves the conditional estimate. ◻
:::

The probability of these cylinders is exponentially small, of order $\lambda^{-(v-1)}$. A cyclic shift of the periodic word allows a centered two-sided itinerary of comparable length, because the actual trace of a unitary periodic product is invariant under cyclic starting date. In the fixed linear Markov base such physical cells have diameter $O(\lambda^{-\lfloor(v-1)/2\rfloor})$ by exact two-sided lift tracking. This is an exponentially fine relative local estimate, but each cell may still contain exponentially many periodic twists; it is not a pointwise zero-twist estimate.

## Memory obstruction at full-period resolution {#sec:native-fullword-memory-obstruction}

The requirement that the clock substantially exceed the finite word memory in the preceding proof has a genuine opposite singular-value phenomenon for the same actual transfer. There is also an exact diagonal-kernel obstruction at the period-length word itself.

::: theorem
[]{#thm:native-fullword-memory-obstruction label="thm:native-fullword-memory-obstruction"} For $1\le t\le v-1$ put $r=v-1-t$. For the actual finite future transfer, $$\label{eq:native-fullword-memory-survival}
 \#\{j:\sigma_j(\mathcal L_{N,v}^t)
                  \ge1-C\theta^{v-t}\}
          \ge N^{2k}\#\mathcal W_r,$$ where $\mathcal W_r$ is the finite set of admissible length-$r$ words (one empty word for $r=0$) and $\theta<1$ is the fixed symbolic Hölder parameter. In particular for $v-t\ge C_A\log N$ sufficiently large there are at least this many singular values above $1-N^{-A}$ for any specified $A>0$.

At $v=m+1$, let $x$ be any admissible periodic word of length $m$. The probability-normalized diagonal kernel has the exact form $$\label{eq:native-fullword-memory-kernel}
 K_{\mathcal L_{N,v}^{m}}(x,x)
                  =\lambda^{-m}p_x^{-1}P_m(x),\qquad
 \|K_{\mathcal L_{N,v}^{m}}(x,x)\|_1\asymp N^{2k},$$ with $P_m(x)$ the unitary balanced cocycle product on that closed word. Thus a uniform subcubic diagonal kernel trace-norm bound at full-period memory is impossible at degree two, even though its ordinary signed trace may cancel.
:::

::: proof
*Proof.* Take an arbitrary vector-valued function $g$ depending on the first $r$ future symbols. For every admissible word $w$ of length $v-1$ choose a fixed terminal future $y^w$ extending it. Denote the actual $t$-step unitary representative product by $P_t(y)=A_v^+(\sigma^{t-1}y)\cdots A_v^+(y)$, and set $$f(y)=P_t(y^w)^*g(\sigma^t y)
                   \quad(y\hbox{ starting with }w).$$ This is a length-$(v-1)$ word function: all $r$ symbols on which $g(\sigma^t y)$ depends lie inside that word. The map $g\mapsto f$ is a linear exact $L^2$ isometry by shift invariance and unitarity. At date $j$, $y$ and its representative share at least $v-1-j$ leading symbols. The uniform cylinder cocycle Hölder modulus and unitary telescope give $$\|P_t(y)-P_t(y^w)\|
           \le C\sum_{j=0}^{t-1}\theta^{v-1-j}
           \le C'\theta^{v-t}.$$ Therefore $P_t(y)f(y)$ differs from $g(\sigma^t y)$ by at most $C'\theta^{v-t}\|g(\sigma^t y)\|$. Condition on the terminal future: the normalized predecessor path probabilities sum to one, so $$\|\mathcal L_{N,v}^t f(x)-g(x)\|
                         \le C'\theta^{v-t}\|g(x)\|$$ pointwise and hence in $L^2$. The variational principle on the isometric image of the entire $r$-word space proves [\[eq:native-fullword-memory-survival\]](#eq:native-fullword-memory-survival){reference-type="eqref" reference="eq:native-fullword-memory-survival"}. The primitive word count satisfies $\#\mathcal W_r\asymp\lambda^r$ for $r\ge1$.

For [\[eq:native-fullword-memory-kernel\]](#eq:native-fullword-memory-kernel){reference-type="eqref" reference="eq:native-fullword-memory-kernel"}, the word length is exactly $m$. Fixing both input and terminal word to the same periodic word $x$ selects exactly one predecessor path of length $m$, namely the prefix $x$ itself. Its closed Parry probability is $\lambda^{-m}$. The representative cocycle product is unitary and is determined at every date by the concatenated input and terminal words. The probability-normalized kernel divides that transition by $p_x$. Thus its trace norm is exactly $N^{2k}\lambda^{-m}/p_x\asymp N^{2k}$, since the stationary Parry word probability is $p_x\asymp\lambda^{-m}$. The same unique-path formula applies to a longer prefix of an $m$-periodic word, with its own probability in the denominator. ◻
:::

Thus if $v$ exceeds $m$ by a large logarithmic gap, even though the extra repeated prefix can still identify the same full-period symbolic word, many near-unit singular values survive purely from unforgotten memory. At the exact length-$m$ word, the diagonal kernel itself has full fibre trace norm. Neither observation determines the ordinary trace of the particular unitary product on the distinguished periodic word; cancellations of its genuine phases may still be strong. The local cylinder theorem has no implication for that fixed-twist trace without a new argument.

For a periodic coding word of shortest period $q_0$, the same diagonal identity holds at any $t\le v-1$ divisible by $q_0$: its unique predecessor is the corresponding $t$-prefix. Thus $K_{\mathcal L^t}(x,x)=\lambda^{-t}p_x^{-1}P_t(x)$. If a long path is forced to revisit this word at each of $q$ such blocks, the intermediate kernel contractions each carry the factor $p_x$. Their product is exactly $\lambda^{-qt}p_x^{-1}P_{qt}(x)$: no nuclear norm gain is obtained by dividing a repeated fixed word into identical blocks. Cancellation of its ordinary trace remains a separate question about the actual periodic unitary product.
