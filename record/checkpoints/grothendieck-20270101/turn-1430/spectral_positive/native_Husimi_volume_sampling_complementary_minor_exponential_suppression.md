# Continuous Husimi volume sampling: macroscopic complementary compression suppression

This concerns actual principal exterior minors, not an absolute bound on the unnormalized characteristic polynomial, and not a proof of microscopic universality. It uses exact tight frames, volume sampling, and a standard concentration result of Pemantle--Peres (2014), rather than trajectory-by-trajectory estimates.

## 1. Exact positive subspace measure

Let $v_x$ be a continuous normalized frame in $\mathbb C^N$, $\int v_xv_x^*d\mu(x)=I/N$, $\mu$ probability. For the actual continuous periodized Husimi frame $g_x$, take $v_x=g_x/\|g_x\|$, $d\mu=\|g_x\|^2dx$. Write $G_X=v_{x_1}\wedge\cdots\wedge v_{x_k}$, and $P_X$ the orthogonal projection onto their span, $Q_X=I-P_X$. The ordered volume law is
$$d\mathbb P_k(X)=\frac{N^k}{(N)_k^{\downarrow}}\|G_X\|^2d\mu^k(X),\qquad (N)_k^{\downarrow}=N(N-1)\cdots(N-k+1).$$
The normalization and the marginal law at every smaller order follow by integrating the squared norm of the last projected vector, $(N-k+1)/N$. This is equivalently the uniform ordered $k$-subset of the full rank-$N$ projection DPP with kernel $N\langle v_x,v_y\rangle$ relative to $\mu$. In particular the first marginal is exactly $\mu$, and the second marginal density is $N(1-|\langle v_x,v_y\rangle|^2)/(N-1)$.

The conditional remaining vectors given the first $x$ have volume law in $v_x^\perp$ for the projected (renormalized, and reweighted by their squared norms) tight frame. Its exterior projector expectation is scalar because integrating the rank-one exterior tensor gives the identity on the corresponding exterior space. In particular its span projection mean is $(k-1)/(N-1)$ times the identity on $v_x^\perp$. Hence
$$\mathbb E[P_X\mid x_1=x]=p_x+\frac{k-1}{N-1}(I-p_x),\qquad p_x=v_xv_x^* .\tag{1}$$
Given all of $X$, the remaining $N-k$ samples form the rank-$N-k$ projection DPP for $Q_X$ with kernel $N\langle Q_X v_x,Q_Xv_y\rangle$. This follows exactly from Gram--Schmidt determinant factorization; conditional law is positive and normalized.

For any unitary $U$, Jacobi's complementary-minor identity gives
$$\langle G_X,\Lambda^k U G_X\rangle=\|G_X\|^2 \det(P_X U|_{P_X})=\|G_X\|^2\det U\,\overline{\det(Q_XU|_{Q_X})}.\tag{2}$$
Integrating (2) against $N^k d\mu^k/k!$ yields $\operatorname{Tr}\Lambda^k U=\binom Nk\mathbb E_k\det(P_XU|_{P_X})$. The same identity with the conjugated complementary compression holds *pointwise*. Conditional $Y$ from the positive complement law has $\operatorname{span}(Q_Xv_y:y\in Y)=Q_X$ almost surely; this does not assert that the original unprojected $v_y$ are in the complement.

## 2. Linear mean moving-subspace leakage from one-body geometry

