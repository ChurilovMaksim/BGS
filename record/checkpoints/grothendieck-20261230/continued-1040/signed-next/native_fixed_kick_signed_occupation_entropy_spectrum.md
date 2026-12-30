# A fixed-kick entropy spectrum for full coherent occupation charges

**Physical sum, with no phase averaging.** Use the actual raw zero-character $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, through odd dimensions (in particular $41^n$). In an orthonormal eigenbasis of the Hermitian generator let $a_v$ be its real eigenenergies, $A_\tau(x)=\prod_{j\bmod m}(U_N)_{x_{j+1},x_j}$ for an arbitrary rooted state word, and $\Psi_\tau(x,y)=A_\tau(x)\overline{A_\tau(y)}$. Take $m/N$ in a fixed compact subinterval of $(0,\infty)$. For finitely many fixed smooth real functions $\phi_l$ on the bounded two-energy box put
\[
  S_l(x,y)=m^{-1}\sum_{j=0}^{m-1}\phi_l(a_{x_j},a_{y_j}),\qquad
  Z_{N,m}(\chi)=\sum_{x,y}\Psi_\tau(x,y)\chi(S(x,y)).
\]
There are no equality, alignment, orbit-selection, predictor or positive-law conditions on the two words. In particular $\phi(u,v)=u-v$ gives the true coupling frequency divided by $Nm$: its phase in the original amplitude is $e^{iN\tau mS}$. A test supported away from $S=0$ therefore selects genuinely unequal occupations, outside *every* exact modular occupation lock. The theorem concerns smooth postselection with complex signs already present. It does not bound the variation of the individual algebraic frequencies, discontinuous selectors or microscopic nonzero charges.

