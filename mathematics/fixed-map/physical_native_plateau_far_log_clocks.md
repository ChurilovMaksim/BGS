# Quantitative nonlocal cancellation through logarithmically many dates

**BGS-TRACE-714.** Exact covariance permits separated cancellation tests through logarithmically growing lags.

This is a uniform strengthening of the smooth separated-window test
(F1)–(F4), **at the original fixed strength and zero character**.
Retain its notation \(R_N\), \(\gamma\), \(V_N\), \(G_N\), physical
midpoints \(x=HL^hX,\ y=HL^hY\) and \(F=HLH^{-1}\). The symbol T
below denotes \(L^{-t}\), not a scalar recurrence time. We do not
assume bounded spectral energies.

## L1. Quantitative statement

Let \(J,s\ge1\) be integers, possibly depending on N, with
\[
 D=2J,\quad q_a=a(2D+1)\quad(0\le a\le s),\qquad
 M=q_s+2D,\qquad B=8^M\longrightarrow\infty,\qquad B\le N^{1/32}.
                                                                    \tag{L1}
\]
There are smooth real symmetric masks \(0\le\Phi_N\le1\) and
smooth real \(f_N:\mathbb T^2\to[-1,1]\) of area mean zero such that
\[
 \begin{split}
 \operatorname{supp}\Phi_N&\subset
 \left\{\min_{|i|,|j|\le J}\operatorname{dist}(F^i x,F^j y)>
                              B^{-4}/4\right\},\\
 c_\Phi:=\iint\Phi_N&=(1-O(B^{-1}))/(1+1/s),\\
 R_N[\Phi_N]&\le c_\Phi\left[V_N-8\gamma-
                      (1-N^{-1/4})G_N(f_N)\right]+O(1/\log N).
 \end{split}                                                       \tag{L2}
\]
The constants are independent of J and s. The mask is a sum of
\(O((s+1)B^{16})\) nonnegative smooth tensor products supported
in the same separated set. Thus the finite minimum in (F4), now
over moving windows, is at most \(V_N-8\gamma+O(1/\log N)\).
There is no assertion of a single fixed rectangle for growing J.

* Given \(0<\epsilon<1\), fix \(s\ge2/\epsilon\) and take
\[
  J=\left\lfloor\frac{(\log_8 X)/32-s}{4(s+1)}\right\rfloor .
\]
Then \(c_\Phi\ge1-\epsilon\) eventually. With \(X=N\) this gives
\(J\asymp_\epsilon\log N\) and separation at least \(N^{-1/8}/4\).
With \(X=\log N\) it gives \(J\asymp_\epsilon\log\log N\) and
separation at least \((\log N)^{-1/8}/4\).
* One may instead take \(J=s=\lfloor\sqrt{(\log_8 N)/256}\rfloor\)
for large N. Then \(c_\Phi\to1\), so if \(V_N\to8/3\), necessarily
\(\limsup R_N[\Phi_N]\le8/3-8\gamma<0\).

These are constraints on a signed complementary sum with nonnegative
smooth masks, not a proof of the scalar CUE value. In particular,
if one dismissed all the indicated far tests at a chosen scale as
\(o(1)\), the actual scalar would have \(\liminf V_N\ge8\gamma\).

## L2. Covariance before taking an ordinary-symbol approximation

