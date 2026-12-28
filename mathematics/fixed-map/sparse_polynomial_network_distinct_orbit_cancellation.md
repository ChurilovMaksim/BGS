# Raw distinct-primitive-orbit cancellation for sparse Laurent-polynomial toral networks

**Companion to BGS-TRACE-1898.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Prospective fifth-wave companion to the shifted-incidence and fused primitive-orbit network theorems. This is a genuine extension to fixed-complexity additive constraints with several date-shifted summands per position, not an assumption of independent phases. The fundamental extra tool is a largest-gap compression of the time support of a fused pair row on its actual periodic-root group.

Retain the literal two-dimensional hyperbolic matrix \(L\), the actual W6 primitive roots at independently chosen macroscopic clocks \(m_j\in[a_0N,b_0N]\), and the precise pressure inputs of TRACE1897 (actual full character cap \(O(N)\) for primitive amplitudes and conjugates, root \(L^2=O(1)\), pointwise modulus \(O(e^{-(H-\kappa)m_j/2})\)). Here \(H=\log(3+2\sqrt2)\), \(\kappa=3\cdot10^{10}\tau\), and all constants are for fixed network size and compact clock band.

Let the additive equations be \(C x=\eta\) on the toral root carrier \(G_M\), \(M=\operatorname{lcm}_j m_j\), with \(r\) two-dimensional vector rows and \(s\) two-dimensional variable columns. Each block coefficient is an integer Laurent polynomial evaluated at \(L\), with at most \(K\) terms and coefficients bounded by \(\exp(o(N))\) uniformly:
\[
 C_{ij}=\sum_{\nu=1}^K a_{ij,\nu}L^{t_{ij,\nu}},\qquad
 t_{ij,\nu}\in\mathbb Z .
\]
Zero terms are allowed; negative powers of \(L\in{\rm SL}_2(\mathbb Z)\) are integer matrices. Dates may be chosen independently, with no bound on their magnitude. Assume:

- For each variable column \(j\), at least one row coefficient is nondegenerate with \(|\det C_{ij}|\le\exp(o(N))\), uniformly; this tests only one row, not every polynomial.
- There are two disjoint \(r\)-column block bases with nonzero integer determinants in dimension \(2r\). Write \(I_1,I_2\) for the indices of their dual restriction images in the full product of the actual subgroup duals; assume \( (I_1 I_2)^{1/2}\le C N^\sigma\) uniformly. In particular \(|\det C_{B_\nu}|\le C N^{\sigma_\nu}\) is sufficient with \(\sigma=(\sigma_1+\sigma_2)/2\); true block-unimodular bases have cost one.
- \(2K\kappa<H\). All \(r,s,K,\sigma\) are fixed.

