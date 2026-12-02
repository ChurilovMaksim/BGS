# Finite full-window quadratic response at the literal kick

Audit of §§15–17 of the 2 December Work handoff. This supplement concerns
\(N=11^{36}\), not an asymptotic fixed-coupling plateau. Let \(N=11^k\),
\(\rho=12/11\), \(R=\rho N\), \(w=[(\phi*\phi)/(2I^2)]^2\), with
\(\phi(t)=\exp[-1/(1-t^2)]\) on \((-1,1)\) and zero elsewhere, and
\(I=\int\phi\). Write \(W=\int_1^2w\), \(F_m=w(m/N)\mathbf1_{N<m<2N}\),
\(y=\tau N^{3/2}\), \(b_m(y)=N^{-1}\operatorname{Tr}[(e^{iyA_N/\sqrt N}M_N)^m]\).
The weighted statistic is \(f_k(y)=\sum_mF_m(|b_m(y)|^2-1/N)\).

Use \(p_m=\operatorname{Tr}M_N^m\) and \(A_h=M_N^hA_NM_N^{-h}\).
The second-order coefficient at zero is exactly
\[
 H_k=\frac12 f_k''(0)=
 \frac1N\sum_m F_m (m/N)^2|\operatorname{Tr}(A_NM_N^m)|^2
 -\sum_m F_m\frac{m}{N^3}\operatorname{Re}
       \left[\overline{p_m}\sum_{h=0}^{m-1}\operatorname{Tr}(A_NA_hM_N^m)\right].
\]
This follows by differentiating the ordered product twice, using the \(m\)
cyclic placements at each separation, including \(h=0\). The identity was
also checked by an independent dense-matrix calculation at \(N=11,121\);
the two values \(H_k/W\) were −3.5111728926 and −2.9672243153. These
floating-point values do not certify the large finite comparison.

## Explicit bounds and how they arise

The Weyl coefficients of the physical kick have total absolute sum at most
\(C=6/5\). For the prime 11 all modes are primitive and have unit norm
in the inert quadratic ring. The order of \(\lambda=3+2\sqrt2\) is
\((12/11)N\): the order is 12 modulo 11 and
\((\lambda^{12}-1)/11\equiv10\sqrt2\bmod11\); the binomial lift raises
the order by 11 at each step. The entire norm-one torus is this cyclic
group by counting unit norm lifts. Group the Weyl coefficients by norm
\(d=l^2-2b^2\). The squared sum of the resulting norm-group totals is
\(\kappa=412563/500000\); the squared sum of the corresponding absolute
totals is less than 0.826.

