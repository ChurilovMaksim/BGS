# Exact additive quantum-level coproduct with all center and relative degrees of freedom

**Scope.** This is a global exact finite-dimensional identity for the original fixed-strength physical U_N at odd source dimensions, with no phase average and no approximation at long clocks. It retains all relative sectors, unlike the diagonal theta product. The center is at the sum of source levels, and the relative spaces have explicit integer levels (even in the all-odd case). Even levels are **auxiliary ordinary comb quantizations**, not claimed original physical even matrices. The resulting operator has an explicit correlated kick; discarding the relative factor or replacing it by a scalar is not justified. A trace identity holds at every clock, including Heisenberg clocks. It does not evaluate the resulting interacting trace or prove J2.

## 1. Weighted integral center/relative coordinates

Take r>=2 and any positive odd source levels n_1,...,n_r. Set K=sum_i n_i and let F=diag(n_1,...,n_r). There is an explicit integral invertible r by r matrix A whose first column is the vector of ones and
\[
 A^T F A=\operatorname{diag}(d_0,\ldots,d_{r-1})=D,qquad d_0=K.
\tag{1}
\]
For k=1,...,r−1 write S_k=sum_{i<=k} n_i, g_k=gcd(S_k,n_{k+1}). Column k (zero-indexed, after the center column) has entries n_{k+1}/g_k in positions i<=k, −S_k/g_k in position k+1, and 0 later. Each is F-orthogonal to the center by construction. For j<k, column j is supported in the first k positions, on which column k is constant, and has F-weighted sum zero. Thus their mutual F-orthogonality is exact. Their weighted squared lengths are
\[
 d_k=S_k n_{k+1} S_{k+1}/g_k^2 .
\tag{2}
\]
In particular d_k is a positive integer and even when all n_i are odd, since sum_i n_i A_{ik}² is congruent to sum_i n_i A_{ik}=0 modulo 2. Let Delta=|det A|. Equation (1) gives Delta²=prod_a d_a/prod_i n_i.

For equal source levels n_i=N, the matrix has center column ones and column k equal to (1,...,1,−k,0,...,0), with d_0=rN, d_k=k(k+1)N, Delta=r!. Thus for r=3 the columns are (1,1,1),(1,−1,0),(1,1,−2) and the target levels are (3N,2N,6N); for r=2 the levels are (2N,2N). These are explicit integer isogenies on the copy-coordinate tori, not changes of the physical map's phase-space coordinates within any single source.

The prequantum geometry also matches exactly. Apply x=A y in the copy index both to all q and to all p coordinates. The weighted symplectic forms transform by (1). The source product line multiplier for a deck vector of target copies m=(m_q,m_p) is
\[
 \prod_i (-1)^{n_i(Am_q)_i(Am_p)_i}
 e^{-i\pi n_i\sigma((Am)_i,(Ay)_i)}
 =\prod_a(-1)^{d_a m_{q,a}m_{p,a}}e^{-i\pi d_a\sigma(m_a,y_a)} .
\]
Thus parity/zero boundary characteristic is exact, including the even auxiliary relative levels. Restricting to the center diagonal y_rel=0 adds the line degrees, but the full transformation retains the relative directions and their line bundles.

## 2. Exact finite isometry and joint Weyl covariance

For any positive integer n, on the ordinary periodic comb Hilbert space H_n=C^n define the ordinary half-phase Weyl
\[
 (W_n(k,l)f)_j=e^{2\pi i k(j+l/2)/n}f_{j+l\bmod n},\qquad k,l\in\mathbb Z .
\tag{3}
\]
Here l/2 is the real half-integer, not the modular inverse of two. It is well-defined at even levels; at odd levels the plane ordinary symbol with its required half-period shift is exactly the original raw-matrix generator.

Let X=prod_i ((1/n_i)Z/Z) be the source position grid, Y=prod_a ((1/d_a)Z/Z) the target grid. Call y in Y valid if Ay mod Z^r lies in X. For every x in X, its torus preimages under A all lie in Y, because
\[
 A^{-1}=D^{-1}A^T F
\]
and F(x+integer vector) is integral. Each x has exactly Delta preimages on the torus (index of A Z^r in Z^r). Define
\[
 (J f)(y)=\begin{cases}\Delta^{-1/2} f(A y),&y\ \text{valid},\\
 0,&\text{otherwise}.
 \end{cases}
\tag{4}
\]
With counting norms J is an exact isometry from tensor_i H_{n_i} to tensor_a H_{d_a}. Its range is precisely the vectors supported on valid positions and constant on the Delta torus preimages of each source position. The target dimension is Delta² times the source dimension; the range projection P=J J* is orthogonal. Its matrix in the position basis is 1/Delta on valid pairs with equal A y and zero otherwise.

