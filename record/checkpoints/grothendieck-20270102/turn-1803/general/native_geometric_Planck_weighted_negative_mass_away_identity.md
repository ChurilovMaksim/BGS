# Actual geometric-orbit Planck negative mass away the identity, with many negative directions

**Statement.** Use the actual native full root terminal marks \(F_{m,k}(y)\) of c089dbcc and e6254c3e at proportional clocks \(AN\le m\le BN\). Fix any nonzero smooth nonnegative compactly supported weight \(w(\xi)\), supported away from \(0\) and in a bounded Planck square \(|\xi_i|\le\kappa\) of the validated terminal expansion. On the finitely many integer indices with \(w(k/\sqrt N)>0\), form
\[
 l_k=\sqrt{w(k/\sqrt N)}\sum_y\beta_m(y)F_{m,k}(y),
\quad
 D^{geo}_{kl}=\sqrt{w(k/\sqrt N)w(l/\sqrt N)}
       \sum_{y\sim z}\beta_m(y)\overline{\beta_m(z)}
                   F_{m,k}(y)\overline{F_{m,l}(z)}.
\]
This is the **same-geometric orbit** comparator, not the ordinary-root diagonal; it is positive by collecting the coherent vector sum of each geometric orbit. Write \(R^{geo}=ll^*-D^{geo}\), the exact signed distinct-geometric-orbit covariance on this selected physical Planck mark frame. Uniformly at proportional clocks,
\[
 \boxed{
 \operatorname{Tr}D^{geo}=N\int_{\mathbb R^2}w(\xi)d\xi+o(N),
 \qquad \|D^{geo}\|_{op}=O(\log N).
 }\tag{1}
\]
Consequently the true signed covariance has negative spectral mass at least \(N\int w+o(N)\) and at least \(c_w N/\log N\) negative directions. All these directions are in a frame entirely away from the identity mark. This is a geometric, not just ordinary-root, statement; it is complementary to e6254c3e and the full Gaussian trace baseline 9c91098d. It does not evaluate the scalar unmarked \(J_2\), the actual distinct-geometric Planck trace, or its positive exceptional direction.

We use the exact two-window periodic Gibbs estimate (3) and early offset coarea argument of 9c91098d. We also use the verified translation synthesis norm of e6254c3e and the exact fixed-order common-halo coefficient localization of af2ee02a/0317a62a. These are actual positive-root or signed terminal mark inputs, not an independence ansatz.

## 1. Weighted geometric trace from the same-orbit overlap

Put \(\epsilon=N^{-1/2}\), \(\xi=\epsilon k\). The exact trace divided by \(N^2\) is the same-geometric pair sum with weighted overlap
\[
 O_N^w(y,z)=N^{-2}\sum_k w(\epsilon k)
                         F_{m,k}(y)\overline{F_{m,k}(z)}.
\]
The bounded-\(\xi\) terminal expansion of e6254c3e is
\[
 F_{m,k}(y)=\phi_k(y)\left[1+\sum_{j=1}^3\epsilon^j
           \sum_{|\nu|\le3j} b_{j\nu,m}(y)\xi^\nu\right]
             +O(\epsilon^4)+O(e^{-cm}N^C),
\quad
 \phi_k(x)=e^{2\pi ik\cdot x}e^{-i\pi \xi^TQ(x)\xi}.
\tag{2}
\]
All \(b_{j\nu,m}\) have bounded fixed-order coefficient norms. The true \(Q(x)\) is Lipschitz, as in e6254c3e. Let \(d=y-z\), and define the leading overlap without the relative chirp by
\[
 K_N^w(d)=N^{-2}\sum_{k\in\mathbb Z^2} w(\epsilon k)e^{2\pi ik\cdot d}
         = N^{-1}\sum_{\ell\in\mathbb Z^2}\widehat w(\sqrt N(\ell-d)).
\]
Here the Fourier transform convention is \(\widehat w(\eta)=\int w(\xi)e^{-2\pi i\xi\cdot\eta}d\xi\). It is Schwartz, need not be positive, and \(\int_{\mathbb T^2}K_N^w=w(0)/N^2=0\) exactly. At \(d=0\), \(K_N^w(0)=N^{-1}\int w+O(N^{-J})\) for any fixed \(J\).

