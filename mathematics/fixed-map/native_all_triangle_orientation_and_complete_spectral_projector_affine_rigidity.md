# Nonvanishing of every native metaplectic triangle orientation, and complete affine rigidity of the full physical spectral projectors

**Actual finite theorem, $N=41^n$.** In the true algebraic eigenbasis of the original kick $A_N$, let $B=R^*M_NR$, with every entry and every square minor nonzero by FM-008. Then every triple of distinct indices satisfies

$$B_{ij}B_{jk}B_{ki}\ne B_{ik}B_{kj}B_{ji}. \tag{1}$$

Thus the native metaplectic in the kick basis has no balanced oriented triangle (not just no global symmetrizer). At the literal $U=e^{itA}M$, every nonzero real algebraic t, the entire space of algebraic matrix observables $C$ whose expectations $\operatorname{Tr}(CP_j)$ in the simple eigenprojectors of U are constant across all labels is exactly

$$\mathcal K=\{cI+M^{-1}HM-H: c\in\overline{\mathbb Q},\ H\text{ algebraic and }[H,A]=0\}. \tag{2}$$

In particular $\dim_{\overline{\mathbb Q}}\mathcal K=N$, and the traceless kernel of all spectral expectations has dimension N−1. By full symmetric secular Galois TRACE1743, an algebraic array of arbitrary full-matrix observables $C_j$ satisfies $\sum_j\operatorname{Tr}(C_jP_j)\in\overline{\mathbb Q}$ if and only if $C_i-C_j\in\mathcal K$ for every i,j. Thus the exact dimension of the algebraic linear span of the **entire physical spectral projector table** together with 1 is $1+N(N-1)^2$. Pure-factor TRACE2050 extends this characterization and dimension additively over every finite set of literal tower levels. This is exact linear rigidity, not algebraic independence or statistical universality. The native microscopic positive pencil traces remain uncomputed.

## 1. The actual Jacobi gauge and a symmetric normalized corner kernel

Use exactly FM-008 §1 over $v_5$ normalized by $v_5(5)=1$, at $1+2i$, on $B_0=1000A$. The true single Jacobi path runs through physical positions $x_j=h+j\pmod N$ with $h=2^{-1}$ and $0\le j<N$. Its upper couplings $b_j=(-3-4i)r((j+1)/N)$ are valuation units because N is prime to 5 and 7; its lower couplings are the conjugates. Put $D_0=1$, $D_{j+1}=D_j/(\sigma b_j)$, where $v(\sigma)=-3/4$, and $c=\sigma^{-1}$. The normalized operator $B'=\sigma D^{-1}B_0D$ has upper entries 1, diagonal $d_j$ of valuation at least 1/4, lower entries valuation 1/2, and all eigenvalues $\beta_i$ integral (reducing to 0). Its right polynomial eigenvector has near-prefix entries $\mu_s(y)$ monic degree s, and its left polynomial eigenvector near-suffix entries $\lambda_r(x)$ monic degree r (both start at 1). The monic recurrence of the tridiagonal matrix gives

$$\lambda_r(x)=x^r-L_r x^{r-1}+\text{degree}\le r-2,\quad L_r=\sum_{j=0}^{r-1}d_{N-1-j},$$
$$\mu_s(y)=y^s-R_s y^{s-1}+\text{degree}\le s-2,\quad R_s=\sum_{j=0}^{s-1}d_j .$$

Every coefficient is integral. Write $\xi=e_N(8^{-1})$, $q=\xi^{-2}$ a unit with $q-1$ a unit. The exact metaplectic kernel $N^{-1/2}\xi^{-(3x^2-2xy+3y^2)}$ in this path gives normalized corner ratio in reversed row r and forward column s

$$\frac{(D^{-1}MD)_{N-1-r,s}}{(D^{-1}MD)_{N-1,0}}=c^{r+s}a_ra_s q^{rs},\quad a_r=\xi^{-4r-3r^2}\prod_{u=1}^r b_{u-1}^{-1},\quad a_0=1. \tag{3}$$

Indeed the endpoint positions are $h-1$ and h, and their row/column phase ratios are equal, both with exponent $-4r-3r^2$; the cross term is $-2rs$. The reversed coupling factors equal the forward ones since $r((N-u)/N)=r(u/N)$. Every $a_r$ is a valuation unit. This uses precisely the *actual* Fourier quadratic kernel and symmetry of the off-diagonal envelope, not a generic nonzero minor argument.

Define the bivariate polynomial

$$F(x,y)=\sum_{0\le r,s<N}c^{r+s}a_ra_s q^{rs}\lambda_r(x)\mu_s(y).$$

