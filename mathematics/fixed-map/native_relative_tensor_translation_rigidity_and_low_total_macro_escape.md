# Native relative tensor translation rigidity, quantitative macro strip escape and log-width Remez

**Registry:** BGS-TRACE-1260.

## Part I: Four-copy total-aperture trapping: actual conjugated parallelogram and its exact translation-orbit obstruction

**Scope and result.** For the literal nonlinearly kicked Anosov map and its actual finite tensor \((\operatorname{Ad} U_N)^{\otimes2}\), initial states in the exact *zero total Weyl residue* channel have a uniform finite-time macro escape from a sufficiently small fixed total-chord aperture unless their semiclassical mass concentrates near one of the two genuine pair/swap loci. This is not a full contraction on the complementary Q channel, nor does it resolve the shrinking microscopic neighborhoods of those loci. There is also a precise classical obstruction: the large conjugated-parallelogram manifold is invariant and remains in an \(O(\tau)\) total aperture, so ordinary classical escape cannot simply discard all of Q.

### 1. A Fourier certificate on the actual structural conjugacy

Use precisely \(F=\Phi_\tau L\), \(G=L\Phi_\tau=L F L^{-1}\), \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\lambda=3+2\sqrt2\), \(\tau=10^{-80}\), as in the independently verified native_all_fixed_powers_every_chord_regularity (TRACE-1177). Set \(B(x)=(\Phi_\tau(x)-x)/\tau,\ B_0=-J\nabla g/(2\pi)\) (this B is the physical kick vector function, not the dual cat called B elsewhere). The actual analytic Anosov map admits a structural conjugacy homotopic and uniformly close to identity, chosen in the orientation \(\chi_G\circ G=L\circ\chi_G\), with a real lifted periodic correction \(d_G=\chi_G-\mathrm{id}\). This is the already admitted structural conjugacy of the original fixed hyperbolic map, conjugated by L if necessary. Choose its lift to satisfy the lift equation exactly; an integer constant on its two sides can be removed by a constant real translation of the lift (L−I is invertible), still giving a torus conjugacy commuting appropriately with L. Since the perturbation \(Gx-Lx=\tau L B(x)\) is uniformly O(\tau), the lift correction is in fact O(\tau): project the exact cohomological equation onto the two real eigenspaces and iterate in the contracting direction for each projection, using boundedness of the periodic correction. This gives convergent geometric series with sup norm \(C\tau\). No differentiability of \(\chi_G\) is required.

For the expanding left eigenvector \(\ell_u=(1,-\sqrt2)\), in particular one obtains the exact identity
\[
       \ell_u d_G(x)=\tau\sum_{j=0}^{\infty}\lambda^{-j}
                                      \ell_u B(G^j x).      \tag{1}
\]
Indeed the lift equation gives \(\lambda\ell_u d_G(x)-\ell_u d_G(Gx)=\tau\lambda\ell_u B(x)\). Iterate and let j grow, using boundedness. This is a uniformly convergent series on the real torus.

The right-hand partial sums divided by \(\tau\) are exactly the normalized expanding component \(H_r^u\) in TRACE-1177 §2. Its independently verified anisotropic weighted Fourier estimates identify the coefficients at the three fixed labels \(D=\{e_1,e_2,e_1+e_2\}\), uniformly in r, within \(2\cdot10^{-34}\) of \(\ell_u\widehat B_0(k)\). Uniform ordinary convergence in (1) gives the same coefficient estimate in the limit; no differentiability of d_G or unweighted infinite holomorphic convergence is invoked. The explicit generator has \(\widehat B_0(k)=-iJ k g_k\), \(|g_k|\ge1/400\) on D, and \(|\ell_u J k|=|k_2+\sqrt2 k_1|\ge1\) for each of these three labels. Thus
\[
                  |\widehat{\ell_u d_G}(k)|\ge \tau/500,
                                \qquad k\in D .             \tag{2}
\]
For the actual \(F\), put \(\chi_F=L^{-1}\chi_G L=\mathrm{id}+d\). Then \(\|d\|_\infty\le C\tau\), and the scalar real periodic function \(f=\ell_u d\) has
\[
       |\widehat f(k)|\ge\tau/(500\lambda)\ge\tau/3000,
                       \qquad k\in D'=L^T D .              \tag{3}
\]
This is a nonzero quantitative three-frequency certificate for the actual structural conjugacy correction at literal \(\tau\), not a first-order approximation over arbitrarily many clocks.

### 2. Trapped conjugacy condition and common translation obstruction

For four physical torus points \(Z=(z_1,z_2,z_3,z_4)\) put
\[
   \Sigma Z=z_1-z_2+z_3-z_4,\qquad
   \Sigma_\chi Z=\chi_F(z_1)-\chi_F(z_2)+\chi_F(z_3)-\chi_F(z_4)
                       \quad(\bmod\mathbb Z^2).
\]
The invariant conjugated-parallelogram set \(M_\chi=\{\Sigma_\chi Z=0\}\) is mapped homeomorphically by \(\chi_F^{\times4}\) to the six-dimensional ordinary toral parallelogram. Every Z in \(M_\chi\) has \(\operatorname{dist}(\Sigma F^{j,\times4}Z,0)\le4\|d\|_\infty=O(\tau)\) for **every** positive and negative j. Thus a fixed small total aperture wider than this intrinsically contains many non-pairwise classical trajectories for all time.

Conversely take a sufficiently small absolute \(\delta_0>0\) (e.g. any \(0<\delta_0<1/[100(1+\|L\|_2)]\)) with \(4\|d\|_\infty<\delta_0\). If
\(\operatorname{dist}(\Sigma F^{j,\times4}Z,0)\le\delta_0\) for \(0\le j\le R\), then the torus iterates \(L^j\Sigma_\chi Z\) all have distance ≤\(\delta_0+4\|d\|_\infty\le2\delta_0\) to zero. Take their representatives of Euclidean norm ≤\(2\delta_0\). They obey the exact linear recursion, since the integer difference between consecutive selected lifts has norm ≤\(2\delta_0(\|L\|_2+1)<1\), hence is zero. In particular for the centered representative \(s_0\) of \(\Sigma_\chi Z\),
\[
                       |\ell_u s_0|\le C\delta_0\lambda^{-R}.          \tag{4}
\]
If trapping holds for all \(-R\le j\le R\), the stable projection satisfies the analogous bound. Consequently two-sided infinite trapping in this fixed aperture implies \(Z\in M_\chi\); the converse already holds whenever the aperture contains \(4\|d\|_\infty\).

