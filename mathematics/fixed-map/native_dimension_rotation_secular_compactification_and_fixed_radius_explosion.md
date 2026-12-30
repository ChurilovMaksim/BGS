# The dimension-rotation spectral dynamical system and its forbidden fixed-radius secular continuation

**Literal scope.** Use the original zero-character matrices $U_N=e^{iN\tau A_N}M_N$ in every odd dimension, with $\tau=10^{-80}$, and write $p_m(N)=\operatorname{Tr}U_N^m$, $D_N(z)=\det(I-zU_N)$, $e(x)=e^{2\pi ix}$, $\lambda=3+2\sqrt2$. All traces are unnormalized. We distinguish the running dimension from physical clock $m$ and the auxiliary level-one transfer from $U_1$. The only random variable used in the radial moment conclusions is one uniform origin $X$ on the circle. An empirical law across dimensions is a separate, deterministic sampling statement.

**Theorem A (complete dimension process on a genuine analytic disk).** There is $1<a<\sqrt\lambda$ such that, in every progression $N=d+Dk$ of odd dimensions ($D>0$ even, $d>0$ odd), the whole family of analytic germs $\log D_N$ on $|z|<1/a$, with logarithm normalized by value zero at $z=0$, is asymptotic on compact sets to an explicitly specified continuous factor of one compact abelian group rotation. Its limiting empirical law, jointly for any finite list of integer dimension shifts and any finite list of compact analytic tests on these germs, is the Haar pushforward on that group, uniformly over starting indices in every growing block of the progression. In particular its stationary dimension-shift process has pure point spectrum and zero measure-theoretic entropy. It is not a family of fresh independent spectral draws. For every $r<1/a$ and $\varepsilon>0$ there is a relatively dense set of nonnegative integer dimension-index shifts $h$ such that
\[
 \limsup_{k\to\infty}\sup_{|z|\le r}|\log D_{d+D(k+h)}(z)-\log D_{d+Dk}(z)|<\varepsilon. \tag{1}
\]
All the same conclusions hold for the determinants themselves on that disk. The group is allowed arbitrary rational relations; no conjecture on action independence is used.

**Theorem B (actual positive and negative secular moments explode at a fixed interior radius).** There is a complex number $L$ with $R=|L|>1+38\tau$, specified by the verified zero-Planck level-one transfer, such that for every $D$ divisible by eight and every $0<\beta<1$ there is one dimension-only set $\mathcal E_{D,\beta}\subset\{N\equiv1\pmod D\}$ with
\[
 \#(\mathcal E_{D,\beta}\cap[\sqrt B,B])\ge B\exp[-C(\log B)^\beta]                  \tag{2}
\]
for every sufficiently large $B$. On this set put $H_N=2\lfloor\beta\log\log N/(2\log\lambda)\rfloor$. For every fixed $r\in(1/R,1)$, $q>0$ and all sufficiently large $N\in\mathcal E_{D,\beta}$,
\[
 \begin{split}
 \int_0^1 |\log |D_N(re(X))||\,dX &\ge \frac{(rR)^{H_N}}{4H_N},\\
 \min\left(\int_0^1 |D_N(re(X))|^q\,dX,
            \int_0^1 |D_N(re(X))|^{-q}\,dX\right)
       &\ge \exp\left(\frac{q(rR)^{H_N}}{8H_N}\right)-1.                    \tag{3}
 \end{split}
\]
Thus in particular both radial moments diverge at each fixed $r>1/R$ (the same set works for all $r,q$; onsets may depend on them). Their logarithms are bounded below by a positive constant times $(\log N)^{\beta\log(rR)/\log\lambda}/\log\log N$. One explicit shared radius is the rational $r=1-19\tau$, because $(1-19\tau)(1+38\tau)>1$. Although astonishingly close to one, this radius is independent of $N$. Conversely, for Haar $U(N)$ the two expectations in (3), now also averaged over Haar, are bounded uniformly in $N$ for every fixed $0<r<1,q>0$. No moving radial limit or change in the kick is involved.

