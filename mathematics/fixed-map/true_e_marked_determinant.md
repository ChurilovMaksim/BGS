# A marked determinant for all true intensity-remainder wings

This note extends the [proper pure-\(J\) comparison](pure_j_charged_neutral_cancellation.md) to all numbers of true remainder wings in the same geometrically pre-vetoed joint-zero positional projection. The eigenvalues and eigenvectors are those of the literal fixed map; no indexed-neutral projection is performed in the bound. A **true** wing means an original terminal corridor in the \(J+(P-J)\) expansion, before the correction-chain erasure described below.

For odd \(N\), let \(L=1+\lceil\log N/8\rceil\), \(t=L-1\), \(\beta=N/L\), \(P=|U|^2\), \(J=\mathbf1\mathbf1^{\mathsf T}/N\), and \(E_0=P-J\). The [physical intensity gap](position_chain_mixing.md) gives \(\|E_0\|\le \rho<10^{-63}\) eventually. Let \(\mathcal E_m(\xi)\) be the true remainder-wing part, with original wings marked by \(\xi\), excluding the separately grouped full rotations and constant-offset renewal. Then
\[
 \limsup_{\substack{N\to\infty\\N\ {\rm odd}}}
 \sup_{\substack{1\le m\le2N\\|\xi|\le N^8}}
 \beta^{-1}\log(1+|\mathcal E_m(\xi)|/m)\le1.15 .
\tag{1}
\]
At the physical value \(\xi=1\), the same pressure bound holds for the entire indicated positional joint-zero projection after adding its pure-\(J\) part and the ordinary constant-offset/rotation ramp. The ramp statement is not a new uniform assertion at arbitrary \(\xi\). The result neither bounds positive joint defect or actual extra dictionary guards nor gives an \(O(m)\) estimate, pair correlation, or Sine₂.

## 1. Genuine correction chains

Start from the exact paired-packet right-extension decomposition used for the proper pure-\(J\) calculation. A \(J\)-winned trailing eligibility gate vanishes by ordinary stochasticity. A common \(J\) seam sends the constant \(1\) into the common successor start and so vanishes when its successor is an \(E\) wing. The other \(J\) seams erase exactly before \(J\)-contact survivors. Each \(J\) survivor has corridor length \(t\), and an original \(E\) corridor has \(E_0^{t+a(L+1)}\), \(a\ge0\). Rooting, clock order, and common-successor agreement persist under this erasure; internal erased vertices have unique common predecessors in both orders.

For an \(E\) departure first allow all positive free gap pairs. For both gaps at least two include the exact subtractive right extension; the extra paired step uses \(E_0^nP=E_0^{n+1}\) and contributes one common \(z\). After extracting a baseline \(z^L\), the kernel is
\[
M(z)=E_0^t(I-zE_0)(I-z^{L+1}E_0^{L+1})^{-1}.
\]
On a common successor this has included a forbidden \(1/1\) departure and the excess subtraction at the \(2/2\) seam. The correction before the negative packet sign is exactly \(-E_0M(z)\): the two common matching connectors are \(-E_0^{n+1}\) and \(+zE_0^{n+2}\) before summing \(n\). A correction into \(J\) vanishes by zero row sum. Ordered common correction chains into a live \(E\) thus dress it to
\[
M_\xi(z)=\xi M(z)(I-\xi z^L E_0M(z))^{-1},
\qquad \|M_\xi(z)\|\le C|\xi|\rho^t
\]
on \(|z|\le1,\ |\xi|\le N^8\); the terminal live wing's sign and baseline clock are kept outside. This formula counts the *original* wings. Cycles with no \(J\) are not inserted in the marked determinant below.

## 2. Deletion of live wings and an exact finite integral

There are \(q\ge1\) surviving ordinary \(J\) packets and \(r\ge1\) live \(E\) packets. Root at a \(J\) survivor, giving \(m^2/q\) in the two histories. Label the live \(E\)'s temporarily, giving a final division by \(r!\). Deleting them gives two \(q\)-cycles; every pair of ordered lists of inserted live labels on their edges recovers the original orders, when each live label appears exactly once in each history.

Fix the actual coordinate pair \((b_i,e_i)\) of live wing \(i\), with weight \(M_\xi(z)_{b_i e_i}\), and use \(K_i=|b_i\rangle\langle e_i|\) in the coordinate basis. Put
\[
G=(1-xy)(I-xU)^{-1}(I-yU^*)^{-1},\quad
A_x=U(I-xU)^{-1},\quad A_y=U^*(I-yU^*)^{-1},
\]
\[
C_x=(I-\textstyle\sum_i t_i K_i A_x)^{-1},\quad
C_y=(I-A_y\textstyle\sum_i s_i K_i^{\mathsf T})^{-1},\quad
\widetilde G=C_y G C_x .
\]
The two ordered lists are exactly the squarefree marker coefficient \([\prod_i t_i s_i]\). Each minimum free step after live \(E\) was already counted in its \(z^L\); \(A_x,A_y\) restore its remaining actual flights with the correct orientations. Every ordinary contact still has at least one outgoing gap one, giving \(G\). A common-successor \(1/1\) veto with no live insertions is the usual singleton subtraction. If both lists start with the same live \(E\), the \(1/1\) outgoing contraction from \(J\) is constant at that shared start, whose only other occurrence is as a column-summed start of \(M_\xi\); it vanishes. These facts cover all common-successor cases.

