# Imported complex monitor schedule singular-list bound and sharper weak-transmission annulus

**Exact publication provenance.** ChurilovMaksim/BGS-publications snapshot 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, article 07a, *Lossless measurements and coherent monitored quantum dynamics: relaxation, singular values and spectral counts*, path papers/13-monitored-tensor-dynamics/paper.pdf, Git blob e642c01660791f6e878aeff45a27b262f688e49f, local PDF SHA256 7314d2933eddfffad082a9f5ae5503c4f7041a9adfeeea22469a216fdf882872 (43 pp; authenticated connector bytes). Theorems 17.1 and 18.1, Corollary 17.2, printed pp.38–42, supply the statements below. This is a verified import of the user's publication source, not a new independent priority claim.

**Comparison with exact main fa83288b.** Closest registered are TRACE1270 (actual nonstationary trapped gates/coherent sing-count), 1275 (critical hard union), 1277 (selected critical coherent pairing trace two), 2303 (chronological positive aperture norm). Source and registry searches for pseudohyperbolic/all-singular complex schedule and weak complex annulus found no equivalent complete maintained statement. The actual broad fixed hard geometry already had a near-unit count with ordinary leakage loss; the new part is the precise complex all-singular envelope and separating mass loss from actual displacement at weak transmission. Existing native TRACE2620 signed insertion is a distinct mechanism.

## 1. General exact finite complex schedule comparison

For positive selfadjoint contractions \(M_j\), unitaries \(V_j\) on a common finite-dimensional Hilbert space, and complex \(|z_j|\le1\), write
\[
  P(z)=(M_r+z_r(I-M_r))V_r\cdots(M_1+z_1(I-M_1))V_1 .
\]
Take schedules \(x,y\) with all varying coordinates inside the disk; any common coordinates on its boundary are kept fixed. Put \(R=\max_j |(y_j-x_j)/(1-\bar x_j y_j)|\) on the varying coordinates, \(R=0\) if none. Then every singular value in decreasing order satisfies
\[
  s_k(P(y))\le\frac{s_k(P(x))+R}{1+R\,s_k(P(x))}.
\tag{1}
\]
The case \(R=0\) is immediate. Otherwise \(0<R<1\). With \(t_j=(y_j-x_j)/[R(1-\bar x_j y_j)]\), maps \(z_j(w)=(x_j+t_jw)/(1+\bar x_j t_jw)\) are analytic disk maps joining \(x_j\) to \(y_j\) at \(w=R\). Each \(M_j+z_j(w)(I-M_j)\) contracts by spectral calculus, so \(F(w)=P(z(w))\) is a holomorphic matrix contraction. Let \(L\) be the right singular subspace of \(F(0)\) corresponding to indices \(k,\ldots,\dim\). For all unit \(v\in L\) and unit output \(u\), the scalar function \(\langle u,F(w)v\rangle\) is bounded by 1, with modulus at zero at most \(s_k(F(0))\). Scalar Schwarz–Pick gives the right-hand side of (1). Supremum over \(u,v\) and singular-value minmax proves the claim. Boundary fixed factors cause no problem.

The norm envelope is sharp in the article's specified class with heterogeneous softening including fully strong boundary projections: approximate the disk automorphism \((q+z)/(1+qz)\) uniformly on the closed disk by polynomials \(f\) with norm \(\le1\) and \(f(0)=q\) (scale Taylor truncations by their supremum if needed and mix with constant 1 to restore the value). For \(q=0\), use \(f=z\). Fejér–Riesz gives a polynomial \(g\) with \(|f|^2+|g|^2=1\) on the boundary. Writing \(p^\#(z)=z^d\overline{p(1/\bar z)}\) for common degree bound \(d\), the matrix \(\left(\begin{smallmatrix}f&-g^\#\\g&f^\#\end{smallmatrix}\right)\) is polynomial, unitary on the boundary, determinant \(z^d\). Factor it into a constant unitary and delay gates \(I-P+zP\) by repeatedly projecting onto its kernel at zero and multiplying by \(I-P+z^{-1}P\) on the right, reducing degree of determinant by \(\operatorname{rank}P\). The final polynomial with constant nonzero determinant has polynomial inverse, equal to its adjoint on the circle, hence constant by Fourier uniqueness. Compress with the first-coordinate projection at both ends, kept strong, to get exactly \(f(z)\) times that projection. The strong norm is \(q\); the softened norm tends to \((q+a)/(1+qa)\) at a common interior softening \(a\). This proves the claimed universal norm sharpness, not a sharp bound for any given native geometry.

If \(s_{d+1}(P(x))\le q<1\) and \(x=0\) for varying coordinates, \(|y_j|\le a<1\), then the remaining singular values of \(P(y)\) are at most \(t=(q+a)/(1+qa)\). Any \(K>d\) algebraic eigenvalues with modulus \(\ge b>t\) satisfy \(b^K\le t^{K-d}\) by the spectral radius on the \(K\)-th exterior power. Thus the count is \(\le d\log(1/t)/\log(b/t)\), capped by ambient dimension. If \(t=0\) the rank itself suffices. This uses algebraic eigenvalues and does not assume normality. The article's selected-monitor Corollary 17.2 also follows by applying (1) on an exact reducing invariant complement blockwise; if each strong block gap is \(q_b<1\), softened complement norm is bounded by the product of \((q_b+a_b)/(1+q_ba_b)\). With \(q_b\le1/2\), \(a_b\le1-\epsilon\), each factor at most \(1-\epsilon/3\). A trace bound for selected histories follows after the ordinary dimension factor, provided genuinely fixed invariant span and masks reduce the same complement. No arbitrary broad union of phase records is replaced by a single selected history here.

