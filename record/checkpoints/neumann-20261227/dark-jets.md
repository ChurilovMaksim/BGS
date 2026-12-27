# Positive dark jets of one physical opening: all-order microscopic crowding, and a finite super-Heisenberg obstruction

**Independent research draft, not a merged result.** For the native applications take exactly the zero-character map \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^n\). An opening is a diagnostic of this unchanged unitary, not a replacement of its closed spectrum by a random or noisy one. Fixed rank two is the most natural aperture for testing a *second* moment. The proof below gives actual finite lower bounds, proved implications for the whole tower, and a CUE calibration. It does **not** prove the required infinite-tower native upper bound, the circular DLR residual, weak Sine for the literal map, the signed canonical limit, or the full BGS conjecture. The CUE calculation is a direct derivation; no external novelty claim.

## 1. Near-invariance of higher dark jets

Fix any unitary \(U\) of dimension \(N\) and a single orthogonal projection \(P\) of rank \(1\le r<N\). Set \(Q=I-P,\ A=QU|_{Q\mathcal H}:Q\mathcal H\to Q\mathcal H\) and \(S_P(m)=N^{-1}\operatorname{Tr}_{Q}(A^{*m}A^m)\). Use unfolded circle of circumference \(N\), uniform origin \(s\), and \(0<L<N\). Let \(E_s\) project to the closed eigenphases in \([s,s+L)\), \(n=n_{s,L}=\operatorname{rank}E_s\), and \(z_s=e^{2\pi i(s+L/2)/N}\). Then \(\|(U-z_s)E_s\|\le\delta=\pi L/N\). Choice of half-open endpoints only fixes null origin sets and handles multiplicities.

For each integer \(q\ge1\) set
\[
 K_s=\operatorname{ran}E_s\ \cap\ \bigcap_{j=0}^{q-1}\ker P(U-z_s)^j .
\]
Each of these \(q\) linear constraints costs at most \(r\) dimensions; \(\dim K_s\ge(n-rq)_+\). The \(j=0\) constraint places this subspace in \(Q\mathcal H\). For any \(w\in K_s\), induction gives \((A-z_s)^j w=(U-z_s)^j w\) for \(0\le j<q\), and at \(j=q\) the left side equals \(Q(U-z_s)^q w\). In particular both norms at order \(q\) are at most \(\delta^q\|w\|\).

