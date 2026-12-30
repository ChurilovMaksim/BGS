# One comparator at all genuine Dyson times: locally uniform expected diffraction, not merely one-time subsequences

**Supplement to** `punctured_diffraction_defects_after_fixed_dyson_heat.md`, SHA256 `d4f39e789dcd84874d977c2fa74c3ee5a44677bc7fda114de3c6f091095601f2`, and its sharp-threshold source `9412d124c312689de7162b19f00a087cb6e20734272731659be98bed6f34b5aa` (notation unchanged). In either construction the **same deterministic initial array** can serve simultaneously at *all* positive microscopic times. For each fixed compact interval \([b,S]\subset(0,\infty)\), the heated power-count UI at every \(q<2p-1\) (\(q<3\) for the defect cone) is uniform in \(s\in[b,S]\), in addition to the dimension. In the cone construction, for each continuous compact test \(\psi\) on the open positive frequency axis,
\[
 \sup_{b\le s\le S}\left|E_B\Lambda_N(B_{4\pi^2s/N}U_N)(\psi)-\int\psi(u)\min(u,1)du\right|\to0.
\]
For *every* compact smooth nonnegative spatial probe \(f\), the one-origin spatial Laplace functional also satisfies the stronger uniform-in-path marginal estimate
\[
 E_B\sup_{0\le s\le S}|L_f(X(s))-L_{\rm sine}(f)|\longrightarrow0,
 \qquad L_f(x)=N^{-1}\int_0^N e^{-\sum_i f_N(x_i-a)}da,
\]
with \(f_N\) its periodization. The displayed marginal statement does not itself specify the joint distribution of distinct-time configurations seen at the same origin. The heated diffraction statement concerns expectation, not a pathwise supremum of trace measures. Pair convergence is asserted bounded away from zero only; the initial pair measure can be different or unbounded. Compact subsets and tests are fixed before the limit, no uniformity over unbounded horizons or all frequencies. These are comparison matrices, not native BGS.

## Uniformity of the stationary comparison

Use the stationary depleted-bulk diffusion \(Y\) in §4 of the sharp-threshold source, in microscopic time, with generator \(G\) symmetric for its weighted Haar stationary law and coordinate diffusion coefficients one. For each smooth symmetric periodic real function \(F\) of all labels, the forward martingale is \(M_u=F(Y_u)-F(Y_0)-\int_0^u GF(Y_v)dv\). Applying the same statement to the time-reversal on \([0,S]\), which is the same stationary reversible law, gives a backwards martingale \(\widetilde M\) with
\[
 2(F(Y_u)-F(Y_0))=M_u-(\widetilde M_S-\widetilde M_{S-u}).
\]
The drift terms cancel exactly. The martingale square expectation on the whole horizon is \(S E\sum_i|\partial_i F|^2\) in either direction by stationarity and the unit coordinate diffusivity. Consequently Doob gives
\[
 E\sup_{u\le S}|F(Y_u)-F(Y_0)|\le C\sqrt{S E\sum_i|\partial_iF|^2}.                 \tag{U1}
\]
The functions below are smooth at each finite \(N\); on the group the symmetric smooth statistics extend through coincident angles (or stop on increasing noncollision compact subsets; finite radial paths are collision-free, and the symmetrized cotangent drift has removable diagonal singularities).

For \(F=L_f\), \(|\partial_i F|\le\|f'\|_1/N\), deterministically. For an integer \(Q\ge2\) and fixed compact smooth \(g\ge0\), write \(S_g(a)=\sum_i g_N(Y_i-a)\) and \(F_Q=N^{-1}\int S_g(a)^Q da\). If \(D(a)\) counts particles in the translated support interval of \(g,g'\), Cauchy in the integration variable gives
\[
 \begin{split}
 \sum_i|\partial_iF_Q|^2 &\le C_{Q,g}N^{-2}\int D(a)^{2Q-1} da,\\
 E\sum_i|\partial_iF_Q|^2 &\le C_{Q,g}/N .
 \end{split}
\]
Indeed each summand of the derivative integrates only on an interval of bounded length for its single label, and after Cauchy one sums its support indicators over labels. The bounded moments at all fixed locations of the stationary DPP follow from its projection diagonal \(\le2\). Hence \(E\sup_{u\le S} F_Q(Y_u)\le C_{S,Q,g}\) and \(E\sup_{u\le S}|L_f(Y_u)-L_{\rm sine}(f)|=o(1)\), using spatial self-averaging at the initial time from §1 there.

