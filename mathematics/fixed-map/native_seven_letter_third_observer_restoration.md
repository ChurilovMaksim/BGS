# The exact seven-letter component group and restoration by the third physical observation

**Registry:** BGS-TRACE-2037. The analytic proof and finite constituent verification are distinct.

**Theorem (TRACE-2037).** Take the literal raw native \(A_N,M_N,Z\), \(N=7h\) odd, and \(U(s)=e^{isA_N}M_N\) for any nonzero real algebraic \(s\), including \(N10^{-80}\). Let \(D=Z^h\), fix any integers \(b_0,b_1\), and set \(T_i=U(s)Z^{b_i}\). The three actual generators on the initial fibre are
\[
          D,\qquad T_0^*DT_0,\qquad (T_1T_0)^*D(T_1T_0).
\]
For \(N>7\) the first two have connected closed-group component conjugate to \(\mathcal H=SU(h)^7\) on the seven exact kick chains of [TRACE-2029](native_seven_letter_exact_imprimitivity.md). Their component group has order \(7^3\) and is the exponent-seven Heisenberg group if \(7\nmid h\); it is cyclic of order seven if \(7\mid h\). Adding the third generator gives **all of \(SU(N)\) as closed group** for every \(N>7\) and both offsets. If \(N=7\), the kick is scalar and every chronological generator at any date, for any offsets, belongs to the same finite Weyl group. Together with the two-observer classification, the true three observations at every odd \(K\mid N,\ K\ge3\), at these couplings, have dense group except exactly \(N=K=7\). No dimension-uniform spectral gap or microscopic spectral law is asserted.

## 1. The two-date Lie jets isolate every uncut path edge

Put \(P=M_NZ^{b_0}\). In this single frame the first two observations are \(D'=PDP^*=T_N(4h,3h)\) by the exact raw covariance (odd trace/algebraic rigidity proof (10.1)) and \(E_s'=e^{-isA_N}Z^h e^{isA_N}\). Use \(v=2^{-1}\pmod N\), \(\zeta=e^{2\pi i/N}\), \(z_j=\zeta^{j+v}\), \(X_{j,j+1}=1\), all indices cyclic. As in [the two-observer scalar relator proof, §2](native_fixed_alphabet_two_observer_density.md), the conjugated derivatives at zero of the genuine scalar commutator \(D'E_s'D'^{-1}E_s'^{-1}\) give the Fourier stripes of
\[
         J=(\mathrm{Ad}_{D'}-I)(\mathrm{Ad}_{Z^h}-I)A_N.
\]
The two residue characters are \(4d-3a,-a\bmod7\) on the original raw Weyl label \((a,d)\). At \(a=1\), stripes \(d=0,1\bmod7\) have respective nonzero residue pairs \((4,-1),(1,-1)\). Their integer frequency sets are \(0,7,-7\) and \(1,-6,8\), respectively. With \(g(z)=2-z^7-z^{-7}\), the original off-diagonal Fourier weights from \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\) sum on these stripes to \(g(z_j)/2,\ z_jg(z_j)/4\). The momentum factor \(e^{-i\alpha}/200\) is common and nonzero. After scaling out nonzero constants, the complex Lie algebra of these jet directions therefore contains
\[
        A=\operatorname{diag}(g(z_j))X,\qquad
        B=\operatorname{diag}(z_jg(z_j))X
\]
and their adjoints; conjugates of the Hermitian \(J\) generate an adjoint-closed complex Lie algebra. The bonds with \(g(z_j)=0\) are precisely the seven cuts \(z_j^7=1\), not numerical near-zero tests.

The commutators \([A,A^*]\), \([B,A^*]\), \([A,B^*]\) are diagonal. For index \(k=0,+1,-1\), respectively, their diagonals at \(j\) are \(F_k(z_j)-F_k(z_{j-1})\), where \(F_k(z)=z^kg(z)^2\); for example \(B_{j,j+1}=z_j g(z_j)\), and \(g\) is real on the unit circle. Their infinitesimal adjoint actions on \(E_{j,j+1}\) have eigenvalues
\[
        L_k(z_j)=2F_k(z_j)-F_k(\zeta z_j)-F_k(\zeta^{-1} z_j).
\]

We show that every common fibre of the three scalars contains at most **two** distinct forward edges. All displayed coefficients are in \(\mathbb Z[\zeta]\). Reduce into a field of characteristic two taking \(\zeta\) to \(\gamma\) of **exact order \(N\)**, as justified by the separability/cyclotomic argument in [the three-letter proof, §2](native_three_letter_cyclotomic_density.md). In this paragraph \(z\) denotes the image of \(z_j\); put \(t=z^{14}\). Denote
\[
 c=\gamma^{14}+\gamma^{-14},\quad
 a=\gamma^{15}+\gamma^{-15},\quad b=\gamma^{13}+\gamma^{-13}.
\]
The reductions of the three edge eigenvalues are
\[
       c(t+t^{-1}),\qquad z(at+b/t),\qquad z^{-1}(a/t+bt).
\]
Indeed \(g^2\) reduces to \(z^{14}+z^{-14}\), and taking the second difference multiplies each monomial \(z^l\) by \(\gamma^l+\gamma^{-l}\). Here \(c\ne0\) because \(N=7h>7\) is odd and does not divide 28. Also \(a\ne b\): equality of \(u+u^{-1}\) and \(w+w^{-1}\) forces \(u=w\) or \(u=w^{-1}\), which would give \(N\mid2\) or \(N\mid28\). The first eigenvalue thus determines \(t\) up to reciprocal. For a fixed \(t\), at least one of \(at+b/t,\ a/t+bt\) is nonzero. Indeed simultaneous vanishing with \(a\ne b\) would require both \(a,b\ne0\) and \(t^4=1\), hence \(t=1\) in characteristic two and \(a=b\), impossible. One of the last two scalars then determines \(z\) uniquely for that fixed \(t\). This proves the claimed two-point upper bound in characteristic two. The \(z_j\)'s remain distinct under the chosen reduction, so equal characteristic-zero triples likewise have fibres of size at most two.

For any attained joint eigenvalue triple, polynomial interpolation in the three commuting diagonal adjoints isolates its terms in both \(A\) and \(B\): for every other distinct triple take one coordinate where the values differ and multiply the corresponding normalized linear factors. In such a fibre with a single uncut edge its nonzero coefficient isolates that matrix unit. With two uncut edges \(j,j'\), the two filtered operators separate them because their coefficient ratios \(z_j,z_{j'}\) differ. A cut contributes zero to both and needs no inversion. By taking adjoints the reverse units are present as well. Brackets along each path give every off-diagonal matrix unit within that component; reverse-edge brackets give all its traceless diagonals. Therefore the jet Lie algebra contains
\[
                    \mathfrak h_{\mathbb C}
             =\bigoplus_{j=0}^6\mathfrak{sl}(H_j,\mathbb C).
\]

