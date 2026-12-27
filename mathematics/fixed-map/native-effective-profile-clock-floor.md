# Effective finite-clock nonresonance for arbitrary native signed charges and cross-boundary profiles

**Registry:** BGS-TRACE-1764. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Independently reviewed quantitative extension, very far below the microscopic scale.** This uses the already registered Roy effective Lindemann–Weierstrass inequality as applied in FM-011 and the newly proved native same-profile rigidity. In contrast with FM-011's single-eigenvalue gap floor, it treats arbitrary integer charge products, including same-profile products across every actual nonoriginal Galois/dyadic boundary alternative, and gives a fully effective (although enormous) Cesàro cutoff for projective tests. No estimate at a prescribed Heisenberg clock is claimed.

Let \(N=41^n,n\ge1\) in the established native certificate scope, \(\tau=10^{-80}\), and \(U_N=e^{iN\tau A_N}M_N\). Denote its eigenvalues by \(\lambda_i\). For any combined alternative defined in native-same-profile-rigidity.md (cyclotomic substitution g fixing i and an actual half-character translation a), denote the physical alternate eigenvalues by \(\mu_i\). Let \(R\ge1\) be an arbitrary integer, and write \(u\) for any nonconstant integer charge profile with \(\|u\|_1\le R\).

Define the following uniform positive integers, for explicitness using crude upper bounds:
\[
\begin{gathered}
t=2N,\qquad d_*=4N(N!)^2,\qquad
Q=t!(8000^2d_*)^t,\qquad
K_*=N2^{28d_*N(N-1)},\\
F=N^{2R},\qquad J=(2N+1)RF,\qquad
C_*=(J+1)^t2^F,\\
D_*=2td_*JQ,\qquad H_*=(K_*^JC_*)^{d_*},\qquad
q_*=4000\,10^{80}Q,\qquad S_*=6d_*t(t!)D_*,\\
\mathcal B_{N,R}=
  3d_*S_*^{t}\log H_*+
  (2Nq_*S_*)^{18S_*^t}+
  d_*\big(J\log K_*+F\log2\big),\qquad
\delta_{N,R}=e^{-\mathcal B_{N,R}} .
\end{gathered}
\tag{1}
\]

**Theorem.** Uniformly for every such profile and its permutations \(v,w\),
\[
 |1-\lambda^v|\ge\delta_{N,R},\qquad
 |\mu^w-\lambda^v|\ge\delta_{N,R}
 \quad\text{for every nonoriginal combined alternative}.
\tag{2}
\]
The second statement applies to the actual alternative matrices with exactly the same complete per-deck laws in the dyadic case. It does not claim that their spectra or local statistics stay macroscopically separated as \(N\to\infty\).

In particular, for a unit-modulus phase ratio \(z=\lambda^v\), or \(z=\mu^w/\lambda^v\) in (2), and every integer start \(L_0\) and positive integer length \(B\),
\[
 \left|\frac1B\sum_{M=L_0}^{L_0+B-1}z^M\right|
 \le\min\left(1,\frac{2}{B\delta_{N,R}}\right).
\tag{3}
\]
The factor \(2\) is the numerator bound of the finite geometric series. This is a genuine finite-clock estimate, not the non-effective assertion of eventual Cesàro convergence.

## 1. Algebraic coefficient model and a common integral frequency basis

We use explicit raw model dictionary TRACE-826 §1 and arithmetic framework FM-011. The entries of every A or alternate A' lie in
\(E_0=\mathbb Q(\zeta_N,i,\sqrt N)\), an abelian field of degree at most \(4N\); its embeddings commute with conjugation. The raw quantization labels have root-of-unity entries, the Fourier coefficients of \(r(q)\) have denominators dividing 4, those of \(\sin(2\pi q)\) denominator 2, and the shifted cosine in p has coefficients \((-3\pm4i)/10\). The rational weights of these terms in TRACE-826 have denominators 10 or 100. Consequently \(4000 A,4000A'\) are entrywise algebraic integers, using the common denominator 4000 directly in the raw basis. Half-character multiplication by signs and cyclotomic substitution preserve this property. Every embedding gives a Hermitian kick with norm at most
\(1+4/10+4/100+4/100+1/10=79/50\) by the Fourier coefficient absolute-sum bound, since the finite Weyl matrices remain unitary and coefficients change only by phases or signs. Every embedded bare M or M' is again unitary from its finite Fourier formula, including a possible overall \(\sqrt N\) sign, and \(NM,NM'\) are entrywise integral.

