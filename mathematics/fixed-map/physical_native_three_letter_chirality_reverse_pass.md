# Literal three-letter native chirality and suppression of nearly aligned reverse passages

**BGS-TRACE-805.** Fixed \(\tau=10^{-80}\), unchanged zero-character \(U_N\). This is a geometric orientation result and an optional sequential quantum observable. It does not evaluate the complete unselected signed exterior, prove its target \(-4/3\), or give a counterexample to the fixed-map form factor.

## Statements

Let \(I_j=((j-1/2)/7,(j+1/2)/7)\pmod1\), \(j\in\mathbb Z/7\), with arbitrary tie convention. Write \(F_\alpha=\kappa_\alpha L\), \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\kappa_\alpha=\Phi_{g_\alpha}^{-\tau/(2\pi)}\), following [FM-001](fixed_model_symmetry_theorem.md) and its ordinary Weyl symbol, not the raw modular symbol. Let \(P_\alpha(a b c)\) be physical area of the exact native three-position cylinder at dates \(0,1,2\). Then consecutive two-letter probabilities are exactly \(1/49\). The first possible word length for time-direction discrimination already gives
\[
  0.00014047\,\tau^4
  < P_\alpha(215)-P_\alpha(512)
  <0.00014048\,\tau^4.
  \tag{1}
\]
In particular this is a literal positive signed marker, on an extremely small fixed scale, and does not rely on any limiting variation of \(\tau\).

For every fixed \(\delta>0\), there exist positive constants \(\kappa_{\tau,\delta},\epsilon_{\tau,\delta},c_{\tau,\delta}\) such that the following absolute weighted rooted union is \(O(e^{-c_{\tau,\delta}m})\) when \(N<m<2N\) and odd \(N\) grows. Consider any bijections \(\pi\) between the circular dates of two geometric periodic roots such that \(\pi\) is piecewise a translation or reflection on at most \(\epsilon_{\tau,\delta}m/\log(2m)\) consecutive pieces. Require at least \(\delta m\) source dates whose two immediate neighbors and themselves belong to a single reversed piece. Include a pair if *some* such \(\pi\) has at most \(\kappa_{\tau,\delta}m\) native letter mismatches. The sum of \(|\beta_{N,m}(x)\beta_{N,m}(y)|\) over that Boolean union is exponentially small. Exact cuts or chain cuts with \(O(1/N)\) displacement work in this last statement. No restrictions on switches or paths outside the described pieces beyond mismatch and bijection are imposed. A simple prior-input shortcut for all single reversed cyclic alignments is given below.

## 1. Exact reversal and the first measurable chirality

Let \(R(q,p)=(q,-p)\). It is antisymplectic, \(RLR=L^{-1}\), \(g_\alpha(q,-p)=g_{-\alpha}(q,p)\), and \(R\kappa_\alpha^{-1}R=\kappa_{-\alpha}\). Thus \(RF_\alpha^{-1}R=L\kappa_{-\alpha}\), conjugate via \(\kappa_{-\alpha}\) to \(F_{-\alpha}\). The factor multiplying \(\cos(2\pi p-\alpha)\) in the ordinary symbol is \(r(q+1/2)/100\), where \(r(q+1/2)=(1+\cos14\pi q)(1-\cos2\pi q)\); hence \(g_p=0\) on every native vertical cut. The Hamiltonian flow preserves each cut and each connected cell. Both the conjugating kick and \(R\) preserve the letters and area. Stationarity gives
\[
  P_\alpha(cba)=P_{-\alpha}(abc)
  \tag{2}
\]
exactly, more generally for arbitrary finite word length with the word read backwards. Also the next letter is the letter of \(L(q,p)\) regardless of the kick. At fixed \(q\), \(q(L(q,p))\) is Haar in uniform \(p\) by the degree-four integer cover, giving the exact two-letter probability.

