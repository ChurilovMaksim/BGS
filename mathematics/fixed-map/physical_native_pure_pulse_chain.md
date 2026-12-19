# Native conditional complex transfer on a long pure-momentum pulse chain

Registered scope: **BGS-TRACE-943**.

This uses the geometry in [the exact echo cross-label pairing](physical_native_echo_pulse_pairing.md). Here nearby pulses are NOT independent or weak: their principal action interaction is of order \(M\), and the actual fixed-\(\tau\) nonlinear phase is retained. The nearest-neighbour complex transfer nevertheless has square-root-type norm by an exact Jacobi Green endpoint factorization and separated sampling. Exact interval endpoint telescopes handle all more distant interactions and yield a genuine \(\exp(-c m)\) RELATIVE signed gain on one true pulse-chain box. This is not absolute pressure-scale cancellation, a cover/partition of the canonical survivor, a result for arbitrary hard masks, or a summable stationary-phase remainder. The theorem concerns exact periodic ground orbit weight sums on the box. It does not claim uniform transfer to a marked real echo saddle.

## 1. True continuous pulse action and exact integer-winding identification

Use actual analytic one-step generating function \(F_{\rm gen}\), fixed real winding n and its cyclic action \(\mathcal S(n;q)\). For pulse dates \(j_i\) strictly inside one interval, add \(+\sum_i s_i q_{j_i}\) before taking the unique critical point. Denote the resulting evaluated action by \(S(\mathbf s)\). This exactly jumps the momentum by \(+s_i\) at date \(j_i\). Real \(s_i\) interpolation is legitimate: the negative Hessian \(B=-D_q^2\mathcal S\) is symmetric cyclic tridiagonal with diagonal \(1.5+O(\epsilon_\tau)\), offdiagonal \(-(.25+O(\epsilon_\tau))\), uniform negative/positive definite gap and \(C^1\) difference from bare \(O(\epsilon_\tau)\). E.g. take \(10^{-40}\) as a generous literal upper bound for the needed generating-function derivatives and adapted instability potential variation. The linear pulse does not change this class; the strictly concave quadratic dominance gives a unique real critical point for all pulse amplitudes. Define \(G=B^{-1}\). The exact envelope and implicit equation give
\[
 \partial_{s_i}S=q_{j_i},\qquad \partial_{s_i}\partial_{s_j}S=G_{j_i,j_j}>0 .
\]

