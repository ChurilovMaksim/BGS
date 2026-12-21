# An independent geometric proof of a finite fixed-map separation at \(N=41^{33}\)

**Proposition.** For the original zero-character family \(U_N=e^{iN\tau A_N}M_N\) at \(\tau=10^{-80}\) and \(N=41^{33}\), the complete canonical statistic
\[
 V_N=\sum_{m\in\mathbb Z}16(1-4|m/N-3/2|)_+^2|\operatorname{tr}_N U_N^m|^2
\]
is strictly greater than \(2.6715>8/3\). The bound is finite. It does not imply a subsequence inequality or a non-CUE limit.

An earlier stronger finite lower bound in [TRACE-834](physical_native_41_n33_full_four_clock_form_factor.md) uses special-clock trace floors. The argument below uses its operator comparisons and the [common diagonal certificate](physical_native_41_n33_common_diagonal_certificate.md), not any such trace floor.

Throughout \(p=41\), \(T=5p^{32}\), \(D=N/T=41/5\). Matrices have normalized trace and Schatten norms unless an unnormalized norm is specified. The bare eigenphases unfold to \(Dj\bmod N\) with source ranks \(d_j=8\sum_{a=0}^{32}1_{p^a\mid j}+1_{j=0}\). This follows from the bare dilation orbit counts. Write \(f_N(u)=N^{-1}\sum_{m\in\mathbb Z}w(m/N)e^{2\pi i m u/N}\). Then \(V_N=N^{-1}\sum_{i,b}f_N(x_i-x_b)\); the second factor \(N^{-1}\) is already in \(f_N\), not in front of the defining trace sum. The rank sum normalized by \(N\) equals one, and summing the overlaps of the nested congruences gives \(\sum_j d_j^2/N<8.4\).

## Part I. Transport and the positive frozen comparison



### Common-seam transport

Use the n33 J100 path and removal of inherited offsite correction in TRACE-834, whose input bounds come from true one-step normalized nuclear/HS comparison of unitary generators before taking any trace: the energy numerator is \(e_{\rm pre}=.02060/13+.015785/12\). Norm Duhamel and the common-seam estimates therefore compare physical U (up to conjugation) to \(\mu_q e^{i(D_q+A+O)/T}\) with normalized nuclear distance at most \(e_{\rm pre}/T\), with notation \(A=V_0+B_0\), \(O=V_{\rm off}\). See the [appended short p-adic certificate](physical_native_41_n33_wide_to_short_padic_certificate.md), which gives the estimates using norm integrals; the published scalar time normalization is not used as a substitute for matching.

