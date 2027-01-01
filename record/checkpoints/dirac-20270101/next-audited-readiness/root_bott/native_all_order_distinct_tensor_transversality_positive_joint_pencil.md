# Exact all-order native distinct-tensor transversality and a commuting positive physical pencil for the full Sine₂ law

**Native finite theorem and asymptotic criterion.** Keep the literal original frozen $U(t)=e^{itA_N}M_N$, odd $N\ge3$, $7\nmid N$, every nonzero real algebraic $t$ (in particular the original $t=N10^{-80}$ on $41^n$). At **every order $2\le k\le N$**, the spectral subspace of all mutually distinct ordered eigenlabels is transverse to the physical subspace of mutually distinct ordered position labels, with the explicit polynomial Vandermonde collision annihilator below giving a nonsingular square transfer. This is a genuine extension of the all-position intensity theorem 2fb0924f, not a generic basis hypothesis. It provides exact joint physical pencils for every full factorial correlation, retaining all configurations rather than selected masks. A countable family of positive microscopic traces of these commuting pencils is sufficient for full common-origin weak Sine₂, with no prior factorial-moment UI assumption. The actual asymptotic positive traces, and thus the original BGS law, remain open. No uniform conditioning or moderate-size computation at growing $k$ is claimed.

## 1. Physical/spectral distinct subspaces and algebraic collision annihilator

Let $\mathcal H_k=(\mathbb C^N)^{\otimes k}$; the last factor is the conjugate anchor, the first $k-1$ ordinary. Let $B_j(t)$ act by $U(t)$ on slot $j<k$ and $B_k(t)$ act by the transpose $U(t)^T$ on slot $k$, all with the identity elsewhere. At real $t$ these commuting unitaries have eigenvalues $z_{i_j}$ in the basis

$$\psi_{i_1}\otimes\cdots\otimes\psi_{i_{k-1}}\otimes\overline{\psi_{i_k}}.$$

At arbitrary complex $t$ where $U(t)$ is simple, use its right eigenlines and the transpose eigenlines of $U(t)^T$; both have the same eigenvalues. Write $Q_k$ for the physical coordinate projection onto tuples with $x_i\ne x_j$ for all $i\ne j$, dimension $d_k=(N)_k=N(N-1)\cdots(N-k+1)$. Write $R_k(t)$ for the spectral idempotent onto ordered tuples with all $i_j$ distinct; at real time it is orthogonal. Set

$$D_k(t)=\prod_{1\le i<j\le k}(B_i(t)-B_j(t)). \tag{1}$$

The factors commute. For every simple $U(t)$, this polynomial matrix vanishes exactly on repeated-label eigenvectors and is invertible on $\operatorname{ran}R_k(t)$, with its eigenvalues there the nonzero ordered Vandermonde products of the $z_{i_j}$. Thus $D_k=R_kD_k=D_kR_k$, rank exactly $d_k$.

**Key native claim:** $Q_kD_k(t)Q_k|_{Q_k}$ is invertible for every fixed nonzero real algebraic $t$. Consequently $D_k(t)|_{Q_k}$ maps $Q_k$ bijectively onto $R_k(t)$, and $R_k(t)|_{Q_k}$ is invertible as a map between these equally dimensional spaces. This also applies if any prescribed subset of tensor slots is transposed, not only the anchor.

## 2. Proof by complete imaginary-time flags and one grouped exponential-polynomial determinant

Use exactly FM-008 and the prior full intensity rank proof 2fb0924f §§1–3. In particular for $t=-is$, $s\to+\infty$, there are N simple distinct-modulus eigenvalues $\lambda_j(s)$, and their successive cumulative projectors $E_j(s)$ converge to the explicitly algebraic oblique flags $E_j^*$. Under the **single common** diagonal Gaussian-prime valuation gauge $G_0$, every $G_0^{-1}E_j^*G_0$ is integral and reduces to the coordinate-prefix projector of size j. (This is the stronger flag conclusion from that proof, not merely nonvanishing of the N×N diagonal determinant.) Thus all individual limiting projectors $P_j^*=E_j^*-E_{j-1}^*$ under the same gauge are integral and reduce to individual coordinate projectors $e_je_j^T$. For transpose factors, conjugate by $G_0^{-1}$ instead: $G_0(P_j^*)^TG_0^{-1}=(G_0^{-1}P_j^*G_0)^T$, which has the identical coordinate reduction. All coordinates here lie in one finite algebraic extension at fixed N.