The matrix $B_{ij}$ differs from $F(\beta_i,\beta_j)$ only by nonzero left/right eigenvector normalizing factors and the common nonzero corner normalization. The two products in (1) use exactly the same normalizing factors. It is therefore sufficient to prove $T(x,y,z)=F(x,y)F(y,z)F(z,x)-F(y,x)F(z,y)F(x,z)$ nonzero at every triple of distinct eigenvalues.

## 2. First asymmetrical orientation coefficient at valuation 13/4

Temporarily treat c as a formal marker, retaining the actual algebraic integral coefficients $a_r,\lambda_r,\mu_s$ (which depend on the fixed σ but are held fixed in this polynomial marking). The cubic triangle difference T is alternating in x,y,z and each coefficient of c is alternating. Divide by $\Delta=(x-y)(y-z)(z-x)$, an exact integral-coefficient polynomial division: over the valuation ring each successive factor is monic up to a unit, and vanishing when its two arguments agree ensures divisibility; after previous factors are removed, the next still divides by the integral-domain property. The coefficient of $c^d$ in T has total degree ≤d. Its highest homogeneous degree is identically zero because the monic parts $\lambda_r=x^r,\mu_s=y^s$ give a symmetric bivariate kernel. Hence degrees $d≤3$ vanish identically, since an alternating polynomial of total degree <3 vanishes. At d=4 only the degree-three portion may survive, necessarily a scalar multiple of Δ. It uses precisely one subleading monic coefficient $L_r$ or $R_s$; all terms using lower recurrence coefficients have degree ≤2 and vanish. Write $A_r=L_r-R_r$. The common part with $L_r=R_r$ gives a symmetric kernel at this order, so only these differences are relevant.

Direct finite expansion of the three F factors at d=4 gives the coefficient of $x^2y$ (hence up to the fixed sign the coefficient of Δ):

$$J=(q-1)\left[-A_1a_1^4q-A_1a_1^2a_2q+A_2a_1^2a_2 + A_2a_2^2(q^3+q^2+q+1)-A_3a_1a_3(q^2+q+1)\right]. \tag{4}$$

For checkability this is the finite expansion of $\lambda_r\mu_s$ with the degree-(r+s−1) asymmetric piece $-A_r x^{r-1}y^s$, multiplying with two symmetric kernels and subtracting the reverse orientation. Terms with r=4 or s=4 contribute pure powers at this degree and cancel in the cyclic sum. The exact symbolic and residue verification below computes the full coefficient independently.

The true real diagonal of $1000A$ at x is $1000\cos(14\pi x)+100r(x)+10r(x)\sin(2\pi x)-100$. The two endpoints of the symmetric path are negatives of each other mod 1, so $A_r=-20\sigma\sum_{j=0}^{r-1}r(x_j/N)\sin(2\pi x_j/N)$ (where $x_j$ here is the integer path coordinate). This has valuation ≥1/4. Divide A by $5\sigma$, reducing at the Gaussian prime (i reduces to 2). With indeterminate u representing reduction of ξ, set

$$r_5(z)=(z^7-1)^2(z+1)^2/z^8,\qquad
\bar a_r=u^{-4r-3r^2}\prod_{l=1}^r[4r_5(u^{8l})]^{-1},$$
$$\overline{A_r/(5\sigma)}=4\sum_{j=0}^{r-1}r_5(u^{4+8j})(u^{4+8j}-u^{-4-8j}),\qquad \bar q=u^{-2}. \tag{5}$$

Here the real trigonometric expression for r is the exact Laurent polynomial of FM-008; reduction of −1/4 is 1 and reduction of $(2i)^{-1}$ is 4. In (5) $8h\equiv4\pmod N$, so no approximate phase is inserted. Denominators in (5) are nonzero at primitive 41-primary u because the powers involved have orders prime to 5 and 7 and are not ±1.

Substituting (5) in (4) and reducing the rational function over $\mathbb F_5(u)$ gives a nonzero reduced numerator of degree 676 (denominator degree 922; numerator has 200 nonzero coefficients). Exact finite polynomial arithmetic verifies its gcd with $1+u+\cdots+u^{40}$ is 1. For n≥2 every primitive $41^n$ root has degree $20\cdot41^{n-1}\ge820$ over $\mathbb F_5$ (order of 5 mod41 is 20 and $5^{20}\not\equiv1$ mod $41^2$, as in TRACE1005). No such root can annihilate the nonzero numerator of degree 676. Thus $J/(5\sigma)$ is a valuation unit at every actual level. It follows $v(c^4J)=4(3/4)+1/4=13/4$. The $c^{d}$ terms with d≥5 in the *divided* polynomial $T/\Delta$ have integral coefficients times $c^d$, hence valuation ≥15/4 when evaluated at the integral $\beta_i,\beta_j,\beta_k$. The leading term is a nonzero constant of strictly smaller valuation, so cannot cancel. For distinct eigenvalues Δ is nonzero. This proves (1) at the actual native algebraic matrix in every eigenbasis (diagonal normalizations or relabelings do not affect orientation inequality). No real-axis numerical triangle separation is asserted.