There is a complementary analytic obstruction. On $\mathcal E_{D,\beta}$, $D_N$ converges locally uniformly on $|z|<1/a$ to a germ $F_*(z)$ which has a holomorphic continuation across the entire closed unit disk, with exactly one simple zero there, at $z=L^{-1}$. Each actual $D_N$ is zero-free in the open unit disk. Therefore neither the positive nor the reciprocal secular family is normal in the topology of locally uniform finite holomorphic functions on **any** disk $|z|<r'$ with $1/R<r'\le1$. The zero-free obstruction is to an attempted analytic transfer of the entire dimension germ, not merely to a second moment. In particular the compactification in A cannot be continuously enlarged to such a disk while keeping the physical determinants. There is also a dual representation-theoretic consequence on the **same dimensions**. Write $h_m(N)=\operatorname{Tr}(\operatorname{Sym}^m U_N)$ and $e_m(N)=\operatorname{Tr}(\bigwedge^m U_N)$, the actual unnormalized bosonic and fermionic characters. For every integer sequence $m_N\to\infty$ with $m_N\le H_N$,
\[
 L^{-m_N} h_{m_N}(N)\longrightarrow c_*\ne0,\qquad e_{m_N}(N)\longrightarrow0.       \tag{3a}
\]
The constant $c_*$ is the explicit nonzero analytic factor $E_*^{-1}(L^{-1})$ in (9) below, with $E_*(z)=F_*(z)/(1-Lz)$. The corresponding Haar characters each have squared Haar mean exactly one (since $m_N<N$ and the two representations are irreducible), a simultaneous fermionic collapse versus bosonic amplification in actual unmarked sectors. The ordinary one-particle BGS target concerns neither of these growing-degree characters. These assertions are not a microscopic weak Sine₂ disproof, and convergence in distribution at a single fixed interior radius without moment control is not ruled out by (3). No priority claim.

## 1. Exact input and a dimension rotation on a countable torus

For each rooted $x\in\operatorname{Fix}F^m$ of the actual classical map write $A_{m,x}\in\mathbb R/\mathbb Z$ for its genuine level-one critical action **including winding half-sign**, and $a_{m,x}=|\det(I-DF_x^m)|^{-1/2}>0$. These are independent of $N$. The half-sign is retained because $N$ is odd; there is no even-sector identification. Use the actual calibrated Maslov scalar $\zeta_N=e((3N-1)/8)$. The exact odd contour identity of TRACE-625 W3–W6 and the uniform trace-norm Gaussian limit in TRACE-113, GC (7.1),(9), give for all sufficiently large odd $N$,
\[
 |p_m(N)-\zeta_N^m\sum_{F^m x=x} a_{m,x} e(NA_{m,x})|
   \le C m C_1^m N^{-1/2}.                                               \tag{4}
\]
In fact replace the exact $K_s$ edge by $K_0$, where $s=N^{-1/2}$ in the convention of TRACE-827: each edge trace-norm cost $C N^{-1/2}$, telescoping costs $C m C_2^m N^{-1/2}$ before the scalar $\lambda^{-m/2}$. The full Gaussian cyclic trace at $s=0$ including the contracting determinant equals $a_{m,x}$ after this scalar. There are fewer than $\lambda^m$ roots. This argument uses (4) only for fixed or double-logarithmic clocks, not Heisenberg accuracy. Also TRACE-113 (1) gives independently
\[
 |p_m(N)|\le C_0 a^m\qquad (N\ge N_0,\ m\ge1),\qquad 1<a<\sqrt\lambda.     \tag{5}
\]