For every fixed integer \(L_0>2\), bounded support gives
\[
 |\widehat{w(\xi)(e^{-i\pi\xi^T(Q_y-Q_z)\xi}-1)}(\eta)|
 \le C_{L_0}\|Q_y-Q_z\|(1+|\eta|)^{-L_0-1},
\]
by differentiation in \(\xi\) (the parameter difference enters every finite derivative with a factor \(\|Q_y-Q_z\|\)). Poisson summation at \(d\), followed by \(\|Q_y-Q_z\|\le C\,\mathrm{dist}(d,\mathbb Z^2)\le C|d-\ell|\) for each lift, yields relative-chirp error bounded by \(C N^{-3/2} H_N(d)\), where
\[
 H_N(d)=\sum_\ell(1+|\sqrt N(d-\ell)|)^{-L_0}.
\]
The finite polynomial correction terms in (2) give the same bound: differentiation in \(\xi\) of \(w\) times the polynomial and bounded relative chirp has uniformly bounded Schwartz seminorms, and every correction has at least one factor \(\epsilon\). The \(O(\epsilon^4)\) pointwise remainder in (2), after summing only \(O(N)\) labels and normalizing by \(N^2\), contributes \(O(N^{-3})\) uniformly in the two roots, even without localization. Thus
\[
 |O_N^w(y,z)-K_N^w(y-z)|
 \le C N^{-3/2}H_N(y-z)+O(N^{-3}).
\tag{3}
\]
All constants depend on the fixed weight.

The integrated \(H_N\) over displacement is \(O(N^{-1})\) for \(L_0>2\), its sup bounded and its Lipschitz norm \(O(\sqrt N)\). For every nonzero cyclic shift the exact positive periodic mean of \(H_N(y-F^d y)\) is \(O(1/N)\) by the same two-window estimate and early-shift uniform coarea density \(D_d\) in 9c91098d; the argument only uses the nonnegative majorant, not a Gaussian sign. For the middle shifts, (3) of that source applied to the bounded Lipschitz observation \(K_N^w(x-z)\) gives mean \(0+O(N^{-J})\); this uses \(w(0)=0\). For the \(O(\log N)\) nonzero early/late shifts, bound its absolute value by \(C N^{-1} H_N\), giving total \(O(\log N/N^2)=o(1/N)\). At shift zero the diagonal has \(K_N^w(0)=N^{-1}\int w+o(N^{-1})\). The error (3) summed over cyclic shifts in positive stability mass is at most \(C N^{-3/2}(1+m/N)+O(m/N^3)=o(N^{-1})\). Imprimitive root overcount and true relative squared-weight correction are absorbed exactly as in 9c91098d §3. Since cyclic \(\beta\) is constant on its geometric orbit, these products carry positive weights, not uncontrolled unsigned distinct-root masses. Multiply the resulting weighted pair subtotal by \(N^2\) to obtain the trace part of (1).

## 2. Strong rate for the nonzero-index area mean vector

We need an \(o(N^{-1/2})\) **vector** mean, stronger than entrywise oscillatory integration with \(C^1\) Lipschitz slopes. Let \(A_\epsilon\) be the Fourier synthesis of \(\phi_k\) on the area Hilbert space, with the unit-modulus periodic \(\xi\)-extension exactly as in e6254c3e. Its translation decomposition gives \(\|A_\epsilon^*A_\epsilon-I\|_{op}=O(\epsilon)\). Also \(A_\epsilon\) tends strongly to the identity: each fixed Fourier column tends uniformly to \(e_k\) and the operator norms are uniformly bounded. Its adjoint does so as well, since
\[
 A_\epsilon^*f-f=A_\epsilon^*(f-A_\epsilon f)+(A_\epsilon^*A_\epsilon-I)f.
\tag{4}
\]
Identify the Fourier-index Hilbert space with \(L^2(dx)\) in the usual orthonormal Fourier basis.