The matrix and offset may depend on the clock tuple and \(N\) within these uniform bounds. Each root slot has sign \(+1\) or \(-1\), meaning its actual amplitude or conjugate. Write \(A_{\mathbf m}^{\ne}\) for the signed root score satisfying the equations, restricted to tuples with **all geometric primitive orbits distinct**. Then
\[
 \boxed{
 N^{-s}\sum_{\mathbf m}|A_{\mathbf m}^{\ne}|
 \le C\big(N^{\sigma+\lfloor s/2\rfloor-2r}+N^{C'}e^{-cN}\big).
 }\tag{1}
\]
Thus every such fixed sparse network with \(\sigma+\lfloor s/2\rfloor<2r\) is unconditionally negligible at the actual raw microscopic normalization, even on the distinct-primitive stratum. The same holds for unrestricted primitive roots and for each fixed equality-pattern score. Bounded clock test weights do not change the estimate, nor does the original zero-sum frequency restriction. This remains a class of marked constraints, not a decomposition of all graphs or a proof of the complete unmarked BGS limit.

## 1. Largest-gap compression on the periodic carrier

Consider any row polynomial \(D=\sum_{\nu=1}^{h} b_\nu L^{u_\nu}\) with \(h\le 2K\) and coefficients \(\exp(o(N))\). Acting on \(G_m=\ker(L^m-I)\), all exponents can be reduced modulo \(m\). Combine like exponents. If any remain, the occupied dates on the circular clock of length \(m\) have a complementary gap of length at least \(m/h\). Translate the support around the circle using a common factor \(L^a\), so the remaining support lies in an integer interval of length at most \((1-1/h)m\). The common factor is an automorphism of \(G_m\) and has determinant one. The reduced polynomial matrix \(D_{\mathrm{red}}\) agrees with \(L^aD\) on \(G_m\).

Let the endpoints of the translated interval be \(0\) and \(T\le(1-1/h)m\). In the fixed real eigenbasis for \(L\) its eigenvalues under this polynomial are \(p(\lambda)\) and \(p(\lambda^{-1})\), \(\lambda=e^H\). Thus
\[
 |p(\lambda)|\le h\max|b_\nu|\,e^{HT},\qquad
 |p(\lambda^{-1})|\le h\max|b_\nu|,
\]
and
\[
 |\det D_{\mathrm{red}}|\le \exp\big(H(1-1/h)m+o(N)\big).
 \tag{2}
\]
Because the native characteristic polynomial \(z^2-6z+1\) is irreducible over \(\mathbb Q\), if either eigenvalue of any integer Laurent polynomial vanishes then both vanish; the whole matrix is zero. This also follows for a Laurent polynomial after clearing negative powers. Hence if \(D\) is a nonzero map on \(G_m\), its reduced polynomial matrix is nondegenerate and the size of the kernel of that map on \(G_m\) is at most (2) by the toral integer-kernel count. In particular this estimate is strictly smaller than \(D_m=|G_m|\asymp e^{Hm}\). This proof controls arbitrary clock dates despite possibly enormous unreduced real derivatives.

## 2. Equality partition and the nonzero fused pair gain

Because every selected root is primitive of least period \(m_j\), any geometric orbit equality forces equality of the corresponding periods, and each orbit-relative reroot lag is unique modulo that common period. Apply finite partition-lattice Möbius inversion to the equivalence relation of geometric orbit equality. For any imposed equality partition, choose one root variable per block and unique reroot lags \(t_j\) to represent its other variables as \(L^{t_j}x\). This is an exact parametrization (there is no division by a period); signs and rooted amplitudes multiply, and coefficients in a row of the fused column are the sums of \(C_{ij} L^{t_j}\) over its block. Absolute values are invariant under the native cyclic rooting. Any errors from root conventions are disallowed here: use the same common invariant-character W6 convention throughout.

A block with \(k\ge3\) has exponentially small absolute mass by using the two root \(L^2\) bounds and \(k-2\) pointwise modulus caps. Every other fused block has supremum transform at most \(O(N)\) for a singleton and \(O(1)\) for a doublet; the same exponential bound suffices for higher blocks. Fourier inversion on the original dual constraint carrier then yields a polynomial factor times \(e^{-cN}\), even after summing all possible independent block periods and reroot lags (there are \(O(N^s)\) such choices).

If a block of size two has some nonzero row map on its actual \(G_m\), apply (2) with \(h\le2K\) to this row's fused coefficient. Conditional on all other dual row characters, the remaining row character is uniform, and the fused transform has squared mean bounded by
\[
 \sum_y\left|\sum_{x\in G_m:\,D x=y}f(x)\,\omega(x)\right|^2
 \le |\ker(D|_{G_m})|\,\sum_{x\in G_m}|f(x)|^2 .
\]
Here \(\omega\) is the modulus-one character factor from the fixed other dual rows; normalized dual orthogonality on the actual root subgroup gives the first expression. For the doublet amplitude \(f\), its \(L^2\) norm is at most \(C e^{-(H-\kappa)m/2}\). Consequently the row-averaged absolute transform, by Cauchy and (2), is at most
\[
 \exp\big(-[H/(2h)-\kappa/2]m+o(N)\big)
 \le e^{-cN}.
\]
The assumed strict \(2K\kappa<H\) supplies a positive margin. Every other factor may be bounded by its supremum before this row Cauchy, so no independence of fused factors or bases is needed for this case. Again polynomially many clocks and lags do not offset the exponential gain.

## 3. Zero fused doublets, unique lag, and partial bases

The only remaining nonsingleton blocks are doublets whose combined column vanishes as an endomorphism of their actual \(G_m\) in **every** row. Such a doublet has at most one possible lag. Indeed, if two lags \(t,u\) worked, choose a nondegenerate row \(D=C_{ij}\) of the shifted original slot (the other slot is the fixed anchor) with \(|\det D|=\exp(o(N))\). Then \(D(L^t-L^u)\) annihilates all of \(G_m\). Unless \(t\equiv u\bmod m\), reduce the difference to \(0<|t-u|\le m/2\) and use
\[
 |\det[D(L^{t-u}-I)]|\le |\det D|\,e^{Hm/2+O(1)}<D_m
\]
for large \(N\). This contradicts annihilating the entire \(G_m\), proving uniqueness. A zero doublet therefore costs one free common clock, no lag count, and root mass \(O(1)\). It contributes no term to the remaining additive equations. If there are \(p\) such doublets and \(u=s-2p\) singleton slots, the latter still satisfy the original affine equations with their original block columns.

If some singleton clock is isolated among the singleton clocks at threshold \(\delta N\), choose the nondegenerate subexponential-determinant row coefficient for that slot and multiply the row equation by the product of \((L^{m_i}-I)\) over the other singleton clocks. They commute with the coefficients and kill every other remaining root. The exact integer polynomial gcd substitution gives a fixed affine fibre, of size at most \(\exp(H(u-1)\delta N+o(N))\). For \(u=1\) the empty product simply leaves the single coefficient's kernel bound. Choose fixed \(\delta>0\) small relative to \(a_0(H-\kappa)\), so the actual isolated singleton absolute mass is exponentially small. Either its original basis \(L^2\) norm or its supremum transform has the same exponential gain. The two original block bases need not consist solely of singletons; retain from each only the columns that are singleton slots. The dual restriction distribution to each retained subproduct is uniform on the projected image of the original full restriction. Its index is at most the original \(I_\nu\) (projection of a finite group quotient cannot increase the index). Thus the original two-product Cauchy still incurs at most \(C N^\sigma\) and uses the root \(L^2\) norms of all retained singleton factors. Zero doublet factors are bounded by \(O(1)\) and can be taken out. There are at least \(g=\max(0,2r-2p)\) retained singleton factors in the union of the disjoint bases; all other singleton sup factors contribute \(O(N^{u-g})\).

If no singleton clock is isolated, the large-gcd spanning-tree count gives \(O(N^{\lfloor u/2\rfloor})\) singleton tuples. The \(p\) free paired clocks multiply this by \(O(N^p)\). Hence the normalized sum for this equality partition is at most
\[
 C N^{-s}N^{p+\lfloor u/2\rfloor}N^{\sigma+u-g}
  +N^{C'}e^{-cN}
 = C N^{\sigma+\lfloor u/2\rfloor-p-g}+N^{C'}e^{-cN}.
\]
Since \(g\ge2r-2p\) and \(\lfloor s/2\rfloor=\lfloor u/2\rfloor+p\), this proves (1) for every imposed equality partition. The empty singleton case has no isolated-clock condition and the same count \(O(N^p)\) with raw root mass \(O(1)\); the bound above still applies. Finite Möbius inversion transfers the estimate to each exact equality pattern, including all geometric primitive orbits distinct. No use is made of the positive normalized phase-law deletion of coincidences.

**Sharp limits.** A nonzero basis determinant bound merely subexponential rather than polynomial does not suffice for the power saving in the locked tuples; use the stated dual-index polynomial condition (or a finer verified aggregate index bound). A polynomial with an unbounded number of monomials can have no fixed positive exponential gain in (2). The assumption of one low-determinant nondegenerate coefficient per column is essential to the simple isolated fibre and unique-zero-lag argument. Zero doublets may survive at \(O(1)\) for a single fixed clock, but equality of their clocks supplies the missing dimensional normalization in the clock sum. The result is a raw actual marked-sector theorem and does not assert arbitrary linear constraints on the eigenphase process or the full canonical pair scalar.
