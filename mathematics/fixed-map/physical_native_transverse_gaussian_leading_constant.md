# An exact logarithmic asymptotic for independently sampled transverse Gibbs displacements

**BGS-TRACE-635**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit** after [physical_native_transverse_pair_zoom_weibull.md](physical_native_transverse_pair_zoom_weibull.md) (T). Sections 1–5 are an analytic integral theorem. Section 6 builds a genuine **positive independent-root observable** having this model as a sequential limit. This is not a statement about the signed action of a trace mate that is a reordered shadow of the source. That distinction is essential and is addressed in §7.

## 1. Statement

Let \(A\in GL_d(\mathbb R)\), \(0<t<1\) fixed, \(q=1-t\), \(f_t(x)=|x|^{-t}\exp(-x^2/2)\), and let
\[
 I_A(K)=\int_{\mathbb R^{2d}} e^{iK s^{\mathsf T}A u}
              \prod_{j=1}^d f_t(s_j)f_t(u_j)\,ds\,du,\qquad K>0.
\]
Choose a permutation of the columns giving \(A\) nonzero diagonal, possible by invertibility. Form the directed graph \(i\to j\) when \(A_{ij}\ne0\), with strongly connected components \(C\). Let \(r\) be their number and \(e_A\) the number of linear extensions of the resulting component partial order, with a source preceding its successors. Write \(A_C=A_{C,C}\) in these matched indices. The nonnegative integrals
\[
 J_C=\int_{\mathbb S^{|C|-1}}
       \prod_{i\in C} |\omega_i|^{-t}|(A_C\omega)_i|^{-q}
                           \,d\sigma_C(\omega)
\]
use ordinary Euclidean surface area, including counting measure on \(\mathbb S^0\). They are finite and positive. With
\[
 c_t=2^{1-t}\sqrt\pi\,\frac{\Gamma((1-t)/2)}{\Gamma(t/2)}
\]
one has
\[
 \boxed{
 I_A(K)=K^{-dq}
 \left[c_t^d\,\frac{e_A}{r!}\left(\prod_C J_C\right)(\log K)^r
              +O_{A,t}\big((\log K)^{r-1}\big)\right].
 }
 \tag{G1}
\]
Also \(I_A(K)>0\) at every \(K\). The matched graph is a bookkeeping device: \(r\) is intrinsically the maximal number of **nonzero** subspaces in a strict chain each simultaneously a span of some coordinate forms and of some row forms of \(A\). The formula therefore does not depend on a privileged matching. Relabelling the columns just permutes the \(u\)-coordinates of the integral.

In particular for \(s=(s_1,s_2)\), \(u=(u_1,u_2)\) and the form \(-s_1u_1+s_1u_2-s_2u_2\), the two singleton components have one allowed order, both \(J_C=2\), and the leading coefficient is \(2c_t^2\). For the diagonal form \(-s_1u_1-s_2u_2\) it is \(4c_t^2\). A nonsingular two-by-two matrix with all entries nonzero has only a single logarithm. The integer power is a property of the incidences of subspaces, not just of the determinant.

## 2. Positive transform and the combinatorics of equal spans

