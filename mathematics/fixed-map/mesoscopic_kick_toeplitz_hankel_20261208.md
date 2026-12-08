# A mesoscopic Toeplitz–Hankel transition for the fixed kicked cat

**Scope.** The observable below is a matrix of **transitions between two spectral windows**, not the set of spacings inside either window. For the unmodified propagator at the prescribed coupling, its squared singular values have two different limiting laws: the squared symmetric Toeplitz law at equal or antipodal centers, and the squared Hankel law at fixed nonresonant separation. Near either resonance we identify the complete detuning profile. The widths tend to zero but are much larger than $1/\log N$. No randomness or coupling average is introduced into the physical model. The microscopic pair law, TRACE-005, and the full Sine₂ conjecture remain open.

## 1. Statement

Write $U_N=e^{i\tau N A_N}M_N$, $\tau=10^{-80}$, and let $N$ tend to infinity through odd integers. We use **turns** for arc coordinates: $U_N\psi_j=e^{2\pi i x_j}\psi_j$, $x_j\in\mathbb R/\mathbb Z$. Let $I,J$ have common normalized length $w=w_N$ and center separation $\Delta_N$ (center of $J$ minus center of $I$). Define the spectral projections $P_I,P_J$, $n_I=\mathrm{rank}(P_I)$, and $B=P_I A_N P_J:\mathrm{ran}(P_J)\to\mathrm{ran}(P_I)$.

The normalizer is the power spectrum of the **actual** classical kick observable:
$$
 S_\tau(\omega)=\sum_{k\in\mathbb Z} e^{ik\omega}
      \int_{\mathbb T^2} a(x)a(F^kx)\,dx .
$$
Here $\omega$ is in radians. All eigenvalues in the following empirical law are counted on $\mathrm{ran}(P_I)$, including its zero eigenvalues. The traces $\mathrm{Tr}$ and $\mathrm{tr}_N=N^{-1}\mathrm{Tr}$ are distinguished throughout.

**Theorem.** Suppose $w\to0$ and $w\log N\to\infty$. Then $n_I/(Nw)\to1$, uniformly in the center. Let $e_N\in[-1/2,1/2]$ be a signed representative of $2\Delta_N\bmod 1$ nearest zero (the tie is immaterial).

1. If $e_N/w\to z\in\mathbb R$, the empirical eigenvalue law of $BB^*/[wS_\tau(2\pi\Delta_N)]$ converges weakly and in every fixed moment. Its limit is the limiting **mean empirical squared singular-value law** of a real symmetric Gaussian Toeplitz matrix restricted between two $n$-site windows displaced by $\lfloor zn/2\rfloor$ sites, with entries normalized by $n^{-1/2}$.
2. At $z=0$ this is the square-image of the symmetric Toeplitz law $\gamma_T$. For $|z|\ge2$, or for $|e_N|/w\to\infty$, it is the square-image of the symmetric Hankel law $\gamma_H$. In particular all fixed separations other than $0,\frac12$ are generic. At exactly $I=J$ the **signed** eigenvalues of $P_I A_N P_I/\sqrt{wS_\tau(0)}$ themselves converge to $\gamma_T$.
3. The second moment of the squared-channel law is
$$
  2+\mathbb P\bigl\{\left|X_1+X_2-X_3+z\right|\le 1/2\bigr\},
$$
where the $X_i$ are independent uniforms on $[-1/2,1/2]$; the extra term is zero in the generic regime. In particular it equals $8/3$ at exact resonance and $2$ generically.
4. Uniformly in $\omega$,
$$
 \left|S_\tau(\omega)-
    \left(\frac{66033}{160000}-\frac7{10^6}\cos\omega\right)\right|<10^{-59}.
$$
Thus all normalizations use a function bounded between $0.4$ and $0.42$. This fixed-$\tau$ error estimate concerns **classical correlations**, not the error of removing the kick from the quantum propagator.

