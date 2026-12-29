# Two overlapping pair translations cannot both dephase a flat native near-holonomy state

**Registry:** BGS-TRACE-1850. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Overlapping pair-dephasing obstruction.** On the literal odd tower \(N=41^n\), \(\tau=10^{-80}\), the two actual fixed balanced endpoint holonomies detect the coherence between relative Weyl sectors. The result is uniform over **all** density matrices and **any two nontrivial translation subgroups** of the finite physical torus, even unrelated noncyclic ones of different orders. It is not a full Haar-complement gap. An actual nonpair near-mode of TRACE-1812 shows why qualitative near time invariance, small projected loss, and flat marginals cannot imply the simultaneous pair dephasing which would close such a gap.

## 1. Density inequality and its meaning

Keep the physical signs \(s=(+,-,+,-)\) and ordered Hilbert spaces \(H,\bar H,H,\bar H\). Put \(\Lambda_N=(N^{-1}\mathbb Z/\mathbb Z)^2\) for the *physical displacement grid*, not the covector labels. For \(t\in\Lambda_N\) let \(V_N(t)\) be the ordinary Weyl translation taking a coherent packet from center \(x\) to \(x+t\) up to phase. On a negative leg use the conjugate translation, with the physical reflected packet convention, so its physical center also moves by \(+t\). If the convention indexes Weyls by covectors, compose with the fixed canonical displacement rotation first. Write \(V_{ab,N}(t)\) for these translations on two distinct legs \(a,b\), identity elsewhere. For any subgroup \(G\le\Lambda_N\) define the completely positive trace-preserving pair twirl and its defect
\[
 {\cal T}_{ab,G}\rho=|G|^{-1}\sum_{t\in G} V_{ab,N}(t)\rho V_{ab,N}(t)^*,
 \qquad d_{ab,G}(\rho)=\|\rho-{\cal T}_{ab,G}\rho\|_1 .
\]
The projective Weyl multipliers are irrelevant under conjugation. All such conjugation actions commute, even for overlapping pairs whose underlying unitaries may commute only up to scalar. Each twirl is trace-norm contractive on Hermitian differences and idempotent.

Let \(R_1,R_2\) be the actual balanced holonomies for winding labels \(v_1=(7,0),v_2=(0,1)\). For density \(\rho\ge0,\operatorname{Tr}\rho=1\), write \(m_a=\|\rho_a-I/N\|_1\) for its ordinary reduced one-leg state and \(\delta_j=1-|\operatorname{Tr}(\rho R_j)|\). Fix any distinct \(a,b,d\). In particular one may take \(a\) to be an outgoing leg and \(b,d\) the two incoming legs, or their reversals. Set \(\gamma=\tau/3000\). For all sufficiently large tower levels, uniformly over \(\rho\) and every \(G,H\le\Lambda_N\) with \(|G|,|H|>1\),
\[
 \boxed{\quad \delta_1+\delta_2+m_a+d_{ab,G}(\rho)+d_{ad,H}(\rho)
                       \ \ge\ \gamma^2/24 .\quad}                    \tag{1}
\]
The finite onset need not be numerically accessible. Neither \(G\) nor \(H\) needs to have order tending to infinity. In particular (1) is stronger than an abstract limiting assertion about circles or a restriction to polarizations with sublinear coordinate lifts. No claim is made for a trivial translation group.

For a family of near-holonomy states with all \(m_a\to0\) and \(\delta_j\to0\), let \(d_{ab}^*=\min_{G\ne0}d_{ab,G}\) at each level. Inequality (1) holds with the two independent minima. Thus the edges of the physical endpoint graph with \(d_{ab}^*<\gamma^2/100\) form a **partial matching** at every sufficiently large level: there cannot be two such edges meeting a vertex. The statement also holds on the natural bipartite graph of opposite signed legs. It does not assert that every state has a soft edge, or specify which matching is selected.

## 2. A nonzero fixed Fourier witness for every pair of subgroups

Write \(gF=L g\) in the physical-to-linear orientation and choose its real periodic correction \(d=g-\mathrm{id}\). TRACE-1260, Part I, (3), gives \(\ell=(1,-\sqrt2)\), \(f=\ell\cdot d\) and
\[
   |\widehat f(k)|\ge\gamma,\qquad
   k\in{\cal A}=L^{\mathsf T}\{(1,0),(0,1),(1,1)\}.
\]
It also gives the small-lift bound \(4\|d\|_\infty<1/100\) at the literal coupling, in its fixed small macro aperture. A different near-identity structural normalization changes only a constant: two physical-to-linear choices compose to a map \(\mathrm{id}+b\) commuting with \(L\); after subtracting a constant the bounded periodic correction satisfies \(b(Lx)=L b(x)\), and boundedness in both time directions with hyperbolic \(L\) gives \(b=0\). None of the nonzero Fourier coefficients or mixed differences below depends on that constant. Use the small representative.