## 2. Passing from jets to the fixed literal group without equating its invariants to Haar

The first two observers normalize \(\mathcal H=\prod_j SU(H_j)\) at **every real \(s\)**: \(D'\) cycles equally sized chain blocks, and \(E_s'\) fixes each block. Let \(G_s\) be their closed group in this physical frame. In any fixed mixed tensor representation \(R\) take \(\mathcal F=\mathrm{Fix}\,R(\mathcal H)\). Now \(\mathcal F\) need **not** be fixed pointwise by \(G_s\). What is true and essential is that both \(\mathcal F\) and \(\mathcal F^\perp\) are invariant subspaces of \(R(G_s)\), by normalization and unitarity, for the entire parameter family.

Were there a fixed tensor outside \(\mathcal F\) for arbitrarily small nonzero \(s_i\to0\), its orthogonal component would supply fixed unit vectors \(u_i\in\mathcal F^\perp\). Pass to a limit. The group commutator and all its conjugates fix \(u_i\); at zero their scalar values must act trivially or there is already a contradiction. Subtract their operator identities in the representation and divide by \(s_i\), exactly as in the two-observer theorem §3. Every complexified jet direction from §1 then kills the limit vector under \(dR\). Since \(\mathfrak h_{\mathbb C}\) is among these directions and \(\mathcal H\) is connected, this would put its unit limit in \(\mathcal F\cap\mathcal F^\perp\). Thus the stacked difference map of \(R(D'),R(E_s')\) **restricted to \(\mathcal F^\perp\)** has full column rank at small nonzero real \(s\).

The restriction is valid for arithmetic rank transfer: \(\mathcal F\) is the joint nullspace of the infinitesimal operators of the integer block matrix units and diagonal differences generating \(\mathfrak h_{\mathbb C}\). On the conjugate representation factors their complexified action is the negative transpose. The resulting integer linear equations give an algebraic, indeed rational, basis of \(\mathcal F\) and of \(\mathcal F^\perp\) in the standard block-coordinate tensor basis. The chosen full-rank minor on the latter fixed domain is a finite exponential polynomial in \(is\) with algebraic coefficients and real algebraic frequencies: use the spectral projectors of the Hermitian algebraic-entry physical \(A_N\) as in [FM-008, §4](frozen_algebraic_spectral_simplicity.md). Lindemann–Weierstrass (EXT-POPESCU-2023, Theorem 3.2; no spectral-simplicity assumption is used) therefore transfers its nonvanishing to every nonzero real algebraic \(s\). This works in all individual bidegrees and proves the *inclusion* \(\mathrm{Fix}\,R(G_s)\subseteq\mathcal F\), not equality.

This inclusion implies \(\mathcal H\subseteq G_s\). For \(h_0\in\mathcal H\), the Haar projection onto \(\mathrm{Fix}\,R(G_s)\) satisfies \(R(h_0)\Pi_{G_s}=\Pi_{G_s}\). Thus integration over \(G_s\) and over its left translate \(h_0G_s\) agrees on every mixed matrix coefficient, hence on every continuous function on \(SU(N)\) by the same self-adjoint polynomial density argument. The supports agree, giving \(h_0G_s=G_s\). In particular no restriction argument for ranks of moving invariant spaces or filling-in of a connected control parameter is involved.

