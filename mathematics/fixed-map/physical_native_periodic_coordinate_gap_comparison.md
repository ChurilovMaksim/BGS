# A periodic comparison with both coordinate gaps (BGS-TRACE-729)

Independently checked scoped proof. Not a counterexample to the literal fixed-kick map.
All quantities below use the position basis of
[the original definitions, §1](../../record/remaining_breakthrough_task_20261021.md). Write
\(e(x)=e^{2\pi ix}\), \(e_N(k)=e(k/N)\), \(X=T_N(1,0)\), and
\[
 T_N(a,b)u(x)=e_N(b(x+\bar2 a))u(x+a),\qquad
 M_{xy}=N^{-1/2} e_N(-\bar8(3x^2-2xy+3y^2)).
\]
Bars on integers denote modular inverses. Use \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\).
For a unitary \(U\) put \(P_{xy}=|U_{xy}|^2\),
\(B_{xy}=U_{xy}\overline{U_{yx}}\), \(J_{xy}=1/N\).
Put \(\rho=1+\sqrt2\), \(\lambda=\rho^2\).

## C1. Strict exponential trace base, nevertheless a logarithmic band

Let \(\rho^p=h_p+v_p\sqrt2\). For any odd p, odd \(N\mid h_p\), and
positive m, \(d=\gcd(m,p)\),
\[
                  |\operatorname{Tr}M^m|=\gcd(N,h_d).                \tag{C1}
\]
Indeed \(A_0=\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)\),
\(S=A_0^2\), \(S^d-I=2h_d A_0^d\) at odd d by the two eigenvalues
\(\rho,-1/\rho\). Hence \(S^p=I\bmod N\); Bézout identifies the fixed
vectors of \(S^m\) with those of \(S^d\), numbering \(\gcd(N,h_d)^2\).
Direct substitution gives \(M T_N(v)M^*=T_N(Sv)\); the Weyl basis
therefore gives that count as the trace of conjugation by \(M^m\), i.e.
\(|\operatorname{Tr}M^m|^2\). This is also the argument of TRACE-376,
TRACE-380, with reduction modulo a divisor.

For the comparison take p=3r, r odd tending to infinity with \(3\nmid r\), and
\[
                 N=h_{3r}/h_r=4h_r^2+3.
\]
Here \(h_{3r}=4h_r^3+3h_r\) by the odd-power formula. For odd \(j\mid r\),
\(h_j\mid h_r\) by expansion of \((h_j+v_j\sqrt2)^{r/j}\). If \(3\nmid d\)
then \(\gcd(N,h_d)\le3\). If \(d=3j\), \(j\mid r\), then
\(\gcd(N,h_d)\le3(4h_j^2+3)\ll\rho^{2d/3}\). Thus every conjugate
\(U=V M V^*\) has, uniformly for **all** positive m along this family,
\[
 |\operatorname{Tr}U^m|\le C(\rho^{2/3})^m,\qquad
 |z_m|:=|\operatorname{tr}_N U^m|=
 \begin{cases}1&p\mid m,\\O(N^{-2/3})&p\nmid m.\end{cases}
\]
For the latter bound, proper divisors \(d\le p/3\), and \(N\asymp\rho^{2p/3}\).
The base is strictly less than \(\sqrt\lambda\); this reproduces the
*shape* of TRACE-113, not a numerically specified base for the true map.

Write \(f(x)=16(1-4|x|)_+^2\), \(W=\sum_j f(j/N)\),
\(\mathcal V=\sum_m f(m/N-3/2)|z_m|^2\). By bounded variation the sum
of f on the p-progression is \(8N/(3p)+O(1)\), independent of offset
(apply a Riemann sum on cells of width p/N; the sum of oscillations
is at most the variation). Hence
\[
 p\mathcal V/W\to1,\qquad \mathcal V\sim
            (16/9)\log(\rho)\,N/\log N.                              \tag{C2}
\]
For the simpler bare comparison at \(N=h_p\), all odd \(p\to\infty\),
(C1) directly gives the same conclusion with constant
\((8/3)\log\rho\), but no strict base. Neither statement concerns the
asymptotic band at the literal kick.

## C2. Coordinate gaps without losing the periodic spectrum

