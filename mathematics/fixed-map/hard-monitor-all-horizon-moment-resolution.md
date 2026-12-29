# All-horizon extremal comparison and the exact mesoscopic moment-resolution constant

**Registry:** BGS-TRACE-1859. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Use the actual fixed hard monitor $D$, $d=N^4$, $c=D_2\log(3+2\sqrt2)/2$, and the compact sets $\mathcal T_{h,k},\mathcal R_{h,k}(D)$ from the full Toeplitz-body source at its historically reviewed digest `15b352b6401af7054bad9ade7f1b8d14533de2762e6d74ff4dc369558f6f522b`. Write $\Delta_N(h,k)$ for their unnormalized operator-sup Hausdorff distance. The outer inclusion $\mathcal R\subseteq\mathcal T$ is exact for every integer $h\ge1$, so only the direction from the full moment body to the spatial range matters. Define the *dimension clock*
\[
        t=t_{N,k}=c^{-1}\log(d/k).
\]
Fix $0<a'<a$, where $a$ is a common uniform short-time constant for the native colored geometry and even upper-rank approximation. The following holds uniformly for all indicated integer matrix sizes, for $t_0\le t\le a'\log N$, with a sufficiently large absolute-for-this-model $t_0$. Either work on the retained space or discard its reducing permutation block; constants may be enlarged once. The $d$ used in the clock continues to be the native four-endpoint $N^4$, not the matrix-target size.

For an integer $n\ge1$, let $\mathcal P_n$ be the nonnegative scalar trigonometric polynomials of degree $<n$ with constant Fourier coefficient one. Denote the coefficient of $e^{ist}$ by $q_s(P)$, setting it to zero for $s\ge n$. Define the finite extremal value
\[
 d_{n,h}=\min_{P\in\mathcal P_n}\max_{1\le s\le h}|1-q_s(P)|.
                                                               \tag{1}
\]
No new native inputs are hidden in (1). This is an ordinary finite convex extremal problem. For an explicit semidefinite form, $d_{n,h}=1-\min_{\lambda_s\ge0,\ \sum\lambda_s=1}\lambda_{\max}(\sum_{s=1}^h\lambda_s\operatorname{Re}J_n^s)$, with $J_n$ the forward nilpotent shift. Indeed a density matrix $X\succeq0$, $\operatorname{Tr}X=1$, produces the Fourier coefficients of a polynomial in $\mathcal P_n$ from the quadratic form on $(1,z,\ldots,z^{n-1})$; the constant coefficient is its trace, and positivity bounds every coefficient in absolute value by one. Conversely the scalar Fejér–Riesz factor gives a rank-one density for any such polynomial (transpose/conjugate register convention reverses the coefficients harmlessly). Averaging the polynomial with $P(-t)$ makes coefficients real without increasing $|1-q_s|$. Then $|1-q_s|=1-q_s$ for the real coefficients. Maximizing their minimum over all densities is the finite bilinear minimax over densities and the simplex; diagonalization evaluates its linear support function. Existence also follows from compactness. In particular $0\le d_{n,h}\le1$, and $d_{n,h}=1$ for every $h\ge n$.

**All-horizon bracket.** There are integers $n_-=t-O(1)$ and $n_+=t+O(1)$ (roundings and fixed native constants only), independent of $h$, such that for every finite integer $h\ge1$, even if it exceeds the logarithmic corridor by an arbitrary factor,
\[
 d_{n_+,h}-C N^{-\delta}\ \le\ \Delta_N(h,k)\ \le\ d_{n_-,h}+C N^{-\delta}.    \tag{2}
\]
Here $\delta>0$ is fixed, uniformly in $h,k,N$ in the stated class. This is a finite variational bracket with $O(1)$ uncertainty in the model *length*, not a claim that its two values are always identical.

**Sharp dimension-time resolution.** For a sufficiently small fixed $\epsilon_0>0$ and all $1\le h\le\epsilon_0 t$ in that class,
\[
 \left|\Delta_N(h,k)-\frac{\pi^2}{2}\frac{h^2}{t^2}\right|
           \le C\frac{h^2(h+1)}{t^3}+C N^{-\delta}.                \tag{3}
\]
In particular for $t\to\infty$, $t\le a'\log N$, $h=o(t)$, the normalized error $t^2\Delta_N(h,k)/h^2$ tends to the **exact constant $\pi^2/2$**, including every fixed $h\ge1$. This convergence is uniform on families with $\inf t\to\infty$ and $\sup h/t\to0$. At the other end, $h\ge t+C_0$ gives $|\Delta_N(h,k)-1|\le CN^{-\delta}$. The all-horizon conclusion is a statement about worst-case prescribed correlations, not about late decay of the complete native operator or native eigenvalues.

