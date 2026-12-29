# Local large deviations, critical-angle resolution and exponential overshoots of genuine primitive W6 records

This concerns the original odd-dimensional zero-characteristic map with the fixed literal kick, rooted least-period \(m\) trajectories, and \(N<m<2N\). The coefficient \(\beta\) is the true W6 coefficient, not its leading semiclassical symbol. Write \(\theta=\arg\beta/(2\pi)\), \(L=\log|\beta|\), \(u=-\log J^u F/2\), and \(S_m h=\sum_{j=0}^{m-1}h\circ F^j\) in physical coordinates. For any fixed \(d\ge1\) and fixed real physical trigonometric-polynomial vector \(f\) with \(d-1\) components define
$$
 R=(L,S_m f),\qquad g=(u,f),\qquad
 p(\alpha)=P_F(\alpha\cdot g),\qquad \alpha=(q,h).
$$
Suppose the mean vectors of \(g\) on finitely many physical periodic orbits affinely span \(\mathbb R^d\). There are such native observables in **every fixed dimension** (construction below); for \(d=1\) the native modulus itself always qualifies by FM006. Fix the explicit range \(q\in[-1/8,17/8]\), containing \([0,2]\). There is a fixed \(\eta_f>0\): take \(h\) in the closed ball \(|h|\le \eta_f\). Denote this compact parameter set by \(\mathcal Q\). Put \(Z_\alpha=\sum_{\mathrm{prim}}\exp(\alpha\cdot R)\), and let \(\mathbb P_\alpha\) be the corresponding positive normalized law. A subscript \(\alpha,G\) additionally tilts by any nonnegative trigonometric polynomial \(G(\theta)\) of mean one and degree \(\le cN\), then renormalizes; \(G\) may move arbitrarily with all parameters. The positive \(c\) depends on the fixed map and the real parameter bounds but **not** on any requested fixed radial Fourier bandwidth.

**1. Stone local law with a varying angle detector.** Write \(x_\alpha=\nabla p(\alpha)\), \(\Sigma_\alpha=\nabla^2p(\alpha)>0\); \(\gamma_\Sigma\) is its centered Gaussian density. For any fixed bounded Jordan-measurable \(J\subset\mathbb R^d\), uniformly in \(y\in\mathbb R^d,\alpha\in\mathcal Q,G\),
$$
 m^{d/2}\mathbb P_{\alpha,G}\{R-mx_\alpha\in y+J\}
       = |J|\gamma_{\Sigma_\alpha}(y/\sqrt m)+o(1).                   \tag{1}
$$
This is an absolute local limit, not a relative far-tail claim. It applies to any fixed positive width, however small, including the first nonsmoothed, unwrapped true log-modulus coordinate.

**2. Relative local large deviations and joint overshoots.** Fix \(\alpha,\alpha+t\in\mathcal Q\); put \(x=x_{\alpha+t}\), \(\Sigma=\Sigma_{\alpha+t}\), \(I=t\cdot x-p(\alpha+t)+p(\alpha)\), and \(D_m=e^{-mI}m^{-d/2}\gamma_\Sigma(0)\). For every fixed bounded Jordan set of positive volume, uniformly over \(G\),
$$
 \mathbb P_{\alpha,G}\{R-mx\in J\}
       =D_m\left(\int_J e^{-t\cdot y}\,dy+o(1)\right).                \tag{2}
$$
If every \(t_i\ne0\), use the orthant \(H=\{\operatorname{sgn}(t_i)(R_i-mx_i)\ge0\ \forall i\}\). Then
$$
 \mathbb P_{\alpha,G}(H)=D_m\left(\prod_i |t_i|^{-1}+o(1)\right).     \tag{3}
$$
On this event the **unscaled** excess coordinates \(\operatorname{sgn}(t_i)(R_i-mx_i)\) converge jointly to independent exponential laws with rates \(|t_i|\), uniformly over those same angular detectors. The Gibbs covariance itself need not be diagonal. No independence of different orbit dates or phases is assumed.

**3. The actual signed readout.** For an event \(A\) in (2) or (3), write \(K_A\) for the corresponding positive integral constant; \(B_A=D_m K_A\). For all arcs \(I_0\) (normalized length), in the untilted-by-angle measure,
$$
 \begin{split}
 \mathbb P_\alpha(A,\theta\in I_0)
    &=B_A[\,|I_0|+o(1)|I_0|+O(N^{-1})\,],\\
 \mathbb E_\alpha[{\bf1}_A{\bf1}_{I_0} e^{2\pi i\theta}]
    &=B_A\left[\,\int_{I_0}e^{2\pi i v}dv+
                      o(1)|I_0|+O(N^{-1})\,\right]. 
 \end{split}\tag{4}
