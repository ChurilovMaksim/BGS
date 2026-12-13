# Four-fold real ambiguity at the strict Heisenberg band

Companion to [BGS-TRACE-666](physical_native_raw_clock_supplementary_recovery.md).
12 December 2026. Companion to **raw_clock_short_block_fibers**. This is an exact inverse result **at the physical data**. It concerns what different unitary spectra, or phase profiles in the original generator eigenbasis, can have those data. It is not a claim that the same scalar coupling has several spectra, that an alternative comes from another algebraic scalar coupling, or that the large-dimension form factor has any particular limit.

Use the raw convention of **fixed_model_symmetry_theorem**, \(U(t)=e^{itA_p}M_p\) with \(t=p\tau\), and write \(K_m=|\operatorname{Tr}U(t)^m|^2\), without further normalization. A unitary projective spectrum is an unordered multiset of p points on the circle, modulo a common rotation. Inversion is **not** identified. The strict band is \(p<m<2p\).

## 1. Results

1. Let \(p\equiv1\bmod4\) be prime, \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) of order \(p+1\) modulo p. Assume the p−1 strict-band values are algebraically independent over \(\overline{\mathbb Q}\). For
\[
                           0<|t|\le\frac1{32p^3(p+1)}
\]
the number of unitary projective spectra with these data is a **positive multiple of four**. Distinct inversion pairs must differ on some unobserved clock. In particular the conclusion applies to \(p=5,13,37,53,61,101\) at every real algebraic t in this interval, including \(p\,10^{-80}\). The independence input in these dimensions is **frozen_form_factor_algebraic_freedom**; no infinitude assertion is required.
2. At \(p=5\), for **all real** \(0<|t|\le10^{-24}\), there are **exactly four** such spectra, two inversion pairs. If stars denote the physical pair and primes the other pair, then
\[
                46.18598407
              < \frac{K_{5,*}-K_{5}'}{t^2}
              < 46.18598408 .                                      \tag{B1}
\]
Thus the strict band \(6,7,8,9\) does not determine every intensity even on the unitary locus. Adding just clock 5 does determine all intensities there, and the gap distinguishing the branches is quantified without a transcendence estimate.
3. Still at \(p=5\), for all real \(0<|t|\le10^{-25}\), each of the four spectra is realized by **at least two** distinct relative unitary profiles \(V=\operatorname{diag}(z_j) C\), \(|z_j|=1\), where C is the fixed \(M_5\) in an orthonormal eigenbasis of \(A_5\). Profiles are taken modulo a common scalar. Thus there are at least eight such profiles for the strict band; at least four of them are ruled out on adding clock 5. These are native **generator phases**, not position masks. The p=5 level-gap span is full by **frozen_projective_kronecker**; no congruence restrictions on these relative phases are needed.

## 2. Rounding and the sign count

Write \(R=p+1\). In the raw modular Weyl basis conjugation by \(M_p\) acts by the exact linear permutation associated to S (or its inverse for the opposite adjoint convention), whence
\[
                 |\operatorname{Tr}M_p^m|^2
                     =\#\ker(S^m-I\bmod p).
\]
Here the left side is the trace of the adjoint action. Since \(p\nmid R\), the two eigenvalues of S over a splitting field are reciprocal of exact order R. Consequently \(K_R(0)=p^2\), and \(K_{R+j}(0)=1\) for \(1\le j\le R-3\).

Put \(\epsilon=p^2-K_R(t)\), \(\delta=\max_{1\le j\le R-3}|K_{R+j}(t)-1|\). For \(T_m=\operatorname{Tr}U^m\) the product rule and \(\|A_p\|\le6/5\) give \(|T_m^{(a)}|\le p(6m/5)^a\) for \(a=0,1,2\). Since \(K_R\) has a maximum at zero, Taylor's formula yields
\[
 \sqrt\epsilon\le2pR|t|,\qquad
 \delta\le5p^2R|t|,\qquad
 \delta+2\pi p^2\sqrt\epsilon<1.                                    \tag{B2}
\]
For the last inequality use \(5/(32p)+4\pi/32<1\).

This rounds not only the given data but the entire ray increasing the R-th intensity while leaving the other values fixed. At any unitary preimage on that ray,
\(\sum_{i<j}|z_i^R-z_j^R|^2\le\epsilon\).
Rotate one point to 1. Each point rounds to an R-th root with angular error at most \(\pi\sqrt\epsilon/(2R)\le\pi p|t|\). At \(R+j<2R\) the resulting trace changes by at most \(p\pi\sqrt\epsilon\), so the rounded j-th intensity is less than 2 by (B2). The missing j-indices \(R-2,R-1\) follow by conjugation from \(2,1\), available since \(p\ge5\). If \(n_a\) count the rounded points at the grid sites, Parseval gives
\[
              R\sum_a n_a^2 < p^2+2p = Rp+p .
\]
Thus \(\sum n_a^2=p\) by integrality. All rounded points are distinct, precisely one grid site is missing, and there is no collision anywhere on that ray. This argument used no algebraic genericity.

Now impose the independence hypothesis. Every normalized complex labeled solution \(z_1,\dots,z_{p-1},1\) is algebraically generic: the observed values are Laurent polynomials \((\sum z_i^m)(\sum z_i^{-m})\) in the coordinates and already have transcendence degree \(p-1\). The map has nonzero logarithmic Jacobian at every such point. Indeed the functions themselves are algebraically independent, so the Laurent field is finite separable over their field, and a nonzero Euler derivation cannot kill them all. Evaluation at a generic point preserves the nonzero determinant. The corresponding real angular derivative is invertible too. No candidate can have rotational symmetry or be its own projective inverse; either would impose a nontrivial monomial relation. The finite-fiber argument and reconstruction from all ratios are given in **raw_clock_short_block_fibers**, §§2,4: all positive clocks distinguish any two different inversion pairs.

Use the closed gap simplex \(\{\theta_i\ge0,\ \sum_{i=1}^p\theta_i=2\pi\}\), with normalized roots \(1,e^{i\theta_1},e^{i(\theta_1+\theta_2)},\ldots\), and its smooth intensity map into \(\mathbb R^{p-1}\). The boundary consists of collisions. The signed count of the preimages of the measured value y is zero. To see this, transport y on the above ray to \(y+s e_1\), increasing the first coordinate beyond \(p^2\). A sufficiently small tube misses the image of the boundary, and the final small ball misses the whole image. For a smooth bump \(\phi\) of integral one supported in a sufficiently small ball at the origin, the difference of the top forms with coefficients \(\phi(x-y)\) and \(\phi(x-y-se_1)\) is the exterior derivative of
\[
          \left(\int_0^s \phi(x-y-h e_1)\,dh\right)
                       dx_2\wedge\cdots\wedge dx_{p-1}.
\]
Pull back and apply Stokes. The first integral counts the regular preimages with signs by local change of variables; the second is zero.

Cyclic permutations of gaps preserve orientation since p is odd. Reversal has sign \((-1)^{p(p-1)/2}=1\) since \(p\equiv1\bmod4\); these signs on the sum hyperplane are unchanged because the normal is fixed. Each dihedral orbit of preimages consists of \(2p\) points, all of the same local sign. There must be a positive even number of these orbits, since the physical one exists. Quotienting by cyclic permutations gives the positive multiple of four asserted above. This sign argument does not apply unchanged at \(p=3\).

## 3. The p=5 local normal form

Set \(\omega=e^{i\pi/3}\). The bare spectrum is precisely the six roots except 1. Indeed \(K_6(0)=25\) and the rounding argument give the six-root pattern up to rotation, and \(\operatorname{Tr} M_5=(1+2\zeta_5^2+2\zeta_5^3)/\sqrt5=-1\) fixes the missing root. For a candidate of the strict-band problem rotate its rounded missing site to 1 and then its actual opposite point to \(-1\). Each remaining angle error is at most \(2\pi p|t|\). This gives a representative
\[
 \{-1,\ \omega^{\pm j} e^{i(v_j\pm u_j)}\ (j=1,2)\},\qquad
 w_1=v_1,\qquad w_2=v_2-\tfrac23 v_1 .
\]
It is unique in this chart: any rotation relating two such small deformations is close to a sixth-root rotation by comparing one pair of points. That grid rotation must match the missing site, hence is the identity; the two points fixed at \(-1\) then force the rotation itself to be the identity. This applies throughout the slightly larger angular neighborhood used below. Inversion negates w and fixes u. Write the scaled variable \(x=(u_1,u_2,w_1,w_2)/t\). Every candidate has \(\|x\|_\infty\le60\).

For the angle functions \(K_m(u,w)\) use the reciprocal continuation to complex arguments. Let
\(s_j=\sin(mj\pi/3)\), \(c_j=\cos(mj\pi/3)\),
\(S=\sum s_j u_j,\ C=\sum c_j v_j,\ D=\sum c_j(u_j^2+v_j^2)\), with \(j=1,2\).
For \(5\le m\le9\) the Taylor polynomial through degree two is
\[
       a_m^2-4a_m mS +m^2[-2a_m D+4(S^2+C^2)],
       \qquad a_6=5,\quad a_m=-1\ (m\ne6).
\]
Make the following invertible triangular change of the four band outputs:
\[
\begin{split}
 Y_m&=(K_m-1)/(2\sqrt3\,m),\quad m=7,8,\qquad
 U_1=(Y_7+Y_8)/2,\quad U_2=(Y_7-Y_8)/2,\\
 B_6&=(25-K_6)/72-5(U_1^2+U_2^2),\quad
 B_9=(K_9-1)/162+U_1^2-U_2^2,\\
 Z_1&=(B_6-B_9)/2,\qquad Z_2=(B_6-\tfrac53 Z_1)/3.
\end{split}
\]
For the unmeasured row put
\[
       L=\frac{(K_5-1)/5+(K_7-1)/7}{24}
                         -2U_1^2-3U_1U_2-U_2^2.
\]
Then \(U=u+O(\rho^2)\). The quadratic parts of \(B_6,B_9\) are
\(3v_1^2-4v_1v_2+3v_2^2,\ v_1^2-4v_1v_2+3v_2^2\).
Consequently \(Z_j=w_j^2+O(\rho^3)\) and
\(L=w_1^2/3-w_1w_2+O(\rho^3)\), where \(\rho=\|(u,w)\|_\infty\).

Here are uniform constants. For complex \(\rho\le10^{-10}\), each displacement \(v_j\pm u_j\) has modulus less than \(3\rho\) for \(\rho>0\). In the 25 ordered exponentials defining each \(K_m\) the exponent perturbation is at most \(54\rho\). Since \(e^{54\rho}<2\), the tails after degrees one and two are bounded by \(72900\rho^2\) and \(1312200\rho^3\), respectively. Thus
\[
 |U_j-u_j|\le4000\rho^2,\quad |U_j|\le2\rho,\quad
 |U_iU_j-u_iu_j|\le12000\rho^3 .
\]
The two B errors have constants \(140000,33000\); both Z errors and the L error have constant at most \(150000\).

In scaled coordinates define
\[
 H_t(x)=\left(U(tx)/t,\ Z(tx)/t^2\right),\quad
 L_t(x)=L(tx)/t^2,\quad
 H_0(x)=(x_1,x_2,x_3^2,x_4^2),\quad L_0(x)=x_3^2/3-x_3x_4 .
\]
On the complex polydisc of radius 120 all component errors are at most
\(e=3\cdot10^{-13}\) when \(0<|t|\le10^{-24}\).
Cauchy's one-variable bound in each coordinate gives
\(\|D(H_t-H_0)\|_\infty\le4e/60=2\cdot10^{-14}\)
on the polydisc of radius 60.

## 4. Four real branches and the split at clock 5

We locate the physical point \(x_*\) more precisely, without a numerical diagonalization. For \(j=1,\ldots,5\), put
\[
 P_j=\tfrac16\sum_{h=0}^5\omega^{-jh} M_5^h,\qquad
 b_j=\operatorname{Tr}(A_5P_j),\qquad
 a=(b_1+b_5)/2-b_3,\qquad b=(b_2+b_4)/2-b_3-2a/3 .
\]
The replay constructs the raw Jacobi A using modular half \(3\bmod5\) on its forward bond, and the raw Gauss M, with directed rational square-root bounds for \(\zeta_5,\sqrt5,\omega\). It gives
\[
 .513177600836<a<.513177600837,\quad |b+3/8|<10^{-40},\qquad
             46.1859840752<-240ab<46.1859840753.                   \tag{B3}
\]

Indeed the individual bare angles change by \(t b_j\) up to \(10t^2\). Write \(U=M+V\), with \(\|V\|\le6|t|/5\). The five bare eigenvalues have minimum chord separation 1. By the normal resolvent bound and continuity along the segment in t there is exactly one perturbed point near each and its angular displacement has absolute value at most \(2|t|\). Write its unit eigenvector as \(c e_j+f\), with \(e_j\) the bare unit eigenvector, \(f\perp e_j\). Projection onto the complement gives \(\|f\|\le2\|V\|\), so \(|c|\ge1/2\). The eigenvalue displacement differs from \(\langle e_j,V e_j\rangle\) by at most \(4\|V\|^2\). The latter first-order term is \(it\omega^j b_j\) up to \((6/5)^2t^2/2\); removing the angular exponential costs at most \(2t^2\). These errors add to less than \(10t^2\). Re-centering by the third point yields
\[
   \|x_*\|_\infty<4,\quad
   |x_{*,3}-a|,\ |x_{*,4}-b| \le40|t|,\quad
   |x_{*,3}|,\ |x_{*,4}|>.37 .
\]

For any real solution to \(H_t(x)=H_t(x_*)\) in the radius-60 box, the first two components differ from their physical values by at most \(2e\), and the last two **squares** by at most \(2e\). Thus x lies within \(2\cdot10^{-12}\) in sup norm of one of the four centers
\[
                 c=(x_{*,1},x_{*,2},\ \pm x_{*,3},\ \pm x_{*,4}).
\]
There is exactly one solution in each such neighborhood. In the closed real box of radius \(10^{-10}\) about c put \(D_c=DH_0(c)\) and iterate
\[
             x\ \mapsto\ x-D_c^{-1}\big(H_t(x)-H_t(x_*)\big).
\]
Here \(\|D_c^{-1}\|_\infty<2\). The center moves by at most \(4e\); the derivative norm is bounded by \(2(2\cdot10^{-10}+2\cdot10^{-14})<10^{-8}\). Contraction proves existence and uniqueness, and the preceding component comparison places the solution in the smaller box. Each solution defines a unitary spectrum. The chart is rotation-unique, and inversion pairs opposite signs; all four are distinct.

For either solution in the other inversion pair, the measured coordinates \(U,K_7\) coincide, and hence
\[
          \frac{K_{5,*}-K_5'}{t^2}=120\big(L_t(x_*)-L_t(x')\big).
\]
To leading order the product of the two last coordinates changes sign while their squares are unchanged. On their unit box \(\|\nabla L_0\|_1\le8/3\), so the expression differs from \(-240ab\) by at most
\[
            120\big[2e+(8/3)(2\cdot10^{-12}+80|t|)\big]<10^{-9}.
\]
This proves (B1). In particular it is an exact separation at the small nonzero physical coupling, not a test at zero.

