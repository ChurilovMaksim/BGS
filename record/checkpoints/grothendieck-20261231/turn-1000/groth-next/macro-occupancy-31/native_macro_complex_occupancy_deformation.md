# Deterministic macro-renewal ratio: complex occupancy deformation at the shortened linear clock

Fix the actual unitary $U_N$, rank-$N$ tight frame $E_x=|g_x\rangle\langle g_x|/N$, $N^2$ labels, $\sum E_x=I$, and the established literal Gaussian overlap and coherent short-return prefix (TRACE556 and the strict leaf-loop source): $\sup_x\sum_y|\langle g_x,g_y\rangle|\le C N$ and $\sum_{k=1}^{L}\max_x|\langle g_x,U_N^k g_x\rangle|\le C$, where $L=\lfloor c\log N\rfloor$. No eigenbasis or external spectral randomness is imposed.

Let $r=r_N\to\infty$, $r=o(\log\log N)$, and define the scalar renewal polynomial $f_r(w)=r^{-1}\sum_{j=r}^{2r-1}w^j$. Fix $b>a>0$, $A=e^{-(b+a)/N},C=e^{-(b-a)/N}$, and $p=\gamma r/N$, with fixed $0<\gamma<(b-a)/32$. For any complex $Q$ with $|Q|\le1$, put $t=1-Q$, $q=1-pt$. Let $B=\sum_x\epsilon_x E_x$, where the $\epsilon_x$ are independent auxiliary Bernoulli(p) labels. Define
\[
 D_{B,Q}(w)=\det\{I-f_r(wU_N)(I-tB)/q\},\qquad
 \mathcal F_{B,Q}(z)=D_{B,Q}(Cz)/D_{B,Q}(Az).
\]
The unmarked macro ratio is $\mathcal F_0(z)=\det(I-f_r(CzU_N))/\det(I-f_r(AzU_N))$. The scalar mean $B=pI$ restores this ratio exactly for all $Q$.

**Theorem.** Uniformly on the closed unit $Q$-disk,
\[
 \|\mathbb E\mathcal F_{B,Q}-\mathcal F_0\|_{H^1}\le e^{2ar} C_{a,b,\gamma}(r/\log N+N^{-1}),\qquad
 \mathbb E\|\mathcal F_{B,Q}-\mathcal F_0\|_{H^2}^2\le e^{4ar}C_{a,b,\gamma}(r/\log N+N^{-1}).
\]
Both vanish. At every finite physical Taylor degree this analytic expectation multiplies each colored Eulerian complete-graph coefficient with $m$ macro edges, distinct labels $i$, and occupation numbers $n_i$ by the **exact** factor
\[
 \prod_i(1-p+pQ^{n_i})/(1-p+pQ)^m .
\]
Thus this entire occupancy deformation, including all its fixed $Q$-derivatives on compact subdisks, is asymptotically invisible in the indicated Hardy norms. The result holds for the full ratio, not a coefficientwise truncation of the graph expansion. It neither asserts bounded variation of the signed occupancy measure nor resolves near-simple giant cycles, physical W6 or Sine₂.

## Proof

Write $\delta=(b-a)/2$ and $R=e^{-\delta/N}>C$. Every partial matrix $B$ of the Lindeberg replacement (including the coordinate interpolation) satisfies $0\le B\le I$; hence $\|I-(1-Q)B\|\le1$ because for $0\le s\le1$ it is the convex combination $(1-s)+sQ$. Also $|q|\ge1-2p$. For $|w|\le R$ we have $\|f_r(wU)\|\le |w|^r\le e^{-\delta r/N}$. Consequently
\[
 \|f_r(wU)(I-tB)/q\|\le e^{-\delta r/(2N)}<1
\]
for large N with the stated restriction on $\gamma$. The determinant polynomial $D_{B,Q}(w)$ (constant coefficient 1, degree at most $(2r-1)N$) has no roots in $|w|\le R$. Factoring it over its roots yields a product of scalar ratios $(1-Cz/\rho)/(1-Az/\rho)$, each of modulus at most $\sqrt{C/A}$ on $|z|\le1$ (maximum over angle is $(1+C|z/\rho|)/(1+A|z/\rho|)\le\sqrt{C/A}$). Hence the uniform analytic bound $M_N=e^{2ar}$ for all partial/interpolated matrices, without any determinant lower bound depending on dimension.

For partial independent Bernoulli or constant-p coordinates, the same Gaussian overlap row argument in the preceding physical thinning source gives
\[
 \Pr(\|B\|>M\log N/N)\le N^{-K}
\]
for arbitrary fixed K, uniformly in the coordinate omitted or resampled. Indeed the AB/BA spectral-radius bound controls $N\|B\|$ by $\max_x\sum_y d_y|\langle g_x,g_y\rangle|$, and each row has summands in $[0,1]$ and total expectation $O(Np)=O(r)=o(\log N)$. Exponential Markov and union bound over $N^2$ rows prove the assertion with sufficiently large fixed M.

### Short physical Fourier prefix for the macro resolvent

For such a good partial B define $T=(I-tB)/q$, $V(w)=f_r(wU)T$ and $G(w)=(I-V(w))^{-1}$. Then $\|T-I\|=O(\log N/N)$ uniformly in Q. The scalar function $H_x(\zeta)=2\langle g_x,G(R\zeta)g_x\rangle-1$ has nonnegative real part on the unit disk, since $\Re(2(I-V)^{-1}-I)\ge0$ for every contraction V, and $H_x(0)=1$. By the scalar Herglotz representation write $H_x=1+2\sum_{k\ge1}\widehat\mu_x(k)\zeta^k$ for a probability measure on the circle. This representation follows by taking a weak subsequence of the nonnegative harmonic real-part densities at radii tending to one.