Write $P_j(s)=E_j(s)-E_{j-1}(s)$. The exact spectral idempotent $R_k(-is)$ is the sum of tensor products of these individual spectral projectors (transposed in the anchor slot), over all distinct ordered tuples. It converges entrywise to $R_k^*$, their tensor-product limit. In the tensor diagonal gauge $G_0^{\otimes(k-1)}\otimes G_0^{-1}$, the limiting idempotent $R_k^*$ is integral and its reduction is exactly $Q_k$: on each distinct physical coordinate tuple precisely one summand reduces to its unit coordinate projector. No cancellation, residue-characteristic factorial division, or choice of eigenvector normalization is involved. The tensor gauge commutes with $Q_k$, so $\det(Q_kR_k^*Q_k|_{Q_k})$ is a valuation unit and in particular a nonzero complex algebraic number. By ordinary complex continuity, $Q_kR_k(-is)Q_k|_{Q_k}$ is invertible at all sufficiently large finite s.

Now factor this square restricted matrix into the two maps $R_k|_{Q_k}:Q_k\to R_k$ and $Q_k|_{R_k}:R_k\to Q_k$. They are both bijective at such a large s by equality of dimensions and the preceding invertibility. Inserting the invertible $D_k|_{R_k}$ between these two maps proves $\det(Q_kD_k(-is)Q_k|_{Q_k})\ne0$. At complex $t$, each matrix entry of $U(t)$ is a finite sum of $e^{ita_j}$ times algebraic coefficients (spectral projectors of the algebraic selfadjoint $A_N$ and the algebraic metaplectic $M_N$). Consequently the determinant of the restricted polynomial (1) is one finite exponential polynomial in t with algebraic frequencies and coefficients. It is not identically zero by the imaginary-time witness. Group exactly identical frequencies before applying the Lindemann–Weierstrass linear-independence assertion of FM-008 to $it a$ at any fixed real nonzero algebraic t. The determinant cannot vanish there. This is an exact nonvanishing but gives no quantitative lower bound in N or k. Simplicity of the actual $U(t)$ is the prior FM-008 result; hence the claimed real-time transversality and rank follow. In particular at the actual $t=N10^{-80}$ the conclusion holds simultaneously for every finite k allowed by N. There is no spectral randomization.

## 3. Exact simultaneous Hermitian joint gap transport from distinct physical tuples

At real t define the common-gap unitaries on the full tensor space $W_j=B_jB_k^{-1}$ for $1\le j<k$. For the chosen transpose in the anchor, $B_k^{-1}=\overline U$ on that slot, so these are the actual multi-copy common-anchor gaps. They commute, reduce $R_k$, and on distinct labels have eigenvalues $z_{i_j}\overline z_{i_k}\ne1$. Let $X=D_k|_{Q_k}:Q_k\to R_k$ (the nonsingular exact map from above). Use only physical distinct coordinates to form

$$H=X^*X=Q_kD_k^*D_kQ_k|_{Q_k}>0,\qquad
L_j=X^*W_jX=Q_kD_k^*W_jD_kQ_k|_{Q_k}.$$

The map $Y=XH^{-1/2}$ is unitary onto $R_k$. Hence $V_j=H^{-1/2}L_jH^{-1/2}=Y^*W_j|_{R_k}Y$ are commuting unitaries with no unit eigenvalue, with exact *joint* ordered-distinct gap spectrum. In particular

$$G_j=i(I+V_j)(I-V_j)^{-1}$$

are commuting Hermitian matrices with eigenvalue $-\cot(\theta_{i_j i_k}/2)$ on the corresponding ordered tuple (for $V=e^{i\theta}$, $(1+V)/(1-V)=i\cot(\theta/2)$). This is a common unitary conjugacy, unlike comparing independently whitened pencils with different metrics. The matrices $H,L_j$ depend only on the explicit original physical matrices and polynomial collision annihilator, not on diagonalizing U. Equivalently $H^{-1}L_j=X^{-1}W_j|_{R_k}X$ shares the same exact joint spectrum with no inverse-square-root computation. For $k>2$ it is **not** valid to simply compress $I-W_j$ to $Q_k$ and ignore spectral tuples with an equality among other indices; using $D_k$ annihilates all such tuples identically. Nor does ordinary tensor compression preserve pairwise commutativity without the common metric and exact transversality.

## 4. Positive real joint sensors, explicit full weak Sine₂ sufficiency