For all \(k\ne0\) in the bounded Planck square, the leading mean \(\int\phi_k\) is the sum of terms of order \(n\ge1\) in the expansion of \(e^{-i\pi \xi^TQ(x)\xi}\). Each coefficient is a sum of at most \(4^n\) Fourier coefficients \(\widehat{Q_{i_1j_1}\cdots Q_{i_nj_n}}(-k)\) multiplied by a monomial of degree \(2n\) in \(\xi\), then by \((-i\pi)^n/n!\). For any fixed such product \(h\) in \(H^1\), and \(|k|\le C\sqrt N\),
\[
 N\sum_{k\ne0}|\epsilon k|^{4n}|\widehat h(-k)|^2
 =\sum_{k\ne0}|k|^2(|k|/\sqrt N)^{4n-2}|\widehat h(-k)|^2
 \longrightarrow0.
\tag{5}
\]
Here terms outside the bounded Planck square are set to zero; pointwise convergence and dominance by \(C^{4n-2}|k|^2|\widehat h(k)|^2\) justify dominated convergence. The \(H^1\) norm of the product is at most \(C_Q^n(1+n)\), by the uniform \(C^1\) bound on the actual \(Q\). Therefore the scaled \(\ell^2\) norms of each monomial sum in (5) are bounded by \(C^n(1+n)\), even after counting the \(4^n\) component choices. The exponential series factorial is summable. Passing through it by dominated convergence in \(\ell^2\) gives the strong leading estimate
\[
 \left(\sum_{k\in\operatorname{supp}w} w(\epsilon k)|\int\phi_k|^2\right)^{1/2}=o(\epsilon).
\tag{6}
\]
This uses Parseval of the derivative of fixed \(Q\) products, not a false uniform \(o(1/\sqrt N)\) integration-by-parts estimate per Fourier label.

For the corrected means, the finite common-halo construction of af2ee02a and 0317a62a §2 replaces \(b_{j\nu,m}\) by functions \(b_{j\nu,L}(x)\) of an actual orbit segment of length \(2L+1\), \(L=C_L\log N\), with uniform error \(O(e^{-cL})\) on all true roots. The coefficients are evaluated on a full two-sided real physical orbit when \(x\) is arbitrary. Their absolutely summable independent-date history coefficient series and exponential halo comparisons give convergence as \(L\to\infty\), uniformly in \(x\), to bounded continuous \(b_{j\nu,\infty}(x)\). Each finite halo has a physical Hölder norm polynomial in \(N\): the fixed positive Fourier algebra radius controls the sum of derivatives over the date labels, and differentiating the physical orbit inputs for \(|h|\le L\) costs at most \(C e^{CL}\). This is the same fixed Taylor-coefficient halo locality as in 0317a62a, not any assertion of smooth global stable graph at arbitrary derivative order. Choose \(C_L\) large for any required polynomial precision.

Let \(\widetilde F_{m,k}(x)=\phi_k(x)[1+\sum_{j,\nu}\epsilon^j b_{j\nu,L}(x)\xi^\nu]\) be this physical halo. For each fixed \(b_\infty\), (4) and \(b_{j\nu,L}\to b_{j\nu,\infty}\) in \(L^2(dx)\) show that the coefficient vector \(\{\int b_{j\nu,L}(x)\phi_k(x)dx\}_k\) converges in \(\ell^2\) to the Fourier coefficients (with harmless conjugate sign) of \(b_{j\nu,\infty}\). Multiplication by the bounded diagonal multiplier \(\sqrt{w(\epsilon k)}(\epsilon k)^\nu\) tends strongly to zero on every fixed \(\ell^2\) vector; in particular this holds on the selected support away from zero. For \(j=1\) one may also use the verified odd K-parity of the first correction, which gives \(|\nu|\ge1\); the \(\xi^\nu\) multiplier alone then tends strongly to zero within the bounded square, even without the support-away-zero choice. Consequently the entire first-order corrected mean vector has norm \(o(\epsilon)\), not merely \(O(\epsilon)\). The corrections of \(j\ge2\) cost \(O(\epsilon^2)\) because the synthesis operator is uniformly bounded and the coefficients uniformly bounded in \(L^2\). Combine (6):
\[
 \boxed{\quad \mu_k=\sqrt{w(\epsilon k)}\int\widetilde F_{m,k}(x)dx,
                 \qquad \|\mu\|_{\ell^2}=o(\epsilon).\quad}\tag{7}
\]
The little-oh is uniform in proportional \(m\), since the common finite halo depends only on \(N,L\) and all preceding coefficient comparisons are uniform in \(m>8L\).

