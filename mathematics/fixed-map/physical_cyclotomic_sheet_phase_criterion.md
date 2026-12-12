# Exactly when deck-translated analytic sheet phases become independent

**BGS-TRACE-558 (scoped).**

Here is a finite-cover statement that uses no particular quantization. Let \(d\ge2\). On a neighborhood of the real plane take
\[
  S_r(x,y)=Q(x,y+r)+R(x,y+r),\quad 0\le r<d,
\]
where \(Q\) is a quadratic polynomial with rational coefficients and nonzero Hessian, and \(R\) is real analytic, periodic in \(x\) (any fixed period) and \(d\)-periodic in \(y\). Sample \(e(NS_r(j/N,k/N))\) jointly with the uniform grid base \((j/N,k/N)\), \(0\le j,k<N\). Endpoints of the base square have zero measure. Set \(\zeta=e(1/d)\). For each order \(e>1\) dividing \(d\), call it present when some nonzero Fourier coefficient of \(R\), at a vertical index \(l\) with \(\zeta^l\) of order \(e\), exists.

**Criterion.** The angular vector converges to full Haar probability on \(\mathbb T^d\), independent of the macroscopic base, iff every divisor order \(e>1\) of \(d\) is present. If some orders are missing the exact obstruction and limiting measure can still be given, including grid aliases.

For \(n\in\mathbb Z^d\), let \(P_n(X)=\sum_{r=0}^{d-1}n_rX^r\). The lattice of combinations for which \(\sum n_r S_r\) is affine is
\[
 \Gamma=\{n : (X-1)\prod_{e\ {\rm present}}\Phi_e(X)\text{ divides }P_n(X)\}.
 \tag{1}
\]
Indeed a nonzero \(P_n(1)\) leaves a constant nonzero Hessian of the bare polynomial that cannot be canceled by the Hessian of a periodic function (its full-period mean is zero). If \(P_n(1)=0\), the bare combination is affine. The correction's Fourier coefficient at \((k,l)\) is multiplied by \(P_n(\zeta^l)\); modes of trivial character are already killed. If an order is present, vanishing on one primitive root forces the cyclotomic factor by the usual irreducibility over the rationals. A periodic affine correction is constant, and here even the constant cancels. Thus (1) is exact. In particular \(\operatorname{rank}\Gamma=d-1-\sum_{e\ {\rm present}}\varphi(e)\). If a divisor \(e>1\) is absent, choosing \(P=(X^d-1)/\Phi_e\) exhibits a nonzero affine integer character. If all are present, (1) would require degree \(d\); the only such character vector is zero.

Write \(\sum n_rQ(x,y+r)=v_n\cdot(x,y)+b_n\) on \(\Gamma\), with rational \(v_n,b_n\). The **true grid** alias lattice is
\[
 \Lambda=\{n\in\Gamma:v_n\in\mathbb Z^2\}.
\]
It has finite index in \(\Gamma\) since all bare coefficients have a common fixed denominator. For \(n\notin\Gamma\), the discrete nonaffine character average with any continuous base test vanishes by the [gradient cutoff and summation-by-parts lemma](physical_native_four_sheet_coordinate_law.md). For \(n\in\Gamma\setminus\Lambda\), at least one of the two one-dimensional geometric progressions has nontrivial common ratio; after localization the limit still vanishes. For \(n\in\Lambda\) the character equals \(e(N b_n)\) on **every** grid cell. Along each fixed residue of \(N\) modulo a common denominator of these rational constants, the limiting angular law is therefore Haar on the coset of the annihilator of \(\Lambda\) with precisely these fixed character values, independently of the continuous base. This coset is nonempty: the phases from the bare polynomials evaluated at the origin furnish a point satisfying all its character conditions. This Fourier characterization permits disconnected subgroups when \(\Lambda\) is not saturated. In particular a missing order precludes full Haar even along arbitrary subsequences. No independence of different entries of a matrix follows from this criterion: the same sheet phases generate its local neighbors.

For the literal BGS one-step map \(d=4\), the two divisor orders to test are 4 and 2. They are witnessed respectively at the first and second time jets of the true generating action with explicit nonzero remainder margins. Testing only its linearized action misses exactly the alternating sheet relation over the rationals.