As in [TRACE-813, Section 6](physical_native_41_n33_full_M_orbit_local_trace.md), the angular matching follows from the one-step norm. For the short interpolation \(H_t=D_q+A+tO+(1-t^2)Q\), formula (9) in [TRACE-834](physical_native_41_n33_full_four_clock_form_factor.md) is valid for any smooth scalar spectral probe \(g\): its test matrix is \(g'(H_t)\), commuting with \(H_t\). The commutator identity is purely algebraic. See also Sections B–C of the [short-transfer certificate](physical_native_41_n33_short_transfer_certificate.md) for the contraction bounds on the selected source. In particular with \(\|g'\|_\infty\le1\), the source rows certified for arbitrary block contractions retain the same normalized energy costs without the factor \(k\) from a Fourier test \(g(x)=e^{ikx}\). One can equivalently subtract from \(H'_t\) the commutators \([G_t,H_t]\) representing the high outputs, integrate the time-dependent skew gauge, and bound the remaining normalized nuclear error: the tested-commutator argument suffices for W1, avoiding a claim of any better unitary norm than required here.

Do not reuse the four-clock-specific caustic refund in (10). Instead use [its actual absolute coarea/caustic bound](physical_native_41_n33_common_diagonal_certificate.md), §§F–G: the dominant contribution to \(\|Q_c\|_1\) is at most \(.81\kappa H_{100}/(\pi p)\), the mixed contribution \(<.0000500\), plus the charged negligible rare strips. The \(2tQ_c\) integral has factor one. The complete \(Q,S_2\) source, independently of clock, is at most
\[
4(.000213568)\bigl(2(.160)/3+2.159/4+8(.018131)/15\bigr).
\]
The remaining strict rows after subtracting the already paid inherited-offsite row have normalized energy \((.079979-.015785)/12\), and a safe extra \(10^{-6}\) energy covers the projection exceptions. Taking \(\kappa<.056467\), \(H_{100}<5.188\), \(\pi>3.14\), their sum is \(e_{\rm short}<.007805\) (direct evaluation .00780415 using exact fractional terms). Smooth approximation and Kantorovich–Rubinstein, or ordered Hermitian eigenvalue velocities after the commutator represents a conjugation, give W1 of the real Stark energies \(H_1\) and \(H_0\) at most \(e_{\rm short}\).

Thus in unfolded units the original angles admit a matching to the explicitly defined **onsite regular comparator** \(S_{\rm reg}=D_q+A+Q\) with
\[
 W_{\mathrm{micro}}(U,S_{\rm reg})
    \le D_0\left(e_{\rm pre}/4+e_{\rm short}/(2\pi)\right)<.01614,
 \qquad D_0=41/5 .
\]
The pretrace gets unitary quarter norm in turns (TRACE-813 §6), the latter ordered Hermitian transport gets \(1/(2\pi)\) turns per energy unit. This is a genuine angle transport implication, not a Pell-clock estimate, and is stronger than the original first-return angular route for this onsite comparator.


The normalized angular first-leg square is bounded by
\[
  \|\alpha\|_{2,1/N}\le \frac{D}{2\pi}(\|V_0+B_0\|_2+\|Q\|_2)
    <\frac{D}{2\pi}(.160+.018131)<.233.
\]
We apply Hoffman–Wielandt within each bare block, where the unwrapped center is \(2\pi j\). The ordered matching to the dominant onsite block has squared error less than \(((D/(2\pi))(.020851+.007293+.018131))^2<.00366\), since \(\|V_0-B_d\|_2^2=\kappa(6603188/4000^2-.405)\). For the common seam, both trace-free costs are bounded by nonnegative functions of the seam. The pretrace and short-test constants used above are upper bounds for the *averages* of those nonnegative functions. Pick a seam minimizing their weighted sum *before* composing the two matchings. On this seam, the short-test bound applies simultaneously to every Lipschitz probe, because the estimate is by test-independent norm integrals; it is not an interchange of a supremum and an average. Use the actual finite \(W_1\) optimal coupling between the multisets, with multiplicities labeled. By the Birkhoff theorem an optimum can be chosen to be a permutation. This yields a single composed matching for all tags and budgets used below.

**First empty block E.** Take physical residues \(E=\{1,2,3,9,11,13,14,16,18,24,25,26,29,30,32,33,35,36,38,39\}\) mod 41, the 20 primitive empty onsite classes of the dominant ±7 contribution \(B_{\rm d}\); in each cell \(d_j=8\), and all eight dominant eigenvalues are its bare center. There is no shifted complement in these source cells. Arrays in the read-only exact finite replay (adapted from the exact H100 whole-Q Coarea/Schur source) give directed upper bounds
\[
 \|(V_0-B_{\rm d})P_E\|_2^2<.000224303,\quad
 \|QP_E\|_2^2<.000141372,\quad
 \|QP_E \text{ restricted to }(V_0-B_{\rm d})\text{ possible port pairs}\|_2<.00779 .
\]
For the last quantity one simply includes that exact regular Q Gram-entry bound only on the symmetrized possible onsite port pairs appearing in the residual raw root table. Orthogonality of raw-mark groups in the \((V_0-B_{\rm d})\) norm uses the same primitive Cartan coset and norm-mod-p grouping as Common Diagonal §G: different groups are exactly orthogonal under the coarse source projector; inside groups apply triangle and the exact coarse stationary root-count mass. In Q, output mode zero is block-diagonal, and exceptional seam masks on whole fixed-energy blocks are contractions. The existing final replays still pass with the extra directed tests.

Cauchy only on the possible port overlap bounds the combined squared norm by \(e^2+q^2+2e q_{\rm overlap}\). Then charge \(\|B_0\|_2<.007293\) once by triangle. Using \(e<.014977\), \(\sqrt{.000224303+.000141372+2(.014977)(.00779)}<.024476\), the E unfolding RMS² of the dominant-to-regular onsite match is
\[
 (D/(2\pi))^2(.024476+.007293)^2<.001721 .
\]
This transfers using cellwise ordered Hermitian eigenvalues of these block-diagonal operators; it is a genuine Hilbert-space norm inequality, no signed approximate phase sum is substituted.

**Additional good cells R.** Take physical coarse residues \(\{6,7,17,22,34,0\}\) (four Bessel + one singular + old). The same preprocessed exact coarea/port-rank script, with this disjoint coarse mask and symmetric port-pair support, gives
\[
 \|(V_0-B_{\rm d})P_R\|_2^2<.000074451,\quad
 \|QP_R\|_2^2<.000084323,\quad
 \|QP_R \text{ on residual port pairs}\|_2<.004980 .
\]
For r=0, any h=0 residual root has discriminant \(K^2\ne0 \pmod p\) (K unit), so simple old port support is the appropriate support there; using the two-string-index key prevents falsely matching an exceptional macro label to a regular scalar entry. The script's actual outward displays .000074450334083257, .000084322174021449 and .0049792134091306275 all pass those exact fractional cuts. With B0 cap as above, this gives R unfolding residual RMS² \(<.000898\). For Bessel/singular r, there are at least 6 exact zero-shift directions and only 2 other tags; in old except five deepest there are \(d_j-4\) exact zero directions and 4 shifted, by the known dominant onsite rank block. Retain all these zeros and discard entire five deepest cells from the lower proof, as their total cell energy is nonnegative.

**Common movement budget and exact water fill.** Write physical permutation motion from \(S_{\rm reg}\) as signed \(\beta_i\), and compare \(S_{\rm reg}\) to the dominant zero directions by the onsite ordered matching. The same chosen seam supplies both. Put \(W_E=N^{-1}\sum_{i\in E}|\beta_i|\) and \(W_R=N^{-1}\sum_{i\in R,\ \text{zero tags}}|\beta_i|\), so \(W_E+W_R<.01614\). Count total tags normalized by N, not by each group. A group's real zero-field is bounded below using \(1-\cos z\le\inf_{u,v\ge0,\;u+v\ge|z|}(\tfrac12u^2+.93v)\). For R subtract the absolute magnitude of its shifted portion, at most its number of shifted tags; E has no such complement. Define \(a(t)=2\pi_{\rm up}^2t^2\), \(b(t)=.93\cdot2\pi_{\rm up}t\), \(\pi_{\rm up}=3.141593\). Cauchy over each cohort family yields pointwise full same-source integral lower proportional to
\[
 \frac{(m_E-.001721\,a(t)-b(t)W_E)_+^2}{c_E}
 +\frac{(m_R-.000898\,a(t)-b(t)W_R)_+^2}{c_R},
\]
with \(m_E=800/1681,c_E=100/1681\) and \(m_R=141/1681-1285/N,c_R=30/1681-5/N\). The precise R mean follows from the exact high-source fraction at p dividing r: mean rank \(16.2\) conditional on an old phase, including singleton and finite tail cancellation; its zero-minus-shifted baseline is \(d_j-8\). The removed deepest groups have \(d_j=265\), hence subtract \(5(265-8)=1285\) normalized labels. Other source cells contribute nonnegatively to the full group-field sum and are discarded.

For \(f_E=m_E-.001721 a-b(t)W_E\) and \(f_R=m_R-.000898 a-b(t)W_R\), removing W from E and adding it to R changes the objective at rate \(2b(t)[(f_E)_+/c_E-(f_R)_+/c_R]\). Uniformly for \(t\in[5/4,7/4]\), \(f_E/c_E\) even at all W and \(t=7/4\) exceeds 3.4767, while \(f_R/c_R\) at zero W and \(t=5/4\) is below 3.1481. Therefore the exact worst allocation is all .01614 to E, ZERO to R, simultaneously at all clocks. There is no double use of the movement budget; a proof treating E and R separately with full cost in both would miss this reserve.

### Capped cosine bound

For \(z\ge0\), \(1-\cos z\) is at most \(H(z)=\inf_{u,v\ge0,\;u+v\ge z}(\frac12u^2+.93v)\), i.e. \(z^2/2\) up to .93, then \(.93z-.93^2/2\). The first inequality is elementary. For the linear range up to 3, the only possible interior minimum of the difference from \(1-\cos z\) is at \(z_\ast=\pi-\arcsin(.93)>1.94\); \(\sin(1.94)>.93\) follows already from alternating through the seventh power, and \(\sqrt{1-.93^2}<.368\). The minimum difference is at least \(.93(1.94)-.93^2/2-1-.368=.00375>0\). For \(z\ge3\) the linear value exceeds 2. Thus for \(\omega=2\pi t\),
\[
 1-\cos(\omega\delta_i)\le \tfrac12\omega^2 a_i^2 + .93\omega b_i .
\]

### Slow envelope identity

For \(t=m/N\) and actual unfolded phases \(x_i=Dj(i)+u_i\bmod N\), set \(S_j(t)=\sum_{i:j(i)=j}e^{2\pi i t u_i}\) and \(V_{\rm ss}=N^{-2}\sum_m w(m/N)\sum_j|S_j(m/N)|^2\). This is the complete same-source contribution, including the off-diagonal terms and all diagonal labels.


Define
\[
 a(z)=\int_{-1/4}^{1/4}16(1-4|t|)^2 e^{2\pi itz}\,dt
     =\frac{64}{\pi^2z^2}\left(1-\operatorname{sinc}\frac{\pi z}{2}\right)
\]
for \(z\ne0\), \(a(0)=8/3\), \(\operatorname{sinc}(y)=\sin(y)/y\). Then \(f(z)=a(z)\cos(3\pi z)\). The properly periodized envelope is **antiperiodic**
\[
 a_N(z)=\sum_{\ell\in\mathbb Z}(-1)^\ell a(z+\ell N)
       =\frac1N\sum_{m\in\mathbb Z}w(m/N)e^{2\pi i(m/N-3/2)z}.
\]
The Poisson identity follows from the translate \(3N/2\) being half-integer and the absolutely summable \(a\)-series. Both expressions are real even by symmetry of the clock grid; the finite formula is valid at ALL \(z\), also when \(\cos(3\pi z)=0\). Since \(N\) is odd, \(f_N(z)=a_N(z)\cos(3\pi z)\) is genuinely periodic. Define \(\phi_N(z)=a_N(z)/c\), \(c=a_N(0)>0\). This division is by a fixed positive scalar, not by a cosine.

For each ordered different-source pair let \(q=j(i)-j(b)\), choose its centered integer source representative, and let \(\eta=u_i-u_b\) in the compatible lifted matching. Define its *signed* nonlinear slow-envelope remainder
\[
 r_N(q,\eta)=\cos(3\pi(Dq+\eta))\left\{a_N(Dq+\eta)-a_N(Dq)\phi_N(\eta)\right\},
 \qquad R_N=N^{-1}\sum_{j(i)\ne j(b)}r_N(q,\eta).
\]
This is periodic in the consistent source and phase lifts. It captures the actual \(\beta\) shifts and all near-collisions, with no first-order sign asserted. There is no cutoff of the actual kernel in this identity.

Put \(S_j(t)=\sum_{i:j(i)=j}e^{2\pi itu_i}\). The pair expression subtracted from \(f_N(Dq+\eta)\) is exactly the same canonical window average of
\[
 a_N(Dq)e^{3\pi iDq} S_j(t)\overline{S_k(t)}
\]
after taking the real part. This is the reason for using \(\phi_N(\eta)\), not replacing it by 1. Its lattice multiplier acts on the FULL per-cell field at every clock and charges the positive same-source energy directly; no uncontrolled evaluation of the field at the center frequency is needed.

### Exact off-source lattice multiplier

For \(x\in[0,1)\), let \(B_2(x)=x^2-x+1/6,\ B_3(x)=x^3-\tfrac32x^2+\tfrac12x\). The unaliased multiplier of the off-diagonal envelope, with a harmless shift of frequency from \(e^{3\pi iDq}\), is
\[
 A_0(x)=2\sum_{q\ge1}a(Dq)\cos(2\pi xq)
 =\frac{128}{D^2}B_2(x)
 -\frac{256}{3D^3}\left[B_3(\{1/20+x\})+B_3(\{1/20-x\})\right].
\]
Indeed \(\sin(\pi Dq/2)=\sin(2\pi q/20)\), and the absolutely convergent Bernoulli identities \(\sum\cos(2\pi qx)/q^2=\pi^2 B_2(x)\), \(\sum\sin(2\pi qx)/q^3=(2\pi^3/3)B_3(x)\) follow by integrating the Fourier series of \(B_2\) or two integrations by parts. On \([1/20,19/20]\) the multiplier is a convex quadratic symmetric about \(1/2\), with quadratic coefficient \(128/D^2-(256/(3D^3))(.3)>0\). On \([0,1/20]\) its derivative is \((128/D^2)(2x-1)+(256/(3D^3))(5.4x)<0\); the right interval follows by symmetry. Thus the rational minimum is
\[
 m_*=-\frac{32}{3D^2}+\frac{264}{125D^3}
    =-\frac{800}{5043}+\frac{264}{68921}=-.15480526012874646\ldots .
\]
On the finite T-circulant the actual full multiplier uses the frequency shift \(3D/2\bmod1\); \(x=1/2\) belongs to this grid since \(T,N\) are odd and \(3DT=3N\). Keep the exact diagonal-alias correction: removing the entire actual \(j=k\) element subtracts \(\sum_{\ell\ne0}(-1)^\ell a(\ell N)\) from \(A_0\). Its absolute value is less than \(32/N^2\), by the explicit \(a\) envelope and \(\sum_{\ell\ge1}\ell^{-2}=\pi^2/6\). Hence for the exact canonical normalization,
\[
 V_N\ge\left(1+\frac{m_*-32/N^2}{c}\right)V_{\rm ss}+R_N.
\tag{E}
\]
Finite diagonal \(c=8/3-32/(3N^2)+8/N^3\) because \(N\equiv1\bmod4\). Using the known \(V_{\rm ss}>3.28023455\), exact fractional arithmetic gives
\[
 \left(1+\frac{m_*-32/N^2}{c}\right)3.28023455-\frac83>.42314.
\]
The accompanying argument uses the full positive lattice form rather than just this minimum multiplier.

### Coarse dual tests and worst allocation

Let \(M=I+K_{\rm off}/c\) be the Hermitian positive quadratic model on complex source cell fields with normalized scalar product \(N^{-1}\sum_j\overline{X_j}Y_j\). Here \(K_{\rm off}(j,k)=a_N(D(j-k))e^{-3\pi iD(j-k)}\) off \(j=k\). After reindexing the Fourier modes, it has exact multipliers \(1+(A_0(3D/2-\ell/T)-\mathrm{diag\_alias})/c\). Replace each multiplier by the smaller
\[
 \widetilde \mu_\ell=1+\tfrac38 A_0(3D/2-\ell/T)-10^{-20}>0 .
\]
This follows from the same directed alias \(32/N^2\), the explicit finite \(c\), and \(|A_0|<1\). Their difference is negligible relative to \(10^{-20}\); this is an ordered positive comparison. It is not a substitution for the actual phases.

Let \(e_E,e_R\) be the source indicators of the previously verified \(E=\{1,2,3,9,11,13,14,16,18,24,25,26,29,30,32,33,35,36,38,39\}\) and \(R=\{0,6,7,17,22,34\}\) residues modulo 41. Denote \(c_E=100/1681,\ c_R=30/1681\) (the second cardinality now includes the five deepest sources). Only 41 Fourier modes enter the real inverse Gram of these two masks:
\[
 G_{AB}=\Re\langle e_A,\widetilde M^{-1}e_B\rangle_N
 =\frac{1}{D p^2}\sum_{h=0}^{p-1}
 \frac{\sum_{r\in A,\,s\in B}\cos(2\pi h(r-s)/p)}
 {1+\frac38 A_0(3D/2-h/p)-10^{-20}}.
\]
Exact directed Taylor/Machin evaluation below gives \(G_{EE}<.060390,\ G_{RR}<.017956,\ G_{ER}<.000229\). Central displayed values are .06038934828684, .01795579846894, .00022811233367.

At each positive band \(t=m/N\), the preceding native phase lower estimates give \(\Re\langle e_E,S(t)\rangle_N\ge f_E(t)\), \(\Re\langle e_R,S(t)\rangle_N\ge f_R(t)\), where
\[
 f_E=\frac{800}{1681}-.001721\,2\pi_u^2t^2-.93\,2\pi_u t W_E,\quad
 f_R=\frac{141}{1681}-\frac{2610}{N}-.000898\,2\pi_u^2t^2-.93\,2\pi_u t W_R
\]
with \(W_E+W_R\le .01614,\ \pi_u=3.141593\). The extra \(1325/N\) in \(f_R\) charges the possible negative real part of ALL labels in the five deepest cells to restore the full periodic mask; the earlier \(1285/N\) was already in the smaller cohort count. The other R cells retain their earlier phase bounds without changing any source label. The weights \(W_E,W_R\) come from one common transport, as before.

For \(x,y\ge0\), complete the square in the exact positive quadratic form:
\[
 \langle S,M S\rangle_N\ge 2x f_E+2y f_R-\left(x^2 G_{EE}+2xyG_{ER}+y^2G_{RR}\right).
\]
Choose \(x=.983(f_E)_+/c_E,\ y=.978(f_R)_+/c_R\). Substituting the Gram upper caps gives \(P=A_E(f_E)_+^2+A_R(f_R)_+^2-2X(f_E)_+(f_R)_+\), positive coefficients \(A_E,A_R,X\) as in the replay. One can use the full movement budget when minimizing: increasing \(W_E\) while holding \(W_R\) fixed decreases this bound, since \(A_Ef_E>X(f_R)_+\) uniformly (checked directly with \(f_E>.20,\ f_R<.057,\ A_E>16,\ X<1\)). Now put \(W_E=.01614-W_R\). When \(f_R>0\), the derivative in \(W_R\) equals \(2(.93\,2\pi_u t)[(A_E+X)f_E-(A_R+X)f_R]\), and the bracket even using \(f_E(t=7/4,W_R=0)\) and \(f_R(t=5/4,W_R=0)\) is \(>.3279667169\). Once \(f_R\le0\), only \(A_E f_E^2\) contributes and the objective still increases in \(W_R\). Thus the minimum is again at all movement spent in E, not an uncontrolled use of the same W in both masks.

## Part II.1. Good tags, actual transport, verified onset of static outlier tail

Let \(p=41,T=5p^{32},D=41/5,\ DT=N\); bare centers \(Dj\) have ranks \(d_j=8\sum_{a=0}^{32}{\bf1}_{p^a\mid j}+{\bf1}_{j=0}\). Fix the single genuine same-seam matching, with actual phase \(x_i=Dj(i)+\alpha_i+\beta_i\bmod N\), \(\|\alpha\|_2<.233,\ \|\beta\|_1<.01614\), normalized by \(N\). The onsite regular matrix is \(D_q+V_0+B_0+Q\) on this same seam, with unwrapped energy \(D_q\). The choice of \(\alpha\)-tags within a bare phase is ordered from the literal dominant onsite \(B\) to \(V_0+B_0+Q\) there. This ordered choice is compatible with the independent assignment of actual angle via \(\beta\).

Write the literal hop-zero \(V_0=V_0^{\rm simple}+V_{0,\mathrm{fold}}^{\rm dom}+V_{0,\mathrm{fold}}^{\rm res}\). The primitive \(r\)-class for a fold is \(r=-K_a/4\bmod p\) with \(K_a=29(\ell^2-2b^2)\bmod p\), supported on one corresponding disc mod \(p^2\) by Common Diagonal (B.4). The two dominant coefficients .45 are the literal \((0,\pm7)\). Their simple onsite contribution has norm at most \(2w_0=.9\sqrt{D\kappa}\), \(\kappa=(N\tau)^2T<.056467\); the latter bound includes both diagonal and off-diagonal Bessel classes. The simple remaining 30 rails have operator norm \(<.102750\) from the exact entry row bound `E regular operator cap` in the common-diagonal regular Gram replay. The actual fully regular short \(Q\) has operator norm \(<.062543\) (row maximum .062542188899 printed by [whole \(Q\) source J100 replay](https://github.com/ChurilovMaksim/BGS/blob/main/computations/verification/replay_native_J100_whole_Q_source_homological_cost_20261218.js)). Here \(\|\cdot\|_\infty\) really is operator norm, not normalized HS; the symmetric row cap on regular port entries entails it by Schur. The no-fixed-coordinate assertions about the simple spectrum are used only outside \(p^3\mid j\) (the exceptional five deepest phases are already discarded). Thus the spectrum of the unfolded \(V_0^{\rm simple}+Q\) outside these high cells lies in \([-1.018,1.018]\).

At physical \(r=34\), the dominant fold connects two opposite ports (Common Diagonal §C, \(z=-1\notin\mathcal H\)). It has zero trace and inertia at most \((1,1)\); no other simple dominant branch is present in this singular class. At each supported mod-\(p^2\) source, remove the \(r_+\) largest and \(r_-\) smallest regular onsite eigenvalue tags, with \(r_+,r_-\) its positive and negative inertia. These are exactly the positions of the dominant comparator's nonzero singular offsets in the ordered matching, because the two opposite-port fold eigenvalues are \(\pm b_j\) and its others are zero. Number of removed tags divided by \(N\) is \(<2/(Dp^2)<.000146\). By finite-rank Hermitian interlacing, after these removals, each remaining positive excess above \(1.018\) is bounded by the corresponding positively indexed eigenvalue excess of \(V_0^{\rm simple}+Q+B_0+V_{0,\mathrm{fold}}^{\rm res}\); each negative excess below \(-1.018\) is bounded by the oppositely indexed negative excess there. Within each sign indices are injective, and the two types of nonzero excess correspond to disjoint eigenvalues. The sum of both squares requires NO factor of two. By Hoffman–Wielandt, comparison against the bounded simple+Q matrix bounds this sum by the quadratic norm of \(B_0+V_{0,\mathrm{fold}}^{\rm res}\).

The residual fold term has an improved exact HS estimate: different singular coarse residue groups have disjoint source support (and are hop zero); only within a residue group use triangle over raw coefficients. For one rail, squared normalized mass at that coarse residue is at most \(\kappa/p\) by one root in Common Diagonal (B.4), including old ranks. The sum of squares of the residual group amplitude sums is \(<.015538\), from the exact 32-rail roster (computed in the guard, full group weight centers approximately .010,.0025,.0025,.005,.0502494,.005,.0502494,.005,.1004988,.010,.010). Thus \(\|V_{0,\mathrm{fold}}^{\rm res}\|_2 \le \sqrt{\kappa(.015538)/p}\). Together with \(B_0\)'s \(.007293\) HS cap and unfolding factor \(D/(2\pi)\), this proves
\[
 \frac1N\sum_{\text{remaining tags}} r_i^2<.000243,\qquad
 r_i=(|\alpha_i|-1.018)_+ .
\tag{G1}
\]
This is a risk bound on literal onsite shifts, not on the approximate proxy spectrum's shifts alone.

We now call a tag **static-bad** if \(p^3\mid j(i)\), if it was one of the removed dominant-fold extreme tags, or if \(|\alpha_i|>2.35\). Count these disjointly in that order. The normalized mass \(m_s<.000341\): old-high sources have \((32.2)/(Dp^3)+1/N<.0000571\), removed dominant fold \(<.000146\), remaining static threshold uses \(.000243/(2.35-1.018)^2\). Call a tag **dynamic-bad** if not static-bad and \(|\beta_i|>2.2\). All others are good, source rank at most 24, and \(|u_i|=|\alpha_i+\beta_i|\le4.55\). Put \(s_i=(|\beta_i|-.274)_+\), \(B=N^{-1}\sum s_i\), and write \(B_G,B_D,B_S\) for the corresponding sums over good, dynamic-bad and static-bad tags. They are nonnegative and **disjoint**, \(B=B_G+B_D+B_S\); dynamic-bad mass \(m_d\le B_D/1.926\).

One more onset bound used for the bulk: \(\|\alpha\|_{1,N^{-1}}<.154\). Indeed in the literal dominant \(B\), 15 ordinary and the old class have altogether 64 offsets of absolute length \(b=(D/(2\pi))w_0<.4\) per 41-centered group, except the five deepest cells. Bessel classes have 8 offsets bounded by \(.8|\cos\theta|\); their conditional mean absolute cosine \(<.707109\) by Cauchy and the exact nontrivial high strip grid variance \(1/2\) (Common Diagonal §C high phase enumeration; zero frequency exception \(\le p^{-13}\)). The isolated singular contribution in mean is bounded by the coarse \(2/(Dp)\) rank and the quadratic bound \((D/(2\pi))^2(.9)^2\kappa/p\). Bound the five deepest phase contributions by Cauchy (loss negligible; the \(.154\) guard has >.0005 room). Finally use the first-leg comparator error \(\|\alpha-b_{\rm ordered}\|_2<\sqrt{.00366}\) from the ordered comparison in Part I. The guarded sum excluding that negligible old correction is <.153465819.

## Part II.2. Positive-band lower for good phase fields and the motion refund

Let \(V(G)\) and \(V(Bad)\) be canonical quadratic energies using their exact actual phase labels (normalization \(N\), NOT group size); each is nonnegative. Put \(S_j(t)=\sum_{i\text{ good}, j(i)=j} e^{2\pi i t u_i}\), all cells including omitted high cells given their actual retained (possibly empty) fields. Apply the exact slow-envelope factorization above: the complete same-source plus frozen comparison is the same \(M\)-quadratic form on \(S_j(t)\) at each clock, integrated with \(N^{-1}w(m/N)\). The positive-definite approximate lattice \(M\), coarse 41-mode inverse Gram and masks E and R are unchanged; no source mask is applied to the symbol. Any omissions affect only the test lower bounds.

For every zero-offset dominant tag in the original \(E/R\) cohort, retained or omitted, the real-part loss bound
\[
 1-\cos(\omega(\alpha^{\rm zero}_i+\beta_i))
 \le \tfrac12\omega^2|\alpha^{\rm zero}_i|^2
       +.93\omega\min(|\beta_i|,.274),\qquad \omega=2\pi t
\]
follows from the earlier scalar Huber-cosine bound and the trivial cosine loss at most 2, because \(.93\omega(.274)>2\) on the band. If the zero-offset label is removed by \(|\alpha_i|>2.35\), the new loss of replacing its field by zero is 1, which is already covered by its first-leg quadratic charge (here exactly \(\alpha_i^{\rm zero}=\alpha_i\)). If removed by \(|\beta_i|>2.2\), the same loss 1 is covered by the capped movement charge. Omitted originally shifted labels do not worsen the bound that subtracts the number of ALL shifted labels once. Dominant-fold and high-source removals affect R only (not E), and cost an extra \((.000146+.0000571)<.000204\) in its normalized real floor: each removed zero label can decrease its lower baseline by at most 1; subtracting a whole original label is safe. Explicitly replace \(f_R\) in the exact coarse dual above by \(f_R-.000204\); this includes the earlier 2610/N restoring charge and does not subtract cosine losses again.

The movement charges in this part replace the earlier uncapped \(W_E,W_R\). For \(A=E,R\), let
\[
  W_A^{\mathrm{cap}}=\frac1N\sum_{i\text{ in the original zero-tag cohort of }A}
                \min(|\beta_i|,.274).
\]
This includes removed zero tags if their loss was paid in the corresponding mask estimate above. The cohorts are disjoint, and \(W_E^{\mathrm{cap}}+W_R^{\mathrm{cap}}\le .01614-B\) because the capped sum on all labels equals the uncapped sum minus \(B\). In the identical two-mask dual lower, the pointwise minimum still spends the entire remaining budget on E, as verified by the derivative bracket and the nonnegative clipped R test. The exact rational polynomial lower at \(B=0\) is \(>3.21856187601764\). Increasing \(B\) raises \(f_E\) by \(b(t)B,\ b(t)=.93\cdot2\pi_u t\) with \(\pi_u=3.141593\); the dual derivative is \(2b(t)[A_E f_E-Xf_R]\). At base maximum movement the normalized sum over all clocks already exceeds 127, by using the endpoint lower \(f_E(7/4)\), upper \(f_R(5/4)\), lower \(b(5/4)\) and finite mass \(c\); increasing \(f_E\) only improves that lower. Thus good complete frozen+same-source energy is \(>3.2185+127B\).

## Part II.3. Clip the slow envelope, and charge only actual contractions with the refund

Define \(a(z)=\frac{64}{\pi^2z^2}(1-\operatorname{sinc}(\pi z/2))\), \(a(0)=8/3\), and its antiperiodic sum \(a_N\), \(\phi_N=a_N/c\), as above (no division by a vanishing cosine). For an original source difference \(q\ne0\) centered in the interval of length \(T\), put \(d=D|q|\), and take the compatible actual phase difference \(z=Dq+u_i-u_b\bmod N\). For good pairs the exact previously omitted term is
\[
 \frac1N\sum_{\rm cross}\cos(3\pi z)\,[a_N(z)-a_N(Dq)\phi_N(u_i-u_b)].
\]
Replace the first \(a_N(z)\) by the antiperiodization of \(u\mapsto a(\max\{|u|,d-3\})\), keeping the frozen term **unchanged**. The difference is supported on actual gap contraction \(|z_*|<d-3\), \(z_*\) a shortest lift. It has signed coefficient \(\cos(3\pi z_*)[a(|z_*|)-a(d-3)]\) exactly, including angular wrap: the clipped radius is \(<N/2\), so at most one alias has been changed. Both signs from changing lift by \(N\) cancel. Moreover \(a\) decreases on \([0,\infty)\): for \(u\le2\) differentiate the positive Fourier cosine integral (sine nonnegative on the support); for \(u\ge2\) use the explicit derivative and \(6/(\pi u)<1\). This establishes nonnegative envelope gain without asserting a sign for its cosine.

For retained good source labels, \(|z_*|\ge d-|u_i-u_b|\ge d-9.1\), from the circular triangle inequality. Bound the maximum derivative of \(a\) on that interval by
\[
 L_1=1.048,\quad L_2=.05,\quad L_q=.142|q|^{-3}+.018|q|^{-4}\ (|q|\ge3).
\]
For \(q=1\), the Fourier derivative bound \((8/3)(\pi/8)<1.048\) suffices because the first absolute moment of the normalized squared tent is \(1/16\). For q=2 use the directly guarded \(|a'|<.05\) above 7.3. For q>=3, \(d-9.1\ge(8.2-9.1/3)|q|\) and explicit \(a'\) yields the listed rational constants. The absolute contraction cost is bounded by \(L_q(|u_i-u_b|-3)_+\) per ordered pair. By \(r_i,s_i\) and \(\varepsilon=3-2(1.018+.274)=.416\), that positive part is at most \((r_i+r_b)^2/(4\varepsilon)+s_i+s_b\). For good ranks upper bound \(d_j\le8+8{\bf1}_{p\mid j}+8{\bf1}_{p^2\mid j}\), hence \(\sup_j\sum_{q\ne0}d_{j-q}^{\rm good}L_q<35\) by progression sums. It follows that the signed contraction subtotal is bounded below by
\[
 -35(.000243)/.416-70B_G .
\]
This is where (G1) controls the actual static large shifts, and the dynamic contribution is paid by the separate good-tag part of the cosine refund.

## Part II.4. Bound the full smooth clipped bulk, including ordinary near-source pairs

Here \(\eta=u_i-u_b\), \(d=D|q|\), and write
\[
 g_d(x)=\left|a(\max\{|d+x|,d-3\})-a(d)\frac{a(x)}{8/3}\right|.
\]
For negative \(Dq\) reverse \(x\) (same estimates). The supplied directed scalar replay verifies, for all real x,
\[
 g_d(x)\le\gamma_1(q)|x|+\gamma_2(q)x^2,\qquad
 |g_d(x)-g_d(y)|\le \Lambda(q)|x-y|,
\]
with q absolute and
\[
\begin{array}{c|ccc}
 &\gamma_1&\gamma_2&\Lambda\\
1&.033861&.024&.100\\
2&.00403&.005&.0144\\
q\ge3&.037q^{-3}
  &.0125q^{-2}+.0137q^{-3}+.0145q^{-4}+.0014q^{-5}
  &.039q^{-2}+.0522q^{-3}+.0047q^{-4}.
\end{array}
\]
For q>=2 the elementary Taylor comparison uses \(|\max(|d+x|,d-3)-d|\le |x|\) and the uniform derivative/hessian above \(d-3\), plus \(1-a(x)/a(0)\le(\pi^2/80)x^2\). For q1 this is sufficient on \(|x|\le1\) (use \(\sup_{[7.2,9.2]}|a''|<.0245\)). At \(1\le|x|\le3\), the grid gap for the upper quadratic is \(>.0054266\) and its Lipschitz bound is .3; the nearest grid distance .005 suffices. For \(|x|\ge3\), \(g_d(x)\le a(5.2)+a(8.2)<.307\), below the quadratic at 3. All explicit derivative caps and Taylor tails are replayed. At good \(|\eta|\le9.1\), the actual antiperiodizations and the continuum \(g_d\) comparison cost \(<1000/N^2\) per pair by \(|Dq+\eta|\le N/2+9.1\); allow \(3000/N\) total for every suppressed alias below.

Consider first cross pairs with **both sources not divisible by \(p^2\)** (ranks at most 16). Put \(H_\gamma(j)=\sum_{q\ne0}d_{j-q}^{\rm good,low}\gamma(q)\le16\sum_{q\ge1}\gamma(q)+8 h_{\gamma,1}(j)\), using the 8 uniform plus 8 old layer, and \(h_{\gamma,1}\) the progression sum. The Lipschitz step contributes \(2\|H_\Lambda\|_\infty(.01614)\) for all β changes. The linear static step contributes \(32\sum_{q\ge1}\gamma_1(q)(.154)+16\|h_{\gamma_1,1}\|_2(.233)\).
For clarity, the progression estimates used here are as follows. If \(\gamma(s)=\sum_{\ell}g_\ell s^{-\ell}\) with \(g_\ell\ge0\), \(\ell>1\), put \(h_{\gamma,a}(r)=\sum_{q\ne0,\ q\equiv r\bmod p^a}\gamma(|q|)\). With \(L=p^a\), the non-nearest copies are bounded by
\[
 C_\gamma(L)=\sum_{\ell}g_\ell
            \left(2^{\ell+1}+\frac{2^\ell}{\ell-1}\right)L^{-\ell}.
\]
This follows from the first term plus integral bound for the positive decreasing tail of \((k-1/2)^{-\ell}\) on each side. Thus the supremum of \(h_{\gamma,a}\) is at most \(\gamma(1)+C_\gamma(L)\); by the squared sum of the nearest values, Minkowski and the conditional mean rank bound \(8a+9\) for each residue,
\[
 \|h_{\gamma,a}\|_{2,d/N}\le
 \sqrt{\frac{8a+9}{DL}}
 \left[\bigl(2\sum_{q\ge1}\gamma(q)^2\bigr)^{1/2}+\sqrt{L}C_\gamma(L)\right].
\]
The conditional mean follows by summing the rank formula over one fixed residue modulo \(L\). The low sector uses \(a=1\) only. For the weighted squared displacement, each individual raw mark has \(V_0\) norm squared in one coarse residue bounded by \(2\kappa/p\) by the unit-leading quadratic root count in (B.4). Triangle over the marks, of total weight less than 1.151, implies \(\|V_0 P_r^{(p)}\|_2^2\le2\kappa(1.151)^2/p\). Apply this per residue to the \(h_{\gamma_2,1}\) weights, and to the constant part of the weight use \(\|V_0\|_2<.152707\). The additional \(B_0+Q\) term costs at most \(.025424\sqrt{\|H_{\gamma_2}\|_\infty}\) by triangle before squaring and unfolding. The replay evaluates the positive integer sums up to 128 and bounds the rest by the monotone integral.

For the static quadratic step, use the convolution form:
\[
 \frac1N\sum_{\rm low\ cross}\gamma_2(q)(\alpha_i-\alpha_b)^2
 \le 2\langle H_{\gamma_2},\alpha^2\rangle
 +4\left(\sum_{q\ge1}\gamma_2(q)\right)\frac1N\sum_j A_j^2,\qquad
 A_j=\sum_{i\text{ good low},j(i)=j}\alpha_i.
\]
Indeed the exact cross term is \(-2 N^{-1}\langle A, \gamma_2*A\rangle\); its lattice norm is at most \(2\sum_{q\ge1}\gamma_2(q)\) by absolute convolution. For the weighted angular square, use the actual block \(\alpha\), weighting \(V_0\) by \(H_{\gamma_2}\) with the exact level-p modal coarea \(2\kappa(1.151)^2/p\) per residue; include \(B_0+Q\) by HS norm \(.025424\). The guard computes the squared weighted norm; it does not substitute approximated phase directions.

For the \(A_j\) term, the **complete dominant proto static trace** is supported only in the two diagonal Bessel residues (each cell trace magnitude at most 1.6). Dominant simple ordinary, singular opposite-port, off-diagonal Bessel, and old ordinary blocks have trace zero. The primary fold removed extreme proto tags are the two opposite offsets and leave trace zero, so ignore them BEFORE bounding further deletion. The other dominant proto offsets on low cells have absolute value \(\le.8\). The residual onsite \(\alpha-b_{\rm ordered}\) again has squared RMS \(<.00366\), so
\[
 \|A\|_{2,1/N}\le
 \sqrt{2(1.6)^2/(Dp)}+\sqrt{16(.00366)}
 +\sqrt{16(.8)^2 (m_s+m_d)}.
\]
Use \((x+y)^2\le 1.1x^2+11y^2\), with \(m_d\le B_D/1.926\); the covariance penalty contributes its fixed part quoted below plus \(<9B_D\). This explicitly handles broken symmetry after removing some other proto tags.

For the remaining smooth pairs, where a source is divisible by \(p^2\), charge the clipped envelope directly. \(\sup_x g_d(x)\le a(d-3)+a(d)\), bounded by .307 for q1, .059 for q2 and \(.23/q^2\) for q>=3. Deep source mass \(m_{H2}<.001756\) even with full bare ranks. For each ordered difference \(q\) with \(p\nmid q\), pair mass of one or more deep source is \(\le16m_{H2}\) since the other rank is 8; with \(p\mid q\) but not \(p^2\), the bound is \(32m_{H2}\) since the other rank is 16. For \(p^2\mid q\) use total rank autocorrelation at most \(8.4\) by the rank autocorrelation formula (also follows from its exact normalized squared rank sum). Summing both directions yields fixed clipped-deep error \(<.025687\). This avoids a large rare-rank worst-case drift coefficient.

## Part II.5. Restore all removed actual phases and conclude the independent finite inequality

For any actual phase \(x\), bound the total **negative** potential from all good phases by <97. Uniform-eight layer: the two nearest bracketing source centers can contribute at most \(16(8/3)\), since \(|f_N|\le c<8/3\). Other centers are at actual shortest distance at least \(nD-4.55\), \(n\ge1\) on each side (the finite circular endpoints only delete copies). \(a(D-4.55)<.573\), and for \(n\ge2\), \(a(nD-4.55)\le.196/n^2\), by the explicit \(a\) envelope and \(D-4.55/2=5.925\). Uniform other cost \(<16(.573+.196(.645))\). Each of the two extra 8-rank layers is sparser with center spacing \(Dp^\ell,\ell=1,2\); take one nearest source exact \(8(8/3)\) envelope and bound others by \(8(2\cdot7)(1.645)/(Dp^\ell/2-4.55)^2\) via the \(7/u^2\) envelope beyond their gap. Aliases contribute \(\le256/N\) per phase after centering. The summed numerical cap is \(<96.531<97\). This is a true potential bound after all good labels selection, with no density extrapolation.

Therefore \(V_N\ge V(G)-194(m_s+m_d)\): the bad–bad complete canonical energy is nonnegative and is dropped, rather than individually bounding its potentially crowded negative lobes. This costs \(<.066154+101B_D\). Total numerical constants from the kernel replay, using outward rounded displays, are:
- clipped low linear \(<.241303\), weighted angular square part \(<.072137\), covariance fixed part \(<.026153\), low bulk β \(<.095067\);
- clipped deep \(<.025687\), contraction static \(<.020445\), restore static bad \(<.066154\).
The exact positive upper sum including aliases is \(<.546943<.547\). Remaining costs are \(70B_G+(101+9)B_D\), versus the increase \(127(B_G+B_D+B_S)\) in the good dual certificate. They are absorbed with nonnegative remainder by disjoint allocation; no phase or cross pair is omitted. Consequently
\[
 \boxed{V_N > 3.2185-.547 = 2.6715 > 8/3.}
\]
This is a strict original finite n33 full statistic lower bound by a different proof. The established harmonic lower bound remains stronger numerically. No infinite subsequence and no limit is inferred.



## Verification and scope

The directed JavaScript replays ([matcher](../../computations/verification/replay_native_n33_geometric_matcher.cjs), [matched_ports](../../computations/verification/replay_native_n33_geometric_matched_ports.cjs), [dual](../../computations/verification/replay_native_n33_geometric_dual.cjs), and [scalar](../../computations/verification/replay_native_n33_geometric_scalar.cjs)) check the common-seam and masked-port scalars, the coarse dual and the clipped kernel bounds. They verify the finite arithmetic, not the structural estimates in isolation. The complete proof requires the operator inputs cited above. No spectral matrix is diagonalized by these scripts. In particular, no asymptotic conclusion is attached to these checks.