Write $F$ for the physical Anosov map, $g$ for the ordinary semiclassical symbol of $A_N$ (including the original chart signs), $G=F\times F$, $b_l(z,z')=\phi_l(g(z),g(z'))$. For a $G$-invariant probability put
\[
 I_2(\nu)=\int [\log J_F^u(z)+\log J_F^u(z')]\,d\nu-h_\nu(G).
\]
Use the largest expansion exponent $\Lambda>0$ (or a valid fixed larger one) from the physical mixed entropy--rank theorem TRACE2247. For $r=1,2$ the corresponding $I_r$ on $F^{\times r}$ is nonnegative, lower semicontinuous and affine on invariant probabilities, and only the $r$-fold product of area has $I_r=0$, as in that source. Define the following *upper* spectrum for the observable vector at issue:
\[
 {\cal D}_r(a)=\max\{r-2I_r(\nu)/\Lambda:
   \nu\ \text{invariant},\ \nu b=a,\ I_r(\nu)\le r\Lambda/2\},
 \qquad \max\varnothing=-\infty .
\]
This is an upper bound on power growth, not a large-deviation rate *equality* or a limiting signed measure.

**Theorem.** For every fixed $\chi\in C_c^\infty(\mathbb R^d)$,
\[
 \limsup_N\ \sup_{m/N\ {\rm in\ band}}
       \frac{\log |Z_{N,m}(\chi)|}{\log N}
 \ \le\ \max_{a\in\operatorname{supp}\chi}{\cal D}_2(a).                 \tag{1}
\]
Here $\log0=-\infty$: compact smooth selections entirely outside the entropy-constrained rotation body give $O_D(N^{-D})$ for *every* $D$. At every fixed positive separation from the product-area mean the right side is strictly less than two, even when the charge lies in the *interior* of the classical rotation body. For $\phi(u,v)=u-v$ that mean is exactly zero. Thus every fixed smooth selection in $[\delta,2\delta]$, however small the fixed $\delta>0$, gains a positive power over the $N^2$ clock bound without changing physical coupling.

There is a stronger product bound when one records separately vectors of energy functions on the two shores: use ${\cal D}_1^+(a)+{\cal D}_1^-(a')$ in (1). For a linear image of such a joint record use the supremum along its fibers inside the known compact energy range. One may combine the separate-shore bound with (1), rather than infer an unproved marginal constraint on an arbitrary entangled pure state. For the canonical subtotal with the stated smooth filter, multiplication by the weight and $N^{-2}$ and summation of $O(N)$ clocks lowers the power upper bound in (1) by **one**. A maximum strictly below one gives an $o(1)$ deleted canonical sector. An arbitrary small fixed nonzero charge only guarantees a maximum below two, **not** below one. No value of the remaining canonical sum or of the W6 $J_2$ follows.

## Schur flags of a nonnormal complex tilt

Take $Q_N=U_N$ or $U_N\otimes\overline U_N$ (or a single conjugate copy); dimension $N^r$. Use the actual conjugate coherent frame on the second factor as in TRACE2247. The commuting selfadjoint matrices $B_l$ are the indicated energy functional calculi, on two copies $\phi_l(A_N\otimes I,I\otimes\overline A_N)$. Their norms are uniformly bounded. For states with convergent Husimi measures, expectations of $B_l$ converge to $\nu b_l$: approximate a continuous energy function uniformly on the fixed spectral box by ordinary polynomials, then apply fixed-product Weyl calculus and the fixed-symbol Husimi comparison. This avoids any regularity assumption on generator eigenvectors. Denote $P_m(z)=\operatorname{Tr}[(e^{z\cdot B/m}Q_N)^m]$. Expansion in that generator basis gives $P_m(z)=\sum\Psi_\tau e^{z\cdot S}$ on two copies and its one-shore amplitude analogue; $Q_N$ contains the *fixed literal kick*. The Fourier factors below are an exact reader for $\chi$, not a probability average or a substitute strength.

Fix $l\in\mathbb R^d$, $H=l\cdot B$, $\theta=\log N/m$. Uniformly for $|\xi|\le\sqrt N$ put $W=e^{\theta H}e^{i\xi\cdot B/m}Q_N$. Thus $\|W-Q_N\|=O_l((\log N+\sqrt N)/m)=:\epsilon_N=o(1/\log N)$. Give the eigenvalues $\omega_j$ of this **nonnormal** matrix their algebraic multiplicities and set $u_j=\theta^{-1}\log|\omega_j|$. They are uniformly bounded by $\|H\|$, since $W$ and $W^{-1}$ have norms at most $e^{\theta\|H\|}$. For any fixed $t$ let $P$ be the orthogonal projection onto a $W$-invariant Schur subspace consisting of all eigenvalues with $u_j\ge t$. One obtains it by ordered complex Schur triangularization (or the sum of the corresponding generalized eigenspaces). On its positive rank $R$ put $\rho=P/R$. Since $(1-P)WP=0$,
\[
 \|Q_N\rho Q_N^*-\rho\|_1
 \le (2R)^{1/2}\|Q_NPQ_N^*-P\|_{\rm HS}/R
 =2\|(1-P)Q_NP\|_{\rm HS}/\sqrt R
 \le 2\epsilon_N.                                                        \tag{2}
\]
The middle equality is the Hilbert--Schmidt identity for projections of equal rank. Thus TRACE2247 applies even to these moving, nonreducing flags, with entropy $\log R$.

The determinant of $W|_{\operatorname{ran}P}$ counts the whole selected spectrum once. Its singular volume satisfies *exactly*
\[
 2\log|\det(W|_{\operatorname{ran}P})|
   =\operatorname{Tr}_{P}\log\big(PQ_N^*e^{2\theta H}Q_NP|_{\operatorname{ran}P}\big).
\]
The imaginary tilt commutes with $H$ and cancels in $W^*W$. This is a determinant of a **compression**, not compression of a matrix logarithm. Uniform norm Taylor expansion at the identity on the flag gives
\[
 R^{-1}\sum_{\text{flag}}u_j
   =\operatorname{Tr}(\rho Q_N^* H Q_N)+O_l(\theta)
   =\operatorname{Tr}(\rho H)+O_l(\theta+\epsilon_N).
                                                                            \tag{3}
\]
The left side is at least $t$. No conditioning estimate for diagonalizing $W$ enters (2) or (3).

Pass along any subsequence realizing the largest rank exponent and a converging Husimi subsequence of $\rho$. The physical entropy--rank theorem gives an invariant $\nu$ with
\[
 I_r(\nu)\le \tfrac{\Lambda}{2}\big(r-\limsup\log R/\log N\big),
 \qquad \nu(l\cdot b)\ge t .                                               \tag{4}
\]
If no such $\nu$ with $I_r\le r\Lambda/2$ exists, the selected flag is empty eventually. This is a count for **moduli of eigenvalues of the tilted transfer**, whereas TRACE2247 counts orthonormal states of an almost-invariant bank. It would be invalid simply to count the nonorthogonal eigenvectors themselves.

Divide the bounded $u_j$-range into a fixed mesh of width $\eta$. In each bin $[t,t+\eta]$ the trace-power absolute contribution is bounded by the flag count at $t$ times $N^{t+\eta}$, since $\operatorname{Tr}W^m=\sum_j\omega_j^m$ also with Jordan blocks. By (4), compactness, and then $\eta\downarrow0$,
\[
 \limsup_N\ \sup_{m,\ |\xi|\le\sqrt N}
 \frac{\log|P_m(l\log N+i\xi)|}{\log N}
 \le {\cal P}_r(l):=\max_{\nu:\ I_r\le r\Lambda/2}
          [r-2I_r(\nu)/\Lambda+l\cdot\nu b].                              \tag{5}
\]
The maximum is over invariant measures throughout. Uniformity follows by taking arbitrary sequences of $m,\xi$ in these ranges before extracting the subsequence. For all remaining $\xi$ the elementary bound is $N^{r+\|H\|}$. Only the Schur flag is needed for (5); the full operator norm of $W^m$ need not obey it.

## Returning exactly to the fixed, signed words

Write $g_N(a)=\chi(a)\exp[-(\log N)l\cdot a]$. Fourier inversion on the *finite exact* word sum gives
\[
 Z_{N,m}(\chi)=(2\pi)^{-d}\int_{\mathbb R^d}\widehat g_N(\xi)
                                    P_m(l\log N+i\xi)\,d\xi .
\]
Integration by parts gives $|\widehat g_N(\xi)|\le C_{l,J,\chi}(1+\log N)^J(1+|\xi|)^{-J}N^{-\inf_{\operatorname{supp}\chi}l\cdot a}$ for any fixed sufficiently large integer $J$. On $|\xi|>\sqrt N$ choose $J$ as large as necessary to overcome the polynomial bound above and any specified target power. Thus the local exponent supplied by a chosen $l$ is ${\cal P}_r(l)-\inf_{\operatorname{supp}\chi}l\cdot a$.

For completeness ${\cal D}_r$ is upper semicontinuous, concave, and finite between zero and $r$ on its compact convex domain. This uses compactness of invariant measures, the affinity and lower semicontinuity of the geometric pressure deficit, and continuous moment projection. The closed hypograph separation theorem therefore gives
\[
 {\cal D}_r(a)=\inf_l[{\cal P}_r(l)-l\cdot a]
\]
also outside the domain, where one strictly separates $a$ from its compact convex domain and scales the separating form. Equivalently separate the point $(a,{\cal D}_r(a)+\varepsilon)$ from the hypograph; for $a$ in the domain the vertical coefficient is nonzero. A finite smooth partition of unity localizes the compact support of $\chi$ into neighborhoods on which individual $l$ approach the right side to any required tolerance (or any prescribed negative power if the domain is disjoint). This proves (1); one need not assume a single supporting plane separates a nonconvex support. For separate shore coordinates the exact tilted trace is a product of the one-copy traces (using the conjugate system on the second shore). Their estimates (5) add, and the same separation argument gives the sum of the individual spectra. A cutoff in a linear image may be multiplied by a smooth cutoff identically one on the ambient bounded energy box before localization. The zero of $I_r$ is unique and the moment map is continuous, proving the strict gain away from the product-area center. Qualitatively one can also choose an arbitrarily slowly shrinking exclusion radius about that center with savings over $N^r$ faster than every fixed negative power of $\log N$, by diagonalizing fixed smooth cutoffs; this asserts no effective submacroscopic rate.

## A genuine excision inside the classical rotation body, at arbitrarily small nonzero charge

For the unshifted ordinary symbol in TRACE913 set $u=1+\cos(14\pi q)$, $v=1-\cos(2\pi q)$. Its formula yields
\[
 g+1.1=u+(2-u)(2-v)(.1+.01\sin(2\pi q))+.01uv\cos(2\pi p-\alpha)
 \ \ge .98u+.09(2-u)(2-v).
\]
Equality $g=-1.1$ holds exactly on the full line $q=1/2$, and the Hamiltonian vector field vanishes there ($u=2-v=0$ with their first derivatives zero). The linear cat, in either reciprocal Egorov convention, maps a point of that line back into it only if $4p=0\bmod1$; it permutes those four points, since $p'=\pm2q+3p=3p\bmod1$ there. The kick flow fixes the line pointwise including under its inverse. Therefore every invariant measure attaining $\int g=-1.1$ is supported on these four periodic points and has entropy zero. In the adapted unstable cone the actual fixed small map expands forward by at least $5$ in its expanding coordinate, while its global two-sided exponential norm rate is at most $\log 6$: the adapted linear rate is $3+2\sqrt2<6$ and the derivative distortion of this literal finite-Fourier kick is $<10^{-8}$ as in FM-001's fixed-model cone estimates. The ordinary-chart sign changes leave the derivative bound on the finite Fourier envelope unchanged. Norm equivalence affects the finite-time constant only. Consequently on the finite minimizing set $I_1\ge\log5>(\log6)/2\ge\Lambda/2$ (take the actual rate, or $\Lambda=\log6$). Compactness yields an $\varepsilon_0>0$ such that *no* one-copy admissible measure has $\int g\le-1.1+\varepsilon_0$.

The classical invariant averages, by contrast, include the full interval from $-1.1$ to the area mean by taking mixtures of a minimizing periodic measure with area (which has larger mean). Two independent invariant measures realize the corresponding entire rectangle of two-shore averages. Inside its relative interior one can choose two distinct coordinates arbitrarily near $-1.1$ and arbitrarily close to one another. Every smooth supported patch around them sufficiently small to preserve a strictly nonzero charge and at least one inadmissible coordinate has actual full signed weight $O_D(N^{-D})$, and so does its canonical weighted sum. These sectors lie strictly *inside* the ordinary classical rotation body; a classical support exclusion alone could not give this. They are joint selections of the two empirical energies, not a claim that the *whole* near-zero difference shell is negligible.

**Scope and previous work.** TRACE913 gives a much stronger absolute coefficient-variation bound in a narrow exposed extreme strip; it is not superseded there by smooth signed estimates. TRACE1362 and the native incoherent microscopic energy local limit estimate use the positive squared-amplitude Markov source, distinct from these full coherent sums. TRACE394 concerns an edge-observable rotation set at logarithmic Birkhoff scale, TRACE2235 classical W6 empirical roots. TRACE2247 provides the substantive quantum entropy--rank input and pure-entropy obstruction; we do not claim a new entropy inequality. The new step is its transfer through ordered Schur flags, singular volumes and the exact fixed-coupling Fourier reader to direct unrestricted signed word sums, including interior charge power bounds and the two-shore near-coincident classical rectangle just described. Most of the physically relevant small-charge band, in particular charge $o(m)$ before division by $m$ and the unfiltered sum $\chi=1$, remains unresolved. There is no claim of actual Haar independence of generator phases.

