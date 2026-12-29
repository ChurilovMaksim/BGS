# The entire physical Sine₂ pair law is equivalent to one Gaussian pulse path with a random slope and a finite-range residual

Let $U_N$ be the literal zero-twist unitary on $N=41^n$, with eigenphases $\theta_a$ in turns. The equivalence below in fact holds for **every** prescribed passive spectrum, without prior maximum-multiplicity, simplicity, local-tightness or macroscopic phase assumptions. Use one actual short fixed-alphabet balanced-design pulse $Y$ satisfying $\|E R_{r,r}(Y)-\Pi_{r,r}\|=O_r(N^{-\infty})$ for each fixed $r$. Freeze the **same** $Y$ for all observation times at that dimension; no randomness is added to $U_N$. Haar $Y$ is also covered. Write the physical periodic autocorrelation (ordered pairs and multiplicities, diagonal included)
\[
 \nu_N=\frac1N\sum_{a,b=1}^N\sum_{k\in\mathbb Z}\delta_{N(\theta_a-\theta_b+k)}.
\]
At grid time $t=j/N\ge0$ measure the real cumulative response
\[
       Z_N(t)=\frac1{\sqrt N}\sum_{h=0}^{j-1}(|\operatorname{Tr}(U_N^hY)|^2-1),                 \tag{1}
\]
and interpolate its **amplitude** linearly between grid times. No covariance whitening or signed short-prefix density is needed for this limit theorem. Long deterministic powers are still measured in (1).

**Functional equivalence.** The following are equivalent along any prescribed dimension subsequence:

1. The physical unfolded pair measures converge vaguely to $\gamma_2=\delta_0+[1-(\sin(\pi x)/(\pi x))^2]dx$, the usual unit-intensity Sine₂ **pair** law.
2. The law of the single common-word path (1) converges locally in time to
\[
          Z(t)=tG_0+B(t)-B(0),\qquad
      E[B(t)B(s)]=\tfrac16(1-|t-s|)_+^3,                            \tag{2}
\]
where $G_0$ is standard real normal, independent of the centered stationary real Gaussian process $B$. Convergence holds in the little Hölder path topology of **every** fixed exponent $0\le\alpha<1/2$ on compact time intervals (at zero, use the uniform topology). For the converse it is enough to have convergence of (1)'s finite-dimensional distributions to (2) at all nonnegative times.

Thus after one random global slope the limiting increments come from differences of a genuinely finite-range stationary Gaussian process. The cubic covariance is positive definite as the cube of the triangular positive-definite function (the latter is the correlation of an interval indicator); the Gaussian process has continuous, locally Hölder-$\alpha$ versions for $\alpha<1/2$. This supplies a full functional and falsifiable test for the previously unevaluated two-point law. It does **not** establish either side for the literal spectrum, nor can a two-point criterion by itself characterize all higher Sine₂ statistics. No one fixed finite set of clock readings is asserted to suffice. This differs from TRACE-437's one-state energy/concentration and TRACE-1294's independently sampled individual clock CLT: (1) contains the same auxiliary **unitary** at every date, and its entire correlated real path is the object of the equivalence.

## Exact growing quadratic form and variance geometry

In a deterministic eigenbasis of $U_N$, set $X_a=\sqrt N Y_{aa}$, $z_h=(e^{-2\pi i h\theta_a})_a$, and
\[
       A_j=\frac1{N\sqrt N}\sum_{h=0}^{j-1} z_h z_h^*,\qquad q_A(z)=z^*Az-\operatorname{Tr}A.
\]
Then $A_j\ge0$, $\operatorname{Tr}A_j=j/\sqrt N$, and (1) equals $q_{A_j}(X)$ **exactly** at each integer clock. Let $G$ have independent standard circular Gaussian entries. The uniform whole-diagonal quadratic replacement theorem `df04258d` compares every Hermitian growing matrix $A$ in Frobenius units: (1)'s finite-dimensional laws and all their fixed joint moments can be recovered asymptotically from the corresponding $q_{A_j}(G)$ when the matrices have bounded Frobenius norm. This is not a premise that all native diagonal entries are independent.