For d=(k,l), source i Weyl acts with shift l/n_i in x_i and phase e(k(x_i+l/(2n_i))), e(t)=exp(2pi i t). Then
\[
 \boxed{\ 
 J W_{n_i}^{(i)}(d)=
 \left(\bigotimes_{a=0}^{r-1}W_{d_a}(A_{ia}d)\right)J .\ }\tag{5}
\]
Here all other source factors are identity and A_{ia}d=(A_{ia}k,A_{ia}l). To see it, the target shifts are A_{ia}l/d_a, which change x by l e_i/n_i because A D^-1 A^T=F^-1. Hence validity and equal-preimage structure are preserved. The product phase is e(k sum_a A_{ia}y_a + (kl/2) sum_a A_{ia}²/d_a), exactly the source phase because the diagonal element of that inverse identity is 1/n_i. All representatives modulo integers yield the same phase. This proves covariance also on invalid rows and for arbitrary integer labels, with no modular halves used.

## 3. Exact bare metaplectic factor across unequal levels, including auxiliary even levels

Use h_n=(2pi n)^(-1) on the real line. Let R_{m,n}=(-1)^{n m_q m_p} times the ordinary plane Weyl translation by m∈Z². These form an abelian integer representation at every n; their invariant combs are precisely
\[
 \mathcal C_n u=n^{-1/2}\sum_{j\in\mathbb Z} u_{j\bmod n}\delta(q-j/n).
\]
This follows using the two coordinate integer translations; the sign is exactly the one canceling their Weyl central factors. The plane Fourier periodization formula Theta_n f(j)=n^-1/2 sum_a f(j/n-a) and pairing (3.4)–(3.6) of odd_trace_and_algebraic_rigidity.md extend identically to even n with this level sign. All these statements are elementary Poisson summation on Schwartz functions. Theta_n is onto since one may choose smooth compactly supported bumps whose samples only hit selected residues.

The plane mu_{L,h_n} for L=[[3,−4],[−2,3]] has kernel
\[
 C_n e^{i F_0(Q,q)/h_n},\quad
 C_n=e^{i\pi/4}\sqrt n/2,\quad F_0=-(3Q^2-2Qq+3q^2)/8.
\]
It commutes with the comb periodization because its exact Weyl covariance and L≡I mod2 preserve R_{m,n} and permute the deck. Denote the unitary finite quotient by B_n at every n. Its unitarity follows from the exact periodization pairing and unitary plane covariance (and surjectivity of Theta_n). For odd n, the frozen §4 exact scalar of odd_trace_and_algebraic_rigidity.md gives M_n=zeta_n B_n with zeta_n=e_8(3n−1) (equivalently B_n=e_8(1−3n)M_n). We use this exact scalar, not an arbitrary rephase. This avoids making any even original-matrix identification.

On real r-copy wavefunctions define the unitary coordinate pullback C_A f(y)=sqrt(Delta) f(Ay). Since F_0 is a homogeneous quadratic in input/output and (1) holds,
\[
 \sum_i n_i F_0((A Y)_i,(A y)_i)=\sum_a d_a F_0(Y_a,y_a).
\]
The plane metaplectic prefactors transform by prod C_{d_a}/prod C_{n_i}=Delta (same r factors of e^{i pi/4}/2). Change the integration variables x=A y in the plane kernel. Its Jacobian Delta cancels that prefactor, yielding the exact plane intertwining
\[
 C_A\bigotimes_i\mu_{L,h_{n_i}}
    =\left(\bigotimes_a\mu_{L,h_{d_a}}\right) C_A.
\tag{6}
\]
One may extend to distributions by the continuous Schwartz action of metaplectic and invertible linear pullback.

