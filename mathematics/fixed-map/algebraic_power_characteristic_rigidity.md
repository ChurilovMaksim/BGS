# Equality of the powered characteristic polynomial fixes the native one-step spectrum in the algebraic kick class

**Claim:** `BGS-TRACE-1097`.

Let \(N=41^n\) (in the range of the actual toric wall certificates of TRACE-826), \(t_0=N10^{-80}\), \(T=5N/41\), \(U(s)=e^{isA}M\) with the actual algebraic Hermitian \(A=A_N\) and fixed native bare \(M=M_N\). Let \(A'\) be any Hermitian algebraic-entry matrix at that dimension and use \(V(s)=e^{isA'}M\) with the **same M**. If the powered characteristic polynomials agree at the algebraic pin,
\[
       \det(zI-V(t_0)^T)=\det(zI-U(t_0)^T),
\]
then their **one-step characteristic polynomials** agree for every s:
\[
       \det(zI-V(s))=\det(zI-U(s)).
\]
This is spectral rigidity, not matrix equality from characteristic data. Neither norm proximity, an algebraic-entry eigenbasis choice for V, nor finite support of \(A'\) is required. No bound on approximate equality or on the literal power traces follows.

## Move the exact pin equality to a joint algebraic phase torus

Take a rational basis of the span of the actual kick eigenvalues, extend it to the rational span of the actual and alternate kick eigenvalues, and rescale the basis to clear all rational denominators. Thus write the actual kick eigenvalues as \(\nu_i\cdot b\) with integral vectors \(\nu_i\) in the first r coordinates, and the alternate eigenvalues as \(\nu'_j\cdot b\) with integral vectors in the full coordinate set. Their full spectral projectors \(P_i,P'_j\) have algebraic entries by the finite product formula for an algebraic Hermitian matrix's distinct eigenvalues, regardless of auxiliary multiplicities. Set
\[
  U(X)=\left(\sum_i X^{\nu_i}P_i\right)M,\qquad
  V(X)=\left(\sum_j X^{\nu'_j}P'_j\right)M,\qquad
  X_k=e^{it_0b_k}\ \text{at the pin.}
\]
The pin evaluations of all these variables are algebraically independent over \(\overline{\mathbb Q}\): group terms of any Laurent polynomial by exponent vector, then their exponentials have distinct algebraic exponents by rational independence of the \(b_k\) and nonzero algebraic \(t_0\). Lindemann--Weierstrass gives the claim. Powered characteristic coefficients are Laurent polynomials with algebraic coefficients, so equality at the pin is the exact identity
\(\det(zI-V(X)^T)=\det(zI-U(X)^T)\) on the joint complex torus.

## The actual secular monodromy is transitive

Use the native inputs of TRACE-826 §5.2: no three of the \(A\)-frequency vectors \(\nu_i\) are rationally collinear; all principal and mixed minors of \(M\) in the actual \(A\)-eigenbasis needed for the wall comparison are nonzero. These properties persist under the choice of a joint rational basis since independent directions preserve the rational affine relations, and the actual family simply ignores the extra coordinates.

At a generic toric weight \(X=t^w y^v\), \(t\to\infty\), there is one actual eigenvalue branch per row in separated scales \(t^{w\cdot\nu_i}\), from dominance of the unique corresponding highest principal subsets. In particular there are generic points where all powered branches \(\lambda_i^T\) are distinct. At a generic crossing wall the tied groups have size at most two, possibly several distinct-height pairs at the same wall. The two-row rescaled secular polynomial of a tied pair is that of its row-scaled Schur complement after removing the higher rows. Its discriminant is proportional to \((Y+1)^2-4\rho Y\), with \(Y\) the nonzero relative row multiplier, and \(\rho\notin\{0,1\}\). The nonzero determinant of the pair Schur complement gives \(\rho\ne0\); its two off-diagonal entries are ratios of nonzero mixed minors, giving \(\rho\ne1\). Thus the discriminant has two simple nonzero zeros and a local loop about either zero swaps the two pair branches. In the actual finite large-t polynomial this persists by the same Rouché/implicit perturbation and separation of wall scale groups in TRACE-826 §5.2. If branch points of different pairs coincide, a loop swaps all coincident pairs, which are disjoint; **it still maps each particular incident row branch to its partner**, so no isolation of a single swap is needed for transitivity. Finite étale power changes in the transverse coordinate do not remove a local loop at a nonzero branch point.

For detail on why these pair moves suffice, color each branch by its orbit under continuation over the full joint torus outside the discriminant. Along a generic piecewise linear weight path from an initial weight to its negative, the row ordering of the separated scales changes only by adjacent exchanges of such tied pairs. At each exchange the two orbit colors coincide: a local loop sends either of these branches to the other. Hence the colors at ordered rank positions do not change as the weight crosses the wall, even if several disjoint pairs exchange. Every adjacent rank cut \(k,k+1\) must exchange at some wall along the path because the initial top \(k\) set and final reversed top \(k\) set are different for \(1\le k<N\). At such a crossing the fixed colors at ranks \(k\) and \(k+1\) coincide. Thus all initial colors are equal and the monodromy is transitive. This uses only the native simple-wall moves, not the sparse bridge isolation needed in TRACE-826 for stronger multiplicative-relation statements.

The additional excluded divisor where distinct actual roots have equal \(T\)-th powers does not change this transitivity: at generic separated toric scales the powered roots are distinct, and the wall loops and their connecting paths can avoid the additional complex divisor by a small generic deformation without changing actual-root monodromy. Equivalently on each transverse complex y-line the additional collisions are isolated, and small loops around the relevant ordinary branch points can be chosen in the complement. Auxiliary secular discriminant points are already excluded by powered simplicity on this common open set.

## Power equality then enforces a single scalar lift

At a base point in this generic open set, label the \(N\) actual branches \(\lambda_i\). There is exactly one auxiliary branch whose power equals each \(\lambda_i^T\); on a connected small neighborhood it is \(\zeta_i\lambda_i\), where the constant \(\zeta_i\) is a \(T\)-th root of unity. Along any closed continuation loop, if the actual branch i is sent to branch j, the auxiliary branch is analytically sent to \(\zeta_i\lambda_j\). Uniqueness of the auxiliary branch above \(\lambda_j^T\) forces \(\zeta_i=\zeta_j\). The transitivity proved above makes all \(\zeta_i\) one common \(\zeta\). The characteristic identity \(\operatorname{spec}V(X)=\operatorname{spec}(\zeta U(X))\) then holds identically by analytic continuation of the symmetric coefficients. Evaluate at \(X=(1,\ldots,1)\), where both operators are the same \(M\). Its exact native trace is nonzero: using the displayed frozen kernel, \(\operatorname{Tr} M=N^{-1/2}\sum_{x\bmod N}e_N(-2^{-1}x^2)\), whose absolute value is one by the elementary Gauss sum identity for N odd and \(2^{-1}\) a unit. Thus \(\operatorname{Tr}M=\zeta\operatorname{Tr}M\) forces \(\zeta=1\). Restricting the joint variable to \(X_k=e^{is b_k}\) proves the stated spectral identities for all s.

This excludes an alternate algebraic Hamiltonian with a different one-step spectrum but the same powered eigenvalue multiset. The argument does not identify \(A'\) from these spectral data: for example a fixed algebraic unitary commuting with M can conjugate the pair without changing any characteristic polynomial. If equality is instead of the powered matrices themselves, the separate commutator differentiation proof gives \(A'=A\). Neither result yields a stable numerical inverse to the power map or the pinned form-factor limit.


The same characteristic-only proof works with **any positive integer power** \(m\) in place of \(T\): it uses only generic separation of the \(m\)-th powers, transitivity, and \(\operatorname{Tr}M\ne0\), not the bare Pell identity. Negative powers reduce to positive powers by inversion of their nonzero eigenvalues. The toric argument also proves irreducibility of the literal one-step secular polynomial over the complex rational function field of any joint phase torus formed in the proof.


### Algebraic site masks cannot produce a nontrivial power lift

The toric transitivity and common-\(\zeta\) part do not depend on the alternate family having the same \(M\) at \(X=1\); that condition was used only to force \(\zeta=1\). For any invertible constant diagonal algebraic site mask D, apply the same proof to \(V(X)=DU(X)\). If \(V(t_0)^m\) and \(U(t_0)^m\) have exactly the same characteristic polynomial, it follows that \(D U(t_0)\) is isospectral to \(\zeta U(t_0)\) for one \(\zeta^m=1\). The already established algebraic site-mask trace injectivity (TRACE-457, applicable \(7\nmid N\)) then forces \(D=\zeta I\). The same statement for an auxiliary scalar multiple \(\omega D\) is valid when the power spectra agree: their determinant equality first forces \(\omega\) algebraic. This excludes every nonuniform site-mask power lift even if only the \(m\)-th eigenvalue multiset is matched, without any quantitative separation claim.


### The generator's simple eigenvalue multiset is also fixed

For alternate \(V=e^{isA'}M\) with the same M, the conclusion determines more than the one-step spectra. Indeed the native one-step trace Laurent polynomial is
\(\sum_i \operatorname{Tr}(P_iM)X^{\nu_i}\), and every one of its N distinct monomial coefficients is nonzero by the one-by-one principal-minor part of the actual FM-008/TRACE-826 theorem. Trace equality forces the alternative trace polynomial to contain these same N distinct frequencies. An N-dimensional Hermitian generator has at most N distinct eigenvalues, so \(A'\) is simple and its entire eigenvalue multiset equals that of \(A\). With the labels matched by the frequency, also \(\operatorname{Tr}(P'_iM)=\operatorname{Tr}(P_iM)\) termwise. This does not identify the eigenvectors, as constant conjugations commuting with M can preserve both families of spectral data.


### Exact classification within the literal momentum-translation phase family

Fix \(z\in\mathbb R/\mathbb Z\) with \(e^{2\pi iz}\) algebraic and take \(A'=A_{(0,z)}\), the actual translated generator. Then equality of powered characteristic polynomials is possible precisely for \(z=0\) or \(z=\alpha/\pi\pmod1\), where \(e^{i\alpha}=(-3+4i)/5\) is the original hopping phase. In both cases the one-step spectra agree exactly; the latter case is a transpose, not a nonuniform root reassignment.

Indeed the preceding theorem gives equality of the one-step trace families, so at \(s=0\) their first derivatives give \(\operatorname{Tr}(A'M)=\operatorname{Tr}(AM)\). Completing the square in the original quadratic kernel gives, in the raw Weyl convention (modular fractions),
\[
 \operatorname{Tr}(T_N(\ell,k)M)
    =\operatorname{Tr}M\, e_N(k^2/2-\ell^2/4).
\]
To see this directly, substitute \(M_{x+\ell,x}\) in the trace and combine its phase with \(k(x+\ell/2)\). The x terms become \(-x^2/2+(k-\ell/2)x\), and the completed-square constant is \(k^2/2-\ell^2/4\). The p-dependent ordinary-midpoint coefficients are those of \(r(q+1/2)\cos(2\pi p-\alpha+2\pi z)/100\); converting to the raw Weyl basis reverses the \((-1)^k\) from \(q+1/2\). Hence their contribution to \(\operatorname{Tr}(A'M)\) is a nonzero constant times \(\cos(2\pi z-\alpha)\) with coefficient
\[
  \frac{\operatorname{Tr}M\,e_N(-1/4)}{100}
    \left[1+e_N(h)-e_N(49h)-\tfrac12e_N(64h)-\tfrac12 e_N(36h)\right],
       \qquad h=2^{-1}\pmod N.
\]
The five exponents are distinct modulo every \(41^n\) (already the unscaled exponents are distinct modulo 41). The bracket cannot vanish: the degree-\(<N\) rational polynomial of these five terms evaluated at a primitive \(N\)-th root would be divisible by \(\Phi_{41^n}\), which forces every nonzero exponent class modulo \(N/41\) to have all 41 lifts of the same coefficient. Equality with the actual z=0 therefore forces \(\cos(2\pi z-\alpha)=\cos\alpha\), giving the two cases. At the second phase the real diagonal potential is unchanged and the two Jacobi hopping phases are exchanged, so \(A'=A^{\mathsf T}\); \(M=M^{\mathsf T}\) by its kernel and \(e^{isA^{\mathsf T}}M=(M e^{isA})^{\mathsf T}\) is isospectral to \(e^{isA}M\).

### All literal torus translations, not just momentum shifts


For \(n\ge2\) the same classification holds if \(A'=A_{z_q,z_p}\) is the fully translated midpoint symbol, with both coordinate characters algebraic. Precisely, equality of powered characteristic polynomials occurs only for \((z_q,z_p)=(0,0)\) or \((0,\alpha/\pi)\pmod{\mathbb Z^2}\). In particular for an actual \(N\)-grid Weyl translation the first is the only possibility: \(e^{2i\alpha}=(-7-24i)/25\) is not an algebraic integer in \(\mathbb Q(i)\) and hence not a root of unity.

For proof the one-step family spectral identity gives \(\operatorname{Tr}(A'M^j)=\operatorname{Tr}(A M^j)\) by differentiating \(\operatorname{Tr}U(s)^j\) at zero for every positive integer j. For \(5\nmid j\), write \(S^j=\left(\begin{smallmatrix}a&b\\ b/2&a\end{smallmatrix}\right)\), using the original raw Weyl covariance. The bare power arithmetic gives that \(a-1\) and \(b\) are units modulo \(N\): the split expanding eigenvalue has order 5 modulo 41, and neither its j-th power nor its square is 1 there. The native covariance and Schur uniqueness give the standard flat kernel of this matrix up to a scalar; in the present convention its exponent is \(-b^{-1}[(a/2)x^2-xy+(a/2)y^2]\) modulo \(N\). Completing the square as above gives the general identity
\[
  \operatorname{Tr}(T_N(\ell,k)M^j)
     =\operatorname{Tr}M^j\, e_N\!\left(\gamma_j(2k^2-\ell^2)\right),
       \qquad \gamma_j=\frac{b}{8(a-1)}\pmod N.
\]
Indeed the raw quadratic x coefficient is \(-(a-1)/b\), a unit, so \(\operatorname{Tr}M^j\ne0\) by the same Gauss magnitude argument, and the completed-square constant is \(bk^2/[4(a-1)]-(a+1)\ell^2/(4b)\). Since \(a^2-b^2/2=1\), this is the displayed \(\gamma_j\) combination. Define \(w=b/(a-1)\); the relations \(w^2-2=4/(a-1)\), \(a=1+4/(w^2-2)\), \(b=w(a-1)\) show that \(\gamma_j=w/8\) identifies the matrix \(S^j\). Consequently for the \(4N/41\) residues \(j\) modulo the actual bare period \(T\) that are nonzero modulo 5, all \(\gamma_j\) are distinct.

Write \(u=e^{2\pi iz_q}\), \(v=e^{2\pi iz_p}\), and \(\kappa_{k,\ell}\) for the actual raw generator coefficients (equivalently ordinary coefficients times \((-1)^{k\ell}\)); translation multiplies by \(u^k v^\ell\) in either convention. The Fourier support has \(|k|\le9,\ |\ell|\le1\). Hence grouping the trace derivative difference by \(Q=2k^2-\ell^2\) gives a Laurent polynomial
\[
 P(Y)=\sum_{Q\in[-1,162]}Y^Q
          \sum_{2k^2-\ell^2=Q}\kappa_{k,\ell}(u^k v^\ell-1)
\]
which vanishes at all \(Y=e_N(\gamma_j)\) above. The polynomial \(Y P(Y)\) has degree at most 163, and \(4N/41\ge164\) if \(n\ge2\), so every coefficient vanishes. The \(Q=-1\) coefficient involves only \(k=0,\ell=\pm1\), and gives \(\cos(2\pi z_p-\alpha)=\cos\alpha\). The \(Q=1\) coefficient involves only \(k=\pm1,\ell=\pm1\), where the nonzero raw envelope coefficients \(\hat r_{\pm1}\) coincide and are real. It gives \(\cos(2\pi z_q)\cos(2\pi z_p-\alpha)=\cos\alpha\), hence \(z_q=0\) modulo one since \(\cos\alpha=-3/5\ne0\). The remaining two phases and their sufficiency are the momentum classification. This argument uses full exact powered characteristic equality, not approximate trace similarity or a single power trace.


For \(n\ge3\) the last coefficient test is quantitatively well-conditioned **at the bare coupling slope**. The map \(j\mapsto\gamma_j\bmod 41\) takes four distinct residues on \(j=1,2,3,4\bmod5\), by the same Cayley reconstruction modulo 41. Each such class has \(N/41\) distinct lifts by injectivity at level N, hence **all** lifts in that residue. Therefore the discrete average of \(e_N(\gamma_j(Q-Q'))\) over \(5\nmid j\bmod T\) is exactly \(\mathbf 1_{Q=Q'}\) for the frequencies \(Q,Q'\in[-1,162]\), since \(N/41>163\) and on each residue the inner progression character sum vanishes. Moreover \(|\operatorname{Tr}M^j|=1\) on these j. With \(G_Q(z)\) denoting the coefficients of \(P\) above, one therefore has the exact Parseval identity
\[
 \operatorname{Av}_{5\nmid j\bmod T}
         \left|\operatorname{Tr}\big((A_z-A)M^j\big)\right|^2
       =\sum_{Q=-1}^{162}|G_Q(z)|^2 .
\]
In particular its square root is bounded below by
\[
 c\left(d_{\mathbb T}(z_p,\{0,\alpha/\pi\})
                           +d_{\mathbb T}(z_q,0)^2\right).
\]
Indeed the \(Q=-1\) cosine difference has only the two stated simple zeros in \(z_p\), and the \(Q=1\) coefficient controls \(1-\cos(2\pi z_q)\) whenever the p-cosine is bounded away from zero. If it is not, the \(Q=-1\) difference already has a fixed positive amplitude. The left side measures the derivatives of the actual one-step trace families at coupling zero, after division by \(j\); this uniform conditioning must not be read as recovering those slopes stably from their approximate powered eigenvalue multisets at the far nonzero literal pin. The exact transfer from that pin remains qualitative Lindemann--Weierstrass.
