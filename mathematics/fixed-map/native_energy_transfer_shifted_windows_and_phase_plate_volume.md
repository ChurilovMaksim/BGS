# Energy-transfer bounds for the native kicked map

**Claim:** `BGS-TRACE-1112`.

Scope: actual literal \(U=U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), zero character. \(A=A_N\) and \(U\) are simple by FM-008. Write \(A\phi_j=a_j\phi_j\), \(U\psi_b=e^{i\theta_b}\psi_b\), with orthonormal bases and radians. \(\mathrm{tr}_N=\mathrm{Tr}/N\). The ordinary matrix \(\Pi_{bj}=|\langle\psi_b,\phi_j\rangle|^2\) is real bistochastic. No change of the pinned operator is made in Sections 1–3. Section 4 considers explicit comparison phase plates, not an alternate literal generator.

There exist fixed \(c,\epsilon_0,\eta,C>0\), depending on the literal map, and \(H_N=\lfloor c\log N\rfloor\) such that, with
\[
C_N(d)=\frac{1}{N}\sum_j |\langle\phi_j,U^d\phi_j\rangle|^2,
\]
one has \(C_N(d)\le C(e^{-\epsilon_0 |d|}+N^{-\eta})\) for \(1\le |d|\le H_N\). Consequently for every consecutive nonempty integer interval \(\mathcal I\), with arbitrary initial time,
\[
\frac1{|\mathcal I|}\sum_{d\in\mathcal I} C_N(d)
 \le \frac{C}{\min(|\mathcal I|,H_N)},\qquad
\|\Pi\|_{\mathrm{HS}}^2\le C N/H_N .
\tag{1}
\]
The shifted-window statement also bounds the mean \(|q_d|^2\), \(q_d=\mathrm{tr}_N U^d\), by Jensen, but does not estimate a single rare clock \(j(5N/41)\), a sparse Heisenberg progression, the unmarked signed form factor, or the full folded phase comb. The new observable is the full native energy-eigenbasis diagonal survival through long shifted windows, rather than a scalar trace prefix or a pair with a different physical coupling.

## 1. Uniform short native diagonal survival

Use the maintained actual fixed-map semiclassical calculus and log Egorov (e.g. [Native Hamiltonian transport, §2](native_hamiltonian_heisenberg_transport.md) and [physical parametric eigenstate line shape, §§1–2](physical_parametric_eigenstate_line_shape.md)). The area measure for the fixed smooth mixing Anosov map has exponential correlations for fixed Hölder regularity, as used in those references: the cat is mixing and the fixed tiny deformation is structurally conjugate to it; its smooth invariant area is the Gibbs measure of the geometric potential. The quantum estimates have fixed finite symbol derivative costs. In the ordinary midpoint convention, the actual principal symbol has the shape
\[
g(q,p)=V(q)+a(q)\cos(2\pi p-\alpha),\quad
 a(q)=r(q+1/2)/100,\quad
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q).
\]
Changing the sign of the momentum orientation or phase does not change any argument. The half-period q-shift comes from the modular half inverse in the literal Jacobi hopping: its entry is \(e^{-i\alpha}r((x+2^{-1})/N)/200\). In every convention, the amplitude in p is a translate of r/100. Its finitely many zeros all have order two, because the two zero sets of the factors of r are disjoint. Uniformly in u and \(0<\delta\le1\),
\[
\mathrm{vol}\{|g-u|\le C_0\delta\}\le C_1\delta^{1/4}
\tag{2}
\]
for each fixed \(C_0\). The q set where \(|a(q)|<\delta^{1/2}\) has length \(O(\delta^{1/4})\). Else the conditional p sublevel has length \(O((\delta/|a(q)|)^{1/2})\le C\delta^{1/4}\), using the square-root bound at the two extrema of cosine. This is valid even at critical energies.

Choose \(O(\delta^{-1})\) equal bins of length δ covering the fixed bounded A-spectrum, with smooth translates/rescalings \(\chi_\ell\ge0\), equal to 1 on each bin, bounded by 1, each supported in a fixed three-bin enlargement. They have uniformly bounded overlap; their derivatives of order s are \(O_s(\delta^{-s})\). In the A basis a positive sum gives
\[
 C_N(d)\le\sum_\ell\mathrm{tr}_N\big(\chi_\ell(A)U^d\chi_\ell(A)U^{-d}\big).
\tag{3}
\]
Indeed each physical pair \(i,j\) has nonnegative weight \(\chi_\ell(a_i)\chi_\ell(a_j)|\langle\phi_i,U^d\phi_j\rangle|^2\); a diagonal pair \(i=j\) is weighted at least one by some bin.