Let E be the compositum over E0 of the splitting fields of the two kicks (in the first inequality we may use the literal alone). It has degree \(d_E\le4N(N!)^2=d_*\). Each eigvalue of \(4000A\) or \(4000A'\) is a totally real algebraic integer with all conjugates of absolute value \(<8000\). The real span over Q of these at most \(2N=t\) distinct values has a basis \(\beta_1,\ldots,\beta_r\) selected from them, \(1\le r\le t\). The trace pairing \(G_{jk}=\mathrm{Tr}_{E/\mathbb Q}(\beta_j\beta_k)\) is positive definite: every real conjugate of a nonzero basis combination is real and contributes a positive square. This matrix is integral. Put \(g=\det G\). Applying Cramer's rule with \(|G_{jk}|,|\mathrm{Tr}(\beta_j\beta)|\le 8000^2d_*\), for every eigenvalue \(\beta\) there are integers \(n_{j,\beta}\) satisfying
\[
  \beta=g^{-1}\sum_{j=1}^r n_{j,\beta}\beta_j,\qquad
  1\le g\le Q,\quad |n_{j,\beta}|\le Q .
\tag{4}
\]
Use \(\alpha_j=iN\tau\beta_j/(4000g)\). These are algebraic, Q-linearly independent, with every conjugate of absolute value at most \(2N\). The integer \(q=4000g10^{80}\le q_*\) makes every \(q\alpha_j=iN\beta_j\) integral. This is the actual q; we do not assert integrality for the upper bound q_*. With \(Z_j=e^{\alpha_j}\), each true frequency phase factor equals \(Z^{n_{\cdot,\beta}}\).

For every distinct kick eigenvalue a, let \(P_a\) be its algebraic spectral projector, with analogous \(P'_{a'}\). Allow repeated alternate eigenvalues: use the distinct spectral values in the polynomial layer
\[
 P_a=\prod_{b\ne a}\frac{4000A-4000 bI}{4000 a-4000 b}.
\]
Let \(\Delta_A\) be the product of squared differences of all distinct eigenvalues of \(4000A\), \(\Delta_{A'}\) similarly (empty product 1). The product \(\Delta_A\Delta_{A'}\) is nonzero integral and multiplies both projector families to entrywise integral matrices. The norm quotient \(\operatorname{Norm}_{E/\mathbb Q}(\Delta_A\Delta_{A'})/(\Delta_A\Delta_{A'})\) is integral as in FM-011. Every conjugate of a difference is \(<2^{14}\), with at most \(2N(N-1)\) difference factors in the combined product, counting the squares. Thus
\[
 K=N|\operatorname{Norm}_{E/\mathbb Q}(\Delta_A\Delta_{A'})|
 \le K_*,
\]
is an integer and makes all \(KP_aM,KP'_{a'}M'\) entrywise integral. In the one-matrix construction take no alternate factors and the same generous bounds.

Introduce at most \(t\) independent formal variables X (literal) and Y (alternate), one per distinct kick eigenvalue, and formal matrices
\[
 {\cal U}(X)=\sum_a X_aP_aM,\qquad
 {\cal V}(Y)=\sum_{a'}Y_{a'}P'_{a'}M'.
\tag{5}
\]
When their variables have modulus one, every embedding of their coefficient matrices gives unitary operators: embedded spectral projectors of the embedded Hermitian kicks remain orthogonal and form the identity, and embedded bare maps are unitary. This uniform unit circle fact bounds polynomial coefficients without controlling individual eigenvector heights.

## 2. A nonzero integer-symmetric polynomial certificate for an arbitrary profile

Let \({\cal O}(u)\) be the set of distinct permuted patterns, size \(D\). The support has at most R labels; assigning these labels injectively to coordinates gives \(D\le N^R\). Write \(a=\max(0,-\min_i u_i)\le R\), \(T=\sum_i u_i\), and \(p=T+Na\ge0\). For every branch vector \(\lambda\), the nonnegative monomial \(\lambda^{v+a\mathbf1}\) equals \((\det U)^a\lambda^v\).

For the native-only bound take the following symmetric polynomial of the secular roots of (5):
\[
 G_{\rm n}(X)=\prod_{v\in{\cal O}(u)}
       \big((\det{\cal U})^a-\lambda^{v+a\mathbf1}\big).
\tag{6}
\]
For the cross-native bound take the separately symmetric polynomial
\[
 G_{\rm c}(X,Y)=
 \prod_{v,w\in{\cal O}(u)}
 \big((\det{\cal U})^a\,\mu^{w+a\mathbf1}-
      (\det{\cal V})^a\,\lambda^{v+a\mathbf1}\big).
\tag{7}
\]
Both are polynomials with integer coefficients in the elementary symmetric polynomials of the indicated secular roots. Indeed the expressions are polynomials in the roots themselves with nonnegative exponents, invariant under separate coordinate permutations; the fundamental theorem of symmetric polynomials over \(\mathbb Z\) and its homogeneous grading gives an expression with weighted degree bounded by their total root degree. Each elementary symmetric polynomial of degree k is a sum of principal minors, of degree k in matrix entries. Therefore (6)-(7) are polynomials over E in the formal variables, of total degree at most J: (6) has D factors each of degree at most \(\max(Na,p)\le(N+1)R\), (7) has \(D^2\) factors each of degree \(Na+p\le(2N+1)R\). In each case the number of factors at most \(F\).

On the independent variable unit torus and under every coefficient embedding, each factor has modulus at most 2 by §1, even if the embedded secular roots are not individually tracked. Hence \(|\sigma G|\le2^F\) everywhere on that torus, and Fourier coefficient extraction bounds each absolute coefficient by \(2^F\). There are at most \((J+1)^t\) monomials, giving the coefficient \(\ell^1\) bound \(C_*\). The coefficients of \(K^J G\) are integral because both matrices have entry denominators dividing K and total degree at most J; a term of degree k contributes an integral term times \(K^{J-k}\). No exact homogeneity assumption is required for (6).

At actual substituted \(X,Y\), (6) is nonzero by TRACE-1005: if any nonconstant native product were 1 it would contradict that independence. Likewise (7) is nonzero for every nonoriginal combined alternative by native-same-profile-rigidity.md: any zero factor would be a same-profile ratio equal to the algebraic number 1. These exact nonvanishing statements, not numerical separation assumptions, are the only new qualitative inputs. The determinant factors in (6)-(7) have modulus one at the physical pin, because the matrices there are unitary.

## 3. Effective transcendence estimate and conversion

Substitute each X,Y variable by the integral frequency monomial \(Z^{n_{\cdot,\beta}}\) of (4), in \(K^J G\). The resulting Laurent polynomial L over the algebraic integers in E is nonzero by its actual physical nonvanishing above. Every Laurent exponent coordinate is bounded by \(JQ\) in absolute value; every embedding has coefficient \(\ell^1\) norm at most \(K_*^JC_*\), since collecting equal exponents can only reduce that norm. Take the algebraic coefficient norm \(\prod_{\sigma:E\hookrightarrow\mathbb C}\sigma(L)\), where the Z variables are held fixed, not conjugated. It is a nonzero Laurent polynomial with integer coefficients: its product in the Laurent domain is nonzero, coefficients are algebraic integers, and invariance under the normal closure's Galois group makes them rational. The norm contains the scalar \(K^{Jd_E}\).

Multiply by the monomial \(\prod_{j=1}^rZ_j^{d_*JQ}\) to clear negatives and call the result P. Every exponent coordinate now lies in \([0,2d_*JQ]\), giving \(\deg P\le D_*\); coefficient absolute value at most \(H_*\) by submultiplicativity of the coefficient norm. The clearing monomial has modulus one at the actual \(Z=e^\alpha\).

Apply Roy's [Theorem 1.1, arXiv:1607.00579v1, printed p.2](https://arxiv.org/pdf/1607.00579v1), already registered as EXT-ROY-2016 and used in FM-011. For Q-linearly independent algebraic \(\alpha_1,\ldots,\alpha_r\), degree \(d_\alpha\), conjugate bound c and actual integral denominator q, that theorem gives for a nonzero integer polynomial of total degree at most \(D_*\), coefficient bound \(H_*\):
\[
 |P(e^\alpha)|\ge
 H_*^{-3d_\alpha S^r}
 \exp[-(cqS)^{18S^r}],\qquad S=6d_\alpha r(r!)D_* .
\]
Our degree \(d_\alpha\) is at most \(d_E\le d_*\), and c=2N, q as in (4), r≤t, S≤S_*. Thus enlarge the numerical bound monotonically (without changing the integrality denominator) to obtain
\[
 |P(e^\alpha)|\ge
 \exp\big[-3d_*S_*^t\log H_*-(2Nq_*S_*)^{18S_*^t}\big].
\tag{8}
\]
On the other hand, the distinguished coefficient embedding is exactly \(K^JG\) at the pin, and each other factor at that evaluation has modulus at most \(K^J2^F\) by unit torus boundedness. Thus
\[
 |P(e^\alpha)|\le K^{Jd_E}2^{F(d_E-1)}\,|G(X_*,Y_*)| .
\]
In (6)-(7) each of the other actual factors is at most 2. Removing those factors loses at most \(2^{F-1}\), and the singled-out factor is precisely the modulus \(|1-\lambda^v|\) or \(|\mu^w-\lambda^v|\) (the accompanying determinants have unit modulus). Combining the last inequality with (8), and allowing \(2^{Fd_*}\) for the combined norm and factor costs, proves (1)-(2). This verifies explicit uniform bounds without estimating the individual high-degree coefficients or asserting generic numerical randomness.

## 4. Effective projective and trace Cesàro tests

For any finite polynomial \(f(\theta)=\sum_{u}\widehat f(u)e^{2\pi i u\cdot\theta}\) on the projective phase torus (so all charges have sum zero), supported on \(\|u\|_1\le R\), put \(\lambda_i=e^{2\pi i\theta_i}\). Every nonzero projective charge is nonconstant. Consequently (3) yields the full finite discrepancy
\[
 \left|B^{-1}\sum_{M=L_0}^{L_0+B-1} f(M\theta)
       -\widehat f(0)\right|
 \le 2(B\delta_{N,R})^{-1}\sum_{u\ne0}|\widehat f(u)|.
\tag{9}
\]
It is uniform in the clock start, including arbitrary \(N\)-dependent starts.

For the literal normalized trace variables
\(X_N(M;k)=N^{-1/2}\operatorname{Tr}U_N^{M+k}\),
expand any mixed product of h such variables and k conjugates, with arbitrary signed integer offsets. If \(R\ge h+k\) and \(h+k<N\), every nonzero assignment charge is nonconstant, since a nonzero constant vector has \(\ell^1\) norm at least N. Hence the exact infinite-clock moment consists precisely of assignments with zero net charge, and the finite-clock average differs from this exact moment by at most
\[
 \frac{2N^{(h+k)/2}}{B\delta_{N,R}},
\tag{10}
\]
since there are \(N^{h+k}\) assignments of unit coefficient before normalization. If h=k, the sum-zero argument gives this without \(h+k<N\). In particular all previously proved literal late-clock fixed-order Gaussian/offset correlations have an explicit sufficient finite averaging length: for each fixed R and \(\varepsilon>0\), \(B\ge 2N^{R/2}/(\varepsilon\delta_{N,R})\) makes the finite-to-infinite moment error at most \(\varepsilon\). Cross-alternative equal-profile phase products obey (3), a corresponding explicit uniform long-clock dephasing rate even for the alternatives with exact matching complete deck laws.

For each fixed R, (1) is bounded at the coarse scale \(\mathcal B_{N,R}\le \exp(\exp(C_RN^3\log N))\) for some absolute-in-N effective constant \(C_R\), because \(\log d_*=O(N\log N)\), \(\log Q=O(N^2\log N)\), \(\log S_*=O_R(N^2\log N)\), and \(t=2N\). The explicit (1), rather than this big-O shorthand, is the operative finite bound. The sufficient Cesàro length is consequently of triple-exponential scale at best under this estimate; this is many orders beyond \(N\) and provides no practical onset or BGS universality. It improves non-effective late averages only in the strict sense of effective computability, and extends FM-011's effective positivity from native distinct eigenvalues to arbitrary signed products and exact cross-boundary inverse rigidity. The source theorem cannot yield a useful microscopic lower gap without a radically sharper control of model-specific exponential polynomials.

**Verification boundary:** Based on native-same-profile-rigidity.md and TRACE-1005; prior FM-011 coefficient arithmetic and Roy inequality are reused. The new steps are the symmetric certificates (6)-(7), uniform degree/norm estimate, and explicit Cesàro conversion. The full analytic and number-theoretic proof is mathematical, not fully Lean-formalized. The finite degree/support and normalization gates can be independently replayed and formalized; they do not prove the external transcendence theorem.
