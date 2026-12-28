# Conservative suggested addition to TRACE408 (not applied)
Add a new finite arithmetic/cumulant row only after independent exact-source integration review. Existing p3–6 claim remains unchanged. Suggested mathematical text:

**Supplemental seventh cumulant.** For the same fixed normalized sine observable and the same literal `tau=10^-80`, its fixed-order pressure rate satisfies
[
\frac{\kappa_7(0)}{\pi^7}
 = \frac{6134506237381927127734222071}{409600000000000000000000},
\quad
45234215.608866493199461065 < \kappa_7(\tau)
 < 45234571.717887044395353083.
]
Use outward endpoint notation when reproducing (the exact Q/π computation certifies the strict interval). This is an observable fluctuation rate, not an eigenphase or growing-order estimate.

**All-time finite support proof at order seven.** The exact native frequency labels satisfy (2/5<|P_\pm(n)|<13), and every nonzero integer aggregate (v) has (|P_+(v)P_-(v)|=|2v_1^2-v_2^2|\ge1). For any subset of the seven factors, a cut with a left and b right clock positions and intervening gap G gives an equality (u+C^Gv=0) in the two cut charts. Active left offsets are nonpositive and active right offsets nonnegative, so (|P_+(u)|<13a, |P_-(v)|<13b). If u,v are nonzero then (lambda^G<169ab); if a=1 and the left factor is present, projecting with P_- gives (lambda^G<13b/(2/5)), and if b=1 projecting with P_+ gives the analogous (lambda^G<13a/(2/5)). If one aggregate is zero, invertibility forces the other to be zero. Thus when G exceeds the chosen cutoff every subset zero-frequency condition factors into separate left/right zero-frequency conditions. Haar subset moments then factor across the cut, so the joint cumulant vanishes. For example, take the formal multivariate moment-generating polynomial in square-zero commuting variables: its log coefficient of the product of all seven variables is the joint cumulant; factorization across a nontrivial cut makes this coefficient zero. This argument covers ALL clock tuples, not just finite sampled horizons.

The exact lower bound (lambda>5828/1000) and rational comparisons give the six maximal adjacent gaps (2,4,4,4,4,2) (cut table in outputs/rowcheck.normal.json). Consequently every potentially nonzero connected sorted relative tuple is one of (3\cdot5^4\cdot3=5625) exact tuples, with first clock 0. For each tuple, compute every subset moment by zero-frequency integer Fourier convolution, then use the explicit Mobius formula over set partitions:
[
K_7(t_1,\ldots,t_7)=\sum_{\mathcal P}(-1)^{|\mathcal P|-1}(|\mathcal P|-1)!\prod_{B\in\mathcal P} E\prod_{j\in B}D\circ S^{t_j}.
]
Single blocks of size one vanish by mean zero, leaving exactly 162 partitions of types 7, 2+5, 3+4, 2+2+3 (counts 1,21,35,105). No lower cumulant table is used for p7. Exact row journal and independent Python set equality/count/multiplicity checks (outputs/order7-rows.tsv; outputs/rowcheck.normal.json) confirm 454 nonzero rows, with **largest diameter exactly 10**, among ALL 5625 candidate tuples (including tuples with diameter above 10). Their coefficients are Gaussian integer moments in units (π/4000)^7.

By multilinearity and symmetry, given sorted relative clocks t_1=0≤…≤t_7, each ordered original clock tuple occurs with multiplicity (7!/\prod_s m_s!), and its common integer shift may be chosen in exactly ((T-t_7)_+) ways in a length-T sum. All multiplicities independently recomputed with exact factorial divisibility. Therefore for EVERY integer (T\ge10), the bare linear-force cumulant is the exact affine polynomial
[
\operatorname{cum}_7(S_T D)/(\pi/4000)^7
=245380249495277085109368882840 T
-1126689831516444722828819978880.
]
At T=10, diameter-ten rows have coefficient zero, so affine expression is still exact. The direct exact full-horizon seventh moments at T=1,5,10,11 independently match the full connected formula; in particular T10 gives 1327112663436326128264868849520 and T11 gives 1572492912931603213374237732360 in these units. These checks are independent confirmation, **not** the all-T argument; finite support and exhaustive tuple equality establish stabilization.

**Directed actual pressure interval.** Use the already established doubled joint disk of TRACE408, with |P|<.06, no expansion or unproven new region. Cauchy on the strict interior circles (R'=19R/10), (S'=19S_s/10) gives the bound
[
|\kappa_p(\tau)-\kappa_p(0)|
\le .06 p! (S')^{-p}\frac{\tau/R'}{1-\tau/R'}.
]
The exact joint scalar guards include (100K=.001262<.00127), (9(0.00127)/(1-0.00127)<1/80), and the source pressure logarithm bound. At p7 this exact error is <178.054510275598. The bare p7 coefficient times the exact outward Machin π^7 interval yields the displayed strict positive physical seventh rate. The same directed interior disk shrinks coupling error bounds for p2–6. All original structural-conjugacy, transfer spectral-disk, Gibbs pressure and quantum comparison inputs are retained as previously proven analytic premises. For each fixed p the source already establishes the observable unscaled cumulant rate; this addition does not require a separate nonlinear finite affine formula and makes no eigenphase inference.