## 1. One exited native shift model controls **every** positive power

We use the full terminal and mixed-date content of the historically reviewed colored source `c309ddb4780d267cd5ab3770af613c68bde3f9319ba8ba8f960b7f8809a756fc`, §2, not just its qualitative edge-count conclusion. Uniformly at admissible integer $T\le a\log N$, there is $E_T$ of dimension $\ge c_0d e^{-cT}$, fixed delay $M_0\ge1$ independent of $N,T$, and fixed $\kappa>0$, $\eta=O(N^{-\kappa})$. For its inclusion $S$, the early $i<T$ diagonal of $(D^iS)^*D^iS$ is $I+O(\eta)$. Cross blocks $(D^iS)^*D^jS$ at distinct dates are $O(\eta)$ for $0\le i<T$, $0\le j<T+M_0$, $|i-j|\le T+1$; the subspace quadratic-form comparison implies the block-norm version by polarization. Also $\|D^{T+M_0}S\|=O(\eta)$, with a possibly smaller exponent, **in ambient norm uniformly on the same subspace**. Restricting this subspace to the reducing-block complement costs at most two and changes none of these bounds.

Choose a fixed $A_->0$ so large that $c_0e^{c A_-}>3$, and set $T=\lfloor t-A_-\rfloor$, $b=M_0$, $n_-=T-b$. Enlarge $t_0$ so these dates are valid and $n_-\ge2$. The available multiplicity after any two-dimensional deletion is at least $k$. Select a $k$-dimensional multiplicity subspace (one could keep all of it). Define the synthesis $Y(e_j\otimes x)=D^{b+j}Sx$ for $0\le j<n_-$. Since $b\ge1$ the image lies in the *literal retained* native space; no independent assumption about initial columns of $S$ is needed.

For **every** $s\ge0$ the $(i,j)$ block of $Y^*D^sY$ compares to $\mathbf1_{i=j+s}I$ with error $O(\eta)$ independent of $s$. If $b+j+s<T+M_0$, the row date $b+i$ is early, the difference between the two dates is at most $T+M_0-1-b\le T-1$ (and at least $-(T-1)$), and the cited cross/diagonal estimates apply. If $b+j+s\ge T+M_0$, use contraction and the genuinely small terminal operator: $\|D^{b+j+s}S\|\le\|D^{T+M_0}S\|$. In this case $i=j+s$ is impossible. The constant initial guard, rather than a loss of $h$ dates at the end, is what controls the earlier unmatched long lags. Thus each block matrix differs from $J_{n_-}^s\otimes I_k$ by $O(n_-\eta)$ in operator norm. At $s=0$ the Gram $G=Y^*Y=I+O(n_-\eta)$. One common isometry $W=YG^{-1/2}$ satisfies
\[
         \sup_{s\ge0}\|W^*D^sW-J_{n_-}^s\otimes I_k\|\le C N^{-\delta}.
                                                               \tag{4}
\]
This is not a claim of exact nilpotence or of an invariant finite shift. The single terminal estimate controls all subsequent *raw* powers because $D$ is a contraction; no iteration of an approximate compressed one-step relation is made.

## 2. Upper variational comparison with no horizon or dimension multiplier