Put $B_N=\#\{(a,b):\|\theta_a-\theta_b\|\le1/N\}$, $b_N=B_N/N\ge1$, and $M_N=\max_I\#\{a:\theta_a\in I\}$ for arcs $I$ of length $1/N$. Write $D=N^2-1$ and define the full positive susceptibility
\[
 S_j=\frac1{DN}\sum_{a,b}\left|\sum_{h=0}^{j-1}e^{2\pi i h(\theta_a-\theta_b)}\right|^2.
\]
It is the exact susceptibility, including the scalar, in the Jensen precursor 2c78a615. For all grid times,
\[
 \|A_j\|_F^2=(D/N^2)S_j,\qquad
 \operatorname{Tr}(A_j A_k)=\frac{D}{2N^2}(S_j+S_k-S_{|j-k|}).        \tag{3}
\]
Indeed $A_j-A_k$ for $j\ge k$ is a diagonal-unitary conjugate of $A_{j-k}$, so polarization proves the second identity. The covariance of the circular Gaussian quadratic comparator is exactly $\operatorname{Tr}(A_j A_k)$. In any fixed compact positive range of $j/N$, $S_j\asymp b_N$. For $h\le bN+1$, $S_h\le C_b b_N h/N$: use the $O(B_N)$ pairs in each unit unfolded displacement shell (unit-bin shift Cauchy), and sum $\min(h^2,CN^2/r^2)$ over shells; on separations $\le c/N$ the positive-length geometric sum has magnitude at least $c'N$ if $j\asymp N$. The count of those pairs is comparable to $B_N$, by Cauchy in finer bins. These facts apply before any limiting pair law.

We also need the sharp operator scale
\[
             \|A_j\|_{\rm op}\asymp M_N/\sqrt N\qquad(j/N\hbox{ in a fixed compact subset of }(0,\infty)). \tag{4}
\]
For the upper bound, any polynomial $P(\theta)=\sum_{h<j}c_he^{2\pi i h\theta}$ has $\sum_a|P(\theta_a)|^2\le C_b NM_N\sum|c_h|^2$. Indeed on each arc $I$ of length $1/N$, $\sup_I |P|^2\le N\int_I|P|^2+2\int_I|P'||P|$, by the fundamental theorem of calculus from a point at or below its average. Multiply by $M_N$, sum over the partition, use Parseval and $\|P'\|_2\le2\pi j\|P\|_2$. The sampling matrix and its Gram have the same squared singular values, giving (4)'s upper bound. For the lower bound partition the densest arc into a fixed number of smaller arcs so all pair separations in one are $\le c/N$. One contains $\gtrsim M_N$ labels. On them every real part of every summand of $\sum_{h<j}e^{2\pi i h(\theta_a-\theta_b)}$ is bounded below by a positive constant. Its normalized indicator vector gives the required Rayleigh quotient.

As a general quantitative boundary independent of Sine₂, at **any fixed positive** $t$ the centered pulse value, normalized by $\|A_{\lfloor Nt\rfloor}\|_F$, is asymptotically standard real normal if and only if $M_N/\sqrt{B_N}\to0$ (using the integer clock). In fact after diagonalization a Gaussian quadratic form is $\sum\lambda_i(E_i-1)$ with independent mean-one exponentials. With $\sum\lambda_i^2=1$, its log characteristic function tends to $-u^2/2$ if $\max|\lambda_i|\to0$; conversely its fourth cumulant is $6\sum\lambda_i^4$ and fixed higher moments are uniformly bounded. Uniform true-design comparison and (3),(4) prove the assertion. This condition is not assumed in the functional equivalence.

## Pair convergence forces both the Gaussianity and the correct covariance

If $\nu_N\Rightarrow_{\rm vague}\gamma_2$, a positive continuous compact majorant of $[-1,1]$ gives $B_N=O(N)$. Moreover **repulsion at zero forces** $M_N=o(\sqrt N)$, without hypothesizing a full point process or uniform integrability of an unbounded statistic. Otherwise $M_N\ge\epsilon\sqrt N$ on a subsequence and $M_N=O(\sqrt N)$ by $M_N^2\le B_N$. Split one densest unfolded unit interval into $q$ equal cells. The count of distinct ordered labels at separation $\le1/q$ is at least $M_N^2/q-M_N$. Vague convergence and the absence of atoms of $\gamma_2$ at $\pm1/q$ imply that the limiting **off-diagonal** mass of $[-1/q,1/q]$ is at least $\epsilon^2/q$, subtracting the obligatory label diagonal $\delta_0$ on both sides. But the Sine₂ off-diagonal density is $O(x^2)$ there; its mass is $O(q^{-3})$. Large fixed $q$ contradicts the inequality. The same argument applies to any even pair law whose excess mass above its mandatory diagonal is $o(r)$ on $[-r,r]$ as $r\downarrow0$.

