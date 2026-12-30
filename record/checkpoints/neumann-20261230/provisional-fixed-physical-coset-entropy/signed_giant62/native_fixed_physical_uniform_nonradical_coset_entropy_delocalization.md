# Uniform equal-clock cancellation on coherent displacement cosets of the actual fixed-coupling map

Use the original noiseless map at the **fixed physical** \(\tau=10^{-80}\), \(N=41^n\to\infty\), \(5N/4\le m\le7N/4\). Write \(G=\operatorname{Fix}(L^m)\) on the two-torus, \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\Lambda=3+2\sqrt2\), and \(\beta_X\) for the actual unmarked winding amplitude, including its phase. Set \(C(v)=\sum_X\beta_X\overline{\beta_{X+v}}\). For **any** \(L\)-invariant subgroup \(H\le G\), put \(E_H=\exp(H)\) (the exponent, one for the trivial subgroup) and define
\[
  D_{H,\rho}(u)=\sum_{h\in H}\rho(h)\,C(u+h),\quad
  Q=\operatorname{ord}_{G/H}(u+H),\quad
  T_\rho=\min\{j\ge1:\rho\circ L^j|_H=\rho\}.
\]
The trivial character has \(T_\rho=1\). Translating the representative by an element of \(H\) changes only the unit phase. Let \(D^{\rm pr}_{H,\rho}(u)\) be the same sum retaining exactly pairs of roots on **different full length-\(m\) primitive orbits**. We consider only \(u\notin H\), hence no zero displacement inside. This is a linear score on the *original* signed interference; \(\rho=1\) entails no extra phase at all.

**Uniform fixed-map theorem.** Uniformly over such groups with \(\log E_H=o(m/\log(2m))\) and over every nonzero coset and character (equivalently one may impose a sufficiently small fixed multiple in this exponent bound),
\[
 \boxed{\quad |D^{\rm pr}_{H,\rho}(u)|\
    \le C_\tau \min\left(1,{\sqrt{T_\rho}\log(2N)\over\sqrt N}\right).\quad} \tag{1}
\]
The same bound holds without exclusions. In particular every ordinary unmarked coset score is \(O_\tau(\log(2N)/\sqrt N)\), even for a subgroup whose **size is much larger than any power of \(N\)**. Both the offset and such invariant subgroups may be chosen separately after looking at the scores. At exponentially large relative order, \(\log Q\ge d m,\ d>0\), the logarithm in the numerator improves to \(C_d\sqrt{\log(2N)}\). The implicit fixed physical constants are not effective claims about any particular small level.

For the actual radical \(K_m=G[N]\) this also gives the stronger canonical adaptive deletion
\[
 {1\over N^2}\sum_m w(m/N)\sum_{\ell=1}^{h_m}
       |D^{\rm pr}_{K_m,\rho_{m,\ell}}(u_{m,\ell})|
 \ \le C_\tau\, {\max_m h_m\,\log(2N)\over N^{3/2}}.                  \tag{2}
\]
Here the cosets are nonradical, \(w\) is the bounded canonical nonnegative tent, and even the within-coset characters can be chosen independently after seeing all the original amplitudes. Unit absolute prefactors and within-coset linear combinations with Fourier coefficient \(\ell^1\)-norm at most one are also allowed. Thus **any** \(o(N^{3/2}/\log N)\) such cosets per clock are negligible. At relative orders \(\log Q\ge d m\) this improves to \(o(N^{3/2}/\sqrt{\log N})\). For unmarked cosets (2) also holds when using different admissible invariant \(H\)'s; the displayed estimate is for a sum of scores, so an ordinary union has this interpretation when the cosets are disjoint. A single direction bound times \(|K_m|\) does not yield this uniform grouped result. The previous all-character coset estimate a7cceb79 was \(1+o(1)\), with canonical capacity \(o(N)\). The present estimate is for the literal fixed-\(\tau\) infinite tower, **not** weak-step perturbation. It does not evaluate the sum over the exponentially many remaining cosets or prove BGS.

## 1. Positive densities on individual affine dual fibers, including their correct isotropy

