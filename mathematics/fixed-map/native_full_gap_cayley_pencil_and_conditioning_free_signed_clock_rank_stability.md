# Complete native gap spectrum as a physical Hermitian Cayley pencil, and conditioning-free rank stability of the full signed Heisenberg scalar

**Object.** The literal fixed zero-character $U_N=e^{iN10^{-80}A_N}M_N$, original modular Weyl midpoint, $N=41^n$. The exact full position intensity theorem (2fb0924f) shows that the rank-$N$ coincidence detector sees the complete stationary eigenspace; TRACE1005/1115 give full cyclicity of the original pair $W=U_N\otimes\bar U_N$. The physical no-contact exterior is $C=QWQ|_Q$, $Q$ the projector onto nonequal coordinate labels. We show that the full raw form factor, including the complete unmatched long-contact sector, is represented exactly by a Hermitian pencil built solely from this exterior, and is stable under ANY rank-$o(N)$ pencil surgery **without** an inverse-conditioning hypothesis. This is not a new selected W6 family or a randomized map. The actual asymptotic pencil inertia at the microscopic gap scale is not evaluated, so $V_N\to8/3$ and weak Sine₂ remain open.

## 1. Exact congruence and full spectral recoverability

Write $E=E_W(\{1\})$, $R=I-E$. By the native gap law $\operatorname{rank}E=N$. Full intensity invertibility means $Q\mathcal H\cap E\mathcal H=0$; equivalently the map
\[
 X=R|_{Q\mathcal H}:Q\mathcal H\longrightarrow R\mathcal H
\]
is invertible, since domain and target both have dimension $d=N^2-N$. No uniform bound on $X^{-1}$ is needed. The stationary subspace reduces W, so with $W_R=W|_R$ and $A=I_Q-C$ one has the exact matrix congruence
\[
 A=X^*(I_R-W_R)X,qquad A^*=X^*(I_R-W_R^*)X .                   \tag{1}
\]
For any two unitary pair eigenlabels with $e^{i\theta}\ne1$, the nonstationary phase is an eigenvalue of $W_R$. Hence $I_R-W_R$ and A are invertible. Define $T=-A^{-1}A^*$; (1) gives
\[
        T=X^{-1}W_R^*X,qquad |\operatorname{Tr}U_N^m|^2=N+\operatorname{Tr}T^m\quad(m\in\mathbb Z).       \tag{2}
\]
The last identity uses real traces of the exact paired eigenvalues (including negative m), not unitary invariance of the nonnormal T. Thus the exterior $C$ alone, even though its own eigenvalues lie strictly inside the disk, contains the **entire** nonstationary gap spectrum in the two-sided exact Cayley ratio. Merely knowing the eigenvalues of C without its matrix entries/adjoint is not asserted sufficient.

Let $S=(A+A^*)/2=Q(1-\Re W)Q|_Q$ and $K=(A-A^*)/(2i)=-Q\Im WQ|_Q$. By (1), $S=X^*(1-\Re W_R)X\succ0$. The associated physical Hermitian pencil is
\[
 G=S^{-1/2}KS^{-1/2} .                                          \tag{3}
\]
Indeed with $S_R=I_R-\Re W_R>0$, $K_R=-\Im W_R$, the matrix $Y=S_R^{1/2}XS^{-1/2}$ is unitary between the two d-dimensional spaces, so $G=Y^*S_R^{-1/2}K_RS_R^{-1/2}Y$. Consequently the eigenvalue corresponding to a true nonzero ordered gap angle $\theta$ is $-\cot(\theta/2)$. Equivalently $T=-S^{-1/2}(I+iG)^{-1}(I-iG)S^{1/2}$. These exact equalities retain the true microscopic angular information; a small stationary intensity singular value worsens the congruence conditioning but not the spectral identity.