In (S4) of that source take the right side integrated over the *whole* horizon \([0,S]\). Its separated-event and ghost-force estimates give a single event of complement probability \(C_S(e^{-c_S d}+e^{-c_SN})\), on which \(\sup_{u\le S}\max_i|x_i(u)-Y_i(u)|\le C_S\) and the good-event expectation of \(\sup_{u\le S}N^{-1}\sum_i|x_i(u)-Y_i(u)|\) is \(o(1)\). We use the supremum of the mean, not the mean of individual suprema. On this event the translated actual bulk unit count at *each* time is bounded by the stationary count in a window enlarged by \(2C_S\); choose \(g\) to majorize the latter indicator. On the complement all rooted counts are \(\le N\); exceptional probabilities dominate every power of \(N\). The true bulk therefore has \(E\sup_{u\le S}\mathbb E_a X_{\rm bulk}(u,a)^Q\le C_{S,Q}\) before selecting the initial spectrum; here the root integral is **inside** the time supremum. Lipschitz translation of \(f\) transfers the uniform marginal Laplace conclusion from \(Y\), and the \(Tr=o(N)\) cloud labels cost at most \(\|f\|_1 Tr/N\) in that functional at every time. No pathwise-in-origin count maximum is needed.

## Clouds at any positive terminal time, and the deterministic selection

For each individual \(u\in[b,S]\), uniformly conditional on a good initial sample, the two stopped-net bounds (S2) at terminal \(4\pi^2 u/N\) have the same failure estimate \(Ce^{-cN}\). In its unfolded compression the GUE is scaled by \(\sqrt u\); its density bound is \(C_b\sqrt r\) for all these \(u\). The enlarged interval width can always be bounded with \(C_S(1+L+(N/d)^2)\) in the cone case, omitting \(L\) in the original power case. This gives from (S3)
\[
 \sup_{b\le u\le S}\mathbb E_{B,a}Z_u^q
 \le C_{b,S,q}(T/N)(1+L+(N/d)^2)^q r^{(q+1)/2}+C N^q e^{-cN}.
\]
The supremum is **outside** expectation; this argument is not a bound for one simultaneously good Gaussian path at every terminal time. For fixed defect stage and \(q<3\) the right side tends to zero; for the unmodulated original \(p\)-th threshold it tends to zero for \(q<2p-1\).

To take a single deterministic initial sequence, fix integer \(Q>\max(2,2p-1)\) (in the cone \(p=2\)). Enumerate horizons \(S=j\ge1\), and use time compacts \([1/j,j]\). Include the initial bulk \(Q\)-moment as part of the horizon bound. For each \(j\) the conditional-on-initial-sample values \(A_j=E_B \sup_{u\le j}E_a X_{\rm bulk}(u,a)^Q\) have average bounded by a constant \(C_j\) independent of dimension and, past a stage-dependent dimension threshold, of the *atomic approximation* stage in the cone (stationary density, fixed-width comparison and force constants are uniform as explained at the end of the cone source). During stage \(h\) enforce these bounds for \(j\le h\); Markov gives \(\sum_{j\le h}2^{-j} A_j/C_j\le 4\) on an event of probability \(\ge3/4\). Thus every fixed \(A_j\le 4\cdot 2^j C_j\) in the chosen sequence eventually. The weak convergence statements just proved hold in expectation over the initial sample for \(E_B\sup_{u\le j}|L_f(X(u))-L_{\rm sine}(f)|\); impose simultaneous error \(<1/h\) on the first \(h\) horizon/probe pairs on an event of probability tending to one by increasing the stage cutoff. Add the initial bulk-only weak laws (required by the unheated frequency proof), the ordinary good trace/empty-hole events, and the finite initial frequency approximations already obtained from those bulk tests, UI and deterministic cloud bounds. More explicitly one may impose initial bulk frequency errors directly: under the DPP spatial self-averaging and uniformly bounded count moments **in expectation** imply convergence in probability of each smooth quadratic test. This follows by truncating rapidly decaying linear statistics in space and size, reducing to bounded continuous rooted tests; the discarded expected second moments are uniformly small by a fixed higher count moment and the summable Schwartz tails. Rooted bounded-continuous tests concentrate by the same two-independent-origin argument as Laplace tests, or Stone-Weierstrass plus tightness from the uniform local count bounds. These frequency and weak good events therefore have probability tending to one before intersection with the single weighted Markov event. Finally enforce the uniform cloud bound above for the first \(h\) positive time compacts and a sequence of exponents strictly increasing to the critical one. At fixed stage all these conditions hold in sufficiently large dimensions. Strictly increasing unbounded thresholds, taking the last stage reached and choosing any point of the intersection, give one deterministic array. Arbitrary smooth compact nonnegative probes follow from a countable dense list: changing \(f\) to \(f'\) costs at most \(\|f-f'\|_1\) for each rooted Laplace functional, since the total label count is \(N\); the Sine functional has the same bound.

On every fixed positive compact, the selected full rooted \(q'\)-moments are bounded at each \(q'<2p-1\); taking \(q'>q\) proves uniform integrability of \(q\)-th powers. For \(p=2\) this includes a power strictly above two. Any deterministic choice of terminal times \(s_N\in[b,S]\) therefore yields weak Sine and square-count UI, hence the full vague Sine diffraction law for every fixed compactly supported continuous test, by the square-filter argument in the cone source. Failure of the uniform-in-time expected limit would pick a contradictory sequence of times. No extra conclusion about the literal unheated native spectrum follows.
