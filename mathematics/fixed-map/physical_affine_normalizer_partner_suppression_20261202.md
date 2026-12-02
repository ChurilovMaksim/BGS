# Physical elimination of all nonidentity affine normalizer classes, including the bare parity/time-reversal ramps

Analytic project proof, 2 December 2026; no external referee or Lean formalization. This is a new fixed-pin signed-interference *sector* statement, not an evaluation of the complete post-Heisenberg sum or a Sine₂ theorem.

## Theorem

Use the stationary forward convention \(L=S^{-1}=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), near-identity \(H\) with \(\Psi H=HL\), and the actual cyclically invariant sector amplitudes \(\beta_{N,m}(x)\), stripped of a common scalar phase. Keep odd \(N\), \(N<m<2N\) and fixed \(\tau=10^{-80}\). Let \(\mathcal N=\{B\in GL_2(\mathbb Z):BLB^{-1}\in\{L,L^{-1}\}\}\). There are \(c,C>0\), independent of \(N,m,B,v\), such that
\[
  \sup_{B\in\mathcal N\setminus\langle L\rangle,\,v\in G_m}
      \sum_{x\in G_m}|\beta_{N,m}(x)\beta_{N,m}(Bx+v)|
   \le C e^{-cm}.                                                   \tag{1}
\]
The remaining class contains \(B=I,v=0\), whose sum is \(1+O(1/N)\); translations are not covered. Arbitrary unions of at most \(\exp(cm/2)\) such affine graphs per time, even of completely unrestricted displacement order, have exponentially small total absolute mass. Saturating both primitive roots of a selected geometric pair costs at most \(m^2\), immaterial here. For \(v=0\) each fixed group element acts on unrooted orbits and the cost is just \(m\).

Let \(R=\mathrm{diag}(1,-1)\). Select *once* the ordered distinct primitive orbit pairs \((\gamma,B\gamma)\) for \(B\in\{-I,R,-R\}\). For the unperturbed cat, all three partners of generic \(\gamma\) have exactly the same sector phase as \(\gamma\). Their bare once-counted contribution to \(|\mathrm{Tr} M_N^m|^2\) is \(3m(1+O(m\lambda^{-m/2}))\). Hence their normalized contribution in the *original* post-Heisenberg window tends to \(3\int_1^2 t w(t)\,dt\). For the literal physical kick the corresponding sector in conjugacy labels has exponentially small absolute mass by (1). This destroys a genuine positive bare off-diagonal ramp, at the same time and normalization, including the canonical reversed-orbit partner. It is not a statement that all possible nonlinear approximate time reversals cancel or that the remaining physical contribution is negative.

## Source and convention audit

The [exact odd trace identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md)
and [Gaussian cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md)
give the rooted amplitudes and their modulus comparison in the stated forward convention.
The classical input is [weighted periodic equidistribution](weighted_periodic_equidistribution.md);
the separated-time estimate needed here is proved below.
The zero-coupling amplitude and winding character use the
[exact odd trace identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md),
§§6–9, evaluated on the constant quadratic kernel.
The supplied Work calculation (SHA-256 5e64230d16b046837b133c6ef4bef98506343b53de0f5d085565b25fe05e3273),
§§3, 6–8, provided an independent source comparison for these quantities.
The new Fourier exclusions and nontranslation masks are not assumed as inputs.

## 1. A four-mode explicit distinction in the actual invariant area

Let \(z_k=\int e(-k\cdot x)d\nu(x)\), \(\nu=(H^{-1})_* dX\), \(e(u)=\exp(2\pi i u)\). For \(|\tau|\le10^{-40}\) the inverse conjugacy at the pin satisfies \(H^{-1}(z)=z-\tau Y(z)+R(z)\), \(\|R\|_\infty\le10^7|\tau|^{3/2}\), \(\|H^{-1}-\mathrm{id}\|\le120|\tau|\), where \(V=-J\nabla g/(2\pi)\), \(J(q,p)=(p,-q)\), and \(Y=\mathcal G V\) with
\[
 \mathcal G V(x)=\sum_{j\ge0} L^jP_sV(L^{-j}x)-
                 \sum_{j\ge1} L^{-j}P_uV(L^jx).
\]
For explicit size control, \(\|V\|_\infty\le30,\operatorname{Lip}V\le2000\) from the Fourier list; \(\|\mathcal G\|_\infty<4\) by stable/unstable geometric series. The time-\(\tau\) flow displacement \(v_\tau\) has norm \(\le30|\tau|\), first-order remainder \(\le30000\tau^2\) and Lipschitz norm \(e^{2000|\tau|}-1\). On the canonical lift \(H=\mathrm{id}+y\), \(y=\mathcal G[v_\tau(\cdot+L y\circ L^{-1})]\) gives \(\|y-\tau Y\|<10^7\tau^2\) and \(\|y\|\le120|\tau|\). The same geometric series with \(\|L^{\pm j}\|\le4\lambda^j\) gives \([Y]_{1/2}<10^5\). Substituting \(x=H^{-1}(z)\) yields the stated inverse remainder. This repeats the key dependency and does not differentiate the conjugacy in space.