For $j/N\to t$, on a fundamental difference interval the susceptibility equals $N^2/D$ times the integral against $\nu_N$ of $|N^{-1}\sum_{h<j}e^{2\pi i hx/N}|^2$. Use a half-open interval of length $N$ to count every lift once. The integrand tends uniformly on compact $x$-sets to $|I_t(x)|^2$, $I_t(x)=\int_0^t e^{2\pi i ux}\,du$, and is bounded by $C_b/(1+|x|)^2$ there on the fundamental interval. Positive pair tightness bounds the mass of each unit shell of the periodic measure by $O(1)$ as above. Thus
\[
   S_j\longrightarrow S(t)=\int |I_t(x)|^2\,d\gamma_2(x)
     =\begin{cases}t+t^3/3,&0\le t\le1,\\ t^2+1/3,&t\ge1.\end{cases}                  \tag{5}
\]
Indeed the atom contributes $t^2$, the constant density $t$ by Plancherel, and the sinc-square contribution to subtract is $\int(t-|u|)_+(1-|u|)_+\,du$, using the Fourier transform of an interval autocorrelation. These evaluations directly give (5). By (3) the limiting Gaussian quadratic covariance is $[S(t)+S(s)-S(|t-s|)]/2$.

Take any fixed real linear combination of times. Its Hermitian matrix has bounded Frobenius norm by (3), and vanishing operator norm by (4) and $M_N=o(\sqrt N)$. The preceding elementary centered-exponential characteristic expansion (without variance normalization when limiting variance is zero) gives a centered Gaussian limit at the computed covariance. The whole-diagonal theorem transfers it to the actual pulse, jointly by Cramér–Wold. Replacing integer clocks by the prescribed interpolation costs $o(1)$ in every fixed moment. Finally (2) has exactly this covariance since the variogram of $B(t)-B(0)$ is $[1-(1-|t|)_+^3]/3$; adding the independent slope contributes $t^2$. This proves all finite-dimensional assertions.

The laws are tight in the specified path topologies. For each fixed even $p$, the whole-diagonal moment theorem gives $\|q_A(X)\|_p\le C_p\|A\|_F$ uniformly for every Hermitian $A$. From the conjugacy of grid increments and the short-span bound above, $\|Z_N(j/N)-Z_N(k/N)\|_p\le C_{b,p}\sqrt{b_N}|(j-k)/N|^{1/2}$. Linear cell interpolation preserves the inequality (split the boundary cells; within a cell $Nh/\sqrt N\le\sqrt h$). For any $\alpha<\alpha'<1/2$, choose $p$ with $1/2-1/p>\alpha'$. On each dyadic level the $p$-norm of the largest increment is $O_b(2^{-l(1/2-1/p)})$ under bounded $b_N$; chaining controls the $C^{\alpha'}$ norm uniformly. Its bounded balls are relatively compact in the little $C^\alpha$ topology; for $\alpha=0$ use Arzelà–Ascoli. The piecewise linear paths lie there. This yields local path convergence, not a simultaneous-almost-sure statement across dimensions for a chosen coupling.

## The converse recovers the *entire* physical pair measure

Suppose only the finite-dimensional convergence in (2). In particular $Z_N(1)$ is tight, at the exact grid point $j=N$. If $\|A_N\|_F$ were unbounded on a subsequence (here $A_N$ means the $j=N$ matrix), the normalized second moment of $q_{A_N}(X)$ is $1+o(1)$ and its normalized fourth moment is bounded uniformly by the whole-diagonal theorem. Paley–Zygmund for its square would give positive probability bounded below of $|Z_N(1)|\ge\|A_N\|_F/2$, contradicting tightness. Hence (3) gives $B_N=O(N)$ retrospectively. All fixed higher moments of the path at compact times are now uniformly bounded. By the same moment comparison with the Gaussian quadratic form, convergence of second moments gives $S_{\lfloor Nt\rfloor}\to S(t)$ for every $t\ge0$ (cell interpolation again costs $o(1)$). This step does not infer a second moment from weak convergence without an independent uniform integrability argument.

Every subsequence of the even positive translation-bounded $\nu_N$ has a vaguely converging subsubsequence, to some even translation-bounded $\gamma$. The compact comparison and summable tail argument in (5) give $S(t)=\int |I_t|^2d\gamma$ at every $t\ge0$. This transform is injective on even translation-bounded measures. Extend the continuous function $S$ evenly to all real $t$. Distributionally $S''=2\widehat\gamma$ in the $e^{2\pi i u x}$ convention for even measures: for a smooth compact test integrate $|I_t(x)|^2$ twice by parts in $t$, obtaining $2\cos(2\pi tx)$, and observe that the transformed test is rapidly decreasing. Fubini before integrating by parts follows from $|I_t(x)|^2\le C/(1+x^2)$ for $t$ in the compact test support. Fourier uniqueness of tempered distributions now forces $\gamma=\gamma_2$, proving the converse. In particular either side implies the original canonical pair pin $V_N\to8/3$ by the exact W6 midpoint identity; the affine part of (5) cancels. No argument here proves that the observed path actually converges to (2) for the frozen dynamics, and the full all-orders point-process conjecture remains open.