## 3. Geometric operator norm via early shifts and separated cyclic mean

Work first with the exact positive stability measure \(\nu_m\) and halo marks. Its synthesis map \(A_{\mathrm{root}}\) on the selected weighted indices has \(O(1)\) operator norm: for the leading marks this is e6254c3e plus bounded diagonal weights, and for each correction multiply the leading synthesis by the bounded \(b_{j\nu,L}\) and bounded index monomial. The total corrections are \(O(\epsilon)\). For each cyclic shift \(d\), the matrix of pairings in \(\nu_m\) between halo synthesis and its \(F^d\)-shift has norm at most \(\|A_{\mathrm{root}}\|_{op}^2\) because the cyclic shift is isometric for this exact invariant positive measure. Hence the \(O(\log N)\) shifts with either \(d\) or \(m-d\) small cost \(O(\log N)\) in sum.

For each middle shift apply periodic two-window transfer (3) of 9c91098d to the physical joint test
\(\sqrt{w(\epsilon k)w(\epsilon l)}\widetilde F_{m,k}(x)\overline{\widetilde F_{m,l}(z)}\).
Its uniformly bounded sup and polynomial Hölder norm follow from the preceding halo derivative estimate, bounded \(\xi\), fixed powers and characters of size \(O(\sqrt N)\). Thus every entry equals the area mean product \(\mu_k\overline\mu_l+O(N^{-J})\) for arbitrary \(J\), increasing the fixed logarithmic seam if needed. The number of selected labels is \(O(N)\), hence the sum over \(O(N)\) middle shifts differs from the corresponding multiple of \(\mu\mu^*\) in op norm by \(O(N^{2-J})\). By (7), the latter has norm \(m\,o(\epsilon^2)=o(1)\). We obtain an \(O(\log N)\) bound for the full cyclic sum.

Restore the exact root marks (2). The uniform halo replacement \(O(e^{-cL})\) and terminal remainder \(O(\epsilon^4)+O(e^{-cm}N^C)\) give a synthesis discrepancy \(O(\sqrt N\,\epsilon^4+\sqrt N e^{-cL})=O(N^{-3/2})\) by the root-measure HS estimate, after choosing \(C_L\) large. A pairing of two bounded synthesis maps changes in op by \(O(N^{-3/2})\) per shift, hence their full cyclic sum by \(o(1)\). This is why the rootwise pointwise remainder is not multiplied entrywise by \(N^2\). The full cyclic Gram sum is positive, as each geometric orbit of primitive period \(p\mid m\) contributes \(m/p\) times its coherent orbit-sum Gram. Removing these imprimitive extra copies is a positive subtraction, so the exact geometric comparator in stability weights is bounded above in Loewner order by the full cyclic sum. Finally the actual literal squared amplitude weights are cyclic invariant and within uniform relative \(1+O_B(N^{-1})+O(e^{-cm})\) of stability weights (same positive input as e6254c3e and 9c91098d). Each orbit Gram is positive, so compare them in Loewner order, not by entrywise relative errors. This proves \(\|D^{geo}\|_{op}=O(\log N)\).

## 4. True geometric negative spectral mass

The rank-one term \(ll^*\) is positive and vanishes on \(l^\perp\). If \(l\ne0\) and \(P_l\) is orthogonal projection onto that complement, then
\[
 -\operatorname{Tr}(P_l R^{geo}P_l)
    =\operatorname{Tr}(P_l D^{geo}P_l)
    \ge\operatorname{Tr}D^{geo}-\|D^{geo}\|_{op}.
\]
For \(l=0\) the same bound uses the whole space. The negative spectral mass \(\operatorname{Tr}(R^{geo})_-\) dominates this compressed negative trace (finite spectral variational principle), hence is at least \(N\int w+o(N)\). Every negative eigenvalue is bounded below by \(-\|D^{geo}\|_{op}\), because \(ll^*\ge0\). Therefore at least \(c_w N/\log N\) eigenvalues are negative. This is a geometric comparator and excludes the identity mark. It still leaves the rank-one positive direction and the actual unmarked pair energy unevaluated.