$$
The \(o(1)\) is uniform over arcs. Angle and mass need not have product \(\gg 1/N\). For the physical half-density \(\alpha=(1,0)\), select two such record events separately (different tilts, boxes or orthants allowed) and two opposed arcs, widths \(1/N\ll a_\pm\le1/4\). Sum \(z_\gamma\overline{z_\eta}\) over all ordered pairs of genuine geometric primitives on the two restrictions, \(z_\gamma=m\beta_\gamma\). Minus its real part is
$$
 (1+o(1))e^{2mp(1,0)}B_{A_+}B_{A_-}
       {\sin(\pi a_+)\sin(\pi a_-)\over\pi^2}.                        \tag{5}
$$
The negative sign is not a probabilistic analogy: this is a coherent sum in the literal map evaluated by its two distinct one-orbit factors. Positive fixed large-deviation rates, not only moderate tilts tending to zero, are allowed.

## A. Any fixed joint frequency band, without paying its bandwidth per step

In this section use bare coordinates \(v\), bare map \(L_0=S^{-1}\), \(H_0L_0=FH_0\), \(h_*=\log(3+2\sqrt2)\), and \(\mathcal A\) the ordinary bare Wiener algebra. TRACE625 (W1,W4--W6) supplies on the full fixed-root group
$$
 L=-mh_*/2+S_m^{0}a_0+E_{N,m},\qquad
 \|E_{N,m}\|_{\mathcal A}\le C(m/N+.22^m),\quad
 \|a_0\|_{\mathcal A}<.001,\quad a_0\ \text{real},
$$
where \(S^0\) uses \(L_0\). Also there is a separate *pointwise* comparison \(L=S_m u+O(N^{-1})\) at these clocks (TRACE1249 and the earlier physical primitive diagonal phase/modulus calculation). The norm estimate for \(E\) need not be \(O(N^{-1})\).

For every \(\varepsilon>0\) there is a real analytic physical function \(a^{(\varepsilon)}\) such that
$$
 \|a_0-a^{(\varepsilon)}\circ H_0\|_{\mathcal A}<\varepsilon.         \tag{6}
$$
Indeed use the zero-Planck right graph transform of TRACE625 §3 from its constant vacuum section. Its bare iterates converge in the vector-valued Wiener algebra at rate \(.172^j\); the scalar and its logarithm at 1 are Lipschitz on the same ball by (W4). Every finite iterate has a *physical* analytic preimage: start with a constant section, use the analytic physical Gaussian kernel of (W3), pull back by the analytic \(F^{-1}\), and apply the finite contraction formula, sums, and scalar division. On the compact real torus each required denominator is uniformly nonzero by the graph ball, so each fixed iterate extends to some positive complex strip (not uniform in its number of iterations). Taking the real part of its near-one logarithm on the real slice gives a real analytic physical function, with Wiener approximation error not increased by conjugation symmetry. This proves (6) without differentiating the structural conjugacy or assuming it preserves arbitrary analytic classes.

Here is the second important ingredient. For every fixed uniformly analytic family of modulus-one physical one-step marks \(b_j\), every fixed-group deck character \(\chi\), every integer auxiliary level \(K\ge N\), and \(N<m<2N\), the actual **plane** W6 amplitude \(b_{K,m}\) satisfies
$$
 \left|\sum_{L_0^m v=v} b_{K,m}(v)\chi(v)
                  \prod_{j<m}b_j(F^jH_0v)\right|\le C_b K.           \tag{7}