Consequently any fixed nonzero \(|k|\le3\) satisfies \(z_k=2\pi i\tau k\cdot\widehat Y(k)+O_k(|\tau|^{3/2})\) with absolute remainder \(\le10^{10}|\tau|^{3/2}\): the two errors are \(\le2\pi|k|10^7|\tau|^{3/2}\) and \(2\pi^2|k|^2(120|\tau|)^2\). The first term uses \(\widehat h(k)=\int e(-k\cdot x)h(x)dx\). If all nonzero iterates of \((L^T)^j k\) have vertical component of magnitude \(>1\), only \(j=0\) contributes; \(\widehat Y(k)=P_s\widehat V(k)=-iP_sJ k\,\widehat g(k)\). This holds for \(e_1,2e_1,e_2\) by the explicit powers of \(L^T\). If every iterate including \(j=0\) misses the Fourier slab, the first term vanishes. For \(k=(\pm1,\pm2)\), \(L^T\) preserves the quadratic form \(k_p^2-2k_q^2=2\) and the parities; its vertical component is even and cannot vanish. Thus this second case applies. It also applies for \(k=2e_2\), since all iterates of \(e_2\) have nonzero vertical component. Put \(c_q=-2\pi/\sqrt2,\ c_p=\pi/\sqrt2\). The matrix \(P_s=(\lambda I-L)/(4\sqrt2)\) gives these two factors via \(2\pi k\cdot P_sJk\). The exact Fourier list from the original \(g\) gives
\[
 \tau^{-1} z_{e_1}= c_q(10-i)/200+O(\varepsilon),\quad
 \tau^{-1} z_{2e_1}= c_q(-i)/100+O(\varepsilon),\quad
 \tau^{-1} z_{e_2}= c_p e^{-i\alpha}/200+O(\varepsilon),
 \qquad |\tau^{-1} z_{(\pm1,\pm2)}|,\ |\tau^{-1}z_{2e_2}|\le\varepsilon,
\]
where each absolute error is \(\le\varepsilon=10^{10}\sqrt{|\tau|}\le10^{-10}\). Here \(\widehat g(e_1)=(10-i)/200\), \(\widehat g(2e_1)=-i/400\), and \(\widehat g(e_2)=e^{-i\alpha}/200\), \(e^{i\alpha}=(-3+4i)/5\). In particular all three principal coefficients have modulus \(>0.01\). The hypothesis in the statement is the literal \(\tau\), not a limit to zero.

## 2. Seven cosets, and the two-time obstruction for a moving reversal center

The centralizer of \(L\) in \(GL_2(\mathbb Z)\) consists of \(\left(\begin{smallmatrix}a&2b\\b&a\end{smallmatrix}\right)\) with \(a^2-2b^2=\pm1\), i.e. \(\{\pm C^j\}\), where \(C=\left(\begin{smallmatrix}1&-2\\-1&1\end{smallmatrix}\right)\), \(C^2=L\). Indeed the positive real units of \(\mathbb Z[\sqrt2]\) are generated by \(1+\sqrt2\): multiply a positive unit by a power to move it to \([1,1+\sqrt2)\); its conjugate has absolute value at most one, so the integer \(b\) has \(|b|<(2+\sqrt2)/(2\sqrt2)<1.21\); directly \(b=0,\pm1\) in the norm equation gives only the unit 1 in this interval. Signs and inverses recover \(C\). Since \(RLR=L^{-1}\), the reversing coset is the centralizer times \(R\). Modulo \(L^\mathbb Z\) representatives are \(I,-I,\pm R,\pm C,\pm CR\). Reduce \(B=L^s B_0\) to \(B_0\) by reindexing \(x\) by \(L^{\pm s}\), using exact orbit/cyclic invariance of \(\pi_m\) and \(\beta\).

