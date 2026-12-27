# Exact actual discriminant as rank-one exterior logarithmic energy, and full Krylov/Clark transfer

**Registry:** BGS-TRACE-1563 and BGS-TRACE-1564.

**Status:** prospective, elementary exact identities and an unconditional quantitative transfer on the literal native map. The target \(D_N=O(N)\) has **not** been proved. A nonnative Clark illustration separates averaged deficit and the physical pin. No change of the actual unitary is used in the pin transfer. No priority claim is made for elementary determinant/resultant or Clark-measure identities.

## 1. Main native conclusions

Keep \(U=U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero character, \(N=41^n\), and
\[
 D_N=N\log N-\log|\operatorname{Disc}\det(wI-U)|.
\]
For a strict-spectral-radius contraction \(B\) define the **positive all-clock logarithmic energy**
\[
 {\cal E}(B)=\sum_{m\ge1}\frac{|\operatorname{Tr}B^m|^2}{m}.
\]
It is finite in each fixed degree if every eigenvalue is strictly inside the disk. Its matrix eigenvalues are counted algebraically, with no normality assumption.

Take either of the first two position sites \(e=e_0,e_1\) of the native open Jacobi path. TRACE-1115 supplies exact cyclicity for both at the literal nonzero algebraic coupling, FM-008 supplies spectral simplicity, and TRACE-1062 supplies the short-return/Krylov construction with
\[
 k=\left\lfloor\frac{\log N}{12\log200}\right\rfloor,\quad
 \epsilon=\max_{1\le j<k}|\langle e,U^j e\rangle|=O(N^{-5/12}).
\]
Write \(A_e=P_{e^\perp}U|_{e^\perp}\), \(E_k=\operatorname{span}(e,Ue,\ldots,U^{k-1}e)\), \(A_k=P_{E_k^\perp}U|_{E_k^\perp}\), \(w_a=|\langle e,\varphi_a\rangle|^2>0\). Let \(\beta_k\) be the squared norm of the last Krylov residual \(U^{k-1}e-P_{E_{k-1}}U^{k-1}e\). Then
\[
\boxed{D_N={\cal E}(A_e)+N\log N+\sum_a\log w_a,}
\tag{1}
\]
and the exact full energy transfer is
\[
\boxed{{\cal E}(A_e)-{\cal E}(A_k)=-N\log\beta_k+o(1)=o(N).}
\tag{2}
\]
Quantitatively \(0\le -N\log\beta_k=O(N k\epsilon^2)=O(N^{1/6}\log N)\); the individual native short entry bound \(C200^j/\sqrt N\) sharpens this to \(O(N^{1/6})\) at the displayed \(k\). Suitable smaller fixed multiples of \(\log N\) or slower growing \(k\) give the corresponding smaller powers or subpolynomial bounds. This is an additive absolute transfer for the entire logarithmic energy, not just fixed positive bands or fixed microscopic Abel heights, regardless of how large either energy is. Thus (1) with \(A_k\) substituted incurs an explicit known Gram-residual correction and \(o(1)\). It is **not** an estimate of the remaining positive \({\cal E}(A_k)\) or seed entropy.

There is also an entropy-free, necessarily **spectral-dependent** native aperture. Choose a unit seed \(u=N^{-1/2}\sum_a\varphi_a\) in any actual Floquet eigenbasis, so \(w_a=1/N\). Then
\[
\det(wI-A_u)=\frac1N\frac{d}{dw}\det(wI-U),\qquad
\boxed{D_N={\cal E}(A_u),}
\tag{3}
\]
the exact logarithmic energy of all the critical points of the actual secular polynomial. The derivative relation follows from the uniform spectral measure. They lie strictly inside the disk by cyclicity. With \(q_N\asymp\log N\) and \(b>0\) supplied by actual TRACE-651, the short seed moments satisfy \(\epsilon=O(N^{-b})\) for \(1\le j\le q_N\). Choose \(k=\lfloor c\log N\rfloor\) so \(k\le q_N\) and \(c\log2<b\). The identical exact Krylov calculation gives
\[
\boxed{D_N={\cal E}(A_{k,u})-N\log\beta_{k,u}+o(1),
\qquad -N\log\beta_{k,u}=O(Nk N^{-2b})=o(N).}
\tag{4}
\]
This eliminates even the seed entropy in the direct all-clock reduction and deflates a logarithmic deep block. Since the uniform-weight seed uses the actual eigenbasis it is not asserted to be an accessible coordinate aperture, nor does (4) determine its remaining exterior poles. The original upper bound is equivalent to an order-\(N\) bound on the positive exterior energy in (4), not proved here.

## 2. Resultant identity for a cyclic opening

For any finite simple unitary \(U\) of dimension \(N\ge2\) and cyclic normalized seed \(e\), let \(p(z)=\det(I-zU)\), \(q(z)=\det(I-zA_e)\), and eigenvalues \(\lambda_a\) and \(\zeta_j\) of \(U,A_e\) respectively. All \(\zeta_j\) have modulus strictly less than one: equality in the orthogonal-compression norm at a unit-modulus eigenvalue forces a true \(U\)-eigenvector orthogonal to \(e\), impossible by cyclicity. Jacobi's complementary-minor identity gives
\[
 g(z)=\langle e,(I-zU)^{-1}e\rangle=q(z)/p(z)
      =\sum_a w_a/(1-z\lambda_a).
\]
The usual Schur return \(R(z)=1-p(z)/q(z)\) is a finite Blaschke product
\[
 R(z)=c\,z\,\frac{\prod_{j=1}^{N-1}(z-\overline{\zeta_j})}{q(z)},\qquad |c|=1.
\tag{5}
\]
For instance, on the circle off the finite poles of \(g\), \(\Re g=1/2\) so \(|R|=1\); its numerator is a polynomial of degree \(N\) with zero at zero, no common factors with \(q\) (cyclicity), and reciprocal-conjugate factors at the outer roots of \(q\), with additional zeros at zero for any \(\zeta_j=0\). This establishes (5) with no averaging.

At the \(N\) simple roots \(z_a=\lambda_a^{-1}\) of \(p\),
\[
 q(z_a)=w_a\prod_{b\ne a}(1-z_a\lambda_b).
\]
Therefore \(\prod_a|q(z_a)|=|\operatorname{Disc}U|\prod_a w_a\). Suppose initially the \(\zeta_j\) are nonzero. Since the leading coefficient of \(p\) has unit modulus,
\[
 \prod_a|q(z_a)|
 =\prod_j|\zeta_j|^N\,|p(1/\zeta_j)|
 =\prod_{j,\ell}|1-\zeta_j\overline{\zeta_\ell}|.
\tag{6}
\]
The second equality substitutes \(p=q(1-R)\) and evaluates the polynomial \(qR\) from (5) at each zero of \(q\); algebraic multiplicities are retained. For \(\zeta_j=0\) their factors in \(q\) are one, and their left product is omitted while their factors on the right are also one (equivalently, take the polynomial identity's continuous extension). Because \(|\zeta_j|<1\), the logarithmic series converges absolutely for the finite set of pairs and yields
\[
 -\sum_{j,\ell}\log|1-\zeta_j\overline{\zeta_\ell}|
 =\sum_{m\ge1}\frac{|\sum_j\zeta_j^m|^2}{m}={\cal E}(A_e).
\]
Taking logs in (6) proves (1). By Jensen \(N\log N+\sum\log w_a\le0\), so \(D_N\le{\cal E}(A_e)\), with equality for the uniform-weight seed. For that seed, \(q=p-zp'/N\) by explicit logarithmic differentiation of \(p\), equivalently \(\det(wI-A_u)=P_U'(w)/N\) for the monic secular polynomial \(P_U(w)=\det(wI-U)\). This proves (3). No estimate of the actual weights is hidden. In particular approximate flatness of weights in ordinary norms does not control their sum of logarithms.

## 3. Exact normalization cancellation in a Krylov opening

The following proof works both for the native position aperture and the uniform-weight spectral aperture above. Set \(L=k-1\); assume the previous powers have invertible Gram. In the first \(L\) powers let \(c=G^{-1}b\) be the coefficient vector of the projection of \(U^L e\), \(\beta_k=1-b^*G^{-1}b>0\), and
\[
 v=p_L(U)e,\qquad
 p_L(w)=\beta_k^{-1/2}\left(w^L-\sum_{j=0}^{L-1}c_j w^j\right).
\]
TRACE-1062 proves that compression to \(v^\perp=E_{k-1}\oplus E_k^\perp\) is block upper triangular with blocks \(D=P_{E_{k-1}}U|_{E_{k-1}}\) and \(A_k\), and that \(D\) is the companion of the monic polynomial in parentheses. Thus
\[
 p_L(w)=\beta_k^{-1/2}\det(wI-D).
\]
For short return sup \(\epsilon\), the Gram row bound gives \(\sum |c_j|=O(k\epsilon)\), \(1-\beta_k=O(k\epsilon^2)\), and \(p_L(w)\) differs in coefficient Wiener norm by \(O(k\epsilon)\) from \(w^L\). This also gives \(|p_L(\lambda_a)|^2=1+O(k\epsilon)>0\) at every spectral label, so \(v\) remains cyclic. Both diagonal blocks of the rank-one opening at \(v\) therefore have strict spectral radius. In what follows write \(h_a=|p_L(\lambda_a)|^2\); the new seed weights are exactly \(h_aw_a\).

Apply (1) twice at the same actual \(U\), first to \(e\) then to \(v\), and subtract. This gives
\[
 {\cal E}(A_v)-{\cal E}(A_e)=-\sum_a\log h_a.
\]
At unit modulus \(\lambda_a\), use the exact monic relation of \(p_L\) to \(D\) and expand each \(\log|1-\zeta/\lambda_a|\) (strict radius). Thus
\[
 -\sum_a\log h_a=N\log\beta_k+
        2\Re\sum_{m\ge1}\frac{\operatorname{Tr}D^m
                                      \overline{\operatorname{Tr}U^m}}{m}.
\]
Since the triangular factors of \(A_v\) give \(\operatorname{Tr}A_v^m=\operatorname{Tr}D^m+\operatorname{Tr}A_k^m\), expansion and rearrangement recover the exact cancellation
\[
\boxed{
 {\cal E}(A_e)-{\cal E}(A_k)=
 -N\log\beta_k+{\cal E}(D)+
 2\Re\sum_{m\ge1}\frac{\operatorname{Tr}D^m
  \overline{(\operatorname{Tr}A_k^m-\operatorname{Tr}U^m)}}m .
}
\tag{7}
\]
All series in the correction converge absolutely; the terms \(\operatorname{Tr}U^m\) cause no convergence issue against the strict deep companion. The formula does not approximate the total harmonic energies separately.

The deep companion correction is actually \(o(1)\) for the native choices. Its determinant in the \(z\) variable is \(q_D(z)=1-\sum_{j<L}c_j z^{L-j}\). If \(\epsilon k2^k\to0\), then on \(|z|\le2\) its analytic negative logarithm has sup norm \(O(k\epsilon 2^k)\). Cauchy gives
\[
 |\operatorname{Tr}D^m|/m\le C k\epsilon\,2^k2^{-m},\quad
 \sum_{m\ge1}|\operatorname{Tr}D^m|=O(k\epsilon 2^k),
 \quad {\cal E}(D)=O(k^2\epsilon^24^k).
\]
Extend the compression \(A_k\) by zero on the rank-\(k\) deleted subspace. Trace-norm unitary/contraction telescoping yields \(|\operatorname{Tr}A_k^m-\operatorname{Tr}U^m|\le Ckm\) uniformly for every \(m\ge1\): \(U-P_{E_k}^\perp U P_{E_k}^\perp\) has rank at most \(2k\) and bounded operator norm. Thus the series correction in (7) is \(O(k^2\epsilon 2^k)=o(1)\) for the displayed native position and small-multiple-logarithmic uniform-weight constructions. Together with the Gram-residual bound \(N|\log\beta_k|\le C Nk\epsilon^2\), this proves (2) and (4). In the position case, instead bound \(\|b\|_2^2\le C N^{-1}\sum_{h<k}200^{2h}\) by the individual native entry envelope used in TRACE-1062, and use the inverse Gram norm \(1+o(1)\), giving the sharper residual \(O(200^{2k})\). No estimate of raw high-clock energy was needed.

One can also obtain an absolute **additional** quantitative control of the deep block by the actual TRACE-113 envelope \(|\operatorname{Tr}U^m|\le C a^m,\ a<\sqrt{3+2\sqrt2}\), and TRACE-1062's fixed deep radius, but it is unnecessary in (7): the cancellation leaves the universal trace-norm telescope, not an uncancelled native high-clock term. This is why the estimate does not need to be circular.

## 4. Mean discriminant and exact cancellation of all diagonal radial self-energies

For fixed \(U,e\) as in §2, let \(U(u)=(I+(u-1)|e\rangle\langle e|)U\) for \(u\in\mathbb T\). This is an auxiliary rank-one phase twist, **not** the native fixed physical coupling except at \(u=1\). Its exterior compression remains \(A_e\), its denominator is the same \(q\), and its characteristic polynomial is \(p_u=q(1-uR)\) by the rank-one determinant lemma. Its reciprocal eigenvalues are the distinct boundary points \(z_a=e^{i\theta_a}\) where \(R(z_a)=1/u\). In (5) set \(a_0=0,\ a_j=\overline{\zeta_j}\), counting multiplicity; thus \(R\) is a degree-\(N\) inner function. Put
\[
 p_j(\theta)=\frac{1-|a_j|^2}{|e^{i\theta}-a_j|^2},\qquad
 J(\theta)=|R'(e^{i\theta})|=\partial_\theta\arg R(e^{i\theta})
           =\sum_{j=0}^{N-1}p_j(\theta).
\]
Every \(p_j\) is positive and of normalized angular mean one, including \(p_0=1\); \(\int J=N\). At a root the spectral weight is exactly \(w_a(u)=1/J(\theta_a)\), by the residue of \(g_u=1/(1-uR)\). Indeed \(g_u\) has coefficient \(w_a(u)/(1-z/z_a)\) at the simple root, so \(w_a=1/(z_a uR'(z_a))=1/J(\theta_a)\). Circle coarea/partition into the monotone lifted phase gives for normalized Haar \(du\),
\[
 \int_{\mathbb T}\sum_a\log w_a(u)\,du=-\int_{\mathbb T}J\log J\,\frac{d\theta}{2\pi}.
\]
Consequently the uniform rank-one mean deficit is exactly
\[
 \boxed{
 \overline D_e
 ={\cal E}(A_e)+N\log N-\int J\log J\,\frac{d\theta}{2\pi}.
 }
\tag{8}
\]
This is an exact mean, not a transfer to the value at \(u=1\).

Write \(\ell_j=-\log(1-|a_j|^2)\). The elementary Poisson/harmonic formula gives \(\int p_j\log p_j=\ell_j\): \(\log p_j=\log(1-|a_j|^2)-2\log|1-\overline a_j e^{i\theta}|\), whose second harmonic term averages at \(a_j\). Hence **all** diagonal radial terms, including astronomically shallow individual resonances, cancel in (8). Explicitly
\[
 \overline D_e=
 \sum_{j\ne l}-\log|1-a_j\overline a_l|
 + N I(\mathsf L;\Theta),
 \qquad
 I=\log N-\frac1N\int\sum_j p_j\log(J/p_j).
\tag{9}
\]
Here \(\mathsf L\) is uniform on the \(N\) pole labels and conditional angular law of \(\Theta\) given \(j\) has density \(p_j\); \(I\) is their mutual information and \(0\le I\le\log N\). This cancellation does not bound the cross interactions. Another exact pair diagnostic is
\[
 \operatorname{KL}(p_j\,\|\,p_l)
 =2\log|1-a_j\overline a_l|-\log(1-|a_j|^2)-\log(1-|a_l|^2)
 =-\log(1-\rho(a_j,a_l)^2),
\]
where \(\rho(a,b)=|a-b|/|1-\bar a b|\) is the disk pseudohyperbolic separation. It follows by the same Poisson integral and is symmetric for these particular kernels. These are geometric identities, not independence hypotheses.

For the native **Krylov residual seed \(v\)** of §3, its actual auxiliary rank-one phase-twist mean also admits an unconditional additive transfer. Let \(J_{A_k}=1+\sum_{\zeta\in\operatorname{spec}A_k}P_{\bar\zeta}\); then \(J_v=J_{A_k}+G_D\), where \(G_D\ge0\) has angular mean \(k-1\) and sup norm \(O(k)\) because the companion poles have fixed strict radius. Since \(J_{A_k}\ge1\), its mean is \(N-k+1\le N\), and
\[
 0\le\int(J_v\log J_v-J_{A_k}\log J_{A_k})
 \le C k\int(1+\log(J_{A_k}+Ck))
 \le Ck\log(2+N)=o(N).
\]
The final step is concavity of \(\log\), independent of how spiky the remaining angular density is. Also
\({\cal E}(A_v)-{\cal E}(A_k)={\cal E}(D)+2\Re\sum_m
\operatorname{Tr}D^m\overline{\operatorname{Tr}A_k^m}/m\).
For this particular comparison, use either actual TRACE-113 \(|\operatorname{Tr}U^m|\le C a^m\) with \(a<3\) and the very deep fixed companion radius from TRACE-1062, together with the rank telescope, or Cauchy's bound on \(q_D\) on a fixed circle of radius \(R>a\) with small enough \(k\) so \(k\epsilon R^k=o(1)\). This gives \(O(k^2)=o(N)\) (indeed a sharper small correction at the displayed choice). Alternatively TRACE-651 bounds the raw trace by \(CN^{1-b}\) up to \(q\asymp\log N\), and the rest of the deep series costs \(O(N k\rho^q)=o(N)\). Hence
\[
 \overline D_v={\cal E}(A_k)+N\log N-
              \int J_{A_k}\log J_{A_k}\,\frac{d\theta}{2\pi}+o(N).
\tag{10}
\]
Only the rank-one-twist mean of \(v\) is asserted in (10); equality to the actual pin or to the phase-twist mean of \(e\) does not follow. Deep-mode energy and entropy are both removed at negligible normalized cost. The bounded seed-entropy statement (7), in contrast, is directly at the literal pin.

## 5. Nonnative obstruction: negligible Clark mean and exact short moments, but huge pin

This distinguishes the actual unsolved spectral concentration from the preceding algebraic reductions. On the same tower \(N=41^n\) take \(k=41^{\lfloor\log_{41}\log N\rfloor}\), \(k\mid N\), \(k\asymp\log N\), and \(M=N-k\). Consider the abstract finite Blaschke product
\[
 R(z)=z^k\frac{z^M-r^M}{1-r^M z^M},\quad 0<r<1.
\]
For each \(u\in\mathbb T\) the \(N\) simple Clark roots solve \(uR=1\), and the positive normalized Clark weights are the reciprocals of its phase derivative. Such spectral data are realized by a finite diagonal unitary with a cyclic normalized seed of squared coordinates these weights. The characteristic polynomial in reciprocal-root coordinate is
\[
 p_u(z)=1-r^M z^M-u z^N+u r^M z^k.
\]
For sufficiently large \(N\), \(M>k\), and both the ordinary traces and seed moments for \(m=1,\ldots,k-1\) vanish exactly: use Newton coefficients for the former and \(g_u=1/(1-uR)=1+O(z^k)\) for the latter. The \(N\) kernel centers in (9) consist of \(k\) copies of zero and the \(M\) points \(r e^{2\pi i j/M}\).

The cross term in (9) is exactly
\[
 -M\sum_{\ell=1}^{M-1}\log|1-r^2 e^{2\pi i\ell/M}|
 =-M\log\frac{1-r^{2M}}{1-r^2}.
\]
Since \(I\le\log N\), taking \(r\) arbitrarily close to one makes the mean deficit at most \(N\log N-M\log M+o(1)=O(k\log N)=o(N)\). At the single twist \(u=-1\), however, \(p_{-1}\to(1-z^M)(1-z^k)\) as \(r\uparrow1\). Because \(k\mid M\), there are \(k\) double limiting roots, and at least one pair of simple unit-circle roots becomes arbitrarily close by elementary Rouché continuity. For each fixed \(N\) choose \(r_N<1\) sufficiently close to one so that the mean correction above is \(<1\) and one gap chord is \(<e^{-N^3}\). Then \(D_N(-1)\ge N\log N+2N^3-(N(N-1)-2)\log2\), so the normalized pinned deficit diverges. All Clark roots are simple because the boundary derivative is strictly positive. This example preserves exact zero short normalized trace and cyclic-seed moments and allows the same short Krylov calculation, but is **not** the original quantized cat, its original position geometry, or an asymptotic counterexample to BGS. In particular no native all-coordinate-entry or higher tensor bounds are claimed. It proves that even negligible rank-one mean deficit plus the available short-clock scalar/seed information cannot by itself imply an order-\(N\) pin.

## 6. Exact native finite lower deficit calibration (not asymptotic)

Separately, a direct positive trace inequality gives an actual finite native lower bound. For any simple spectrum and \(0<r<1\),
\[
 |1-re^{ix}|^2=(1-r)^2+r|1-e^{ix}|^2\ge r|1-e^{ix}|^2.
\]
Sum the logarithms over distinct labels and expand the absolutely convergent radial Fourier series:
\[
 D_N/N\ge \log[N(1-r)] +\frac1N\sum_{m\ge1}r^m|\operatorname{Tr}U^m|^2/m +\frac{N-1}{2}\log r .
\tag{11}
\]
Use the literal finite certificate TRACE-832 at \(N=41^{33}\), \(T=5N/41\), \(\Re(\bar\omega\operatorname{tr}_N U^T)>.96415\). If the demodulated phases are \(\phi_j\), \(1-\cos(k\phi_j)\le k^2(1-\cos\phi_j)\) by the multiple-angle sine inequality. Thus \(|\operatorname{tr}_N U^{kT}|\ge1-.03585\,k^2>0\) for \(1\le k\le5\). Set \(r=e^{-(2/5)/N}\). Then \(\log[N(1-r)]\ge\log(2/5)-(2/5)/N>-1-(2/5)/N\), and
\(r^{kT}=e^{-2k/41}\ge1-2k/41\). Keeping only those five positive terms in (11) gives the rational lower certificate
\[
 \frac{D_N}{N}>
 -1-\frac{2}{5N}-\frac15
 +\frac{41}5\sum_{k=1}^{5}
 (1-2k/41)\frac{(1-.03585k^2)^2}{k}
 >10.1 .
\]
The rational sum is \(11.349575714833\ldots\), exact arithmetic. The bound is for that single certified dimension only. It is not evidence that \(D_N/N\to\infty\), and does not address the desired upper bound. Its role is calibration of the logarithmic-energy scale rather than promotion of a new asymptotic claim. The actual input used here is the *finite* TRACE-832 demodulated return; no assumption on infinitely many Pell clocks or dimensions is made.

## 7. Independent finite controls and provenance

**Exact native dependencies:** FM-008 (simplicity); TRACE-1115 (cyclicity of the first two physical coordinate sites); TRACE-1062 (short-return upper envelope, Gram residual, deep companion decomposition); TRACE-651 (actual normalized trace bound \(CN^{-b}\) on \(q_N\asymp\log N\) consecutive short clocks); TRACE-113 (optional exponential absolute trace envelope); TRACE-795 (discriminant and canonical band); TRACE-1548 (distinct static exterior endpoint transfer, not used in this Krylov proof); TRACE-832 (only finite lower calibration). The resultant identity uses elementary polynomial factorization and Schur elimination, the Clark formula elementary circle coarea, and the entropy identity the Poisson formula. No whole pre-existing trace universality theorem is imported.

**Finite numerical replay (read-only, not native asymptotic input):** seeded NumPy rng 20261227, ten independently drawn 7-dimensional simple cyclic unitary fixtures \(U=Q\,\mathrm{diag}(e^{i\theta_j})Q^*\) with complex-Gaussian QR \(Q\), independent uniform angles, coordinate seed \(e_0\). Direct pair log-discriminants, direct exterior eigenvalues and resultant products checked (1), (8), (9). For (8) average direct eigenvalue discriminants of the first-row phase twist over 8192 uniform phases; integrate \(J\log J\) by adaptive SciPy quadrature in angle, including breakpoints \(\arg a_j\pm(1-|a_j|)2^\ell\) for \(\ell\le17\) in the integration circle. Maximum absolute discrepancies: exact pin identity \(1.39\cdot10^{-10}\), Clark mean \(4.37\cdot10^{-10}\), cross-plus-mutual \(4.36\cdot10^{-10}\), normalization \(|\int J-N|\le2.85\cdot10^{-11}\). Two shallow-pole fixtures (minimum depths \(1.53\cdot10^{-6}\), \(3.96\cdot10^{-5}\)) defeated a uniform-grid entropy quadrature, which was discarded in favor of the verified mass and adaptive control. A small-width grid miss is not a failure of the identity.

A separate seeded replay of ten 13-dimensional clock spectra perturbed by independent Gaussian angular displacements of standard deviation .004, uniform-weight spectral seed, \(k=4\), used direct orthogonal QR compressions, actual last residual \(\beta_k\), and the absolutely convergent energy/cross sums evaluated by finite pole logarithm products. Maximum discrepancies: (3), \(7.8\cdot10^{-15}\), exact (7), \(4.8\cdot10^{-15}\). Companion corrections were computed separately (maximum \(9.01\cdot10^{-5}\) at this finite fixture; no asymptotic conclusion from these numerical values).

**Lean/verification boundary:** first formalize polynomial Gram factorization and exact algebraic residual cancellation; finite geometric and characteristic-polynomial identities, rank telescope, dyadic/geometric tail inequalities and rational finite certificate are accessible kernels. Analytic Cauchy/Poisson/Clark coarea, exact FM-008/transcendence and native spectral trace inputs require separate formal interfaces or explicit trusted hypotheses. Do not equate finite numerical verification to a proof of the literal missing energy bound.

## 8. Outstanding issue

The new affirmative progress is an unconditional additive all-clock logarithmic transfer for a native coordinate opening (2), and even an entropy-free actual discriminant reduction (4) using the uniform-weight spectral aperture. The coarea mean identity identifies exactly which diagonal pole entropy cancels and which cross interactions remain, and the native companion block contributes only negligible normalized cost. The example in §5 proves mean rank-one phase information, even accompanied by excellent scalar short-clock data, does not bound the literal pin. No argument here controls the actual remaining harmonic energy \({\cal E}(A_{k,u})=O(N)\). That is still the target for a genuine native \(D_N=O(N)\) result, independent of the unresolved DLR resampling/BGS limit.
