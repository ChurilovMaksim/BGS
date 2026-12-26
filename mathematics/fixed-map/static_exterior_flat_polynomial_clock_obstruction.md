# A static-exterior information obstruction with flat eigenvectors and polynomial-clock mixing

**Registry:** BGS-TRACE-1557.

**Status and boundary.** Nonnative comparison on \(N=41^n\). This obstructs evaluation of the static endpoint/trace from information used in TRACE-1548, not the literal map. TRACE-1511 uses a logarithmic-root cluster and a Haar basis to obstruct logarithmic mixed-Weyl and higher-tensor monitored tests; TRACE-1219 preserves the exact native pressure prefix on its low-energy side. The present comparison instead has **identically flat one-copy eigenbasis overlap, the same basis on both sides, a vanishing centered kick-diagonal compression uniformly through a polynomial clock corridor, power-law aggregate arc escape, and an explicitly controlled static pseudodeterminant deficit**. No implication about those different higher-tensor or native-prefix hypotheses is claimed. Its high and low sequences are norm-close. An exact flat-transition chirp example is given afterward.

Use the canonical squared tent \(w(t)=16(1-4|t-3/2|)_+^2\) and \(V_N(U)=\sum_{m>0}w(m/N)|N^{-1}\operatorname{Tr}U^m|^2\).

## The paired polynomial-clock obstruction

Fix \(0<\beta<1\). Put \(M=41^{\lfloor\beta n\rfloor}\), \(s=N/M\) and \(\delta=N^{-10}\). There are two simple, projectively phase-independent unitary sequences \(U_-,U_+\), in a common coordinate space and with the same Fourier eigenbasis, with
\[
\begin{gathered}
\|U_--U_+\|_{\rm op}\le C/M,\qquad
|\langle e_i,\varphi_j\rangle|^2=1/N,\\
\max_{1\le h<M}\max_{ij}|\langle e_i,U_\pm^h e_j\rangle|^2
  \le C\log N/N,\\
\max_{1\le h<M}\left\|P_\pm(h)-\frac{\boldsymbol1\boldsymbol1^*}{N}\right\|_{\rm op}
  \le C\sqrt{\log N/N},\qquad
P_\pm(h)_{ij}=|\langle e_i,U_\pm^h e_j\rangle|^2 .
\end{gathered}\tag{1}
\]
Every coordinate spectral measure \(\sigma_i\) is the same empirical phase measure within its sequence and satisfies, uniformly over circular arcs \(J\),
\[
\sigma_i(J)\le C(|J|+M^{-1}),\qquad
N^{-1}\operatorname{Tr}P_\pm(h)\le h^2\delta^2\quad(1\le h<M).\tag{2}
\]
Consequently the weighted adjoint spectral arc nonconcentration and even a centered diagonal norm gap tending to one hold in both comparisons. The canonical statistics nevertheless satisfy
\[
V_N(U_-)=O(N^2\delta)=o(1),\qquad
V_N(U_+)=(8/3)s+O(1)\longrightarrow+\infty. \tag{3}
\]
For \(D_N(U)=N\log N-\log|\operatorname{Disc}U|\) they satisfy
\[
0\le D_N(U_-)=O(N^3\delta)=o(1),\qquad
D_N(U_+)/N\ge c_\beta s\log N. \tag{4}
\]
Thus even these strengthened one-copy inputs cannot evaluate the entire canonical static exterior statistic or its pseudodeterminant deficit.

**Proof.** Index the two multisets by \((b,a)\), \(0\le b<M,\ 0\le a<s\). Their angles, before perturbation, are \(2\pi(bs+a)/N\) for the minus sequence and \(2\pi b/M\) for the plus sequence. In each choose an angular perturbation of absolute value \(<\delta\) avoiding every nonzero integer projective relation modulo \(2\pi\). This is possible in the open phase box since its forbidden set is a countable union of proper affine hyperplanes. In particular all phases in each multiset are distinct. Denote the two labeled lists of eigenvalues by \((\lambda_j^\pm)_{j\in\mathbb Z/N}\).

Let \(F\) be the unitary discrete Fourier matrix and choose a common permutation \(\pi\) of the labels. Put \(U_\pm=F\,\operatorname{diag}(\lambda_{\pi(j)}^\pm)\,F^*\). Matched angles differ by at most \(2\pi/M+2\delta\), proving norm closeness for every choice of \(\pi\). The coordinate spectral measures and all stationary eigenbasis overlaps are exactly as asserted, independently of \(\pi\).