For each representative put \(D_{B,k}(v)=z_k-e(-k\cdot v)z_{B^Tk}\). An informative time \(j\) is one where some fixed-in-advance test frequency \(k\) in \(\{e_1,2e_1,e_2\}\) has \(|D_{B,k}(L^jv)|\) bounded below by a positive constant depending on the fixed pin, not \(v,m\). For \(\pm C,\pm CR\) take \(k=e_1\) (different absolute Fourier magnitudes). For \(-I,-R\), simultaneous vanishing for the two horizontal modes would force \(z_{2e_1}\overline{z_{e_1}}^2\) real, since the reflected coefficients are their conjugates and the translation phases square. But the imaginary part of its Taylor leading coefficient divided by \(\tau^3\) is \(-99c_q^3/4000000\): polynomial expansion of \((-i)(10+i)^2\). Its absolute value is \(>10^{-3}\); with all leading moduli \(<1\), the changes from the three errors of magnitude \(\varepsilon\) are \(<7\varepsilon\). Compactness of the circle gives a strictly positive lower bound at every time.

For \(R\), simultaneous vanishing at a point \(v\) needs \(v_q=0\bmod1\) and \(e(-v_p)=z_{e_2}/\overline{z_{e_2}}\). Vanishing also at \(Lv\) would force \(0=(Lv)_q=3v_q-4v_p\bmod1\), hence that ratio is a fourth root of unity. Its leading value is \(e^{-2i\alpha}\), whose fourth power has distance \(672/625\) from one (use \(\cos2\alpha=-7/25\), \(\sin2\alpha=-24/25\)). Since the approximation to the nonzero scaled \(z_{e_2}\) has error at most \(10^{-10}\), the ratio changes by \(<5\cdot10^{-8}\), too little even after taking fourth powers. Thus the sum of the squared gaps at \(v,Lv\) is continuous and nowhere zero, hence has a positive minimum on the compact torus. This implies at least one of any two consecutive times and at least one test mode give a gap of definite size; one fixed mode has \(\gg m\) informative indices by finite pigeonhole. These estimates also handle \(v=0\).

## 3. From different centers to a physical absolute-mass bound

Set \(\pi_m(x)=\Lambda_m(Hx)^{-1}/Z_m\). From the preceding separation, select a single \(k\) and at least \(c_\tau m\) indices for which \(|D_{B,k}(L^jv)|\) exceeds a fixed positive number. Greedily thin this list to indices separated by a fixed large gap in cyclic order. This loses only a fixed factor: deleting a fixed number of indices at the ends first ensures the wrap-around gap, and greedy deletion then removes at most a fixed number per retained index. The reversed list \(-j\bmod m\) has the same spacing.

For a sampled point \(y\), sum
\[
 \operatorname{Re}\sum_{j} \overline{D_{B,k}(L^jv)}\, e(-k\cdot L^j y)
\]
over these indices. Under the equilibrium for \(y\), its center is given by the Fourier coefficient \(z_k\) at each time. Under the comparison with \(y=Bx+v\), \(x\) sampled by the equilibrium, the center uses \(e(-k\cdot L^jv)z_{B^Tk}\). Indeed
\(e(-k\cdot L^j y)=e(-k\cdot L^jv)e(-B^Tk\cdot L^{\sigma j}x)\), \(\sigma=\pm1\), and the list for \(\sigma=-1\) is reversed. The centers differ by the sum of the squared gaps, of order at least a constant times \(m\).

Apply the separated-time estimate proved below separately to the two lists. The coefficients are bounded deterministic functions of the prescribed \(v\), the finitely many test frequencies are fixed, and the separation and threshold constants depend only on the fixed pin. The event cut halfway between the two centers has one bad tail bounded by \(O(e^{-c_\tau m})\) under each opposite periodic law. Cauchy–Schwarz on the event and its complement bounds their Hellinger affinity by the same form with a new exponent. Since \(B\) permutes \(G_m\), the affinity is exactly \(\sum_x\sqrt{\pi_m(x)\pi_m(Bx+v)}\). The uniform physical modulus bound and \(Z_m=O(1)\) give (1). This positive-weight argument never assumes randomness of the physical phases.