$$
For clarity about scope: TRACE1521 §5 writes any deck character exactly as a chronological product of bounded-digit physical phases. Multiply these by the given marks; the result is still a fixed uniformly analytic unit-modulus family. Apply TRACE1521 (1) with zero extra modes, \(m\le2K\), to the corrected physical packet lift, using its one trace-class step. The vacuum block has norm \(1+O_b(K^{-1})\), since for each unit-modulus smooth symbol \(s\) the exact Weyl product gives \(\mathrm{Op}_K(s)^*\mathrm{Op}_K(s)=I+O_b(K^{-1})\). The strict inner contraction, vanishing zeroth connected return and odd first return, and summable second-order return bound in that proof yield \(O_b(K e^{C_bm/K})\) before the graph trace. This argument applies also at **even** \(K\): use the zero-character tensor-power connection and ordinary-half auxiliary Weyls, not a public even-dimensional raw modular operator. TRACE1132 §A verifies both parities in the Zak decomposition, adjoints, unitary guiding kick, transverse operators and bare squeeze; retaining the original bounded half-rate and feedback recovers verbatim the coefficient operators, parity, chronological scalar-word polarization and radius bounds used by TRACE1521. The dimension enters their proofs only as \(K,\ K^{-1/2}\) and the unitary guiding Weyls acting on \(\mathbb C^K\); the graph trace is the same tensor-power holonomy and invariant physical map, as in TRACE1488 at arbitrary \(\ell=|q|N\). Dropping its vertical determinant error costs \(O(.2^m)e^{(h_*/2+10^{-6})m}\), uniformly under these unit-modulus marks.

Finally apply the exact corrected-to-plane Wiener multiplier of native_exact_w6_analytic_low_hit_shore_deletion_v2.md §3 (7), with level \(K\); it has norm \(O(1)\) for \(m\le2K\). The fiber feedback is fixed independent of dimension and its bare Wiener proof uses no parity. The tensor-power winding action agrees at both parities with the plane action, up to a single scalar, by TRACE625 (W6), the integer-comb argument in physical_primitive_diagonal_phase_modulus_joint_20261208.md §1, and the zero-character transition sign \((-1)^{K n_1n_2}\) of TRACE1132. Summing the Fourier series of that multiplier preserves the uniform bound since each character times \(\chi\) is another deck character. This proves (7), even when \(m/K\to0\): the product and ratio estimates only require \(m\le2K\), and the determinant deletion error only uses \(m\to\infty\).

For any fixed \(B<\infty\), uniformly for \(|b|\le B,\alpha\in\mathcal Q,0<|k|\le cN\), we have the genuine mixed cap
$$
 \left|\mathbb E_\alpha
    \exp(2\pi i k\theta+i b\cdot R)\right|\le C_{B,f}e^{-c' m}.       \tag{8}
$$
Apply (7) at \(K=|k|N\) with the chronologically repeated physical mark \(\exp(i[b_1a^{(\varepsilon)}+(b_2,\ldots,b_d)\cdot f])\). For negative charge conjugate the whole plane bound with the conjugated marks. TRACE625 (W1) changes \(|\beta|\exp(2\pi i k\theta)\) to the auxiliary plane coefficient via a bare multiplier costing \(e^{C_1|k|}\). Using (6), the leftover imaginary radial multiplier has norm at most \(\exp[B\varepsilon m+O_B(1)]\), up to a unit constant; choose \(\varepsilon=.01/(1+B)\). The additional real multiplier \(\exp((q-1)L+h\cdot S_m f)\) has norm at most
$$
 \exp\left[-(q-1)mh_*/2+
        m\left(.001|q-1|+\sum_j|h_j|\,\|f_j\circ H_0\|_{\mathcal A}\right)+O(1)\right].
$$
Every \(f_j\) is a physical trigonometric polynomial, hence \(f_j\circ H_0\in\mathcal A\) by the small Wiener displacement of \(H_0\). Choose \(\eta_f\) so the displayed real-marker sum and \(\|h\cdot f\|_\infty\) each stay below .01. The positive full-root mass is at least a constant times \(\exp[m((1-q/2)h_*-.001|q|-.01)]\); the at most \(Cm e^{mh_*/2}\) imprimitive roots cost exponentially little relatively even under any phase of unit modulus. These bounds follow directly from the cardinality \(|\det(L_0^m-I)|\), (W6) and the real bounds. The residual positive exponential margin in (8) is therefore at least \(h_*/2-.06\) before \(C_1|k|\) and polynomial factors. Fix \(c>0\) small once, independently of \(B\), and absorb them. The fixed mark family's constants and lower size threshold may depend arbitrarily on \(B\). Thus (8) is not uniform on a growing band. Since \(|\widehat G(k)|\le1\), summing (8) also shows \(\mathbb E_\alpha G=1+O(e^{-c'm})\) and exponential uniform closeness of the two characteristic functions for \(\mathbb P_\alpha,\mathbb P_{\alpha,G}\) on every fixed band.

