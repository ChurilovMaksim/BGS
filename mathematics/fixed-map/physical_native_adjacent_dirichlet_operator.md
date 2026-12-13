# The complete traceless operator carried by translated strips

**BGS-TRACE-696.** Companion to [translated ramp](physical_native_adjacent_translated_ramp.md)
(R1)–(R8). Use the same fixed map, labels, winding convention and
\(\tau_N=\operatorname{Tr}/N\). This result identifies the operator
of a once-counted family and the role of the remaining pairs.
It does not estimate its uncontrolled trace direction.

## G1. The Dirichlet operator and the residual

Write \(\mathscr H_0=\{A:\tau_N(A)=0\}\) with
\(\langle A,B\rangle=\tau_N(A^*B)\), and let
\(V=\operatorname{Ad}_U|_{\mathscr H_0}\).
Use any integer \(5N/4\le k\le 4N\), a cutoff
\(c_0 k\le H\le(1/2-10^{-50})k\) with \(c_0>0\) fixed,
and (R1)'s family \(\mathcal R_k(H)\) with lags \(1,\ldots,H\).
For \(A\in\mathscr H_0\) define
\[
 a_n=\tau_N(W_n^* A),\qquad \alpha_A(X)=
          \sum_{n\in\mathcal D_N} a_n\beta^n_{k,X}.
\]
For any ordered pair set E let its **unnormalized** operator satisfy
\[
       \langle A,\mathcal M(E)B\rangle
          =\sum_{(X,Y)\in E}\overline{\alpha_A(X)}\,\alpha_B(Y).
\]
Thus taking the transpose of E gives the adjoint operator.
Write \(\mathcal P\) for the primitive labels of length k,
\(\mathcal O\) for all same-orbit ordered pairs on \(\mathcal P\),
and \(\mathcal S=\mathcal O\cup\mathcal R_k(H)\), a disjoint union.
With \(Y_k=U^{-k}-\overline{z_k}I,\ z_k=\tau_N(U^k)\), one has
\[
 \boxed{
 \begin{split}
 \mathcal M(\mathcal S)
      &= \sum_{|j|\le H} V^j + O_{\rm op}(e^{-c k}),\\
 \mathcal M((\mathcal P\times\mathcal P)\setminus\mathcal S)
      &= N^2 |Y_k\rangle\langle Y_k|-\sum_{|j|\le H} V^j
                                        + O_{\rm op}(e^{-c k}).
 \end{split}}                                                       \tag{G1}
\]
The two signs of every nonzero power occur once. Constants can
depend on \(c_0\). There is no restriction to a fixed-dimensional
test span or assumption about trace size.

On the traceless commutant of U the first reference operator is
\((2H+1)I\). On that space the compression of the residual therefore
has all eigenvalues except possibly its largest within \(Ce^{-ck}\)
of \(-(2H+1)\), even with eigenvalue multiplicities. More generally
choose an orthonormal eigenbasis \(Uf_a=e(\theta_a)f_a\).
On \(E_{ab}=\sqrt N|f_a\rangle\langle f_b|\) for \(a\ne b\), the
residual acts, to \(O(e^{-ck})\) in norm, by the scalar
\(-\sum_{|j|\le H}e(j(\theta_a-\theta_b))\). In particular all these
off-diagonal matrix units are orthogonal to the one possible extra
direction \(Y_k\). This is an operator representation of the
spectral dependence, not its evaluation.

### Proof