As a separate non-invertible example \(y=2x+v\) has the same exponential conclusion from \(k=e_2\) and \(|z_{2e_2}|\ll|z_{e_2}|\). Each fiber has at most four points, so the sum of square roots along the map is at most twice the affinity with its pushforward (Cauchy–Schwarz inside fibers). This is not used in the three-ramp assertion.

### Uniform separated-time estimate

For any uniformly bounded Lipschitz family of real observables \(f_j\)
and any fixed \(\zeta>0\), there is a fixed gap \(M\) so that for any \(q\)
times \(0\le j_1<\cdots<j_q<m\) spaced by at least \(M\),
\[
 \pi_m\left(\left|\sum_j(f_j(L^j x)-\nu(f_j))\right|\ge\zeta q\right)
 \le C_\zeta e^{-c_\zeta q}.
\]
The sum is over the \(q\) selected times. The constants are uniform in
the period and in the deterministic coefficients of the observables.

Pull the primitive Markov coding of \(\Psi\) back through \(H^{-1}\), so
the coded equilibrium projects to \(\nu\). Use the normalized
one-sided Hölder transfer \(\mathcal L\) for the future potential, with
\(\mathcal L1=1\) and invariant Gibbs probability \(\widetilde\nu\).
Use its natural extension on two-sided cylinders. For a prefix
cylinder \(E=[u]\) of length \(r\), \(\mathcal L^r1_E\) is the exponential
of the normalized potential sum along the prefix if concatenation is
admissible, and zero otherwise. On tails with the same first symbol,
admissibility is constant; summable variations bound logarithmic
distortion uniformly in \(r\). On a maximizing first-symbol cylinder
the weight is at least a fixed fraction of its maximum, and these
finitely many cylinders have uniformly positive measure. Thus the
Hölder norm of \(\mathcal L^r1_E\) is at most \(C\widetilde\nu(E)\) with
\(C\) independent of \(r\). Sum over atoms and apply the transfer gap:
for an event \(E\) of the first \(r\) symbols and any future event \(F\),
\[
 |\widetilde\nu(E\cap\sigma^{-(r+d)}F)-\widetilde\nu(E)\widetilde\nu(F)|
 \le C\theta^d\widetilde\nu(E)\widetilde\nu(F),\qquad \theta<1.
\]
By summing over nonnegative simple functions, the expectation of the
product of \(q\) nonnegative functions of finite windows separated by
\(d\) symbols is bounded by the product of their expectations times
\((1+C\theta^d)^{q-1}\).

