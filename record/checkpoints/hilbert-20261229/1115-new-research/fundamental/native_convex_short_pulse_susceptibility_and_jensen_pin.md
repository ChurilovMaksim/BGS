# The physical pin as the midpoint defect of a positive, convex short-pulse susceptibility

Let $U=U_N$ be the unaltered zero-twist propagator on $N=41^n$, $D=N^2-1$. Write $v(t)=16(1-4|t-3/2|)_+^2$, $T_N=\sum_{m\ge1}v(m/N)$ and $V_N=N^{-2}\sum_{m\ge1}v(m/N)|\operatorname{Tr}U^m|^2$. Use one open genuine native $K=41$ short pulse $Y$ of length $\lceil C\log^2(2N)\rceil$, or an exactly conditioned law with the same fixed balanced moment estimates. Precisely we use $\|\mathbb E R_{k,k}(Y)-\Pi_{k,k}\|=O_k(N^{-\infty})$ for $1\le k\le4$, where $\Pi$ is the Haar tensor; fixed short-design input only. Write $\chi(A)=|\operatorname{Tr}A|^2-1$. No long power is Haar-averaged or changed. Numerical evaluation still involves actual deterministic long clock actions. This paper supplies a positive response and an exact target, not its evaluation.

## An exact response of one probe on all times

Let $O(A)$ denote the orthogonal action by conjugation on the $D$-dimensional real Hilbert space of traceless Hermitian matrices in an orthonormal basis. Set $b(Y)=\sqrt D\,\mathrm{vec}\,O(Y)$, $m_b=\mathbb E b$, $G=\operatorname{Cov}(b)$. Irreducibility of the complexified adjoint and Schur orthogonality give $m_{b,H}=0,G_H=I$. Polynomial dimension and the first two balanced moment estimates give $\|m_b\|+\|G-I\|=O(N^{-\infty})$ as in the one-adjoint short-prefix proof, so the positive inverse square root exists for all sufficiently large $N$. Put $B=G^{-1/2}(b-m_b)$; this common prefix coordinate has **exactly** zero mean and identity covariance. Its computation uses no deterministic long trace.

For $j\ge0$ put
\[
 c_j=\frac{\mathrm{vec}\!\left[(\sum_{h=0}^{j-1}O(U^h))^{\mathsf T}\right]}{\sqrt{DN}},\qquad
 L_j(Y)=\langle c_j,B(Y)\rangle+\frac{j}{\sqrt{DN}},\quad \Psi_j=\mathbb E L_j^2.
\]
Here the notation in the numerator means vectorize the **matrix transpose** of the whole sum. Equivalently $\langle c_j,b(Y)\rangle=N^{-1/2}\sum_{h<j}\chi(U^hY)$. Thus for $0\le j\le b_0 N$ with $b_0$ fixed, uniformly pointwise,
\[
 L_j(Y)=N^{-1/2}\sum_{h<j}(\chi(U^hY)+D^{-1/2})+O_{b_0}(N^{-\infty}). \tag{1}
\]
Indeed $\|b\|=D$, $\|c_j\|\le j/\sqrt N$, so every loss against $G-I$ is polynomial. The small deterministic constant in each clock is deliberate. Under Haar the whitening is unnecessary. Interpolate the **squares** $L_j^2$ linearly in $t=j/N$ to get $L^2(t;Y)$; set $\Psi_N(t)=\mathbb E L^2(t;Y)$. Do not square a linearly interpolated amplitude.

If $e^{2\pi i\theta_a}$ are the physical eigenvalues with multiplicity, exact finite equality gives
\[
 \Psi_j=\|c_j\|^2+\frac{j^2}{DN}=
 \frac1{DN}\sum_{a,b}\left|\sum_{h=0}^{j-1}e^{2\pi i h(\theta_a-\theta_b)}\right|^2
 =\frac{jN^2+2\sum_{k=1}^{j-1}(j-k)|\operatorname{Tr}U^k|^2}{DN}. \tag{2}
\]
The sum at $j=0$ vanishes. The removed scalar in the adjoint character contributes exactly the restored $j^2$. In particular the averaged response is nonnegative, convex, and its right-minus-left slope jump at $t=j/N$, $j\ge1$, is exactly $2|\operatorname{Tr}U^j|^2/D$. Convexity is **not** a statement about one unsmoothed realization $L_j(Y)^2$.

**Exact midpoint theorem.** For $T$ uniform on $I=[5/4,7/4]$,
\[
 \boxed{\quad V_N=\frac{128D}{N^2}\left[\mathbb E_T\Psi_N(T)-\Psi_N(3/2)\right].\quad} \tag{3}
\]
In particular the literal target $V_N\to8/3$ is equivalent to the convex Jensen defect in brackets tending to $1/48$. No affine function of clock time alters (3).