Index the countable torus by coordinate $0$ and all rooted $(m,x)$. Put
\[
 v_0=e(3D/8),\qquad v_{m,x}=e(DA_{m,x}),\qquad
 G=\overline{\{v^k:k\in\mathbb Z\}}.
\]
This is a compact metrizable abelian group with its own Haar probability (closure in the product topology). Every positive tail $\{v^k:k\ge k_0\}$ is dense in $G$: repeated visits near the identity follow by pigeonholing on each finite coordinate projection, and a negative power is the limit of nonnegative powers by translation. Alternatively, in each finite coordinate projection the subgroup closure of nonnegative powers is a group by compactness, and cylinder neighborhoods suffice. Define
\[
 Q_m(g)=\zeta_d^m g_0^m\sum_{F^m x=x}a_{m,x} e(dA_{m,x})g_{m,x},\qquad
 \mathscr L(g,z)=-\sum_{m\ge1}\frac{Q_m(g)}m z^m .                           \tag{6}
\]
For every $g\in G$ choose $k_j\to\infty$ with $v^{k_j}\to g$. At fixed $m$, (4) identifies the limit of $p_m(d+Dk_j)$ as $Q_m(g)$. Thus (5) transfers **uniformly** to $|Q_m(g)|\le C_0 a^m$. On every closed disk $r<1/a$ the series (6) converges uniformly in both $g,z$. It defines a continuous map from $G$ into the Frechet space of analytic functions on the open disk, with compact-open topology. For the actual polynomial the logarithm is normalized and exactly $\log D_N(z)=-\sum_{m\ge1}p_m(N)z^m/m$ on $|z|<1$. Truncate both series at a fixed $H$, use (4) for its finite head, and let $H\to\infty$ under (5). This proves
\[
 \sup_{|z|\le r}|\log D_{d+Dk}(z)-\mathscr L(v^k,z)|\longrightarrow0.         \tag{7}
\]
The proof handles determinant phases themselves, not only their modulus. Exponentiation is continuous and uniformly bounded on these compact disks.

For an integral finite-support character $\chi$ of the ambient product torus restricted to $G$, $\chi(v)=1$ iff $\chi$ is trivial on $G$. On a block of $T$ indices starting at $k$, the nontrivial character average has magnitude at most $2/(T|1-\chi(v)|)$ by the geometric series, uniformly in the start. The span of these characters is uniformly dense in $C(G)$ by the complex Stone–Weierstrass theorem (characters separate points and are closed under conjugation). Hence every continuous test on $G$ has its Haar average as the uniform block limit. Applying this to any bounded continuous test of the finite vector $(\mathscr L(gv^{\ell_j},\cdot))_j$, then using (7), proves the claimed joint law; the compact image and vanishing approximation errors justify continuity uniformly near it. An analogous argument for starting blocks meeting finitely many small inadmissible dimensions simply discards those finitely many indices.

The full stationary process is the image of the Haar rotation $g\mapsto gv$, under the two-sided sequence of these analytic fields. Characters span $L^2(G)$ as well and each is an eigenfunction of the rotation. The closed invariant $L^2$ subspace of the factor is pure point (the orthogonal projection commutes with the unitary shift and projects the character basis to eigenfunctions). For entropy, a finite cylinder partition formed by finitely many interval cuts in each of $b$ specified circle coordinates has at most $O(T^b)$ nonempty atoms in the join of its first $T$ translates: each coordinate has at most its number of original endpoints times $T$ cuts. Its joined Shannon entropy is therefore $O(b\log T)$ even if some atoms have zero Haar mass. Such finite cylinder partitions generate the Borel sigma algebra of $G$. For an arbitrary finite measurable partition $\mathcal P$ and any $\delta>0$, approximate the atom indicators in measure by a finite cylinder partition $\mathcal Q$ and a label function; the conditional entropy $H(\mathcal P|\mathcal Q)$ is then below $\delta$ (a label error of probability $\eta$ costs at most binary entropy of $\eta$ plus $\eta\log|\mathcal P|$). The entropy chain rule and invariance bound the first-$T$ join entropy of $\mathcal P$ by the corresponding entropy of $\mathcal Q$ plus $T\delta$. Dividing by $T$ and sending $\delta$ to zero proves zero measure entropy for every finite partition, hence also for the factor by pulling its partitions back to $G$. Here entropy refers to the stationary dimension-index empirical Haar law, not to the underlying classical Anosov map. For (1), continuity and compactness give an open identity neighborhood $V\subset G$ such that $\sup_{g,|z|\le r}|\mathscr L(gw,z)-\mathscr L(g,z)|<\varepsilon/2$ for all $w\in V$. Positive shifts $h$ with $v^h\in V$ are relatively dense: the translates $Vv^{-j}$ for $j\ge0$ cover $G$, so a finite subcover bounds the gap. This proves (1) using (7) for each fixed $h$.

The preceding group argument is general compact-rotation harmonic analysis, not a novelty claim about almost periodic functions or entropy. Its substantive physical input is that the true dimension germ is uniformly captured by it on a fixed disk. It even gives a nonconstant factor: the unmarked one-step intensity theorem (`native_unprobed_one_step_arcsine_and_41_tower_oscillation.md`) has nonzero cosine coefficient with irrational dimension-step angle for every even $D$, since $\tau/\pi$ is irrational. Thus this scalar component cannot be independent fresh draws across every lag (its centered normalized correlation recurs near one along relatively dense lags). The moment result below does not depend on that assertion.