## 3. Exact finite determinant quotient

Fix the ordered position basis \(H_j\) with \(I_j=\{c_0+jh+t:1\le t\le h\}\) modulo \(N\), where \(c_0=-v\). In the block normalizer record the permutation of blocks and the determinant of its map from each source block to its target in these bases. The kernel is exactly \(\mathcal H\); multiplication uses composition and permutation of the determinant coordinates. The image \(d\) of \(D'\) has order seven because it cycles \(j\mapsto j-4\) and \(D'^7=I\). The image \(e\) of \(E_s'\) has zero permutation and block determinant
\[
      e_j=\det(Z^h|_{H_j})=e_7(C+jh^2),
      \qquad C=h c_0+h(h+1)/2.
\]
Indeed the two restricted exponentials in \(E'_s\) cancel in each determinant. Consequently \(d e d^{-1} e^{-1}\) is the constant determinant tuple \(c=(e_7(4h^2),\ldots,e_7(4h^2))\), central in the generated image. If \(7\nmid h\), both \(c\) and \(e\) have order seven and every image word has normal form \(d^i e^j c^k\) with \(0\le i,j,k<7\). These \(7^3\) elements are distinct: the permutation determines \(i\), the slope of the remaining block determinant determines \(j\), then its constant phase determines \(k\). This is the order-\(7^3\) exponent-seven Heisenberg group, with relation \(ded^{-1}e^{-1}=c\); equivalently the standard unipotent upper triangular \(3\)-by-\(3\) group over \(\mathbb F_7\). If \(7\mid h\), then \(C\equiv0\bmod7\), so \(e=1\); the image is generated by \(d\) alone. Thus the image is finite (and hence closed), so passing to the group closure does not enlarge it. Since the connected \(\mathcal H\) is already contained in \(G_s\), it is precisely the identity component. This conclusion identifies the full group as the preimage of that finite generated determinant subgroup within the block normalizer.

## 4. Two adjacent block Lie algebras at the third date

Write \(P_i=M_NZ^{b_i}\), \(T_i=e^{isA_N}P_i\). The pair at dates \(0,1\) contains \(\mathcal H\) in the common \(P_0\) frame by §§1–3. The pair at dates \(1,2\), conjugated forward by \(T_0\), is exactly \((D,T_1^* D T_1)\), so in the \(P_0\) frame its subgroup contains
\[
       (P_1T_0P_0^*)^*\mathcal H(P_1T_0P_0^*)
         =(P_1e^{isA_N})^*\mathcal H(P_1e^{isA_N}).
\]
Conjugate the combined group by \(e^{isA_N}\); this preserves the first \(\mathcal H\) and removes the kick from the second. Its complexified Lie algebra therefore contains both \(\mathfrak h_{\mathbb C}\) and \(P_1^*\mathfrak h_{\mathbb C}P_1\), with the **actual** offset \(b_1\) intact. Every entry of \(P_1=M_NZ^{b_1}\) is nonzero by the literal flat kernel of [FM-001, §1](fixed_model_symmetry_theorem.md); no random change of basis is used.

Here \(h\) is odd and \(h\ge3\). On the diagonal Cartan space of all traceless-per-block diagonal matrices, the ordered off-diagonal weights \(d_x-d_y\) (\(x\ne y\)) are nonzero and pairwise distinct as linear forms. Indeed the annihilator of that diagonal space consists exactly of blockwise constant vectors. The difference of two coordinate roots has total positive mass at most two and negative mass at most two, with integer entries, so cannot be a **nonzero** constant on a full block of at least three coordinates. Coordinate roots themselves likewise cannot be blockwise constant. Hence a generic choice of traceless-per-block diagonal matrix \(D_{\mathrm c}\) has pairwise distinct nonzero evaluated weights (exclude finitely many proper hyperplanes). Choose any within-block elementary \(E_{uv}\), \(u\ne v\). The second Lie algebra contains \(P_1^*E_{uv}P_1\), whose \((x,y)\) entry is \(\overline{(P_1)_{u x}}(P_1)_{v y}\ne0\) for **every** \(x,y\). Polynomial interpolation in \(\mathrm{ad}_{D_{\mathrm c}}\), including zero on the whole diagonal part, isolates every \(E_{xy}\), \(x\ne y\); their brackets supply all traceless diagonals. The compact Lie algebra inside \(\mathfrak{su}(N)\) therefore has full dimension \(N^2-1\). Its closed subgroup contains the entire connected group \(SU(N)\), while the generators already have determinant one.

Finally [FM-005, §1](frozen_kick_rank_boundary.md) gives \(A_7=(9/10)I\): at dimension seven all bonds vanish and the physical diagonal is constant. Thus every chronological conjugator is a scalar times a product of bare metaplectics and Weyl powers; their conjugations send \(D\) to raw Weyls times seventh roots of unity. The full observable group at any number of dates is inside the finite seven-dimensional Weyl group. This sharp exception does not extend to \(N>7\), even when \(49\mid N\). All statements are about exact fixed vectors and finite-dimensional group closure: a dimension-uniform contraction rate on near-fixed vectors remains a separate problem.