For clarity the normalization on invariant combs is as follows. A product source delta at its x-grid point pulls back into the single target point A^-1 x with distribution Jacobian Delta^-1, and the unitary C_A multiplies by sqrt Delta. Thus the pulled-back coefficient is (prod n_i)^-1/2 Delta^-1/2 times f(j). All these target positions are exactly the valid grid and its integer lifts by the formula for A^-1. On the other hand the target comb applied to J f has coefficient (prod d_a)^-1/2 Delta^-1/2 f(j). Their ratio is Delta by (1). Consequently
\[
 C_A(\bigotimes_i\mathcal C_{n_i})=\Delta(\bigotimes_a\mathcal C_{d_a}) J.
\]
The common nonzero scalar cancels in (6), and injectivity of the comb embeddings gives
\[
 \boxed{\ J\bigotimes_i B_{n_i}=\left(\bigotimes_a B_{d_a}\right)J .\ }\tag{7}
\]
This is an exact global bare tensor renormalization with **all** relative spaces retained, not a local Gaussian-vacuum approximation.

## 4. Exact transformed literal kick and all-clock trace identity

The physical ordinary real symbol g is the fixed corrected symbol of TRACE765, including r(q+1/2) in the p-dependent term. Its finite Fourier coefficients g_d satisfy g_{-d}=conj(g_d), and for original odd source levels A_{n_i}=sum_d g_d W_{n_i}(d) exactly by the checked descent (5.1)–(5.5) of odd_trace_and_algebraic_rigidity.md. Define the full auxiliary generator on tensor_a H_{d_a}
\[
 \mathcal H_{\mathbf n}
 =\sum_i n_i\sum_d g_d\bigotimes_a W_{d_a}(A_{ia}d)
 =\sum_d g_d W_K(d)\otimes
              \left(\sum_i n_i\bigotimes_{a\ge1}W_{d_a}(A_{ia}d)\right).
\tag{8}
\]
It is Hermitian: ordinary Weyls have W(d)*=W(−d), and g is real. Equation (5) intertwines the sum of source generators, so exponential power series give the exact physical fixed-strength intertwining,
\[
 \widetilde U_{\mathbf n} J=J\bigotimes_i U_{n_i},\qquad
 \widetilde U_{\mathbf n}=(\prod_i\zeta_{n_i})
          e^{i\tau\mathcal H_{\mathbf n}}\bigotimes_a B_{d_a}.
\tag{9}
\]
Every operator on the right is genuine finite unitary; in particular the range of J is reducing for U_tilde, and P commutes with it. No expanding-time approximation is involved. Hence all integer clocks m satisfy
\[
 \boxed{\ 
 \operatorname{Tr}(P\widetilde U_{\mathbf n}^{m})
 =\prod_i \operatorname{Tr}U_{n_i}^{m}.\ }\tag{10}
\]
For two equal odd levels, the source pair is U_N tensor U_N (unconjugated); taking the modulus of the exact complex trace gives |p_m|²=|Tr(P U_tilde^m)|, with two auxiliary even levels (2N,2N). For three equal odd levels, the source cube gives |p_m|²=|Tr(P U_tilde^m)|^(2/3), and the center 3N is physically odd. These identities preserve the original one common origin and all phases; no average over any charge, deck or relative level is introduced. They are an exact interacting finite interlevel representation, not an evaluation of the trace.

For the equal-level triple the relative factor displayed in (8) simplifies to
\[
 \mathcal H_{(N,N,N)}=
 N\sum_d g_d W_{3N}(d)\otimes
 \big[W_{2N}(d)\otimes W_{6N}(d)+
 W_{2N}(-d)\otimes W_{6N}(d)+
 I\otimes W_{6N}(-2d)\big].
\tag{11}
\]
The coordinatewise linearized map on the relative variables at the center diagonal is the relative metaplectic transformation appearing in the local Cartan result. But (11) also includes every globally non-diagonal relative coordinate and cannot be replaced by its quadratic expansion when computing a global trace.

## 5. Exact interaction size and the remaining spectral question