Let \(m_N\) be uniform probability on the grid \(\Lambda_N\), and \(\widehat f_N(k)=\int f(x)e(-k\cdot x)\,dm_N(x)\). Continuity and Riemann sums at only three fixed physical frequencies give \(|\widehat f_N(k)|\ge\gamma/2\) simultaneously for \(N\) large. Write \(\Delta_y\Delta_z f(x)=f(x+y+z)-f(x+y)-f(x+z)+f(x)\). Every two distinct members of \({\cal A}\) are a unimodular basis. A nontrivial \(G\) can be annihilated by at most one member: if two were trivial characters then every point of \(G\) would pair integrally with a basis, hence would be zero on the torus. The same holds for \(H\). Therefore at least one \(k\in{\cal A}\) is nontrivial on both \(G\) and \(H\), even when their directions are different or have modular aliasing.

For this \(k\), orthogonality of characters on each finite group gives \(\mathbb E_{y\in G}|e(k\cdot y)-1|^2=\mathbb E_{z\in H}|e(k\cdot z)-1|^2=2\). Testing the \(k\)-th Fourier coefficient of the mixed difference against a unit character, then Cauchy--Schwarz in \(x\), yields
\[
 \mathbb E_{x\sim m_N,\ y\in G,\ z\in H}|\Delta_y\Delta_z f(x)|^2
       \ge 4|\widehat f_N(k)|^2\ge\gamma^2 .                        \tag{2}
\]
There are no unbounded physical harmonics, derivatives of the structural conjugacy, arithmetic equidistribution assumptions, or dependence on any subgroup's smallest generator in (2).

## 3. Native pair twirls, positive physical Husimi measures, and a four-corner cancellation

Let \(\nu=\mu_\rho\) be the normalized positive grid product-Husimi measure of TRACE-1318, and \(\nu_a\) its image on leg \(a\). By product frame resolution, \(\nu_a\) is precisely the one-leg Husimi measure of \(\rho_a\); for \(I/N\) it is \(m_N\). Positive anti-Wick quantization has norm at most the test sup norm. Because \(\|\ell\|=\sqrt3\) and \(4\|d\|_\infty<1/100\), the test satisfies \(|\Delta_y\Delta_z f|^2\le16\|f\|_\infty^2<3/10^4<1\). Contractivity of the positive measurement on Hermitian differences and (2) imply
\[
  \mathbb E_{x\sim\nu_a,y,z}|\Delta_y\Delta_z f(x)|^2
                           \ge\gamma^2-m_a.                         \tag{3}
\]
The exact Weyl covariance of coherent rank-one projectors (also used on the four-leg signed frame in TRACE-1260) shows that the averaged pushforwards of \(\nu\) under \(Z\mapsto Z_y\), translating exactly \(a,b\) by \(y\in G\), and \(Z\mapsto Z_z\), translating exactly \(a,d\) by \(z\in H\), are the Husimi measures of the two twirls. The both-shifts version \(Z_{y,z}\) corresponds to their composition; it moves \(a\) by \(y+z\), \(b\) by \(y\), \(d\) by \(z\), and the last leg does not move. Its trace-norm difference from \(\rho\) is at most \(d_{ab,G}+d_{ad,H}\) by contractivity. No pointwise trace bound for each translation is being substituted for a twirl bound.

Put \(F_j(Z)=e(v_j\cdot\sum_{i=1}^4s_i g(x_i))\), \(e(u)=\exp(2\pi i u)\). By the actual fixed-winding character theorem used in TRACE-1318 (its equation (7)), \(\|R_j-\operatorname{AW}_N(F_j)\|\le\kappa_N=o(1)\) simultaneously for these fixed \(j\). Choose \(\zeta_j\) on the unit circle realizing the phase of \(\int F_j\,d\nu\) (any phase if this is zero). Then \(E_j=\int|F_j-\zeta_j|^2d\nu\le2\delta_j+2\kappa_N\).

The exact corner quotient is
\[
 F_j(Z_{y,z})F_j(Z)\overline{F_j(Z_y)F_j(Z_z)}
         =e\big(s_a v_j\cdot\Delta_y\Delta_z d(x_a)\big).           \tag{4}
\]
All other endpoints cancel. The linear part of \(g\) has zero mixed difference on the torus. Distances of products of unit scalars are bounded by the sum of factor distances. Squaring, using Cauchy--Schwarz with four factors, and averaging over independent \(Z\sim\nu,y\in G,z\in H\), gives
\[
 \mathbb E|e(v_j\cdot\Delta_y\Delta_z d(x_a))-1|^2
   \le4\big(4E_j+8[d_{ab,G}+d_{ad,H}]\big)
   \le32(\delta_j+\kappa_N)+32(d_{ab,G}+d_{ad,H}).                 \tag{5}
\]
Here the test \(|F_j-\zeta_j|^2\) has sup norm at most four, and the three nontrivial translated expectations differ by at most four times the corresponding single/single/combined trace norm. This is the precise origin of the constants in (5).

