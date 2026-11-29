# One midpoint quantization of the fixed cat in both parities

Here \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\).
The [original odd-modulus kernel](fixed_map_path_model.md) requires
\(2^{-1}\) and \(8^{-1}\) as residues. This note gives a single
factorization defined for every \(N\ge2\). It agrees with the original
odd-dimensional operator up to a scalar phase and specifies a compatible
even-dimensional family. There is no even-dimensional local-law claim.

Write \(e(t)=\exp(2\pi i t)\), keep integer labels \((a,b)\), and set
\[
(W_N(a,b)u)_j=e\big(b(j+a/2)/N\big)u_{j+a\bmod N}.
\]
The half is taken in the real exponent, not modulo \(N\). Direct
substitution gives
\[
\begin{aligned}
W_N(a,b)W_N(c,d)&=
 e\big((ad-bc)/(2N)\big)W_N(a+c,b+d),\\
W_N(a,b)^*&=W_N(-a,-b),\\
W_N(a+Nm,b+Nn)&=(-1)^{bm+an+Nmn}W_N(a,b).
\end{aligned}
\]
In particular the lift signs must not be dropped, at either parity.

## Periodic chirps and exact covariance

For \(c\in\mathbb Z\) use the periodic chirp
\[
 (D_c)_{jj}=e\big(-c(j^2+Nj)/(2N)\big),
 \qquad (F_N)_{jk}=N^{-1/2}e(-jk/N).
\]
The chirp is periodic for all \(N\), since the change in \(j^2+Nj\)
under \(j\mapsto j+N\) is \(2Nj+2N^2\). The finite Fourier sum and the
ratio of diagonal entries give
\[
F_N W_N(a,b)F_N^*=W_N(-b,a),\qquad
D_c W_N(a,b)D_c^*=(-1)^{ca}W_N(a,b+ca).
\]
For the Fourier identity the kernel sum enforces the shift \(j-b\)
and leaves the multiplier \(e(a(j-b/2)/N)\). For the chirp identity
the exponent gains \(c(ja+a^2/2)/N+ca/2\). Keeping this last term is
necessary: the shears separately carry a sign.

Let \(B_N=F_N^*D_{-1}F_N\) and \(\widetilde M_N=B_ND_2B_N\).
The two effects of \(B_N\) are the upper shear \((a,b)\mapsto(a+b,b)\)
and the sign \((-1)^b\). Between those shears \(D_2\) contributes no
sign and the new second component is \(2a+3b\). The product of the
two signs is one because \(b+(2a+3b)\) is even. The resulting integer
label is \((3a+4b,2a+3b)\). Thus \(\widetilde M_N\) is unitary and
\[
\widetilde M_N W_N(a,b)\widetilde M_N^*=W_N(S(a,b))
\quad\text{for every }N\ge2,\ a,b\in\mathbb Z.
\]

The [Lean arithmetic module](../../formalization/Bgs/AllDimensionsChirpArith.lean)
checks the chirp period and shift, the integer shear composition and
cancellation of the parity exponents. The Fourier identity above is
a separate finite-sum proof, not part of that module.

## Matching the odd family and defining the even family

For odd \(N\), \(W_N(a,b)=(-1)^{ab}T_N(a,b)\). The original \(M_N\)
has the same covariance on \(W_N\) because \(S\equiv I\bmod2\)
and its raw covariance was proved using the exact kernel. Therefore
\(M_N^*\widetilde M_N\) commutes with the unit shift and the diagonal
unit character. The latter has distinct eigenvalues, so the
commutant consists only of scalars. In particular the two choices of
bare propagator differ by a scalar of modulus one for each odd \(N\).

Let \(g=\sum c_{k\ell}e(kq+\ell p)\) be the same real corrected
midpoint symbol as in the original specification. At every \(N\)
take \(\widetilde A_N=\sum c_{k\ell}W_N(\ell,k)\) and
\[
\widetilde U_N(\tau)=\exp(i\tau N\widetilde A_N)\widetilde M_N .
\]
The adjoint Weyl identity and the reality of \(g\) make
\(\widetilde A_N\) self-adjoint. At odd \(N\) this is precisely the
original kick, with only the common spectral rotation from
\(\widetilde M_N\); the uniform-origin local process is unchanged.
At even \(N\) it defines an exact quantization and the same bare
covariance. This does not extend any odd-modulus arithmetic
estimate, symmetry classification, or local spectral law to even
\(N\); those require independent proofs.