Each relative cycle now gives a trace of a power of the same matrix \(\widetilde G\). The same [beta-integrated cycle identity](indexed_neutral_joint_zero.md) on the \(q\) ordinary labels gives
\[
D(T;\widetilde G)=e^{-NT}\frac{\det(I+vT\widetilde G)}
                                  {\det(I-(1-v)T\widetilde G)}.
\]
Use \(T=-Yz^L/N\), \(x=\sqrt z\,e^{i\varphi}\), \(y=\sqrt z\,e^{-i\varphi}\), and average \(\varphi\). The full mixed coefficient divided by \(m^2\) is the time coefficient of the \(e^{-Y}dY/Y\,dv\) moment of
\[
 \sum_{r\ge1}\frac{(-z^L)^r}{r!}
 \sum_{(b_i,e_i)}
 \prod_i M_\xi(z)_{b_i e_i}\,
 [\prod_i t_i s_i]D(-Yz^L/N;\widetilde G).
\tag{2}
\]
Rooting changes \(q!\) to \((q-1)!\), the moment in \(Y\); it does not change it to a moment of \(q+r\). Take time coefficients before the moment. The \(Y\)-degree is at most \(\lfloor m/L\rfloor\), with no constant term; the \(r\)-sum can be cut at the same value before coefficient extraction. Thus (2) uses the same exact positive Gauss–Laguerre quadrature as the unmarked bound. The accompanying modular replay tests the common corrections and squarefree determinant insertions separately.

## 3. Marker disks without numerator inversion

At each quadrature node use precisely the pole-free circles of the [charged pure-\(J\) bound](pure_j_charged_neutral_cancellation.md). Write \(t_c=Yz^L/N\), \(k=1-v\), \(D_0=(I-xU)(I-yU^*)\), and \(D_s=D_0+s t_c(1-z)I\). By multiplying the two determinants on the left by \(C_y^{-1}\), on the right by \(C_x^{-1}\) and then by \(D_0\), their exact ratio becomes
\[
\frac{\det(D_{k-1}+\Delta D_0)}{\det(D_k+\Delta D_0)},
\qquad \Delta=C_y^{-1}C_x^{-1}-I .
\tag{3}
\]
No division by an unperturbed numerator is used.

Give all \(2r\) markers radius \(c/(rL^8)\). The bare geometric inverse norms are \(O(L)\) on and inside the circle, and each \(K_i\) has norm \(1\), so \(\|\Delta D_0\|=O(L^{-7})\). The previously certified denominator radial gap gives \(\|D_k^{-1}\|=O(L^2)\) on the boundary. The perturbed determinant is at least \(|\det D_k|\exp[-O(NL^{-5})]\) in modulus and is nonzero there; continuation in the markers preserves the unmarked filled-disk zero count.

For the numerator, the product of perturbed singular values is bounded by the product of the original singular values each enlarged by \(CL^{-7}\). In the actual eigenbasis the latter factors are
\[
 |\zeta/r|\,|1-r e^{i\theta}|\,|1-r e^{-i\theta}|,\qquad |r|\le1 .
\]
Clip only the radius of \(r\) at \(1-\eta\), \(\eta=L^{-2}\), obtaining \(r'\). The inequality
\[
 |1-r e^{\pm i\theta}|\le (1-\eta)^{-1/2}|1-r'e^{\pm i\theta}|
\]
follows by writing the squared modulus as \((1-u)^2+2u(1-\cos\vartheta)\). The padded product is at least a constant times \(\eta^2\), so this enlargement costs \(O(N(\eta+L^{-7}/\eta^2))=o(\beta)\) in logarithms. Apply the same numerator one-sided Chebyshev bound at \(|r'|\); its mean only decreases, and the original scalar \(|\zeta/r|\) is retained. The certified charged \(1.15\) boundary exponent therefore holds uniformly on the marker disks, up to \(o(1)\) on the \(\beta\) scale.

Cauchy extraction of \(2r\) markers costs \((CrL^8)^{2r}\). Summing actual endpoint weights costs \(CN^2|\xi|\rho^t\) per wing. Including \(1/r!\) and \(r\le2N\) gives the summable factor
\[
 (CN^3L^{16}|\xi|\rho^t)^r .
\]
Its base tends to zero uniformly on \(|\xi|\le N^8\). The remaining quadrature, angular, and time-normalization factors have the same polynomial costs as in the unmarked proof. This proves (1) for \(q\ge1\).

If every surviving wing is a true \(E\) wing, use the pre-correction-chain representation. Each \(E_0^n\) has a singular-vector decomposition with coefficient sum at most \(N\rho^n\); its vectors act as coordinate diagonal contractions before/after the unitary free flights. The relative contours then have trace at most \(N\) each. With \(p\) survivors this bounds the amplitude by \(N^{c(\pi)-p}(N^2|\xi|\rho^t)^p\), times geometric duration weights. Summing relative cycles costs at most \(\prod_{j=0}^{p-1}(1+j/N)\), by the usual insertion count in the permutation cycle index. The at most \(2p\) free widths cost at most \(\exp(2p\log(CN))\), absorbed by the true-wing factor since \(2+8-63\log(10)/8<-8.13\). This includes all-correction cycles and is negligible at the rate in (1). Finally the number of times in the original bounded smooth weight is polynomial. The entire true-wing contribution therefore cannot supply the opposite leading original-weight indexed-neutral saddle.
