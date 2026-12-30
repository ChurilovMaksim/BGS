# The exact all-probe finite Schur projector and its finite-rank Sine₂ interior-ratio reference

**Scope.** The original microscopic positive full-law criterion uses a single pair $b>a>0$ and all fixed products of $Z_{N,a,b}(s)=|B_{N,a}(e^{-b/N}e(-X+s/N))|^2$. Here we calculate the complete finite CUE reference, including its **exact finite length projection** for any number of probes, in a matrix of dimension the number of sources, not $N$. This also specifies the corresponding projected universal matched kernel from the literal W6 germ. The actual error in passing primitive-matched coefficients through the finite projector and the actual unmatched physical coefficients are not identified with Haar. No physical law is inferred from this reference computation.

Let $s_1,\ldots,s_l$ be a fixed list of shifts, repeating a shift to represent a positive integer moment. Put
\[
 A_i=e^{-(b+a)/N}e(s_i/N),\quad C_i=e^{-(b-a)/N}e(s_i/N),\quad
 H(u)=\prod_{i=1}^l\frac{1-C_i u}{1-A_i u},\qquad E(v)=\frac1{H(-v)} .           \tag{1}
\]
All arguments are strictly interior for each actual $N$. Define the semi-infinite hook matrix
\[
 K_{pq}=[u^p v^q]\frac{H(u)E(v)-1}{u+v},\qquad p,q\in\mathbb N_0,               \tag{2}
\]
where the quotient is its analytic/formal germ, and $K_N$ is its first $N$ columns (all rows retained). Here $K_N$ is a source-space algebra matrix, **not** the microscopic DPP kernel or the native unitary. Let $\mathcal H_N$ denote the Haar-$U(N)$ value of $\mathbb E_X\prod_{i=1}^l Z_{N,a,b}(s_i)$. Then
\[
 \boxed{\quad \mathcal H_N=e^{-2al}\det(I_N+K_N^*K_N),\qquad \operatorname{rank}K\le l. \quad}            \tag{3}
\]
Thus a bounded finite-rank compression captures **every** finite length constraint, for arbitrary shifts and multiplicities, with no central odd/even seam choice. The analogous *unprojected* universal Cauchy/matched rational product is $e^{-2al}\det(I+K^*K)$ (finite-rank Fredholm determinant). The only difference between the universal unprojected and the reference finite ratio is the exact leg-index restriction $q<N$ of (2). This is a structural description of the reference Schur projector, not yet a theorem that the exact native W6 matched term can be projected with $o(1)$ error.

**Explicit Sine₂ limit.** First suppose the $s_i$ are pairwise distinct. Set
\[
 \alpha_i=b+a-2\pi i s_i,\qquad \gamma_j=b-a-2\pi i s_j,
\]
\[
 h_i=\frac{\prod_j(\gamma_j-\alpha_i)}{\prod_{i'\ne i}(\alpha_{i'}-\alpha_i)},\qquad
 e_j=\frac{\prod_i(\alpha_i-\gamma_j)}{\prod_{j'\ne j}(\gamma_{j'}-\gamma_j)},\qquad
 L_{ij}=\frac{h_i e_j}{\alpha_i-\gamma_j},                                    \tag{4}
\]
\[
 G^A_{ij}=\frac1{\bar\alpha_i+\alpha_j},\qquad
 G^C_{ij}=\frac{1-e^{-(\gamma_i+\bar\gamma_j)}}{\gamma_i+\bar\gamma_j}.       \tag{5}
\]
The sum in the denominator of $G^C$ has positive real part, as does each $\bar\alpha_i+\alpha_j$; the separated real parts of the two source sets also guarantee $\alpha_i-\gamma_j\ne0$. Then
\[
 \boxed{\quad \mathbb E_{\mathrm{Sine}_2}\prod_{i=1}^l Z_{\mathrm{Sine}_2,a,b}(s_i)
                       =e^{-2al}\det(I_l+L^*G^A L G^C). \quad}             \tag{6}
\]
For coincident shifts this formula extends by a unique continuous limit from distinct shifts. It is the exact reference with arbitrary positive integer multiplicities, not a hierarchy requiring separated shifts. The finite formula (3) already works at exact coincidences. For $l=1$, (4) gives $L=-(2a)$ up to the irrelevant determinant sign convention and (6) reduces to
\[
          e^{-2a}+\frac{a^2(e^{-2a}-e^{-2b})}{b^2-a^2},                       \tag{7}
\]
which agrees with the Laplace transform $\int e^{-2by}\mu_{\mathrm{Sine}_2,a}(dy)$ of the explicit ordinary Blaschke Fourier density. Formula (6) extends that calculation to the complete countable positive family of the fixed-pair criterion. No claim is made that the native ratios converge to (6), and no extension of a close-offset analytic germ bound through the exact finite projector is presumed.