The renewal coefficients $u_k=[w^k](1-f_r(w))^{-1}$ satisfy $u_0=1$, $u_k=0$ for $0<k<r$, $u_k=1/r$ for $r\le k<2r$, and $0\le u_k\le1/r$ for all $k\ge r$ by induction from $u_k=r^{-1}\sum_{j=r}^{2r-1}u_{k-j}$ (negative subscripts zero). At $T=I$ the exact norm-summed short prefix is therefore at most $C/r$, since $[w^k]G(w)=u_k U^k$. For general good T, the formal Neumann expansion at physical degree $k\le L$ only includes $j\le L/r$ factors. Each term in $V(w)^j$ compares a product of $j$ unitary powers followed by T to the same powers without T with operator error at most $j\|T-I\|(1+\|T-I\|)^{j-1}$. The scalar positive coefficients of $f_r(w)^j$ have total at most 1 through degree L. Thus the sum of errors over all short physical coefficients is $O((L/r)^2\log N/N)=o(1)$. Multiplying by $R^k\le1$ preserves these bounds. This proves $\sum_{k=1}^L |\widehat\mu_x(k)|\le C'$ uniformly.

Fejér kernel testing gives the standard arc cap $\mu_x(I)\le C(|I|+1/L)$; the reflected convolution has the same cap and Fourier coefficients $|\widehat\mu_x(k)|^2$. The shifted Fejér majorant or shell estimate gives $\sum_{k=j}^{j+H-1}|\widehat\mu_x(k)|^2\le CH/\min(H,L)$. In particular the physical radial buffer $C/R=e^{-\delta/N}$ gives for both $s=A,C$
\[
 \int_{|z|=1}|\langle g_x,(G(sz)-I)g_x\rangle|^2\,dz\le C N/\log N.
\]
This is a physical-frequency estimate, not the false direct Parseval argument in macro-edge index for a nonhomogeneous polynomial.

### Rank-one update and complex Lindeberg

At a good partial B with coordinate x omitted, determinant lemma gives the ratio along the real interpolation $u\in[0,1]$:
\[
 \mathcal F_{B+uE_x,Q}=\mathcal F_{B,Q}\frac{1+u\alpha_C}{1+u\alpha_A},\quad
 \alpha_s(z)=\frac tN\langle g_x,(G(sz)-I)(I-tB)^{-1}g_x\rangle .
\]
Here $G V=G-I$ and $f_r(wU)/q=V(w)(I-tB)^{-1}$. The inverse exists for good B, has norm $1+O(\log N/N)$, and replacing it by I incurs pointwise error $O(\log N/(Nr))$ using $\|G-I\|=O(N/r)$. Therefore $\|\alpha_s\|_2^2\le C/(N\log N)$. Moreover $|\alpha_s|=O(1/r)=o(1)$ pointwise, so $|1+u\alpha_A|\ge1/2$ uniformly, including complex Q. Differentiating the quotient exactly gives
\[
 \|\mathcal F(1)-\mathcal F(0)\|_2^2\le C M_N^2/(N\log N),\qquad
 \sup_{u\in[0,1]}\|\mathcal F''(u)\|_1\le C M_N/(N\log N).
\]
Conditional Taylor about p cancels the real Bernoulli interpolation's first derivative exactly; its remainder expectation is bounded by the second derivative times $p(1-p)/2$. Summing all $N^2$ coordinates gives $C M_N r/\log N$, plus $O(M_N N^{2-K})$ for bad partial matrices. Independent-coordinate Efron–Stein in the Hilbert space $H^2$ bounds the mean-square fluctuation by $C M_N^2 r/\log N+O(M_N^2 N^{2-K})$. Finally the deterministic mean difference obeys $\|\mathbb E\mathcal F-\mathcal F_0\|_2^2\le2M_N\|\mathbb E\mathcal F-\mathcal F_0\|_1$. Taking $K\ge4$ proves both estimates. No analytic continuation in complex Bernoulli probability has been assumed.

### Exact graph occupations

The tight-frame determinant identity $\det(I-f_r(wU)J^*\operatorname{diag}(1-t\epsilon_x)J/q)=\det(I-Jf_r(wU)J^*\operatorname{diag}(1-t\epsilon_x)/q)$ applies formally and analytically. Expanding each colored edge of the complete graph determinant-ratio algebra, the factor for an occupied label of outgoing degree $n_i$ is $(1-t\epsilon_i)^{n_i}/q^{n_i}$. Its expectation is $(1-p+pQ^{n_i})/q^{n_i}$, independently over distinct actual labels. Every fixed physical Taylor coefficient is finite, and the ratio representative is analytic uniformly near the physical disk for every Q in the disk, so this gives the exact stated deformation with no illicit absolute summation across all graphs. The uniform Hardy convergence and Cauchy's formula in Q give all fixed derivatives uniformly on compact open subdisks. For instance at $Q=0$ the first logarithmic derivative of each multiplier is $p(n_1-m)/(1-p)$, where $n_1$ here denotes the number of singly occupied labels; it therefore tests the total count of visits to multiply occupied labels. This statement is a weighted signed constraint, not separate positive deletion. All coefficients with each occupation equal one are exactly invariant for every Q and N, a structural blind spot of this method. A total unmatched-W6 evaluation needs a new mechanism for that near-simple sector.
