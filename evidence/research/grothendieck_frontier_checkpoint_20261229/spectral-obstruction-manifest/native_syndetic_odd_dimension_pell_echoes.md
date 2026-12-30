# Syndetic physical dimension echoes from the odd Pell quadrature, and the exact action obstruction to their continuation

No physical clock is randomized or kick strength changed in the first theorem. Put \(\lambda=3+2\sqrt2\), \((1+\sqrt2)^m=h_m+v_m\sqrt2\), \(\tau=10^{-80}\), \(Q=h_{207}\), \(\eta=\tau Q\), \(b=1650797/4000000\). There is a **single syndetic set of odd dimensions \(N\)** on which, for every sufficiently large member, the four genuine zero-character ordinary traces obey simultaneously
\[
  |\operatorname{Tr}U_N^m|>h_m[1-\eta^2 m b-.001],
   \qquad m=9,23,69,207.                                            \tag{1}
\]
In particular \(|\operatorname{Tr}U_N^{207}|>3.16\cdot10^{78}\) in unbounded physical dimensions, not merely at the single large dimension \(h_{207}=8580979595478143954656616202175343242743343779428011232600606964941898988567007\). The set has positive lower natural density among odd dimensions, although no useful density or gap-size constant is asserted. The lower bound is for the *unscaled* trace at the four specified fixed times; it is not a failure of normalized trace decay or a microscopic pair limit. By the radial inequality (3) of the companion discriminant note with \(r=\exp(-2\log N/N)\), on the same set \(D_N>4.8\cdot10^{154}\) eventually. This is an absolute discriminant **deficit**, not its value per particle.

**The all-period structural alternative.** For every odd \(m\), let \(z\) index the rooted period-\(m\) points of the bare map and their hyperbolic continuations. Write \(\Delta_z(t)=A_z(t)-A_z(0)\) for their *classical* return action deformations in turns, with continuous real lifts along the real strength \(t\), and \(\Delta_z(0)=0\). Common choices of scalar action do not affect balanced sums. For the actual \(t=\tau\), at each odd \(m\) at least one of the following holds:
* On odd dimensions of positive lower density the full physical trace can come, in modulus, arbitrarily close from below to \(2h_m^2[\lambda(1+\rho)]^{-m/2}\) or exceed it, where \(\rho=1000|t|\). Precisely, for each fixed \(\varepsilon>0\) the trace exceeds this lower bound minus \(\varepsilon\) on a syndetic odd set.
* There is a balanced integer vector \((k_z)\) with
\[
       4h_m\sum_z k_z\Delta_z(\tau)\in\mathbb Z\setminus4\mathbb Z .             \tag{2}
\]
The two alternatives need not be exclusive. This is a genuine signed, exact arithmetic obstruction (quarter or half in this normalization), not mere near-degeneracy of quantum gaps. Furthermore for **all but countably many real strengths** \(0<|t|\le10^{-12}\) the first alternative holds at *every* odd \(m\), even simultaneously on a suitable syndetic set for each finite list of odd clocks. In that family, the iterated envelope \(\liminf_{m\to\infty,\ m\ {\rm odd}}m^{-1}\log\limsup_{N\to\infty,\ N\ {\rm odd}}|\operatorname{Tr}U_N(t)^m|\) is at least \(\tfrac12\log(\lambda/(1+\rho))\). Equivalently, one can realize the exponential lower bound for arbitrarily slowly growing odd clocks along a suitable sparse dimension subsequence; no relation \(m\asymp N\) follows. The generic conclusion is **not** asserted to hold for the prescribed algebraic strength, for which (1) is unconditional and (2) remains an obstruction for other periods. Nor does an arbitrary fixed multiple of \(2h_m\) perform the refocusing: it is essential that the sampled dimensions stay odd.

## 1. Fixed-date stationary phase and the four Pell parity classes

Use the physical odd-\(N\) trace formula at symbol \(1\), proved by the native four-branch theorem in the source *Isolating one classical orbit in a difference of two genuine unweighted quantum traces*, §3, and the common Maslov calculation in *Full relative periodic action from odd spectra*, paragraph on the cyclic negative-definite Hessian. For real \(t\) in the tiny interval above their proof applies verbatim (the shift of the \(p\)-dependent coefficient by \(q\mapsto q+1/2\) must be retained, and the bounded derivative and strict twist estimates hold uniformly throughout this interval by FM-001). For each fixed \(m\),
\[
 \operatorname{Tr} U_N(t)^m=c_{m,N}\sum_z e(NA_z(t)) w_z(t)+O_{m,t}(N^{-1}),\quad
 w_z(t)=|\det(I-DF_t^m(z_t))|^{-1/2},\quad |c_{m,N}|=1,              \tag{3}
\]
where \(e(x)=e^{2\pi ix}\); all leading amplitudes are positive. As always the packet convention can invert the map and conjugate all phases consistently. No constant in the stationary-phase remainder is needed at the reference dimension \(Q\): (3) is used only when the *sampled* \(N\to\infty\).

