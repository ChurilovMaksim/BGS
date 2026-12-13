# A fixed-strength norm gap between the ordered turn and its full average

**BGS-TRACE-677 (physical comparison with an averaged operator).**
On the literal odd 7-power tower, put \(T=3N/7\),
\(P_N=\zeta_N^{-1}U_N^T\) with \(B_N^T=\zeta_N I\), and
\(W_N=\exp(i\tau NT Q_N)\) with the full turn average
\(Q_N=T^{-1}\sum_{j<T}B_N^j A_N B_N^{-j}\). Use the same fixed
\(\tau=10^{-80}\) in both operators. Then
\[
 \liminf_{N=7^n\to\infty}\inf_{|w|=1}\|P_N-wW_N\|_{2,\mathrm{tr}}
 \ \ge\ \left[2(a+b)-2\int_0^1|a+b e^{2\pi i t}|\,dt\right]^{1/2}
 \ >\ 0.20799,
 \qquad a=39/392,\quad b=9/392 .
\]
Here \(\|X\|_{2,\mathrm{tr}}^2=N^{-1}\operatorname{Tr}(X^*X)\).
In fact the comparison holds against **every unitary in the
commutant of the actual \(U_N\)**, not only its powers and their scalar
multiples: replace \(P_N\) by any such unitary \(V_N\). The proof below
uses only common weighted actual laws, which follow by the same
duality for every bounded function of \(V_N\), since it commutes with
\(U_N\). In the ordinary operator norm the lower bound is
\[
 2\sin(\alpha_*/2)>0.92838,
 \qquad \pi\cos\alpha_* =\alpha_*+\sin\alpha_*,
 \quad 0<\alpha_*<\pi/2.
\]

Both lower bounds hold with \(P_N,W_N\) replaced by
\(P_N^{k_N},W_N^{k_N}\) for any nonzero integer sequence
\(|k_N|\le N^A\) for any prescribed fixed \(A>0\). These clocks include
every fixed multiple of \(T\) and every prescribed polynomial time
range of such multiples. No estimate assumes that
the physical spectral law converges. The gap
is not an angular eigenvalue separation between the two operators or
a conclusion about CUE or Sine₂. The phases of the two operators need
not be aligned, and their eigenvectors need not coincide.

## Coarse sectors see the same actual eigenvalue law