To compute \(P_\alpha(215)\), use the intermediate pre-kick point \((q,p)=Lx\) of uniform area. Its position \(q\) belongs to \(I_1=[1/14,3/14]\), because the middle kick preserves the letter. At fixed first position \(x_0\in I_2=[3/14,5/14]\), the end position before the middle kick would be \(z=6q-x_0\), by the first row of \(L^{-1}\). The four momentum sheets are \(p=(3q-z+\ell)/4\pmod1\), \(\ell=0,1,2,3\); in each sheet area is \(dq\,dz/4\). The actual end letter is the letter of \(q(L\kappa_\alpha(q,p))\), since the very last kick preserves it. As \(z\) ranges over \([1/14,15/14]\), only the \(I_5\) lift \([9/14,11/14]\) is relevant.

Let \(\omega=2\pi\), \(d(q)=r(q+1/2)/200\), \(D=d/d(\log e(q))\), so \(D(e(kq))=k e(kq)\). In the derivative of pullback by the middle kick, the positive momentum harmonic \(d(q)e(p)e^{-i\alpha}\) acts by
\[
 -i e(p)e^{-i\alpha}\left[d(q)\partial_q+(3+4D)d(q)\partial_z\right],
\]
where \(\partial_q\) holds \(z\) fixed. Positive and negative momentum harmonics carry \(e^{\mp i\alpha}\); the diagonal part carries neither. Products in the \(n\)-th derivative have momentum harmonic number \(|k|\le n\). Summing the four sheets kills every \(k\not\equiv0\pmod4\); the \(k=0\) terms have no dependence on \(\alpha\). Thus the first possible odd-under-\(\alpha\) term has \(n=4\), and its entire \(\alpha\)-dependence is the combination of the all-positive and all-negative products.

The rational Laurent polynomials for the positive product obey
\[
 P_{0,0}=1,\qquad
 P_{n+1,j}=dDP_{n,j}-n(Dd)P_{n,j}+(3+4D)d\,P_{n,j-1},
 \tag{3}
\]
with missing indices zero. Indeed differentiate the \(e(np)\) factor in \(q,z\) using \(p=(3q-z+\ell)/4\); explicitly its contribution after collecting derivatives is the term \(-n(Dd)P_{n,j}\). After four positive steps the coefficient of \(\partial_z^j1_{I_5}(z)\) is
\(\omega^{4-j}(-i)^jP_{4,j}(q)e(3q-z)e^{-4i\alpha}\).
No \(1/4\) factor remains when summing four equal top-mode sheets. To give an exact low-cost replay, write \(P_{4,j}=\sum_a p_{j,a}e(aq)\), \(z_\pm=(10\pm1)/14\), and
\[
 \mathcal J_{j}(z)=
  \sum_a p_{j,a}
   \int_{\,[1/14,3/14]\cap[(3/14+z)/6,(5/14+z)/6]}
      e((a+3)q-z)\,dq .
\]
Then the all-positive fourth derivative with the \(e^{-4i\alpha}\) factor removed is
\[
 I=\sum_{j=1}^4 (-1)^{j-1}\omega^{4-j}(-i)^j
      [\mathcal J_{j}^{(j-1)}(z_-)-\mathcal J_{j}^{(j-1)}(z_+)].
 \tag{4}
\]
For \(a+3\ne0\) the integration is two endpoint exponentials divided by \(i\omega(a+3)\). For \(a+3=0\) it is the affine interval length times \(e(-z)\). All endpoints are affine of slope zero or \(1/6\) in a neighborhood of each \(z_\pm\); the bounds are strictly nonconcurrent with the fixed middle edges. Distributional differentiation in (4) can equivalently be obtained by smoothing the end indicator alone: the integration in \(q\) after moving \(z\) has analytic coefficients on both endpoint neighborhoods, so the approximate derivatives converge to the explicitly displayed boundary evaluations. The exact analytic-probability argument below permits the same Lie expansions at \(\tau=0\) by smoothing: the inverse-clamp representation works uniformly for end cut levels in fixed neighborhoods of both endpoints, and convolution of the analytic probabilities by a smooth cutoff tends to the sharp one on a common complex disk.

