# Exact sector transfer under integral intertwiners

This is a finite-dimensional identity for **transformed symbols and
invariant sectors**, not a fixed-symbol extrapolation in coupling.
Even base dimensions allow any nonzero determinant. Odd base dimensions
allow odd determinant in general, and also even determinant when
\(S\equiv I\bmod2\) and the larger cat has exact ordinary covariance.
The convention is the [ordinary midpoint symbol](fixed_map_path_model.md)
at both parities. The odd and even translation rules differ as described below.
The [Lean arithmetic](../../formalization/Bgs/IntertwinerWeylArithmetic.lean)
checks determinant scaling and integer sign identities, not the sector equivalence.

For **odd** dimensions, let \(B\in M_2(\mathbb Z)\) have nonzero odd determinant \(D\), put
\(d=|D|\), and suppose \(S,S'\in\mathrm{SL}_2(\mathbb Z)\) satisfy
\(S'B=BS\). At odd dimensions \(N\) and \(L=dN\) choose unitaries
\(M_N(S),M_L(S')\) implementing exact covariance on the modular
Weyl matrices \(T\). In particular this holds for the maintained cat
with both maps equal to \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\).

Use \(v=(l,k)\), \(q_2(v)=v_1v_2\bmod2\), and \(W_N(v)=(-1)^{q_2(v)}T_N(v)\).
For \(g(q,p)=\sum_{v=(l,k)}c_v e(kq+lp)\) real with absolute Fourier
summability, define \(g_B\) by
\[
 c'_{Bv}=(-1)^{q_2(Bv)-q_2(v)}c_v,\qquad
 c'_w=0\quad(w\notin B\mathbb Z^2).
\]
The exponent difference is a linear form on \(\mathbb F_2^2\):
the polarized form of \(q_2\) is the determinant pairing over
\(\mathbb F_2\), and \(B\) preserves it since \(D\) is odd.
Thus this is a torus linear pullback and a half-period translation
of the argument. Reality is preserved because \(c_{-v}=\overline{c_v}\)
and the two sign exponents at \(v,-v\) agree.

Let \(E\subset\mathbb C^L\) be the fixed subspace of the commuting
unitaries \(T_L(NBu)\), \(u\in\mathbb Z^2\). Then \(\dim E=N\),
\(E\) is invariant under \(U_L(\tau/D;g_B,S')\), and for every real \(\tau\)
\[
 U_L(\tau/D;g_B,S')|_E \ \sim\
 \begin{cases}
   \rho\, U_N(\tau;g,S),&D>0,\\
   \rho\, \overline{U_N(\tau;g,S)},&D<0,
 \end{cases}
 \qquad |\rho|=1,
\]
where \(\sim\) is unitary equivalence. The scalar can depend on the cat
implementers and dimension, but not on the kick or \(\tau\).

## Proof

The image of \(B\) modulo \(d\) has size \(d\): in Smith coordinates its
diagonal invariants \(s_1,s_2\) are positive, \(s_1s_2=d\), and its
image size is \((d/s_1)(d/s_2)\). Its image under multiplication by \(N\)
in the labels modulo \(L\) has the same size. The Weyl phases in
multiplying any two elements here are one, since
\(\det(NBu,NBw)=N^2D\det(u,w)\) is divisible by \(L\).
So these \(d\) matrices are an honest abelian group of operators.
Averaging gives the orthogonal projection onto \(E\), of trace \(L/d=N\),
because every nonzero modular Weyl label has trace zero.

For each \(v\), \(T_L(Bv)\) preserves \(E\): each product phase with
\(T_L(NBu)\) is one because \(\det(Bv,NBu)=ND\det(v,u)\).
This also proves the restriction is unchanged under \(v\mapsto v+Nu\).
The cat preserves \(E\) by exact covariance and \(S'B=BS\);
the group is permuted because \(S\) is invertible over the integers.

On \(E\) the Weyl product exponent at \(v,w\) is the ordinary
mod-\(N\) Weyl exponent scaled by \(\operatorname{sgn}D\): the
determinant has acquired factor \(D\), and \(2^{-1}\) modulo \(L\)
reduces to \(2^{-1}\) modulo \(N\). A pair of unitary generators
of this law has \(N\)-th powers one, and the clock eigenvalues along
a shift orbit run through all \(N\)-th roots exactly once by the
primitive commutation phase. Starting at a clock eigenvector with
eigenvalue one and following its shift orbit gives an orthonormal
basis of the full \(N\)-dimensional space. This identifies
\(T_L(Bv)|_E\) with \(T_N(v)\) for \(D>0\), or with
\(\overline{T_N(-v)}\) for \(D<0\). These are exactly the two
multipliers, and the generator products determine all labels.

The conjugacy for \(M_L(S')|_E\) now follows up to scalar from exact
covariance of the corresponding \(M_N(S)\) or \(\overline{M_N(S)}\):
the quotient commutes with the shift and clock, whose common
commutant is scalar (the clock eigenspaces are simple and the shift
cycles them). The correction in \(g_B\) cancels the discrepancy in the
ordinary label signs, delivering \(A_N(g)\) or
\(\sum_v c_v\overline{W_N(-v)}=\overline{A_N(g)}\).
Absolute summability justifies summing the unitary Weyl matrices
and restricting term by term. Finally \(L\tau/D=\operatorname{sgn}(D)N\tau\);
in the negative case the changed sign of the exponential is exactly
complex conjugation. This proves the stated operator identity.

## Even base dimensions

Let \(N\) now be even and take any nonzero signed determinant \(D\).
As before put \(d=|D|,\,L=dN\) and require \(S'B=BS\).
Choose \(M_N(S),M_L(S')\) implementing exact covariance on the
[ordinary midpoint Weyl matrices](all_dimensions_midpoint_quantization_20261129.md)
\(W_N,W_L\), rather than on the modular matrices. This holds for the
maintained cat at both sizes. This time use the transformation
\(c'_{Bv}=c_v\) with **no** midpoint parity correction, and let \(E\)
be the fixed space of \(W_L(NBu)\).

The same \(d\)-element label group lifts to honest Weyl operators.
Changing \(NBu\) by \(Lz\) changes no sign because both the original label
and \(L\) are even. The product multiplier is
\(\exp(\pi i N^2D\det(u,w)/L)=1\) since \(N\) is even.
Thus averaging has rank \(N\) as before, and the intertwining cat
preserves the group. The multiplier between \(W_L(Bv)\) and
\(W_L(NBu)\) is \((-1)^{\det(v,u)}\) in either order,
so the operators commute and \(W_L(Bv)\) preserves \(E\).

The operators \(W_L(Bv)|_E\) have precisely the ordinary \(N\)-Weyl
product with orientation \(\operatorname{sgn}D\). Their shifted-label
rule is
\[
 W_L(B(v+Nu))|_E=(-1)^{\det(v,u)}\,W_L(Bv)|_E,
\]
matching the ordinary even-\(N\) rule since
\(\det(v,u)\equiv v_1u_2+v_2u_1\bmod2\). The two generating shifts
have \(N\)-th powers one, and the primitive clock–shift argument
identifies this representation with \(W_N(v)\) or
\(\overline{W_N(-v)}\). The scalar comparison of the bare propagators
and the kicked comparison proceed exactly as above, with \(E\) and
\(g_B\) defined by this even rule.

When \(D\) is odd and \(S\equiv I\bmod2\) (as for the maintained cat), one may also use the
same corrected symbol on **both** parities by changing the even comparison
representation. Rephase the even sector Weyl representation by
\((-1)^{q_2(Bv)-q_2(v)}\) so that it still has its product and
shifted-label rules (the exponent is linear and \(N\) is even).
It remains covariant with the original \(S\), since the linear exponent
is \(S\)-invariant. In the equivalent ordinary Weyl basis the phase of
the corrected coefficient cancels against this rephasing.
Thus the single corrected symbol works for both parities under this
extra condition. For general intertwining cats, the even uncorrected
version does not require this extra invariance.

## Odd base dimensions with even cover index

Now let \(N\) be odd and \(D\) even, hence \(L=dN\) even. Assume
\(S\equiv I\bmod2\). Use the ordinary midpoint convention at both
sizes: at odd \(N\) the modular covariance is ordinary covariance
too, since \(S\) preserves \(q_2\); at even \(L\) require exact
ordinary covariance for \(S'\).

The preimage of the zero label under \(u\mapsto Bu\bmod d\) is
\(K_B=\operatorname{adj}(B)\mathbb Z^2\): \(Bu=dz\) gives
\(u=\operatorname{sgn}(D)\operatorname{adj}(B)z\), and conversely.
The reduction of \(K_B\) modulo two has dimension at most one,
because \(\det(\operatorname{adj}B)=D\) in two dimensions. On that
subspace \(q_2\) is linear. Extend its restriction to a linear
functional \(\ell\) on \(\mathbb F_2^2\) and put \(Q=q_2+\ell\).
Thus \(Q|_{K_B}=0\).

The phases in the ordinary Weyl product of \(W_L(NBu)\) and
\(W_L(NBw)\) now equal \((-1)^{\det(u,w)}\), since \(N\) is odd.
Consequently
\[
 H(u)=(-1)^{Q(u)}W_L(NBu)
\]
is an honest representation of the additive group \(\mathbb Z^2\):
the polarization \(Q(u+w)-Q(u)-Q(w)=\det(u,w)\bmod2\)
cancels the Weyl phase. For \(u\in K_B\) the sign \(Q(u)\) is zero
and \(W_L(NBu)\) is \(I\), since it has label divisible by the even
\(L\). Thus \(H\) descends to the \(d\)-element quotient.
On any other class its trace is zero. The average again projects
onto a common fixed space \(E\) of rank \(N\).
Covariance preserves it because \(S'B=BS\), \(S\) is invertible,
and \(Q(Su)=Q(u)\) follows from \(S\equiv I\bmod2\).

The \(W_L(Bv)\) commute with \(H(u)\), since their mutual Weyl
multiplier in either order is \((-1)^{\det(v,u)}\). On \(E\) one has
\[
 W_L(B(v+Nu))|_E=(-1)^{\det(v,u)+q_2(u)+\ell(u)}W_L(Bv)|_E .
\]
Set \(R(v)=(-1)^{\ell(v)}W_L(Bv)|_E\).
As \(N\) is odd, the \(\ell(u)\) drops out of the shifted-label rule
for \(R(v+Nu)\), leaving precisely the ordinary odd-\(N\) sign.
The Weyl product of \(R\) has orientation \(\operatorname{sgn}D\).
Once again the two generators have \(N\)-th powers one, and
the primitive clock–shift basis identifies \(R(v)\) with \(W_N(v)\)
or \(\overline{W_N(-v)}\). The rephasing remains exactly covariant
because \(\ell(Sv)=\ell(v)\). The scalar-and-reflection comparison
follows for the transformed coefficients \(c'_{Bv}=(-1)^{\ell(v)}c_v\).

For \(B=\left(\begin{smallmatrix}a&2b\\b&a\end{smallmatrix}\right)\)
with \(D\) even one has \(a\) even, and the first row of
\(\operatorname{adj}(B)\) is even. Thus \(q_2\) already vanishes on
\(K_B\) and \(\ell=0\) works. In particular \(B=K\) gives the same
uncorrected \(g(2p,q)\) transfer at both parities.

## Consequences and limits

For the maintained \(S\), take
\(B=\left(\begin{smallmatrix}a&2b\\b&a\end{smallmatrix}\right)\) with \(a\) odd.
Then \(D=a^2-2b^2\), the sign correction is \(b l\bmod2\), and the
transformed symbol is \(g(aq+2bp,bq+ap+b/2)\).
For \(a=b=1\), \(D=-1\); the statement relates the whole spectra for
opposite couplings with the indicated transformed kick. For any fixed
\(B\) and \(d>1\), the statement involves one \(N\)-dimensional sector,
not the full \(L\)-spectrum. At either parity one can additionally take
\(B=K=\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)\) with
\(D=-2\) and the uncorrected symbol \(g(2p,q)\); it relates the reflected
\(N\)-spectrum to a sector at dimension \(2N\) and coupling \(-\tau/2\).
It uses no coprimality assumption
on \(N,d\).

Uniform-origin unfolding by sector dimension \(N\) is invariant under
rotation, and reflection transforms the point process by reflection.
A Sine₂ limit for one path would therefore transfer to these specified
paths because Sine₂ is reflection-invariant. This does not vary \(\tau\)
at the original symbol, provide an unconditional Sine₂ limit, or
classify all conjugate symbols.