Let \(p_\chi=\sum_{X\in G}\beta_X\overline{\chi(X)}\). The exact common plane/fiber identity TRACE690 (B4), with zero insertion, identifies these as the compatible return traces (up to a common harmless phase); its characters run over all of \(\widehat G\). In particular \(|p_\chi|\le N\) by finite unitary dimension. The cyclic rebase of that identity, or cyclic invariance of \(\beta_X\), gives \(|p_{\chi\circ L}|=|p_\chi|\) at every character, not just at the native pin. With \(A_\rho=\{\chi:\chi|_H=\rho\}\) nonempty, orthogonality and the finite Fourier convention give exactly
\[
 D_{H,\rho}(u)=\mathbb E_{\chi\ {\rm uniform\ on}\ A_\rho}
                   |p_\chi|^2\overline{\chi(u)}.                       \tag{3}
\]
Indeed \(C(v)=|G|^{-1}\sum_\chi|p_\chi|^2\overline{\chi(v)}\); the \(H\)-sum selects the indicated restriction with multiplier \(|H|\). The uniform measure on this torsor is a probability, not the unnormalized restriction from the full dual. Every character of a finite abelian subgroup extends; equivalently the restriction fibers all have cardinal \(|G|/|H|\).

The native diagonal \(C(0)=1+O(e^{-c_\tau m})\) is TRACE501. The actual TRACE899 §2 mixed-order inequality is stronger than its radical corollary: for every fixed \(A>0\), some \(c_{A,\tau}>0\) yields
\[
 \sum_{v\in G:\,2\le \operatorname{ord}(v)\le
              \exp(c_{A,\tau}m/\log(2m))}
     W(v)=O_{A,\tau}(m^{-A}),\qquad
           W(v)=\sum_X|\beta_X\beta_{X+v}|.                             \tag{4}
\]
This is its separated-time Gibbs/centered-winding block bound on the actual physical moduli; no kick Taylor or random phases are being assumed. In particular \(D_{H,\rho}(0)=1+O_{A,\tau}(m^{-A})\) simultaneously, since \(H\setminus\{0\}\) lies in (4). For a specific fixed-small-multiple exponent assumption here and subsequently it suffices to take \(A=6\). The all-\(A\) version uses the displayed little-o hypothesis. The probability \(d\mu=|p_\chi|^2\,d\lambda_\rho/D_{H,\rho}(0)\) relative to uniform \(\lambda_\rho\) on this torsor has density \(\le2N^2\). Both this probability and its reference are invariant under \(\chi\mapsto\chi\circ L^{T_\rho}\); invariance under a single step on every nontrivial \(\rho\) is **not** presumed. A nontrivial torsor causes no phase loss in (3).

## 2. A determinant bound gives an order-adaptive dissociated orbit without geometric packing

For any positive integer \(T\), consider the \(h\) points \(u,L^Tu,\ldots,L^{(h-1)T}u\) in \(G/H\). If a nonzero signed subset relation held there, the polynomial \(P(X)=\sum_{j=0}^{h-1}\varepsilon_j X^{jT}\), \(\varepsilon_j\in\{-1,0,1\}\) not all zero, would satisfy \(P(L)u\in H\). Its integer determinant \(B=P(\Lambda)P(\Lambda^{-1})\) is nonzero: largest nonzero power dominates geometrically at \(\Lambda^T>2\), and the smallest, after stripping its power, dominates at \(\Lambda^{-T}<1/2\). Also
\[
 0<|B|\le {\Lambda^{hT}\over\Lambda^T-1}\,{1\over1-\Lambda^{-T}}
             \le {\Lambda^{hT}\over4},
\]
using \((\Lambda-1)^2=4\Lambda\). The integral adjugate \(\operatorname{tr}(P(L))I-P(L)\) preserves \(H\), since \(L\) does. Applying it yields \(B u\in H\), hence \(Q\mid B\). Thus no such relation exists whenever \(\Lambda^{hT}\le Q\); in particular the points are distinct and dissociated. This is an elementary order *inequality*, not a procedure for finding the order of an unknown element.