An exact outward rational replay gives \(0.00156778<\Im I<0.00156780\). For each endpoint reduce its argument to \([-1/2,1/2]\) in turns, use Machin's formula with alternating bounds for \(\pi\), and use 31 Taylor terms of sine/cosine, with the next term bounded by \(4^{62+j}/(62+j)!\) for parity \(j=0,1\), plus variation at most the argument radius. Interval evaluation of the rational formula (3)–(4) yields
\[
 0.000140473 < c_4 <0.000140476,\quad
 c_4=\frac{\sin(4\alpha)}6\,\Im I,\qquad \sin(4\alpha)=336/625.
 \tag{5}
\]
The factor follows from \(2\Re[(e^{-4i\alpha}-e^{4i\alpha})I]/4!\). The signed fourth derivative itself is \(4!c_4\); (5) is the Taylor coefficient of the word-probability difference.

### Uniform fifth-order remainder

For completeness the domains have a uniform complex analytic continuation in \(|\tau|\le10^{-9}\). On the \((q,p)\) imaginary strips of width \(0.002\), the Fourier bounds \(\sum |c_v||v|^2<52\), \(|v|<10\) from FM-001 give physical velocity \( -J\nabla g/(2\pi)\) component norm \(<100\) and max-norm derivative \(<1000\): the Fourier inflation is at most \(e^{2\pi\sqrt2(0.002)10}<1.2\). From input \((q,z)\) imaginary strip \(0.0015\) the momentum sheet also lies in strip \(0.0015\). Picard iteration on time parameter \(s\in[0,1]\) with vector \(\tau X\) preserves the complex domain and gives displacement at most \(10^{-7}\) in each \((q,p)\) coordinate. The end-position displacement \(\Delta_\ell(q,z,\tau)\) is at most \(7\cdot10^{-7}\), and each of \(|\partial_q\Delta_\ell|,|\partial_z\Delta_\ell|\) is at most \(0.0014\) on the smaller strip \(0.001\) by Cauchy. All bounds hold uniformly in the four lifts, also for \(-\alpha\).

For a fixed end level \(c_*\), the unique inverse end level \(u_{c_*}\) for the pre-kick \(z\)-coordinate solves \(u=c_*-\Delta_\ell(q,u,\tau)\) in the complex disc of radius \(10^{-6}\) about \(c_*\), by contraction. Its \(q\) derivative is smaller than \(0.002\). At each \(q\), the source \(z\)-interval is \([A,B]=[6q-5/14,6q-3/14]\), and the end condition is the interval \([C,D_*]=[u_{9/14},u_{11/14}]\). Its intersection length is
\((B-C)_+-(A-C)_+-(B-D_*)_++(A-D_*)_+\).
Each of the four positive parts is integrated independently from its single crossing to \(q_{\rm hi}=3/14\). The unperturbed crossing values in units \(1/84\) are \(12,14,14,16\), strictly between the fixed middle endpoints \(6,18\) with margin at least \(1/42\). The two equal \(q\) values come from different geometric corners, and no ordering of distinct terms is needed. The analytic crossing solves \(q=q_*+(u_{c_*}(q)-c_*)/6\) in a complex \(10^{-6}\)-disc, with displacement \(<2\cdot10^{-7}\). Integration along straight segments from each crossing gives a holomorphic continuation of the real formula; each of four term integrands has modulus \(<3\) and the segment has length \(<1\). Averaging the four sheets therefore bounds the analytic probability by 12, and the difference for \(\pm\alpha\) by 24. A Cauchy geometric tail gives a fifth-and-higher remainder \(<10^{47}\tau^5\), negligible against the outward interval (5) at literal \(\tau=10^{-80}\). Together with (2) this proves (1).

## 2. Directed observation on the diagonal-weighted roots