## 1. Finite Schur projection in Frobenius coordinates

Use the classical symmetric function specialization determined by power sums $p_m=\sum_i(A_i^m-C_i^m)$; write it as the virtual alphabet $A-C$. The identity
\[
 \prod_i\frac{\det(I-C_i zU)}{\det(I-A_i zU)}=
       \sum_{\lambda:\ell(\lambda)\le N}z^{|\lambda|}s_\lambda(U)s_\lambda(A-C)    \tag{8}
\]
follows from the ordinary formal Cauchy identity, after substituting the virtual power sums. Each homogeneous coefficient is an identity of polynomials in the finitely many relevant powers, which proves this without requiring a positive alphabet. The source generating functions for complete and elementary symmetric functions are precisely $H,E$ in (1). Supersymmetric notation is not necessary. Hook Schur polynomials $s_{(p|q)}$ in Frobenius notation are the coefficients in (2): for each hook $(p+1,1^q)$, Jacobi–Trudi telescoping gives $h_{p+1}e_q-h_{p+2}e_{q-1}+\cdots+(-1)^q h_{p+q+1}$. Multiplying its double generating series by $u+v$ gives $H(u)E(v)-1$ exactly, including the $p=0$ and $q=0$ boundaries. In particular at $l=1$, (2) is $(A-C)/[(1-Au)(1+Cv)]$, with rank one.

For arbitrary $l$, the numerator after clearing the two denominators in (2) is
\[
 \prod_i(1-C_i u)(1+A_i v)-\prod_i(1-A_i u)(1+C_i v),
\]
which vanishes identically at $v=-u$. Thus it is divisible as a polynomial by $u+v$. The quotient has degree at most $l-1$ in each variable (division by a monic degree-one linear term lowers the degree in that variable). Consequently (2) factors through at most $l$ dimensions, as a finite linear combination of $u^p$-functions of a fixed denominator polynomial times $v^q$-functions of another. Its coefficient matrix $K$ has rank at most $l$. Also $H,E$ have their poles outside a disk larger than one (since all $A_i,C_i$ are interior), and the apparent pole at $u+v=0$ is removable. The latter polynomial form gives absolute geometric coefficient bounds in both coordinates, so the infinite matrix is Hilbert–Schmidt. This covers exact repetitions and arbitrary source multiplicities.

For any partition $\lambda$, its Frobenius coordinates are the strictly decreasing nonnegative arm and leg lengths $(p_1>\cdots>p_d\ge0\mid q_1>\cdots>q_d\ge0)$ with $d$ diagonal boxes. The Giambelli determinant formula gives
\[
                   s_\lambda(A-C)=\det[K_{p_i q_j}]_{i,j=1}^d .             \tag{9}
\]
This is the classical hook Giambelli identity; it remains a polynomial identity under power specialization. Frobenius coordinates parametrize partitions bijectively and $\ell(\lambda)=q_1+1$ for nonempty partitions. Thus $s_\lambda(A-C)=0$ if $d>l$ by rank, and the length cutoff $\ell(\lambda)\le N$ simply selects $q_i<N$ (not $p_i<N$, not $|\lambda|\le N$, and not a cutoff on the ordinary total clock). The exact finite CUE length projection is therefore
\[
 \sum_{\lambda:\ell(\lambda)\le N}|s_\lambda(A-C)|^2
  =\sum_{d=0}^{l}\sum_{p_1>\cdots>p_d\ge0}\sum_{N>q_1>\cdots>q_d\ge0}
                |\det K_{p_i q_j}|^2
  =\det(I_N+K_N^*K_N).                                                     \tag{10}
\]
The last equality expands principal minors and then uses ordinary Cauchy–Binet with a finite row cutoff, followed by its limit since $K$ is Hilbert–Schmidt and the summands nonnegative. The $d=0$ empty partition contributes one. Removing the leg cutoff similarly gives the full finite-rank Fredholm determinant. For completeness ordinary Cauchy sums the latter as
\[
 \det(I+K^*K)=\exp\Big(\sum_{m\ge1}|\sum_i(A_i^m-C_i^m)|^2/m\Big),         \tag{11}
\]
the same rational product appearing in the exact simultaneous W6 matched formula of the companion `native_positive_ratio_matched_log_normal_incompatibility_and_forced_compensation.md`. Equations (10)–(11) establish an **exact reference projection** of this universal rational partition kernel; they do not justify substituting that kernel for projected *physical* coefficients.