For an area observable a define \(a^\flat=a\circ H\).
Keep the *exact* interaction quantization
\(\mathbf C_N,C_N,c_N,p_{m,\cdot}\) of (K1)–(K3). On the integer
cover, for the automorphism \(\mathscr U={\rm Ad}_{\mathcal U}\),
\[
 \mathbf C_N(g\circ L^q)=\mathscr U^{-q}\mathbf C_N(g),\qquad
 c_N(g\circ L^q)=c_N(g),\qquad
 p_{m,g\circ L^q}=p_{m,g}                                         \tag{L3}
\]
for all integers q and all \(g\in\mathcal A_{1/10}\).
For clarity, the exact product covariance in (J1)–(J3) holds on
the integer algebra of J10: the identities
\(D_v=(-1)^{v_1v_2}E_v,\ {\rm Ad}_{\mathcal M}D_v=D_{Tv}\) and
\(\kappa(\theta+v)=D_v\kappa(\theta)D_{-v}\) hold there as well,
the middle identity by \(T\equiv I\bmod2\). For \(b=-J_0\ell\)
with \(J_0(x_1,x_2)=(x_2,-x_1)\), changing b to Tb changes
\(\ell\) to \(L\ell\). The (J2) profiles for \(d=-b\) and \(Td\)
are related by \(\theta'_t=\theta_{t+1}+d{\bf1}_{t=-1}\).
In the product (J3) the exceptional factors are
\(X'_{-1}=D_d X_0,\ X'_0=X_1\mathscr U(D_{-d})\); they telescope.
Thus \(\boldsymbol B_{N,L\ell}=\mathscr U\boldsymbol B_{N,\ell}\).
The mixed scalar \(\Omega_b\) in J8 is also unchanged:
its parity factor is invariant and the two arguments of its
symplectic form are \(-P_s d,P_u d\), both acted on by T.
Hence (L3) follows on modes since \(L^t=T^{-1}\), then by norm
convergence. Use the invariant integer trace of J10 and, at zero
character, commutation of \(U^k A\) with U. In particular there
is **no accumulating Egorov error in q**.

We record explicit norm estimates for using (K2). For
\(\sigma=1/10\),
\[
 \|e(v\cdot H)\|_{\mathcal A_\sigma}\le C(1+|v|_1)^{3/2}.           \tag{L4}
\]
Indeed [TRACE-624, (A4)](physical_native_actual_phase_encounter_array.md)
gives \(u=H-\mathrm{id}\in\mathcal A_{1-10^{-30}}\), hence in
\(\mathcal A_{9/10}\). Split at \(R=(1+|v|_1)^{5/4}\).
The tail \(v\cdot u_{>R}\) has bounded \(\mathcal A_\sigma\)-norm
because \(|v|_1R^{-4/5}\le1\), as does its exponential by the
algebra series. For the low part on a complex strip of width \(1/R\),
the change in \(u_{\le R}\) from its real value is \(O(R^{-9/10})\):
each retained frequency n costs at most \(C|n|_1/R\) times its
coefficient. The bare linear coordinate costs \(O(1/R)\).
Consequently \(e(v\cdot(\mathrm{id}+u_{\le R}))\) is bounded on
that strip. Parseval on the four translates with imaginary parts
\((\pm1/R,\pm1/R)\) bounds
\(\sum_n |a_n|^2 e^{4\pi|n|_1/R}\) for its coefficients.
Weighted Cauchy gives \(\sum_n (1+|n|_1)^\sigma|a_n|\ll R^{1+\sigma}\),
which proves (L4).

For a smooth function W on the product torus write \(W^\flat\)
for \(W(H\cdot,H\cdot)\) and use the double Fourier norm with
weight \((1+|v|_1)^\sigma(1+|w|_1)^\sigma\). Then
\[
 \|W^\flat\|_{\sigma,\sigma}\le C\|W\|_{H^6(\mathbb T^4)},\qquad
 \|(W\circ(F^q,\mathrm{id}))^\flat\|_{\sigma,\sigma}
       \le C 8^{\sigma|q|}\|W\|_{H^6}.                            \tag{L5}
\]
The first follows from (L4) on each physical mode and Cauchy:
the combined weight is of order at most 3 on \(\mathbb Z^4\),
and \(6-3>4/2\). For the second, pull back the first bare variable
by \(L^q\), whose transpose has norm at most \(8^{|q|}\).
On each bare tensor the leading Gram and rank-one terms of (K2)
are invariant by (L3). Summation of the (K2) remainder in the
double norm therefore gives the crucial moving coboundary estimate
\[
 |R_N[W(F^q x,y)-W(x,y)]|
       \le C\,8^{\sigma|q|}\|W\|_{H^6}\,\frac{\log N}{N}.          \tag{L6}
\]
Absolute Fourier summation is legitimate at every fixed N, with
only finitely many root pairs. The same bound holds on the other
shore. Using fixed-test (K7) with an unspecified constant would
not give (L6).

## L3. A quantified one-carrier estimate

For smooth a the (K6) proof gives the uniform bound
\[
 \sup_\eta\|\pi_\eta(\mathbf C_N a^\flat-\mathbf E(a))\|_\tau
       +|c_N(a^\flat)-\textstyle\int a|
      \le C N^{-1}\|a\|_{H^6(\mathbb T^2)}.                         \tag{L7}
\]
To track the constants, on a single mode \(v\) of size at most
\(\sqrt N\) use (K12) and (K3), whose exponential error is weighted
by at most \(C(1+|v|_1)^{3/2}\) by (L4). The norm duality and
compatible mesh argument of K7–K8 give
\(C(1+|v|_1)^2/N\) on every fibre: in K8 truncate the bare series
at \(N^{60}\) (tail at most \(C N^{-6}(1+|v|_1)^{3/2}\)),
keep \(65\lceil\log_\lambda N\rceil\) dates on each side, and use
the same polynomial Lipschitz bound, now multiplied by
\(C(1+|v|_1)^{3/2}\). The exponential mesh absorbs this polynomial
uniformly on the indicated range. Above \(\sqrt N\), the direct
norm bound from (L4) is at most \(C(1+|v|_1)^4/N\).
Integrate the normalized trace for the integer scalar and sum with
\(\sum_v |\widehat a(v)|(1+|v|_1)^4\le C\|a\|_{H^6}\).
This proves (L7).

For \(a=f_N\) below, \(\int a=0,\ \|a\|_{H^6}\ll B^6\).
Hence \(|c_N(a^\flat)|\ll B^6/N\).
By (K13), (L7), and \(|z_1|=O(1/N)\),
\[
 \left(\sum_m w_*(m/N)
        |p_{m,a^\flat}-\tau_N({\rm Op}_N(a)U^m)|^2\right)^{1/2}
                          \ll B^6/\sqrt{N\log N}.                  \tag{L8}
\]
Here \(\|{\rm Op}_N(a)\|_\tau\le\|\widehat a\|_1\ll B^6\).
Thus the squared norm of the exact p vector is at least
\((1-N^{-1/4})G_N(a)-O(B^{12}N^{-3/4}/\log N)\), by Cauchy with
parameter \(N^{-1/4}\). We need only this direction, not an absolute
squared comparison for growing marks. For the constant carrier 1
the squared norm is \(V_N+O(1/\log N)\) by (K13) and
\(p_{m,1}=z_m-\overline{z_1}z_{m+1}\).

## L4. Quantitative periodic geometry

We give details to avoid ineffective moduli of continuity.
For the literal kick \(F=L+\varphi\) on a lift, \(\varphi\) is
periodic with \(\|D\varphi\|_\infty<10^{-20}\), and both \(F,F^{-1}\)
are 8-Lipschitz. Indeed the derivative estimate for the generating
field in [the fixed model](fixed_map_path_model.md) and its flow
at time of magnitude \(10^{-80}/(2\pi)\) give this by Gronwall;
\(\|L^{\pm1}\|_2\le7\).
For every \(p\ge1\),
\[
   \operatorname{dist}(y,\operatorname{Fix}F^p)
                \le C\,\operatorname{dist}(F^p y,y).              \tag{L9}
\]
To see this directly, follow the orbit from y for p dates and repeat
it, recording the sole defect e at the last edge using the nearest
integer lift. On periodic vector sequences solve
\(v_{i+1}-Lv_i=e_i+\varphi(y_i+v_i)-\varphi(y_i)\), with
\(e_i\) the lift of \(F(y_i)-y_{i+1}\). The inverse of the linear
left side has sup norm at most 20 by summing the stable Green series
from the past and unstable one from the future (the two projections
have norms below 3 and \(\lambda>5\)). This is a contraction after
substitution of the perturbation, and \(\max_i|v_i|\le40\max_i|e_i|\).
The corrected sequence is an exact p-periodic orbit.

Let P be the union of the period sets through M, of cardinal
\(O(B)\) by conjugacy and \(|\det(L^p-I)|\le\lambda^p\).
Choose \(0\le g\le1\) equal to one on the \(1/B\)-neighborhood
of P, zero outside the \(3/B\)-neighborhood, by convolving the
indicator of the \(2/B\)-neighborhood with a nonnegative smooth
probability mollifier of radius \(1/(2B)\). Then
\(b=\int g=O(B^{-1})\), \(\|D^r g\|_\infty\ll_r B^r\).
Set \(f_N=(g-b)/(1-b)\), \(\rho=b/(1-b)\),
\(K(x,y)=1-f_N(x)f_N(y)\), as in (F1)–(F4).

With \(\eta=B^{-3}\) let
\[
 W_\eta=\{(x,y):\min_{|t|\le D}d(x,F^t y)\le\eta\},
 \qquad \Psi_a(x,y)=(F^{q_a}x,y).
\]
If both \(\Psi_a(x,y),\Psi_{a'}(x,y)\) lie in \(W_\eta\) for
\(a>a'\), choose the matching dates \(t,t'\). Then
\(p=q_a-q_{a'}+t'-t\) is in \([1,M]\) and
\[
 d(F^p y,y)\le8^{|t|}(1+8^{q_a-q_{a'}})\eta\le2 B\eta .
\]
By (L9), y lies within \(O(B^{-2})\) of a point of P. The points
\(F^{q_a}x,F^{q_{a'}}x\) lie within \(O(B^{-3/2})\) of P as well,
because P is invariant and \(8^D\le B^{1/2}\). Thus both shifted
pairs lie strictly inside the zero set of K for all large N. This
proves the disjointness required for the shifted nonzero supports
with an explicit geometric scale.

## L5. Masks without a covering-number loss in derivatives

Take a nonnegative smooth periodic partition of unity on the
two-torus on a regular mesh of spacing \(1/\lceil128 B^4\rceil\).
Use translates of a fixed bump supported within one mesh unit
in each coordinate and positive on the half-size square, divided
by their sum. Its support overlap is bounded; derivatives of order
r are \(O_r(B^{4r})\). Take the tensor partition on the product
and let C be the sum of those members whose supports meet
\(W_{\eta/2}\). Then \(0\le C\le1\), C is one throughout
\(W_{\eta/2}\), and its support lies in \(W_\eta\): the change in
each relevant distance across a cell is at most
\(2\sqrt2(1+8^D)/(128 B^4)<\eta/2\).
Consequently \(\|D^r C\|_\infty\ll_r B^{4r}\) by bounded overlap.
Put \(W=CK,\ c=[(1+\rho)(1+1/s)]^{-1}\) and symmetrize
\[
 \Phi_0=c\left(K-W+\frac1s\sum_{a=1}^s W\circ\Psi_a\right)
\]
to obtain \(\Phi_N\). At most one shifted contribution can be
nonzero, and none on \(W_{\eta/2}\), by L4 (including \(a'=0\)).
This gives \(0\le\Phi_N\le1,\ \iint\Phi_N=c\) by area preservation.
If \(d(F^i x,F^j y)\le B^{-4}/4\) with \(|i|,|j|\le J\), then both
\((x,y)\) and \((y,x)\) lie in the interior of \(W_{\eta/2}\)
by the 8-Lipschitz bound for the inverse iterates, giving (L2)'s
strict support inclusion. Both C and \(1-C\) are sums of nonnegative
tensor products by partitioning the mesh cells. Use the three
nonnegative tensor products for K in (F4)'s proof to obtain the
stated number of separated windows.

Finally \(\|W\|_{H^6}+\|K\|_{H^6}\ll B^{24}\).
Apply (L6) and average the s estimates, with no factor s:
\[
 R_N[\Phi_N]=cR_N[K]+O\left(B^{24+1/10}\frac{\log N}{N}\right).
\]
Transposing a real mask conjugates the signed functional and K is
symmetric. By (K2) on \(1,f_N^\flat\), (L5), and (L7)–(L8), the
error in the claimed upper bound is at most a constant times
\[
 (\log N)^{-1}+B^{24+1/10}(\log N)/N+
                 B^{12}/N^2+B^{12}N^{-3/4}/\log N=O(1/\log N)
\]
under (L1). This proves (L2). In the minimum-over-windows statement,
discard identically zero products and divide their weighted average
by \(c\), which is bounded below. All limits refer to prescribed
lag/radius scales, not a diagonal selection over fixed tests.