Let \(\mathcal A(x)=1_{215}(x)-1_{512}(x)\) with the triple centered at the indicated date, and \(d_\tau=\int\mathcal A\,dX>0\) (physical area) as in (1). Under the pulled-back classical equilibrium at the unstable Jacobian potential \(-\phi\), this mean is **exactly** \(d_\tau\): area is the SRB equilibrium of this area-preserving mixing Anosov map, uniqueness is for the Hölder potential, and the conjugacy only transports this measure. No \(O(\tau)\) comparison to flat area is used. Closed-orbit unstable multipliers of the forward and inverse maps coincide because the maps have determinant one. The [Gaussian modulus](physical_primitive_diagonal_phase_modulus_joint_20261208.md), equations (1),(4) and §3, gives the uniform pointwise bound \(|\beta_{N,m}|^2\le C e^{-S_m\phi}\) when \(N<m<2N\), with normalized periodic partition function bounded above and below. Bounded *multiplicative* comparison, not additive total variation, passes exponential exceptional estimates.

Use fixed smooth upper and lower pads for both cylinder indicators, differing only in q-strips at the three dates under \(F\) and \(F^{-1}\). Choose strip width below \(d_\tau/10^4\), or smaller to absorb the fixed finite number of cut sides. Physical area estimates of strips are exact from uniform position marginal and invariance. The means of the padded envelopes are therefore within \(d_\tau/8\) of \(d_\tau\); their fixed \(C^1\) norms are finite even though enormous. For sharp native chain cuts displaced by \(O(1/N)\), the same majorant and minorant apply eventually. The separated-time estimate of [the affine-normalizer proof, §3](physical_affine_normalizer_partner_suppression_20261202.md) applies to any deterministic set of times separated by a sufficiently large fixed \(M\), with arbitrarily small *fixed* threshold and these particular smooth functions. Its exponential tail is obtained by Gibbs cylinder domination and is uniform in the selected deterministic dates. In particular at any such set with \(u\) dates, weighted periodic probability that its average of the *sharp* marker is below \(d_\tau/2\) is \(O(e^{-c_\tau u})\). No independence at neighboring times is assumed.


### Pressure and regularity audit

[FM-006 §2](nonlinear_bracket_pressure.md) identifies the unique mixing equilibrium of \(-\phi\), with pressure zero, as actual smooth invariant area pulled back through the structural conjugacy. Thus its mean of the three-letter chirality is the exact area mean in the theorem, not an \(O(\tau)\)-approximation. Equation (4) and §3 of the diagonal comparison give a bounded *pointwise* ratio of \(|\beta_{N,m}|^2\) to \(e^{-S_m\phi}\), with diagonal normalization bounded. Use this multiplicatively on rare sets; total-variation \(o(1)\) alone would not transfer exponential tails. For \(d_\tau=P_\alpha(215)-P_\alpha(512)>0\) choose a fixed positive pad width below \(d_\tau/10^4\). Under area a position strip at any of the three dates has mass equal to its one-dimensional width. With the finite union over cut endpoints the padded upper/lower chirality means can be kept within \(d_\tau/8\); the same pad absorbs the \(O(1/N)\) chain-cut rounding for all large \(N\). Use a smooth lower envelope for the signed marker, obtained by subtracting an *upper* envelope of the reversed indicator. Its pullback through \(H\) is Hölder, not assumed Lipschitz. The proof of the separated-time estimate in affine-normalizer §3 works unchanged for this fixed Hölder test (its only regularity use is the exponentially good coding-window approximation by the Hölder coding). For any deterministic chosen times with a sufficiently large fixed separation \(M\), the coding approximation and separated Gibbs cylinders give an exponential tail for averages below \(d_\tau/2\): the pad expectation has a fixed gap at least \(3d_\tau/8\). The cylinder transfer to periodic roots uses padded disjoint cylinders, weighted lower Gibbs mass and pressure zero, not an additive equidistribution error. Constants may depend arbitrarily on the literal pin and the chosen positive threshold. This makes no numerical assertion about the startup dimension.