Functional calculus gives \(\chi_\ell(A)=\operatorname{Op}_N(\chi_\ell(g))+O_{\rm op}(N^{-1}\delta^{-K})\), for one fixed \(K\), uniformly in the centers. One elementary proof uses the fixed-derivative Weyl product estimate, differentiates \(\operatorname{Op}_N(e^{it g})\), compares it to \(e^{itA}\) by unitary Duhamel with residual \(O(N^{-1}(1+|t|)^K)\), and integrates against the Fourier transform of the translated scaled smooth cutoff. Multiplying by the cutoff's Fourier translation phase preserves its absolute norm; its weighted Fourier \(L^1\) norm is \(O(\delta^{-K})\) after enlarging K. Likewise exact iterations of the fixed kick Egorov error and semiclassical trace/product calculus, with \(\|\chi_\ell(g)\circ F^d\|_{C^s}\le C_s\delta^{-s}e^{C_s|d|}\), replace (3) by
\[
\sum_\ell\int (\chi_\ell(g))(\chi_\ell(g)\circ F^d)
   +O(N^{-1}\delta^{-K}e^{C|d|}).
\tag{4}
\]
The sign of d in F is immaterial. The polynomial cost of the number of bins is included in K; the trace is normalized throughout (so op norm errors do not acquire a factor N). Smooth symbolic trace alias errors are covered by the same fixed derivatives. All estimates are in the available log-clock corridor by choosing c small enough.

Exponential mixing bounds the error in replacing the integral sum by \(\sum_\ell(\int\chi_\ell(g))^2\) by \(C e^{-\kappa|d|}\delta^{-K}\), after again absorbing the number of bins in K. The sum of squares is at most \(C\delta^{1/4}\), from bounded overlap and (2) for the largest summand. Choose \(\delta=e^{-\epsilon |d|}\) with \(\epsilon K<\kappa/2\); take \(c>0\) small enough that the error in (4) is \(O(N^{-1/2})\) for \(|d|\le H_N\). This proves the claimed short bound. In particular \(\sum_{1\le d\le H_N}\sqrt{C_N(d)}\le C\).

## 2. Arbitrary shifted actual long windows

For each \(\phi_j\) let \(b_j=1+2\sum_{d=1}^{H_N-1}|\langle\phi_j,U^d\phi_j\rangle|\), so \(N^{-1}\sum_j b_j\le C\) by Cauchy and the preceding short bound. In a block of \(h\le H_N\) dates, the vectors \(U^{-d}\phi_j\) have a Gram matrix with row sum at most \(b_j\), independently of the block starting clock. Thus Bessel against \(\phi_j\) gives \(\sum_{d\in\mathcal I}|\langle\phi_j,U^d\phi_j\rangle|^2\le b_j\). Average j. For longer windows subdivide into blocks of length at most \(H_N\) and pay at most \(\lceil|\mathcal I|/H_N\rceil\) blocks. This proves (1), first inequality, even for negative or moving starting dates. The same proof allows disjoint clocks in one interval of diameter \(H_N-1\); integer differences in each Gram row cannot repeat. In particular it is not a theorem about T-spaced Pell dates. By Markov on \(b_j\), for all but \(O(N/L_N)\) actual A eigenstates the same bound holds with C replaced by \(L_N\), for every interval simultaneously, for any \(L_N\to\infty\).

## 3. Exact Fejér row bound and connection to known regularity

For one \(\phi_j\), put \(p_b=|\langle\phi_j,\psi_b\rangle|^2\). The positive kernel \(F_H(x)=H^{-2}|\sum_{r=0}^{H-1}e^{irx}|^2\) has \(F_H(0)=1\), hence
\[
\sum_b p_b^2\le \sum_{a,b}p_ap_b F_H(\theta_a-\theta_b)
=\frac1H\sum_{|d|<H}(1-|d|/H)|\langle\phi_j,U^d\phi_j\rangle|^2.
\tag{5}
\]
Even at repeated levels this holds with any orthonormal choice, or for equal eigenvalues grouped. Sum j with \(H=H_N\) and use (3)–(4) to obtain the ordinary squared Frobenius estimate \(\|\Pi\|_{\rm HS}^2\le CN/H_N\). In particular the average inverse participation ratio of the two eigenbases is \(O(1/\log N)\), and the effective number of supported coordinates grows in typical rows; this is not unweighted spectral nonconcentration or Haar eigenvector statistics.