Use the unnormalized transform with phase \(e^{i\xi x}\). The Gamma integral and ordinary Gaussian integration give
\[
 F_t(\xi)=\int e^{i\xi x}f_t(x)\,dx
   = \frac{\sqrt{2\pi}}{2^{t/2}\Gamma(t/2)}
      \int_1^\infty (a-1)^{t/2-1}a^{-1/2} e^{-\xi^2/(2a)}\,da>0 .
\]
The representation is absolutely integrable before and after the transform, since \(0<t<1\) (absolute integrability here is in the original spatial variable and mixture parameter, not in \(\xi\)). For \(|\xi|\ge1\),
\[
 F_t(\xi)=c_t|\xi|^{-q}(1+O_t(|\xi|^{-2})),\qquad
 0<F_t(\xi)\le C_t(1+|\xi|)^{-q}\quad(\xi\in\mathbb R).
 \tag{G2}
\]
Indeed the portion \(1<a<2\) is exponentially small for large \(\xi\); on the remaining portion replace \((1-1/a)^{t/2-1}\) by \(1+O_t(1/a)\). The substitution \(v=\xi^2/(2a)\) gives the displayed Gamma constant and the error. Thus after the \(s\) integrations
\[
 K^{dq}I_A(K)=\int_{\mathbb R^d} e^{-|u|^2/2}
       \prod_i |u_i|^{-t}\prod_j K^q F_t(K A_j u)\,du ,
 \tag{G3}
\]
where \(A_j\) is row \(j\). There is no sign cancellation in (G3).

Regard the \(2d\) indexed forms as two bases \(\mathcal C,\mathcal R\), the coordinate and row forms respectively; repeated vectors in different bases retain their separate indices. For a subset \(S\) of these indices define
\[
 p(S)=\operatorname{rk} S-t|S\cap\mathcal C|-q|S\cap\mathcal R|\ge0.
\]
Equality, called tightness here, requires both cardinalities to equal the rank, since each basis is independent and both coefficients are positive. Equivalently the two subfamilies span the same subspace. Given that subspace each subfamily is unique: in an independent basis no other basis vector lies in its span. After matching the diagonal, the selected row indices \(I\) are included among the selected coordinate indices by their nonzero diagonal entries; equal cardinality makes the sets identical. Equality then says \(A_{ij}=0\) for \(i\in I,\ j\notin I\). Conversely any such outgoing-closed set gives equal spans by independence. These index sets are exactly unions of components closed under successors. Removing a source component one at a time gives a longest strictly decreasing chain of \(r\) nonempty tight sets. Any chain of that length starts at the whole set, removes one component at a time, and ends with just one component. The component matrix is block triangular in any linear extension, so its diagonal blocks \(A_C\) are invertible. Within each one the only nonempty tight set is the entire pair of bases.

## 3. Uniform angular integration inside a component

Let \(D=A_C\) have size \(b=|C|\). For sufficiently small vectors \(z\in\mathbb R^b\), there is an \(\epsilon>0\) such that
\[
 \sup_{|z|\le z_0}\int_{\mathbb S^{b-1}}
       \left(\prod_{i=1}^{b}|\omega_i|^{-t}
               |(D\omega+z)_i|^{-q}\right)^{1+\epsilon}
                       d\sigma(\omega)<\infty .
 \tag{G4}
\]
For \(b=1\) choose \(z_0<|D_{11}|/2\); the claim is immediate. Otherwise use the two indexed bases of this block. Assign each absolute affine form a dyadic index \(n\ge0\), equal to 0 for magnitude \(>1/2\), and \(\lfloor-\log_2|\cdot|\rfloor\) otherwise. Ignore exact zero sets of surface measure zero. Choose a large fixed threshold \(n_0\) and sufficiently small \(z_0\), so any forms of indices \(>n_0\) have linear rank at most \(b-1\): a full basis at such small values would force \(|\omega|<1\), by the finitely many inverse matrices. For any independent subfamily of these high forms the surface measure in their strips is at most \(C_D\prod 2^{-n_j}\). Indeed rotate onto their row space and apply a fixed linear change of coordinates. The projection of sphere measure onto any \(b'<b\) coordinates has bounded density near the origin, proportional there to \((1-|v|^2)^{(b-b'-2)/2}\) by spherical slicing. All the indicated centers stay there by the same finite inverse bounds and the small shifts. This argument needs no transversality between every pair of the affine forms.

