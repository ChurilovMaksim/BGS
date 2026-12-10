# A single trace separates all algebraic site masks at the fixed physical kick

**BGS-TRACE-457 (scoped).**

Let \(N\ge3\) be odd with \(7\nmid N\), \(A=A_N\) the actual frozen generator and \(M=M_N\) the bare native metaplectic matrix. For every nonzero real algebraic \(\alpha\), in particular \(\alpha=N10^{-80}\), the \(N\) complex numbers
\[
                        (e^{i\alpha A}M)_{xx}\qquad(x\bmod N)
\]
are linearly independent over the field of algebraic numbers. Consequently
\(\operatorname{Tr}(D e^{i\alpha A}M)\) is an injective map of algebraic diagonal matrices \(D\) to complex numbers. If \(D\) is algebraic diagonal and \(\omega D e^{i\alpha A}M\) is isospectral with \(e^{i\alpha A}M\) (counting multiplicities), for any complex scalar \(\omega\), then \(\omega D=I\). This eliminates exact dephasing-to-isospectrality by **arbitrary algebraic phase masks** in this dimension class, even by an arbitrary basis-changing unitary. There is no bound on conditioning, a numerical decoder, or separation for approximate spectra. The modulus condition matters: for \(N=7\) the generator is scalar, so the displayed diagonal trace entries all lie in a common complex multiple of the algebraic numbers and cannot be linearly independent over the algebraic numbers.

In fact one can pick any single entry in each physical row: for any function \(f:\{0,\ldots,N-1\}\to\{0,\ldots,N-1\}\), not necessarily a permutation, the values \(U_{x,f(x)}\) form an algebraic-linear basis of the \(N\)-dimensional span of \(\{e^{i\alpha\lambda_j}\}\), where the eigenvalues \(\lambda_j\) of the one-chain \(A_N\) are simple. This includes an entire column, and contains the diagonal theorem as \(f(x)=x\). The basis assertion is about symbolic linear combinations, not stable recovery.