Fix \(t=1/5\). For an integer k put
\(V=\exp(it(X^{4k}+X^{-4k}))\), \(U=VMV^*\).
Let \(\exp(it(z+z^{-1}))=\sum_{u\in\mathbb Z} c_u z^u\); \(c_{-u}=c_u\).
Expanding the two shifts (reindexing both signs), the entry ratio is
\[
 R_{xy}=U_{xy}/M_{xy}=
 \sum_{u,v} c_u\bar c_v
 e_N(k[(3u-v)x+(3v-u)y]+k^2[-6u^2+4uv-6v^2]).                       \tag{C3}
\]
Consequently its absolute Fourier norm on the grid is at most \(e^{4t}\),
uniformly in N,k. For **k=1**, replacing \(x/N,y/N\) by continuous
variables on the torus gives an entire extension with Wiener norm weighted
by \(\exp(2\pi\delta(|a|+|b|))\) bounded by
\(\exp(4t e^{8\pi\delta})\) for every fixed \(\delta>0\): use
\(|3u-v|+|3v-u|\le4(|u|+|v|)\) in the two absolutely convergent
exponentials. The extension converges in every such norm, with error
\(O_{\delta,t}(1/N)\) by the quadratic moment of this series, to
\[
 L(s,w)=\exp(2it G(s,w)),\qquad
 G(s,w)=\cos(2\pi(3s-w))-\cos(2\pi(3w-s)).
\]
Thus \(\|P-J\|\to0\) and B tends in norm, after the step-function
embedding, to the integral operator with kernel \(\exp(4itG)\).
Indeed its step kernel is \(N B_{xy}\), converging uniformly, and the
nonzero operator norms agree under the isometric normalized grid
embedding. The limit has Hilbert--Schmidt norm 1 and rank greater than
one. Rank one would imply all rectangular minors vanish, also at
vertices with a zero coordinate by continuity. Since \(G(0,0)=0\) and
\(4t\cdot6<2\pi\), this forces \(G(s,w)=G(s,0)+G(0,w)\), impossible
by the mixed Fourier modes. Hence \(\limsup\|B\|<1\). This comparison
already has both coordinate gaps **and** analytic ratio control.

## C3. Exact inheritance of the nonlinear histogram estimates