To show that a single deterministic permutation satisfies (1), initially sample \(\pi\) uniformly. For either list put
\[
\mu_h=N^{-1}\sum_j\lambda_j^h,\quad
u_b(h)=N^{-1}\sum_j\lambda_{\pi(j)}^h e^{2\pi i bj/N},\quad
a_l(h)=N^{-1}\sum_j\lambda_{\pi(j)}^h\overline{\lambda_{\pi(j+l)}^h}.
\]
The two unperturbed normalized traces vanish for \(1\le h<M\), hence \(|\mu_h|\le h\delta\). For \(b\ne0\), \(\mathbb E u_b(h)=0\), while \(u_0(h)=\mu_h\). For \(l\ne0\), the two labels in each summand of \(a_l\) are distinct uniformly sampled labels, so
\[
\mathbb E a_l(h)=\frac{N^2|\mu_h|^2-N}{N(N-1)}=O(1/N),
\]
uniformly in the prescribed corridor.

Swapping two images of a permutation changes \(u_b\) by at most \(4/N\), and changes \(a_l\) by at most \(8/N\): only the at most four summands whose indices or shifted indices are swapped can change, and each summand changes by at most two. The elementary martingale estimate for permutations with a transposition bound \(c_N\) is
\[
\Pr(|f-\mathbb E f|>t)\le4\exp[-t^2/(4Nc_N^2)] \tag{5}
\]
for a complex-valued \(f\). To see it, reveal the images one at a time. Conditional completion sets given any two choices for the next image are in bijection by swapping these images; the already exposed images are unchanged. Thus their conditional means of either real component differ by at most \(c_N\); each Doob increment of that component is at most \(c_N\) in absolute value. Apply the real Azuma bound to both signs of both components with threshold \(t/\sqrt2\).

There are at most \(4N^2\) quantities to check for both lists and all \(1\le h<M\). Taking \(t=64\sqrt{\log N/N}\) and \(c_N=8/N\) in (5) gives failure probability \(O(N^{-14})\). Therefore a common deterministic permutation exists for every sufficiently large tower level. Entries of \(U^h\) are \(u_{i-j}(h)\); the stochastic matrix \(P(h)\) is circulant. Its eigenvalues on the Fourier labels \(l\) are the exact correlations \(a_l(h)\) (or their conjugates depending on convention), by finite Fourier orthogonality. Since circulants are normal and \(a_0=1\), the simultaneous estimates just proved give (1).

The plus list is clustered at the \(M\)-clock centers separated by \(2\pi/M\), and the minus list at the \(N\)-clock centers separated by \(2\pi/N\), before perturbation. Counting the centers in an arc enlarged by \(\delta\) on both sides gives the first assertion of (2). Moreover all diagonal entries of \(U^h\) equal \(\mu_h\), so \(N^{-1}\operatorname{Tr}P(h)=|\mu_h|^2\). These properties imply exactly the type of trace-visible information used by TRACE-1380/1548: the centered kick-diagonal adjoint spectral measure is the sum of the \(N\) coordinate convolutions minus the scalar atom, so its mass on an arc \(J\) is at most \(CN(|J|+M^{-1})\). The uniform arc bound is stronger than the logarithmic input. The centered one-step compression's norm tends to zero, its maximum transition entry is \(O(\log N/N)\), and collective compactness follows already from its vanishing norm off the scalar. Centered stationary compression is identically zero because the simple spectrum has flat overlap matrix \(H=\boldsymbol1\boldsymbol1^*/N\).

For every \(m\) in the canonical band, perturbing the eigenangles changes the normalized trace by at most \(m\delta\) and its squared modulus by at most \(2m\delta\). The total error in \(V_N\) is \(O(N^2\delta)\). Before perturbation, for the minus sequence the normalized trace is zero at all clocks of that band because no multiple of \(N\) lies there. For the plus sequence it is one exactly at multiples of \(M\), zero elsewhere. Therefore its canonical sum is \(\sum_{k\ge1}w(k/s)\). Since \(w\) is compactly supported and Lipschitz, the Riemann sum differs from \(s\int_0^\infty w(t)\,dt\) by \(O(1)\), and this integral is \(8/3\). This proves (3).

For the minus discriminant every unperturbed pair distance is at least \(c/N\); perturbing the angles changes each logarithmic factor by \(O(N\delta)\). There are \(O(N^2)\) factors and the clock discriminant is \(N^N\), so \(D_N(U_-)=O(N^3\delta)\). Its nonnegativity follows also from the Vandermonde Hadamard bound.

For the plus discriminant, the cross-cluster product before perturbation is \(M^{Ms^2}\), the \(M\)-clock discriminant raised to the \(s^2\)-power. Each cross-cluster distance is at least \(c/M\), so perturbing all phases changes its log by at most \(O(N^2 M\delta)\). Within each cluster all pair distances are at most \(2\delta\); there are \(Ms(s-1)/2\) such unordered pairs. Consequently
\[
\frac1N\log|\operatorname{Disc}U_+|
 \le s\log M+(s-1)\log(2\delta)+O(NM\delta).
\]
Since \(\log M\le\beta\log N\) and \(\delta=N^{-10}\), this proves (4).