Take the bare inverse cat \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\). For odd \(m\),
\[
 L^m-I=2h_m B_m,\quad B_m=\begin{pmatrix}h_m&-2v_m\\-v_m&h_m\end{pmatrix},\quad
 \det B_m=-1 .
\]
Thus the full set of fixed points is \(z=a/(2h_m)\) with both integer coordinates modulo \(2h_m\); all weights are \(1/(2h_m)\). In the symmetric connection gauge of TRACE765 §B, multiplication under deck displacement \(n\) has twist \((-1)^{N n_1 n_2}\) and symplectic phase \(e(\pm N\sigma(n,z)/2)\). The bare linear pullback has no base-dependent extra phase: it preserves the symmetric connection one-form, and \(L\equiv I\bmod2\) preserves the semicharacter. One global scalar is harmless. Taking \(n=(L^m-I)z=B_m a\), we obtain, up to complex conjugation convention, the bare unit multiplier at the **reference** \(h_m\)
\[
 \chi(a)=(-1)^{n_1n_2} i^{\pm v_m(a_1^2-2a_2^2)}.                   \tag{4}
\]
This distinction matters even though the inverse convention has no effect on the estimate. Indeed \(n_1\equiv a_1,\ n_2\equiv a_1+a_2\bmod2\), and \(h_m,v_m\) are odd. In order \((0,0),(0,1),(1,0),(1,1)\) of the coordinate parities, the four slots are \(1,-1,\zeta,\zeta\) for the *same* \(\zeta\in\{i,-i\}\). A common phase of course rotates this table as a whole. Multiplication of the reference dimension by any odd integer raises the four entries to the same odd power and retains this structure. The same derivation shows why a congruence modulo \(4h_m\) fixes all relative bare action phases. For \(m\mid207\) in (1), \(h_m\mid Q\) with odd quotient: expand \(((1+\sqrt2)^m)^{207/m}\), or use the odd Chebyshev polynomial for the norm-minus-one pair. Thus at reference \(Q\) the modulus of the **bare sum of all \(4h_m^2\) weighted terms** is \(h_m\), not \(2h_m\).

## 2. A quadratic, not linear, physical action estimate at the reference dimension

For this paragraph \(t=\tau\), \(m\in\{9,23,69,207\}\). By the implicit function theorem the locally marked fixed points vary smoothly along the entire tiny parameter interval (hyperbolicity and structural stability identify their labels). Differentiating the closed critical action, all critical-coordinate derivatives cancel; the Hamilton–Jacobi derivative at each step is \(g/(2\pi)\) at the outgoing position and momentum. Hence it is the sum of \(m\) such evaluations divided by \(2\pi\), with consistent sign. The orbit remains uniformly \(O(t)\) from its bare itinerary **at every date**. For explicit constants use FM-001 §3.1: on the forward map the conjugacy shift solves the bounded hyperbolic Green equation with inverse norm \(<3\) and forcing at most \(7\cdot400\, |t|/(2\pi)\), giving displacement \(<2000|t|\) for all points. The inverse dynamics has the same conjugacy. With \(\|\nabla g\|_\infty<400\) and torus lifts chosen continuously, integrating the derivative gives
\[
 2\pi Q\Delta_z(\tau)=\pm\eta S_mg(z)+O_{\rm abs}(10^6Qm\tau^2),
 \qquad S_mg(z)=\sum_{j=0}^{m-1}g(L^jz),
                                                               \tag{5}
\]
where \(O_{\rm abs}(x)\) has magnitude at most \(x\). A possible common phase is discarded throughout. For weights, in the eigenbasis of the bare map each derivative is a product of the bare diagonal step and a perturbation of identity of norm at most \(\rho=1000|t|\), by \(\|DX_g\|\le3000\), the \(\sqrt2\) condition number and the \(1/(2\pi)\) time normalization. A product of \(m\) such steps differs from the bare product by at most \(\lambda^m((1+\rho)^m-1)\) in norm. Its trace error is at most twice that. Since \(4h_m^2=\lambda^m(1-\lambda^{-m})^2\), \(m\le207\) yields \(|2h_m w_z(\tau)-1|\le 10^4m\tau\). No uncontrolled long-time Taylor expansion of a physical propagator is used here.