Greedily select independent forms in order of decreasing index. For \(S_l=\{j:n_j\ge l\}\), the selected sum of indices above threshold, counting only \(n_j-n_0\) per selected high form, equals \(\sum_{l>n_0}\operatorname{rk} S_l\): at each height the selected forms there form a basis for that level. On each index box, the integrand in (G4) is at most a constant times \(2^{(1+\epsilon)\sum_j w_j n_j}\), with \(w_j=t\) on coordinates, \(q\) on rows. Every nonempty high level has strictly positive penalty, by §2 and its rank bound. There are finitely many subsets, hence one can choose \(\epsilon>0\) so all these penalties remain strictly positive when the weights are multiplied by \(1+\epsilon\). The low indices cost only a fixed factor. Combining with the strip bound leaves exponential decay in the maximal index, summable over polynomially many vectors of a given maximum. This proves (G4), including \(0<J_C<\infty\).

One useful consequence is the following estimate, uniform for \(\Lambda\ge e^M\), \(|z|\le C_A e^{-M}\) with \(M\) sufficiently large:
\[
 \int_{\mathbb S^{b-1}}\prod_i |\omega_i|^{-t}
                   \Lambda^q F_t(\Lambda(D\omega+z)_i)\,d\sigma
         =c_t^b J_C + O(e^{-cM}) .
 \tag{G5}
\]
Here the notation means a product of the \(b\) factors
\(|\omega_i|^{-t}\Lambda^qF_t(\Lambda(D\omega+z)_i)\). Exclude directions with any \(|(D\omega)_i|\le e^{-M/2}\); their area is \(O_D(e^{-M/2})\) for \(b\ge2\) by the same slicing bound and zero for \(b=1\) at large \(M\). On that exception (G2), (G4) and Hölder's inequality give \(O(e^{-cM})\) for both integrals. Else the shifted and unshifted row magnitudes have relative error \(O(e^{-M/2})\), and the arguments of the transforms have modulus \(\gtrsim e^{M/2}\); use (G2). This proves (G5).

## 4. Why all other radial sectors lose one logarithm

Put \(L=\log K\) and \(y_C=-\log\|u_C\|_2\), ignoring the measure-zero coordinate subspaces. Fix a sufficiently large **constant** \(M_0\). The good radial sector is
\[
 0\le y_C\le L-M_0\quad\text{for all }C,\qquad
 y_D-y_C\ge M_0\quad\text{for every edge }C\to D,\ C\ne D.
 \tag{G6}
\]
The integral in (G3) outside (G6) is \(O((1+L)^{r-1})\). Here is a dyadic proof, using actual shell indices for the upper estimate, not positing a lower volume for every annular box.

For \(K\ge2\) take \(L_2=\lfloor\log_2 K\rfloor\). Use the dyadic indices of §3 on all \(2d\) forms in \(\mathbb R^d\), capping the row indices at \(L_2\). By (G2) the product in (G3), apart from the Gaussian, is at most \(C2^{\sum_j w_j n_j}\) on each box. The Gaussian integral over that box is at most
\[
 C_A\,2^{-\max_{\mathcal B\ {\rm basis}}\sum_{j\in\mathcal B}n_j}.
\]
Indeed use the coordinates of a maximizing basis, keeping only upper strip bounds for positive indices and the Gaussian for the unrestricted indices zero. The change of basis is one of finitely many nonsingular matrices. As above the maximum equals \(\sum_{l\ge1}\operatorname{rk} S_l\) by descending greedy selection. The resulting box bound is \(C2^{-\sum_l p(S_l)}\).

There are only finitely many strict descending chains of nonempty supports. Fix one, distributing its successive heights into positive integer durations. Let \(R\) denote the sum of durations of all nontight supports. Their weight is bounded by \(2^{-c R}\) and for each \(R\) their durations have at most \(C(1+R)^{2d}\) choices. Every nonempty tight support contains a row, hence the total tight duration is \(\le L_2\). If the chain has at most \(r-1\) tight supports, the required bound follows immediately by summation.