To pass from (8) to the Haar expectation use common center origin and Haar irreducible character orthogonality. Both sides of (8) are analytic in $z$ on a disk larger than one; at every total degree its sum is finite. Integrate first in $z=e(-X)$ to extract squared coefficient norms (Parseval) and then Haar by nonnegative monotone summation. The same-degree cross-character terms vanish by orthogonality, giving the left side of (10). The factor $e^{-2al}$ is exactly the product of the fixed scalar Blaschke norms. This proves (3), with no interchange of an uncontrolled near-unit primitive product. Primary references: Bump–Gamburd CMP 265 (2006), DOI [10.1007/s00220-006-1503-1](https://doi.org/10.1007/s00220-006-1503-1), [arXiv:math-ph/0502043v1](https://arxiv.org/pdf/math-ph/0502043v1), §2.1 Cauchy (8), p.4; §2.2 Prop. 2 (17), p.6. For the hook Giambelli identity see the classical Giambelli formula for Schur polynomials, as used in the project's maintained hook-character reductions. These are antecedent symmetric-function identities; the new application is the exact leg-limited source determinant (3) and explicit microscopic reference (6).

## 2. Finite source factorization and the microscopic matrix limit

For distinct $s_i$ (fixed modulo the real line, so the finite points $e(s_i/N)$ are eventually distinct) all the $A_i$ are distinct and all the $C_j$ distinct. The separated real radial parameters also give $A_i\ne C_j$ for every $i,j$. Define exact residues
\[
 h_i^{(N)}=\frac{\prod_j(1-C_j/A_i)}{\prod_{i'\ne i}(1-A_{i'}/A_i)},\qquad
 e_j^{(N)}=\frac{\prod_i(1-A_i/C_j)}{\prod_{j'\ne j}(1-C_{j'}/C_j)},\qquad
 L_{ij}^{(N)}=\frac{h_i^{(N)}e_j^{(N)}}{A_i^{-1}-C_j^{-1}}.                  \tag{12}