## 5. Realization by unitary generator phases

At \(p=5\) write \(M=M_5,\ A=A_5\) and
\[
 B_j=A^j-\tfrac15\operatorname{Tr}(A^j)I,\quad
 V_\xi=\exp(i\textstyle\sum_{j=1}^4\xi_j B_j) M.
\]
These phases are diagonal in the original generator basis, with determinant one. In real coordinates let \(\Psi(\xi)\) consist of real and imaginary parts of \(\operatorname{Tr}V_\xi^h\) in order \(h=1,2\). Its derivative D at zero has columns given by the corresponding parts of \(ih\operatorname{Tr}(B_jM^h)\). The exact interval replay gives
\[
         5.18452\cdot10^{-14}<\det D<5.18454\cdot10^{-14},
                  \qquad \|D^{-1}\|_\infty<4\cdot10^8 .
\]
In particular the four traceless generators are independent and are local coordinates on the determinant-one generator-phase torus. No general inverse spectral surjectivity is assumed here.

Normalize each of the four candidate spectra by a scalar so its determinant equals \(\det M\), subtracting the mean of its five angular displacements. Their absolute errors from the five matching bare angles are then at most \(4\pi p|t|\). The two target complex power sums give real coordinates y with
\(\|y-\Psi(0)\|_\infty\le 2p\cdot4\pi p |t|<630|t|\).
Since the \(B_j\) commute and \(\sum\|B_j\|\le8(6/5)^4<17\), the real second derivative has bilinear sup-norm at most \(5\cdot4\cdot17^2\) by differentiating the products of at most two unitaries.