For direct source audit of the weak dependence step: first approximate the centered Hölder observable on \([-R_0,R_0]\) so the supremum error is less than \(d_\tau/32\). Take \(M>2R_0\) with the resulting block gaps large enough for the project’s fixed first-symbol distortion/mixing estimate \(\mathbb E\prod f_j\le (1+C\theta^{M-2R_0})^{u-1}\prod\mathbb E f_j\) for nonnegative block functions. Their centered exponential moments have \(O(t^2)\) exponents because the marks are uniformly bounded. Choose \(t>0\) small and then \(M\) sufficiently large to beat a fixed fraction of \(t d_\tau\). The project’s periodic cylinder weights are comparable below to \(e^{-S_m\phi}\), with two fixed pads, and the shared cylinder at every date would put two periodic points within the expansivity radius for all integers, making them equal. Date sets and padding are independent of the sampled root. Thus the exponentially small per-shore probability is uniform in the admissible deterministic set, including reversed order.

## 3. Boolean union with many types of reversed passages

Fix an allowed signed piecewise clock permutation \(\pi\). Greedily select dates from the at least \(\delta m\) backward interior centers, deleting those within circular distance \(M\) either of a chosen source date or of its target under \(\pi\). The permutation is injective, so each choice deletes at most \(4M+2\) candidates. Both selected time sets are \(M\)-separated, and \(u\ge\delta m/(4M+2)\). For a pair with at most \(k\) mismatches, the selected oriented triples satisfy \(\mathcal A_x(t)=-\mathcal A_y(\pi(t))\) except at at most \(3k\) selected centers, because each mismatch can spoil no more than three triple dates. Consequently the sum of the two empirical averages has modulus at most \(6k/u\). Choose \(\kappa_{\tau,\delta}\) so \(6\kappa_{\tau,\delta}(4M+2)/\delta<d_\tau\). If the pair is accepted, one of the two shores must be in the one-sided exceptional set of §2.

A fixed shore has few possible partners even if \(\pi\) permutes the pieces arbitrarily: any two partners differ in at most \(2k\) simultaneous native letters. The finite core grammar of [TRACE-800 §1](physical_native_near_code_saturation.md) uses only \(|d_t|<0.143\) on agreeing dates, and gives at most \(C\sum_{j\le2k}\binom mj 9^{14j}\) such roots by choosing a single partner as anchor, including zero displacement and four possible momentum lifts. This combinatorial argument is not limited to \(k\asymp m/\log N\); that cutoff in TRACE-800 was needed only for a later signed blank contraction, not for the degree bound here. The same applies to the opposite shore. Let \(D\) bound both graph degrees. On edges with an exceptional source, Cauchy gives
\(\sum |\beta_x\beta_y|\le D(\sum_{\rm exc}|\beta_x|^2)^{1/2}(\sum_y|\beta_y|^2)^{1/2}\).
The analogous bound handles exceptional targets. For \(\kappa_{\tau,\delta}\) small enough, the entropy bound for the degrees is smaller in exponent than the separated-time tail after its square root, so a fixed \(\pi\) has exponentially small absolute mass.

Describe \(\pi\) by the two circular partitions into at most \(r\) contiguous intervals, a permutation of their matched pieces, and \(r\) orientation signs; harmless cyclic anchor choices contribute at most \(m^2\). This gives at most \(\exp(O(r\log(2m)))\) such permutations, irrespective of matching-length constraints. With \(r\le\epsilon_{\tau,\delta}m/\log(2m)\) and sufficiently small fixed \(\epsilon_{\tau,\delta}>0\), the absolute sum over all descriptions still decays exponentially. Bounding a Boolean union by this positive overcount is valid, including periodic words and simultaneous shifted witnesses. Canonical summation changes no conclusion. The statement is not a bound for unrestricted highly mismatched or forward-only pairs, nor for a different sharp quantum projector mask.

For only a globally reversed cyclic alignment an independent shortcut predates the new marker. For target read at times \(s-t\), the bare difference sequence is that of \(v=R L^s y-x\), because \(qR=q\) and \(RL^t=L^{-t}R\). Equal physical letters force the same \(|q(L^tv)|<.143\), by the fixed near-identity structural conjugacy on each shore, with the same cut displacement bound. TRACE-800's nine-table grammar counts \(\exp(m[H(\kappa)+14\kappa\log9+o(1)])\) displacements for at most \(\kappa m\) errors. For every fixed displacement, the partner is \(L^{-s}R(x+v)\); the exact cyclic root covariance of the \(\beta\)'s is TRACE-800 §3. Apply the uniform exponential *absolute* affine-reversing bound in the earlier affine-normalizer theorem and sum over displacements and \(m\) shifts. Taking \(\kappa>0\) sufficiently small independently of \(N\) suffices. This shortcut does not yield the mixed piece theorem.