Put $S_X=\sum_{i=1}^k p_{x_i}$ and
$$D_X=\operatorname{Tr}(Q_X U P_X U^*),\qquad T_X=\operatorname{Tr}(Q_X U S_X U^*),\qquad a=\int |\langle v_x,Uv_x\rangle|^2d\mu(x).$$
By exchangeability and (1), exactly
$$\mathbb E T_X=\frac{k(N-k)}{N-1}(1-a).\tag{3}$$
Moreover the exact pair marginal and tight frame give
$$\mathbb E\operatorname{Tr} S_X^2=k+\frac{Nk(k-1)}{N-1}\int |\langle v_x,v_y\rangle|^2(1-|\langle v_x,v_y\rangle|^2)d\mu(x)d\mu(y)\le k+\frac{k(k-1)}{N-1}.\tag{4}$$
Let $A=P_X U^*Q_X U P_X$. This is positive, $A\le P_X$, $\operatorname{Tr}A=D_X$, and $T_X=\operatorname{Tr}(AS_X)$. Hilbert--Schmidt Cauchy and then Cauchy in expectation give $\mathbb E T_X\le(\mathbb E D_X\,\mathbb E\operatorname{Tr}S_X^2)^{1/2}$, so
$$\mathbb E D_X\ge d_{N,k}(a):=\frac{k(N-k)^2(1-a)^2}{(N-1)(N+k-2)}.\tag{5}$$
For each $\delta>0$, $\delta N\le k\le(1-\delta)N$ and $a\le1-\eta$, this is $\ge (\delta^3\eta^2/2)N$. No Gram inverse bound, frame separation, or resampling approximation is used. Also $D_X$ is the same leakage for complementary $Q_X$ (both equal $k-\|P_XUP_X\|_{HS}^2$ by block unitarity, after adjusting the diagonal block rank for $Q$).

## 3. Concentration and absolute normalized exterior bound

Replacing one sample changes $P_X$ by a difference of two projections each extending the common span by rank at most one. Thus $\|P_X-P_{X'}\|_1\le2$ and $|\operatorname{Tr}P_X-\operatorname{Tr}P_{X'}|\le1$, even on rank-deficient tuples. The trace form $D(P)=\operatorname{Tr}P-\operatorname{Tr}(PUPU^*)$ therefore changes by at most 5. More generally one insertion/removal changes it by at most 3. The projection is a Borel function (pseudoinverse, or spectral limit), defined globally, and no discontinuous extension from the full-rank set is needed.

Use the full rank-$N$ DPP and its random uniform $k$-subset. Conditional on the full configuration, expose the random ordered subset one label at a time; two possible next labels can be coupled for all unexposed labels by transposing those two labels, leaving selected subsets equal or differing by one replacement. Therefore Doob martingale increments are bounded by 5. In particular the conditional lower-tail estimate about $F(Z)=\mathbb E[D_X\mid Z]$ is $\exp(-b^2/(50k))$. The full DPP conditional mean $F$ changes by at most 5 under replacement of one full-set point by coupling the same subset labels (or more generally 5 times the number of replacements). In exact full mass $N$ this is Lipschitz for total variation with constant at most 5 under either customary TV convention. The homogeneous statement below requires only full mass $N$, so no extension to varying mass is needed.

The concentration theorem used is R. Pemantle and Y. Peres, *Concentration of Lipschitz functionals of determinantal and other strong Rayleigh measures*, Combin. Probab. Comput. 23 (2014), 140–160, DOI 10.1017/S0963548313000345, arXiv:1108.0687, Theorem 3.4 (homogeneous point process with stochastic covering; full projection DPP has the property by their Proposition 6.2). Its lower-tail estimate with Lipschitz constant $L$ is $\exp(-b^2/(8NL^2))$. The continuous frame lies on the compact standard Borel torus, equivalently a Borel subset of Euclidean space, as allowed there. Consequently splitting the deviation into two halves,
$$\mathbb P_k(D_X\le\mathbb E D_X-b)\le e^{-b^2/(200k)}+e^{-b^2/(800N)}.\tag{6}$$

The compression $B=P_X U|_{P_X}$ has singular values in $[0,1]$ and $\sum_{i=1}^k(1-s_i(B)^2)=D_X$. Hence $|\det B|^p\le\exp(-pD_X/2)$ for every fixed $p>0$, also if singular. From (5)–(6),
$$\mathbb E_k |\det(P_XU|_{P_X})|^p\le e^{-p d_{N,k}(a)/4}+e^{-d_{N,k}(a)^2/(800k)}+e^{-d_{N,k}(a)^2/(3200N)}.\tag{7}$$
In particular for bulk $k$, $a\le1-\eta$, this is exponentially small in $N$. Jacobi (2) gives identical absolute bound for the coupled complementary compression and all fixed positive powers of their product. In normalized exterior trace form,
$$\binom Nk^{-1}|\operatorname{Tr}\Lambda^k U|\le C_{\delta,\eta}e^{-c_{\delta,\eta}N}.$$
This also controls the normalized absolute integral of the physical determinant, not just its signed trace.