On the closed real box of radius \(r=6\cdot10^{11}|t|\), the iteration
\(\xi\mapsto\xi-D^{-1}(\Psi(\xi)-y)\)
moves zero by less than \(r/2\) and has derivative norm below .15 for \(0<|t|\le10^{-25}\). It gives a regular solution. These two complex power sums, together with the fixed determinant, determine the spectrum of a unitary five-dimensional operator: Newton's identities determine the first two elementary symmetric functions, and unitarity gives the other two by determinant times conjugation.

At least one further solution on the determinant-one phase torus must exist. If the one just constructed were unique, its regular local chart would give signed count \(+1\) or \(-1\) for the pullback of a normalized bump top form at y; compactness excludes other nearby preimages. But a smooth top form on \(\mathbb R^4\) is exact and its pullback integrates to zero on this closed torus. This reasoning needs no regularity of any further solutions. No two such lifts for one target can agree after a common phase: that phase would preserve the absolute target spectrum, and the missing-site argument of §3 rules out a nontrivial stabilizer. The asserted relative-profile lower bounds follow.

## Verification and limits

The companion **raw_clock_unitary_band_multiplicity_replay.py** is import-safe and uses only Python integers and rational intervals. It verifies the finite prime orders and fixed-kernel determinants, all 252 rounded p=5 multisets, the quadratic coefficients on a ten-element symmetric test basis, the directed bare projector and native derivative estimates, and the scalar contraction and separation margins. The topology, analytic continuation, and contraction steps are mathematical arguments above. The numerical enclosure of b near \(-3/8\) is not used as an equality. The interval estimates say nothing about conditioning uniformly in p or about the asymptotic CUE benchmark.