## 2. Level-one genuine dimension returns and the inside-unit-disk analytic singularity

The known actual auxiliary level-one amplifier TRACE-827 (6),(7) states, at zero Planck parameter,
\[
 S_0(m)=\sum_{F^m x=x}a_{m,x}e(A_{m,x})=\mathcal L_0^m+O(\kappa^m),
 \qquad \kappa=.54<1,\quad |\mathcal L_0|>1+38\tau.                          \tag{8}
\]
It uses the original classical kick with the true full Gaussian factor and the calibrated action, not the physical finite matrix $U_1$. Set $L=\zeta_1\mathcal L_0$. With $d=1$, the identity of the compact group in (6) gives $Q_m(1_G)=L^m+\epsilon_m$, $|\epsilon_m|\le C\kappa^m$. Necessarily $R\le a$ by (5) and the large-$m$ limit of (8). Accordingly, on $|z|<1/a$,
\[
 F_*(z)=\exp\mathscr L(1_G,z)=(1-Lz)\exp\left(-\sum_{m\ge1}\epsilon_m z^m/m\right).  \tag{9}
\]
The second factor is holomorphic zero-free for $|z|<1/\kappa>1$ and the first has exactly the claimed simple interior zero. This uses the branch normalized at zero before analytic continuation. The analytic function (9) is not presumed to be a determinant of an actual unitary; in fact its zero proves it is not.

We record the quantitative dimension return without requiring an unproved action distribution. Let $r_H$ count one representative per geometric orbit **at each clock** $1\le m\le H$ (the rooted trace still keeps all multiplicities). Then $r_H\le (\lambda/(\lambda-1)+o(1))\lambda^H/H<1.4\lambda^H/H$: primitive orbits of length $m$ number at most $\lambda^m/m$, proper periods contribute $O(m\lambda^{m/2})$, and the reversed geometric sum gives the factor $\lambda/(\lambda-1)$. For any $T+1$ multiples of an $r_H$-vector, partition into $K=Q^{r_H}$ boxes of side $1/Q$. At least $(T+1)^2/K$ ordered same-box pairs exist by Cauchy. Removing the $T+1$ identical indices and using at most $T+1$ realizations of each positive difference yields at least $(T+1)/(2K)-1/2$ distinct positive differences $h\le T$ with sup modular return error $<1/Q$.

Define $\mathcal E_{D,\beta}$ by $N\equiv1\pmod D$, $H_N\ge2$, and the exact tests
\[
 \max_{m\le H_N,x\in\operatorname{Fix}F^m}\|(N-1)A_{m,x}\|_{\mathbb R/\mathbb Z}\le e^{-2H_N}.
\]
For ceiling $B$, use $H=2\lfloor\beta\log\log B/(2\log\lambda)\rfloor$, $Q=\lceil e^{2H}\rceil$, $T=\lfloor(B-1)/D\rfloor$ and the vector $D(A_{m,x})_{m\le H}$. Then $\log K<3\lambda^H\le3(\log B)^\beta$. Discard the $O(\sqrt B)$ differences giving $N=1+Dh<\sqrt B$. Since $\beta<1$ the remainder proves (2) with any fixed $C>3$ eventually. For each admitted $N$, $H_N\le H$ and the return test is satisfied. The varying list contains all roots at every clock and the dimension set does not depend on the observation radius or moment parameter. In particular $v^k\to1_G$ on the specified progression because each fixed coordinate eventually belongs to the test and $v_0=1$.

Using the actual bound $a_{m,x}\le C5^{-m/2}$, the uniform short-clock error in (4), and $D\equiv0\pmod8$, along this set
\[
 \max_{m\le H_N}|p_m(N)-Q_m(1_G)|
 \le C H_N C_1^{H_N} N^{-1/2}+C(\lambda/\sqrt5)^{H_N}e^{-2H_N}=o(1).        \tag{10}
\]
Every actual root stays in the sum; $H_N$ is of double-logarithmic order, not a growing fraction of $N$. In particular $|p_{H_N}(N)|\ge R^{H_N}/2$ for large $N$ by (8). By (7) the claimed small-disk convergence is exact. If $D_N$ had a further subsequence locally uniformly converging to a finite holomorphic function on a disk with radius $r'>1/R$, its limit would equal (9) on the connected overlap, by identity theorem. A smaller circle around $L^{-1}$ lies inside that disk and the unit disk; Rouché on the circle would force a zero of $D_N$ there eventually, impossible. The reciprocal family cannot have a finite holomorphic limit there either: it already converges on the small disk to $1/F_*$, which has a simple pole. This is a local-holomorphic nonnormality statement (not a claim about spherical normality of arbitrary meromorphic continuations).