For **every odd \(N\ge3\)**, even \(7\mid N\), the algebraic-linear rank of any such row transversal is exactly the number of distinct eigenvalues of \(A_N\), independent of the choices of columns. More precisely, the chosen entries from any one native Jacobi block span precisely the exponentials from that block. Thus the algebraic kernel of the diagonal trace map has dimension \(N-\#\operatorname{spec}(A_N)\); losses arise only from eigenvalues common to different blocks. In particular trace injectivity holds in every simple-\(A_N\) dimension, including the [separately certified dimensions \(21,35,49,63\)](finite_seven_spectral_pivots.md). No simplicity claim at all other multiples of seven is made.

## One anti-diagonal after a non-Archimedean reduction

First order the unwrapped one-block Jacobi chain using the actual single missing bond, as in the [native chain decomposition](frozen_kick_rank_boundary.md). From the [5-adic degeneration used for the frozen spectral proof](frozen_algebraic_spectral_simplicity.md), §1, put \(B=1000A\). Over a finite extension of the 5-adic valuation above \(1+2i\) there is a scalar \(\sigma\) and an invertible diagonal \(G=\operatorname{diag}(g_x)\) with strictly increasing valuations \(v(g_x)\) along the chain such that
\[
             B'=\sigma G^{-1}BG
\]
is integral and its reduction is the single upper shift \(J\), whose entries are ones on the first superdiagonal. The construction requires only nonzero bonds and the stated bounds on their valuations; it does not assume a uniform Euclidean gap or invoke any spectral simplicity of the actual quantum matrix. Set \(M_0=\sqrt N M\); every entry is a root of unity, hence a valuation unit, even if \(5\mid N\).

Consider the square array of diagonal moments
\[
                     \mathcal L_{k,x}=(B^kM_0)_{x,f(x)},
                 \qquad k,x=0,\ldots,N-1 .
\]
The array \((B'^kG^{-1}M_0G)_{x,f(x)}\) is obtained by row scaling by \(\sigma^k\) and column scaling by \(g_{f(x)}/g_x\). Multiply its \(x\)-th column by \(g_{N-1}/g_{f(x)}\). The resulting entry is exactly
\[
 \sum_{y=0}^{N-1}(B'^k)_{xy}\,\frac{g_{N-1}}{g_y}\,(M_0)_{y,f(x)}.
\]
Every term is integral because \(B'\) is integral and \(v(g_{N-1})\ge v(g_y)\). All \(y<N-1\) terms vanish on reduction; the remaining reduction is
\[
                       (J^k)_{x,N-1}\overline{(M_0)_{N-1,f(x)}},
\]
where the overline in this last display denotes residue-field reduction, not complex conjugation. It is nonzero precisely when \(x+k=N-1\), and that entry is a unit. The whole array reduces to an invertible anti-diagonal matrix. Hence \(\mathcal L\) is invertible, also over the complex algebraic field. Replacing \(B\) and \(M_0\) by \(A\) and \(M\) only rescales rows and the full matrix. This is an exact algebraic identifiability statement, not a statement about numerical size of the determinant.

## From the diagonal moments to a fixed nonzero algebraic coupling

If algebraic numbers \(d_x\) give
\[
 \sum_x d_x(e^{i\alpha A}M)_{x,f(x)}=0,
\]
then the left side as a function of the real coupling is a finite exponential polynomial in the distinct algebraic eigenvalues of \(A\), with algebraic coefficients obtained from its algebraic spectral projectors. By [Lindemann–Weierstrass, Theorem 3.2](https://arxiv.org/pdf/2306.14352), vanishing at one nonzero algebraic \(\alpha\) forces the entire polynomial to vanish. Its Taylor coefficients at zero then give all equations \(\sum_x d_x(A^kM)_{x,f(x)}=0\), in particular the first \(N\). Their matrix is invertible, so all \(d_x\) vanish. This proves linear independence for the full row transversal. Its \(N\) entries lie in the span of the \(N\) exponentials, so they form a basis, and diagonal trace injectivity follows immediately.

For the spectral corollary write \(U=e^{i\alpha A}M\). Since \(U\) is invertible, equality of determinants first forces \(D\) and \(\omega\) to be invertible and \(\omega^N\det D=1\). Thus \(\omega\) is algebraic even if not assumed so. Equality of traces now says \(\operatorname{Tr}((\omega D-I)U)=0\); injectivity gives \(\omega D=I\). An algebraic mask may be arbitrarily close in trace or in spectral data without being equal, so this exact obstruction is not a quantitative weakening or solution of the high-charge cancellation problem.

## Multiple blocks and the exact rank, for all odd grids

When \(7\mid N\), the bonds vanish at seven positions, giving the seven length-\(N/7\) Jacobi blocks in the [exact chain decomposition](frozen_kick_rank_boundary.md). For any nonzero internal bond the same local bound \(0\le v(r_j)\le1/2\) applies. Indeed with \(z=e^{2\pi i q}\), \(r(q)=-(z^7-1)^2(z+1)^2/(4z^8)\). Its nonzero bond has \(z^7\ne1\); if the order of \(z^7\) has a prime-to-five part, \(1-z^7\) is a unit, and otherwise its valuation is at most \(1/4\). The factor \(z+1\) is a unit because the root order is odd. Thus the same gauge and scale reduce each block to its upper shift; the gauges may reset independently between blocks.

For rows in a block \(\mathcal B\) of length \(r\), use \(k=0,\ldots,r-1\) and the preceding column scaling with that block's last row in the numerator. Division by \(g_{f(x)}\) is allowed even if the chosen matrix column is not in \(\mathcal B\). In the integral sum, \(B'^k_{xy}=0\) outside the row block, so only its last row survives, and the identical anti-diagonal proof applies. The spectrum of the block is simple by irreducibility of its Jacobi recurrence, so the selected \(r\) entries span exactly that block's \(r\) distinct exponentials. Taking the sum of these spans gives the span of the union of exponentials, which are independent by Lindemann–Weierstrass after grouping common eigenvalues. In particular for \(N=7\) all seven blocks have the same single eigenvalue and the rank is one, as required. This argument also covers a single length-one path.