The center-only generator would be K sum_d g_d W_K(d) tensor I, denoted H_center. It is the generator K A_K at physical odd K. The exact difference in (8) is
\[
 {\mathcal H_{\mathbf n}-H_{\rm center}\over K}
 =\sum_d g_d W_K(d)\otimes
   \left(\sum_i {n_i\over K}\bigotimes_{a\ge1} W_{d_a}(A_{ia}d)-I\right).
\tag{12}
\]
This is not a vanishing perturbation on the full auxiliary space. For fixed r, min n_i→infty, all fixed nonzero Fourier labels d, the r relative Weyl words in parentheses are nonidentity and mutually distinct modulo target levels. Indeed relative rows of A are different for distinct source i (center entries all one, and A invertible); no row vanishes on all relative columns. For a nonzero coordinate of d their respective differences are integers of size o(d_a), uniformly at every a, since in (2) |A_{ia}|/d_a<=1/S_{k+1} for the nonzero entries of a=k (use g_k<=min(S_k,n_{k+1})). This also proves nonidentity. Finite ordinary Weyls with different residues are orthogonal in normalized trace, regardless of possible deck signs; distinct d are orthogonal in the center. Thus for all sufficiently large min n_i, the exact normalized Hilbert--Schmidt identity on the **full auxiliary tensor space** is
\[
 \left\|{\mathcal H_{\mathbf n}-H_{\rm center}\over K}\right\|_{2,\mathrm{aux}}^2
 =\left(1+\sum_i (n_i/K)^2\right)\sum_{d\ne0}|g_d|^2 >0.
\tag{13}
\]
Here d=0 cancels exactly, and the fixed ordinary physical symbol is nonconstant. This is not a norm estimate for a compressed invariant block.

For equal odd triple N, there is also a direct exact range obstruction for the center-only kick at the generator level. A center translation by l/(3N), with l=1 or −1, would shift every original x_i by that amount, taking every valid y of (4) to an invalid position. The two shifted sets for l=±1 are disjoint because 2 is not a multiple of 3; q-only l=0 terms remain on valid positions. The literal ordinary g has nonzero coefficients with l=±1. The center marginal of P is exactly (N²/3) I_{3N}: in centered coordinates y=(k0/(3N),k1/(2N),k2/(6N)), validity is k2=k0 mod3 and k0+k1+(k2−k0)/3 even. For each k0 there are 2N choices of k2 and N parity-compatible k1, each P-diagonal 1/6. A nonzero off-diagonal entry of its center partial trace would require two equal preimages with same relative coordinates and differing center, which is impossible since their A y differ by a nonzero common translation. Consequently every normalized center Weyl HS identity also holds in the P trace. The l=±1 part maps P to disjoint invalid supports, and therefore
\[
 {1\over\operatorname{rank}P}
 \| (I-P)(A_{3N}\otimes I)P\|_{HS}^2
 \ge \sum_{d:\,l=\pm1}|g_d|^2>0.
\tag{14}
\]
This demonstrates why the correlated relative factor in (11), not simply a scalar multiple of the center map, is needed to preserve the exact physical source sector. The actual *full* U_tilde preserves it by (9). Equation (14) is a generator statement, not an estimate of the full exponentiated dynamics at fixed tau.

The exact relations (9)–(10) give a deterministic additive-level representation of all original tensor trace data. They also exhibit why the next step cannot be an operator-norm decoupling of the interaction, whose natural exponent has size tau K. A localized relative oscillator analysis only covers the diagonal region; the invariant sector has original product dimension and the trace includes all relative coordinates. No estimate controlling their full interacting signed trace at m~N, or replacing it by a product of separately evaluated center and relative traces, has been established here. Such an estimate, rather than an independent phase average or a vacuum projection, remains required for L_N(s), V_N and J2.

## Exact source/context boundary

The only physical matrix input is the frozen ordinary odd comb normalization, Weyl and level multipliers of odd_trace_and_algebraic_rigidity.md SHA ec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f §§2–6, and the corrected ordinary g of physical_native_corrected_prequantum_bridge.md SHA 04603021ce98b993302c9eefa7ae7907b41869e7eaf74c185ab8796190892bd1. In particular source §4 defines the odd scalar; even auxiliaries above are constructed from their own integer combs, not an illegal modular inverse continuation. Classical integer isogenies and theta addition are prior framework (Mumford, On the equations defining abelian varieties, 1966–67); standard symplectic metaplectic covariance is also prior. The arithmetic weighted isogeny, finite comb sector and actual interacting kick identity are proved here directly, without using a theorem about independent levels or phase ensembles. No historical priority for classical isogeny formulas is asserted.