\]
By the numerator degree bound in §1, the quotient (2) admits pure partial fractions in both variables, no polynomial part:
\[
 \frac{H(u)E(v)-1}{u+v}=
             \sum_{i,j}\frac{L_{ij}^{(N)}}{(1-A_i u)(1+C_jv)}.
\]
The double pole coefficient is obtained by multiplying by the two linear factors and evaluating at $u=A_i^{-1},v=-C_j^{-1}$; the term $-1$ in the numerator vanishes after multiplication, and $u+v=A_i^{-1}-C_j^{-1}\ne0$. This gives exactly (12), including its sign. It follows that
\[
 K_{pq}=\sum_{ij}L_{ij}^{(N)} A_i^p (-C_j)^q .                                \tag{13}
\]
Put $X_{pi}=A_i^p$ for all $p\ge0$ and $Y_{jq}=(-C_j)^q$ for $0\le q<N$, so $K_N=XL^{(N)}Y$. Sylvester determinant identity then reduces (3) further to
\[
 \det(I_N+K_N^*K_N)=\det\big(I_l+(L^{(N)})^*(X^*X)L^{(N)}(YY^*)\big),         \tag{14}
\]
with genuine positive Cauchy Gram factors
\[
 (X^*X)_{ij}=\frac1{1-\overline A_i A_j},\qquad (YY^*)_{ij}=\frac{1-(C_i\bar C_j)^N}{1-C_i\bar C_j}.
\]
In the physical scaling $A_i=e^{-\alpha_i/N}$, $C_j=e^{-\gamma_j/N}$, all ratios have first-order expansions at 1. Specifically $N(1-C_j/A_i)\to\gamma_j-\alpha_i$ and $N(1-A_{i'}/A_i)\to\alpha_{i'}-\alpha_i$, so $N h_i^{(N)}\to h_i$. The analogous $N e_j^{(N)}\to e_j$, and $N(A_i^{-1}-C_j^{-1})\to\alpha_i-\gamma_j$. Hence $N L^{(N)}\to L$ exactly as (4). Dividing both Gram factors by $N$ gives the limits (5) with their listed index conventions; in particular the second is $(YY^*)_{ij}$, not the transposed column Gram. Taking the finite determinant limit in (14) proves the numerical expression on the right of (6). In the case $l=1$, $h_1=\gamma_1-\alpha_1=-2a$, $e_1=\alpha_1-\gamma_1=2a$, so $L=-2a$, $G^A=1/[2(b+a)]$, $G^C=(1-e^{-2(b-a)})/[2(b-a)]$. Substitution gives (7).

To identify this as the Sine₂ reference, use the standard weak convergence of Haar CUE microscopic point processes to Sine₂ from the scaled finite projection kernel. The fixed-radius positive ratio periodization and expected-tail proof pass to that process exactly, now with Haar as an additional reference average (not for the native spectrum). The bounded product in (1) of the positive full-law criterion thus converges to the desired expectation. This proves the reference identity (6), not a direct use of an infinite determinant approximation at microscopic radius. At exact coincident shifts, no residues in (12) are needed to define (3). For (6) observe that the ratio field of the positive criterion is $e^{-Q(s)}$ with $q_{a,b}$ a positive $W^{1,1}$ kernel. For any stationary common-origin spectrum of intensity one, $\mathbb E|Q(s+h)-Q(s)|\le\|q(\cdot+h)-q\|_1\le |h|\|q'\|_1$. Since all the ratios lie in $[0,1]$, changing all shifts costs at most $\|q'\|_1\sum_i|h_i|$ in expected product, uniformly in $N$ and also for Sine₂. The distinct-shift values therefore extend continuously to every repeated list, and their limit equals the reference expectation at the repeated shifts. This is a rigorous confluent interpretation of (6), not substitution into a singular Vandermonde quotient.

## 3. Exact projected physical germ and what estimate is still missing

One can realize the actual finite constraint directly in the primitive-marked algebra. For each total positive degree $h$, let $P_{N,h}$ be the orthogonal projector of the formal symmetric-function degree Hilbert space onto its Schur basis diagrams of length at most $N$. This is an ordinary finite-dimensional projector, not a clock truncation. For the virtual alphabet $A-C$, write the source vector $v_h=(s_\lambda(A-C))_{|\lambda|=h}$. Let $p_m^{\rm prim}(\boldsymbol\xi)=\sum_{d\mid m}\sum_{\gamma:d}d\operatorname{Tr}T_{\gamma,N}^{m/d}\xi_\gamma^{m/d}$ be the exact marked W6 trace at fixed degree. Then the germ coefficient of the physical ratio (8) can equally be formed by the **finite** projected marked polynomial
\[
           \widetilde f_h(\boldsymbol\xi)=\sum_{|\lambda|=h,\ \ell(\lambda)\le N}
                    s_\lambda(A-C)\,s_\lambda(p^{\rm prim}(\boldsymbol\xi)),  \tag{15}
\]
followed by setting every marker to one. The identity with the actual coefficient is exact because $p_m^{\rm prim}(\boldsymbol1)=p_m(U_N)$ and $s_\lambda(U_N)=0$ for length $>N$. At the physical point it is therefore the exact self-inversive finite-dimensional constraint with a source Schur representation, independent of how a triangular numerator reflection is represented. Each marker exponent vector still has total native degree $h$, since the symmetric function is homogeneous and marker weight is its primitive length. The projected analogue of the matched sum would average the squared modulus of (15) over independent formal primitive markers (or sum the equal marker Fourier coefficients at that finite degree). The exact full native ratio remains the value with all markers fixed to one. No statistical independence of these phases is claimed or introduced for the physical map.

At each degree, replacing the marker Gram on all Schur polynomials by the identity would give exactly $\|P_{N,h}v_h\|_2^2$, hence (3) on summation. But the existing exact unprojected W6 matched estimate at close microscopic offsets controls a single unprojected source direction, not the projected marked vector (15). A finite Schur length projector mixes the power-sum source coordinates (and can create small-clock components even if an unprojected ratio suppresses them). The full matched estimate does not give a contraction bound on the error operator in this Hilbert space, and one cannot pass it through $P_{N,h}$ by Cauchy on offset regions only. In particular equality of the exact **physical** germ at markers one does not give equality of marked coefficients after changing the projection. Therefore (3)–(6) identify the exact target for a valid *projected* matched estimate, but prove neither that estimate nor smallness of the remaining aggregate distinct-primitive interference. A genuinely new uniform Gram bound or reference-direction comparison is needed across these projected source vectors, with control of the sum over total degrees; the exact finite-length CUE calibration is no longer the missing algebra. This is the precise boundary of the present result.

**Verification scope.** Finite controls check signed hook generating coefficients, exact Frobenius length cutoff, Cauchy–Binet finite-rank Gram evaluation, microscopic residue signs and one-probe calibration, including repeated-shift finite matrices. Lean covers bounded algebraic determinant/rank and geometric residue relations only. The analytic reference limit and positivity/continuity arguments are proofs above, not numerical evidence for the actual native weak law.