Finally, form the centered kick-diagonal compression \(A\) and static exterior \(W=D+C(I-A)^{-1}B\) for each comparison, with carrier \(1\), exactly as in TRACE-1548. Its proof applies by (1)–(2) and gives the entire signed-band transfer with error \(O(1/\log N)\) (in fact better with the power-law arc input). Thus (3) transfers to the exterior. The scalar excluded from \(\operatorname{Ad} U\) costs \(O(1/N)\). The flat stationary compression makes the exact endpoint ratio particularly simple:
\[
\det'(I-W)=|\operatorname{Disc}U_\pm|/\det(I-A).
\]
The logarithm of \(|\det(I-A)|\) is \(O(\log N)\), since \(|\operatorname{Tr}A|\le N\max_{ij}P(1)_{ij}+1=O(\log N)\), \(\|A\|_{\rm HS}^2\le N\max P(1)_{ij}=O(\log N)\), and \(\|A\|_{\rm op}=o(1)\). Hence the normalized static deficit differs from the physical comparator deficit by \(O(\log N/N)\). It tends to zero for the minus sequence and diverges for the plus sequence. This is a joint obstruction to both proposed evaluation routes, not simply a repeat of the comparison identity. \(\square\)

## Exact-flat transition arithmetic example

For an independent elementary construction on the same odd tower, initially take \(\lambda_j=e^{2\pi i j^2/N}\), \(U^{\rm chirp}=F\operatorname{diag}(\lambda_j)F^*\). Completing a square (2 is invertible modulo \(N\)) shows every entry of \(U^{\rm chirp}\) has magnitude \(1/\sqrt N\). Indeed, for integer \(m\),
\[
\left|N^{-1}\sum_j e^{2\pi i mj^2/N}\right|^2
=\frac{\gcd(m,N)}{N}, \tag{6}
\]
by changing \((j,k)\) in the squared sum to \((j-k,j+k)\); the inner sum in the second coordinate is zero unless \(m(j-k)=0\bmod N\), when it equals \(N\). Completing a square gives the same result for a linear term at \(m=1\). Thus the one-step transition is **exactly** uniform, and the Fourier eigenbasis remains flat. The canonical energy can be computed without any heuristic. For \(p=41\) and \(k=1,\ldots,n\), clocks of valuation \(n-k\) give the subtotal
\[
p^{-k}\sum_{\substack{a\ge1\\p\nmid a}}w(a/p^k)
=(1-p^{-1})\int_0^\infty w +O(p^{-k}),
\]
by the two Riemann sums at meshes \(p^{-k}\) and \(p^{-(k-1)}\). Multiples of \(N\) do not contribute. Hence
\[
V_N(U^{\rm chirp})=(8/3)(40/41)n+O(1).
\]
The exact degeneracy can again be removed by independent generic angular perturbations \(<\delta=N^{-10}\), changing \(V_N\) by \(O(N^2\delta)\), retaining a flat Fourier eigenbasis and giving one-step centered compression norm at most \(2\delta\) by the unitary adjoint telescope. Its maximum stochastic entry is at most \((N^{-1/2}+\delta)^2\).

Short-clock diagonal returns are bounded by \(h/N+2h\delta\) by (6). The empirical arc estimate is even power-law: for \(H=\lfloor N^{1/3}\rfloor\) the positive Fejer kernel of degree \(H-1\) is at least \(cH\) on the arc of radius \(1/H\) around its center. Its integral against the empirical measure at any translate is at most \(1+2\sum_{h<H}|\mu_h|\le1+C H^{3/2}/\sqrt N+C H^2\delta=O(1)\), using \(\gcd(h,N)\le h\). Cover arbitrary arcs to get \(C(|J|+N^{-1/3})\). Thus even a nearly perfectly uniform one-step transition and these stronger arc-return estimates are compatible with divergence. This construction requires neither a Haar eigenbasis choice nor permutation concentration.

**Scope:** none of these are native quantized cat maps. Their role is specifically to show that even dramatically stronger one-copy kick-diagonal and flat stationary Gram information, available through polynomial times, cannot close the static exterior evaluation. TRACE-1511 imposes stronger *different* Weyl and two-copy monitored tests, while TRACE-1219 imposes exact native pressure-prefix constraints. The present theorem does not prove the constructions meet those other inputs. A proof for the literal fixed map must use additional native chronology, actual phase information, or other genuinely new controls.


**Additional scope separation.** The chirp does not satisfy the paired polynomial-clock centered stochastic contraction at clocks divisible by 41: at h=41 the exact unperturbed transition is supported uniformly on cosets of 41Z_N, and its centered norm is one. The small phase perturbation changes this by at most O(h delta). Each of the circulant comparisons also fixes all cyclic-shift Weyl operators under adjoint conjugation, and hence fails the all-label mixed-Weyl decay and rank-two-only monitored gap used in TRACE-1511. No TRACE-1219 native pressure-prefix constraint is inherited.
