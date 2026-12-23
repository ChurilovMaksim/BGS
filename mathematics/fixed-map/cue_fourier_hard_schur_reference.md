# A CUE-eigenvalue reference with nonzero hard microscopic Schur phase and negative canonical signed hit

**Claim:** BGS-TRACE-1124.

**Not the Haar-eigenvector ensemble or the literal map.** Let \(N=41^n\) along even n if one wants rank-one maximal colors, equip the computational coordinates with rank-one colors, take exact CUE-distributed eigenangles and label them by an independent uniform random permutation, and set
\[
  U_*=F_N\operatorname{diag}(e^{i\theta_a})F_N^*,\qquad a\in\mathbb Z/N,
\]
with \(F_N\) the cyclic Fourier matrix. Its eigenvectors are deterministic Fourier vectors, not Haar. Its eigenphase law is **exactly CUE** for every N. For the diagonal color projection \(\Pi\), set \(Q=I-\Pi\) on the ordinary Hilbert–Schmidt operator space, and \(d_m=\operatorname{Tr}\operatorname{Ad}(U_*)^m-\operatorname{Tr}_{Q}(Q\operatorname{Ad}(U_*)Q)^m\). We show that its microscopic normalized Schur phase is nonzero and, for the literal canonical window \(\omega(u)=16(1-4|u-3/2|)_+^2\),
\[
 N^{-2}\sum_m\omega(m/N)d_m\ \longrightarrow\ D_{\rm ref}
 \quad\text{in }L^2,\qquad -0.048<D_{\rm ref}<-0.009.
\tag{1}
\]
No inference is made for native \(U_N\) or true Haar-distributed U. This is a second qualified comparator, showing that even the exact CUE **spectrum** does not imply a zero hard Schur phase or zero signed hit contribution.

## 1. Exact circulant compression

On diagonal coordinates, \(\Pi\operatorname{Ad}(U_*^m)\Pi\) is the bistochastic circulant matrix \((|(U_*^m)_{xy}|^2)_{x,y}\). Its Fourier eigenvalues are \(N^{-1}\sum_a e^{im(\theta_a-\theta_{a+k})}\), possibly with k reversed by convention. Thus for \(|z|<1\) the compressed resolvent \(G(z)=\Pi(I-z\operatorname{Ad} U_*)^{-1}\Pi\) has exact eigenvalues
\[
 g_{N,k}(z)=\frac1N\sum_{a=0}^{N-1}\frac{1}{1-ze^{i(\theta_a-\theta_{a+k})}},\qquad
 k\in\mathbb Z/N.
\tag{2}
\]
Every eigenvalue has real part \(>1/2\). The right-half-plane branch gives \(L_N(z)=\sum_k\log g_{N,k}(z)\), with \(L_N(0)=0\), and the exact hard Schur identity is \(L_N(z)=\sum_{m\ge1}d_m z^m/m\). The term \(k=0\) is \(-\log(1-z)\) and is immaterial after N normalization at the microscopic radii considered here.

## 2. Assigned CUE edge gaps: uniform Poisson limit, explicit tail

Fix \(s=c-ix\), \(c>0\), \(z=e^{-s/N}\). Put \(t_{a,k}=N[\theta_a-\theta_{a+k}]_{(-\pi,\pi]}\) and
\[
 f_{s,N}(t)=\frac{1}{2N}\coth\left(\frac{s-it}{2N}\right),\qquad
 g_{N,k}(z)=\frac12+\sum_a f_{s,N}(t_{a,k}).
\]
On bounded t, \(f_{s,N}(t)\to f_s(t)=1/(s-it)\) uniformly; real parts of these functions are nonnegative. For any nonzero moving k the point process of these assigned directed gaps tends on bounded sets to a Poisson point process with intensity
\[
 \lambda(t)=\frac{1}{2\pi}-h(t),\qquad
 h(t)=\frac{1}{2\pi}\left(\frac{\sin(t/2)}{t/2}\right)^2.
\tag{3}
\]
Also the two marked processes for moving \(k,k'\), \(k'\ne\pm k\), tend jointly to independent instances. Here N is odd, so cycles of a nonzero translation in its additive label group have length at least 3. This is a statement about sparse **assigned edges**, not the entire CUE nearest-neighbor process.