## 4. Literal native specialization

For the fixed BGS operator and its actual continuous periodized Gaussian frame, $a_N\to0$. More generally this holds for $U_N^j$ for each fixed nonzero integer $j$. Proof: the native fixed-time Egorov property (ordinary Weyl convention, exact fixed kick) and coherent evaluation imply $\|[\operatorname{Op}_N(f)-f(x)]v_x\|\to0$ and $\|[\operatorname{Op}_N(f)-f(\Phi^j x)]U_N^j v_x\|\to0$ for every fixed smooth real $f$, uniformly in $x$. The first statement follows by testing the second moment using the fixed-symbol product law; the second follows by conjugation and fixed-time Egorov. If $x\ne\Phi^j x$, choose a real smooth separating $f$. Selfadjointness then gives
$$|f(x)-f(\Phi^j x)|\,|\langle v_x,U_N^j v_x\rangle|\le\|[\operatorname{Op}_N(f)-f(x)]v_x\|+\|[\operatorname{Op}_N(f)-f(\Phi^j x)]U_N^jv_x\|.$$
The literal hyperbolic torus perturbation is Anosov, with finite fixed-point set for each fixed iterate; thus the overlap tends to zero almost everywhere and is bounded by one. The norm density $\|g_x\|^2=1+O(e^{-cN})$ from the exact continuous frame gives $a_N\to0$ by dominated convergence. This invokes only the established fixed-time native Egorov and product calculus (e.g. `native_full_aperture_planck_commutator_adjacent_phase_exclusion.md`, fixed-time scaled Egorov estimates); no long-clock hypothesis enters.

Therefore (7) holds for each actual fixed nonzero clock, uniformly for $\delta N\le k\le(1-\delta)N$. It is a genuine complementary physical subspace minor suppression at positive density, and gives a typical-volume-sampled fermionic mismatch of order $N$. It does not bound the unnormalized exterior trace by $o(1)$: the binomial entropy can dominate the exponential constant in (7). Nor does it give a lower bound for the positive mixed cot-sector coefficient, whose coherent polynomial $F_m(U)$ contains signed clock sums with $m\asymp N$. No positivity claim about one trajectory term within a squared Gram component follows from (7). Those remain unresolved.

## 5. Intrinsic absolute-integral obstruction, even for Haar

The missing binomial factor cannot be removed by a universally valid stronger estimate of the absolute volume integral, even in the desired random-matrix model. Put $D_k=\binom Nk$, and let $U$ now be Haar only as a control, independent of the volume frame. For every fixed rank-$k$ subspace $P$ with normalized decomposable wedge $v$ and $Z=|\langle v,\Lambda^k Uv\rangle|$, Schur orthogonality gives $\mathbb E_U Z^2=D_k^{-1}$. The doubled highest-weight vector $v\otimes v$ lies in the single irreducible representation of highest weight $(2^k)$, of dimension
$$D_{2,k}=D_k^2\frac{N+1}{(k+1)(N-k+1)}$$
by the Weyl dimension product (the ratio is at most one). Applying Schur orthogonality to that vector gives $\mathbb E_U Z^4=D_{2,k}^{-1}$. Hölder interpolation between the first, second and fourth moment implies
$$D_k^{-1/2}\sqrt{\frac{N+1}{(k+1)(N-k+1)}}\le\mathbb E_U Z\le D_k^{-1/2}.$$
This does not depend on $P$ or the frame. Therefore
$$\sqrt{D_k}\sqrt{\frac{N+1}{(k+1)(N-k+1)}}\le\mathbb E_U\left[D_k\mathbb E_X|\det(P_XU|_{P_X})|\right]\le\sqrt{D_k}.$$
For bulk $k$, the unnormalized absolute physical exterior integral is exponentially large in Haar expectation. In particular no uniform estimate reducing it to $o(1)$ via absolute compression suppression alone can even recover Haar microscopics. Signed cancellation has to survive at least this scale; the complementary positive volume law does not turn the original determinant into a positive coefficient measure.