## B. A nonarithmetic periodic local theorem, including boundary orbits

Work first with the classical physical record \(S_m g\) and its corresponding positive primitive \(\alpha\)-weights. The mixing finite Markov coding of this hyperbolic toral automorphism (conjugated by \(H_0\)) has uniformly bounded fiber multiplicity \(M\); see Adler, Theorems 6.5 and 8.4 and their fiber lemmas, and the explicit application in TRACE406 §2. Use a future-cohomologous Hölder representative of the vector on the shift. Periodic sums are unchanged. Standard Hölder transfer perturbation for mixing finite shifts gives analytic pressure and its variance Hessian. A zero direction implies a scalar real coboundary plus a constant (Parry--Pollicott, Propositions 4.8 and 4.10--4.12); every physical periodic orbit has a periodic lift at some multiple of its own period. The affine spanning hypothesis rules this out. Thus \(\Sigma_\alpha\) is uniformly positive definite on the fixed compact real set.

Moreover, **every** fixed nonzero real vector frequency \(s\) gives spectral radius strictly less than one for the one-sided transfer of
\(\alpha\cdot g-p(\alpha)+i s\cdot g\). Here is why the real variance criterion suffices on this connected manifold although it generally does not suffice on a symbolic system. Peripheral spectrum, by quasicompactness and equality in the triangle inequality after normalizing the real transfer, yields a circle coboundary modulo a constant: the modulus of a peripheral eigenfunction is harmonic by positivity and full support, hence constant by mixing. All coded period-\(n\) sums of \(s\cdot g-a\) therefore belong to \(2\pi\mathbb Z\) for one real \(a\). Over every physical period-\(n\) point the shift to power \(n\) permutes a nonempty fiber of size at most \(M\), so a code closes after \(jn\), \(1\le j\le M\). With \(D=\operatorname{lcm}(1,\ldots,M)\), the physical circle cocycle \(e^{iD(s\cdot g-a)}\) has trivial products on *all* periodic orbits. The Hölder Livšic theorem gives a continuous circle transfer \(v\) (apply Kalinin, Theorem 1.1, to the rotation matrices and right-normalize the transfer at one dense-orbit point to get a rotation-valued transfer). Its integral cohomology class obeys \((F^*-I)[v]=0\), since \(D(s\cdot g-a)\) is a real lift. The Hamiltonian kick is isotopic to the identity and \(\det(L_0^*-I)=2-\operatorname{tr}L_0=-4\). Thus \([v]=0\), \(v\) lifts to a real continuous function, and the remaining continuous integer discrepancy is constant on the connected torus. This makes \(s\cdot g\) a real coboundary plus constant, violating the affine span. This argument is the connected-torus mechanism of TRACE406 applied here to the primitive records, not an assertion that any positive-variance symbolic observable is nonlattice.