For clarity, $X^*X=I_Q-QEQ$. The nonzero eigenvalues of $QEQ|_Q$ are those of $EQE|_E=I_E-EPE|_E$. The latter positive overlap complement has eigenvalues $1-\beta_j$, where $\beta_j$ are the eigenvalues of the full stationary intensity Gram $B=PEP|_P=MM^T$ (the equal-rank cross projection gives equality of $EPE$ and $PEP$ singular squares). Counting additional unit eigenvalues gives $\operatorname{spec}(X^*X)=\{\beta_1,\ldots,\beta_N\}\cup\{1\}^{N^2-2N}$, including multiplicities. In particular $\sigma_{\min}(X)^2=\lambda_{\min}B$. Thus the difficult full intensity conditioning is isolated exactly; the **pencil rank method below does not depend on it**.

## 2. Positive inertia formulation of the entire physical gap scalar

For real $\xi$ set $t(\xi)=-(1-i\xi)/(1+i\xi)$ (unit modulus). For bounded real clock weights $h$ supported in a fixed positive interval, define the exact finite real test
\[
 f_{N,h}(\xi)=\frac1N\sum_{m\ge1}h(m/N)\Re[t(\xi)^m].
\]
Equations (2)–(3) give the full literal scalar identity
\[
 V_{N,h}:=N^{-2}\sum_m h(m/N)|\operatorname{Tr}U_N^m|^2
     =\frac1N\sum_m h(m/N)+\frac1N\operatorname{Tr}f_{N,h}(G).           \tag{4}
\]
For the canonical tent-square $w(t)=16(1-4|t-3/2|)_+^2$, the first term tends to $8/3$ exactly as in the original problem; the challenge is the remaining full signed Hermitian trace. For each threshold $\xi$, the gap count $\#\{\operatorname{spec}G>\xi\}$ equals the positive inertia of $K-\xi S$ by Sylvester congruence, so it can also be evaluated without explicitly forming the potentially ill-conditioned $S^{-1/2}$. The near-zero physical gap count is recovered by the two-sided tail $|G|\ge\cot(\pi s/N)$ for unfolded threshold $s<N/2$. This is an exact eigenvector-free local angular test, including every offdiagonal eigenoperator once, not the trivial stationary multiplicity N.

## 3. Conditioning-free rank surgery with uniform variation