Proof: let $\omega=v/2$. As a distribution on the positive half-line, $\omega''=256\,\mathbf1_I(t)\,dt-128\,\delta_{3/2}$. There are **no** endpoint atoms: the one-sided slopes at $5/4,7/4$ are zero. Since $\omega$ is compactly supported away from zero and $\Psi_N$ is linearly interpolated, two integrations by parts for piecewise smooth functions, or finite summation by parts, give
\[
 \int\Psi_N\,d\omega''=\int\omega\,d\Psi_N''=D^{-1}\sum_{j\ge1}v(j/N)|\operatorname{Tr}U^j|^2.
\]
The left side is exactly $128$ times the midpoint gap. This proves (3), including odd $N$ when $3N/2$ lies strictly between grid points. More generally the same equality for any compactly supported continuous weight with distributional second derivative a finite signed measure gives $N^{-2}\sum w(j/N)|\operatorname{Tr}U^j|^2=(D/(2N^2))\int\Psi_N\,dw''$. This last summation identity alone is elementary. The new readout uses one common **actual short pulse**, positive quadratic responses, and the sample bound below.

For a Haar-$U$ comparator, $\mathbb E |\operatorname{Tr}U^j|^2=\min(j,N)$ for every positive integer $j$, including $j>N$. For example the CUE projection kernel has $N$ consecutive integer Fourier modes; its two-point determinant gives $N-(N-j)_+=\min(j,N)$ after subtracting the Fourier overlap of the occupied band with its shift. Equivalently use Rains, *Images of eigenvalue distributions under power maps*, Theorem 1.3, equation (8), https://doi.org/10.37236/1350 . Ordinary Riemann sums in (2) then give $\mathbb E_U\Psi_N(t)\to t+2\int_0^t(t-s)\min(s,1)ds$, locally uniformly. This equals $t+t^3/3$ below one and $t^2+1/3$ above one. The Jensen gap on $I$ is the variance of its uniform coordinate, $1/48$. This is an external-ensemble check, **not** a proof of this quadratic shape for the literal $U$. On $I$, any uniform asymptotic $\Psi_N(t)=t^2+a_N+b_Nt+o(1)$ is sufficient, not necessary. A single midpoint defect does not imply the shape or the full pair law.

## Statistical size: no large signed prefix weight

Let $B_N=\#\{(a,b):\|\theta_a-\theta_b\|_{\mathbb R/\mathbb Z}\le1/N\}$, including all diagonal and coincident pairs. For $j/N$ in any fixed compact interval $[a_0,b_0]\subset(0,\infty)$,
\[
                    \Psi_j\asymp_{a_0,b_0} B_N/N .                 \tag{4}
\]
For the upper bound use $|\sum_{h<j}e^{2\pi ihx}|^2\le C N^2/(1+(N\|x\|)^2)$. In each displacement shell of width $1/N$ the pair count is $O(B_N)$: partition the circle into $N$ equal bins of occupancies $n_i$. For a fixed signed displacement shell there are only a bounded number of bin shifts $r$, each contributing at most $\sum_i n_i n_{i+r}\le\sum_i n_i^2\le B_N$. Sum the summable kernel bound in (2). For the lower bound choose fixed $c>0$ small enough that $\|x\|\le c/N$ gives $|\sum_{h<j}e^{2\pi ihx}|\ge c' N$ (all summands lie in a fixed arc). The count at $c/N$ is comparable from below to $B_N$: partition into $\lceil N/c\rceil$ bins of length at most $c/N$ and use the same shift inequality for the $O_c(1)$ shifts covering width $1/N$. This gives (4), uniformly also at interpolated grid times. Thus the positive midpoint susceptibility itself detects exactly the previously known positive pair tightness; no such bound is asserted as an outcome for the literal tower.

For every real one-adjoint coefficient the established dimension-independent inequality $\|\langle a,b\rangle\|_{4,\mu}\le C\|a\|_2$ needs only four balanced moments (finite Weingarten proof in the one-adjoint signed-channel source). Whitened affine coefficients have the same bound up to a constant by the triangle inequality and $\|G^{-1/2}\|=1+o(1)$. Consequently $\|L_j^2\|_{2,\mu}\le C\Psi_j$. For one independently drawn short word form
\[
 H_N(Y)=\frac{128D}{N^2}\left[2\int_I L^2(t;Y)\,dt-L^2(3/2;Y)\right].
\]
Its expectation is exactly $V_N$ and $\|H_N\|_2\le C B_N/N$. For $R$ independent words the empirical average therefore has RMS error at most $C B_N/(N\sqrt R)$. One can equivalently sample one independent $T\sim\mathrm{Unif}(I)$ per word instead of integrating; the bound is unchanged. The interpolated clock squares can be computed instead by random rounding with the corresponding linear interpolation probabilities. On every positive-tight subsequence $B_N=O(N)$ **any** arbitrarily slow divergence $R\to\infty$ suffices for absolute consistency. Without the short whitening, formula (1) gives superpolynomial deterministic bias, with no change in these asymptotic assertions. Neither finite sample energy differences nor estimates are required to be nonnegative; the exact population gap is. This is a sample-count bound, not a classical gate-count speedup or an estimate of the actual value $V_N$ from no long evolution.

Prior context: BGS-FM-007 bounded microscopic *maximum* via logarithmic times; TRACE-437 established a different coordinate-state return readout; TRACE-1970 established a positive-prefix Abel criterion. None is claimed anew. The coherent adjoint character sum, slope-restoring constant, explicit exact Jensen defect and positive-response calibration are the subject here. References for the balanced short-design and adjoint-coefficient inputs are the native discrete Poisson pencil design and one-adjoint signed-channel proofs; for the Haar check see Diaconis–Shahshahani, *On the eigenvalues of random matrices*, J. Appl. Probab. 31A (1994), §2, https://doi.org/10.1017/S0021900200106989 .