The estimates of (R3)–(R8) are uniform on the two unit balls
\(A,B\in\mathscr H_0\): the coefficient norms are at most one in
\(\ell^2\) and N in \(\ell^1\). Before commuting any operator with U,
(R5)–(R6) give the entire raw strip at date j (including all roots
and \(w=0\)) as
\[
         \langle A,V^{-j}B\rangle+O(e^{-ck}).
\]
Indeed the tested coefficients are \(\overline{a_{n'}}b_n\).
The transposed strip gives \(V^j\). The absolute duplicate and bad
assignment estimates remain uniform by (R8), applied separately to
each vector. These uniform bilinear error bounds give operator norm
errors, not estimates merely on diagonal entries.

Here and below the extension from \(k=m+1\) to \(5N/4\le k\le4N\)
uses the following explicit checks. At \(D=\lceil k/100\rceil\)
one has \(9D\le .37N\) eventually, so the two backward bounds in
R4 still put the offsets strictly inside widths 4 and \(4\lambda^j\).
The Taylor tail only improves when k grows. The two dates of R3
remain at distance at least \(\lceil2\log_\lambda k\rceil\)
from either impulse. The weighted exponent uses \(k-j\ge k/2\),
not an upper restriction on k. The uniform modulus in (R8) follows
from the same physical Gaussian comparison for \(k\asymp N\):
the per-edge log-modulus error \(O(N^{-2})\) costs \(O(k/N^2)\),
with exponentially small relative trace correction. Equivalently
use (3) in [the modulus proof](physical_primitive_diagonal_phase_modulus_joint_20261208.md)
whose error is explicitly \(O(k/N^2+e^{-ck})\). The displaced
ratio and its polynomial Wiener bound in (O2) and (C10) use
\(k\asymp N\); (W17)'s exponent correction costs \(O(k/N)\).
The proof of (B7) uses \(k\ge5N/4\), and its bound absorbs the
finite mode counts throughout this range.

Define the full lag operator \(K_j\) by the same form on pairs
\((X,L^jX)\) with X unrestricted. Removing the zero offsets in
the two orientations gives
\[
 \mathcal M(\mathcal R_k(H))
    =\sum_{j=1}^H (V^{-j}+V^j-K_j-K_{k-j})+O_{\rm op}(e^{-ck}).
                                                                    \tag{G2}
\]
This follows after the once-counted corrections in R5.
Moreover \(\mathcal M(\mathcal O)=\sum_{j=0}^{k-1}K_j+
O_{\rm op}(e^{-ck})\): each primitive pair has one date, and
imprimitive rotations cost exponentially little even in absolute
value by (R8). At lag zero \(K_0=I+O_{\rm op}(e^{-ck})\)
by (B7), retaining the \(Q^0\) term and using the weighted column
bound at k. The short lags in (G2) thus cancel exactly when adding
\(\mathcal O\).

For transparency the middle lags here are **exponentially** small.
For any fixed \(c_1>0\), uniformly at \(c_1 k\le t\le k\),
\[
                  \|P_N Q^{\pm t}P_N\|
                        \le C_{c_1} e^{-c_{c_1} k}.                  \tag{G3}
\]
Use the relative, input-dependent truncation of (B9) with
\(J'=\lceil c_1 k/100\rceil\) in place of its logarithm.
The global operator norm error through k flights is
\(O(k e^{-18J'})\). After \(l=\lceil\log_2(1+N)\rceil\)
steps from both endpoints, (B10) puts all retained contributions
inside the same projection of radius \(2J'+1\).
The middle operator has norm at most
\(C\exp[-22(t-2l)+16(2J'+1)]\) by the weighted column bound,
and the two outer norms are bounded. This proves (G3) and its
adjoint version. Thus by (B7) all \(H<j<k-H\) have exponentially
small norm, giving the first line of (G1).

Finally \(N^{-1}\sum_X\alpha_A(X)=\langle Y_k,A\rangle\).
The unrestricted pair operator is therefore exactly
\(N^2|Y_k\rangle\langle Y_k|\). To pass to primitive shores,
the polynomial Wiener estimate on each \(\beta^n/\beta\) and
the \(\ell^1\) coefficient bound give a polynomial Wiener norm
for \(\alpha_A/\beta\) uniformly on the same unit ball. As in
(B13), (W17) and Möbius inversion make the imprimitive scalar
sum exponentially small, and the full scalar sum is bounded by N.
This proves the second line of (G1).

## G2. Directed bulk lags and all requested clocks on one root space

For any \(c_1 k\le j\le(1/2-10^{-50})k\) with fixed \(c_1>0\)
let \(\mathcal E_j\) consist solely of the forward strip at date j
with \(w\ne0\), on distinct primitive orbits. Then
\[
                  \mathcal M(\mathcal E_j)=V^{-j}
                                      +O_{\rm op}(e^{-ck}).          \tag{G4}
\]
Indeed (G2)'s forward contribution is \(V^{-j}-K_j\) up to
exponential errors, and both terms of (B7) for this lag are
exponentially small by (G3). No transpose is included here.
The \(\mathcal E_j\) can even be made disjoint simultaneously
over this entire date range by deleting every pair admitted at
more than one date, by (R7)–(R8).

In particular take **one** root space of length \(k=4N\), and
\(5N/4\le m\le7N/4\). Then \(5/16\le m/k\le7/16\).
Taking the ordinary trace on \(\mathscr H_0\) in (G4) gives
\[
       \sum_{(X,Y)\in\mathcal E_m}\sum_{n\in\mathcal D_N}
          \overline{\beta_{k,X}^n}\,\beta_{k,Y}^n
                       =|\operatorname{Tr}U^m|^2-1+O(e^{-c'N}).
                                                                    \tag{G5}
\]
The \(N^2-1\) trace cost is absorbed in the exponent. The \(-1\)
comes from removing the identity direction of the adjoint action.
This is a simultaneous representation of the actual band by
disjoint sets on one common period. It does not imply cancellation
in the remaining signed sum, or a CUE law.

## G3. Basis-free covariance tests on the same pair sets

At \(k=4N\) use the directed, disjoint primitive pair sets of (G4).
Write \(\Pi\) for the normalized Hilbert–Schmidt orthogonal projection
onto \(\mathscr H_0\), and \(\mathsf L,\mathsf R\) for left and
right matrix multiplication. Set
\[
  C=(U-z_1I)/\sqrt{1-|z_1|^2},\qquad
  B_{jh}(s)=
  \left.\Pi\mathsf L_{U^{-h}}\mathsf R_{U^j}\Pi\right|_{\mathscr H_0}
                +(1-s)z_{j-h}|C\rangle\langle C| .
\]
This is well-defined for N large, since \(z_1=O(1/N)\).
For arbitrary integer offsets j,h and \(s=0\) or \(s=N\),
\[
 \operatorname{Tr}_{\mathscr H_0}\!\left[B_{jh}(s)\mathcal M(\mathcal E_m)\right]
      =N^2 z_{m+j}\overline{z_{m+h}}-s z_{j-h}+O(e^{-c'N}).           \tag{G6}
\]
Indeed on the full matrix space the corresponding left and right
multiplication composed with \(\operatorname{Ad}_U^{-m}\) has
ordinary trace
\(\operatorname{Tr}(U^{-m-h})\operatorname{Tr}(U^{m+j})\).
The traceless projection subtracts exactly the contribution of the
unit vector I, namely \(z_{j-h}\). As \(VC=C\) and \(\|C\|_\tau=1\),
the added test restores \((1-s)z_{j-h}\). Use (G4) and
\(\|B_{jh}(s)\|\le1+|1-s|\), absorbing the polynomial trace cost.
Thus (G6) is uniform also in operator norm for any polynomial-size
offset lists, after reducing the exponential rate.

The choice \(s=0\) restores the whole clock covariance.
With \(s=N\) the reference term removed is precisely the equal-index
summand in the product of the two spectral sums, even if some
eigenvalues coincide. Neither test requires access to an eigenbasis.
This is a signed contraction on the same selected pairs, not a
further geometric pair deletion or a covariance asymptotic.