Use [TRACE-676](physical_native_7power_protected_fold.md) for the exact
Weyl representation. At any fixed level \(\ell\), a projection \(R_N\)
onto a set of primitive bare character residues modulo \(7^\ell\) is a
linear combination of a fixed number of Weyl translations on the
physical torus, with uniformly bounded sum of coefficient moduli. Its
identity coefficient is \(r_N=\operatorname{tr}_N R_N\). The earlier
[uniform centered Clifford separation, §3](physical_uniform_centered_all_clifford_2026-12-04.md#3-spectral-windows-and-consequences)
gives vanishing normalized Hilbert--Schmidt projection of every
nonidentity Weyl term on the commutant of \(U_N\). Only the fixed-grid
case is needed here; it was already established in the
[October arithmetic-sector covariance theorem, §§7–8](../spectral_research/proofs/research_round2_2026_10_20/arithmetic_iterated_sector_covariance.md#8-projection-onto-the-full-spectral-commutant).
Neither of these commutant estimates is claimed as new in this note.

Writing \(\mathcal E_{U_N}\) for the orthogonal projection onto that
commutant in normalized Hilbert--Schmidt norm gives
\[
 \|\mathcal E_{U_N}(R_N)-r_N I\|_{2,\mathrm{tr}}=o(1).
\]
For \(r_N\) bounded below, the physical spectral probability with
weights \(\operatorname{tr}_N(R_N P_\lambda)/r_N\) on the spectral
projections of \(U_N\) therefore differs from the full empirical
probability by \(o(1)\) in total variation. Indeed its difference
against every test with modulus at most one is at most
\(r_N^{-1}\|\mathcal E_{U_N}(R_N)-r_N I\|_{2,\mathrm{tr}}\), by
duality against that test of \(U_N\). This holds for repeated eigenvalues
and arbitrary dimension-dependent functions of the physical unitary,
including the fold \(\lambda\mapsto\zeta_N^{-1}\lambda^T\).

There is also no loss of asymptotic precision for the full nested
protected projection. For each fixed \(L\), its difference from the
projection at level \(\min(\ell_N,L)\), for any permitted growing
level \(\ell_N\le n/2\), is a projection of normalized rank at most
\(a-a_L\) by the square-density recursion of TRACE-676. Its normalized
Hilbert--Schmidt norm is at most \(\sqrt{a-a_L}\). Apply contractivity
and then let \(L\) grow after the dimension limit. In particular, if
\(R_N\) is such a protected projection and \(r_N\) is its rank fraction,
\[
 r_N^{-1}\|(P_N-I)R_N\|_{2,\mathrm{tr}}^2
       =2-2\operatorname{Re}\operatorname{tr}_N P_N+o(1).
\]
Thus persistent near-locking of the ordered return on just that
protected fraction, without global near-locking, is impossible.
Under weak Sine₂ the left-side RMS tends to \(\sqrt2\), by
[TRACE-390](coherent_bragg_capacity.md) at the folded frequency
\(T/N=3/7\). This particular consequence is conditional; the norm gap
below is not.

## Cost on the protected and active sectors

Fix a sufficiently large level \(\ell\). Take \(R_{0,N}\) to be the orthogonal projector onto the fully stationary-free slope cylinders
of TRACE-676, and \(R_{1,N}\) onto a finite union of
the active exact square-discriminant cylinders at finite valuations.
Both are coarse, use disjoint bare characters and commute with
\(W_N\). The protected rank fraction can tend to \(a\) as \(\ell\)
grows, and the active rank fraction can tend to \(b\) by taking more
active cylinders. Write their fractions \(a_\ell,b_\ell\).
At fixed \(\ell\), \(W_N=I\) on \(R_{0,N}\), and the eigenvalue
probability of \(W_N\) on \(R_{1,N}\) tends to Haar.
For the general power \(W_N^{k_N}\), the same is true by
[TRACE-676's polynomial-power bound](physical_native_7power_protected_fold.md#polynomial-powers-on-each-active-cylinder).
The protected identity remains exact. The physical law with weight
\(R_{j,N}\) still obeys the variation comparison after the power map,
even if the integer \(k_N\) varies. Thus the same proof applies to
both powers, and it suffices to write it for the first turn.

For a phase \(w\), put \(V=\overline w P_N\).
On \(R_{1,N}\), choose a spectral basis \((v_j)\) of \(W_N\) with
eigenvalues \(t_j\), and an eigenbasis \((u_i)\) of \(V\) with
eigenvalues \(s_i\) on the whole Hilbert space. The probability
\[
 \pi_{N,w}=\frac1{\operatorname{rank}R_{1,N}}
          \sum_{i,j}|\langle u_i,v_j\rangle|^2\delta_{(s_i,t_j)}
\]
has first marginal equal to the physical law weighted by \(R_{1,N}\),
and second marginal equal to the averaged active law. The active
squared norm of \(V-W_N\) is exactly
\(b_\ell\int|s-t|^2d\pi_{N,w}\).
The protected contribution is the integral of \(a_\ell|s-1|^2\)
against the law weighted by \(R_{0,N}\). Both actual weighted laws
are within \(o(1)\) variation of the same law, uniformly in the
rotating phase \(w\). Replace the protected weight by the first
marginal of \(\pi_{N,w}\), incurring only \(o(1)\). Discarding the
nonnegative contribution of the rest of the domain, we get
\[
 \|V-W_N\|_{2,\mathrm{tr}}^2
 \ge 2(a_\ell+b_\ell)-2\int\operatorname{Re}
       [\bar s(a_\ell+b_\ell t)]\,d\pi_{N,w}-o(1)
 \ge 2(a_\ell+b_\ell)-2\int|a_\ell+b_\ell t|\,d\pi_{N,w}-o(1).
\]
The final integrand depends only on the second marginal. Its Haar
limit, followed by exhaustion of both classes, proves the claimed
phase-uniform bound. In the abstract problem retaining only these two
sector masses and their common actual eigenphase marginal, the
coupling choosing \(s=(a+bt)/|a+bt|\) gives equality in the pointwise
lower bound. It is not asserted to occur for the physical unitary.

## Ordinary operator norm

Suppose along a subsequence that a commuting unitary \(V\) and
the averaged turn (or a power with the same active Haar limit)
satisfy \(\|V-W_N\|_{\mathrm{op}}\le 2\sin(\alpha/2)\) for some
fixed \(0\le\alpha<\pi/2\). Set \(c=\cos\alpha\). For any
\(W_N\)-eigenvector \(v\) with eigenvalue \(t\), the norm bound
implies \(\operatorname{Re}(\bar t\langle v,Vv\rangle)\ge c\).
On \(R_{0,N}\), where \(t=1\), this forces the averaged real part of
\(V\) to be at least \(c\); by the common actual law, the averaged
real part on \(R_{1,N}\) is at least \(c-o(1)\).
If \(t=e^{i\theta}\), \(\theta\in[-\pi,\pi]\), the largest
\(\operatorname{Re} z\) on \(|z|\le1\) and
\(\operatorname{Re}(\bar t z)\ge\cos\alpha\) is
\(\cos((|\theta|-\alpha)_+)\): when the cap excludes 1 its
maximizer is the boundary point nearest 1 on the circle. Averaging at
the active Haar limit gives
\[
 \cos\alpha\le\frac{1}{\pi}
  \left(\alpha+\int_{\alpha}^{\pi}\cos(\theta-\alpha)\,d\theta\right)
 =\frac{\alpha+\sin\alpha}{\pi}.
\]
The left minus right is strictly decreasing on \([0,\pi/2]\)
and changes sign there. Thus \(\alpha\ge\alpha_*\). This proof
also accepts any scalar phase of the commuting unitary and handles
degenerate physical spectra.

For the numeric threshold, set \(q=b/a=3/13<1\). Multiplying the
two uniformly absolutely convergent binomial series and integrating
gives
\[
 \int_0^1|a+b e^{2\pi i t}|\,dt
    =a\sum_{k=0}^\infty {1/2\choose k}^2 q^{2k}.
\]
Consecutive squared terms have ratio at most \(q^2\), so a rational
partial sum and geometric tail certify the strict bound above. No
unmarked Heisenberg trace or two-point limit is estimated in the proof.