### Exact degree bound with a linear mismatch budget

For fixed \(\pi\) and fixed source choose *one* accepted target as anchor (if none, degree zero); any second accepted target is at simultaneous Hamming distance at most \(2k\) from this anchor, because the two tests use exactly the same transformed source word. Apply the same logic with \(\pi^{-1}\) for the other shore; no additional factor for choices of the anchor is needed. The grammar uses only \(|d_t|<.143\) at agreeing dates, general \(|j_t|\le4\), and the radius-five Green tail plus radius-six excision, so TRACE-800 §1 is valid for **every** \(k\) before the §2 signed projection. For \(j\) bad dates with \(j>0\), there are at most \(13j\) excised individual dates and at most \(j\) remaining intervals (including wrap). The allowed profiles on each remaining interval are exactly the nine options proved by the local \(+\,0\) rule, adjacent-sign exclusion, and their time/sign symmetries; the local inequalities never involve the number of segments. All excised digits have at most nine possibilities. The cyclic operator \(6I-S-S^{-1}\) is strictly invertible (minimum eigenvalue four), so the scalar sequence is unique once the digits are chosen; \(4p_0\equiv3d_0-d_1\) leaves at most four full displacements, including zero and possible centered half-ties. Consequently
\[
 D \le 36+4\sum_{j=1}^{2\lfloor\kappa_{\tau,\delta}m\rfloor}\binom mj 9^{14j}
    \le \exp\{m[h(2\kappa_{\tau,\delta})+28\kappa_{\tau,\delta}\log9+o(1)]\}
\]
for fixed \(0<\kappa_{\tau,\delta}<1/26\); \(h\) is binary entropy in natural logs. The implicit polynomial prefactor is harmless. Taking \(\kappa_{\tau,\delta}\) small *after* fixing the LDP \(M,c_\tau\) both ensures \(6k/u<d_\tau\) and makes this degree exponent less than half the bad-shore exponent (a strict choice such as one quarter leaves room for the cover). Cauchy on the constrained graph then pays \(D\) times the square root of the bad-shore diagonal weight. The final union over piece descriptions is a positive overcount. No restriction \(k\lesssim m/\log N\) enters this argument; that restriction in TRACE-800 belongs to its separate signed blank projection.

## 4. Optional direct quantum observable

On \(N=7^n\) the actual seven coordinate chain projections \(P_j\) commute with the physical kick by [FM-007](frozen_seven_cut_reduction.md), without discarding metaplectic coupling. The normalized sequential three-outcome probability from the maximally mixed state is \(N^{-1}\|P_c U_N P_b U_N P_a\|_{\rm F}^2\). The two-outcome probability is exactly \(N^{-1}\|P_b M_N P_a\|_{\rm F}^2=(\operatorname{rank}P_b/N)(\operatorname{rank}P_a/N)\). For three outcomes, fixed-time Egorov with smooth position pads and normalized HS approximation \(O(\sqrt\epsilon)\) of the sharp cuts give convergence to the stated physical area; the proofs require no Egorov past two times. With exact finite transpose convention \(M_N^\mathsf T=M_N\), \(A_\alpha^\mathsf T=A_{-\alpha}\), the matrix \(U_\alpha^\mathsf T=M_NK_{-\alpha}\) is conjugate by \(K_{-\alpha}\) to \(U_{-\alpha}\), and this conjugation preserves the chain projections. Thus the sequential reverse-word relation also holds at finite \(N=7^n\). This optional observable provides a direct physical interpretation of the signed three-letter comparison. It is not the absolute-square trace forming the requested plateau.


See the [independent review and receipt](../../evidence/research/20261216_native_three_letter_chirality/README.md).