For each ordered distinct tuple let $s_j=(N/\pi)\tan(\theta_{i_ji_k}/2)$, with the signed angle in $(-\pi,\pi]$ and antipodal value $\infty$ in the one-point compactification $\overline{\mathbb R}\simeq\mathbb T$. Set $q(s)=(1+\pi^2s^2)^{-1}$, $q(\infty)=0$, $c(s)=(\pi s-i)/(\pi s+i)$ (at infinity c=1). Define the finite positive measures

$$\rho_{N,k}=\frac1N\sum_{\text{all distinct }i_1,\ldots,i_k}\prod_{j<k}q(s_j)\,\delta_{(c(s_1),\ldots,c(s_{k-1}))}.$$

With the joint physical matrices from §3, $g_j=G_j/N$, one has exactly $q(s_j)=g_j^2/(1+g_j^2)$ and $c(s_j)=(1+ig_j)/(1-ig_j)$; this includes antipodal g=0. Fix **one** radius $0<r<1$, e.g. $r=1/2$. For phases $\alpha_j$ define $P_r(v)=(1-r^2)/|1-rv|^2$ for |v|=1 and

$$F_{N,k}(\boldsymbol\alpha)=N^{-1}\operatorname{Tr}\prod_{j<k}\left[\frac{g_j^2}{1+g_j^2}P_r\left(e^{-i\alpha_j}\frac{1+ig_j}{1-ig_j}\right)\right]. \tag{2}$$

All factors commute and are positive semidefinite; (2) is a genuinely nonnegative real trace. This response is the product Poisson convolution of $\rho_{N,k}$ on the compact $(k-1)$-torus. Its convergence to the convolution of any finite positive target measure on the torus **on the countable dense set** of rational phase vectors is equivalent to compact weak convergence of these finite measures. Proof: one response bounds their masses by the strictly positive minimum of the product Poisson kernel. Every subsequential weak limit then has the same response on the dense set, hence on the entire torus by uniform continuity; Fourier transforming the continuous convolution multiplies every Fourier coefficient by $r^{\sum_j|m_j|}>0$. Trigonometric polynomial density gives uniqueness. The converse follows by continuity of the kernels. The compactification also detects escaping *weighted* mass, including any component at infinity. No such weighted bound is an independent premise; a single convergent positive response supplies it.

The target for unit-density Sine₂ is the pushforward by $c$ of the density on $\mathbb R^{k-1}$

$$\left(\prod_{j<k}q(s_j)\right)\det[\operatorname{sinc}(\pi(s_i-s_j))]_{i,j=1}^k\,ds_1\cdots ds_{k-1},\quad s_k=0,\tag{3}$$

where $\operatorname{sinc}(u)=\sin(u)/u$, with value one at zero. This measure is finite by Hadamard's inequality for the positive Fourier Gram matrix with unit diagonal and integrability of the product q. It gives zero mass to every infinity face. If for every fixed k≥2 the responses (2) converge to those of (3) on the countable dense test set, the original deterministic spectrum under its sole common uniform-origin unfolding converges weakly to Sine₂. The argument is as follows.

1. Compactified weak convergence implies convergence of all continuous compactly supported **unweighted** anchored factorial tests on $\mathbb R^{k-1}$ by dividing by the strictly positive product q on each compact set. Replacing tangent by unfolded signed angular displacement $N\theta/(2\pi)$ on bounded sets changes these tests by o(1) uniformly; local mass is bounded by the compactified measure bound. The support transformation stays bounded because tangent has a single monotone branch on $(-\pi,\pi)$. All these claims are at fixed k.
2. For any continuous compactly supported $f$ of k real locations under the common origin, its expected ordered factorial sum is exactly the anchored gap functional with test $\int_\mathbb R f(x+d_1,\ldots,x+d_{k-1},x)dx$ once N exceeds twice the support diameter. This follows by summing the k-tuples and integrating the common shift over a period N; within a bounded local window no label can recur from different periods, and all oriented differences are the unique short ones. Translation invariance of Sine₂ gives the same anchor integral of its determinant density. Thus all fixed factorial integrals converge with their correct normalization, no independent higher-moment assumptions. The first factorial intensity is exactly one already.
3. For any nonnegative continuous compactly supported $f$ on the line put $v=1-e^{-f}\in[0,1]$. The Laplace functional is the expectation of the product $\prod_x(1-v(x))$. Finite inclusion-exclusion Bonferroni bounds give upper/lower bounds by even/odd truncations of the alternating series of weighted factorial integrals divided by k!. For the target, Hadamard bound on the determinant gives each absolute term ≤$(\int v)^k/k!$, so the limiting even and odd partial sums agree as the order grows. Every fixed truncation converges by steps 1–2. Therefore Laplace functionals converge to those of Sine₂; local tightness follows from fixed intensity and the compact count bound, and uniqueness of Laplace functionals yields weak convergence of point processes.

