# Four residue projections of the signed all-break generating function

12 December 2026. Straight consequence of the audited all-rank absolute bound and bounded-cycle signed asymptotics. This concerns the unit physical radius, with the orbit convention of the natural broken-run theorem; no evaluation at weight one is asserted.

Let \(T_k\) be the actual signed subtotal on the exact natural break level \(b(E)=k\), and
\[
  H_N(t)=\frac1m\sum_{b(E)<\infty}
      (t\sqrt N/m)^{b(E)}\,\overline{\beta_x}\beta_y,\quad
  H_{N,r}(t)=\tfrac14\sum_{\ell=0}^3i^{-r\ell}H_N(i^\ell t).
\]
Here \(m\asymp N\), fixed literal kick, and \(r\in\{0,1,2,3\}\). Set
\(h=(-r\bmod4)\in\{0,1,2,3\}\), \(P_z(u)=(1-u)^z-(-u)^z\), and let \(F_z\) be the actual affine cycle constants for \(z=2,3,4,5\). For any tuple of non-dimer occupancies \(\mathbf n=(n_3,n_4,n_5)\) with \(\sum(z-2)n_z=h\), put \(J=\sum z n_z\) and \(e=(r-J)/2\bmod2\). The numerator is even since \(J\equiv h\equiv r\bmod2\). Define \(E_0=\cosh,\ E_1=\sinh\). For all t in a sufficiently small fixed complex disk, locally uniformly,
\[
  N^{h/2} H_{N,r}(t)\longrightarrow
     \sum_{\mathbf n:\sum(z-2)n_z=h}
        \int_0^1 E_e\!\left(\tfrac12F_2t^2 P_2(u)\right)
             \prod_{z=3}^5\frac{(F_z t^z P_z(u)/z)^{n_z}}{n_z!}\,du.
\]
At r=0 this is \(\sinh w/w,\ w=F_2t^2/2\), including the exact rotation contribution 1. Restricting to distinct primitive orbits removes only this limiting constant; the other expressions are unchanged. The r=3 identity reduces to \(F_3t^3(S_1(w)+3S_3(w))/12\), \(S_j=\int_0^1u^{j-1}\cosh(wu)du\). The r=2 expression is
\[
 \tfrac18 F_4t^4\int_0^1(u+u^3)\sinh(wu)\,du+
 \tfrac1{288} F_3^2 t^6\int_0^1(1+6u^2+9u^4)\cosh(wu)\,du .
\]

Proof: root-of-unity projection keeps exactly \(k\equiv r\bmod4\). Fixed-k leading cycle number \(d=(k-h)/2\) and the precise profile formula factor \((m)_k/m^k\,N^{-h/2}\) under the indicated physical rescaling. At fixed k the residual coefficient is the integral over the product of the \(P_z\) factors with symmetry denominator \(\prod z^{n_z}n_z!\), and the number of dimers p has parity \(e\). Sum all p with that parity using the even or odd exponential. Positive all-rank estimate \(U_k\le m(C\sqrt N)^k\) bounds the tail \(k>c_0\log m\) after multiplication by \(N^{h/2}\) on a small fixed disk chosen so that \(C\sup(N/m)|t|<e^{-3/c_0}\). Within \(k\le c_0\log m\), the proved uniform signed formulas bound the normalized coefficients after \(N^{h/2}\) by \(C'^k\) (there are only finitely many nondimer profiles and the dimer factorial only helps). Dominated normal convergence gives the result. There is no need to estimate any correction of an even residue to read off an odd residue. The original unweighted matching event requires \(t=m/\sqrt N\), far outside the disk; the unmasked full trace also contains unmatched pairs.