At the boundary scale $w=C/\log N$, for each sufficiently large fixed $C$ and every pair of centers, at least $cNw$ singular values of $B$ exceed $c\sqrt w$. This rank statement does not assert convergence of the distribution at the boundary scale.

The matrix laws $\gamma_T,\gamma_H$ are the established laws of [Bryc, Dembo and Jiang](https://doi.org/10.1214/009117905000000495). Our comparison is proved through matching moments, not from numerical resemblance. In particular the physical spectrum is not being sampled from either ensemble.

## 2. Short-clock transfer for this quantization

The source [ordinary symbol and physical map, §1](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md) gives
$$
\begin{gathered}
 F=\phi_{-a}^{\tau/(2\pi)}\circ L,\qquad
 L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\\
 a(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100-1/10+
             r(q+1/2)\cos(2\pi p-\alpha)/100,\\
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q),\qquad e^{i\alpha}=(-3+4i)/5 .
\end{gathered}
$$
In this ordinary Weyl convention $A_N=Q_N(a)$; the half shift is essential. The symbol has zero spatial mean. The two quantum inputs are the [ordinary fixed-time Egorov and trace calculus, §2](../spectral_research/proofs/research_round3_2026_10_21/subprincipal_stability_theorem.md) and the [all-Weyl physical pressure bound, Theorem 5.1](../spectral_research/proofs/research_round2_2026_10_20/fermionic_twisted_pressure.md). Only logarithmic clocks will be needed. We state their use explicitly.

Fix an integer $r\ge1$. There are $\kappa_r,\delta_r>0$ such that, for $|k_i|\le Q=\lfloor\kappa_r\log N\rfloor$, the normalized trace
$$
 \mathrm{tr}_N(U_N^{k_1}A_N\cdots U_N^{k_r}A_N)
$$
is $O_r(N^{-\delta_r})$ when $\sum k_i\ne0$. At balance $\sum k_i=0$, it equals
$$
 \int\prod_{i=1}^r a(F^{t_i}x)\,dx+O_r(N^{-\delta_r}),
 \qquad t_i=k_1+\cdots+k_i ,
 \tag{1}
$$
up to simultaneous reversal of the times depending on the conjugation convention. A common time shift does not change the integral. The convention for $t_i$ attaches time $t_i$ to the kick after $U^{k_i}$.

Indeed cyclically move the total unitary to one side. Each conjugated kick has a symbol pulled back for at most $rQ$ steps. Iterating one-step Egorov and the ordinary Weyl product rule gives operator error $O_r(N^{-1}e^{C_r Q})$, since all fixed derivative seminorms grow at most exponentially in time. The resulting product symbol has absolute Fourier sum $O_r(e^{C_r Q})$. At nonzero total time $m$, Theorem 5.1 bounds every unnormalized Weyl-twisted trace by $C_\eta e^{(P_*+\eta)|m|}+2(0.421)^{|m|}$, using adjoints for negative $m$. At zero time the normalized trace is the classical integral up to an alias error $O_r(N^{-1}e^{C_rQ})$. Taking $\kappa_r$ small gives (1) without an omitted deck term. Uniformity in **growing** $r$ is not required.

## 3. Absolute correlations and the positive normalizer

The following direct computation avoids a nonquantitative continuity radius in the tiny but fixed coupling. On the nonconstant ordinary Fourier modes $n=(k,l)$, let $D=L^\mathsf T,\ \lambda=3+2\sqrt2$, and define
$$
 u=(k-l/\sqrt2)/2,\quad s=(k+l/\sqrt2)/2,\quad
 d=|u|+|s|=\max(|k|,|l|/\sqrt2),\quad v=|s|-|u| .
$$
Use the weighted sequence norm $\sum_n |\widehat f(n)|e^{0.1v(n)}$. The bare composition $T_0e_n=e_{Dn}$ has column ratio
$$
 e^{-0.1[(\lambda-1)|u|+(1-\lambda^{-1})|s|]}
 \le e^{-0.033|n|_1}.
$$
Since $d\ge1/\sqrt2$ for $n\ne0$, $\|T_0\|<0.945$. Write $T f=f\circ F$. The finite Fourier sum of $a$ has $\sum|\widehat a|<3$ and $|k|+|l|\le10$. On the complex strip $\max|\Im x_j|\le0.25$, the Hamiltonian vector field is bounded in sup norm by $2\pi\cdot 10\cdot3 e^{2\pi(0.25)10}<10^{10}$. ODE continuation therefore gives $\|\phi_{-a}^{\tau/(2\pi)}-\mathrm{id}\|_\infty<e_0=10^{-69}$ on the strip of width $0.2$.

Let $h_n=e^{2\pi i n\cdot(\phi-\mathrm{id})}-1$. Its $j$-th Fourier coefficient is bounded by
$2\pi |n|_1 e_0 e^{2\pi |n|_1 e_0} e^{-0.4\pi |j|_1}$ by Cauchy. The output mode $D(n+j)$ costs at most $e^{-0.033|n|_1+0.6|j|_1}$ relative to input weight, because $|v(x+y)-v(x)|\le d(y)$, $d(Dj)\le\lambda d(j)$. The geometric sum over $j$ is $<11$, and $\sup_{x\ge0} x e^{-(0.033-2\pi e_0)x}<12$. Thus
$\|T-T_0\|<10^{-65}$, $\|T\|<0.95$ on the mean-zero modes. Volume preservation keeps them invariant. The weighted extension agrees coefficientwise with physical $L^2$ composition on the intersection of the spaces: finite Fourier cuts converge in both norms, and composition is unitary in $L^2$. Multiplication by $a$ is bounded on the full weighted space, including constants, since a shift by $j$ costs at most $e^{0.1d(j)}$. Projection $P$ onto constants has norm one and $\|T^h-P\|\le 0.95^h$, including $h=0$.

Both the weighted norm of $a$ and the dual norm of $f\mapsto\int af$ are $<10$. Telescoping the powers gives
$2\sum_{k\ge1}|C_k(T)-C_k(T_0)|\le 200\cdot10^{-65}/(1-0.95)^2<10^{-59}$, with $C_k=\int a T^k a$. Correlations are even and exponentially decaying; $S_\tau$ is real analytic.

For the bare correlations put $H(k)=4\widehat r(k)$: $4$ at 0, $2$ at $\pm1$, $-2$ at $\pm7$, $-1$ at $\pm6,\pm8$, and zero elsewhere. The Gaussian-integer coefficients $z=4000\widehat a$ are
$$
\begin{aligned}
z(k,0)&=2000\,1_{|k|=7}+100H(k)-400\,1_{k=0}-5i[H(k-1)-H(k+1)],\\
z(k,l)&=(-3-4il)(-1)^kH(k)\quad (l=\pm1).
\end{aligned}
$$
There are 32 occupied modes, $\sum|z|^2=6603300$, and $\sum z_n\overline{z_{Dn}}=-56$. The only internal edges are $(1,1)\mapsto(1,-1)$ and its negative. After two steps each initial occupied mode is in the strict expanding cone $k l<0,\ |l|>1$, which is forward invariant. Thus there are no internal jumps of length $\ge2$. Dividing by $4000^2$ proves the stated normalizer. These finite identities are exactly reproducible.

## 4. Window projectors and a positive transition estimate

For a degree $Q$ periodic Selberg majorant and minorant of an arc $I$, write $f=U_I$, $E_I=U_I-L_I$. They satisfy
$$
  0\le 1_I\le f,\quad 0\le f-1_I\le E_I,\quad
  \int E_I\le 2/(Q+1),\quad \int f\le |I|+1/(Q+1).
$$
Here and below integrals in angle variables use normalized Haar measure. These are the standard trigonometric interval bounds; see [Vaaler, *Some extremal functions in Fourier analysis*](https://doi.org/10.1090/S0273-0979-1985-15349-2). Endpoints can alternatively be handled by infinitesimal enlargement and monotone limits. Since $E_I\ge0$, its coefficients are bounded by its integral; summing its $2Q+1$ coefficients gives $\|E_I\|_\infty=O(1)$, and $\|f\|_\infty=O(1)$.

Define the positive two-angle measure
$$
 \mu_N=\frac1N\sum_{j,k}|\langle\psi_j,A_N\psi_k\rangle|^2
             \delta_{(x_j,x_k)} .
$$
Its rectangular masses are basis-independent, also at multiplicities. By (1) with $r=2$, the Fourier coefficients in the degree-$Q$ box differ by $O(N^{-\delta})$ from those of
$S_\tau(2\pi(x-y))\,dx\,dy$. For arcs of lengths $u,v$ and majorants $f,g$, the scalar product difference satisfies $0\le fg-1_I1_J\le E_Ig+fE_J$. Apply the Fourier comparison to all three polynomial products. Their coefficients are uniformly bounded, and the classical density is bounded. This proves
$$
 \left|\mu_N(I\times J)-\int_{I\times J}S_\tau(2\pi(x-y))dx\,dy\right|
 \ll (u+v)/Q+Q^{-2}+Q^2N^{-\delta}.
 \tag{2}
$$
The same argument for one window with the unmarked twisted trace yields
$\mathrm{rank}(P_I)/N=u+O(Q^{-1}+QN^{-\delta})$. Thus the normalization $n_I\sim Nw$ is justified, and (2) gives the hard-arc lower $\mathrm{Tr}(BB^*)\gg Nw^2$ at $w=C/\log N$ for sufficiently large $C$, regardless of the centers.

## 5. Connected correlations and dimension of the contributing sets

For each fixed $r\ge2$ define the ordinary joint cumulant $K_r(t_1,\ldots,t_r)$ of the real random variables $a\circ F^{t_i}$ on the area probability space. No temporal independence is assumed. The first cumulant vanishes. For every fixed $r$, with one time anchored, $K_r$ is absolutely summable in the other $r-1$ integer times. In fact choose a largest chronological gap $h$ and separate the times into its two nonempty sides. In the stationary expectation of any subset meeting both sides, the ordered product is evaluated by alternating the bounded multiplication by $a$ and nonnegative Koopman powers. Replacing the power across the cut by $P$ gives the product of the two marginal expectations with error $O_r(0.95^h)$, by §3. Apply the moment-cumulant polynomial also to an independent product of the left and right tuples. Its mixed joint cumulant is zero; each of its subset moments differs by at most this same error. It follows that
$$
 |K_r(t_1,\ldots,t_r)|\ll_r 0.95^{(\max t_i-\min t_i)/(r-1)} .
$$
The estimate covers repeated times. Summability follows by polynomial growth of the number of tuples of bounded span.

Expand the classical balanced moment in (1) as the sum over partitions of the kick slots of products of these cumulants. Partitions with singletons vanish. Use cyclic angle coordinates $x_1,\ldots,x_r$ and edges $d_i=x_{i+1}-x_i$ modulo one, $x_{r+1}=x_1$. With $t_i=\sum_{j\le i}k_j$, balance gives $\sum k_i x_i=-\sum t_i d_i$. For a block $D$ of the partition, stationarity gives the constraint
$$
                         \sum_{i\in D}d_i=0\pmod1 .
 \tag{3}
$$
More precisely, its cumulant array is the Fourier transform on these edge coordinates of Haar measure on (3) times a bounded density: eliminate one edge in $D$, and sum the absolutely convergent Fourier series of $K_{|D|}$ with its corresponding time anchored at zero. Signs can be reversed if (1) uses the opposite convention. For a two-member block the density in its one free increment $d$ is exactly $S_\tau(2\pi d)$, which is even. Take the product over disjoint blocks and an independent uniform starting $x_1$. Its Fourier coefficients are precisely the given balanced partition contribution, and nonbalanced coefficients vanish by rotation. Thus the representation holds for bounded-degree polynomial window tests; it does not assert positivity of arbitrary four- or higher-point spectral weights.

A partition into $b$ blocks has dimension $r+1-b$ in the angular variables, with no lattice index multiplier. Indeed in each block assign all but its last cyclically encountered edge freely and fix the last by (3). Global closure is automatic. In place of the free edges use the vertex immediately after each free edge and the starting vertex as coordinates. This is a triangular affine change with determinant one in absolute value, with Haar inverse obtained by walking along the cycle. Any prescribed vertex can be chosen as the starting one. Consequently products of windows with $L^1=O(w),L^\infty=O(1)$ integrate in absolute value to $O_r(w^{r+1-b})$. If at least one slot has $L^1=O(1/Q)$, choose it first and the bound is $O_r(w^{r-b}/Q)$.

### From the positive polynomials back to hard noncommuting projectors

Set $r=2p$, $Q=\lfloor\kappa_{2p}\log N\rfloor$ and $H(f,g)=g(U_N)^{1/2}A_N f(U_N)A_N g(U_N)^{1/2}$. For brevity $f(U_N)$ denotes the multiplier taking value $f(x_j)$ on eigenphase $x_j$. With alternating Selberg majorants $f,g$, the expansion of $\mathrm{tr}_N H(f,g)^p$ costs $O_p(Q^{2p}N^{-\delta_{2p}})$ in (1). All $b\le p$, hence its size is $O_p(w^{p+1})$ when $w\log N\to\infty$. With $E_I$ in place of $f$, the bound is $O_p(w^p/Q+Q^{2p}N^{-\delta_{2p}})$. These estimates also give $O_{p,C}(w^{p+1})$ at $w=C/\log N$, since the degree depends only on the fixed moment and the majorants still have integral $O_{p,C}(w)$.

When $f$ is replaced by $1_I$, the positive matrix difference in $H$ is $\le H(E_I,g)$ in Loewner order. Telescoping the $p$-th power and using Schatten Hölder and monotonicity of Schatten norms on positive matrices bounds the change in normalized trace by
$$
     p\|H(f,g)\|_{p,N}^{p-1}\,\|H(E_I,g)\|_{p,N}.
$$
The notation $\|X\|_{p,N}=(\mathrm{tr}_N|X|^p)^{1/p}$ is used. Interchange the two window roles to replace $g$; any remaining hard factor is bounded by the corresponding majorant using the same positive-matrix comparison. The error is $o(w^{p+1})$ for $wQ\to\infty$. In the classical partition integrals ordinary scalar telescoping with the special error slot first costs $O_p(w^p/Q)$. This proves the claimed order of the hard-window approximation. It avoids multiplying signed minorants, or applying a positive-measure comparison to an arbitrary cyclic trace.

In particular $\mathrm{Tr}|B|^{2p}\ll_{p,C}Nw^{p+1}$ at $w=C/\log N$: directly dominate $B$ on both sides by the smoothed block using $P_I f(U_N)^{-1/2}$, $P_J g(U_N)^{-1/2}$, which are contractions (zero on the respective complements). Use $p=2$, the first-moment lower from (2), and $\mathrm{rank}(P_I)=O(Nw)$. Singular values below $a\sqrt w$ contribute at most $O(a^2Nw^2)$ to the sum of squares. For sufficiently small $a>0$, Cauchy on the remaining values gives $\gg Nw$ of them. This proves the boundary-scale statement.

## 6. The limiting walk volumes

For $r=2p$, the partitions with $b<p$ now contribute only $O_p(w^{p+2})$; the surviving partitions are precisely pairings. Their constraints are $d_i+d_j=0\pmod1$ for mates. Because the spectral slots alternate between $I$ and $J$, the center of edge $i$ is $\epsilon_i\Delta_N$ with alternating signs $\epsilon_i=\pm1$. Set $d_i=\epsilon_i\Delta_N+w v_i$ in the window lifts. In an opposite-sign pair $v_i+v_j=0$. In a same-sign pair the corresponding centered-lift constraint is $v_i+v_j=-\epsilon_i e_N/w$, if a local solution exists. Since $|v_i|\le1$, no such pair survives if $|e_N|/w>2$.

For each pairing $\pi$, define $V_z(\pi)$ by the following Lebesgue integral. Start $y_1$ in $[-1/2,1/2]$ and take one real independent increment at the first occurrence of each pair. At the second occurrence take its negative and, for same-sign pairs only, add $-\epsilon_i z$. Require every vertex of the successive walk to lie in $[-1/2,1/2]$. Integrate its indicator over the starting vertex and the $p$ free increments. The numbers of $++$ and $--$ pairs agree, so the walk closes identically. After changing to the vertices following the first occurrences together with $y_1$, the Jacobian has absolute determinant one and the integration region is contained in the unit cube. In particular $0\le V_z(\pi)\le1$. Every boundary has zero measure (every vertex contains the starting coordinate with coefficient one). Dominated convergence gives continuous dependence on finite $z$. At $|z|=2$, a same-sign pair forces increments to extreme endpoints and hence has zero volume. Set $V_\infty(\pi)=0$ for any pairing with a same-sign pair and use the unshifted walk volume otherwise.

For small $w$ and fixed $p$, edge-center lifts about the indicated centers are unambiguous. The mass of a paired manifold in the window product is
$$
 w^{p+1} S_\tau(2\pi\Delta_N)^p [V_z(\pi)+o(1)] .
$$
This follows from the parametrization by the starting angle and independent first increments and the uniform continuity, evenness, and strict positivity of $S_\tau$. If $|e_N|/w\to\infty$, use $V_\infty$. The error is uniform in the common rotation. Upon normalizing by $n_I$ and $w^p S_\tau^p$, the limits are
$$
                 m_p(z)=\sum_\pi V_z(\pi),\qquad m_0(z)=1 . \tag{4}
$$
They are moments of a unique probability law: the moment bounds give tightness and convergence of moments along any weak subsequence, and $m_p\le(2p-1)!!$ gives Hamburger Carleman determinacy for the squared variable. This is an all-fixed-orders statement, not an estimate uniform as the moment order grows.

For $p=2$, the two opposite-sign pairings have volume one. The remaining pairing imposes $x_1+x_3=x_2+x_4$; its volume for equal-width windows is the probability in part 3 of the theorem. At $z=0$ it is $2/3$, by the integral of the squared triangular density of the sum of two unit uniforms. This establishes the claimed first resonance signature.

## 7. Random comparison and the signed same-window law

For the auxiliary comparator, choose a real symmetric Toeplitz matrix with entries $\xi_{|i-j|}/\sqrt n$ on an index interval containing the two $n$-site windows; the $\xi_s$ are independent standard real Gaussians. In an alternating row/column trace of the squared singular values of this block, Gaussian pairing equates the absolute lattice increments on the two occurrences of each matched edge. To contribute on the leading scale $n^{p+1}$ before normalization, their **raw** signed increments must be negatives. Indeed any alternative orientation at any pair imposes a nontrivial closure equation among the $p$ freely chosen absolute increments, leaving only $O_{p,z}(n^p)$ walks including the starting position. A zero increment or a collision of nominally independent diagonal labels also loses a dimension. For a finite displacement $z$, the starting index and all relevant raw increments are $O_z(n)$ after a common translation. Centering the alternating walks about their row/column window centers, displaced by $\lfloor zn/2\rfloor$, gives exactly the shifted constraint defining $V_z(\pi)$. Leading lattice counts divided by $n^{p+1}$ converge to these volumes by Riemann sums; the rounding changes only boundary hyperplanes. Hence the expected empirical moments equal (4) in the limit. No concentration claim about an auxiliary sample is needed.

At $z=0$ the auxiliary block is itself symmetric Toeplitz. For the generic pairing rule take instead a nonsymmetric Toeplitz matrix $D_{ij}=\xi_{i-j}/\sqrt n$ with independent labels on the **signed** diagonals. In $\mathrm{Tr}(DD^\mathsf T)^p$, matching diagonal labels gives opposite geometric increments precisely when the two slots have opposite parity. Any pairing containing a same-parity pair imposes a nontrivial closure equation and is lower order. The remaining walks have exactly the volumes $V_\infty(\pi)$. Reversing the columns of $D$ gives a symmetric iid anti-diagonal Hankel matrix $H$; consequently $DD^\mathsf T=H^2$ identically. This proves the claimed identification with $\gamma_H$ and $\gamma_T$; the known laws are used only for their names and interpretation.

For the signed compression when $I=J$, the even moments just obtained agree with those of $\gamma_T$. For any odd $k=2q+1\ge3$, choose the one window degree small enough for all neighboring moments (up to $k+1$). The smoothed signed moment $\mathrm{tr}_N(f^{1/2}A_N f^{1/2})^k$ has at most $q$ blocks per partition, so it is $O_k(w^{q+2})=o(w^{1+k/2})$. To replace $f$ by $P_I$, observe that $(f^{1/2}-P_I)^2\le E_I$. The difference of the two matrices factors into the sum of two terms, each with a square-root error factor on one side of $A_N$ and $P_I$ or $f^{1/2}$ on the other. The one-error estimate and contraction argument of §5 bound the normalized Schatten-$2j$ norm of each term by $o(w^{1/2+1/(2j)})$, $j=q,q+1$. Interpolation yields $o(w^{1/2+1/k})$. The corresponding norms of the original blocks are $O(w^{1/2+1/k})$; hence telescoping the signed powers costs $o(w^{1+k/2})$. Every subsequential weak limit $\mu$ has all odd moments of orders $\ge3$ zero and the prescribed even moments. The finite measure $x^2\mu$ has all its odd moments zero and is determined by the same Carleman estimate with two extra powers. It is symmetric, forcing $\mu$ symmetric off zero, and therefore everywhere. This proves the signed limit, including its first moment.

## 8. Exact finite checks and limits of the result

For $z=0$ the walk volume has an integer certificate. Use the interval $[0,1]$ by translation. Each vertex equals the start plus the sum of increments currently active between their first and second occurrences. The matrix from free coordinates to vertex coordinates has consecutive ones in each column. Every minor is $0,\pm1$: restricting to selected rows preserves the consecutive-ones property, and adjacent selected-row differences give a directed incidence submatrix with at most one $+1$ and one $-1$ per column. Including the lower and upper vertex inequalities preserves total unimodularity. The bounded, full-dimensional walk polytope is therefore integral. By the Ehrhart polynomial theorem its volume is the $(p+1)$-st forward difference at 0 of integer walk counts on $[0,M]$, divided by $(p+1)!$. Enumerate first increments by choosing the next vertex; at the paired return use the opposite increment, discarding out-of-range vertices. The same computation for integer detuning uses shifts linear in $M$, preserving the integral inequalities (take positive dilations for an empty slice; if dimension is lost the top difference returns zero).

The endpoint moments of the **squared** singular values, in increasing order $p=1,\ldots,5$, are
$$
  (1,2,11/2,281/15,2717/36)\quad\text{and}\quad
  (1,8/3,11,908/15,415)
$$
for the generic and resonant case, respectively. In particular the generic law is not Marchenko–Pastur: its third moment is $11/2$, rather than $5$. These identities and the symbol table test finite arithmetic only. They are not numerical verifications of the limiting theorem.

All estimates above use a fixed number of insertions and clocks in a sufficiently small logarithmic window. Neither the width hypothesis $w\log N\to\infty$ nor the kick-matrix weights may be removed from the distributional conclusion by this proof. No results about $N^{-1}$-scale unweighted eigenphase pairs, individual coupling derivatives, or Heisenberg-time cancellation follow without further input.