## 3. Complete invisible algebraic observable classification via the first three occupation degrees

Subtract the scalar trace average of an algebraic C, so its spectral expectations are assumed zero. Then $\operatorname{Tr}(CU^m)=0$ for every m. In particular for m=1,2,3 each left side, originally at fixed nonzero algebraic t, is a finite exponential polynomial which vanishes identically by Lindemann–Weierstrass. In the kick basis write $U(X)=D(X)B$, $B=R^*MR$, and denote the conjugated C by $C'$. The first derivatives of the first three characteristic coefficients of $D(X)B e^{sC'}$ at s=0 are zero as exponential polynomials: for each m≤3 the derivative of the mth power trace is $m\operatorname{Tr}(C'U(X)^m)$, and Newton's identities express the corresponding coefficients using exactly these traces. The genuine two- and three-occupation Sidon theorem TRACE1354 (including repeats) and simple generator energies imply all distinct subset weights in orders 1,2,3 are distinct. Thus in each of these orders, coefficientwise, the derivative of every principal minor of $B e^{sC'}$ is zero. No assertion about fourth or growing occupation uniqueness is necessary.

Let $\dot B=BC'$. Order-one minors give $\dot B_{ii}=0$. Since every off-diagonal entry is nonzero, put $t_{ij}=\dot B_{ij}/B_{ij}$. Order-two minors give $t_{ji}=-t_{ij}$. In an order-three minor, constant diagonal terms and two-cycle products have derivative zero. The remaining two oriented three-cycle terms have derivative sum

$$(B_{ij}B_{jk}B_{ki}-B_{ik}B_{kj}B_{ji})(t_{ij}+t_{jk}+t_{ki}).$$

By (1) every triangle curl vanishes. Fixing one reference index gives $t_{ij}=h_i-h_j$ for algebraic $h_i$, so $\dot B=[H',B]$ with $H'=\operatorname{diag}(h_i)$. Thus $C'=B^{-1}H'B-H'$. Returning to the original basis yields (2) with the scalar restored. Conversely if [H,A]=0 then $M^{-1}HM=U^{-1}HU$, whose spectral diagonal equals that of H, so the coboundary is completely invisible to all $P_j$. The kernel of the map $H'\mapsto [H',B]$ on diagonals consists exactly of scalar diagonals since every entry of B is nonzero. This proves the claimed dimensions. Note that full-matrix expectation injectivity modulo scalar alone would have been false: the N−1 genuine coboundaries must be kept.

## 4. Full affine table and independent levels

At each level, projectors $P_j$ belong to the actual secular splitting field by the interpolation formula; Galois column permutations are the full $S_N$ by TRACE1743. If an algebraic coefficient array $C_j$ gives an algebraic sum of expectations, apply a transposition of labels i,j and subtract: $\operatorname{Tr}[(C_i-C_j)(P_i-P_j)]=0$. Apply arbitrary further Galois permutations, fixing the algebraic coefficient matrices, to conclude every spectral expectation of $C_i-C_j$ equals every other. The classification (2) is exactly this condition. Conversely if all differences lie in $\mathcal K$, write $C_j=C_1+c_jI+M^{-1}H_jM-H_j$; the sum of expectation values equals $\operatorname{Tr}C_1+\sum c_j$, algebraic, using $\sum P_j=I$. The coefficient space has dimension $N^3$ over $\overline{\mathbb Q}$ and the subspace with algebraic total dimension $N^2+(N-1)N=2N^2-N$ (arbitrary reference matrix and N-dimensional independent differences). Therefore the image modulo algebraic constants has dimension $N(N-1)^2$, yielding the stated linear-span dimension together with 1. For any finite distinct literal tower levels, pure-factor TRACE2050 permits each transposition and all further permutations to fix the other tower levels, so the same classification applies separately to every coefficient array, and dimensions add modulo the same constant field.

This completes an exact classification of the algebraic affine full spectral-projector constraints. The 5-adic triangle separation is the nontrivial new actual input. None of these exact nonrelations controls how close quantities may become, the microscopic positive pencil response, or full BGS/Sine₂ convergence. 