For integer s, remove the pulses by integer deck sequence \(d_0=0,\ d_{t+1}=L(d_t+s_t e_p)\) where \(s_t=0\) off slots. Then the unpulsed physical lift has winding \(n'=n-d_m\). This is an exact identification of distinct W6 roots, not an artificial independent signal. For parity verify the action directly. Write \(d_t=(a_t,b_t)\) and denote old unpulsed positions by \(Q_t\). The exact edge deck law shifts each generating term by
\(b_{t+1}Q_{t+1}-(b_t+s_t)Q_t+[b_{t+1}a_{t+1}-(b_t+s_t)a_t]/2\);
adding pulse term \(s_t(Q_t+a_t)\) telescopes. Including the true end winding and odd half-product sign, the pulse action \(\mathcal S(n;q)+\sum s_tq_t+n_q n_p/2\) minus unpulsed \(\mathcal S(n';Q)+n'_q n'_p/2\) is
\[
 b_m n'_q+\tfrac12(a_m b_m+\sum_t s_t a_t).
\]
It is integer because \(L\equiv I\bmod2\), the pulse has zero q component, and \(d_0=0\), so every \(a_t\) is even. This verifies the actual exponent \(e^{2\pi iN S}\) at integer menu labels, with no missing bilinear carry phase. The common n half-phase remains constant across the box. Evaluate the ground scalar \(\ell(\mathbf s)=\sum_{t<m}Q_h(z_t(\mathbf s))\), \(Q_h=-\phi/2+q_{0,h}\), on the incoming phase-space orbit of this real pulsed path. It agrees exactly at all integer labels with the old physical ground scalar, since incoming/outgoing momentum at that time differs by an integer. It is only an interpolation at fractional menu amplitudes; no claim that its invariant Gaussian graph is a fractional pulsed one.

From inverse-positive M-matrix comparison with the two constant cyclic matrices on either side of B, and their explicit periodized geometric inverses, there are fixed \(\rho_\pm=\lambda^{-1}e^{\pm 10^{-6}}\) such that
\[
 c\rho_-^{d_m(a,b)}\le G_{a,b}\le C\rho_+^{d_m(a,b)}.
\]
Use \(B_-\le B\le B_+\) entrywise and \(B_-^{-1}(B-B_-)B^{-1}\ge0\). The same comparison holds for open interval restrictions (their constant Green entries have only bounded endpoint factors). The q/p derivatives of the real critical trajectory with respect to a pulse obey \(C\rho_+^{d_m(t,j_i)}\): q derivative is G column, p derivative is fixed one-step derivative on adjacent positions, and incoming seam relation obeys the same bound. In particular changing one amplitude up to M alters coefficients of B at distance d by at most \(C\epsilon_\tau\min(1,M\rho_+^d)\); the cap is the uniform bound on the total perturbation from bare. All statements uniform when all other actual pulses are frozen independently, even if some have large amplitudes.

## 2. A strongly coupled nearest block has square-root-type ℓ² norm

Choose \(M=\lfloor N^{.1}\rfloor\), menu \(s,t\in\{0,\dots,M-1\}\), distance \(L=\lfloor 1.10\log_\lambda N\rfloor\). For two neighbouring pulse dates j,k at this distance, cut B at the midpoint c of the short arc and at the opposite midpoint d of the complementary long arc. Call the two resulting open intervals I,J, containing j,k respectively. Exact Schur kernel formula gives
\[
 G_{j,k}
 =F^I_c(j)G_{cc}F^J_c(k)+O(e^{-c' m}\rho_-^L),
\]
where \(F^I_c(j)\) is the edge coefficient at c times the open Green entry from j to the adjacent end of I, analogously J. Indeed the full sum is over \(\alpha,\beta\in\{c,d\}\), with middle matrix the Schur inverse \(G_{\alpha,\beta}\). The mixed ones have \(G_{cd}\) exponentially small; the d,d alternative has both long open propagators. Relative error is exponentially small by lower Green bounds. No local truncation of the exact matrix has been substituted.

For an open SPD Jacobi matrix, inverse entry for \(a\le b\) is the positive product of the intervening edge coefficients times the two exterior minor determinants divided by the full determinant (Cramer's formula, also endpoints). Thus its log changes by \(\le C\|\Delta B\|_{\ell^1}\) under a bounded SPD perturbation, by differentiating each log determinant and using the uniform inverse bound and tridiagonal support. Hence varying s,t near their own pulse can cost at most \(C\epsilon_\tau\log(2+M)\) in logarithmic Green factors (sum \(\min(1,M\rho_+^d)\)). Vary t on the left I, or s on the right J, instead costs \(C\epsilon_\tau M\rho_+^{L/2}\), since distance to the other pulse is at least \(L/2-O(1)\). Also \(G_{cc}\) may be frozen at (0,0) at relative error \(C\epsilon_\tau M\rho_+^{L/2}\): resolvent identity multiplies its coefficient difference by two decaying Green factors from c, and \(\sum \rho_+^{2d(c,a)+d(a,j)}\le C\rho_+^{d(c,j)}\) by triangle inequality. Lower bound \(G_{cc}\ge c\) prevents dividing by small quantity. Therefore
\[
 S_{st}=\gamma f(s)g(t)
 [1+O(M\rho_+^{L/2}+e^{-c' m})],\quad
 \rho_-^L\lesssim\gamma\lesssim\rho_+^L,\quad
 M^{-10^{-6}}\lesssim f,g\lesssim M^{10^{-6}} .
\]
Here \(\gamma=F^I_c(j;0,0)G_{cc}(0,0)F^J_c(k;0,0)\), and \(f,g\) are the respective positive endpoint ratios with the other amplitude zero. Constants uniform in the frozen other pulses; tiny powers far exceed the literal \(C\epsilon_\tau\).

Integrate in s,t after subtracting the two row/column phases. Writing \(P(s)=\int_0^s f,\ Q(t)=\int_0^t g\), the remaining action is \(\gamma P(s)Q(t)+R\), with
\[
 N\sup|R|\le C N\gamma M^{3+2\cdot10^{-6}}\rho_+^{L/2}+O(e^{-c''m})\le N^{-.349}
\]
for all large N (rounding fixed constants). Dependence of \(P,Q\) on the true frozen background is essential: we do NOT replace the phase by the bare quadratic. Put \(\alpha=N\gamma\approx N^{-.1\pm 10^{-5}}\). Sites \(\alpha P(s)\) are separated by \(\gtrsim M^{-1}N^{-O(10^{-5})}\), lie in an interval length \(N^{O(10^{-5})}\), while frequencies \(Q(t)\) are separated by \(M^{-10^{-6}}\) and have span \(\lesssim M^{1+10^{-6}}\). Elementary separated sampling gives the matrix \(e^{2\pi i\alpha P(s)Q(t)}\) norm \(\le M^{.5005}\) for large N. To see it, for \(f_*(x)=\sum_t c_t e^{2\pi i Q(t)x}\) use a smooth majorant of its sampling interval (enlarge to length at least 1), with Fourier fast decay, to bound \(\int |f_*|²\le C(\text{interval length}+1/\text{frequency separation})\sum|c_t|²\). Same derivative bound times frequency span² (demodulate common frequency). Then use disjoint intervals about the separated sample points and \(\sup_I|f_*|²\le |I|^{-1}\int_I |f_*|²+2\int_I|f_*f_*'|\), exactly as the native Gram lemma. This uses no number-theoretic equidistribution of phases and withstands unknown monotone nonlinear endpoint reparametrizations. Entry perturbation costs \(\le M N^{-.349}\) in operator norm.

For the ground scalar mixed contrast in these two variables, either variation bounds each site's four-point difference. The smaller of the two Green factors is \(\rho_+^{\max(d(t,j),d(t,k))}\), whose shell sum starts at \(L/2-O(1)\) with bounded shell cardinality. Use \(\sigma=.99\). This gives
\[
 |\Delta_s\Delta_t\ell|\le C\,[\epsilon_\tau M\rho_+^{L/2}
                        +h M^\sigma\rho_+^{\sigma L/2}].
\]
The one-body amplitude changes are \(O((\epsilon_\tau+h)\log(2+M))\) via the capped displacement sum, so may be included in row/column factors if wanted. In the exact interaction kernel with these one-body factors removed, ground scalar amplitude modifies entries by at most \(C N^{-.449}\). Thus the actual full nearest interaction matrix has operator norm \(\le M^{.501}\) under ordinary Euclidean norm (under probability counting transfer \(M^{-1}K\), norm \(\le M^{-.499}\)). This is an actual strongly coupled s,t block: \(N\gamma P(s)Q(t)\) typically of size M, not a perturbation.

## 3. Exact interval-interaction expansion gives exponential relative chain gain

Take r sites at spacing L in the middle third of m, the matched integer-winding reference fixed for this box. Let \(F=2\pi iN S+\ell\). For an interval [i,j] let \(F_{i:j}\) evaluate F with free digits outside interval set to zero (all frozen background stays fixed). Then the exact identity is
\[
 F-F_0=\sum_i(F_{i:i}-F_0)+\sum_{i<j}
 [F_{i:j}-F_{i+1:j}-F_{i:j-1}+F_{i+1:j-1}].
\]
It telescopes in the left and right boundaries; no pairwise-additive assumption about the true action. Each interaction is supported on that full interval, and its absolute size for \(\ell=j-i\ge2\) is at most
\[
 \delta_\ell=C\,[N M^2\rho_+^{\ell L}+
                        M\rho_+^{\ell L/2}+h M^\sigma \rho_+^{\sigma\ell L/2}],
\]
by the exact mixed derivative integrated in the two endpoint pulse variables and the mixed scalar contrast. One-body absolute factors cost at most \(M^{10^{-5}}\) each for all large N. Nearest intervals are precisely the actual conditional two-pulse kernel from §2. Use probability counting on each slot; open-chain contraction at \(q=M^{-.499}\) per nearest edge.

Exponentiate each long interaction as \(1+E_{ij}\), \(|E_{ij}|\le2\delta_\ell\), and expand EXACTLY. For fixed chosen factors reveal all variables in their supports, sum remaining untouched nearest chains using their transfer norms, then average the revealed variables with probability counting. Edges touching a revealed interval may lose their norm gain, but at most \(\ell+2\) per interval; their absolute weights are bounded by 2, and adjacent boundary multipliers of a remaining chain thus have uniformly bounded \(\ell^2\) norm in probability counting. All intersections are charged only once for a better bound, or with overcounted losses for an upper bound. This gives
\[
 \left|M^{-r}\sum_{\bf s}e^{F({\bf s})-F_0}\right|
 \le M^{10^{-5}r}q^{r-1}\prod_{i<j,\,j-i\ge2}
     (1+C\delta_{j-i}(C/q)^{j-i+2}).
\]
The first nontrivial \(\ell=2\) charge is \(O(N^{-.79})\) (both classical-action and amplitude terms); all subsequent charges decrease geometrically in \(\ell\). So the product is \(e^{o(r)}\). Positive sum on the same box is at least \(M^{-C\epsilon_\tau r-o(r)}\) times the base magnitude, because each pulse changes the period stability only by \(O(\epsilon_\tau\log M)\) before Fourier sign. Thus relative signed gain is \(M^{-(.498-o(1))r}=\exp(-c m)\) in this class, \(r\asymp m/(3L)\), safe \(c=.025\). There is no illicit estimate obtained by applying unrelated conditional absolute bounds sequentially; the exact interval support expansion and open-chain ℓ² product allow the amplification count.

These are \(M^r\) distinct actual winding-root labels, not alternate descriptions: if the difference of two menu words gave the zero shift modulo \(A\mathbb Z^2\), its localized periodic bare response to the integer pulses would have integer coordinates throughout. At midpoints of all gaps its norm is \(O(M\rho^{L/2})<1/2\), summing other separated pulses geometrically, so those integer states are zero. Homogeneous invertible propagations force zero up to the bounding pulse dates in both directions, and hence each pulse difference is zero. Integer action normalization §1 therefore applies to the complete distinct box without factorial division.

For an earlier admitted echo saddle at fixed k, all these interior pulses (even polynomial menu sizes, all r sites) alter endpoint gradient and scaled derivative by \(\mathrm{poly}(N)e^{-c_0m}\), via the genuine weighted cyclic Green on the long untouched seam collars. Thus the exact paired same-k saddle and natural-complement guard remain, and Hessian/stationary index differences are exponential. Compare the phases of all pulse-labelled saddle weights to the exact closed-root action at the same nearest integer winding \(n_0\) as in the single-pulse proof, using EXPONENTIAL localisation between the seam and the middle third, before summation. The same is true of the amplitude RATIO: in the central region the n versus n0 path change is exponential; near either endpoint the pulse-path change is exponential, so the scalar contrast there is bounded using the min of the two differences. This transfers the quantitative relative bound to the corresponding pure leading stationary echo box (without \(1-W_s\), or with that factor kept only if its variation is separately controlled at the necessary *exponential* relative rate; the actual small \(W_s=e^{-c\sqrt N}\) pointwise bound alone does not preserve the full exponential gain). It does not assert local stationary-phase polynomial errors can be absolutely summed over all labels or over the pressure-size raw residue. For the EXACT periodic ground-root signed box, no stationary-phase approximation was made.

This proof excludes no arbitrary additional hard mask and does not give a disjoint cover or high-pressure density of these boxes in the true survivor. Even relative gain \(e^{-.025m}\) on these boxes is not by itself enough against raw unnormalized pressure near \(e^{(\log\lambda)m}\). Its point is a genuine true nonlinear ℓ² transfer through all finite pulse interactions, without pretending independence or suppressing fixed-\(\tau\) phase errors termwise before summation.