## 2. Weak or complex transmission and broad trapped-tube eigen-count

Let \(Q\) be unitary and \(H\) a positive selfadjoint contraction (hard projections allowed). Take \(0\le b\le I-H\), \(W_\alpha=H+\alpha(I-H)\), \(D_\alpha=W_\alpha Q\), \(|\alpha|<1\). Write
\[
 \eta=1-|\alpha|^2,\qquad \xi=\frac{|1-\alpha|^2}{\eta}.
\]
For \(x\in[0,1]\) the scalar identity
\[
 1-|x+\alpha(1-x)|^2=\eta(1-x)+|1-\alpha|^2 x(1-x)
\]
proves \(I-W_\alpha^*W_\alpha\ge\eta(I-H)\) and
\((I-W_\alpha)^*(I-W_\alpha)\le\xi(I-W_\alpha^*W_\alpha)\).
Let \(E\) project orthogonally onto the full generalized invariant subspace of \(D_\alpha\) whose algebraic eigenvalues have modulus \(\ge1-\delta\); \(M=\operatorname{rank}E\). True Schur triangularization on that subspace gives
\[
 \operatorname{Tr}E Q^*(I-W_\alpha^*W_\alpha)Q E \le2\delta M.
\]
Thus \(\|b^{1/2}QE\|_F\le\sqrt{2\delta M/\eta}\). Invariance of \(E\)'s range under \(D_\alpha\), and the second scalar inequality, give \(\|(I-E)QE\|_F\le\|(Q-D_\alpha)E\|_F\le\sqrt{2\delta M\xi}\). The inverse leakage has the same Frobenius norm (the corner \(EQE\) has adjoint \(EQ^{-1}E\), both have same squared norm and \(Q\) unitary). Therefore
\[
 \begin{split}
 \|b^{1/2}E\|_F &\le \|b^{1/2}QE\|_F+\|(I-QEQ^*)E\|_F,\\
 \|b^{1/2}Q^j E\|_F &\le \sqrt{2\delta M/\eta}+(1+|j|)\sqrt{2\delta M\xi}.
 \end{split}
\tag{2}
\]
The second inequality telescopes leakage in signed free evolution by \(Q\), or equivalently uses the exact off-diagonal defect recurrence for \(Q^j\) and final splitting into \(E,I-E\). Thus summing squares over \(|j|\le L\) costs at most \(C\delta M [(1+L)/\eta+(1+L)^3\xi]\).

To invoke the actual geometric conclusion of article Theorem 7.1, keep its broad classical total-coordinate rows of rank \(R_{\rm geom}\) on \(k\) physical factors, no-wrap condition on signed iterates, exact positive loss symbol \(b\le I-H\), conjugacy Hölder exponents \(\beta_\pm\), and \(L=L_N\) below its half-Ehrenfest derivative threshold. Its signed Egorov (7.4) and AW comparison add errors \(CM(L^2 h^{2-3\nu}+L h^{1-2\nu})=o(M)\), \(h=(2\pi N)^{-1}\), \(\nu=(1-\kappa_{\rm geom})/2\). Choose
\[
  \delta_\alpha=\frac{c_0}{(1+L)/\eta+(1+L)^3\xi}
\tag{3}
\]
with sufficiently small fixed \(c_0\). Then at least \(M/2\) of the positive product Husimi mass lies in the same actual two-sided classical tube (away from it one of the enlarged losses equals one). Its no-wrap lifts obey exact signed linear recursion of the bare map after the structural-coordinate relabeling; resolving both endpoints forces each selected total at date zero to lie within \(C\lambda^{-L}\). Fix \(k-R_{\rm geom}\) physical sampled coordinates, solve a nonsingular integer minor of the fixed total-row matrix in the other coordinates (finite covering multiplicity), and use the forward Hölder conjugacy to obtain grid count \(C N^{2(k-R_{\rm geom})}(N\lambda^{-\beta_- L}+1)^{2R_{\rm geom}}\). The exact physical frame cap is \(N^{-k}\); multiplication yields
\[
  M\le C N^{k-R_{\rm geom}(1-\kappa_{\rm geom})\beta_-\beta_+}.
\]
All eigenvalues of \(D_\alpha\) have modulus \(\le1\), so its power trace is bounded in absolute value by this count plus \(N^k e^{-m\delta_\alpha}\). This is article Theorem 18.1 using its Theorem 7.1 geometry, but (2)–(3) correct the weak-transmission loss budget by separating mass dissipation from gate displacement, rather than assuming them comparable. For real \(\alpha=1-\epsilon\), \(0<\epsilon\le1\),
\[
 \delta_\alpha=\frac{c_0\epsilon(2-\epsilon)}{(1+L)+(1+L)^3\epsilon^2};
\]
the very weak regime has scale \(\epsilon/L\) rather than \(\epsilon/L^3\). The exponent is not asserted sharp.

## 3. Native application boundary

In the actual static broad half-clock TRACE1972/1974 (see TRACE2619), a single signed total/difference gives \(k=4,R_{\rm geom}=1\) in the physical four-endpoint interpretation, so the geometric count alone has exponent near three. This does not improve the already available \(O(N^{2-c_*})\) higher-holonomy rank, much less \(o(N)\). Nor does a true narrow selected-monitor spectral gap automatically control this broad difference gate; each partial softness still retains the actual broad space. In sending \(\alpha\to1\), the spectral gap in (3) goes to zero. A signed return-to-sharp comparison would require an independent actual signed insertion estimate stronger than ambient trace norm; no such conclusion is inferred from (1) or (3). The imported result is a useful exact monitor comparison/weak-annulus control at its stated geometry, not an evaluation of the antiperiodic whole displacement class or a native universality proof.
