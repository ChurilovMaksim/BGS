# Subcubic singular rank and algebraic multiplicity of the complete actual finite future transfer

**Registry:** BGS-TRACE-1309.

## Long-power singular rank of the actual finite future transfer {#sec:native-future-singular-rank}

The positive nonlinear aperture bound can be propagated back to the actual finite-cylinder transfer, without assuming normality of that transfer or orthogonality of its eigenvectors. The proof uses a low-loss central time window for a family of singular vectors, common true holonomy transport, and the positive aperture Bessel inequality on the original orthonormal section family.

::: theorem
[]{#thm:native-future-singular-rank label="thm:native-future-singular-rank"} Fix the literal zero-twist quantum map and its genuine dual Bloch bundle, a balanced degree $k$, and the normalized finite-cylinder predecessor transfer $\mathcal L_{N,v}$ on the word space $\mathcal E_v$ with the true scalar Parry probabilities and the unitary representative cocycle $A_v^+$. Take $v=\lceil C_v\log N\rceil$ for a sufficiently large fixed $C_v$. Write $\alpha$ for the certified positive-power winding corridor exponent and $D_k$ for the signed-additive collision dimension of the actual geometric Gibbs measure, with $\alpha<b_\tau$. For fixed $\gamma>0$, $M<\infty$ and positive clocks $N^\gamma/C\le m\le C N^M$, let $0<s=s_N\le1$ satisfy $$\frac{s\sqrt m}{\log N}\longrightarrow\infty .$$ Then, with singular values in the scalar Parry $L^2$ norm, $$\label{eq:native-future-singular-count}
       \#\{j:\sigma_j(\mathcal L_{N,v}^{\,m})\ge s\}
                  \le C_k N^{\,2k-\alpha D_k}.$$ In particular for $m\asymp N$ this applies at $s=N^{-\beta}$ for each fixed $0\le\beta<1/2$, and also at any fixed positive threshold. The singular values here concern the finite word transfer space rather than the single physical fibre. The same conclusion applies to its invariant complementary tensor block.
:::

::: proof
*Proof.* Let $S$ be the right singular subspace of $\mathcal L_{N,v}^m$ above threshold $s$ and write $d=\dim S$; the case $d=0$ is immediate. Choose an orthonormal basis of $S$ in the stationary Parry $L^2$ space and write $f_0(x)$ for the matrix of these columns. Define $f_t=\mathcal L_{N,v}^t f_0$ columnwise, $0\le t\le m$. For a matrix section $F$ define $|F(x)|_d=d^{-1/2}\|F(x)\|_{\mathrm F}$ and the corresponding integrated norm $\|F\|_{2,d}$. The normalization is in the number of columns, not the quantum fibre dimension. Since $\mathcal L_{N,v}$ is a contraction and its $m$th power has norm at least $s$ on $S$, $$\label{eq:native-future-singular-global-gram}
      s^2 I_d\le \int f_t(x)^*f_t(x)\,d\mathbb P(x)\le I_d
                    \qquad(0\le t\le m).$$ The exact unitary conditional-expectation identity gives $$\label{eq:native-future-singular-jensen}
 \|A_v^+(x)f_t(x)-f_{t+1}(\sigma x)\|_{2,d}^2
      =\|f_t\|_{2,d}^2-\|f_{t+1}\|_{2,d}^2=:\Delta_t .$$ Indeed the cross term is $\langle\mathcal L_{N,v}f_t,f_{t+1}\rangle
=\|f_{t+1}\|^2$ in the column direct sum, while the two squared norms use unitarity and stationarity. In particular $\Delta_t\ge0$ and $\sum_{t=0}^{m-1}\Delta_t\le1$.

The uniform representative approximation satisfies $\|A_v^+-A^+\|_\infty\le Ce^{-bv}$ for a fixed $b>0$. Undo the true future gauge and the almost-everywhere one-to-one two-sided coding to obtain genuine physical matrix sections $F_t(\xi)$. This is a fixed isometry of the section $L^2$ spaces, preserving all Grams, and gives the true physical covariance residual $$\label{eq:native-future-singular-covariance}
       \|A(\xi)F_t(\xi)-F_{t+1}(B\xi)\|_{2,d}
                       \le\sqrt{\Delta_t}+Ce^{-bv}.$$ Here $A(\xi)$ is the actual balanced unitary fibre action.

Put $h_N=\lceil C_h\log N\rceil$, with a fixed constant to be chosen sufficiently large. Partition the step indices into disjoint full blocks of length $4h_N+4$. Since $m\gg h_N$ and the total loss is at most one, some block of steps $a,\ldots,a+4h_N+3$ has loss at most $C h_N/m$. Choose $t_0=a+2h_N+2$. Every subinterval of at most $h_N$ dates within this block then has sum of residuals in [\[eq:native-future-singular-covariance\]](#eq:native-future-singular-covariance){reference-type="eqref" reference="eq:native-future-singular-covariance"} at most $$\label{eq:native-future-singular-window}
         C h_N/\sqrt m+C h_N e^{-bv}$$ by Cauchy--Schwarz.

We record a small-translation estimate for these physical matrix sections. A nonempty length-$(v-1)$ word has Parry mass at least $ce^{-Cv}$, by the primitive finite-state weights. Since $f_t$ is constant on each such word and $\|f_t\|_{2,d}\le1$, its squared pointwise normalized Frobenius norm is at most $Ce^{Cv}$; the physical unitary charts preserve it. If $\xi,\xi+u$ have agreeing centered itineraries through $[-J,J]$, $J\ge v$, their word values agree, the common fractional chart applies, and the true future gauge differs by at most $C\theta^J$ in operator norm for a fixed $\theta<1$. Thus the good part of the translation squared norm is bounded by $C\theta^{2J}$ using the global $L^2$ norm. The exceptional itinerary-boundary set has area at most $C|u|\lambda^J$, by the fixed polygonal Markov boundaries and the exact linear iterates. On this set use the word-value cap. Hence with the genuine fractional tensor transport $T_u^{(k)}$, $$\label{eq:native-future-singular-translation}
 \|F_t(\xi+u)-T_u^{(k)}F_t(\xi)\|_{2,d}^2
       \le C\theta^{2J}+Ce^{Cv}|u|\lambda^J .$$ For every fixed $A_0$ take $J=C_J\log N\ge v$ with large enough constant, then choose $K_{A_0}$ sufficiently large. The right side is $O(N^{-2A_0})$ whenever $|u|\le N^{-K_{A_0}}$, uniformly in $t,d$.

At the central date set $H_0=\int F_{t_0}^*F_{t_0}\,d\xi$ and $G(\xi)=F_{t_0}(\xi)H_0^{-1/2}$. By [\[eq:native-future-singular-global-gram\]](#eq:native-future-singular-global-gram){reference-type="eqref" reference="eq:native-future-singular-global-gram"} the inverse square root has operator norm at most $s^{-1}$. The columns of $G$ are now globally orthonormal physical sections, and $\|G\|_{2,d}=1$. Use the same fixed right normalization at every time of the central window when comparing their covariances. Each residual and translation estimate costs at most a factor $s^{-1}$ by right composition.

We next compare the actual stable and unstable transports of the central section, without an inverse finite transfer. For a stable displacement, compare its reference and shifted covariances for $h_N$ iterations of the true unitary cocycle. The arriving column section is $F_{t_0+h_N}H_0^{-1/2}$; the middle contracted displacement is $B^{h_N}u$. For an unstable displacement use the backward true unitary comparisons, with the already existing column section $F_{t_0-h_N}H_0^{-1/2}$. The telescopes are bounded by [\[eq:native-future-singular-window\]](#eq:native-future-singular-window){reference-type="eqref" reference="eq:native-future-singular-window"}; the contracted-base translation uses [\[eq:native-future-singular-translation\]](#eq:native-future-singular-translation){reference-type="eqref" reference="eq:native-future-singular-translation"}. The exact true stable and unstable holonomy tails are absorbed by increasing $C_h$. For any fixed polynomial winding range $|l|\le N^K$, the contracted displacements have size $O((1+N^K)\lambda^{-h_N})$. Choose $C_h$ sufficiently large for the indicated small translation and tail errors uniformly in that range. The two paths to the same homoclinic endpoint give the loop comparison. We obtain, uniformly for bounded real stable or unstable displacements $u$, and for the stated polynomial winding range, $$\label{eq:native-future-singular-holonomy}
 \begin{split}
  \|H_u^{(k)}(\xi)G(\xi)-G(\xi+u)\|_{2,d}&\le C\eta_N,\\
  \|(\rho_k(W_l(\xi))-I)G(\xi)\|_{2,d}&\le C\eta_N,\\
                 \eta_N&=\frac{h_N/\sqrt m+h_Ne^{-bv}+N^{-A_0}}{s}
                            =o(1).
 \end{split}$$ These inequalities concern true physical holonomies, with the actual signed unitaries used on both sides of the central time. The constants $A_0,C_v$ can be chosen so the last two terms are negligible relative to $h_N/\sqrt m$ throughout the fixed polynomial upper clock range. The hypothesis on $s$ then gives the last limit.

We use the uniform all-starting-twist character comparison (Theorem [\[thm:native-alltwist-supercritical\]](#thm:native-alltwist-supercritical){reference-type="ref" reference="thm:native-alltwist-supercritical"}) and the one-design theorem to avoid pointwise evaluation at a prescribed base. For a pair $(\xi_0,\xi)$ choose a bounded measurable representative of $\xi-\xi_0$ in a fixed fundamental square and split it into the two fixed real eigendirections. Denote the true stable-then-unstable tensor transport by $J_{\xi_0,\xi}$. It is a genuine unitary, selected independently of the columns. For each fixed displacement $\Delta$ compose the two bounded-shift estimates of [\[eq:native-future-singular-holonomy\]](#eq:native-future-singular-holonomy){reference-type="eqref" reference="eq:native-future-singular-holonomy"}. Haar translation and integration over the fundamental square give $$\label{eq:native-future-singular-fubini}
  \int P(\xi_0)\,d\xi_0\le C\eta_N^2,\qquad
  P(\xi_0)=\int |G(\xi)-J_{\xi_0,\xi}G(\xi_0)|_d^2\,d\xi.$$ There is one common polynomial probability frame $(p_l,W_l(\xi))$ valid at every departing twist, with uniform Choi error $\epsilon_N=o(1)$. Let $\mathcal C_N=\{|l|_\infty\le L_N\}$ be a winding square in the uniform all-twist character corridor, with $L_N\asymp N^\alpha$. Choose the polynomial exponent $K$ above to cover both the frame and this square. The corresponding two local energies $$\begin{split}
 E_{\rm fr}(\xi_0)&=\sum_l p_l
     |(\rho_k(W_l(\xi_0))-I)G(\xi_0)|_d^2,\\
 E_{\rm cor}(\xi_0)&=|\mathcal C_N|^{-1}
       \sum_{l\in\mathcal C_N}
     |(\rho_k(W_l(\xi_0))-I)G(\xi_0)|_d^2
 \end{split}$$ each have integral at most $C\eta_N^2$ by [\[eq:native-future-singular-holonomy\]](#eq:native-future-singular-holonomy){reference-type="eqref" reference="eq:native-future-singular-holonomy"}. Together with [\[eq:native-future-singular-fubini\]](#eq:native-future-singular-fubini){reference-type="eqref" reference="eq:native-future-singular-fubini"} there exists a base $\xi_0$ satisfying $P(\xi_0)+E_{\rm fr}(\xi_0)+E_{\rm cor}(\xi_0)
\le C'\eta_N^2$. Choose it in the full-measure set on which the sections and finite tests are defined. No distinguished-base assertion is inferred.

Write $G_0=G(\xi_0)$, with columns $g_i$, and let $J$ denote the common isometric lift from this fibre to physical sections, $(JX)(\xi)=J_{\xi_0,\xi}X$. Then [\[eq:native-future-singular-fubini\]](#eq:native-future-singular-fubini){reference-type="eqref" reference="eq:native-future-singular-fubini"} implies $\|G-JG_0\|_{2,d}=O(\eta_N)$, and hence $$b_0=d^{-1}\sum_i\|g_i\|^2=1+O(\eta_N).$$ The fibre columns need not be unit or orthogonal. Define $u_i=\|g_i\|$ and $d_i^2=\sum_l p_l\|(\rho_k(W_l(\xi_0))-I)g_i\|^2$. The mean of $d_i^2$ is $O(\eta_N^2)$. For any leg of the unnormalized vector $g_i$, its positive reduced density $\rho_i^{(\ell)}$ has trace $u_i^2$. The actual one-design marginal estimate on the normalized vector $g_i/u_i$ (when nonzero) gives $$\|\rho_i^{(\ell)}-u_i^2 I/N\|_1
                   \le 2u_i d_i+\epsilon_Nu_i^2 .$$ The zero vector satisfies the same formula. After averaging this deficiency is $O(\eta_N+\epsilon_N)$, by Cauchy--Schwarz.

For $l\in\mathcal C_N$, the uniform all-starting-twist scalar character comparison identifies $W_l(\xi_0)$ up to a unit phase with the single-particle anti-Wick multiplier $\mathcal A_N^{\xi_0}(e(l\cdot h))$, with normalized Hilbert--Schmidt error $o(1)$ and fixed operator norm caps. For their one-leg difference $E_l$, $$\frac1d\sum_i\|E_l^{(\ell)}g_i\|^2
 \le b_0\|E_l\|_{2,N}^2+
        \|E_l\|^2\frac1d\sum_i
          \|\rho_i^{(\ell)}-u_i^2 I/N\|_1=o(1)$$ uniformly in the corridor. In the balanced tensor action the scalar phase cancels. Telescope the fixed number of tensor factors, with other-leg contractions commuting with the designated error. Thus the mean squared comparison error for the actual tensor loop versus the anti-Wick character of the signed conjugacy total tends to zero uniformly in the corridor.

The exact real deficit for a unitary acting on $g_i$ is $u_i^2-\Re\langle g_i,\rho_k(W_l)g_i\rangle
=\frac12\|(\rho_k(W_l)-I)g_i\|^2$. Combine the corridor energy $E_{\rm cor}(\xi_0)$ with the just established comparison by Cauchy--Schwarz to conclude that the average over $i$ and $l\in\mathcal C_N$ of $$u_i^2-\Re\langle g_i,\mathcal A_N^{\xi_0,\otimes 2k}
                              (e(l\cdot u))g_i\rangle$$ is $o(1)$, where $u$ is the signed conjugacy total. The square product Dirichlet kernel has nonnegative real deficit from one, bounded below by a fixed positive constant outside $|u|\le C/L_N$. The positive coherent frame identity gives the nonlinear aperture mass bound $$d^{-1}\sum_i\langle g_i,A_{C/L_N}^{\xi_0}g_i\rangle
                  =b_0-o(1)=1-o(1).$$ The actual graph-pressure trace estimate for the shifted physical coherent grids is uniform in the base, by the equal-area cell coupling. It gives $$0\le A_{C/L_N}^{\xi_0}\le I,\qquad
        \operatorname{Tr} A_{C/L_N}^{\xi_0}
                         \le C_k N^{\,2k-\alpha D_k}.$$

Finally lift this aperture to physical sections as $\mathscr A=J A_{C/L_N}^{\xi_0}J^*$. Since $J$ is an isometry, $\mathscr A$ is a positive contraction of finite trace equal to the fibre aperture trace. The average quadratic difference between the columns of $G$ and $JG_0$ satisfies $$\begin{split}
 \frac1d\sum_i\big|\langle G_i,\mathscr A G_i\rangle
               -\langle Jg_i,\mathscr A Jg_i\rangle\big|
 &\le(\|G\|_{2,d}+\|JG_0\|_{2,d})
                    \|G-JG_0\|_{2,d}\\
 &=O(\eta_N).
 \end{split}$$ The original columns $G_i$ are globally orthonormal, so Bessel's trace inequality gives $$d(1-o(1))\le\sum_i\langle G_i,\mathscr A G_i\rangle
     \le\operatorname{Tr}\mathscr A
     =\operatorname{Tr} A_{C/L_N}^{\xi_0}.$$ This proves [\[eq:native-future-singular-count\]](#eq:native-future-singular-count){reference-type="eqref" reference="eq:native-future-singular-count"} without loss in $s$ or in the number of columns. ◻
:::

::: corollary
[]{#cor:native-future-algebraic-count label="cor:native-future-algebraic-count"} For each fixed $c>0$, the algebraic number of eigenvalues of the actual finite-cylinder transfer with $1-|z|^2\le N^{-c}$ is at most $C_cN^{\,2k-\alpha D_k}$.
:::

::: proof
*Proof.* Let $S_{\rm eig}$ be the invariant generalized eigenspace of that band, of dimension $d'$. At $m_0=\lfloor N^c\rfloor$ the contraction $\mathcal L_{N,v}^{m_0}|_{S_{\rm eig}}$ has eigenvalue squared moduli at least $(1-N^{-c})^{m_0}\ge e^{-2}$ for all large $N$. The squared Frobenius norm of its Schur form is at least $e^{-2}d'$ by its diagonal entries. All its singular values are at most one, so a fixed positive fraction of them have squared value at least $e^{-2}/2$. By the singular variational principle the corresponding full operator singular values are at least as large as those of the restriction. Apply Theorem [\[thm:native-future-singular-rank\]](#thm:native-future-singular-rank){reference-type="ref" reference="thm:native-future-singular-rank"} at clock $m_0$ with that fixed positive threshold. This counts all algebraic multiplicities, including generalized eigenvectors, without any condition number estimate for an eigenbasis. ◻
:::

::: corollary
[]{#cor:native-future-low-rank-powers label="cor:native-future-low-rank-powers"} For every fixed $A_0>0$ and uniformly on any fixed positive Heisenberg band $m\asymp N$, the actual finite-cylinder transfer power has an operator-norm $N^{-A_0}$ approximation by a matrix of rank $O_{A_0}(N^{\,2k-\alpha D_k})$. Moreover $$\label{eq:native-future-nuclear-norm}
       \|\mathcal L_{N,v}^m\|_1=O(N^{\,2k-\alpha D_k}),$$ where $\|\cdot\|_1$ is the ordinary finite word-space trace norm.
:::

::: proof
*Proof.* Fix $0<\beta<1/2$ and take an integer $q$ so large that $q\beta>A_0$. Put $m_0=\lfloor m/q\rfloor$. This is still in a fixed positive Heisenberg band. Theorem [\[thm:native-future-singular-rank\]](#thm:native-future-singular-rank){reference-type="ref" reference="thm:native-future-singular-rank"} gives $s_{r_N+1}(\mathcal L^{m_0})\le N^{-\beta}$ for $r_N=\lceil C N^{2k-\alpha D_k}\rceil$. Use the product inequality $s_{i+j-1}(AB)\le s_i(A)s_j(B)$: restrict to the good singular subspace of $B$ of codimension $j-1$, then additionally require its image to lie in a good subspace of $A$ of codimension $i-1$, losing at most that many dimensions. The variational principle gives the inequality. Iterating over $q$ factors proves $s_{q r_N+1}((\mathcal L^{m_0})^q)\le N^{-q\beta}$; the remaining power is a contraction. Truncating the singular value decomposition proves the first assertion. The finite word-space dimension is polynomial in $N$ since $v=O(\log N)$. Take $A_0$ larger than that dimension exponent to make the sum of all remaining singular values negligible. The leading singular values are bounded by one and their count is $O(r_N)$. This proves [\[eq:native-future-nuclear-norm\]](#eq:native-future-nuclear-norm){reference-type="eqref" reference="eq:native-future-nuclear-norm"}. ◻
:::

For degree two, the certified exponent $\alpha=1/2+10^{-175}$ and explicit pressure bound $2-10^{-244}<D_2<2$ give $4-\alpha D_2<3-10^{-175}$. In particular we have a subcubic near-unit algebraic count and a subcubic-rank approximation of the actual finite future transfer on Heisenberg clocks, including arbitrary fixed inverse-power operator accuracy.

For the genuine normalized all-periodic-twist tensor moment, choose a fixed $0<c<1$ and $v=C_v\log N$ large enough also for the earlier exact periodic word-trace approximation. The eigenvalues outside the near-unit band in Corollary [\[cor:native-future-algebraic-count\]](#cor:native-future-algebraic-count){reference-type="ref" reference="cor:native-future-algebraic-count"} contribute at most $N^{2k}k_0^v (1-N^{-c})^{m/2}=o(1)$ to the finite trace, uniformly on a positive Heisenberg band; the trace of a finite power always counts eigenvalue powers algebraically. The true periodic word replacement error is $O(m N^{2k}e^{-bv})=o(1)$, and the fixed Markov boundary error is $O(N^{2k}e^{-b'm})$. The exact periodic base normalization differs from its exponential count by $1+O(\lambda^{-m})$. Thus the same $O(N^{2k-\alpha D_k})$ upper bound applies to the true all-periodic-twist averaged tensor moment. This is not necessarily a sharper scalar moment bound than those obtained from lower-degree moments. In particular it is not an asymptotic fourth-moment formula.

The nuclear estimate [\[eq:native-future-nuclear-norm\]](#eq:native-future-nuclear-norm){reference-type="eqref" reference="eq:native-future-nuclear-norm"} also bounds $|\operatorname{Tr}(M\mathcal L_{N,v}^m)|$ by $O(N^{2k-\alpha D_k})$ for every matrix marker $M$ of operator norm at most one on the finite word space. Any identification of a particular physical marked observable with such a bounded marker requires a separate argument. The transfer results above do not apply directly to the hard ordinary Green compression, nor do they select or evaluate the distinguished fixed-twist unmarked canonical statistic.

### A direct Schur-basis proof of the algebraic near-peripheral count

**Actual finite-transfer theorem.** Consider the true physical dual Bloch bundle and its fixed scalar Parry future coding. For fixed balanced tensor degree $k$, the fibre Hilbert dimension is $N^{2k}$. Let $L_{N,v}$ be the normalized predecessor transfer with the unitary length-$v$ cylinder representative cocycle $A_v^+$ and the true scalar Parry probabilities, acting on functions depending on the first $v-1$ future symbols. Fix $a>0$ and choose $v=\lceil C_a\log N\rceil$, where $C_a$ is sufficiently large that the uniform true-cocycle approximation is $O(N^{-a/2})$. Let $M_{N,v}(a)$ count the eigenvalues satisfying $1-|z|^2\le N^{-a}$, with their algebraic multiplicities. The signed-additive collision and supercritical holonomy theorems yield $$M_{N,v}(a)\le C_{k,a} N^{2k-\alpha D_k},
 \qquad \alpha=\tfrac12+10^{-175},
 \qquad
 D_k=-\frac{2P_{L^{\times(2k-1)}}(\Psi_k)}{\log\lambda}.
\label{eq:finite-future-algebraic-1}$$ In particular at $k=2$, the literal pressure estimate gives $$M_{N,v}(a)\le C_a N^{3-10^{-175}}.
\label{eq:finite-future-algebraic-2}$$ The result concerns the actual finite normalized future approximants used in the true all-periodic-twist trace formula. It is not a count for the full Hölder-space transfer at fixed $N$ as $v\to\infty$, the hard Green compression, or the fixed-twist propagator. The argument requires no normality, resolvent bound, or orthogonality of eigenvectors.

#### Uniform finite-word smoothing.

Use the fixed primitive finite-state scalar Parry Markov chain, with stationary probabilities $\pi_i>0$. In the chosen future chart, $$(L_{N,v}f)(x)=\sum_{\sigma y=x}p(y\mid x) A_v^+(y)f(y).$$ The cocycles $A_v^+$ are unitary and uniformly Hölder for a fixed weakened symbolic metric. The scalar predecessor probabilities depend only on the initial symbol of $x$ and the predecessor path. Jensen's inequality and shift invariance imply that $L_{N,v}$ is an $L^2$ contraction, where $L^2$ is with respect to the stationary Parry probability.

For any word function $f$ depending on at most $v-1$ symbols and $t\ge v$, there is a uniform estimate $$\|L_{N,v}^t f\|_\infty+[L_{N,v}^t f]_\theta\le C\|f\|_2 ,
 \qquad 0<\theta<1 .
\label{eq:finite-future-algebraic-3}$$ Indeed a predecessor prefix $w$ of length $t$, conditional on the terminal future $x$ beginning with symbol $i=x_0$, has probability $$\mathbb P(w\mid i)=\mathbb P(w,i)/\pi_i
                     \le \mathbb P(w)/\min_i\pi_i.$$ The conditional law has this form by the Markov property, independently of the remainder of the future. The value of $f$ is determined by $w$ alone, so its conditional squared average is at most $(\min_i\pi_i)^{-1}\|f\|_2^2$. Cauchy--Schwarz and exact unitarity of the cocycle products yield the sup bound.

If two terminal futures agree in the first $r\ge1$ symbols, their permissible prefixes and predecessor probabilities coincide. For a common prefix and date $0\le j<t$, the two sequences agree in their first $t-j+r$ symbols. The uniform Hölder bound implies that the difference of the date-$j$ unitary matrices has norm at most $C\theta^{t-j+r}$. Telescoping the product of these unitaries gives a difference bounded by $C'\theta^r$ by summation of the geometric series, independently of $t,v,N$. The values of $f$ agree exactly; summation with the common predecessor probabilities and conditional Cauchy--Schwarz proves the seminorm bound. For $r=0$ the sup bound is sufficient. Thus no regularity of the original $f$ is required.

#### Orthogonal Schur columns and genuine regularized sections.

Let $E$ be the invariant generalized spectral subspace corresponding to the band in [\[eq:finite-future-algebraic-1\]](#eq:finite-future-algebraic-1){reference-type="eqref" reference="eq:finite-future-algebraic-1"}; put $M=\dim E$ and $\delta_N=N^{-a}$. Choose an orthonormal Schur basis $q_1,\ldots,q_M$ for the restriction to $E$ in the stationary $L^2$ inner product, taken linear in its first entry. If $z_j$ is the $j$-th diagonal value, then $\langle L_{N,v}q_j,q_j\rangle=z_j$. The full transfer is a contraction. Consequently every column satisfies $$\begin{aligned}
 \|L_{N,v}q_j-z_j q_j\|_2^2
 &=\|L_{N,v}q_j\|_2^2-|z_j|^2\le \delta_N, \label{eq:finite-future-algebraic-4}\\
 \|A_v^+q_j-z_j q_j\circ\sigma\|_2^2
 &=1+|z_j|^2-2\Re(\overline z_j\langle L_{N,v}q_j,q_j\rangle)
 =1-|z_j|^2 . \label{eq:finite-future-algebraic-5}
\end{aligned}$$ Equation [\[eq:finite-future-algebraic-5\]](#eq:finite-future-algebraic-5){reference-type="eqref" reference="eq:finite-future-algebraic-5"} is the exact conditional-expectation covariance identity, valid here despite the nonzero Schur off-diagonal entries. No exceptional subset of columns is discarded.

Put $g_j=z_j^{-v}L_{N,v}^v q_j$. For large $N$, $z_j\ne0$ and $|z_j|^{-v}\le2$, uniformly since $v=O(\log N)$. Telescoping [\[eq:finite-future-algebraic-4\]](#eq:finite-future-algebraic-4){reference-type="eqref" reference="eq:finite-future-algebraic-4"} using contraction gives $$\|g_j-q_j\|_2\le 2v\sqrt{\delta_N}=o(1).$$ By [\[eq:finite-future-algebraic-3\]](#eq:finite-future-algebraic-3){reference-type="eqref" reference="eq:finite-future-algebraic-3"}, the sup norms and Hölder seminorms of $g_j$ are uniformly bounded. The unit vector $f_j=g_j/\|g_j\|_2$ retains these bounds, with $\|f_j-q_j\|_2\le C v\sqrt{\delta_N}$. From [\[eq:finite-future-algebraic-5\]](#eq:finite-future-algebraic-5){reference-type="eqref" reference="eq:finite-future-algebraic-5"} and the isometry of the shift, $$\|A_v^+f_j-z_j f_j\circ\sigma\|_2\le C v\sqrt{\delta_N}.$$ Replacing the cylinder cocycle by the true unitary $A^+$ costs at most $Ce^{-bv}$ in $L^2$, for a fixed $b>0$. Undo the true future gauge, the almost-everywhere bijective two-sided Parry coding, and the actual fibre charts. This yields a common isometry of future $L^2$ into true physical sections over Haar base. Write $Q_j$ for the images of the original $q_j$, and $F_j$ for the images of $f_j$. Thus the $Q_j$ are orthonormal sections and the $F_j$ are uniformly regular in the symbolic charts: $$\|F_j-Q_j\|_2\le C v\sqrt{\delta_N},\qquad
 \|A(\xi)F_j(\xi)-z_jF_j(B\xi)\|_2
          \le C(v\sqrt{\delta_N}+e^{-bv})=:\varepsilon_N .
\label{eq:finite-future-algebraic-6}$$ The earlier physical short-holonomy regularization applies to the uniform Hölder and sup bounds and the covariance residual [\[eq:finite-future-algebraic-6\]](#eq:finite-future-algebraic-6){reference-type="eqref" reference="eq:finite-future-algebraic-6"}. Its argument uses these hypotheses, not a genuine eigenvector equation. Specifically, averaging the transport back from nearby fibres gives continuous $F_{*,j}$ with $$\begin{aligned}
 \|F_{*,j}-F_j\|_2 &\le C\varepsilon_N(1+|\log\varepsilon_N|),\\
 \sup_\xi |\|F_{*,j}(\xi)\|-1|
 &\le C\sqrt{\varepsilon_N}(1+|\log\varepsilon_N|)^2.
\end{aligned}$$ The same bound holds for pointwise transport along bounded stable or unstable displacements. Here $\varepsilon_N=O(N^{-a/2}\log N)$ and the inverse phase factors $|z_j|^{-m}$ remain bounded for logarithmic comparison times. Actual approximate winding invariance at zero follows uniformly on every fixed polynomial library, with an inverse-power error up to logarithms. In particular the common polynomial one-design is included by taking a sufficiently large constant multiple of $\log N$ for the comparison length. Consequently the vectors $$X_j=F_{*,j}(0)/\|F_{*,j}(0)\|$$ are true unit vectors at twist zero with uniform vanishing frame RMS and supercritical corridor loop defects. We do not assert orthogonality of these $X_j$.

#### A common isometric lift and the positive aperture trace.

For each base $\xi$ choose a measurable bounded fundamental lift relative to zero, decompose its real displacement into the stable and unstable directions, and use the actual stable-then-unstable physical holonomy transports along this path. Let $J_\xi$ be the resulting tensor unitary from the distinguished fibre $\mathcal H_0$ to the fibre at $\xi$. Set $(JX)(\xi)=J_\xi X$. This is a common linear isometry of $\mathcal H_0$ into the physical section $L^2$, since each map is unitary and Haar is a probability measure. Continuity at the boundary of the measurable path choice is unnecessary.

Apply the bounded-path pointwise regularization along the two legs, using unitarity, to obtain $$\sup_\xi\|F_{*,j}(\xi)-J_\xi F_{*,j}(0)\|
              \le C\sqrt{\varepsilon_N}(1+|\log\varepsilon_N|)^2 .$$ Normalize the vector at zero, use the norm estimate for $F_{*,j}$, and combine with [\[eq:finite-future-algebraic-6\]](#eq:finite-future-algebraic-6){reference-type="eqref" reference="eq:finite-future-algebraic-6"}. We have $$\|Q_j-JX_j\|_2=o(1)
\label{eq:finite-future-algebraic-7}$$ uniformly in the entire Schur family, without a dimension factor.

By the actual scalar supercritical holonomy character theorem, the one-design marginal bound and positive Dirichlet localization, these $X_j$ have $$\langle X_j,A_{r_N}X_j\rangle=1-o(1),\qquad
 r_N=C N^{-\alpha},$$ where $A_{r_N}$ is the positive anti-Wick aperture for the signed conjugacy total $|u|\le r_N$ at the distinguished fibre. The scalar quadratic character phase cancels in balanced tensor adjoints. The exact signed-additive collision trace theorem gives $$0\le A_{r_N}\le I,\qquad
            \operatorname{Tr}A_{r_N}\le C_k N^{2k-\alpha D_k}.
\label{eq:finite-future-algebraic-8}$$ The lifted operator $J A_{r_N}J^*$ is a positive contraction on the physical section Hilbert space, of finite trace $\operatorname{Tr}A_{r_N}$ because $J^*J=I$. Equation [\[eq:finite-future-algebraic-7\]](#eq:finite-future-algebraic-7){reference-type="eqref" reference="eq:finite-future-algebraic-7"} gives $$\langle Q_j,J A_{r_N}J^*Q_j\rangle
 \ge \langle JX_j,J A_{r_N}J^*JX_j\rangle
           -2\|Q_j-JX_j\|_2=1-o(1).$$ Summation over the *original* orthonormal $Q_j$ and the Bessel trace inequality yield $$(1-o(1))M
   \le \sum_{j=1}^{M}\langle Q_j,J A_{r_N}J^*Q_j\rangle
   \le \operatorname{Tr}A_{r_N}.$$ Together with [\[eq:finite-future-algebraic-8\]](#eq:finite-future-algebraic-8){reference-type="eqref" reference="eq:finite-future-algebraic-8"}, this proves [\[eq:finite-future-algebraic-1\]](#eq:finite-future-algebraic-1){reference-type="eqref" reference="eq:finite-future-algebraic-1"}--[\[eq:finite-future-algebraic-2\]](#eq:finite-future-algebraic-2){reference-type="eqref" reference="eq:finite-future-algebraic-2"}. The common path isometry avoids replacing a section-space orthogonal family by an assumed orthogonal family of point evaluations. The spectral count therefore includes all generalized eigenvectors.

#### Periodic moment consequence and limitation.

For $0<a<1$, enlarge $C_a$ so that the approximation error of the finite periodic trace is $o(1)$ uniformly for $m\asymp N$. The word space has polynomial dimension at most $N^{2k}k_0^v$, and each eigenvalue off the indicated band contributes at most $(1-N^{-a})^{m/2}$ in absolute trace. The trace of each finite matrix power is the sum of these powers with algebraic multiplicities, even in the presence of Jordan blocks. The exact periodic word trace formula then gives $$D_m^{-1}\sum_{\xi\in\operatorname{Fix}B^m}
             |\operatorname{Tr}U_{\xi,m}|^{2k}
 \le C_{k,a} N^{2k-\alpha D_k}
        +N^{O(1)}e^{-c N^{1-a}}+o(1).$$ This is a consequence, not an improved moment estimate: for $k=2$, the established second moment and the pointwise bound $|\operatorname{Tr}U|\le N$ already imply an $O(N^2)$ fourth-moment upper bound. The new assertion is an algebraic near-unit spectral count independent of trace cancellation, not an asymptotic fourth moment or a transfer gap. No count for the hard Green compression follows from this proof, since its vectors have not been shown to give the uniformly regular dual sections used here.