The statement is a sufficient positive all-order criterion, not a claim that arbitrary weak convergence alone implies weighted factorial convergence, since high moments and distant weighted tails of arbitrary sequences can escape. It is stronger than only matching the second-order form factor or single-gap law. In particular no random preparation, stochastic alteration of U, or late time/twist averaging is inserted. What is still missing is the native evaluation at the true microscopic scale of the exact positive physical traces (2).

## 5. All-order conditioning-free rank surgery, with genuinely positive compressed tests

The common metric makes a joint, not just marginal, rank-stability theorem possible. Let $J:Q'\hookrightarrow Q_k$ be **any** isometrically included physical subspace of codimension $b$; $Q'$ need not itself be a coordinate or invariant subspace. Define the common physical Hermitian forms

$$T_j=H^{1/2}G_jH^{1/2}=i(H+L_j)(H-L_j)^{-1}H,\quad
H'=J^*HJ>0,\quad T_j'=J^*T_jJ,\quad G_j'=(H')^{-1/2}T_j'(H')^{-1/2}.$$

The algebraic formula follows from §3, and the same isometry $H^{1/2}J(H')^{-1/2}$ identifies every $G_j'$ with the compression of the corresponding $G_j$ to the same subspace. The smaller $G_j'$ need **not** commute. Simply multiplying positive functions of them is not justified as a positive test. Instead factor the original scalar marked sensor with the rational function

$$a_\alpha(g)=\frac{\sqrt{1-r^2}\,g}{(1-re^{-i\alpha})-i(1+re^{-i\alpha})g},\qquad
|a_\alpha(g)|^2=\frac{g^2}{1+g^2}P_r\left(e^{-i\alpha}\frac{1+ig}{1-ig}\right). $$

Its one pole lies off the real axis (the real part of $(1-re^{-i\alpha})/(1+re^{-i\alpha})$ is strictly positive), and for all real g and all α, $|a_\alpha(g)|\le M_r=\sqrt{(1+r)/(1-r)}$ by the scalar Poisson bound. Write the fixed-order product $Z'=\prod_{j<k}a_{\alpha_j}(G_j'/N)$ and the compressed **positive** response $F'_{N,k}=N^{-1}\operatorname{Tr}(Z'^*Z')$. In the full commuting space $Z=\prod a_{\alpha_j}(G_j/N)$ gives exactly (2) as $N^{-1}\operatorname{Tr} Z^*Z$.

For the proof identify the common compressed subspace by the above isometry and replace each full Hermitian $G_j$ by its block diagonal part $G_j^{\oplus}$ with respect to the subspace and its orthogonal complement. Each difference has rank at most $2b$. Scaling by N leaves rank unchanged. Since $a_\alpha$ is a constant plus one simple resolvent, the resolvent identity shows that $a_\alpha(G_j/N)-a_\alpha(G_j^\oplus/N)$ also has rank at most $2b$. Its operator norm is at most $2M_r$, so its trace norm is at most $4bM_r$, with no conditioning estimate. Telescoping the product, even though its factors need not commute, gives $\|Z-Z^\oplus\|_1\le4b(k-1)M_r^{k-1}$. The trace-norm difference of the two squares is at most $8b(k-1)M_r^{2(k-1)}$. Finally the removed block has trace at most $bM_r^{2(k-1)}$. Therefore the original actual all-order response and the possibly noncommuting compressed positive test satisfy

$$|F_{N,k}(\boldsymbol\alpha)-F'_{N,k}(\boldsymbol\alpha)|
\le [8(k-1)+1]\,M_r^{2(k-1)}\,b/N .\tag{4}$$

This works uniformly in all sensor phases and independently of the smallest eigenvalue of H or of any other metric. In particular for each fixed k, simultaneous rank-$o(N)$ surgery on the common physical Hermitian pencil preserves the full positive Sine₂ sufficient criterion, despite the entire space having dimension $(N)_k$. It is a statement about simultaneous *forms* under a common metric, not deletion of literal path terms or separate arbitrary marginal pencils. No favorable native rank approximation at the microscopic scale has yet been obtained; (4) identifies one robust admissible route for future analysis.