For precision about periodic **traces** away from zero, not just Gibbs expectations: continuity on a compact annulus \(0<\delta\le |s|\le B\) and compact \(\alpha\) gives a uniform norm bound \(C e^{-\kappa m}\) on powers of the twisted transfers in one fixed Hölder space. For each point of the compact parameter set some finite power contracts; a finite open cover, submultiplication and bounded finitely many remaining powers prove the bound, without multiplying transfers with different parameters. To approximate the periodic sum choose for each admissible length-\(r\) word \(w\) an infinite future \(v_w\) starting with that word. The sum of \(\mathcal L^m {\bf1}_{[w]}(v_w)\) over these words is paired bijectively with all period-\(m\) codes for \(r\le m\): attach \(v_w\) to their length-\(m\) word whose first \(r\) symbols are \(w\). The two sequences then agree for \(m+r\) places, so the error in the summed potential is \(O(\vartheta^r)\), \(0<\vartheta<1\). The normalized real periodic partition is \(O(1)\), hence the error in the whole sum is \(O(\vartheta^r)\). At most \(k_0^r\) cylinder indicators each have Hölder norm \(O(\vartheta^{-r})\). Choose \(r=\lfloor\delta' m\rfloor\) small relative to \(\kappa\); this proves exponential decay of the normalized twisted periodic sums throughout every such annulus.

At zero and on its fixed small complex neighborhood the periodic spectral approximation, with *leading coefficient one*, is that of Parry--Pollicott, Theorem 5.5(ii) proof, as detailed for this map in weighted_periodic_equidistribution.md (3.3) and the companion sharp moderate-tail theorem. Uniformity follows by compactness, since \(\alpha\mapsto\alpha\cdot g\) is continuous into a single Hölder space. The real norm estimates in A make both proper repetitions and rectangular partition boundary labels negligible exponentially at normalized pressure scale: before conjugacy the finite boundary sits in finitely many irrational stable/unstable line segments, each containing at most one rational toral point, so only finitely many entire periodic orbits ever hit it. A boundary fiber has uniformly bounded multiplicity, even if its symbolic lift has a multiple period. All other periodic physical roots have unique codings. In particular
$$
 Z_\alpha=e^{mp(\alpha)}(1+O(N^{-1})),                               \tag{9}
$$
using the pointwise \(O(N^{-1})\) comparison of \(L\) with \(S_m u\). For the centered classical record, at \(|s|\le\delta\) the normalized characteristic function is therefore
\(\exp(m[p(\alpha+i s)-p(\alpha)-i s\cdot x_\alpha])+O(e^{-\kappa m})\).
Its Taylor approximation to \(e^{-m s^T\Sigma_\alpha s/2}\) has absolute error at most
\(C m|s|^3 e^{-c m|s|^2}+O(e^{-\kappa m})\), after reducing \(\delta\); all constants are uniform on the real compact set.

Together these estimates prove the translated \(d\)-dimensional Gaussian local law for the classical primitive record against all Schwartz tests with compactly supported smooth Fourier transform: integrate on the small ball and the fixed annulus, rescaling \(s\sqrt m\) in the former. The integral of the characteristic-function difference, multiplied by \(m^{d/2}\), tends to zero, uniformly in the translate because its Fourier factor has modulus one. Continuity of the Fourier transform at zero gives exactly \(\gamma_{\Sigma_\alpha}(y/\sqrt m)\) times the integral of the test; all tails and covariances here are bounded uniformly on the fixed compact family.

## C. Positive windows and the true law in any dimension

For clarity the replacement \(L=S_m u+O(N^{-1})\) must **not** be made with an \(O(N^{-1})\) additive probability error, which could exceed \(m^{-d/2}\) when \(d\ge2\). The correct passage is as follows. In the classical law a nonnegative bandlimited Schwartz majorant of a unit cube exists by taking the square modulus of a smooth bandlimited bump nonzero at zero and dilating it. Consequently \(m^{d/2}\) times every translated unit-cube probability is uniformly bounded. This makes the test integral continuous, uniformly in \(m\) and the translation, in the norm \(\sum_{j\in\mathbb Z^d}\sup_{x\in j+[0,1]^d}|v(x)|\). Fourier truncations approximate compactly supported smooth functions in this norm by Schwartz convergence. Smooth majorants and minorants then imply the local law for boxes and bounded Jordan sets.

The positive true \(\alpha\)-weights differ *multiplicatively* by \(1+O(N^{-1})\), pointwise after normalization, from the classical weights. For any fixed \(\epsilon>0\) the true first coordinate is sandwiched between the \(\epsilon\)-enlargement and \(\epsilon\)-shrinkage of a classical box for all sufficiently large \(N\); other coordinates are unchanged. Use the classical law on the two boxes, then let \(\epsilon\downarrow0\). This proves the unconditional true local law, unit-cube bound, and by approximation its version for bandlimited Schwartz tests, uniformly over translates and \(\alpha\). For the conditioned-by-angle law integrate exactly the same bandlimited tests using (8): the difference from the unconditional true characteristic function is \(O_B(e^{-c'm})\) on their Fourier support. This remains negligible after multiplication by \(m^{d/2}\) for each fixed \(d\). The nonnegative majorant followed by exactly the same density and Jordan approximation proves (1) for the angle-tilted positive laws, uniformly even for detectors with height comparable to \(N\). The argument also permits integrable tests with a summable cube supremum and discontinuity sets of Lebesgue measure zero on bounded boxes, by compact approximation.

Changing weights from \(\alpha\) to \(\alpha+t\) for the *actual* record is exact. After centering at \(mx\) the prefactor is
$$
 {Z_{\alpha+t}\,\mathbb E_{\alpha+t}G\over Z_\alpha\,\mathbb E_\alpha G}
              e^{-m t\cdot x}
        =e^{-mI}(1+O(N^{-1})).
$$
The remaining expectation has integrand \(e^{-t\cdot y}{\bf1}_J(y)\) in (2). For (3), on the matching signed orthant the exponential has a summable unit-cube supremum in all components, by \(t_i\ne0\). Thus (1) and the uniform unit-cube bounds give its Gaussian local constant by truncating the tail, even though the orthant is unbounded. For the conditional excess law multiply by any bounded continuous function of the signed coordinates, perform the same truncation, then divide by (3). The limiting normalized density factors as \(\prod_i |t_i|\exp(-|t_i|y_i)\) on the positive orthant. These arguments prove (2)--(3) with the full prefactor; when \(t=0\) in (2) they agree with the central local law. For positive-volume bounded Jordan sets endpoints do not matter at this order.

Finally the angle probability conditional on \(A\) satisfies \(\int G\,d\nu=1+o(1)\) uniformly over all admitted detector polynomials: apply (2) or (3) and (8) both with \(G\) and with 1. Every arc of width \(1/J_0\), \(J_0\) a small fixed multiple of \(N\), then has mass \(O(1/J_0)\), by the mean-one centered Fejér kernel. Smoothing a sharp arc by the normalized square of that kernel (degree \(<2J_0\le cN\)) costs \(O(1/J_0)\) under \(\nu\): its error at distance \(s\) to the arc endpoints is \(O((1+J_0s)^{-3})\), and each distance layer of width \(1/J_0\) costs \(O(1/J_0)\). Normalize the smoothed polynomial by its integral \(|I_0|\) to obtain the relative \(o(1)|I_0|\) term. Apply this bound to all subarcs and integrate the smooth first harmonic by parts for the second line of (4), including endpoint atoms of size \(O(N^{-1})\). At \(q=1,h=0\), summing actual \(\beta\) over all qualifying roots gives the sum of \(m\beta\) over qualifying geometric primitives, since the total record and the phase are invariant under cyclic rerooting. The two opposite shores are disjoint, so their full signed pair sum factors exactly. Their first Haar arc harmonics have product with negative real part \(-\sin(\pi a_+)\sin(\pi a_-)/\pi^2\); the relative errors vanish for \(Na_\pm\to\infty\). Use (9) to obtain (5).

To see that the hypothesis is not vacuous for large \(d\), take the two fixed physical points with unequal unstable multipliers from FM006, and \(d-1\) further distinct periodic orbits of the fixed map. On their finite union \(E\), trigonometric polynomials interpolate arbitrary real point values: for \(y\in E\), normalize
\(\prod_{z\in E\setminus\{y\}}(2-\cos(2\pi(x_1-z_1))-\cos(2\pi(x_2-z_2)))\)
to equal one at \(y\). It vanishes at every other specified point. Sum such polynomials over each of the additional orbits to obtain \(f_j\) equal to one on the \(j\)-th orbit and zero on all other chosen orbits. Their average vectors, together with the unequal first coordinates on the original two orbits, are affinely independent. Fixed \(d\) can be arbitrary; no uniformity as \(d\to\infty\) is claimed.

**Scope and inputs.** Uniformity on every fixed frequency band does not control a band growing at an assigned rate, in particular the wrapped radial cell \(K=N\). The detector threshold on the original sharp angle is \(Na_\pm\to\infty\) for the displayed relative signed asymptotic. The dimensional local limit is about true geometric orbit statistics, not the spectral angles of \(U_N\). Removing both angular shores makes the leading first harmonic vanish but does not estimate the remainder at the needed absolute size for the unfiltered plateau. No value of the missing signed \(-4/3\), no fixed-map Sine law and no transfer from an auxiliary ensemble are asserted. Classical inputs: R. Adler, Symbolic dynamics and Markov partitions, arXiv:math/9607214; B. Kalinin, Livšic theorem for matrix cocycles, Ann. Math. 173 (2011), Theorem 1.1, https://annals.math.princeton.edu/2011/173-2/p11 ; W. Parry and M. Pollicott, Zeta functions and the periodic orbit structure of hyperbolic dynamics, Astérisque 187--188 (1990), Chapters 4--5, https://www.numdam.org/item/AST_1990__187-188__1_0/ . The original torus nonarithmetic mechanism and hard-window approximation are credited to TRACE406; the new uses are the true primitive weights, all-fixed-band mixed W6 cancellation at linear angular resolution, exact multivariate microscopic events, and their signed readout.