An exact P0 physical parallelogram has \(\Sigma Z=0\), so write \(Z=(x+a,x,y,y+a)\) with torus displacement \(a\), difference \(b=y-x\). If its entire common translation family \(Z+t=(x+a+t,x+t,y+t,y+a+t)\) lay in \(M_\chi\), then the small real lift of its conjugacy sum would be zero for all t (periodic corrections bounded by \(4C\tau<1/2\)). Its scalar expanding component is \(-\Delta_a\Delta_b f(x+t)\), where f is in (3). For a nonzero a at least two of the three labels \(k\in D'\) have
\[
                |e(k\cdot a)-1|\ge c_0\operatorname{dist}(a,0);
\]
indeed any two of D' form an integral unimodular basis, and if both character deviations are small their inverse integer matrix bounds the torus distance of a to zero by a fixed constant times those deviations. The same is true for b, so the chosen sets of two labels intersect. By (3), the Fourier coefficient of \(\Delta_a\Delta_b f\) at one common label has magnitude at least \(c_1\tau\operatorname{dist}(a,0)\operatorname{dist}(b,0)\). In particular the full translation family can lie in \(M_\chi\) only if \(a=0\) or \(b=0\), i.e. exactly the two pairing loci (including their intersection). This is a rigidity of the *entire common translation orbit*, not a statement that \(M_\chi\) itself consists only of pairings.

There is quantitative fixed-time escape on each nontrivial translation orbit. If both distances are ≥\(\epsilon>0\), let \(H(t)\) be the scalar expanding component of \(\Sigma_\chi(Z+t)\), using the small lift. The preceding Fourier argument gives \(\int|H|²dt\ge c_1²\tau²\epsilon^4\), and \(\|H\|_\infty\le C_2\tau\). Therefore Haar measure at least \(c_3\epsilon^4>0\) of t satisfies \(|H(t)|\ge c_1\tau\epsilon²/2\): bound the contribution of the smaller values by \(c_1²\tau²\epsilon^4/4\), and the remaining integral by \(C_2²\tau²\) times its measure. Choose finite
\[
 R(\epsilon)=\max\left(1,\left\lceil\log_\lambda\frac{4C\delta_0}
                                                   {c_1\tau\epsilon²}\right\rceil\right),
\]
with C the constant of (4), enlarged harmlessly. Equation (4) then implies that on this positive measure of common translations there is some \(0\le j\le R(\epsilon)\) with physical total chord distance strictly greater than \(\delta_0\). This proof does not assume analytic regularity of the Hölder conjugacy.

### 3. Transfer to the actual four-copy unitary with an exact P0 initial state

Let \(\mathbb H_N=(\operatorname{End}\mathbb C^N)^{\otimes2}\) with unitary \(T_N=(\operatorname{Ad}U_N)^{\otimes2}\), equivalently the fourfold product \(U_N\otimes\bar U_N\otimes U_N\otimes\bar U_N\). Its classical phase space is the four-copy product T^8 with alternating symplectic signs, and its actual map \(F^{\times4}\) in the Egorov convention (interchanging F and inverse consistently gives the equivalent backward formulation). The exact finite Weyl basis is indexed by a pair of doubled Weyl labels \(v_1,v_2\bmod N\); the exact projector \(P_0\) imposes \(v_1+v_2=0\bmod N\). As in the independently verified doubled Egorov/chord mask identities, the total physical chord \(\Sigma Z\) corresponds up to the same fixed symplectic J sign to the total residue divided by N. Thus every smooth function \(q(\Sigma Z)\) quantizes to the corresponding exact diagonal total-label mask. A smooth q with \(0\le q\le1\), q=1 near 0, and support in the ball of radius \(\delta_0\) defines the positive contraction \(Q_N=\operatorname{Op}_N(q(\Sigma Z))\). Here \(Q_N\) is a smooth *wide total aperture*, not the complementary projector sometimes called Q in the tensor proof.

Any normalized state \(\psi_N\in\mathrm{ran}P_0\) has a subsequential semiclassical probability measure \(\mu\) on T^8 (standard positive coherent-state Husimi measures; fixed smooth Weyl symbol expectations differ by o(1)). The exact adjoint Weyl translation of both doubled factors by the same Weyl vector multiplies a product Weyl label by the character of its total residue; hence on \(P_0\) it acts as identity. These simultaneous translations physically translate all four points by the same grid vector. Weyl covariance and the density of grids imply that \(\mu\) is invariant under **every** common translation: for each fixed t choose grid approximants, use uniform convergence of any fixed smooth translated symbol, then density of continuous tests. Exact total-label zero shows \(\mu\) is supported on \(\Sigma Z=0\) (expectation of any nonnegative smooth total-chord function vanishing at zero is identically zero). Fixed-time Egorov in all four factors follows from the admitted single-copy finite-time Egorov by tensor products of Weyl harmonics (approximate smooth four-copy symbols in a sufficiently high Fourier norm and use unitary bounds). Thus for each fixed j, along the chosen subsequence,
\[
 \langle T_N^j\psi_N,(I-Q_N)T_N^j\psi_N\rangle
           \longrightarrow\int [1-q(\Sigma F^{j,\times4}Z)]\,d\mu(Z).
\]
Integrate the quantitative common-translation escape statement of §2 first over t, then over this common-translation-invariant \(\mu\). On the macro set \(E_\epsilon=\{\operatorname{dist}(z_1-z_2,0)\ge\epsilon,\
\operatorname{dist}(z_3-z_2,0)\ge\epsilon\}\) within the physical parallelogram, the average of the sum of the nonnegative losses at \(0\le j\le R(\epsilon)\) is at least \(c_3\epsilon^4\). Indeed on the positive translation fraction at least one date lies outside the aperture support so that date contributes 1. The set \(E_\epsilon\) is translation invariant. Therefore exactly
\[
 \sum_{j=0}^{R(\epsilon)}
      \int [1-q(\Sigma F^{j,\times4}Z)]\,d\mu(Z)
                   \ge c_3\epsilon^4\,\mu(E_\epsilon).      \tag{5}
\]
To phrase a uniform finite-N operator expectation version, choose any fixed smooth \(0\le b_\epsilon(Z)\le1\) supported in \(E_\epsilon\), and take its positive Husimi/anti-Wick quantization \(B_{\epsilon,N}\). If the bound
\[
 \sum_{j=0}^{R(\epsilon)}
     \langle T_N^j\psi_N,(I-Q_N)T_N^j\psi_N\rangle
 \ge c_3\epsilon^4\langle\psi_N,B_{\epsilon,N}\psi_N\rangle-o(1)
                                                               \tag{6}
\]
failed with a fixed positive discrepancy along a subsequence of normalized P0 states, extract its semiclassical measure; the limits of all fixed smooth expectations would contradict (5). Thus the o(1) is uniform over **all** these states at each fixed epsilon. No semiclassical rate growing with R or shrinking epsilon is asserted.

In particular if a sequence of normalized exact P0 states has vanishing loss in the total aperture at every fixed positive date, every limiting physical semiclassical measure is supported on the union of the two genuine pairing loci: apply (5) for each epsilon through a countable sequence tending to zero, noting that the complement of their union is the increasing union of those macro sets.

This proves a genuine geometric/quantum macro escape for exact P0 initial states, unlike the impossible unrestricted classical escape from \(M_\chi\). However proximity of the semiclassical measure to the pairing sets does not imply proximity of a quantum tensor state to the exact permutation-invariant vectors. Microscopic near-pair modes, and states entering the trapped total aperture that are not exact P0 and need not have common-translation-invariant measures, remain uncontrolled. This does not provide an overall k=2 transfer spectral gap or fixed-twist Heisenberg estimate.



### 4. Quantitative extension to a logarithmically growing low-total input aperture

In fact the preceding escape is not restricted to exact P0. Define \(P_R\) by the centered total Weyl residue with \(\|w\|_\infty\le R\) (equivalently use its common-translation character label w, differing by the fixed symplectic quarter-turn if needed). For sufficiently large N take \(R\le a_\epsilon\log N/\log\log N\), with a fixed sufficiently small positive constant. Then for every normalized \(\psi\in\operatorname{ran}P_R\),
\[
 \sum_{j=0}^{J(\epsilon)}
   \langle T_N^j\psi,(I-Q_N)T_N^j\psi\rangle
 \ge \kappa_{R,\epsilon}\,\langle\psi,B_{\epsilon,N}\psi\rangle
                              - C_\epsilon N^{-1/2},        \tag{7}
\]
where \(Q_N\) is the same smooth fixed **wide total aperture** (equals one near zero), \(B_{\epsilon,N}\) is a positive anti-Wick observable with any fixed smooth nonnegative symbol ≤1 supported where the two differences of §2 are at least epsilon (whether or not \(\Sigma Z=0\)), and
\[
      \kappa_{R,\epsilon}\ge
        \exp[-C(1+R)\log(C(1+R)/\eta_\epsilon)],\qquad
        \eta_\epsilon>0.
\]
In particular by choosing \(a_\epsilon\) small this is at least \(N^{-1/8}\) eventually; the error is smaller. Here J and \(\eta_\epsilon\) depend on epsilon, the fixed map and aperture, not on N or R. The proof uses a nonnegative finite **band-limited translation density** rather than the exact translation invariance used for P0. We give all the quantitative steps.

### 4.1. A fixed-size classical escape set for each sampled translation orbit

Use §2 with threshold \(2\delta_0\) instead of \(\delta_0\) (choose \(\delta_0\) initially with extra factor 4 in its smallness so the no-wrap argument holds). Increasing J(\epsilon) by the corresponding constant gives for every exact physical parallelogram whose two differences have distance ≥epsilon, a common-translation set of Haar measure ≥\(c_\epsilon>0\) on which some date \(0\le j\le J\) has total distance >\(2\delta_0\). For any four-copy point Z with both separation conditions and \(\operatorname{dist}(\Sigma Z,0)\le d_\epsilon\) for a sufficiently small positive fixed \(d_\epsilon\), replace \(z_4\) by the exact parallelogram value \(z_1-z_2+z_3\). This changes that component by at most \(d_\epsilon\), does not change the two differences and commutes with common translation. The fixed finitely many \(F^j\) are uniformly Lipschitz, so choose \(d_\epsilon\) small enough that the total difference of their images is \(<\delta_0/2\) at every selected j. The same translation set then has some physical total distance >\(\delta_0\) for the original Z. Define the fixed smooth nonnegative loss
\[
                  L_\epsilon(Z)=\sum_{j=0}^J [1-q(\Sigma F^{j,\times4}Z)] .
\]
On that set \(L_\epsilon(Z+t)\ge1\). The Lipschitz constant of this finite smooth sum is fixed uniformly in Z. At sufficiently large N approximate each t by the nearest point of the common translation \(N^{-1}(\mathbb Z/N)^2\) grid; all the associated grid representatives have \(L_\epsilon\ge1/2\). Their number is at least \(\eta_\epsilon N²\) for some fixed \(\eta_\epsilon>0\), since the corresponding half-open nearest-grid cells of area \(N^{-2}\) cover the continuum set. This bound is uniform over all such Z.

### 4.2. An elementary discrete two-dimensional Remez bound

Let \(p(t)\ge0\) be a real trigonometric polynomial on T² of coordinate frequency ≤\(2R\), and S a subset of the N×N translation grid of size ≥\(\eta N²\). If \(R\le c\eta N\) (with a sufficiently small absolute constant c), then
\[
            N^{-2}\sum_{t\in S}p(t)
                    \ge k_{R,\eta}\,N^{-2}\sum_{\rm grid}p(t),
 \quad k_{R,\eta}\ge \exp[-C(1+R)\log(C(1+R)/\eta)].          \tag{8}
\]
Here \(R=0\) is immediate with \(k=\eta\). For R≥1 let \(n=4R\). Write \(M_S=\sum_Sp/|S|\). At least half of S are points with p≤\(2M_S\). For at least \(\eta N/4\) ordinate values, their abscissa slices each contain ≥\(\eta N/4\) such points (otherwise the total count <\(\eta N²/2\)). In each slice choose \(n+1\) points with circular separation at least \(\eta/[64(n+1)]\): greedily a chosen point deletes at most \(2rN+1\) grid points in a radius r interval, and the small upper bound on n/N ensures plenty are left after n selections. The same selection works among those ordinate values.

At one such ordinate, multiply the one-variable trigonometric polynomial by \(e(2R x)\) to get an ordinary polynomial in \(e(x)\) of degree ≤n. Its magnitude at the selected points is ≤\(2M_S\); Lagrange interpolation on the unit circle bounds it everywhere by
\[
           2M_S\,A_{n,\eta},\quad A_{n,\eta}=(n+1)[32(n+1)/\eta]^n .
\]
Indeed numerator differences of unit complex numbers are ≤2 and denominator differences are ≥4 times the circular separation (enlarge 32 by an absolute constant if using the displayed greedy separation exactly). Apply the same argument in the ordinate variable for each fixed x, using n+1 of those ordinates; now p is uniformly ≤\(2M_S A_{n,\eta}²\). This proves (8) with \(k=\eta/(2A_{n,\eta}²)\); if \(M_S=0\) interpolation gives the zero polynomial and the inequality still holds. All constants are absolute and there is no continuous sampling approximation of p.

### 4.3. Exact finite quantum frame and growing low-total band

Use the explicit normalized scalar coherent windows \(\gamma_z\) and their exact discrete Weyl-covariant resolution from native_physical_untransported_porous_coordinate_and_coherent_apertures, Part II §3 (TRACE-1251). Tensor four of them, complex-conjugating the second and fourth factors to use the physical phase coordinates in the two negative symplectic copies, and denote the product window by \(\Gamma_Z\). On the physical N-grid of T^8 these give the exact tight frame \(N^{-4}\sum_Z|\Gamma_Z\rangle\langle\Gamma_Z|=I\). For a normalized state put \(h_\psi(Z)=N^{-4}|\langle\Gamma_Z,\psi\rangle|²\); its grid sum is 1, and its averages against nonnegative sampled symbols are precisely anti-Wick expectations.

Let \(\psi=\sum_{\|w\|_\infty\le R}\psi_w\) be its orthogonal total-character decomposition, with centered representatives \(R<N/4\). Simultaneous physical Weyl translations \(D_t\) exactly multiply the w component by \(e(t\cdot w)\) for grid t, and take each four-factor coherent window to the commonly translated window up to an irrelevant unit phase. Therefore for each fixed sampled Z, the function \(t\mapsto h_\psi(Z+t)\) on the translation grid agrees with the nonnegative trigonometric polynomial
\[
                    N^{-4}\left|\sum_{\|w\|_\infty\le R}
                              e(\pm t\cdot w)\langle\Gamma_Z,\psi_w\rangle
                       \right|²,
\]
of coordinate frequency ≤\(2R\). Orientation of the phase sign is immaterial. This is exact even for growing R under the stated range, not a claim of continuous Weyl translations acting on the finite fibre.

Let \(\mathcal A\) be the common-translation-invariant set of grid four-points with both macro separations ≥epsilon and \(\operatorname{dist}(\Sigma Z,0)\le d_\epsilon\). On every Z in \(\mathcal A\), §4.1 gives a grid set S_Z with size ≥\(\eta_\epsilon N²\) and \(L_\epsilon(Z+t)\ge1/2\). Apply (8) to the exact polynomial just obtained, yielding
\[
  N^{-2}\sum_t h_\psi(Z+t)L_\epsilon(Z+t)
                 \ge \tfrac12 k_{R,\eta_\epsilon}
                                  N^{-2}\sum_t h_\psi(Z+t).
\]
Sum over \(\mathcal A\); invariance of \(\mathcal A\) under every grid translation and the exact Haar counting change of variables remove the average on both sides. Since h and L are nonnegative, the global loss sum is at least \(\frac12 k_{R,\eta_\epsilon}\sum_{\mathcal A}h_\psi(Z)\).

The initial Husimi mass outside the small total aperture \(\operatorname{dist}(\Sigma Z,0)\le d_\epsilon\) is \(O_\epsilon(N^{-1/2})\) uniformly on \(P_R\) for \(R=o(N)\): choose a smooth nonnegative total-chord test equal to one outside that aperture and zero on its smaller concentric half-ball. Its exact Weyl quantization is diagonal on total residues, hence zero on \(P_R\) eventually. Its anti-Wick expectation differs in norm by \(O_\epsilon(N^{-1/2})\). Indeed the TRACE-1251 comparison for products follows in four factors just as in two: the expectation defect of the Weyl harmonic in the tensor window is ≤\(C|\xi|/\sqrt N\) by telescoping the four scalar factors; sum the absolutely summable weighted Fourier coefficients of this fixed smooth symbol. The same comparison applies to all fixed smooth symbols in \(L_\epsilon\).

As \(b_\epsilon\) is supported in the given macro differences, \(\sum_{\mathcal A}h_\psi\ge\langle\psi,B_{\epsilon,N}\psi\rangle-O_\epsilon(N^{-1/2})\). Transfer the finitely many fixed smooth loss symbols by actual product Egorov. Its quantitative \(O_\epsilon(N^{-2})\) error follows by the exact finite Weyl sine commutator remainder for the finite Fourier sum of the four actual signed kick Hamiltonians, \(|N\sin(\pi\omega/N)-\pi\omega|\le C|\omega|³/N²\), summing the third weighted Fourier moment of the smooth four-copy propagated symbol and using Duhamel; the linear metaplectic factors obey exact Egorov. All j≤J fixed. This proves (7) with \(\kappa=k/2\) after absorbing the finite \(O_\epsilon(N^{-1/2})\) errors. Formula (8) gives the advertised inverse-power lower bound on κ in the logarithmically growing range by making \(a_\epsilon\) sufficiently small.

### 4.4. Corresponding monitored finite-block consequence, and limitation

Inequality (7) describes free evolution and tests at its dates, not an assumed measured history. One exact monitored consequence may be drawn explicitly. Let \(A_N=Q_N^{1/2}\) and \(v_0=\psi,\ v_j=A_N T_N v_{j-1}\) for \(j=1,\ldots,J\). On \(P_R\) the initial Q equals identity eventually, since q=1 in a fixed neighborhood of zero. Set \(\delta_j=\|v_{j-1}\|²-\|v_j\|²=\|(I-Q_N)^{1/2}T_N v_{j-1}\|²\) and \(\delta=\sum_j\delta_j=1-\|v_J\|²\). Functional calculus gives \(\|(I-A_N)u\|\le\|(I-Q_N)^{1/2}u\|\). Telescoping then gives \(\|T_N^j\psi-v_j\|\le\sum_{i\le j}\sqrt{\delta_i}\le\sqrt{J\delta}\). In particular the jth free-loss norm squared is at most \(2\delta_j+2J\delta\) by inserting \(T_N v_{j-1}\). Summing with zero initial loss gives the monitored norm deficit
\[
  1-\|(A_NT_N)^J\psi\|²
     \ge \frac{\kappa_{R,\epsilon}\langle\psi,B_{\epsilon,N}\psi\rangle
                                 - C_\epsilon N^{-1/2}}{2(1+J²)} .
\]
This does not silently iterate the bound on subsequent blocks: after monitoring, the state need not lie in \(P_R\) or have macro mass away from the pairing sets. Nor does it claim a signed one-step tensor trace bound. The genuine gain here is a quantitative **wide** total-aperture loss starting from low-total values through \(R\) of order \(\log N/\log\log N\), at arbitrary positive macro separation, with a loss rate at least inverse small power of N for states carrying fixed such macro mass. The whole total-aperture complement, recurrent access to this low-total input sector, and near-permutation quantum modes remain open.

## Part II: Actual tensor macro escape from a single narrow total-character strip

**Theorem.** For the actual two-copy tensor adjoint \(T_N=(\operatorname{Ad}U_N)^{\otimes2}\), the quantitative macro loss in the relative tensor translation-orbit theorem §4 extends to input states restricted in **only one** total translation character, not both coordinates. Fix a macro separation \(\epsilon>0\). There are positive constants \(d_\epsilon,\eta_\epsilon,a_\epsilon\), a fixed finite date J, and an integer \(M_0\) depending only on that separation and the literal map. Use the physical Weyl total residue w indexed by its exact common-translation character \(D_t\psi_w=e(t\cdot w)\psi_w\) (the fixed rotation J converts the ordinary total Weyl covector to this indexing). Take any integer direction \(k=(1,M)\) with \(M_0\le |M|\le c_\epsilon N\) for a sufficiently small fixed \(c_\epsilon>0\). Let \(P_{R,k}^{\rm strip}\) project onto those residues obeying
\[
     \operatorname{dist}(\Sigma_{\rm phys}(w/N),0)\le d_\epsilon/2,\qquad
            |\operatorname{center}_{N}(w\cdot k)|\le R .
\]
The linear rotation \(\Sigma_{\rm phys}\) here is the physical total-chord coordinate associated with w, and the first threshold is a fixed macroscopic neighborhood, not \(R/N\) in the other direction. For \(R\le a_\epsilon\log N/\log\log N\) and normalized \(\psi\) in this subspace,
\[
 \sum_{j=0}^J\langle T_N^j\psi,(I-Q_{\rm wide})T_N^j\psi\rangle
      \ge \kappa_{R,\epsilon}\langle\psi,B_{\epsilon,N}\psi\rangle
                               -C_\epsilon N^{-1/2},       \tag{1}
\]
where \(Q_{\rm wide}\) is the positive smooth total-chord mask supported in a fixed sufficiently small \(\delta_0\)-ball and equal to one near zero, and \(B_{\epsilon,N}\) is any fixed positive anti-Wick macro separation test as in the prior theorem. Uniformly also in the direction k above,
\[
 \kappa_{R,\epsilon}\ge
       \exp[-C(1+R)\log(C(1+R)/\eta_\epsilon)]\ge N^{-1/8}
\]
eventually by making \(a_\epsilon\) sufficiently small.

For the actual full low-total Green aperture of physical radius \(C_{\rm G}\tau\), this applies without any second narrow-coordinate restriction whenever \(C_{\rm G}\tau<d_\epsilon/2\). The constant \(d_\epsilon\) can be chosen as a fixed small multiple of \(\min(\delta_0,\epsilon^2)\), independent of \(\tau\) apart from the already literal-map constants; thus this includes the Green aperture for moderate fixed macro separations at \(\tau=10^{-80}\). The result applies directly to a monitored hard Green aperture as well below. It does not say that every trapped tensor state enters one of these strips, or allow summing nonorthogonal strip states without controlling interference. No full tensor fourth moment is inferred.

### 1. Exact three-frequency rigidity on a near-parallelogram, and escape along every selected translation line

Use the audited scalar correction \(f=\ell_u(\chi_F-\mathrm{id})\) of native_relative_tensor_trapped_translation_orbit_rigidity.md §§1–2, with the three labels \(D'=L^T\{e_1,e_2,e_1+e_2\}\), all having \(|\widehat f(k')|\ge\tau/3000\). The actual conjugacy is \(\chi_F F=L\chi_F\). Use alternating signs \(+,-,+,-\) on the four physical coordinates; \(\Sigma Z=z_1-z_2+z_3-z_4\), and denote by s its small real representative. For an exact physical parallelogram \(Z=(x+a,x,y,y+a)\), the nonzero Fourier coefficient at some \(k'\in D'\) of
\[
 H_Z(t)=\ell_u s+f(z_1+t)-f(z_2+t)+f(z_3+t)-f(z_4+t)
\]
has magnitude at least \(c_1\tau\epsilon^2\) when \(\operatorname{dist}(a,0),\operatorname{dist}(y-x,0)\ge\epsilon\), by the exact double-character difference and two-of-three label intersection proof of the prior theorem. For an arbitrary quadruple with these same two separation conditions and \(|s|\le d_\epsilon\), replace \(z_4\) by \(z_1-z_2+z_3\) solely to estimate that coefficient. The coefficient's character multiplier changes by at most \(2\pi|k'||s|\), times \(|\widehat f(k')|\). Thus if \(d_\epsilon\le c_2\epsilon^2\) with fixed sufficiently small c_2, the very same nonzero coefficient of the original \(H_Z\) is still at least \(c_1\tau\epsilon^2/2\), after decreasing c_1 harmlessly. This argument uses the ratio in the *character multiplier* before multiplying by the fixed Fourier coefficient; it does not lose an additional factor \(\tau\) in the allowed size of s. The constant \(\ell_u s\) does not affect any nonzero coefficient. Consequently
\[
 \int_{\mathbb T^2}|H_Z(t)|^2\,dt\ge b_\epsilon^2,\qquad
 b_\epsilon=c_1\tau\epsilon^2/2>0
\]
uniformly in this macro set, and its sup norm is bounded uniformly by \(C(d_\epsilon+\tau)\). Choose \(d_\epsilon<\delta_0/8\) as well, so that \(\Sigma_\chi Z=s+\sum_i\pm(\chi_F-\mathrm{id})(z_i)\) has the proper small real lift and \(H_Z\) is precisely its expanding component. The lift-recursion trapping bound (4) of the prior theorem applies without an exact physical parallelogram.

We now strengthen the **2D average** to a uniform average along every chosen one-dimensional translation line. The continuous family \(|H_Z(t)|^2\) has a common modulus of continuity and sup norm, because f is one fixed continuous periodic function and the constant s is uniformly bounded. Its common two-dimensional Fejér approximation of some fixed coordinate degree \(M_0-1\) has uniform sup error at most \(b_\epsilon^2/8\), by the ordinary Fejér uniform-continuity estimate; choose \(M_0\) larger if needed. For any integer \(M\) of magnitude ≥\(M_0\) and \(k=(1,M)\), no nonzero Fourier frequency (p,q) in this degree box satisfies \(p+Mq=0\) (increase \(M_0\) by one for strictness). Consequently for every base point \(t_0\), the line integral of the approximating polynomial at \(t=t_0+u k,\ 0\le u<1\), equals its full torus mean exactly. Applying the uniform approximation on line and torus yields
\[
                      \int_0^1 |H_Z(t_0+u k)|^2\,du
                                      \ge b_\epsilon^2/2 .
\]
By the uniform sup bound a fixed positive proportion \(c_\epsilon'>0\) of u on every such line has \(|H_Z(t_0+uk)|\ge b_\epsilon/2\), with constants independent of k. For the small centered signed conjugacy sum this is its exact expanding component, not an approximate phase. Choose J sufficiently large that the finite forward trap bound (4), now for threshold \(2\delta_0\) with the same no-wrap proof (shrink initial \(\delta_0\) by its spare factor), is below \(b_\epsilon/2\). Then on this proportion of u some date \(j\le J\) has physical total distance greater than \(2\delta_0\). The fixed smooth loss \(L_\epsilon(Z)=\sum_{j=0}^J[1-q(\Sigma F^{j,\times4}Z)]\) is ≥1 there.

The Lipschitz constant of \(L_\epsilon\) in physical coordinates is fixed. Along \(u\mapsto Z+u k\) it is at most \(C_\epsilon(1+|M|)\). For \(|M|\le c_\epsilon N\) with small enough \(c_\epsilon\), approximating u by its nearest \(N^{-1}\)-grid value changes the loss by at most 1/2. Hence every such common-translation grid line contains at least \(\eta_\epsilon N\) grid times with loss ≥1/2, uniformly over its base point Z in the stated near-parallelogram macro set and uniformly over the chosen directions. The first coordinate of k is 1, so it genuinely parametrizes N distinct translations modulo the grid, regardless of N's divisors.

### 2. Exact finite scalar bandlimit and one-dimensional discrete Remez

For each four-factor coherent grid window \(\Gamma_Z\) use the exact positive Husimi resolution from the prior theorem. Its common-translated probability density for the strip-restricted state obeys exactly, on u=j/N,
\[
 h_\psi(Z+uk)=N^{-4}\left|
      \sum_{|\alpha|\le R}e(\pm u\alpha) A_{Z,\alpha}
                       \right|^2.
\]
Indeed \(A_{Z,\alpha}=\sum_{w:\operatorname{center}_N(w\cdot k)=\alpha}\langle\Gamma_Z,\psi_w\rangle\), and on the finite translation grid character values depend only on this centered integer residue. This grouping is exact even if the unwrapped scalar products \(w\cdot k\) are large. Thus this grid density agrees with a nonnegative trigonometric polynomial in one variable of coordinate frequency ≤2R.

For any such polynomial p and subset S of at least \(\eta N\) grid values, let \(A_S=|S|^{-1}\sum_S p\). At least \(\eta N/2\) points of S have \(p\le2A_S\). Put \(n=4\lfloor R\rfloor\). For \(R\le c\eta N\) choose \(n+1\) of the good grid points separated by \(\eta/[16(n+1)]\) in circular distance by greedy deletion: each point excludes at most \(2(\eta/[16(n+1)])N+1\) grid points, and the prescribed small \(c\) leaves enough after n choices. Multiplying p by \(e(2\lfloor R\rfloor u)\) makes an ordinary complex polynomial of degree ≤n in \(e(u)\). Lagrange interpolation at the selected points bounds its full sup by \(2A_S(n+1)[8(n+1)/\eta]^n\); the numerator unit-circle chord differences are ≤2, and denominator differences are ≥4 times circular separation. Hence
\[
 N^{-1}\sum_{u\in S}p(u)\ \ge\
        k_{R,\eta}\,N^{-1}\sum_{u\in{\rm grid}}p(u),\qquad
 k_{R,\eta}\ge\exp[-C(1+R)\log(C(1+R)/\eta)] .
\]
The constant polynomial case is immediate, and if \(A_S=0\) the interpolated polynomial is zero. This is exact discrete interpolation, no continuous-grid approximation of a highly oscillatory polynomial.

### 3. Quantum loss and monitored Green aperture

Apply this scalar Remez inequality to the exact positive Husimi density of §2 along the translation lines of §1. On the macro grid set \(\mathcal A_\epsilon\) with both differences ≥epsilon and \(|\Sigma|\le d_\epsilon\), each line has its escaped subset of density at least \(\eta_\epsilon\) and loss ≥1/2. Summing the resulting inequalities over Z in this set removes the grid translation average by its exact invariance under the common translations. Nonnegativity matches the lower bound for the entire Husimi loss sum. The initial mass of \(\psi\) outside \(|\Sigma|\le d_\epsilon\) is \(O_\epsilon(N^{-1/2})\) uniformly because the strip definition restricts it spectrally to the concentric radius \(d_\epsilon/2\): use the same exact total-label Weyl quantization and anti-Wick norm comparison as in the prior theorem. Therefore the retained macro mass is at least \(\langle\psi,B_{\epsilon,N}\psi\rangle-O_\epsilon(N^{-1/2})\). Transfer the finitely many fixed loss symbols by the actual product Egorov \(O_\epsilon(N^{-2})\) remainder and the \(O_\epsilon(N^{-1/2})\) anti-Wick comparison exactly as in that theorem. This proves (1) with \(\kappa=k_{R,\eta_\epsilon}/2\); constants are independent of direction k because all the actual quantum loss symbols and the macro test are fixed, and only their classical translation sampling used k. The chosen R-range makes \(\kappa\ge N^{-1/8}\).

If a specific hard Green aperture \(P_{\rm G}\) has total radius \(C_{\rm G}\tau\le d_\epsilon/2\) and lies in the neighborhood where q=1, then \(I-P_{\rm G}\ge I-Q_{\rm wide}\) as exact commuting diagonal total-label masks. Thus (1) gives the same lower bound for the sum of **free hard-aperture** losses starting from the intersection of this aperture and the strip. For the corresponding exactly monitored block \(v_j=P_{\rm G}T_N v_{j-1}\), start with \(v_0=\psi\) and use the same norm-loss telescope (now hard). If \(\delta_j=\|v_{j-1}\|²-\|v_j\|²\), \(\delta=\sum\delta_j\), the jth free hard loss is at most \(2\delta_j+2J\delta\). Therefore
\[
 1-\|(P_{\rm G}T_N)^J\psi\|²
    \ge \frac{\kappa_{R,\epsilon}\langle\psi,B_{\epsilon,N}\psi\rangle
                         -C_\epsilon N^{-1/2}}{2(1+J²)}.
\]
This is a genuine native hard total-aperture estimate on a **single-character strip** subspace and macro non-pair test.

The theorem can be applied to any direction in the stated interval but one must not silently combine strip-wise coherent input states into a full low-total estimate: the positive losses have off-diagonal matrix elements between different strip sectors. Neither repeated return to a strip nor microscopic pair-state control has been established. The full low-total trapped classical continuum remains, and this estimate does not give its complete signed or tensor norm contraction.


### Arbitrary scalar strip centers

The scalar strip condition may equally be \(|\operatorname{center}_N(w\cdot k-c)|\le R\) for any center \(c\in\mathbb Z/N\). In the exact line Husimi polynomial the common character \(e(\pm uc)\) factors out of the amplitude on the finite grid, and cancels in its squared modulus, leaving exactly the same degree \(2R\). Every other estimate is unchanged. Thus the norm deficit applies to a narrow bin of *any* scalar total-label value (while retaining the small full physical total aperture and macro separation). Coherent summation over many such bins is not authorized by this result; a general full-aperture state can localize at a non-permutation classical trapped point.

### 4. Improved interpolation: the strip width can be proportional to log N

The elementary one-dimensional interpolation of §2 admits a stronger bound (independently suggested by Annular). Among the ≥\(\eta N/2\) good sample values with \(p\le2A_S\), choose one semicircle containing at least \(\eta N/4\). Choose \(n+1\) of these with separated circular distance \(r=\eta/[64(n+1)]\) by the same greedy deletion, using \(n=4\lfloor R\rfloor\) and \(R\le c\eta N\). Order their real representatives in the selected semicircle as \(u_0<\cdots<u_n\). Every distance is ≤1/2, and \(|u_j-u_i|\ge r|j-i|\). Thus the exact Lagrange denominator at node j is bounded below by
\[
        \prod_{i\ne j}|e(u_j)-e(u_i)|
                     \ge (4r)^n j!(n-j)! .
\]
For a point anywhere on the unit circle the numerator is ≤\(2^n\). Summing the Lagrange basis magnitudes now gives
\[
  \sup p \le 2A_S\frac{2^n}{(4r)^n}
                 \sum_{j=0}^n \frac1{j!(n-j)!}
          =2A_S\,\frac{r^{-n}}{n!}
          \le2A_S (C/\eta)^n ,
\]
where \(n!\ge(n/e)^n\) and \(r^{-1}=64(n+1)/\eta\). The cases n=0 and vanishing M_S are as before. Thus the improved Remez fraction in (8)'s one-dimensional analogue is
\[
                    k_{R,\eta}\ge \exp[-C(1+R)\log(C/\eta)] .
\]
All subsequent quantum and monitoring estimates in §3 are unchanged. In particular the theorem's allowed strip width strengthens from \(a_\epsilon\log N/\log\log N\) to **\(R\le a_\epsilon\log N\)** for a sufficiently small constant \(a_\epsilon>0\) depending on the fixed geometry, still with \(\kappa_{R,\epsilon}\ge N^{-1/8}\). This strengthening uses the product of factorial spacings rather than treating every node denominator by only its nearest-neighbor separation.

## Part III: Exact discrete Remez sharpening: full logarithmic low-total and strip macro escape

The two native tensor macro escape proofs (native_relative_tensor_trapped_translation_orbit_rigidity.md §4 and native_tensor_single_total_character_strip_escape.md §§1–3) can enlarge their exact low-total character bandwidth from order log N/log log N to order log N, with the same inverse-power lower loss and all previous macro and monitored-block scopes. The only change is an elementary interpolation estimate below; no additional Egorov or smoothness is required. This sharpening does not control unrestricted strip interference or microscopic near-pair states.

### 1. Factorial improvement of the finite-grid interpolation bound

Let \(N\ge 2\), \(\eta\in(0,1]\), and let p be a nonnegative trigonometric polynomial on the unit circle of integer degree \(d\ge0\). Let \(S\subset N^{-1}\mathbb Z/\mathbb Z\) have cardinality at least \(\eta N\), and put \(A_S=|S|^{-1}\sum_Sp\). Write \(n=2d\) and assume \(n+1\le\eta N/32\) (the constant case needs no such restriction). Then
\[
  \frac1N\sum_Sp
  \ \ge\ \frac{\eta}{2}(256e/\eta)^{-n}
                     \frac1N\sum_{\rm grid}p.                  \tag{1}
\]
In fact for n>0, at least \(\eta N/2\) points in S satisfy \(p\le2A_S\). Split these points into two half-open semicircles, and retain a semicircle with at least \(\eta N/4\) such points. In its real interval coordinates choose greedily \(n+1\) distinct points mutually separated by at least \(r=\eta/[64(n+1)]\). After at most n choices at most \(n(2rN+1)\le\eta N/32+n\le\eta N/16\) grid points are forbidden, which is strictly below the available count. Sort these nodes \(x_0<\cdots<x_n\) in their real interval of length at most 1/2. They satisfy \(|x_i-x_j|\ge r|i-j|\), and since differences are at most 1/2,
\[
  |e(x_i)-e(x_j)|=2\sin(\pi|x_i-x_j|)\ge4r|i-j|.
\]
Thus the Lagrange denominator for node j is at least \((4r)^n j!(n-j)!\). Multiplying p by \(e(dx)\) gives an ordinary polynomial of degree at most n in \(e(x)\). Its modulus at the interpolation nodes is at most \(2A_S\); at every point of the unit circle the Lagrange numerators have modulus at most \(2^n\). The summed interpolation bound is therefore
\[
 \sup p\le 2A_S\frac{2^n}{(4r)^n}\sum_{j=0}^n\frac1{j!(n-j)!}
    =2A_S\frac{r^{-n}}{n!}
    \le2A_S(128e/\eta)^n.
\]
The last inequality uses \(n!\ge(n/e)^n\) and \((n+1)/n\le2\). This also handles \(A_S=0\): interpolation implies p vanishes. Multiplying by \(|S|/N\ge\eta\) gives (1) with its deliberately weaker constant. For the constant case d=0, the direct bound with factor \(\eta\) is stronger.

For a nonnegative two-dimensional trigonometric polynomial p of degree at most d in each coordinate on the product N×N grid and a set S of cardinality at least \(\eta N^2\), the identical method gives
\[
  N^{-2}\sum_Sp\ge \frac\eta2(1024e/\eta)^{-2n}
                            N^{-2}\sum_{\rm grid}p          \tag{2}
\]
provided n+1≤ηN/128. Indeed let A_S be the mean on S and take the good points p≤2A_S, at least \(\eta N^2/2\) in number. At least \(\eta N/4\) of the N rows have ≥\(\eta N/4\) good points: otherwise the total good count is strictly below \(\eta N^2/4+\eta N^2/4\). For each selected row apply the same semicircle interpolation with good fraction \(\eta/4\) and pointwise upper bound \(2A_S\). This bounds the polynomial everywhere in that row by \(2A_S(512e/\eta)^n\). Then for every first coordinate interpolate in the second coordinate at the selected rows, again using fraction \(\eta/4\). The result is \(\sup p\le2A_S(512e/\eta)^{2n}\), implying (2) with the broadened constant. No approximation of p by a continuous sampling integral is involved, nor any assumption of a uniform distribution of the selected nodes.

### 2. Actual application to the two established tensor macro escape proofs

In both existing proofs the squared coherent Husimi density restricted to one simultaneous grid translation line or to the full product translation grid is exactly a nonnegative trigonometric polynomial of integer coordinate degree \(d=2\lfloor R\rfloor\), where R is the centered input character bandwidth. All escaped grid sets have density ≥\(\eta_\epsilon>0\) fixed by the literal map and macro separation epsilon, independent of N and (in the strip proof) the allowed direction. Replace the prior interpolation lemma by (1) or (2) with n=4\lfloor R\rfloor, retaining the same invariant counting average over macro separated points. The new loss coefficient obeys
\[
 \kappa_{R,\epsilon}\ge c_\epsilon\exp[-C_\epsilon R].
\]
Choose a fixed sufficiently small \(a_\epsilon>0\). For every \(R\le a_\epsilon\log N\) and all sufficiently large N (depending on the fixed epsilon), both grid-size restrictions hold, and this coefficient is at least \(N^{-1/8}\). Thus all previous inequalities, including their quantitative \(C_\epsilon N^{-1/2}\) error and exact monitored loss divided by \(2(1+J^2)\), remain valid on the enlarged full logarithmic range. The macroscopic initial aperture, positive separation test and fixed escape time conditions remain exactly as in the relevant proof. No inference about iterating blocks on unrestricted states or coherent summation of strips is made.
