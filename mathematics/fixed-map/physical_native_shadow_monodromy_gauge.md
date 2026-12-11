# Exact deck holonomy and a moving Weyl frame for individual bare-difference shadows

**BGS-TRACE-484 (scoped).**

In this note use the [quadratic kernel and Weyl convention](general_cat_exact_bin_ward_screening.md)
for \(C=\begin{pmatrix}a&b\\c&d\end{pmatrix}\), odd \(N\) coprime to \(b\),
and \(|t|=|a+d|>2\). Use **dynamical edge order** \(U_{x_{j+1},x_j}\);
reversing cyclic time converts from the earlier row-first path indexing.
For \(D_j=x_j-y_j\bmod N\), define \(L_tD=tD_j-D_{j-1}-D_{j+1}\) and
let \(r_j\in[-(N-1)/2,(N-1)/2]\) be its unique integer representative.
Take any integer lifts of \(D_j\). With the real periodic inverse define
\[
 q=D/N-L_t^{-1}(r/N)\pmod1,\qquad
 F_m=\ker(L_t:\mathbb T^m\longrightarrow\mathbb T^m).
\]
This is a canonical \(q\in F_m\) for **every** history; it is its unique
small-tube shadow when the word is clean as in the screening theorem.
Changing lifts of \(D\) does not change \(q\). Write \(G=|\det L_t|
=|\operatorname{tr}(B_t^m)-2|\), \(B_t=\begin{pmatrix}t&-1\\1&0\end{pmatrix}\).
The equality follows either by the roots of the cyclic shift or by the
bijection of the respective torus kernels from the two initial values.
Then \(\#F_m=G\).

## 1. Which difference shadows have a genuinely periodic phase-space lift?

The exact Weyl label action in this convention is, up to scalar phases,
\(M W_N(l,k) M^*=W_N(R(l,k))\) for
\[
 R=\begin{pmatrix}a&-b\\-c&d\end{pmatrix}.
\]
Indeed \(M W(l,k)/M\) has linear coefficients
\((l/b,k-al/b)\), while \(W(l',k')M/M\) has
\((k'+dl'/b,-l'/b)\), giving exactly the displayed \(R\).
The position-pair map \((q,p)\mapsto(q,aq-bp)\) intertwines \(R\)
with the second-order time shift and has finite deck group
\(\{(0,\ell/b):\ell\in\mathbb Z_{|b|}\}\) on the real torus.
The action of \(R\) on this group is \(\ell\mapsto d\ell\).
Put
\[
 h_m=\gcd(|b|,d^m-1).
\]
Lifting a periodic \(q\) to \(z\in\mathbb T^2\) gives
\(R^m z-z=(0,\kappa/b)\) for some \(\kappa\bmod |b|\).
A change of lift adds \((d^m-1)\ell\); the intrinsic obstruction is
\(\bar\kappa(q)\in\mathbb Z_{h_m}\). A periodic phase-space lift exists
exactly at \(\bar\kappa=0\). The map \(F_m\to\mathbb Z_{h_m}\) is a
surjective homomorphism: for each deck vector solve
\((R^m-I)z=(0,\kappa/b)\) on the real torus, possible by hyperbolicity;
its projection is a periodic difference word. Hence each obstruction
has exactly \(G/h_m\) shadow centers. This is a geometric count, not
a mass fraction of quantum interference.

There is an exact **grid-force test** for this obstruction:
\[
       \boxed{\quad\bar\kappa(q)
           =N^{-1}\sum_{j=1}^m d^{m-j}r_j\pmod{h_m}.\quad}         \tag{1}
\]
For \(h_m=1\) this just denotes the trivial obstruction. To prove it,
take the real cyclic representatives \(Q=D/N-L_t^{-1}(r/N)\).
Then \(w_j=(L_tQ)_j=((L_tD)_j-r_j)/N\) is an integer. A possible
momentum lift at \(j\) is \(p_j=(aQ_j-Q_{j+1}+\ell_j)/b\).
Propagation from \(j\) to \(j+1\) gives
\(\ell_{j+1}=d\ell_j-w_{j+1}\pmod{|b|}\).
Consequently \(\bar\kappa=-\sum_jd^{m-j}w_j\bmod h_m\).
Now \(d\) is a unit modulo \(|b|\) and \(d+d^{-1}=a+d=t\bmod |b|\).
The cyclic weights \(v_j=d^{m-j}\) therefore belong to \(\ker L_t\bmod h_m\);
periodicity uses \(d^m=1\bmod h_m\). Their pairing with \(L_tD\) vanishes,
giving (1). In particular all grid histories over a single modular force
tuple have the same deck type, and at \(r=0\) it is trivial.

For the literal kernel take \(a=d=3,b=-4,c=-2\), so
\(R=\begin{pmatrix}3&4\\2&3\end{pmatrix}\). The obstruction is force-sum
parity at odd \(m\), and \(N^{-1}\sum_j(-1)^{m-j}r_j\bmod4\) at even
\(m\). The earlier \(+4u\) native definition of \(\nu\) is \(-L_tD\);
when its centered representatives are used the latter formula changes
sign, as it must. Half the possible centers at odd \(m\), and three
quarters at even \(m\), therefore do not admit an \(m\)-periodic lift.
The [alias theorem](physical_native_nonliftable_shadow_suppression.md)
shows what happens to their *signed quantum contribution*, a separate fact.

## 2. A moving, rounded Weyl gauge, including the terminal twist

Fix a center \(q\), choose any phase-space lift \(z_0\) and set
\(z_j=R^jz_0\). Round each component of \(-Nz_j\) on the modular grid
to the nearest integer to obtain \(g_j=(l_j,k_j)\in(\mathbb Z/N)^2\),
with a fixed deterministic tie rule on the circle. Equivalently
\(e_j=g_j/N+z_j\pmod1\) has a real representative of sup norm
\(\le1/(2N)\). Define \(W_j=W_N(l_j,k_j)\). The exact moving-frame edge is
\[
  \widetilde U_j=W_{j+1}^* U W_j
   = \eta_j [W_{j+1}^*\exp(iN\tau A)W_{j+1}]
       W_N(Rg_j-g_{j+1})M,\qquad |\eta_j|=1.                     \tag{2}
\]
All scalars in this identity are fixed by the native Weyl operators
as written; they must not be discarded in a one-color interference
calculation. Every residual Weyl jump \(Rg_j-g_{j+1}\) has a representative
of sup norm \(\le(\|R\|_\infty+1)/2\), because it is \(N(Re_j-e_{j+1})\)
modulo \(N\). Conjugating the kick only gives unimodular phases to its
Weyl coefficients, preserving their absolute analytic norm.
Since \(q_m=q_0\) one has \(l_m=l_0\) with consistent rounding.
Telescoping gives the exact terminal factor \(W_0^*W_m\) multiplying the
new product in its trace. It is an exact unimodular scalar times a
**diagonal** Weyl character; its vertical index is the rounded deck
displacement, \(k_m-k_0=-N\kappa/b+O(1)\pmod N\). It may be of order
\(N\), not an additional small jump. If \(\bar\kappa=0\) choose a
periodic phase lift, so \(g_m=g_0\) and the seam is the identity.

This changes a selected **positive** path from \(x_j\) to
\(x'_j=x_j+l_j\); the negative path is unshifted. This sign follows
from the actual kernel of \(W_{j+1}^* U W_j\), which is \(U\) at
\((x'_{j+1}-l_{j+1},x'_j-l_j)\) times its Weyl phases. For the class
with clean shadow \(q\), set \(\sigma_j=(l_j/N+q_j)_{\rm small}\).
Then \(w_j=(x'_j-y_j)/N-\sigma_j\pmod1\) is in a tube about zero.
More precisely choose the representative in \([-1/2,1/2)\).
For \(\delta\) in the uniqueness range and \(\delta/(|t|-2)<1/2\),
the transformed clean class is exactly \(\|L_t w\|_\infty<\delta\)
with the norm now in the **real** periodic space. One direction is
\(w=L_t^{-1}(r/N)\); conversely a real bound implies the same small
solution by the inverse inequality, hence the originally claimed shadow.
With the terminal phase kept, (2) reexpresses the signed subtotal of
this class as a near-diagonal constrained two-kick echo. It neither
proves positivity nor gives its size. Partition into the clean classes
is exact and the shared screening error is paid only once, not once
per center.

This concerns periodic **differences of coordinate paths**, not the
noncentral Bloch fibres or the two externally inserted marks in
[the earlier pair-law equivalence](physical_full_pair_equivalence_two_primitive_marks_20261209.md).
It does not assume their identities or identify these amplitudes with
classical winding-autocorrelation coefficients.