For credit: [TRACE-544](physical_native_pinned_isospectral_kick_branches.md) already proves regularity of every diagonal-profile inverse image of the physical spectrum, so the exact nonsingularity of the following real Jacobian is not a new independent novelty claim. A short proof/identification is useful. In the A basis the elementary coefficients of \(D(z)M_N\) are \(e_r(z)=\sum_{|I|=r}b_I z_I\), \(b_I=\det(M_N)_{I,I}\), algebraic and nonzero by FM-008; the spectral projectors of A give an algebraic orthonormal A basis. For \(J_{rj}=z_j\partial_j e_r\), take \(z_j=e^{s a_j}\) with \(a_1>\cdots>a_N\). Divide each row r by \(b_{\{1,\ldots,r\}}e^{s(a_1+\cdots+a_r)}\), a nonzero factor. The limiting entries are \(1_{j\le r}\), so det \(J\) is nonzero for sufficiently large real s. Evaluating at \(z_j=e^{it a_j}\), \(\det J\) is a finite exponential polynomial with algebraic frequencies and coefficients. Collect equal frequencies; not all coefficients can vanish by the imaginary-time witness. Lindemann–Weierstrass then gives nonzero value at the literal nonzero algebraic \(t=N\tau\), and indeed every nonzero algebraic t. For real phases \(x_j\) in \(D(e^{ix})U\), the differential of each simple eigenangle is
\[
 \partial_{x_j}\theta_b=\langle\psi_b,P_j^A\psi_b\rangle=\Pi_{bj}.
\]
This follows from \(\partial_{x_j}U=iP_j^AU\), and holds also away from zero at each simple phase-plate point. The coefficient differential factors through multiplying by the nonzero eigenvalues and the elementary-symmetric Jacobian at the simple \(\lambda_b\); the latter is the Vandermonde up to a sign. Equivalently, if the real Jacobian killed a nonzero phase direction then the complex coefficient Jacobian iJ would kill it as well. Hence \(\Pi\) is invertible, including its restriction to the centered hyperplane \(E=\mathbf1^\perp\). This local inverse holds only in the explicitly broadened phase-plate class.

## 4. Quantitative N-scale volume obstruction for phase-plate steering

Let \(V(x)=\exp(i\sum_j x_jP_j^A)U\), \(x\in E=\mathbf1^\perp\), \(\|x\|_\infty\le c_0/N\) with fixed \(0<c_0<1/10\). It preserves the exact native intertwiner \(V(x)^*AV(x)=U^*AU=M_N^*AM_N\) and determinant; the fixed kinetic left generator A can be retained since the added plate commutes with it. An arbitrary plate need not be a smooth finite-support native generator, and is not the literal \(x=0\) question.