Let $Q'$ be ANY subspace of the physical offdiagonal space of codimension $r$, with isometric inclusion $J':Q'\to Q$. Compress both matrices simultaneously, $S'=J'^*SJ'\succ0$, $K'=J'^*KJ'$, and put $G'=S'^{-1/2}K'S'^{-1/2}$. The isometry $S^{1/2}J' S'^{-1/2}$ identifies $G'$ with a compression of the Hermitian G. Hence the counting functions of G and G' at any threshold differ by at most r, by ordinary Hermitian minmax; no comparison of the inverse norms occurs. For any continuous real finite-variation function f on the real line with finite endpoint limits, integration by parts of the counting measures gives
\[
 |\operatorname{Tr}f(G)-\operatorname{Tr}f(G')|\le r(\|f\|_\infty+\operatorname{TV}_{\mathbb R} f).    \tag{5}
\]
This is just a bound for one scalar spectral statistic including the dimension loss, not an operator-norm approximation. If $h=w$ or any fixed compactly supported pulse with $(t h(t))'$ of bounded variation (extend by zero at its ends, and require $th$ continuous), the test $f_{N,h}$ has uniformly bounded sup norm and variation. Indeed its real-line parametrization $t(\xi)$ traverses the unit circle except 1 bijectively up to endpoint identification, so its variation is bounded by the angular integral of
\[
 N^{-1}\left|\sum_m m h(m/N)e^{im\theta}\right|.
\]
The exact sample kernel with coefficients $m h(m/N)=N\cdot [(m/N)h(m/N)]$ has absolute bound $O_h(N^2)$ and summable second differences $O_h(1)$: the triangular-hat bound for the samples of the continuous function $th(t)$ is $\sum |\Delta^2 (th)(m/N)|\le C\operatorname{TV}((th)')/N$. Thus the kernel is bounded by $C_h\min(N^2,\|\theta/(2\pi)\|_{\mathbb T}^{-2})$, giving angular $L^1=O_h(N)$. This is the same finite-difference regularity used in TRACE824, now simply bounding Hermitian functional variation. The sup norm is at most $N^{-1}\sum |h(m/N)|=O_h(1)$. Applying (5) to (4) consequently gives
\[
 \left|V_{N,h}-\left(\frac1N\sum_m h(m/N)+N^{-1}\operatorname{Tr}f_{N,h}(G')\right)\right|
                                      \le C_h\,r/N .           \tag{6}
\]
For any $r=o(N)$ this is additive $o(1)$ regardless of the possibly diverging true unmarked energy, and regardless of how close the physical intensity determinant or S eigenvalues are to zero. The reduction is an exact simultaneous **pencil compression**, not deletion of literal coordinate path terms, and $G'$ need not itself arise from a lower-dimensional unitary colligation. It retains the full scalar through its Hermitian interlacing mechanism.

Similarly let $\tilde C$ be any matrix of the same size, with $\tilde S=\Re(I-\tilde C)\succ0$, and $\operatorname{rank}(\tilde C-C)\le r$. The two pencils coincide on the intersection of the kernels of $\tilde C-C$ and $(\tilde C-C)^*$, codimension at most $2r$. Apply (5) to the common restriction of each pencil separately: their canonical spectral contributions differ by at most $4C_h r/N$. No inverse perturbation norm or assumption of normal $\tilde C$ is required. This provides a concrete stability route for future coherent low-rank approximants; blanket changes of the unobserved positive complement at rank comparable to N cannot be excused by this bound.

## 4. Exact local normalized determinant derivative and Cauchy-shadow reductions

The Hermitian-pencil identity also gives a direct formula for the local Abel spectral statistic by the actual exterior matrices. For real $a>0$, set $z=e^{-a/N}\in(0,1)$, $y=(1+z)/(1-z)$, and define the physical positive determinant ratio
\[
 \mathcal G_N(a)=N^{-1}\log\frac{\det(A+zA^*)}{\det A},\qquad
 \det(A+zA^*)=\det((1+z)S+i(1-z)K).
\]
The logarithm has its real continuous branch for $0\le z<1$ (from (2), determinants of $I-zW_R^*$ are positive as gap eigenvalues pair). At z=1 this is the earlier full discriminant ratio in 8e093245 by continuity. For z<1, (1) or (2) gives exactly
\[
 \mathcal G_N(a)=N^{-1}\log\det(I-zW_R^*)
 =-\frac1N\sum_{m\ge1}\frac{e^{-am/N}}m\big(|\operatorname{Tr}U_N^m|^2-N\big),
 \quad
 \mathcal G_N'(a)=N^{-2}\sum_{m\ge1}e^{-am/N}\big(|\operatorname{Tr}U_N^m|^2-N\big).     \tag{7}
\]
Differentiation is legitimate at every finite N and fixed a>0 by absolute convergence. The signed derivative is the true unweighted local Abel deviation including all stationary/subtracted and unmatched terms. Equivalently the shift $(yI+iG)$ appears in this determinant via the positive metric S; its derivative can be evaluated by the physical generalized resolvent of $K-iy S$ independently of any eigenvector reconstruction. On the true microscopic angular scale, $y\sim2N/a$. This is not a claim that the normalized derivative has a universal limit; its actual physical value is still unknown.

For additional robustness, normalized spectral sums $N^{-1}\operatorname{Tr}\phi(G/N)$ for any bounded-variation real test $\phi$ obey exactly the same rank stability (5). In particular Cauchy probes $\phi(x)=\Re(x-i a)^{-1}$ or its imaginary part have finite dimension-free variation for every a>0. This permits rank-controlled comparison of actual pencil resolvents without conditioning bounds; it does not assert that a favorable low-rank approximation or the desired normalized inertia/Cauchy law has already been found. The true dimension-$N^2-N$ pencil still carries all original Heisenberg correlations.