The arithmetic mean of \(S_mg\) on **each** of the four parity cosets of the finite grid is zero: every one of the true 32 nonconstant frequencies there is nonzero modulo \(h_m\) (all these \(h_m>9\)); each \(L^j\) preserves that coset, since \(L\equiv I\bmod2\). Consequently the constant and linear terms in the reference phase expansion have exactly the bare value and zero correction. On the full grid the exact second moment is
\[
 (4h_m^2)^{-1}\sum_z (S_mg(z))^2 = m b .                              \tag{6}
\]
This can be checked in 32 modes without traversing the grid: apply the raw Fourier coefficient formula of TRACE125 multiplied by \((-1)^{k\ell}\), then iterate the transposed cat on frequencies modulo **\(2h_m\)**. In each of the four periods the inner sums at lags \(0,1,m-1\) are respectively \(66033/160000,-7/2000000,-7/2000000\). At every other lag the two 32-element supports are disjoint. The forward transpose or its inverse enumerates the same cyclic lags. The companion finite verifier executes precisely these full-grid operations. Affine sign convention and numerical roundoff cannot silently remove a parity sector.

Apply \(|e^{iu}-1-iu|\le u^2/2\). Formulae (4)–(6) and \(|e^{iu}-e^{iv}|\le|u-v|\) give
\[
 \left|\sum_z e(Q A_z(\tau)) w_z(\tau)\right|
 \ge h_m\,[1-\eta^2 m b -2\cdot10^4m\tau-2\cdot10^6 Qm\tau^2].
\]
The factor 2 here pays for the **full** absolute sum \(2h_m\); the quadratic inequality's \(1/2\) cancels it in the main error. This gives slack greater than \(.0009h_m\) relative to (1). At \(m=207\), \(\eta^2mb<.62904\).

For every finite real vector \(x\), returns \(k\) of \(kx\pmod1\) to an arbitrarily small neighbourhood of zero are syndetic: translates of that neighbourhood along the forward orbit cover the compact subgroup closure; extract a finite subcover and use translation. Apply this to the joint vector of twice every \(A_z(\tau)\), for all four periods, and let \(N=Q+2k\). Then \(e(NA_z(\tau))\) comes uniformly as close as required to \(e(QA_z(\tau))\); all sums are finite. Use (3) at sufficiently large \(N\) in this set. This proves (1), with a single native dimension varying, not a separately tunable twist or test on each periodic point.

## 3. Exact nonrefocusing obstruction and the all-period family theorem

At general odd \(m\), the four bare phase slots at reference \(h_m\) still satisfy (4). The positive weights of the \(2h_m^2\) points in the imaginary slots have the same phase, and the real slots cannot cancel their projection in that direction at exact refocusing. Since the cycle derivative has positive expanding eigenvalue \(\Lambda_z>1\) by the preserved oriented hyperbolic cones, \(\sqrt{|\det(I-DF^m)|}=\sqrt{\Lambda_z}-1/\sqrt{\Lambda_z}\le[\lambda(1+\rho)]^{m/2}\). This yields the claimed common lower bound using only half the points; it avoids a false uniform comparison of all period-\(m\) weights for unbounded \(m\).

Use dimensions \(N=h_m+4h_m k\) which fix the bare phases. Remove one reference point's common deformation from all \(\Delta_z\), giving the vector \(d=(\Delta_z-\Delta_{z_*})\). The possibility of approaching zero with \(Nd\bmod1\) is precisely \(-h_m d\in \overline{\mathbb Z(4h_m d)}\). If it holds, the arbitrarily accurate returns are relatively dense in \(k\) by the compact rotation argument, and (3) proves the first alternative. If it fails, a torus character vanishes on the closed subgroup but not at the target, yielding exactly (2) on restoring the balancing coefficient. For self-containment the character separation follows by averaging trigonometric polynomials over subgroup Haar measure: these averages retain just annihilating characters and approximate every continuous function on the compact quotient. Distinct cosets must be separated. This argument includes rational torsion and does not presume independence of even or odd action samples.

For each fixed finite collection of odd periods and each fixed balanced integer combination of its labeled deformations (balanced within each period), the latter is real analytic in the small strength: the analytic Hamiltonian flow, invertible periodic critical Hessians, and the marked continuation supply local analytic lifts throughout. It vanishes at zero. Therefore it can equal any specified nonzero rational only on a countable set; an identically zero combination is not an exception. Taking the countable union over all such data leaves at most countably many exceptional strengths. For every remaining strength use \(Q_0=\mathrm{lcm}(h_{m_1},\ldots,h_{m_j})\), odd, in place of \(h_m\), and impose the single progression \(N\equiv Q_0\bmod4Q_0\). The same separation proves simultaneous refocusing of all relative deformations; each bare imaginary half is retained because \(Q_0/h_m\) is odd. The exponential rate follows from \(h_m=(\lambda^{m/2}-\lambda^{-m/2})/2\). There is no quantified uniformity of (3) for an arbitrary imposed \(m(N)\); a diagonal selection may always take \(N\) far beyond a chosen time-dependent threshold. This result identifies a fundamental obstruction to extrapolating finite fixed-dimensional spectral statistics to uniform trace bounds or to Heisenberg-scale physics. It does not evaluate the original canonical signed \(-4/3\).