Uniformly in this cube \(\|V(x)^d-U^d\|_{\rm op}\le |d|\|x\|_\infty\). For any A eigenstate, the difference of the two positive squared diagonal survival entries at d is at most \(2|d|\|x\|_\infty\). In (5) its mean over the short clock block costs \(O(H_N/N)\), negligible compared to \(H_N^{-1}\). Thus the Frobenius bound \(CN/H_N\) for the real eigenphase Jacobian holds uniformly wherever the perturbed levels are simple, with (5) valid even when they are not. One can choose the midpoint of the largest actual gap as one common argument cut: the gap is at least \(2\pi/N\), and the spectral inclusion for a normal perturbation of norm at most \(c_0/N\) cannot cross that midpoint. The lifted sorted eigenangle map \(\Theta(x)\) is Lipschitz on this cube (Hermitian branch of the matrix logarithm followed by ordered eigenvalues), with increments in E since the determinant is constant. The discriminant of \(V(x)\) is real analytic and nonzero at \(x=0\), so the nonsimple set has zero \((N-1)\)-dimensional measure. At all other x, \(\mathrm{D}\Theta(x)\) on E equals the restriction of the real bistochastic overlap matrix. Its centered singular squares sum to at most \(CN/H_N\); the uncentered constant direction has singular value 1 and both it and its orthogonal complement are invariant. By arithmetic–geometric means,
\[
 |\det_E\mathrm{D}\Theta(x)|\le (C'/H_N)^{(N-1)/2}.
\]
Thus for every measurable subset \(D\) in the centered input cube, the area formula yields
\[
 \operatorname{vol}_{N-1}(\Theta(D))\le
 (C'/H_N)^{(N-1)/2}\operatorname{vol}_{N-1}(D).
\tag{6}
\]
No injectivity on the domain or minimum spacing is needed; image measure is at most the integral counting multiplicities. In particular the entire image of a Euclidean input ball of radius \(r\le c_0/N\) cannot contain any Euclidean ball with radius exceeding \(C r/\sqrt{\log N}\). This is a genuine nonlinear small-image bound despite the exact local submersion. It does not show that an individual target of measure zero, including any comb, is excluded from the image.

For comparison only, an elementary local inverse guarantee uses \(\Delta_N=\min_{a\ne b}|\lambda_a-\lambda_b|\), \(\sigma_N\) the least centered singular value at zero. In a ball of radius \(c\Delta_N\) the minimum chord spacing stays comparable to \(\Delta_N\) on the continued labels. For phase directions h,k, standard simple-eigenvector differentiation gives \(|\partial^2_{h,k}\theta_a|\le C\Delta_N^{-1}\|D_h\psi_a\|\|D_k\psi_a\|\), \(D_h=\sum h_j P_j^A\). Square and sum: use one sup bound \(\|D_h\|_{\rm op}\le\|h\|_{\ell^2}\) and \(\sum_a\|D_k\psi_a\|^2=\|k\|_{\ell^2}^2\). Thus the Jacobian varies in op norm by \(C\|x\|_{\ell^2}/\Delta_N\), and a contraction proves an inverse image ball guarantee \(c'\sigma_N^2\Delta_N\) from input radius \(c''\sigma_N\Delta_N\). Here \(\sigma_N\le C/\sqrt{\log N}\) and \(\Delta_N\le2\pi/N\), so this particular guarantee is no larger than \(C/(N\log N)\); this is not an upper bound on the actual local image beyond (6).

Relation to previous results. TRACE-544 is the exact regularity precedent. TRACE-425 concerns overlaps of two actual nearby Floquet propagators, not the global overlaps between actual Floquet eigenstates and \(A_N\) eigenstates. TRACE-986 proves a fixed-five transverse estimate within a particular low fixed regular energy band, not the all-energy diagonal survival estimate or the phase-plate volume theorem. No external priority claim is made. The full T-root comb exclusion remains open.


## 5. Whole actual energy-displacement transfer at every shifted window

For \(\delta>0\) and \(u\in\mathbb R\), define the literal one-body energy-offset transition
\[
B_{\delta,u,N}(m)=N^{-1}
  \sum_{|a_i-a_j-u|\le\delta}|\langle\phi_i,U^m\phi_j\rangle|^2 .
\]
Then every nonempty consecutive integer window \(\mathcal I\) satisfies, uniformly in its start, the center offset \(u\), and \(0<\delta\le1\),
\[
 \operatorname{Avg}_{m\in\mathcal I}B_{\delta,u,N}(m)
 \le C\big(\delta^{1/4}+\min(|\mathcal I|,H_N)^{-1}\big).
\tag{7}
\]
Taking \(\delta\downarrow0\) at fixed N gives the same estimate for exact prescribed energy differences, including zero, with the first term omitted. This is stronger than diagonal survival for generic \(\delta>0\), but again concerns averaged contiguous dates, not the isolated Pell clock.

First the proof of (3)–(4) applies unchanged to the short-time near-diagonal transition \(B_{\delta,0,N}(d)\) by enlarging each equal-bin cutoff plateau so every pair with difference at most \(\delta\) is covered by one cutoff on both arguments. Use the evaluation bin size \(\rho_d=\max(\delta,e^{-\epsilon |d|})\), not the actual smaller resolution δ, in the semiclassical calculus. All error estimates remain uniform and \(\rho_d^{1/4}\le\delta^{1/4}+e^{-\epsilon |d|/4}\). Hence for \(1\le |d|\le H_N\),
\[
 B_{\delta,0,N}(d)\le C\big(\delta^{1/4}+e^{-\epsilon_0|d|}+N^{-\eta}\big).
\tag{8}
\]
Replacing \(\delta\) by any fixed multiple only changes C; for a multiple exceeding one use the trivial bound and enlarge C.

For the long-time estimate choose the true δ bins in the source energy coordinate. Let \(X_\ell=\chi_\ell(A)\), \(Y_\ell=\chi_\ell(A-u)\), where the family has enlarged common plateaus and bounded-overlap supports of width \(O(\delta)\). Include finitely many bins covering the A spectrum; if there is nonzero transition then \(|u|\le2\|A\|+1\), so no moving spectral support issue. The one-body normalized trace
\[
 D(m)=\sum_{\ell}\langle Y_\ell,\mathcal L^m X_\ell\rangle_{2,N},
 \qquad \mathcal L(X)=UXU^*
\]
is nonnegative at each m, since \(X_\ell,Y_\ell\) are positive. Exact expansion in \(\phi_i\) shows \(B_{\delta,u,N}(m)\le D(m)\). For either family \(Z=X,Y\), its self-correlations \(\sum_\ell\langle Z_\ell,\mathcal L^d Z_\ell\rangle_{2,N}\) are at most \(C B_{C_0\delta,0,N}(d)\): one common support implies \(|a_i-a_j|\le C_0\delta\), and bounded overlap controls multiplicity. For \(d=0\) they are at most C. This argument uses no functional calculus for the true δ bins at the long clocks.

Let \(G_h=h^{-1}\sum_{r=0}^{h-1}\mathcal L^r\) on normalized HS, \(1\le h\le H_N\). Its exact norm square gives
\[
 \sum_\ell\|G_h Z_\ell\|_{2,N}^2
  = h^{-2}\sum_{r,s<h}\sum_\ell
     \langle Z_\ell,\mathcal L^{s-r}Z_\ell\rangle_{2,N}
  \le C(\delta^{1/4}+h^{-1})
\]
by (8); the \(N^{-\eta}\) term is absorbed in \(h^{-1}\). At any integer center M the shifted triangular average of \(D\) equals
\[
 h^{-2}\sum_{r,s<h}D(M+r-s)
   =\sum_\ell \langle G_h Y_\ell,\mathcal L^M G_h X_\ell\rangle_{2,N}
   \le C(\delta^{1/4}+h^{-1}).
\]
Here commute the time shifts exactly and use Cauchy in the summed Hilbert space; do not model powers by successive unmeasured transition probabilities. For an interval of h consecutive dates choose M at an integer midpoint, so all its dates have \(|m-M|\le h/2\) and triangular weight at least \(1/(2h)\). Positivity bounds the ordinary average. Longer intervals partition into these blocks as in Section 2. This proves (7).

## 6. Density-one long-clock mixing of the whole macroscopic energy-transfer law

A companion consequence is not restricted to near-diagonal masks. For fixed real smooth f and g on the energy range use the centered Hermitian \(F_N=f(A)-\mathrm{tr}_N f(A)I\), \(G_N=g(A)-\mathrm{tr}_N g(A)I\). Then uniformly in every shifted consecutive nonempty interval,
\[
 \operatorname{Avg}_{m\in\mathcal I}
    |\mathrm{tr}_N(F_NU^mG_NU^{-m})|^2
       \le C_{f,g}/\min(|\mathcal I|,H_N).
\tag{9}
\]
To prove it, on the tensor square in normalized HS put \(\mathscr L=\operatorname{Ad}_{U\otimes\bar U}\), \(\widetilde F=F_N\otimes\bar F_N\), \(\widetilde G=G_N\otimes\bar G_N\). The correlation \(\langle\widetilde F,\mathscr L^m\widetilde G\rangle_{2,N^2}\) equals the nonnegative squared modulus in (9). For \(|d|\le H_N\), the two short tensor auto-correlations are the squared moduli of the corresponding one-copy centered auto-correlations, bounded by \(C_{f,g}(e^{-\kappa|d|}+N^{-\eta})\) by ordinary log Egorov and exponential mixing. Repeat the shifted triangular argument of Section 5 with these two tensor vectors. In particular, for any sequence of contiguous windows with lengths \(\to\infty\), on a density-one set of their clocks the actual measures
\[
 N^{-1}\sum_{i,j}|\langle\phi_i,U^m\phi_j\rangle|^2
                         \delta_{(a_i,a_j)}
\]
converge weakly to the product of the pushforward of area by the classical g with itself. For the precise density-one interpretation, (9) gives convergence in probability for each fixed product test; finite product approximations on a compact energy range and the spectral marginal limits from smooth semiclassical trace then give convergence in probability in a metric for weak convergence, hence a density-one subset with vanishing metric error. No high-power approximation by classical motion or a Markov evolution is made. Macroscopic joint transfer, tapered microscopic offset caps, and one fixed Pell date remain different conclusions.