**Actual dual Schur characters at growing degrees.** The trace logarithm has two elementary formal identities
\[
 D_N(z)=\sum_{j=0}^N(-1)^j e_j(N)z^j,\qquad D_N(z)^{-1}=\sum_{j\ge0} h_j(N)z^j .
\]
Expand the exterior and symmetric power in the actual orthonormal eigenbasis to verify these identities including multiplicities. Up to degree $H=H_N$, both formal series are obtained exactly by exponentiating the degree-$H$ truncated trace logarithm with the respective signs. Use the fixed circle $r_0=1/2$ for the truncated exponentials. Since (8) comes from an outer eigenvalue in $|z-\mu|<1/4$ at unit bare phase (TRACE-827 §1), in particular $R<5/4<2$. The reference truncated logarithms are uniformly bounded there by convergence of the absolute power series, and by (10) the actual ones differ in supremum norm by $O(\varepsilon_N)$, with $\varepsilon_N=C H C_1^H N^{-1/2}+C(\lambda/\sqrt5)^He^{-2H}$. Thus their exponentials of either sign differ by at most $C'\varepsilon_N$ uniformly on that circle; Cauchy's coefficient bound gives a common absolute error $C'2^H\varepsilon_N=o(1)$ in all degrees up to $H$. Here $H=O(\log\log N)$ and $2\lambda/\sqrt5<e^2$. No exponentiation of uncontrolled high trace tail is used.

The coefficients of $F_*$ tend exponentially to zero by (9) and Cauchy on any circle of radius $\rho_1\in(1,1/\kappa)$. For the reciprocal write $E_*=F_* /(1-Lz)$ as above. The difference
\[
 \frac{E_*^{-1}(z)}{1-Lz}-\frac{E_*^{-1}(L^{-1})}{1-Lz}
\]
is holomorphic on $|z|<1/\kappa$ because the numerator difference vanishes at the sole apparent pole. Its coefficients are $O(\rho_1^{-m})$, whereas the subtracted pole has coefficients $c_* L^m$. Combining this exact reference calculation with the common $o(1)$ coefficient error proves (3a), with no division by a possibly small fermionic character. Haar mean-square one follows either from Schur orthogonality for the single-row and single-column partitions, or directly from irreducible character orthogonality.

## 3. A general two-sided Hardy moment inequality from one Fourier coefficient

This ingredient applies to **any** finite unitary spectrum with characteristic determinant $D$. At a fixed $0<r<1$ let $u(X)=\log|D(re(X))|$. The circle mean of $u$ is zero because $D$ is zero-free in the disk and $D(0)=1$. The absolutely convergent trace logarithm yields
\[
 \widehat u(m)=-\frac{r^m p_m}{2m}\quad (m\ge1),\qquad
 \int|u|\ge\frac{r^m|p_m|}{2m},\qquad
 \int u_+=\int u_-=\tfrac12\int |u|.                                        \tag{11}
\]
All integrals in this section are normalized Haar circle. For $q>0$, Jensen and $e^{q u_+}\le1+e^{qu}$ give
\[
 \int |D(re(X))|^q\ge\exp(q\int u_+)-1,\qquad
 \int |D(re(X))|^{-q}\ge\exp(q\int u_-)-1.                                  \tag{12}
\]
Combining $m=H_N$ and (10) with (11)–(12) proves (3). The floor in $H_N$ changes $(rR)^{H_N}$ by at most a fixed factor relative to $(\log N)^{\beta\log(rR)/\log\lambda}$. Also $rR>1$ for the explicitly rational $r$ in the statement, since $19\tau-722\tau^2>0$. Both positive and negative tails are necessary in the sense of moments: (3) implies there are points of the radius-$r$ circle with $|D_N(z)|$ arbitrarily large, and other points with $|D_N(z)|$ arbitrarily small. For example their maximum and reciprocal maximum are bounded below by the $q$-th root of the common right hand side. No probability lower bound for these extreme values is inferred from Jensen.