For the unmodified trace polynomial
\(|\operatorname{Tr}((D_\xi U)^m)|^2=\sum_e F_m(e)\xi^e\)
write \(n_d=\#\{j:e_j=d\}\) for nonzero d, \(S_m(n)=\sum_{n(e)=n}F_m(e)\),
\(q=n_1+n_{-1}\), \(L_{\rm ex}=\sum_{|d|\ge2}(|d|-1)n_d\).
For (C3), even with varying k, both **TRACE-469 (3a)** and
**TRACE-475 (1)** hold verbatim with comparison constants:
\[
 \sum_{L_{\rm ex}\ge\max(1,\lceil K_\gamma m/\log N\rceil)}
       |S_m(n)|\le Ce^{-c_\gamma m}\quad(m\to\infty,\ m\le N^\gamma,\
                  0<\gamma<1/30),
\]
\[
 \sum_{L_{\rm ex}\ge2q/3+1}|S_m(n)|
       \le C m(Cm)^{9/2}/\sqrt N\quad(m\ge2,\ (Cm)^{12}/N\le1/2).
\]
Here are the model-dependent checks, in place of extending a continuous
contour to arbitrary high-frequency weights.

* For any n pure/selected free variables in the one-step joint saddle of
  TRACE-475, the unmodulated product of M entries and their conjugates has
  a quadratic phase with **integer** matrix \(H=4H_0\) of the bare
  Hessian, in the convention \(e_N(\bar8 z^tHz+\text{linear}+\text{constant})\).
  The pure blocks are \(\pm(3D_0-A)\) with incidence counts \(n_i\) on
  \(D_0\) and with loops counted twice in adjacency A. Their definite
  signs and invertibility follow by diagonal dominance. In units \(H_0\)
  the selected blocks are \(\pm1/4\) swaps. For a pure positive block
  \(P_0=(3D_0-A)/4\) and unsigned coupling \(C_0=A_{ps}/4\),
  \(P_0^{-1}\ge0\) entrywise and \(P_0^{-1} C_0{\bf1}\le{\bf1}/3\)
  by row counts. The two opposite Schur corrections are positive
  semidefinite before subtraction, of norms at most 1/12 and 1/6 by
  the remaining one and two incidences per selected column. Their
  difference has norm at most 1/6; the Schur complement has smallest
  singular value at least 1/12. Thus \(\det H\ne0\). The pure-only
  version covers TRACE-469 and all uncompressed single-sign paths.
* A complete quadratic sum, with **any** linear modulation, has squared
  modulus at most \(N^n|\ker(H\bmod N)|\le N^n|\det H|\). Difference
  the two variables and sum the remaining linear character; 4 is a
  unit. Smith normal form gives the second inequality without primality.
  Hadamard gives \(|\det H|\le\prod_{\rm pure}(4 n_i)\,C^{2\nu}\)
  for \(\nu\) selected pairs, at cost \(C^{O(f+D+\nu)}\) since
  \(\sum_{\rm pure}n_i=2(f+D_{\rm pure})\). Here f counts singleton
  slots and D exceptional slots as in the two source proofs. Expanding
  (C3) at affected genuine edges only adds linear characters at that
  same exponential cost. Thus the original \(N^{n/2}\) gain over
  trivial summation is retained, with no row-count or hidden alias loss.
  For an open a-step power there are \(a-1\) pure internal variables,
  and for a closed trace a pure variables, giving
  \(\max|(U^a)_{xy}|\le C^a/\sqrt N,\ |\operatorname{Tr}U^a|\le C^a\)
  even with slot-wise linear characters.
* Common, untouched corridors are never expanded into Fourier weights.
  They cost the same substochastic \(P,P^t,|B|\), each entry \(O(1/N)\)
  by (C3). In TRACE-469 only \(O(1+E+f+d)\) noncommon steps incur
  constants, using its defect rank E and number d of missing edges;
  the alternate compression uses genuine unitarity, arbitrary powers
  as just bounded and the same common corridors. In TRACE-475 the
  affected pure/selected incidences cost \(O(f+D+\nu)\) steps;
  \(d\le D/2+b+12\nu,\ b\le f\) for large ordinary-pair count, and
  bounded ordinary count is covered by the pure saddle. All remaining
  partitions, marker radii, preload counts, rank support and Cauchy
  estimates are unchanged. Strict P/B gaps enter only the base terms,
  absent for \(L_{\rm ex}\ge1\). Thus the two stated inequalities
  require no extra hypothesis, even at k varying with N.

Consequently any [W4--W10 argument](physical_native_plateau_mixed_alternations.md) using these two cuts, unitarity and
first-return energy alone also applies here. In every polynomial dyadic block \(N^\sigma\le M/2<M\le N^\gamma\) in its allowed range the comparison has
\(\asymp M/\log N\) exact unit peaks, so if \(h\log N=o(M)\) the
\(O_{r_0}(h)\) dyadic exceptions cannot absorb them. With \(r_0\ge2\) fixed and
\(\gamma<\min(1/30,1/(r_0+2))\), the same mixed \(D_h\)-bins must
therefore have both signed variations \(\gg_{r_0}N^2(\log N)^{r_0}\)
on that many clocks. An upper bound contradicting this cannot follow
from the listed hypotheses alone, even adding C1's strict base and
both coordinate gaps. This does not exclude using stronger physical
information or prove *any* large peak at the literal kick.

## C4. Translating the comparison does not fix a column atom

For the fixed literal number \(\tau=10^{-80}\), let
\(s_N=\lceil 3\tau N\rceil\) and translate the \(k=1\) comparison by
\(X^{s_N}\), i.e. conjugate \(U\) by this position shift. The entries
are \(U_{x+s_N,y+s_N}\). Both coordinate gaps are unchanged by this
common row and column permutation, and exact conjugation preserves
(C1)--(C2). The ratio in (C3) undergoes the same translation and
multiplication by
\(e_N(-\bar2 s_N(x+y+s_N))\); this follows by subtracting the two
bare quadratic exponents. The unweighted Fourier norm is unchanged.
The proof of C3, which allows arbitrary character shifts on the
affected edges, therefore still applies.

Let \(p_N(j)=\sum_{a+3b=j}|d_{a,b}|^2\) for the ratio Fourier
coefficients. The preceding multiplication translates the vertical
index by \(-2s_N\). Before translation, the fixed weighted Fourier
bound of C2 gives exponentially small mass when \(|j|_N\ge\tau N\),
since any integer pair folding there has \(|a|+|b|\ge\tau N/3\).
Thus the translated comparison has mass tending exponentially to one
in \(\{\tau N<|j|_N<45\tau N\}\), as well as a nonzero limiting
commutator with \(X\) for its residual, although it still has
macroscopic trace peaks. Neither a large annular mass nor nonzero
commutator alone prevents these recurrences.

What does distinguish both comparisons from the original kick is the
proved column estimate [TRACE-728](physical_native_weyl_column_morse.md):
a sequence with bounded ratio \(\ell^1\) norm and squared Fourier
norm one necessarily has one column of mass bounded below, whereas
every literal column tends to zero. This condition is a concrete
one-step discriminator, not a sufficient hypothesis for a two-point
or factorial limit. No upper bound on the literal mixed subtotal is
deduced from this comparison.