In the remaining case list the \(r\) tight durations in descending-support order as \(l_1,\ldots,l_r\). By §2 these supports start with the whole set and delete one component at each successive tight support. Let \(j(C)\) be the number of these supports containing \(C\); the \(j(C)\)'s are all distinct, and \(j(C)<j(D)\) for every edge \(C\to D\) between different components. Each coordinate in \(C\) therefore has index between
\(b_C=\sum_{h=1}^{j(C)} l_h\)
and \(b_C+R\), because the additional nontight layers cost at most \(R\) levels. In particular with \(z_C=\min_{i\in C}n_i\),
\[
 b_C\le z_C\le b_C+R,\qquad
 \left|z_C-\max(0,y_C/\log 2)\right|\le C_d.
\]
These two inequalities imply that a box meeting the complement of (G6) must satisfy at least one of the following restrictions:

* \(l_1\le C_{A,M_0,d}\), if some \(y_C<0\);
* \(L_2-\sum_{j=1}^r l_j\le C_{A,M_0,d}+R\), if some \(y_C>L-M_0\);
* some \(l_j\le C_{A,M_0,d}+R\), if a required edge gap fails while all \(y_C\) are in their allowed range.

Each restriction leaves at most \(C(1+R)(1+L_2)^{r-1}\) choices for the tight durations: fix the other \(r-1\) entries and either one entry or the sum is in an interval of the indicated bounded length. Summing the nontight durations with the exponentially decaying weight proves the claimed \(O((1+L)^{r-1})\) estimate.

## 5. The leading polar sector

In (G6) substitute \(u_C=e^{-y_C}\omega_C\). The volume factors cancel exactly against the coordinate powers and the extraction of \(e^{q y_C}\) per row from \(K^q F_t\), since \(t+q=1\). The block factors left on the spheres are those in (G5), with
\[
 \Lambda_C=K e^{-y_C},\qquad
 z_C^{\rm shift}=\sum_{D\ne C}e^{y_C-y_D}A_{C,D}\omega_D.
\]
The remaining scalar factor is \(\exp[-\tfrac12\sum_C e^{-2y_C}]\). Integrate a source component first. The other block factors do not contain its direction because it has no incoming edges; its outgoing neighbors enter its shift only. Its angular integral is
\[
 c_t^{|C|}J_C+O(e^{-c m_C}),\qquad
 m_C=\min\big(\{L-y_C\}\cup\{y_D-y_C:C\to D,\ D\ne C\}\big),
\]
uniformly in all remaining directions, by (G5). Continue in a linear extension of the components. Positivity and the same uniform bounds for remaining angular integrals justify discarding the successive absolute errors; the total angular error is \(O(\sum_C e^{-c m_C})\). The scalar Gaussian can also be replaced by 1 at cost \(O(\sum_C e^{-2y_C})\). Each error integrates to \(O((1+L)^{r-1})\): each summand is bounded by a sum of exponentials in an endpoint distance or a single ordered gap, and integration in that variable or that pair costs one power less than the full box volume.

The region (G6) has volume \(e_A L^r/r!+O((1+L)^{r-1})\): without the fixed margins it is the union, up to null sets, of the order simplices of the \(e_A\) linear extensions in the cube \([0,L]^r\). Removing fixed-width endpoint and gap strips costs \(O((1+L)^{r-1})\). Together with §4 this proves (G1).

## 6. An actual independent-root observable, with ordered limits only