For the Haar benchmark take a positive integer $k$ with $2k\ge q$. Ordinary character orthogonality for Haar $U(N)$ and the Cauchy and dual Cauchy identities for Schur polynomials give
\[
 \begin{split}
 \mathbb E_{\rm Haar}|\det(I-rU)|^{-2k}
   &=\sum_{\ell(\mu)\le N} r^{2|\mu|} s_\mu(1^k)^2\le(1-r^2)^{-k^2},\\
 \mathbb E_{\rm Haar}|\det(I-rU)|^{2k}
   &=\sum_{\ell(\mu)\le N,\ \mu_1\le k}r^{2|\mu|}s_{\mu'}(1^k)^2
     \le(1-r^2)^{-k^2}.
 \end{split}                                                               \tag{13}
\]
Indeed expand the reciprocal by $\prod_{i,j}(1-r\lambda_i)^{-1}$ and the direct product by the dual Cauchy identity; Schur orthogonality eliminates unequal diagrams, and summing over all diagrams gives the ordinary Cauchy identity at the two lists $(r,\ldots,r)$ of length $k$. The reciprocal expansion converges absolutely for fixed $N,k,r<1$: the Schur coefficients at $(1^N),(1^k)$ are nonnegative, and their sum with $r^{|\mu|}$ is $(1-r)^{-Nk}$. Thus the interchange with the finite probability integral is justified. Rotation by the common origin leaves Haar law invariant. Probability-space $L^{2k}$ monotonicity proves both fixed-$q$ bounds. These are classical Weyl/Schur identities and their standard use in determinant moments, not new Haar moment calculations. For an exact primary locator see D. Bump and A. Gamburd, *On the averages of characteristic polynomials from classical groups*, Communications in Mathematical Physics **265** (2006), 227–274, DOI [10.1007/s00220-006-1503-1](https://doi.org/10.1007/s00220-006-1503-1), [author version arXiv:math-ph/0502043v1](https://arxiv.org/pdf/math-ph/0502043v1): §2.1 Proposition 1, (8)–(9), printed/PDF p. 4, and §2.2 Proposition 2, (17), p. 6. The reciprocal Cauchy/orthogonality calculation is also used in the project's `native_reciprocal_schur_radial_terminal_collar.md`, §1. The proof here transfers the standard inputs to the two inequalities above by explicitly summing the constrained partitions; no claim of novelty on Haar moment calculations is made.

## 4. Why this is not microscopic BGS closure

The dimension process in A describes fixed clocks and small analytic disks, and B is an obstruction at fixed radii strictly inside the unit disk, not at radii $e^{-a/N}$ or clocks $m\asymp N$. In particular, if the team's independently checked exact low-clock spectral surgery and sharp-energy indistinguishability theorem (source `exact_low_trace_surgery_and_sharp_discriminant_energy_indistinguishability.md`, SHA-256 `f3a0c9217f39edf28412ec1c8552c5e507e8238906eb7e1c75b1f778ecec71e8`) is registered with its stated scope, its deterministic Sine₂ comparison having exact native powers through $H_N$, and its non-Sine dimer comparison with the same exact powers, **both** obey (3), since (11)–(12) depend on that prefix only. Hence even this forced secular explosion is compatible with a weak microscopic Sine₂ law and sharp minimum per-particle discriminant density; a microscopic information-bearing mechanism must go beyond it. This companion conclusion is conditional only on the separately reviewed surgery theorem, not used to derive A or B.

**Verification boundaries.** The proof uses the prior exact short-clock trace inputs TRACE-113, TRACE-625 W3–W6, TRACE-827, plus elementary compact-group rotation/geometric-series arguments, Cauchy and Jensen, and the classical Schur identities. Numerical replay checks rational group rotation interfaces and the finite Laurent/Schur and analytic-coefficient inequalities on bounded examples, not the true irrational action distribution or the very-large-dimension asymptotic onset. Lean formalizes constituent finite arithmetic and moment inequalities, not compact group ergodicity, analytic continuation, or the full native BGS target.