For \(h=\Delta_y\Delta_z d(x_a)\), the native small lift gives \(|v_j\cdot h|\le 7\cdot4\|d\|_\infty<1/2\). Since \(|e(u)-1|\ge4|u|\) for \(|u|\le1/2\), and \(|\ell\cdot h|^2\le3|h|^2\le3(|v_1\cdot h|^2+|v_2\cdot h|^2)\),
\[
 \sum_j|e(v_j\cdot h)-1|^2\ge(16/3)|\Delta_y\Delta_z f(x_a)|^2.    \tag{6}
\]
Write \(D=d_{ab,G}+d_{ad,H}\). Combining (3), (5), (6) and dividing by 64 gives the stronger intermediate inequality
\[
 \frac{\delta_1+\delta_2}{2}+\kappa_N+D\ge\frac{\gamma^2-m_a}{12}.
\]
Nonnegativity of the deficits therefore gives \(\delta_1+\delta_2+m_a+D\ge\gamma^2/12-\kappa_N\).
Taking \(\kappa_N\le\gamma^2/24\) proves (1).

## 4. All stabilizer polarizations, whole sectors and genuine nonpair near-modes

In particular let \(G\) be any order-\(N\) maximal isotropic Weyl displacement subgroup on the odd torus, including noncyclic ones at composite levels. In the symmetric-residue Weyl convention its restricted projective representation can be taken linear (the cocycle is the symplectic product times the inverse of two, zero on \(G\)). Its character is \(N\) at the identity and zero at every other element, hence each of its \(N\) characters occurs once on \(H\). This gives an orthonormal polarization basis, with no bound on integral lifts. For two opposite pairs \((1,2)\) and \((1,4)\), the pair unitaries commute in this case, and the joint characters determine the two ratios of the four leg characters. Each joint eigenspace has dimension \(N^2\): for fixed ratios, choosing the first and third characters freely fixes the second and fourth uniquely. The combined twirl removes all cross terms between the \(N^2\) such sectors. Hence (1) excludes every joint-sector state and every incoherent mixture across those sectors from simultaneously having asymptotically flat first marginal and asymptotically perfect two holonomy tests. This is deliberately not a bound on arbitrary coherent superpositions of those sectors.

The normalized vectorization of the collision projector \(\sum_\chi|e_\chi e_\chi\rangle\langle e_\chi e_\chi|\) is fixed on each of the two opposite pairs independently. Its first leg is exactly \(I/N\). Its normalized Haar-subtracted template differs in vector norm by \(O(N^{-1/2})\) uniformly in the chosen polarization, because the correction has squared Hilbert--Schmidt norm \(2N/(N+1)\) before normalizing the raw norm \(\sqrt N\). Trace distance between the associated pure states is \(O(N^{-1/2})\). Thus (1) gives a positive phase-minimized native anchor gap on **every** finite stabilizer polarization, not just individual directions with \(|w|\le N^\beta\). The earlier primitive-polarization Fourier/GHZ statement still supplies the explicit classical expectation for its sublinear integer lifts. No restriction on arbitrary non-Weyl bases or claim about the full rank of the unmonitored propagator is implicit.

Finally apply (1) to the genuine complementary near-mode of TRACE-1812, not to an abstract tensor ensemble. Its separate hard-mask version gives normalized \(Z_N\in\operatorname{ran}P\cap\Pi^\perp\), \(\|(D-I)Z_N\|\to0\), checks of both fixed native holonomies tending to zero, and each one-leg marginal asymptotically flat in trace norm. Therefore on \(\rho_N=|Z_N\rangle\langle Z_N|\) the two pair dephasing defects at an overlapping vertex have sum bounded away from zero, **for every choice of nontrivial subgroups**. This explicitly refutes a proposed qualitative bridge from actual near collective time invariance/flat marginals to the simultaneous relative pair dephasing that (1) rules out. The same applies to the distinct near-charge projection there, but it is not also asserted to be exactly in the hard mask. TRACE-1812 gives no power or inverse-logarithmic convergence rate: this deduction does not disprove a true quantitative top-mode gap at those scales. Conversely (1) by itself does not prove that faster quasimodes exist or fail to exist, does not force any particular algebraic eigenvalue or spectral cancellation, and does not settle the unmonitored BGS observable.

**Source/scope audit.** TRACE-1260 already established the three nonzero physical Fourier coefficients and a different common-translation/total-zero macro escape. TRACE-1318 supplies the actual individual fixed-winding operator-norm approximants and positive product frame. TRACE-1812 supplies the genuine complementary qualitative example. The claims here are the arbitrary-subgroup four-corner pair inequality, its partial-matching conclusion, and their application to all stabilizer sectors and that real example. No new external theorem or computer search is a load-bearing input; the one-leg Weyl trace and finite character orthogonality are elementary.