Proof by factorial moments: the exact CUE n-point intensity is \(\det[K_N(\theta_i,\theta_j)]\) with \(K_N(u,v)=(2\pi)^{-1}\sum_{a=0}^{N-1}e^{ia(u-v)}\), following from expansion of the Vandermonde-squared joint density and orthonormality of the first N Fourier characters. For r prescribed disjoint directed edges (with any fixed mark assignment), their 2r distinct, randomly labeled angles have joint density \(\rho_{2r}/(N)_{2r}\). Integrate one angle as center and one scaled difference in the designated bounded gap set for each edge. Jacobian is \(N^{-r}\). At pairwise distinct limiting centers, the normalized kernel matrix tends block diagonal, with each pair determinant \(1-\operatorname{sinc}^2(t/2)\); cross-center entries tend to zero by the finite geometric series. Hadamard gives a dominating constant for the scaled density. This yields \(N^{-r}\) times the product of the designated \(\lambda\) integrals, plus \(o(N^{-r})\). The number of disjoint ordered edge choices is \(N^r+O_r(N^{r-1})\) uniformly in k, or in the two-mark case by bounded degree of the label graph. For choices with overlaps, a pattern with v vertices and b connected components has \(O_r(N^b)\) embeddings, since within a component every edge shift is prescribed. All angle gaps bounded by \(R/N\) force every component within \(O_r(R/N)\) of one center; the same Hadamard bound on the joint randomly labeled density gives probability \(O_{r,R}(N^{-(v-b)})\). Distinct selected edges cannot form a two-vertex parallel/reverse pair (odd N, and in the two-mark case \(k'\ne\pm k\)). Thus any overlap has \(v\ge2b+1\) and contributes \(O_{r,R}(N^{-1})\). All finite mixed factorial moments converge, giving the stated Poisson convergence and independence, uniformly along all allowed moving labels.

Here is a tail estimate which avoids assuming independent gaps. On \(R<|t|\le\pi N\), for large enough fixed \(R\) depending on s,
\[
 |f_{s,N}(t)|\le C_s/|t|,\qquad
 |f_{s,N}(t)+f_{s,N}(-t)|\le C_s/t^2 .
\tag{4}
\]
Use the denominator \(1-e^{-(s-it)/N}\) for the first bound and the identity \(f_{s,N}(t)+f_{s,N}(-t)=N^{-1}\sinh(s/N)/(\cosh(s/N)-\cos(t/N))\) for the second. Conditional on the unlabeled angles, write the tail sum over the selected k-edges with weights \(w_{ij}=f_{s,N}(N[\theta_i-\theta_j])\mathbf1_{|N[\theta_i-\theta_j]|>R}\) for each ordered distinct pair. Put \(m_2=\operatorname{Avg}_{i\ne j}|w_{ij}|^2\). The conditional variance of the sum is \(O(Nm_2)\). Indeed two edges sharing a vertex cost \(O(m_2)\) each by Cauchy, and there are \(O(N)\) such pairs. For disjoint label edges, sample two independent uniform ordered distinct pairs of eigenangle indices and condition on their four indices being distinct. This is their joint assignment rule. The collision probability is \(O(1/N)\) conditionally on either pair, so Cauchy on the collision event shows that the conditional covariance differs from zero by \(O(m_2/N)\). Sum the \(O(N^2)\) disjoint edge pairs. This argument also includes the single-edge variances.

The normalized labeled CUE pair density is bounded by an absolute constant, again by Hadamard. Thus by (4), \(\mathbb E m_2=O_s((NR)^{-1})\). The conditional tail mean is \((N-1)^{-1}\sum_{i\ne j} w_{ij}\), whose expectation in absolute value is \(O_s(R^{-1})\) by symmetrizing i,j and using the second bound in (4). The full tail therefore has \(L^1\) bound \(O_s(R^{-1/2})\), uniformly k,N. All finite truncations \(1/2+\sum f_{s,N}\) stay in \(\Re\ge1/2\), so the principal log is 2-Lipschitz there. On a bounded truncation, expectation of the log also converges, since the absolute log is bounded by \(C_{s,R}+\log(1+\#\text{edges})\) and the bounded-set first/second factorial moments supply uniform integrability. This proves convergence of \( \mathbb E\log g_{N,k}\) to the log expectation of the Poisson model, with the symmetric tail convention below. For **imaginary parts**, boundedness by \(\pi/2\), the same tail estimate and the two-mark convergence show that covariance of distinct \(k,k'\) with \(k'\ne\pm k\) tends uniformly to zero. The exceptional count is \(O(N)\), hence the normalized sum of phases converges in \(L^2\) to its deterministic benchmark.

## 3. Explicit limiting phase

Let \(\mathcal P\) be the intensity-(3) Poisson process and define
\[
 G_s=\frac12+\lim_{R\to\infty}\sum_{t\in\mathcal P,\ |t|\le R}\frac{1}{s-it}.
\]
The symmetric limit is in \(L^2\): the tail variance integrates \(|f_s|^2\lambda\), of order \(1/R\), and the even intensity plus paired estimate grants a Cauchy tail mean. Always \(\Re G_s\ge1/2\). The Poisson generating formula, first for finite R and then by convergence, yields
\[
 \mathbb E e^{-v G_s}=e^{-v}\exp[A_s(v)],\qquad
 A_s(v)=\int_{\mathbb R} h(t)\left(1-e^{-v/(s-it)}\right)dt
 \quad(v\ge0).
\tag{5}
\]
Indeed the homogeneous intensity \(1/(2\pi)\) contributes \(-v/2\) to the exponent: the symmetric integral of \(f_s/(2\pi)\) is \(1/2\), and \(\int f_s^j\,dt=0\) for integers \(j\ge2\) by the decaying antiderivative. The higher exponential series is absolutely integrable using \(|f_s|^2 e^{v/c}\); the remaining extraneous \(1/2\) in \(G_s\) accounts for the other \(-v/2\). It follows that
\[
 F(s):=\mathbb E\log G_s=\int_0^\infty e^{-v}\frac{1-\exp[A_s(v)]}{v}\,dv,
 \quad
 N^{-1}\Im L_N(e^{-s/N})\ \longrightarrow\ \Im F(s)\ \text{in }L^2.
\tag{6}
\]
The integral for the principal log is obtained by integrating the difference \(e^{-v}-e^{-vG_s}\). Interchange with expectation near zero is justified by \(\mathbb E|G_s-1|<\infty\) and the segment \(\Re\ge1/2\); at infinity both exponentials have exponential envelope.

For a simple nonzero reference, take \(s=c-ic\) and \(c\) large fixed. The Fourier transform of \(h\) is the triangle \((1-|u|)_+\), so \(\int h(t)/(s-it)\,dt=1/s-(1-e^{-s})/s^2\). Also \(|A_s(v)|\le\min(v/c,2)\) and \(A_s(v)=v\int h(t)/(s-it)dt+O(v^2/c^2)\) via the Taylor integral in the accretive half-plane. Expanding the last exponential under (6) gives \(F(s)=-1/s+O(c^{-2})\). Therefore \(\Im F(c-ic)=-1/(2c)+O(c^{-2})\), nonzero. Even with exact CUE eigenphase marginal, the proposed zero hard microscopic phase does not follow.

## 4. Hard canonical signed timed limit and an exact negative certificate

For \(v\ge0,u>0\) put
\[
 a_v(u)=\rho(u)\sum_{j\ge1}
       \frac{(-1)^{j+1}v^j u^{j-1}}{j!(j-1)!},
 \qquad \rho(u)=(1-u)\mathbf1_{0\le u\le1}.
\]
It is \(\rho(u)v J_1(2\sqrt{vu})/\sqrt{vu}\). The elementary integral representation \(J_1(x)=(x/\pi)\int_{-1}^1\sqrt{1-t^2}e^{ixt}dt\) gives \(|a_v(u)|\le v\rho(u)\). Laplace inversion using \(\widehat h(u)=(1-|u|)_+\) in each term of (5) gives \(A_s(v)=\int_0^\infty e^{-su}a_v(u)\,du\). For \(c=\Re s>1\), the weighted \(L^1\) norm is at most \(v/c\); expanding \(\exp A_s(v)\), Tonelli with \(\sum_{k\ge1}1/(k c^k)<\infty\) gives
\[
 F(s)=\int_0^\infty e^{-su}b(u)\,du,\quad
 b(u)=-\sum_{k\ge1}\frac1{k!}\int_0^\infty e^{-v}v^{-1}a_v^{*k}(u)\,dv .
\tag{7}
\]
Let \(W(u)=u\omega(u)\). The exact hard Fourier extraction at \(\rho_N=e^{-c/N}\) uses compensated weights \(a_m=m\omega(m/N)e^{cm/N}\). At angle \(x/N\) their sum divided by \(N^2\) tends to \(\widehat{(We^{c\,\cdot})}(x)\); the second-difference bound gives domination by \(C_c/(1+x^2)\) on \([-\pi N,\pi N]\). Equation (6), the uniform phase bound and dominated Minkowski thus give \(L^2\) convergence of the timed difference. Fourier inversion of (7) for positive-time \(W\) gives precisely
\[
                    D_{\rm ref}=\int_{5/4}^{7/4} W(u)b(u)\,du .
\tag{8}
\]
For explicit sign rigor, retain \(k\le6\) in (7) and, on expanding the k factors, retain total additional power \(m=\sum (j_i-1)\le44\). The finite rational value is between \(-29/1000\) and \(-28/1000\) (approximately \(-0.028881006976084086\)). Below is an exact rational replay. For \(k>6\), use \(|a_v|\le v\rho\), \(\|\rho\|_1=1/2,\|\rho\|_\infty=1\), and \(\int W=4\): the discarded absolute total is at most \(4\sum_{k>6}2^{1-k}/k\le1/56\). For \(m>44\) and \(k\le6\), on \(\sum u_i=u\le B=7/4\), the product-series absolute coefficient after \(v^{m+k}\) is at most \((kB)^m/(m!)^2\) before the simplex factors. This follows from \(\sum_{\sum n_i=m}\prod u_i^{n_i}/n_i!=u^m/m!\), and \(\prod(n_i+1)!\ge\prod n_i!\ge m!/k^m\) from multinomial expansion. Bound the simplex volume by \(B^{k-1}/(k-1)!\), integrate \(e^{-v}v^{m+k-1}\) and use \(\int W=4\). The \(m\)-term upper bound is
\[
 \frac{4 B^{k-1}(m+k-1)!(kB)^m}{k!(k-1)!(m!)^2}.
\]
Its ratio for successive \(m\ge45\) is \((m+k)kB/(m+1)^2<1/3\), uniformly \(k\le6\); exact replay bounds the total tail by \(1/1000\). Thus (8) lies in the interval asserted in (1). Neither the timed sign nor the nonzero phase is inferred from a floating-point oscillatory integral.

### Rational replay for the finite signed term and tail

The exact replay is `computations/verification/verify_cue_fourier_hard_reference.py`. It computes the truncated integral by expanding the Laplace polynomials
\[
 P_n(z)=(-1)^n z^{n+1}(1-(n+1)z)/(n+1)!,\qquad
 Q_n(z)=\frac{(-1)^{n+1}}{(n+1)!}\sum_{l=0}^n\frac{l+1}{(n-l)!}z^{l+2}.
\]
With the factor $e^{-s}$ attached to shifted terms, use $P^k-k e^{-s}Q P^{k-1}$ since the window ends below 2. Integrate each inverse Laplace monomial $(u-\mathrm{shift})^{j-1}/(j-1)!$ against the exact piecewise cubic $W$. The $v$ integral gives $(m+k-1)!$. The finite rational inequalities are checked without relying on floating-point calculations or removable assertions. The analytical convergence proof is independent of this finite replay.


## 5. Same exact CUE spectrum and same absolute color weights, but zero under monotone assignment

For a contrast **within this same nonnative Fourier reference**, draw the identical CUE eigenangle multiset, but label it monotonically in \([0,2\pi)\) instead of applying an independent random permutation. Use the same deterministic Fourier eigenbasis \(F_N\) and the same diagonal aperture. Thus for each sample the two different assignments have the very same eigenvalues (not only the same marginal law), the same unordered eigenvectors, the same flat absolute eigencolor intensities \(p_{a\chi}=1/N\), and the same trace \(\operatorname{Tr}U^m\) at every integer m. Their hard corrections need not agree.

Write the new labels \(\theta_a^\uparrow\), \(a=0,\dots,N-1\). Their maximal ordered deviation from uniform grid satisfies
\[
  \max_a |\theta_a^\uparrow-2\pi a/N| \longrightarrow0
                      \qquad\text{in probability}.
\tag{9}
\]
Indeed for each fixed nonzero integer m, CUE's normalized empirical trace has second moment \(\min(|m|,N)/N^2\to0\) (equivalently integrate the exact CUE kernel). Trigonometric approximation gives empirical weak convergence in probability to Haar. Evaluating distribution functions on a finite mesh via continuous approximations and using monotonicity and continuity of the uniform distribution yields uniform distribution-function convergence in probability. The maximum ordered grid deviation follows by the elementary quantile inequality, including an \(O(1/N)\) adjustment for the indexing convention.

For every fixed \(0<\delta<1/2\), for all indices with \(\delta\le k/N\le1-\delta\), (9) implies that the cyclic gaps \(\theta_a^\uparrow-\theta_{a+k}^\uparrow\) equal \(-2\pi k/N+o_{\mathbb P}(1)\) modulo \(2\pi\), uniformly in a and in such k. Formula (2) therefore gives, uniformly in this bulk, for \(z=e^{-(c-ix)/N}\) at any fixed \(c,x\),
\[
 g_{N,k}(z)=(1-e^{-2\pi i k/N})^{-1}+o_{\mathbb P}(1).
\]
The denominators stay separated from zero on this k range, and all values and limiting values have real part at least \(1/2\). Thus the principal arguments converge uniformly in the bulk. At the displayed deterministic limiting values the arguments for k and \(N-k\) cancel exactly by complex conjugation, and the set of bulk indices is symmetric under that pairing. The excluded edges contribute at most \(O(\delta)\) to the normalized phase since each argument has absolute value at most \(\pi/2\). Letting \(\delta\downarrow0\) proves
\[
 N^{-1}\Im L_N(e^{-(c-ix)/N})\to0
                     \quad\text{in probability and }L^2
\]
(the latter follows from the uniform phase bound). The compensated canonical Fourier extraction of Section 4, with the same uniform \(C_c/(1+x^2)\) bound, gives timed hard signed correction tending to zero in \(L^2\). This differs from the rigorously negative random-order value (1) despite preserving the eigenphase multiset and the exact absolute color profiles sample by sample. It is not a statement that these two assignments share the native high-Weyl short correlations or finite-mode Hamiltonian structure.