Take an optimizing $P\in\mathcal P_{n_-}$. By the full Toeplitz-body source, any $C\in\mathcal T_{h,k}$ has a finite unitary model $C_s=\sum_j e^{is\phi_j}A_j$ through $h$ with $A_j\succeq0$, $\sum A_j=I$. Form $F(z)=\sum_jP(t+\phi_j)A_j$ on $z=e^{it}$. It has degree $<n_-$, constant $I$, and its coefficients through $h$ are $q_s(P)C_s$, including the exact zeros beyond the degree. This construction needs only a finite unitary model of the prescribed tuple, even if $h$ exceeds every native logarithmic clock. A matrix Fejér–Riesz factor $F(z)=G(z)^*G(z)$ of degree $<n_-$ exists even on the semidefinite boundary: use the finite square case of Dritschel–Rovnyak, [Theorem 2.1, pp. 4–7](https://arxiv.org/pdf/0903.3639v1), allowing non-full outer range. If one prefers the strictly positive formulation used for the robust lemma, replace $F$ by $(1-\tau)F+\tau I$, factor, and let $\tau\downarrow0$ at the fixed finite $N,k,h$ by compactness of the encoding isometries. Writing $G(z)=\sum_{j<n_-}G_j z^j$, $Vx=(G_j x)_j$ is an isometry and $V^*((J_{n_-}^*)^s\otimes I)V=q_s(P)C_s$ simultaneously for $s\le h$. Reverse the register order in (4), then code by $V$. One isometry into the original native space has maximum moment discrepancy at most $d_{n_-,h}+C N^{-\delta}$, since $\|C_s\|\le1$. This *approximate* assertion does not use a fixed-point argument or a floor deteriorating with $h$.

## 3. A whole history of one vector in the kernel of the long native approximant

Use TRACE-1834 §1: each even $2\le n\le a\log N$ has a native rank-$\le C_0d e^{-cn}$ approximant to $D^n$ with operator error $\varepsilon=C N^{-1}$. On a reducing summand restrict/compress the approximant with no worse rank or error. Take a fixed $A_+$ with $C_0 e^{-cA_+}<1/2$ and let $n_+$ be the least even integer not below $t+A_+$. Uniformly for $t\le a'\log N$ this clock lies in the corridor at all large levels, and the rank is below $k$. For any isometry $Z$ of rank $k$ choose one unit $x$ in its image intersecting the kernel. Then $\|D^{n_+}x\|\le\varepsilon$. The same $x$ must serve every lag below.

Write $n=n_+$, $F=(I-D^*D)^{1/2}$ and $y_j=FD^j x$ for $j\ge0$. Use the convention of writing moments as $x^*D^s x$. Let $B=\sum_{j<n}\|y_j\|^2=1-\|D^nx\|^2$. The scalar polynomial
\[
        P_x(t)=\left\|\sum_{j=0}^{n-1}e^{ijt}y_j\right\|^2/B
\]
is in $\mathcal P_n$ and its positive coefficient is $B^{-1}\sum_{j<n-s}y_j^*y_{j+s}$. For $1\le s<n$, telescoping gives $x^*D^s x=\sum_{j=0}^{n-1}y_j^*y_{j+s}+(D^n x)^*D^{n+s}x$. The missing terms with $n-s\le j<n$ have sum bounded by $\varepsilon$: their first factor has total square at most one, and their second has total square at most $\sum_{j=n}^{n+s-1}\|FD^jx\|^2\le\|D^nx\|^2$. The endpoint costs $\varepsilon^2$ and normalization costs at most $\varepsilon^2$, since Cauchy--Schwarz bounds the truncated correlation by $B$ and $1-B=\|D^nx\|^2\le\varepsilon^2$. For $s\ge n$, the coefficient is zero and $|x^*D^s x|\le\varepsilon$ by contraction. Consequently all moments of this one vector are within $\varepsilon+2\varepsilon^2$ of the coefficients of a single normalized positive degree-$<n$ polynomial, uniformly in *all* positive lags.

Now test the one-point Toeplitz datum $C_s=I_k$ for every $s\le h$. On $x$ the discrepancy for any proposed $Z$ is at least $d_{n_+,h}-\varepsilon-2\varepsilon^2$. The same holds for any scalar phase point after translating the test polynomial and twisting $D$ by that phase. No eigenvector or phase averaging is used. This proves (2).

## 4. Evaluation to leading order and the full-loss horizon

For $1\le h<n$, testing just the last lag gives $d_{n,h}\ge1-\cos(\pi/(\lceil n/h\rceil+1))$: the $h$-step nilpotent shift splits into paths of lengths at most $\lceil n/h\rceil$, and the top eigenvalue of the real part of an $l$-vertex path is $\cos(\pi/(l+1))$. All complex phases have the same maximum after diagonal conjugation. Conversely using the normalized squared Fourier polynomial of the sine vector of the $n$-vertex path gives $d_{n,h}\le h^2(1-\cos(\pi/(n+1)))$ by the bilateral zero-extension telescoping bound, simultaneously at all tested lags. Apply the lower at $n_+=t+O(1)$ and the upper at $n_-=t-O(1)$. For $h\le\epsilon_0t$ sufficiently small, $\lceil n_+/h\rceil+1=t/h+O(1+1/h)$ and $(n_-+1)^{-1}=t^{-1}(1+O(1/t))$. Taylor expansion of cosine with its uniform fourth-order remainder now gives (3); in particular the absolute native error $O(N^{-\delta})$ is $o(h^2/t^2)$ even for $h=1$, since $t\le a'\log N$. For $h\ge n_+$, the coefficient at the first missing degree makes both model extrema exactly one (the constant polynomial realizes the upper). This gives the stated full-loss limit. No explicit maximizer or limiting function for every intermediate ratio $h/t$ is asserted.

The finite extremal model, trigonometric factorization, numerical radius of the nilpotent shift and minimax principles are classical background. The native conclusions here come from combining rank, colored terminal escape, a uniform-in-all-lags synthesis and a one-vector observation kernel at the *same dimension clock*. They do not control the complete unmonitored form factor or provide an algebraic resonance count.