Approximate each coded observable on a fixed centered coding window
with uniform error at most \(\zeta/16\); centering at the expectation
at most doubles the error. The approximation follows from Hölder continuity
of the coding and the common Lipschitz bound. The product estimate
and the elementary bound for centered bounded variables give an
exponential moment at most \(\exp[q(C\theta^d+C't^2)]\) for the sum
of centered approximants. First choose small fixed \(t>0\), then large
fixed \(d\), so that \(C't^2+C\theta^d<t\zeta/4\). Exponential Markov
bounds with both signs of \(t\) give exponential Gibbs tails even at
threshold \(\zeta q/2\).

For every \(x\in G_m\) choose a symbolic lift, not necessarily
periodic, and take its cylinder on \([-R,m-1+R]\) with fixed padding
\(R\). These cylinders are pairwise disjoint for large enough \(R\):
a shared cylinder forces the two label orbits within expansivity at all
\(m\) times, hence at all times. Increasing the padding once more
ensures the centered sum varies by at most \(\zeta q/4\) on each
cylinder. The Gibbs lower bound at pressure zero bounds the cylinder
mass below by a uniform constant times \(\Lambda_m(Hx)^{-1}\): the
extra \(2R\) potential terms are bounded and the unstable multiplier
is the exponential of the periodic sum of the unstable log Jacobian.
Also \(Z_m=\sum_x\Lambda_m(Hx)^{-1}\) is bounded away from zero by the
weighted periodic theorem (the finitely many short periods have
positive weights). Summing the disjoint cylinders over the periodic
tail and using the Gibbs tail bound proves the estimate, including
boundary points.

## 4. Bare root saturation, stabilizers and normalization

Let \(G=L^m,\ n=(G-I)x\in\mathbb Z^2\) for a lift of \(x\). For \(-x\) both entries of \(n\) and \(x\) change signs and \(S_m\) is unchanged. For \(Rx\), choose the lift \(Rx\); its winding is \(n'=-RG^{-1}n\). Since \(\det R=-1\),
\(\det(n',Rx)=\det(G^{-1}n,x)=\det(n,Gx)=\det(n,x)\).
Also \(G\equiv I\bmod2\), \(R\equiv I\bmod2\), so \(n'\equiv n\bmod2\) and the boundary product correction is the same modulo 1. Thus the bare periodic phase is exactly equal, independent of \(N\), and after the common scalar and constant Gaussian amplitude all four rooted amplitudes are equal. Cyclic root shifts do not change the finite sector phase. This is an exact quadratic assertion, not a random-phase approximation.

The number \(H_m=|G_m|=\lambda^m+\lambda^{-m}-2\). Nonprimitive labels are \(O(m\lambda^{m/2})\) by the union over proper divisors. Primitive \(\gamma\) fixed by \(-I\) has some \(L^j x=-x\), hence \(m\mid 2j\) and \(j=0\) or \(m/2\). The first gives at most four labels, the second \(O(\lambda^{m/2})\) via \(|\det(L^{m/2}+I)|\). For \(R\) or \(-R\), conjugating \(L^j(\pm R)\) by a power of \(L\) reduces it to \(\pm R\) or \(\pm LR\), depending on the parity of \(j\). Each of these four fixed involutions has \(I-A\) rank one integer, so \(\operatorname{Fix}A\) is a fixed finite union of rational circles with primitive direction \(u\). Replace the matrix of the period constraint by the integral, real-invertible \(D=L^{\lceil m/2\rceil}-L^{-\lfloor m/2\rfloor}=L^{-\lfloor m/2\rfloor}(L^m-I)\), whose operator size is \(O(\lambda^{m/2})\). On a circle \(x=x_0+t u\), at least one nonzero entry \((D u)_i\) of size \(O(\lambda^{m/2})\) requires \( (D x_0)_i +t (D u)_i\in\mathbb Z\). There are at most \(|(D u)_i|\) points modulo \(t\in\mathbb T\). Conjugacy preserves \(G_m\), so summing over \(j\) gives \(O(m\lambda^{m/2})\) labels in all. This is a label bound, not a heuristic on random axes.

Outside this exceptional set, the four Klein partners on unrooted primitive orbits are distinct. Each distinct ordered geometric pair has exactly \(m^2\) rooted pairs with common positive product \(1/H_m\) in the bare system; the number of unrooted orbits available is label count divided by \(m\). The union is bounded above by \(3m\) and below by \(3m(1-O(m\lambda^{-m/2}))\), proving the claim without double-counting exceptional pairs. In the actual system (1) bounds the same once-counted union by \(3m Ce^{-cm}\), not requiring exceptional set counts. Riemann summation with \(N^{-2}\sum_{N<m<2N} w(m/N)\) gives the claimed finite nonzero limiting bare contribution and zero physical contribution. The enormous remaining family still determines the sign and constant of the open plateau. Excluding this positive bare family does not independently supply the negative correction needed there.


## Independent root extension at the literal pin: all positive periods

The main positive-overlap bound in Sections 1–3 is classical and already uniform in m (enlarge the prefactor for bounded m). At the literal pin it is not necessary to assume m=O(N) for the physical sector factor: the [exact Gaussian cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), (5.11), (6.1), (9.5), (9.6) yields |β_{N,m}(x)|≤C exp(Cm/N²)Λ_m(Hx)^−1/2 for all positive m, at a uniform large-odd-N threshold. Indeed the leading term satisfies exactly that ratio estimate by (9.6); the contribution of the residual divided by Λ_m^−1/2 is |R_h|/Γ_0, at most C(.174/.9998)^m by (6.1) and the uniform γ_0 lower bound in (8.6). No h m smallness was assumed. The raw classical affinity decays as exp(−c m). Once N is large enough at the fixed nonzero τ to give 2C/N²≤c/2, the prefactor exp(2C m/N²) is absorbed. Thus (1) holds all positive m for every sufficiently large odd N, with adjusted c,C. For longer time bands the physical comparison remains about exactly these selected partner graphs, not total trace. This all-period extension uses the literal wide-strip Gaussian cocycle; do not infer it from the alternative clipped-contour signed-interval proof, whose exact relative estimate was established for m=O(N).


## Finite replay

Run the [integer and rational verifier](../../computations/verification/replay_physical_affine_normalizer_partner_20261202.py).
It checks the Fourier-slab exclusions, bare phase identities, and once-counted
root multiplicities on bounded inputs, not the physical asymptotic tail
or the complete signed remainder.