Take \(T=T_\rho\). If \(Q\ge\Lambda^{2T}\), let \(h=\lfloor\log Q/(T\log\Lambda)\rfloor\), so \(h\ge\log Q/(2T\log\Lambda)\). Under \(\lambda_\rho\) every nonempty signed product of the selected evaluation characters has mean zero, since its total argument is outside \(H\); this remains true on the affine dual torsor, without pretending its characters are independent. Invariance makes \(a=\mathbb E_\mu\overline{\chi(u)}\) identical on all \(h\) dates. Put \(X_j=\tfrac12\operatorname{Re}(\bar a\,\overline{\chi(L^{jT}u)})\) and \(R=\prod_j(1+X_j)>0\). Dissociation gives \(\mathbb E_{\lambda_\rho}R=1\). Jensen applied to \(R/(d\mu/d\lambda_\rho)\) on the support of \(\mu\) gives \(\mathbb E_\mu\log R\le D(\mu\|\lambda_\rho)\le\log(2N^2)\). Each \(|X_j|\le1/2\), \(\mathbb E_\mu X_j=|a|^2/2\), \(\mathbb E_\mu X_j^2\le |a|^2/4\), and \(\log(1+x)\ge x-x^2\) there. Therefore \(h|a|^2\le4\log(2N^2)\). This is the elementary signed winding entropy inequality applied on the correct *conditional* torsor. When \(Q<\Lambda^{2T}\) just use \(|a|\le1\); after absolute constants both cases give
\[
  |D_{H,\rho}(u)|\ \le C\min\left(1,
          \sqrt{T_\rho\log(2N)/\log(2Q)}\right).                         \tag{5}
\]
In particular high relative orders have stronger cancellation. No summation of a uniform bound over the full dual group occurred.

## 3. Complete low-order union erasure, primitive exclusions, and arithmetic average

Fix \(A=6\) in (4), choose a sufficiently small \(\gamma>0\). For \(\log E_H\le\gamma m/\log(2m)\), if also \(\log Q\le\gamma m/\log(2m)\), each \(u+h\ne0\) has order dividing \(Q E_H\): indeed \(Q u\in H\). Thus its entire coset is in (4), and \(|D_{H,\rho}(u)|\le C_\tau m^{-6}\), **without** paying \(|H|\) times (4). On the complementary orders (5) yields (1). For primitive exclusion, at every nonzero displacement at most \(3m\Lambda^{m/2}\) pairs have an improper shore or the same full orbit by actual torus-kernel counting; \(\sup|\beta_X|^2\le C_\tau e^{-(\log\Lambda-\kappa)m}\) with \(\kappa<\frac12\log\Lambda\) by TRACE1958 §4 / TRACE1910, as in a7cceb79. Since \(H\) sits inside the two-coordinate \(E_H\)-grid, \(|H|\le E_H^2=\exp(o(m))\) under either stated exponent assumption. The total difference on each coset, even after absolute values, is \(O_\tau(e^{-c_\tau m})\). This proves (1) and the higher-order refinement for the genuine full-distinct primitive pairs.

Finally on \(K_m=G[N]\), the split integral \(41\)-power calculation of TRACE980 / 358497db gives \(K_m=0\) if \(5\nmid m\), and otherwise it is the full grid of exponent \(41^{\min(n,1+v_{41}(m))}\). Indeed the two bare eigenmultipliers are inverse units, both have residual order five, and their fifth powers minus one have valuation one. The order of \(L\) on the \(41^j\) grid is \(5\cdot41^{j-1}\). Thus every \(T_\rho\le5\cdot41^{v_{41}(m)}\), also for the trivial group. Even though a few clocks may have \(T_\rho\) of order \(N\),
\[
 \sum_{5N/4\le m\le7N/4}\sqrt{41^{v_{41}(m)}}\le
 \sum_{j\le n}41^{j/2}\left\lfloor{2N\over41^j}\right\rfloor
 \le {2N\over1-41^{-1/2}} .
\]
Combining (1) with this summation proves (2). For \(H\) varying and \(\rho=1\) no period budget is required. Irregular masks on individual displacements of a coset with uncontrolled Fourier \(\ell^1\) norm are not covered. The large untouched nonradical library and the quantum value of its sum remain open.

**Direct sources.** TRACE690 (B4 and cyclic rebasing), TRACE501 physical diagonal, TRACE899 §2 mixed-order *absolute* erasure, the elementary Riesz entropy argument in physical_uniform_signed_winding_entropy_20261204 §1, TRACE1958/1910 genuine single-root modulus and same/full primitive exclusions as in a7cceb79, TRACE980 / 358497db split grid periods. TRACE1908's coarse affine estimate averages distinct clock tuples; the present theorem bounds the actual grouped *equal-clock* signed score uniformly. No new external scientific contract.