For any contraction \(T\), any \(|z|=1\) and integers \(m\ge q\), there is an exact matrix Taylor formula with operator remainder
\[
 T^m=\sum_{\ell=0}^{q-1}{m\choose\ell}z^{m-\ell}(T-z)^\ell+
 \left(\sum_{j=0}^{m-q}{m-1-j\choose q-1}z^{m-q-j}T^j\right)(T-z)^q.
\]
The polynomial identity follows by successive synthetic division at \(z\) (or induction using Pascal's identity); the parenthesized norm is \(\le{m\choose q}\) by the hockey-stick identity and contractivity. For \(m<q\) use the ordinary binomial identity, with no remainder. Using identical jets on \(K_s\) gives
\[
 \|A^m w-U^m w\|\le \epsilon_{m,q}\|w\|,\qquad
 \epsilon_{m,q}=2 {m\choose q}\delta^q. \tag{1}
\]
Importantly this has no extra factor \(m\) from summing measurement losses, and no diagonalizability or normality is assumed of \(A\). When \(\alpha=(1-\epsilon_{m,q})_+\) and \(0\le b<\alpha\), put \(F_{m,b}=\mathbf1_{(b,1]}(|A^m|)\) on \(Q\), extended by zero to the full space. The elementary spectral inequality \(A^{*m}A^m\le b^2 I+(1-b^2)F_{m,b}\) gives \(\langle w,F_{m,b}w\rangle\ge(\alpha^2-b^2)/(1-b^2)\) for every unit \(w\in K_s\). Taking a basis of \(K_s\), completing it in \(E_s\), and integrating \(\mathbb E_s E_s=(L/N)I\) proves
\[
 \boxed{\mathbb E_s(n_{s,L}-rq)_+\le
     \frac{L(1-b^2)}{\alpha^2-b^2}\frac{\operatorname{rank}F_{m,b}}{N},
 \qquad
 \mathbb E_s(n_{s,L}-rq)_+\le\frac{L S_P(m)}{\alpha^2}\quad(\alpha>0).} \tag{2}
\]
For \(m_q=\lfloor qN/(4e\pi L)\rfloor\) we have \(\epsilon_{m_q,q}\le2\cdot4^{-q}\) from \({m\choose q}\le(em/q)^q\) if \(m\ge q\) and zero otherwise. Taking \(b=1/4,\ \alpha\ge1/2\) gives respectively \(5L\operatorname{rank}F_{m_q,1/4}/N\) and \(4 L S_P(m_q)\). In particular a *single* rank-\(r\) opening detects arbitrary occupancy thresholds \(rq\), unlike charging \(r q\) genuinely separate physical channels in each test. The q=1 first-order precursor is TRACE-1612, §1; we do not claim priority for aperture measurements or rank arguments.

## 2. Positive pair tightness, UI, and all factorial orders

It suffices to use a single window \(L=1\); write \(x=n_{s,1}\), \(m_q=\lfloor qN/(4e\pi)\rfloor,\ R_q=\operatorname{rank}\mathbf1_{(1/4,1]}(|A^{m_q}|)\). All \(N\)-limits below are along the stated tower, with fixed \(r\). For every nonnegative integer \(x\),
\[
 x^2=x+2\sum_{j\ge1}(x-j)_+
 \ \le\ (2r-1)x+2r\sum_{q\ge1}(x-rq)_+.
\]
For \(K\ge1\), apply this to \((x-rK)_+\) and use \(x\le2(x-rK)_+\) on \(x\ge2rK\). Thus
\[
 x^2\mathbf1_{x\ge2rK}\le8r\sum_{q\ge K}(x-rq)_+. \tag{3}
\]
Any honest upper bound \(B_N\ge\sup_s n_{s,1}\) permits stopping the sum at \(q_N=\lfloor B_N/r\rfloor\). For the actual native map one may take \(B_N=C N/\log N\) for some fixed \(C\), for large \(N\): the positive Fejér kernel of degree \(H=\lfloor c\log N\rfloor\) is \(\ge c' H\) on the microscopic interval around its center; its integral against the normalized spectral measure is \(\le 1+2\sum_{h\le H}|N^{-1}\operatorname{Tr}U^h|\le 1+O(HN^{-\gamma})\) by TRACE-651. This upper cutoff is not itself microscopic tightness.

Consequently, if \(k_N=o(\log N)\) is a nonnegative integer, a bounded budget \(\limsup_N N^{-1}\sum_{q=1}^{q_N}(R_q-k_N)_+<\infty\) implies \(\limsup_N\mathbb E_s x^2<\infty\). The rank omission costs at most \(q_N k_N/N=o(1)\). The sharper condition
\[
 \boxed{\lim_{K\to\infty}\limsup_N \frac1N\sum_{q=K}^{q_N}
                 (R_q-k_N)_+=0} \tag{4}
\]
implies uniform integrability of \(x^2\) by (2),(3). No estimate past \(O(N^2/\log N)\), bound on isolated ultralong-lived outliers, eigenangle extraction, or positive gap floor is required. The few omitted singular directions can depend on \(q,N\). Their omission works because of the finite native count cutoff, not because localized trapped directions are harmless for arbitrary spectra.

A simpler strictly sufficient argument uses the full positive survival: if \(\sup_N N^{-1}\sum_{m\ge0}S_P(m)<\infty\), the pair budget is bounded; if
\[
 \lim_{T\to\infty}\limsup_N \frac{1}{N}\sum_{m\ge TN}S_P(m)=0, \tag{5}
\]
the pair budget has vanishing tails. Indeed for \(\gamma_0=(4e\pi)^{-1}\), \(\lfloor q\gamma_0 N\rfloor-\lfloor(q-1)\gamma_0 N\rfloor\ge \gamma_0 N/2\) for \(N\) large; sum over disjoint preceding blocks, use monotonicity of \(S_P\), and \(R_q/N\le16S_P(m_q)\). Unlike (4), this convenient hypothesis is sensitive to extremely narrow resonances.

The squared count moment conclusions extend to each fixed \(L\) by covering with \(\lceil L\rceil\) consecutive unit windows and \((\sum_i x_i)^2\le\lceil L\rceil\sum_i x_i^2\); finite sums of UI families are UI (no independence needed). A bounded second unit count moment implies \(O_R(N)\) ordered original eigenphase pairs within every fixed unfolded distance \(R\): count in sliding windows of length \(2R+2\), for which each such pair is contained for at least \(R+2\) origins. This controls the positive microscopic pin, not the value of the signed canonical test.

Under the **additional unproved native assumption (C)**, the bounded circular \(\beta=2\) Gibbs residual defined in TRACE-1584, bounded \(\mathbb E_s x^2\) yields true weak Sine-2 by that claim's bounded-square selection. One can see explicitly that first moments are UI and remain one, and that every mixing density \(M\) has \(\mathbb E M^2<\infty\) by conditional Jensen/Fatou, which supplies the little-o weak tail needed by the circular selection theorem. This boundedness alone is not a UI assertion on \(x^2\). Under (4) or (5), the squared-count UI transfers compact two-point factorial measures under weak convergence: continuous pair tests are dominated by a bounded multiple of the relevant local squared count, and the limit is simple and has zero endpoint probability. The complete canonical two-point band also follows, not just compact point statistics: the periodized Fourier kernel for \(w(t)=16(1-4|t-3/2|)_+^2\) has the uniform bound \(C/(1+\mathrm{dist}(x,N\mathbb Z)^2)\) by two discrete differences. The mass of any unit difference annulus divided by \(N\) is uniformly bounded by finitely many unit-window cross moments, via random-origin anchoring and Cauchy--Schwarz (e.g. cover differences \([j,j+1]\) by testing one point in \([s,s+1)\), the other in \([s+j,s+j+2)\), and integrate \(s\)). Thus distant tails are summable uniformly. The Sine-2 structure factor in this band is one, giving \(\lim V_N=\int w=8/3\), consistent with TRACE-1004/1569. No signed limit is claimed without the extra assumptions.

In fact for every fixed \(p\ge2\) the moment hierarchy is available. If \(x\ge8rK\), restrict \(q\) to \(\lceil x/(4r)\rceil\le q\le\lfloor x/(2r)\rfloor\), containing at least \(x/(8r)\) integers. Every term has \(q\ge K,\ x-rq\ge x/2\). Hence for a constant \(C_{p,r}\)
\[
 x^p\mathbf1_{x\ge8rK}\le C_{p,r}\sum_{q\ge K}(1+q)^{p-2}(x-rq)_+ .
\]
By (2), a vanishing iterated tail for \(\sum q^{p-2}R_q/N\) is sufficient for UI at order \(p\). If discarding \(k_N\) singular slots at each clock, charge \(O(k_N B_N^{p-1}/N)\); the pair-order \(o(\log N)\) allowance cannot blindly be reused when \(p>2\). Under weak Sine-2 this gives compact ordinary and factorial \(p\)-point tests (sampled with a uniform origin, no replacement of the physical spectrum). For rapidly decreasing difference kernels, insert an anchor of unit integral in the first position and sum over unit boxes: Hölder gives uniform bounded products at any translated boxes from the same unit-count \(p\)th moment. The tails of a Schwartz test are summable in \(p-1\) variables. The cutoffs are fixed before the tower limit.

## 3. Actual all-aperture lower bounds at super-Heisenberg times

Use TRACE-807, §§1–2, exact original map, not a finite simulation. At \(N=41^{31}\) or \(41^{32}\), \(T=5N/41\). A system of at most \(T\) disjoint good cages of angular halfwidth \(2\pi\varepsilon/T\) contains more than \(N(1-D)\) eigenvalues, where
\[
 (n,\varepsilon,D)=(31,1/1600,(3/10^5)249(5/41))
        \quad\text{or}\quad (32,1/200,122/1000).
\]
Apply (1) on each cage, with \(\delta=2\pi\varepsilon/T\); their dark subspaces are orthogonal *at the starting time*. Summing over orthonormal starting bases costs at most \(rqT\) dimensions, and does not assume the images stay orthogonal. For integer \(t>0\), \(m=tN\), set \(u_q=2[2(22/7)\varepsilon(41/5)t]^q/q!\). If \(u_q<1,\ 1-D-rq(5/41)>0\), then
\[
 S_P(tN)>(1-D-rq(5/41))(1-u_q)^2 . \tag{6}
\]
This follows from \(\pi<22/7,\ {m\choose q}\le m^q/q!\). It is simultaneous for **every** fixed projection of the indicated rank. For singular counts above any \(b<1-u_q\), the same proof gives the lower fraction \((1-D-rq\,5/41)((1-u_q)^2-b^2)/(1-b^2)\).

| exponent | aperture \(r\) | \(t\), time \(tN\) | \(q\) | lower bound for \(S_P(tN)\), strictly |
|---:|---:|---:|---:|---:|
|31|1|50|5|0.26134|
|31|1|80|7|0.07133|
|31|2|30|3|0.13068|
|32|1|5|5|0.23741|
|32|1|7|5|0.12460|

For example the rank-two row forces a positive fraction of the actual singular values of \(A^{30N}\) above \(1/2\), not merely poles in a shallow annulus. These bounds complement the four-clock traces/shallow resonance information of TRACE-1078, §§2–4. A single finite deck, even with universal quantification over apertures, is not an asymptotic counterexample to (4), (5), or BGS.

## 4. Exact Haar benchmark, and why rank one is a poor integrated-survival test

Here only \(U\) is drawn once from Haar \(U(N)\), while \(P\) is fixed independently of \(U\) and the very same truncation is powered at every clock. By invariance \(A\) is its upper \(d\times d\) block, \(d=N-r\). Write \((x)_j=x(x+1)\cdots(x+j-1)\). For \(m\ge1\),
\[
 \boxed{\mathbb E_{\rm CUE}\|A^m\|_{\rm HS}^2=
 \frac1m\sum_{k=0}^{\min(m-1,d-1)}(d+m-1-2k)\frac{(d-k)_r}{(d+m-k)_r}.} \tag{7}
\]
This is a norm, not the sum of powered resonance moduli of this nonnormal matrix.

**Derivation.** Let \(p_m(X)=\operatorname{Tr}X^m\). For \(d\times d\) variables \(B,D\), the Frobenius power-sum identity expresses \(p_m=\sum_{k=0}^{m-1}(-1)^k s_{(m-k,1^k)}\), with diagrams exceeding dimension omitted. Matrix-element orthogonality for Haar \(U(N)\), for instance Fyodorov–Khoruzhenko eqs. (19),(52) linked below, gives
\[
 \mathbb E[p_m(AB)\overline{p_m(AD)}]
   =\sum_{\lambda\ {\rm hooks}}\frac{s_\lambda(BD^*)}{s_\lambda(I_N)}.
\]
Equivalently pad \(B,D\) by zeros to dimension \(N\); \(\operatorname{Tr}(U\widetilde B)^m=\operatorname{Tr}(AB)^m\). The sign squares to one. Write \(\pi_\lambda\) for the polynomial representation on dimension \(d\) with its unitary Schur inner product. Differentiate \(\sum_{ij}\partial_{B_{ij}}\partial_{\overline{D_{ij}}}\) at \(B=D=I_d\). The left side is \(m^2\mathbb E\sum_{ij}|\operatorname{Tr}(A^m E_{ij})|^2=m^2\mathbb E\|A^m\|_{\rm HS}^2\) by cyclicity. On the right each term gives
\[
 \frac{\operatorname{Tr}\big(\sum_{ij}d\pi(E_{ij})d\pi(E_{ji})\big)}
 {s_\lambda(I_N)}
 =c_2(\lambda;d)\frac{s_\lambda(I_d)}{s_\lambda(I_N)}.
\]
The quadratic Casimir commutes with every matrix unit by their commutator identity. On a highest-weight vector its eigenvalue is \(\sum_i\lambda_i^2+\sum_{i<j}(\lambda_i-\lambda_j)\), from \([E_{ij},E_{ji}]=E_{ii}-E_{jj}\). For this hook that is \(m(d+m-1-2k)\). The hook-content dimension ratio is \(\prod_{c=-k}^{m-k-1}(d+c)/(N+c)=(d-k)_m/(N-k)_m=(d-k)_r/(d+m-k)_r\). Divide by \(m^2\), proving (7).

The summands are nonnegative. By bounding their numerator prefactor by \(1+N/m\) after division by \(m\), their denominator by \(m^r\) from below and extending the sum, then using \(\sum_{j=1}^d(j)_r=(d)_{r+1}/(r+1)\le N^{r+1}/(r+1)\), obtain
\[
 \mathbb E_{\rm CUE} S_P(m)\le \frac{1+N/m}{r+1}(N/m)^r. \tag{8}
\]
For \(N\ge2r,\ m\ge2N\) a matching-order lower bound \(c_r(N/m)^r\) follows by restricting \(0\le k\le\lfloor(d-1)/2\rfloor\): there are \(\ge N/4\) terms, their prefactor is at least one, each of the \(r\) numerator factors is at least \(N/4\) and each denominator factor is at most \(m+N\le3m/2\). One may take \(c_r=1/(4\cdot6^r)\).

Thus (5) holds in **Haar mean** for fixed rank \(r\ge2\), with tail \(O_r(T^{1-r})\), while for \(r=1\) the ensemble mean of the full integrated survival diverges, even for each fixed \(N\ge2\). At order \(p\), rank \(r=p\) gives the weighted singular-rank budget in Haar expectation with tail \(O_p(1/K)\) by (8) and \(R_q/N\le16S_P(m_q)\). These statements do not deduce pathwise uniformity over adaptive P or anything about the deterministic unmodified tower.

In particular, for \(N=41^{31}\) and every fixed rank-two aperture, its native \(S_P(30N)>0.13068\), whereas the finite Haar expectation for the identical diagnostic is at most \(31/81000<0.000383\). Native exceeds this upper bound by a factor \(>341\); Markov gives Haar probability \(<0.00293\) of meeting the native threshold for a preselected aperture. The rank-one \(50N\) comparison is \(>0.26134\) vs Haar mean \(\le0.0102\). This is a finite monitored comparison, not a closed-Sine discrepancy at infinity.

**Optional stronger rank-one boundary.** The rank-one truncated-CUE density of Życzkowski–Sommers, eqs. (14)–(16), is proportional to \(|\Delta(z)|^2\) on the unit polydisk. Integrating each angle in the Vandermonde expansion shows the *unordered* squared radii have the law of a random permutation of independent \(Y_j\sim{\rm Beta}(j,1),\ 1\le j\le N-1\). Schur triangularization and geometric summation give
\[
 N^{-1}\sum_{m\ge0} S_P(m)\ \ge\ N^{-2}\sum_{j=1}^{N-1}(1-Y_j)^{-1}.
\]
For \(N/2\le j<N,\ Z_j=1/[N(1-Y_j)]\) and \(t\ge1\),
\(\frac1{4t}\le1-(1-\frac1{Nt})^j=\Pr(Z_j>t)\le\frac1t\): the lower bound follows from \(1-e^{-x}\ge x/2\) for \(0\le x\le1\). The mean of \(\min(Z_j,\sqrt N)\) grows at least as \(c\log N\); its second moment is \(O(\sqrt N)\). Independence gives variance \(O(N^{-1/2})\) for \(N^{-1}\) times their truncated sum. Thus the integrated normalized survival diverges at least logarithmically in probability (with a sufficiently small fixed positive coefficient). The first \(TN\) summands contribute at most \(T+1\), so typical rank-one Haar openings fail the *untruncated* tail requirement, notwithstanding a CUE spectrum. This is not a reverse theorem against the more selective clipped test (4).

## 5. Verification, negative controls, and formalization boundary

Two independent numerical routes were executed without changing the research repository. (i) Python Fraction directed rational proof of all five entries in (6) gave respectively 0.2613451692561, 0.0713385944037, 0.1306892001745, 0.2374191385736, 0.1246047206358; these are readouts of exact rational arithmetic with \(22/7\), not a direct simulation of \(41^{31}\). (ii) Exact (7) agreed at \(m=1\) with \(d^2/N\) and at \(m=2\) with the independent 2-pair Weingarten value \((d^3+d-2d^2/N)/(N^2-1)\), for every \(2\le N\le13,\ 1\le r<N\); the latter contraction has diagonal pair index counts \(d^3,d\) and crossed counts \(d^2,d^2\). The \(d=1\) case is independently \(m!/(N)_m\) by the squared first Haar entry law. Exact monotonicity also checked for \(1\le m\le12\) on the finite grid. A fixed-seed Gaussian-QR Haar check (seed 274133, 12,000 matrices per dimension, phases of R diagonal normalized) agreed within 1.25 sample standard errors at all twelve triples: \((N,r)=(4,1),m=1,3,7,22;\ (7,2),m=2,6,13,35;\ (8,3),m=4,11,26,50\). The same draw was reused under the power, not redrawn. In 50 synthetic clustered-unitary/rank-\(r\) opening trials, solving the rescaled jets by SVD gave the expected dark dimensions, exact lower-order jets to tolerance \(2\cdot10^{-12}\), and maximum measured remainder/(1) of 0.06142 including \(m<q\) zero-remainder checks. These are consistency checks, not proofs of native asymptotic behavior.

**Lean proof kernels suggested for the integrator.** Scope these explicitly. (a) General integer power remainder identity proved in a polynomial ring with indeterminate \(T\), or by recursively defining coefficients using Pascal and then evaluating at any element commuting with scalar \(z\); hockey-stick bounds the coefficient norm. (b) The scalar singular projection implication \(\alpha^2\le b^2+(1-b^2)f\Rightarrow(\alpha^2-b^2)/(1-b^2)\le f\) for \(0\le b<1\). (c) The combinatorial truncated excess identity (3), by summing integer tails. (d) For the formal finite guarantee \(d=1-D-rq\,5/41,\ u=2[2(22/7)\varepsilon(41/5)t]^q/q!\), formalize \(0<d,\ 0\le u<1,\ d(1-u)^2>\mathrm{guard}\) using exact rationals; the CUE comparison is \(31/81000 < (13068/100000)/341\) and \((31/81000)/(13068/100000)<293/100000\). (e) Hockey-stick for rising factorials by telescoping \((j)_{r+1}-(j-1)_{r+1}=(r+1)(j)_r\) for \(r\ge1\). These are not a pretense that the operator Taylor estimate, heat/survival tail, entire representation theory or circular DLR theorem was kernel-checked. No Lean executable was present in the selected computer's PATH; no new compiled proof or successful full-claim CI is claimed here.

**Counterexample checks.** Exact degeneracies supported in \(P^\perp\) give unit survival and do not satisfy the budget; refreshing the entire aperture independently at each step invalidates annihilation of the fixed jets. A scalar compression can have a tiny resonance originating from one nearly uncoupled mode, even with harmless local statistics; (5) has no converse, motivating (4). A norm bound on \(A\) at one clock, a positive classical one-step transition gap, a kinematic near-zero rank-excess cap, or exponential suppression of *incoherent* histories says nothing about the quantity in (4) absent a further true open-power upper bound. Present logarithmic-clock estimates do not supply one for the physical rank-two aperture. TRACE-1450/1548 transfer the closed signed test to a different static exterior problem, not an upper bound on this true one-copy monitored contraction.

## Source locators

- Reference research stack SHA 55fa9da5d3592569ece1ffceb689dc223926c411. Prior q=1 and quadratic one-port results: [TRACE-1612, §§1–4](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_dark_cluster_escape_short_palm_selection.md).
- Literal finite cages and bad-mass constants: [TRACE-807, §§1–2](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_41_cayley_spectral_barriers.md); prior finite first-clock exterior/resonance comparisons: [TRACE-1078, §§2–4](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/actual_aperture_average_frobenius_finite_survival.md).
- Native logarithmic raw trace: [TRACE-651](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_raw_leclerc_pressure_prefix.md). Circular bounded-square selection: [TRACE-1584](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/circular_beta2_residual_vacuum_tilt_selection.md). Pair UI and limiting canonical band: [TRACE-1004](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/weak_sine2_fixed_grid_energy_defect.md).
- For (7), the truncated-block bilinear Schur integral itself is given by Fyodorov and Khoruzhenko, [arXiv:math-ph/0610045v2, eq. (19); full Haar eq. (52)](https://arxiv.org/pdf/math-ph/0610045), J. Phys. A 40 (2007), 669–700, [DOI](https://doi.org/10.1088/1751-8113/40/4/007). The finite differentiated hook/Casimir calculation and the bounds are supplied above; no priority for the general character identities.
- For the optional rank-one typical failure, Życzkowski and Sommers, [arXiv:chao-dyn/9910032v3, §V, eigenvalue density (16)](https://arxiv.org/pdf/chao-dyn/9910032), J. Phys. A 33 (2000), 2045–2057, [DOI](https://doi.org/10.1088/0305-4470/33/10/307). The separate angular integration and probability estimate are supplied above.

## Addendum: sharp fixed-rank threshold even for the clipped singular-value diagnostic

For the deterministic native map this is a **benchmark and a caution**, not an evaluation. In the Haar calibration of §4 the clipped positive budget at order \(p\) itself has a sharp rank threshold, not just the integrated norm test. With \(m_q=\lfloor\gamma_0 qN\rfloor,\ \gamma_0=(4e\pi)^{-1}\), let \(R_q=\#\{s_i(A^{m_q})>1/4\}\). Angular integration of Życzkowski–Sommers, §V eq. (16), gives the unordered squared resonance moduli as independent \(Y_j\sim{\rm Beta}(j,r)\) up to permutation, \(1\le j\le d=N-r\). Set \(J_q=\#\{j:Y_j\ge1-1/(qN)\}\). For \(qN\ge2\), these correspond to eigenvalues of \(A^{m_q}\) of modulus at least \(e^{-\gamma_0}>1/2\), since \(\log(1-x)\ge-2x\) on \(0\le x\le1/2\). The spectral radius of the \(J_q\)-th exterior power is at most its operator norm, so
\[
 2^{-J_q}\le\prod_{i=1}^{J_q}s_i(A^{m_q})
       \le (1/4)^{(J_q-R_q)_+}
 \quad\Longrightarrow\quad R_q\ge J_q/2.
\]
At \(J_q=0\) the statement is immediate; at \(m_q=0\) it also holds. This avoids inferring entrywise singular domination by the ordered eigenvalue moduli, which would be false.

For \(N/2\le j\le d\), \(N\ge4r\), integrate the density of \(1-Y_j\) on \([0,1/(qN)]\). Its exact value is the integral of
\((j)_r x^{r-1}(1-x)^{j-1}/(r-1)!\). The power factor lies in \([e^{-2},1]\) there and \(N/2\le j\le j+r-1\le N\), giving lower and upper bounds \(c_r q^{-r}\), \(C_r q^{-r}\) for the probability. At least \(N/4\) independent indices are available. Thus \(\mathbb E R_q/N\ge c'_r q^{-r}\). Conversely \(R_q/N\le16S_P(m_q)\), whence \(\mathbb E R_q/N\le C'_r q^{-r}\) for all sufficiently large \(q,N\) by (8) and the harmless floor; enlarge the constant for the remaining bounded \(q\). Therefore the Haar-mean tail of \(\sum q^{p-2}R_q/N\) is uniformly summable exactly when \(r>p-1\), i.e. \(r\ge p\) for integral ranks and orders.

For \(r\le p-1\) failure is typical: on every finite range \(K\le q\le H\), the variance of \(J_q/N\) is at most \(1/N\) thanks to independence in \(j\); Chebyshev and a finite union suffice for the simultaneous lower bounds \(J_q/N\ge c''_r q^{-r}\) with probability tending to one. For each fixed \(K\), \(\sum_{q=K}^H q^{p-2-r}\) can then be made arbitrarily large before passing to the dimension limit. The bounded-range clipping cost \(k_N N^{-1}\sum_{q=K}^H q^{p-2}\) tends to zero for any \(k_N=o(N)\). Consequently the weighted budget diverges in probability on any cutoff \(q_N\to\infty\) in probability, including the prescribed coarse \(C N/\log N\). Above threshold we assert **uniform annealed summability** or the associated bounds in probability; no almost-sure limsup over independent tower samples is claimed. In particular rank two is the least fixed Haar-compatible rank for the pair-order clipped budget as well as (5). This does not forbid unusual deterministic rank-one openings from passing on non-Haar maps.
