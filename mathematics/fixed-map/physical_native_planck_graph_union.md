# Direct smooth unions of physical Planck graph tubes

**BGS-TRACE-718.** Direct adaptive union removal on the actual geometric complement.

Use [the single-tube proof](physical_native_planck_graph_cancellation.md), G1–G7.

Here the previous argument gives a stronger direct deletion than a
sum of graph masks. Fix a smooth planar bump \(0\le\psi\le1\), equal to
one on the unit ball and zero outside radius two. Fix \(0<\epsilon<1/4\).
Take
\[
  L_*=(\log N)^{1/2-\epsilon},\quad r=L_*/\sqrt N,\quad
  J=\lfloor c_\epsilon\log\log N\rfloor,\quad D=2J
\]
with \(c_\epsilon>0\) sufficiently small. Put
\(\zeta_r(x)=\sum_{d\in\mathbb Z^2}\psi((x+d)/r)\).
Allow **one arbitrary center** \(z_{m,t}\in\mathbb T^2\) for each date
and clock. Define
\[
  \Phi_m(x,y)=\prod_{|t|\le D}
        \left(1-\zeta_r(x-F^t y-z_{m,t})\right).
\]
Then \(0\le\Phi_m\le1\) for all sufficiently large N and
\[
  \boxed{\quad
     \sum_{m\in I_N}|R_m[1-\Phi_m]|=O_\epsilon((\log N)^{-\epsilon}).
  \quad}                                                           \tag{G8}
\]
In particular at zero centers, also after symmetrization, this is a
smooth mask equal to one outside the union of the radius-\(2r\) graphs
and their transposes. Its support is contained in
\[
  \left\{(x,y):\min_{|i|,|j|\le J}d(F^i x,F^j y)>
                        (\log N)^{1/2-2\epsilon}/\sqrt N\right\},
\]
because \(8^J\le(\log N)^{\epsilon/2}\) and either orientation of a
closer pair lies strictly inside one of the removed tubes. Thus the
actual unscaled complementary contribution of the retained mask with
the canonical weights is \(V_N-8\gamma+O_\epsilon((\log N)^{-\epsilon})\).
This does not concern a discontinuous cutoff.

**Mixed packet bound.** For \(u\in P_w,\ v\in P_{w'}\), both packets
in the range of (G2), the same proof as (G6) gives
\[
 \begin{split}
 R_m[e(-u\cdot x)e(v\cdot y)]
  &=\overline{p_{m,f_u}}p_{m,f_v}
       -\frac{2H_k(1-|z_1|^2)}{N^2}\overline{c_N(f_u)}c_N(f_v)\\
  &\quad + O\big(N^{-2}\log N\langle w\rangle^p
                                        \langle w'\rangle^p\big).    \tag{G9}
 \end{split}
\]
Indeed use the two separate polynomial-mode lists with \(f=f_u\),
\(g=f_v\), both of modulus one. In (G7) use the individual integer
HS bounds of (G2) on the two slots. The only use of the lag relation
between the marks in (G6) was to set their p and c coefficients
equal and identify their norms. For the other packets the same
crude polynomial bound as in §4 applies in the two indices.

**Overlap support.** Denote the individual tube tests by \(Z_t\)
and write \(W_m=1-\Phi_m-\sum_t Z_t\). This function vanishes wherever
at most one tube is present. We have, for fixed integer \(a\ge0\),
\[
  |\operatorname{supp}W_m|\le 8^{O(1+D)} r^4,\qquad
  \|W_m\|_{C^a}\le 8^{O_a(1+D)} r^{-a}.                              \tag{G10}
\]
The derivative bound follows by the chain rule, the bounds
\(\|D^i F^{\pm t}\|\le C_i8^{i|t|}\) for \(i\ge1\), and the product
rule (undifferentiated factors are bounded by one).
For an overlap at \(t>t'\), set \(p=t-t',\ z=F^{t'}y\). Then
\(F^p z-z\) lies within \(4r\) of \(z_{m,t'}-z_{m,t}\) on the torus.
The map \(z\mapsto F^p z-z\) is a local diffeomorphism with uniformly
bounded inverse derivative, even at nonperiodic z. Indeed, to solve
\((DF^p(z)-I)v=e\), impose
\(v_{i+1}=DF(F^i z)v_i\) for \(0\le i<p-1\) and
\(v_0=DF(F^{p-1}z)v_{p-1}-e\).
On p-periodic vector sequences the inverse bound 20 for
\(v_{i+1}-Lv_i\) of (L9) and the uniform derivative perturbation
\(<10^{-20}\) give a unique solution with \(\max |v_i|\le40|e|\).
The map is a covering of absolute degree
\(|\det(L^p-I)|\le\lambda^p\) by compactness, constant orientation
and homotopy to \(L^p-I\). Change of variables now bounds the allowed
area in z, hence in y, by \(C\lambda^p r^2\). For each y the x area
is \(O(r^2)\). Sum over the pairs of dates to get (G10).

**Summation.** By (G10) and integration by parts, for every fixed
large a,
\[
 |\widehat W_m(-u,v)|\le
   8^{O_a(1+D)} r^4(1+r|u|)^{-a}(1+r|v|)^{-a}.
\]
In a packet the square root of the sum of squares of the u-weight
is at most \(C_a\sqrt N L_*^{-1}\langle w\rangle^{-a/2}\):
extract the packet decay and sum the remaining integrable weight
on the full lattice at spacing r. The same holds for the v-weight.
Thus after multiplying by \(r^4\), the two Cauchy costs together
are \(O(L_*^2/N)\) times packet decay. Apply (G9) and Cauchy in m.
The p term uses (G2) twice and costs
\(8^{O_a(1+D)} L_*^2/\log N\) after summing packets for a sufficiently
large fixed a. The c term costs \(8^{O_a(1+D)} L_*^2/N\) instead.
For the remainder, bound its matrix norm on each pair of packets by
the maximum entry times \(O(N)\); after the same two Cauchy costs and
O(N) clocks it costs \(8^{O_a(1+D)}L_*^2\log N/N\).
The packets outside the range of (G2) are negligible by increasing
the fixed a, since \(8^{O_a(1+D)}\) is only polylogarithmic.

For a single \(Z_t\), the Fourier coefficient in the graph difference
variable is \(r^2\widehat\psi(rv)\). Relative to the single-tube proof §4 this gives at most
a factor \(L_*^2\) in the estimates, with the same rapidly decreasing
packet suprema because \(L_*\ge1\). Hence the sum of all the individual
costs is \(O((1+D)L_*^2/\log N)\). Choose a first and then
\(c_\epsilon\) so that all losses \(8^{O_a(1+D)}\) are
\(O_\epsilon((\log N)^\epsilon)\), as well as meeting the stated
\(8^J\) bound. This proves (G8), uniformly even for clock-dependent
centers. The argument estimates the actual overlap correction, not
an unsigned error on an exponentially large set of root pairs.
