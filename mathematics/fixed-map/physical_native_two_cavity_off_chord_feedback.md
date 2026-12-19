# Large off-chord feedback for two near-full physical cavities

**BGS-TRACE-851.** Use the literal fixed-strength
zero-character \(U=U_N\) on the odd dimensions admitted by the fixed-power
flatness and position-offset bounds; in particular this includes \(41^n\).
Let \(Q_1,Q_2\) be coordinate projections and \(D_1,D_2\) diagonal
unitaries. Put \(B_i=Q_iD_iUQ_i\) as contractions on the full position
space, and let
\[
 h=\max\{1,\ \sum_{i=1}^2(2\,\mathrm{codim}Q_i+
                   \#\{j:(D_i)_{jj}\ne1\})\}=o(N).
\]
Write \(T=B_1\otimes\overline{B_2}\) and identify the doubled space with
matrix units \(E_{xy}\). Let \(P_a\) project to the position chord
\(x-y=a\bmod N\), with centered \(|a|_N\); \(C_a=P_aTP_a|_{P_a}\).
Let \(\Pi\) project to the rank-\(N\) space spanned by the rank-one
spectral projectors of any chosen orthonormal eigenbasis of the unmodified
\(U\). This is a stationary subspace of \(U\otimes\overline U\);
when the spectrum is simple it is the entire stationary subspace.

For fixed \(s>0\), use \(r=\exp(-s/N)\). If
\[
 0\le A_N=o(\log N),
\]
then for \(\sigma\in\{0,1\}\) there is \(c_s>0\), independent of the
two cavities and of \(A_N\), such that
\[
 \sum_{|a|_N>A_N}\int_0^{2\pi}
 \left\|
 P_a[(I-zT)^{-1}-I]P_a
  -[(I_{P_a}-z C_a)^{-1}-I_{P_a}]
  -\sigma\frac{z}{1-z}P_a\Pi P_a
 \right\|_F^2\frac{d\theta}{2\pi}
   \ \ge\ c_s\,\frac{N^2}{h},\qquad z=r e^{i\theta}.
\]
Inside a \(P_a\) block operators are interpreted on that subspace.
The difference of the first two terms is the off-chord Schur feedback
in the projected *resolvent*, not the unweighted Schur self-energy:
eliminate \(I-P_a\) from \(I-zT\) before inverting. Excluding offsets
restricts the observed blocks only, not the offsets visited internally.
Both resolvent denominators are invertible for \(|z|<1\). In particular,
small-shift clustering and the stationary eigenbasis diagonal do not
explain the whole lower bound. It is a positive squared-resolvent norm,
not a signed Heisenberg-band contribution.

## 1. Common intensity and a finite time band

For ordinary Frobenius norm \(\|\cdot\|_F\), rank telescoping gives
\[
 \|B_i^m-U^m\|_F\le 2\sqrt{m h_i},\quad
 h_i=2\mathrm{codim}Q_i+\#\{j:(D_i)_{jj}\ne1\}.
\]
Indeed the one-step difference has rank at most \(h_i\);
the telescoped rank is at most \(m h_i\), and the difference has operator
norm at most 2. By Cauchy, the entrywise intensity difference has
\(\ell^1\) norm at most \(4\sqrt{m h_iN}\).
Put
\[
 q_m(x,y)=\min\{|U^m_{xy}|^2,|(B_1^m)_{xy}|^2,|(B_2^m)_{xy}|^2\},
 \qquad
 I_m=\sum_{x,y}|U^m_{xy}|^4 .
\]
Then \(\sum q_m\ge N-4\sqrt{2mhN}\).
The energy of each block of \(T^m\) is at least
\(Z_{m,a}=\sum_{x,y}q_m(x+a,y+a)q_m(x,y)\).
Translated Cauchy gives \(Z_{m,a}\le I_m\). Summing over \(a\),
\[
 \sum_a Z_{m,a}
     =\sum_\delta\Big(\sum_x q_m(x,x-\delta)\Big)^2
     \ge \frac{(\sum q_m)^2}{N}.
\]
Thus for \(M=\lfloor10^{-4}N/h\rfloor\) and \(m\le M\) the aggregate is
at least \(.8836 N\). We will use the integer window
\(\lceil M/2\rceil\le m\le M\); it has length \(L\asymp N/h\) and
the same bound at every time. For fixed \(h\) this is a fixed positive
fraction of the Heisenberg scale, not the canonical post-Heisenberg window.

## 2. Removing a growing window of offsets

Let \(W=\operatorname{Ad}(U)\) and \(F_j=W^jP_0W^{-j}\) for integer \(j\).
Then \(\mathrm{Tr}(F_iF_j)=I_{i-j}\).
The maintained fixed-power plane-comb estimate
\(\max_{x,y}|U^q_{xy}|\le C_0^q/\sqrt N\) gives
\(I_q\le C_0^{2|q|}\) for \(q\ne0\) (use adjoints at negative powers).
For \(S_K=\sum_{j=0}^{K-1}F_j\), denote its range projection by \(E_K\).
Using \(\mathrm{rank}(S_K)\le KN\) and
\(\mathrm{Tr}(S_K E_K)=\mathrm{Tr} S_K=KN\),
\[
 \|S_K-E_K\|_F^2
   =\mathrm{Tr}S_K^2-2KN+\mathrm{rank}(S_K)
   \le K^2 C_0^{2K}.
\]
For every integer \(\ell\), therefore,
\(\sum_{j<K} I_{\ell-j}=\mathrm{Tr}(F_\ell S_K)
 \le N+K C_0^K\sqrt N\).
Tile the window of length \(L\) by blocks of length \(K\) and one
remainder to which the same estimate with its shorter length applies.
Let \(C_0\ge2\) and \(K_0=\lfloor\log N/(4\log C_0)\rfloor\).
If \(M\le K_0\), direct fixed-power flatness gives \(I_m/N\le N^{-1/2}\)
throughout this window. Otherwise \(L\ge K_0/2\); take \(K=\min(L,K_0)\).
The frame estimate with its remainder gives mean \(I_m/N=O(1/\log N)\)
on the window. Thus the logarithmic mean bound is uniform for all \(h=o(N)\).
There are at most \(2A_N+1\) omitted offsets. Consequently
\[
 \sum_{\lceil M/2\rceil\le m\le M}\sum_{|a|_N>A_N}
          \|P_aT^mP_a\|_F^2\ \ge\ (.8836-o(1))LN .
\]
This does not extend entrywise flatness to any power of order \(N/h\);
it is a time-averaged frame bound derived from short powers only.

## 3. Removing the stationary component and direct returns

Put \(L_a=P_a\Pi P_a\) and \(\rho_a=\|P_a W P_a\|\).
For any unit stationary matrix \(X\) let \(d=\|P_aX\|\). By inserting
\(I=P_a+(I-P_a)\) in \(WX=X\),
\[
 d^2 \le \rho_a d^2+d\sqrt{1-d^2},
 \qquad
 \|L_a\|\le [1+(1-\rho_a)^2]^{-1}.
\]
The prior position-shift estimate gives \(\rho_a\to0\)
uniformly for growing \(|a|_N\).
For each fixed finite set of offsets,
\(\sum\mathrm{Tr}L_a=o(N)\): if \(U\psi_i=\lambda_i\psi_i\),
then
\(\mathrm{Tr}L_a=\sum_{i,j}|\psi_i(j+a)|^2|\psi_i(j)|^2
 \le N\max_{i,j}|\psi_i(j)|^2\).
A Fejér test of order \(K\) on the coordinate spectral measure bounds this
maximum by \(1/(K+1)+O_K(N^{-1/2})\); this uses the same fixed short powers
with \(K\) fixed first. Let \(N\to\infty\), then \(K\to\infty\).
Since \(L_a\) is positive and \(\sum_a \mathrm{Tr}L_a=N\),
\[
  \sum_a\|L_a\|_F^2\le(1/2+o(1))N .
\]
On the finite time window in §2 use the triangle inequality in the direct
sum of all exterior blocks and all the window times. Subtracting \(\sigma
L_a\) at each time still leaves norm at least \(c\sqrt{LN}\) for an
absolute \(c>0\). The radial factor is bounded below there by
\(e^{-s/10000}\).

Finally, \(\|C_a\|_F=O(1)\) by one-step position flatness, and the old
large-shift bound makes \(\|C_a\|\le1/2\) outside finitely many offsets
independent of \(N\). The same estimates hold with the cavity cuts and
left row phases because each such matrix is just the original chord block
multiplied by coordinate-diagonal contractions on the two ends.
Consequently
\(\sum_a\sum_{m\ge1}r^{2m}\|C_a^m\|_F^2=O_s(N)\):
at the exceptional finitely many offsets use operator norm at most one
and the Frobenius bound. Since \(L\to\infty\), another triangle inequality
in radial \(H^2\), using Parseval, proves the theorem.

## 4. The signed exterior feedback trace of the uncompressed map

For \(B_1=B_2=U\) the signed trace of the genuine exterior feedback is
exactly the remaining canonical comparison up to \(o(1)\). This fact
identifies the signed target but does not estimate it. In this paragraph
use \(C_a=P_a W P_a\), \(W=\operatorname{Ad}(U)\), and let
\(w(t)=16(1-4|t-3/2|)_+^2\),
\(V_N=N^{-2}\sum_m w(m/N)|\mathrm{Tr}U^m|^2\) as in
[TRACE-850](physical_native_port_occupation_compensation.md).
Since \(W^m\) has trace \(|\mathrm{Tr}U^m|^2\) and
\(\sum_a\mathrm{Tr} L_a=N\),
\[
 \frac1{N^2}\sum_m w(m/N)\sum_{|a|_N>A_N}
       \mathrm{Tr}\big(P_aW^mP_a-L_a-C_a^m\big)
  =V_N-\frac83+o(1),\qquad A_N=o(\log N).
\]
Indeed \(|\mathrm{Tr}(P_aW^mP_a)|\le\sum_x|(U^m)_{xx}|^2\).
The block mean of that sum is \(O(N/\log N)\) by TRACE-433, and
\(\mathrm{Tr} L_a\le N\max_{i,x}|\psi_i(x)|^2=O(N/\log N)\).
This bounds the omitted offsets in the normalized band by \(o(1)\).
For a direct return,
\(|\mathrm{Tr} C_a^m|\le\|C_a\|_F^2\|C_a\|^{m-2}\) for \(m\ge2\).
The same finite-exception/large-shift split of §3 therefore bounds the
all-offset direct sum by \(O(1)+O(N2^{-m})\) per time, with normalized
band \(O(N^{-1})\). Finally \(N^{-1}\sum_m w(m/N)\to8/3\).
Neither this trace identity nor the positive radial norm lower gives the
sign of the signed sum.

## 5. A distant signed quadratic coefficient is still the whole comparison

The norm obstruction is not an estimate of a signed trace. There is a
precise distinction already at quadratic order in two position strips.
Let \(X_x=E_{xx}\otimes I\), \(Y_y=I\otimes\overline{E_{yy}}\), and
\(R'(\zeta)=(I-\zeta(W-\Pi))^{-1}\). Put
\(u_x(k)=(U^k)_{xx}\) and \(S_{xy}=\sum_i|\psi_i(x)|^2|\psi_i(y)|^2\).
Then for \(k\ge2\),
\[
 [\zeta^k]\mathrm{Tr}\big[X_x(R'-I)Y_y(R'-I)X_x\big]
    =(k-1)\big[u_x(k)\overline{u_y(k)}-S_{xy}\big].
\]
In fact the two positive-time coefficients \(W^m-\Pi,W^n-\Pi\)
yield \(u_x(m+n)\overline{u_y(m+n)}\) for the term with no \(\Pi\).
Each mixed term and the term with two \(\Pi\)'s is \(S_{xy}\).
For example, the \((x,i),(j,y)\) matrix element of \(W^m\) is
\((U^m)_{xj}\overline{(U^m)_{iy}}\); contracting with a rank-one
eigenbasis summand of \(\Pi\) separately in \(i,j\) gives the product
\(|\psi_\ell(x)|^2|\psi_\ell(y)|^2\), since the eigenphases cancel.
For two \(\Pi\)'s both strip compressions are diagonal in that basis.

Summing in \(x,y\) gives \(|\mathrm{Tr}U^k|^2-N\) after division by
\(k-1\). On the same canonical weighted band, one can also omit every
\(|x-y|_N\le A_N=o(\log N)\) with error \(o(1)\) after normalization by
\(N^{-2}\). Indeed by translated Cauchy, the \(u\)-term at each offset
is bounded in absolute value by \(\sum_x |u_x(k)|^2\), whose band
mean is \(O(N/\log N)\) by
[TRACE-433](physical_native_coordinate_single_state_bridge.md).
For the stationary term each offset has mass at most
\(\sum_x S_{xx}\le N\max_{i,x}|\psi_i(x)|^2=O(N/\log N)\), by the
same result (or the positive Fejér test at a sufficiently small multiple
of \(\log N\)).
Since the canonical squared tent has integral \(8/3\), the exterior
quadratic sum with weight \(N^{-2}w(k/N)/(k-1)\) is
\(V_N-8/3+o(1)\). It is therefore not a small error merely because the
two position labels are far apart. TRACE-751 already established
hard position-offset removal in a different, site-marked primitive
expansion; the point here is the exact stationary-stripped strip
quadratic identity for the literal doubled resolvent.

This does **not** evaluate the full alternating strip determinant.
Even if \(\Pi\) is not removed, deleting the common intersection
\(O_{xy}=X_xY_y\) inside the quadratic trace produces another global
correction: at each \(m,n\ge1\) direct expansion gives
\[
 \sum_{x,y}\mathrm{Tr}[(X_x-O_{xy})W^m(Y_y-O_{xy})W^n]
  =\left|\mathrm{Tr}U^{m+n}-\sum_x u_x(m)u_x(n)\right|^2 .
\]
Thus removing nearby position offsets does not justify removing the
intersection in the exact Schur determinant, or discarding its higher
powers.

## Limitations and prior work

The proof uses the prior large-offset position-block estimate in
[TRACE-478](physical_native_bounded_integer_force_escape.md), equation (3),
with its detailed proof in [Sparse displacement clock words](physical_sparse_displacement_clock_words.md),
§1. The all-short-power entrywise bound is stated in [TRACE-433](physical_native_coordinate_single_state_bridge.md)
and proved in [Entrywise flatness for every fixed power by the plane comb](fixed_power_plane_comb_flatness.md).
The strict one-step gap for bounded nonzero mixed offsets is already
covered by [TRACE-483](physical_native_single_step_offset_entropy.md) and is
not needed here. A fixed number
of excluded chord offsets would already expose nonlocal feedback; the
frame argument is what allows an increasing number to be excluded without
losing the \(N^2/h\) scale. The displayed norm does not control the signed
finite differences of the two-cavity traces or the CUE/Sine₂ law.