Use the positive \(w\otimes w\) law, metric and clock regime in I. Fix the number \(d\) of comparisons. Take two lists of prescribed cyclic dates \(i_1,\ldots,i_d\) and \(j_1,\ldots,j_d\), each with pairwise cyclic separation at least \(\log^2m\) within its own list. There is no cross-list separation requirement. Put \(\delta=m^{-\alpha+o(1)}\), any fixed \(\alpha>0\), and use the \(C^{1,1/2}\) oriented determinant-one frame \(B_x\) of (T1), in the fixed eigenbasis. On each pair \(z=x_{i_l},z'=y_{j_l}\) form
\[
 (s_l,u_l)=B_z^{-1}w(z,z')/\delta
\]
where \(w(z,z')\) denotes the small spatial lift in the notation of T, unrelated to the root weight. Include a smooth bounded cutoff \(\psi(z,z')\) equal to 1 near the diagonal, supported in a fixed small neighborhood where the lift is unique. The following is an **inserted** complex test of the two independently sampled roots:
\[
 L_m(K)=\mathbb E_{w\otimes w}
 \left[
   \prod_{l=1}^d\psi(x_{i_l},y_{j_l})\,
   e^{-(|s|^2+|u|^2)/2} e^{iK s^{\mathsf T} A u}
 \right].
\]
Then at \(t=t_\sharp\) of T, for every **fixed** \(K>0\),
\[
 \lim_{m\to\infty}\delta^{-2d(1-t_\sharp)}L_m(K)=C_*^d I_A(K).
 \tag{G7}
\]
Consequently (G1) gives the sharp asymptotic, including the leading constant, as \(K\to\infty\) **after** this limit. No substitution of \(K\) growing with \(m\) into an unquantified renewal limit is being made.

Indeed under independent stationary positions use the product of (T1). Although the Gaussian is not compactly supported in rescaled displacement, (T2) for \(k=1\) gives a uniform mass bound \(C(1+R)^{2(1-t_\sharp)}\) on rescaled balls of radius \(R\) after normalization by \(\delta^{-2(1-t_\sharp)}\), using equivalence of the moving and fixed frames and the trivial bound for \(R\delta\) bounded below. Gaussian tails therefore allow approximation by compactly supported tests. To pass to the actual rooted lists, approximate each projected date by a representative of its radius-\(C_0\log m\) code word. At fixed \(K\) the whole test is bounded and has Lipschitz cost \(O_{A,K,d}(\delta^{-1})\) in the physical positions by the compact torus, the \(C^1\) frame bounds and the Gaussian factor. Choosing \(C_0\) large gives uniform additive error \(o(\delta^{2d(1-t_\sharp)})\) by the cone bound. The periodic block comparison cited in I §4 and P §3 has relative error \(o(1)\) on these fixed many separated words. For the complex-valued test apply the bound atomwise and sum errors against the **absolute** test. Its stationary expectation is \(O(\delta^{2d(1-t_\sharp)})\) by the same Gaussian bound. The actual pointwise relative \(O(N^{-1})\) modulus corrections contribute only the same relative order, and exponentially small coding-boundary errors are negligible after polynomial normalization. This proves (G7) and also allows conditioning on distinct primitive roots.

## 7. Scope and endpoints

A reordered shadow of a specified source is **not** an independent second center under the half tilt at its matched cuts. In particular, in physical relinking families where the shadow amplitude ratio is \(1+o(1)\), the absolute weight is \(|\beta(x)\beta(y)|=|\beta(x)|^2(1+o(1))\), with area tilt \(t_{\rm source}=1\), not the product of two independent half-tilt roots. The singular fiber density of (T1) therefore cannot be assigned to such relinking action cells by this proof. The triangular form above is a same-form analytic comparison and, through (G7), an explicit observable one may insert in the independent-root law; it is not an evaluation of the actual relative trace phase \( \beta(x)\overline{\beta(y)}\).

At the flat exponent \(t=0\) the transform step is a Gaussian, not a power law. Direct integration yields
\[
 I_A(K)=(2\pi)^d\det(I+K^2 A^{\mathsf T}A)^{-1/2}
      \sim (2\pi)^d|\det A|^{-1} K^{-d}.
\]
There are no logarithms in this case. For \(t\ge1\) the original absolute integral diverges at the coordinate hyperplanes. No claim concerns singular \(A\), variable \(t\), uniform constants as \(t\downarrow0\), a sharp hard cap, or an eigenphase statistic.