1. For \(12\nmid m\), write \(z=\lambda^m=u+v\sqrt2\). The Weyl trace
   divided by \(p_m\) is the phase with modular exponent \(d\,v/[4(1-u)]\).
   This follows by translation with \((1-z)x=a\) and the Weyl cocycle.
   Average over \(m\mapsto m+hR/11^{\lfloor k/2\rfloor}\).
   The lifted phase is linear in \(h\) because the square of the translation
   increment vanishes modulo \(N\). For a norm difference \(d\ne0\) the
   surviving residues of \(z\) have a fixed value of \(z+z^{-1}\) modulo
   \(11^{\lfloor k/2\rfloor-v_{11}(d)}\); this follows by evaluating the finite
   geometric sum. Such residues lie in at most two classes modulo the 11-power
   with half that exponent rounded up, by factoring the quadratic polynomial.
   Thus the nonconstant weighted terms tend to zero; for the finite check the
   bounds include the possible double root. The periodic masks
   \((m/N)^a F_m\), \(a=1,2\), have Fourier \(\ell^1\) norm at most
   \(w(1)(2+\log R)\), by monotonicity on the open window and variation
   \(2w(1)\). Hence the first term of \(H_k\) is asymptotic to
   \(G=(\kappa/\rho)\int_1^2t^2w(t)\,dt\). For \(k=36\) its error is below
   \(0.000011W\). The same calculation gives \(|f_k'(0)y|<0.153Wy^2\) at
   the finite physical pin.
2. At the single scalar return \(m=R\), the loss is
   \(-\rho\kappa w(\rho)\): the squared normalized Hilbert–Schmidt norm of
   \(\sum_{h<R}A_h\) is \(R\kappa\) by averaging each norm-one orbit.
   On the other return layers write \(m=(R/q)l\), \(q=11^j\), \(11\nmid l\).
   For \(j\le\lfloor k/2\rfloor\) only equal-norm pairs contribute. Their
   surviving separations form \(l\) consecutive integers in a residue
   progression. In quotient coordinates the exact cocycle is
   \(e_q(D_a(s^2/l-s))\), with unit \(D_a\). The finite quadratic Gauss sum
   estimate bounds its incomplete interval by
   \(\min(\sqrt q+|l-q|,\sqrt q(3+\log q))\).
   Summing the layers with weight \(q^{-2}(m/N)F_m\), the bound is
   \(0.602W\): layers one through three contribute at most \(0.428W\)
   before multiplying by 0.826, and the remaining geometric-logarithmic
   tail at most \(0.296W\). Large-\(j\) layers and \(12\nmid m\) in the
   cross term are bounded by \(2w(1)T_k\|D\|_2\), where \(D_m=b_m''(0)/2\)
   and \(T_k\) is the bare \(\ell^2\) tail bounded by
   \[
   T_k^2\le N^{-1}+
    \frac{11^{-(\lfloor k/2\rfloor+1)}}{1-11^{-1}}+
    \frac{11^{-2(\lfloor k/2\rfloor+1)}}{1-11^{-2}}.
   \]
3. The second- and third-order bounds use the additive energy of a
   consecutive modular orbit segment \(X\) of length \(L\le R\):
   \(\mathcal E(X)\le [6+4(k+1)L/N]L^2\). For \(x+y=z+t\)
   with all four elements of norm one, conjugation gives
   \((x+y)(xy-zt)=0\). According to the valuations of \(x+y\) and \(x-y\),
   split \(z\) into at most two classes modulo a power of 11. The number
   of occurrences in each class at modulus \(11^u\) is at most \(1+L/11^u\);
   summing \(\sum_y 11^{v_{11}(x\pm y)}\le N+(k+1)L\) gives the bound.
   With \(J=\lceil\log_2(2N)\rceil,\ B=\sqrt{6+8(k+1)}\), the second
   coefficient of any ordered subproduct, in the variable \(y/\sqrt N\),
   has normalized Hilbert–Schmidt norm at most \(4C^2LB\), and its third
   Duhamel remainder is bounded by \(4C^3 B |y/\sqrt N|^3L^2\).
   To see the first bound, expand two Weyl factors; their coincidence
   count is bounded by the geometric mean of the two additive energies.
   An interval longer than \(R\) allows at most two representatives per
   point, costing at most four after the square root. To see the second,
   leave the final factor of the threefold integral unitary and apply the
   two-factor estimate on the preceding segment (fractional endpoint
   weights are bounded by one).
4. Binary prefixes transfer those norm bounds to the whole trace-vector
   window. At a scale \(L=2^h\), a prefix increment is shared by every
   time in a disjoint right half of a block; there are at most \(3N/L\)
   such halves. Orthogonality on the simple bare \(R\)-grid gives
   \(\sum_m|\operatorname{tr}_N(B_0M_N^m)|^2\le(R/N)\|B_0\|_2^2\)
   on each half. Thus the level costs at most \(2\sqrt{N/L}\).
   The quadratic prefix increment is the second coefficient of the
   increment plus the product of its first coefficient with that of the
   prefix. Using the fourth norm bound from the orbit energy gives
   \(\|D\|_2\le C^2B(40+4\sqrt2J)\). The linear coefficient has norm at
   most \(2\sqrt\kappa\) by the full-period orbit average and Parseval.
   When \(2C|y|\sqrt N\le1\), the cubic-prefix increment is bounded by
   \(24C^3 B |y/\sqrt N|^3NL\): expand the two adjacent products,
   keeping the third remainder on the increment, the linear prefix times
   its quadratic coefficient, and the second-and-higher prefix times its
   linear coefficient. Summing levels using \(\sum_h\sqrt{2^h}<5\sqrt N\)
   bounds the whole third trace-vector remainder by
   \(240C^3B |y|^3\sqrt N\).

The supplied directed interval calculation verifies
\(0.889<G/W<0.980\), \(3.651<\rho\kappa w(\rho)/W<3.990\) and
\(2w(1)T_k\|D\|_2<0.000041W\) at \(k=36\). The quoted bounds give
\(-3.72<H_k/W<-2.05\), both at \(36\) and eventually as \(k\to\infty\).
At \(k=36,\tau=10^{-80}\), the cubic trace-vector remainder is less than
\(0.069y^2\) and the full energy remainder after the linear and quadratic
terms is less than \(0.86Wy^2\). For the latter bound, use the norm bound
for the linear and quadratic vectors, \(w(1)/W<8.08\), and bare energy
less than \(4.7W\). The leading remainder cross term is bounded by
\(2\sqrt{4.7\cdot8.08}\,0.069Wy^2<0.851Wy^2\).
Consequently the finite full-window comparison is
\[
 -4.8Wy^2<f_{36}(y)-f_{36}(0)<-1.0Wy^2.
\]
At fixed \(\tau\ne0\), \(y=\tau N^{3/2}\) grows, so the small-product
hypothesis fails and the remainder bound cannot yield the initial limit.
This result is not a plateau or an asymptotic counterexample.

Reproduce the supplied directed arithmetic with the [interval checker](../../computations/verification/post_heisenberg_finite_response_interval.py). The mixed modular phases are independently tested by the [exact phase checker](../../computations/verification/post_heisenberg_cayley_phase_replay.py).
