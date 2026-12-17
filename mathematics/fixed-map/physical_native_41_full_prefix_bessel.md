# All-support exact resummation in the six isolated native prefix families

**Registry anchor:** `BGS-TRACE-817`.

On the original discrete fixed-coupling, zero-boundary-character operator \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), let \(p=41,N=p^{2h},P=p^{h-1},Q=5p^h,T=QP=5pP^2\), and \(m=kT\) for any fixed positive integer \(k\). Use all six literal isolated phase/port families in [the native three-energy switching theorem](physical_native_41_three_energy_switching_SU3.md). For each family, a good prefix \(r_t=r_0+Qt\) (\(0\le t<P\)) has \(d=\ell(y_0)-\ell(x_0)\) a unit mod \(P\). The number of good prefixes is \(G=5(p-1)p^{h-2}\) in each family. Two ports sharing the same phase residue are distinct and reducing within every compressed prefix, and the other phase residues are different. No reduction for the complete original matrix is assumed.

**Exact support scope.** For each family/prefix retain all original Taylor paths, with every visited bare state in its one designated port on some level of this prefix. This includes all within-level generator insertions and *every possible support cardinality*, not only pair/triple or change-only pieces. Insert bare resolutions after each original \(A_N\) inside each exponential; absolute convergence at finite dimension/time permits coefficient regrouping. Because the selected port reduces inside the full prefix, the exact sum of all its Möbius support components is precisely the trace of the compressed-kick unitary there. Prefix choices and different ports are disjoint path labels. For **nonempty generator words** remove only zero-generator bare words; genuine singleton Möbius components with generator insertions remain. The return phase \(\gamma_N^k\) is unwound throughout.

## 1. Two Fourier sites and exact determinant

In the previously verified diagonal gauge, the selected kick matrix on a complete good prefix is
\[
  H_{ij}=a_N(c w_i+\bar c\,\bar w_j),\quad
  a_N=(N\tau)\sqrt N/T,\quad w_i=e_P(di),\quad c=|c|e^{i\theta},
\]
where \(|c|=1/400\) or \(1/800\). The bare diagonal is \(e_P(i)\) after extracting the common \(\mu_N e_T(r_0)\), whose \(m\)-th power is \(\gamma_N^k\). The Fourier basis \(P^{-1/2}e_P(ji)\), \(j\bmod P\), turns the bare diagonal into the shift \(j\mapsto j+1\), and \(H\) is zero except on Fourier sites \(0,d\), where \(H=\alpha\left(\begin{smallmatrix}0&e^{-i\theta}\\e^{i\theta}&0\end{smallmatrix}\right)\), \(\alpha=a_N|c|P=\tau N|c|/5\). This exact rank-two kick includes the onsite term in the original bare basis. Thus up to the scalar the unitary is \(V=K\,S_P\), with \(K|_{\{0,d\}}=\cos\alpha\,I+i\sin\alpha\left(\begin{smallmatrix}0&e^{-i\theta}\\e^{i\theta}&0\end{smallmatrix}\right)\) and identity elsewhere.

Choose \(d\) between \(1\) and \(P-1\). Eliminate the two open intervals of the directed shift in the linear system \(I-zKS_P\). The block on all interior sites is triangular in the directed order and has determinant one. Arrival at \(0\) from \(d\) travels \(P-d\) steps; arrival at \(d\) from \(0\) travels \(d\) steps. The \(2\times2\) Schur complement is \(I-K \left(\begin{smallmatrix}0&z^{P-d}\\z^d&0\end{smallmatrix}\right)\). Consequently
\[
 \det(I-zV)=1-i S(e^{-i\theta}z^d+e^{i\theta}z^{P-d})-z^P,\qquad S=\sin\alpha.
\]
The two-step transfer includes the hop into an arrival port (not one step less). The determinant of the transfer is \(-z^P\) and \(\det K=1\). This reduction is exact at literal coupling.

## 2. Sum of actual returns uniformly on regular sine levels

If \(0<\epsilon\le |S|\le1-\epsilon\), write \(F(y)=\arcsin(S\cos y)\) on its principal real branch, \(\gamma=2d/P-1\). Insert \(z=e^{-it}\) into the determinant: the equation is \(\sin(Pt/2)=S\cos(\theta+(d-P/2)t)\). Every eigenangle is uniquely represented by
\[
 t_\ell=(2\pi\ell+2\delta(x_\ell))/P,\qquad
 x_\ell=\theta+2\pi d\ell/P,\quad
 \delta(x)=F(x+\gamma\delta(x)),\qquad \ell\bmod P.
\]
Indeed the phase shifts \(-\pi\ell\) and \(+\pi\ell\) introduce the same parity on both sides. Since \(\|F'\|_\infty\le |S|\), the fixed point is unique and belongs strictly to \((-\pi/2,\pi/2)\). The corresponding intervals for \(t_\ell\) are disjoint on the circle, giving all \(P\) eigenvalues without a multiplicity assumption. Equivalently \(x=y-\gamma F(y)\) is a degree-one uniformly bi-Lipschitz real analytic circle map, and
\[
 \delta''(x)=\frac{F''(y)}{(1-\gamma F'(y))^3},\qquad
 F''(y)=\frac{-S(1-S^2)\cos y}{(1-S^2\cos^2y)^{3/2}}.
\]
This holds uniformly even as \(d/P\) approaches either endpoint.

With \(M=m/P=5kpP\), the bare linear phase cancels on raising to \(m\); by \(d\) a unit, the normalized trace is the average over the full equally spaced shifted mesh \(x_\ell\) of \(e^{2iM\delta(x_\ell)}\). Discard \(|\cos y|\le\eta\), costing \(O_\epsilon(\eta+P^{-1})\) in the average by the uniform coordinate change. Elsewhere partition into fixed-sign dyadic arcs \(r\le|\cos y|\le2r\). In sample index the phase second derivative is comparable to \(r/P\) on each arc, with fixed sign and constants independent of \(r,d,\theta\). The elementary second-derivative sum bound \(C(L\sqrt{r/P}+\sqrt{P/r})\), for length \(L\), follows by discarding increments within \(\sqrt{r/P}\) of \(2\pi\mathbb Z\) and telescoping as in the selected triangle proof. There are boundedly many arcs per dyadic scale; summing their first errors costs \(O(P^{-1/2})\) after normalization because the total sample length is \(\le P\), and summing their second costs \(O(P^{-1/2}\eta^{-1/2})\). Take \(\eta=P^{-1/3}\). This proves
\[
 P^{-1}\operatorname{Tr}V^m=O_{\epsilon,k}(P^{-1/3})
\]
**uniformly in every good native prefix**, even with adversarial anchor angle.

A common infinite subsequence holds for both literal moduli: write \(x_h=\tau p^{2h}/(4000\pi)=\alpha_{\rm weak}/\pi\). This number is irrational and \(x_{h+1}=p^2x_h\). If its distance to \(\tfrac14\mathbb Z\) were \(<\rho=1/[8(p^2+1)]\) eventually, nearest-quarter errors would satisfy \(e_{h+1}-p^2e_h\in\tfrac14\mathbb Z\) and have absolute value \(<1/8\), hence vanish as a difference. Boundedness would force all these errors zero, contradicting irrationality. Thus infinitely many levels give distance \(\ge \rho\) from every quarter integer. Both \(\alpha_{\rm weak}=\pi x_h\) and \(\alpha_{\rm strong}=2\pi x_h\) then have sine absolute value in \([\epsilon,1-\epsilon]\), with e.g. \(\epsilon=1-\cos(\pi\rho)\).

There are \(6GP\) selected states in total and \(GP/N=5(p-1)/p^3\). On that subsequence the original selected all-support trace, including zero-generator words, is \(O_k(P^{-1/3})\) after normalization by \(N\). The **nonempty-generator** contribution is therefore
\[
 -30(p-1)/p^3+O_k(P^{-1/3}).
\]
No cross-prefix, different-port transition, or full rare trace is estimated. Even without the lacunary regularity, the selected all-support trace is bounded by \(6GP/N\) on every even level by unitarity.

## 3. Exact Newton words, balanced check, and separation of the remaining supports

Set \(A=iSe^{-i\theta}\), \(B=iSe^{i\theta}\). The formal identity \(-\log\det(I-zV)=\sum_{m\ge1}z^m\operatorname{Tr}V^m/m\) gives the finite exact normalized coefficient
\[
 P^{-1}\operatorname{Tr}V^m
 =M\!\!\sum_{da+(P-d)b+Pc=m}\frac{(a+b+c-1)!}{a!b!c!}A^aB^b .
\]
An empty count never enters when \(m>0\). Since \(\gcd(d,P)=1\) and \(P\mid m\), \(a-b=P\ell\) for integer \(\ell\), with phase \(e^{-iP\ell\theta}\). The balanced part \(\ell=0\) equals
\({}_2F_1(-M,M;1;S^2)=\tfrac12(L_M(1-2S^2)+L_{M-1}(1-2S^2))\), where \(L_j\) denotes the ordinary Legendre polynomial. For example, the finite hypergeometric coefficients follow by setting \(a=b,c=M-a\); the Legendre mean follows by comparing coefficients of its two terminating polynomials. A direct analytic verification of the balanced order is to average the mesh over \(\theta\), then change variables \(x=y-\gamma F(y)\). The factor \(1-\gamma F'\) integrates to the same average as unit density, because its extra term is a periodic derivative of \(e^{2iMF}\). The integral of \(e^{2iMF(y)}\) is \(O_\epsilon(M^{-1/2})\): remove \(M^{-1/2}\)-neighborhoods of \(0,\pi\), and integrate by parts on the finitely many remaining arcs where \(F'\) is monotone and has magnitude \(\gg_\epsilon M^{-1/2}\). Thus the entire unbalanced part, as a signed aggregate, is also \(O_{\epsilon,k}(P^{-1/3})\) by subtracting the balanced term from §2. One does not need distribution of \(\theta\) across prefixes.

Finally, the original all-onsite \(|\text{support}|\le2\) subtotal within these same \(6G\) complete blocks is \(O(\sqrt N)\), since a singleton trace is bounded by 1, each pair Möbius term by 4, and there are at most \(6G(P+\binom{P}{2})\) such terms. In conjunction with the proved positive order-\(N\) three-level switching-only class, unitarity already forces the combined **three-level-with-an-onsite-insertion** or **at-least-four-level** remaining subtotal's **real part** *inside these same blocks*, for fixed positive odd \(k\), to be \(\le-15(p-1)N/(2p^5)+o(N)\) on the even tower. This does not isolate a sign for either part alone. The regular-subsequence theorem additionally computes the finite aggregate after all such signs cancel.



## 4. Bessel crossover throughout the even tower

Let \(Z=P^{-1}\operatorname{Tr}V^m\) be the value for one good prefix, with \(M=m/P\) as in §2. Use \(J_0(u)=(2\pi)^{-1}\int_0^{2\pi}\exp(iu\cos x)\,dx\). The good-prefix average of \(Z\), for each of the six phase/port families, is \(J_0(2MS)+o(1)\) on the entire even tower. This formula, unlike a claim of convergence to zero, also describes a shrinking window of near-zero sine.

### Exact distribution of the slopes

Fix the base phase residue \(r\bmod p\) in one family and use \(u,v\) for the corresponding forward Weyl shift and modulation, and \(\eta=p^{-1}\log(\lambda^5)\) for the unit Cartan derivative. The common simple root \(x\) solves \(vx(x+u)-r_0u/\eta=0\). A change in the prefix \(r_0\) by \(p^a b\), \(a\ge1\), changes \(x\) modulo \(p^{a+1}\) by
\[
 p^a b\,\frac{u/\eta}{v(2x+u)}.
\]
Every denominator here is a unit. The branch identity \(\ell(z')-\ell(z)=5\log(z'/z)/(p\eta)\) gives the change in \(d=\ell(x+u)-\ell(x)\) modulo \(p^a\) as \(p^{a-1}b\) times the unit
\[
 \frac5\eta\left(\frac1{x+u}-\frac1x\right)\frac{u/\eta}{v(2x+u)}.
\]
Thus on \(r_0=r+pb\bmod p^h\), the map \(b\bmod P\mapsto d\bmod P\) is a permutation: at each digit the new output digit is an affine function with unit slope. The five occurrences of each \(r_0\bmod p^h\) in \([0,Q)\) give the same \(d\bmod P\). Since good prefixes are exactly those with \(p\nmid d\), their normalized average has the uniform unit-slope law. No distribution is assumed for their corresponding phases \(\theta\).

### Three sine regimes

1. **Bounded \(P|S|\).** Uniformly in the phase and slope, the contraction equation gives \(\delta(x)=S\cos x+O(S^2)\). Hence \(2M\delta(x)=2MS\cos x+o(1)\) uniformly. The uniform mesh Riemann sum at bounded \(M|S|\) proves \(Z=J_0(2MS)+o(1)\) in each prefix.

2. **\(|S|\le1-\epsilon\) and \(P|S|\to\infty\).** Here \(|F''(y)|\) is comparable to \(|S\cos y|\) and \(dx/dy\) is comparable to one. Omit \(|\cos y|\le\zeta=(P|S|)^{-1/3}\). On the remaining signed dyadic arcs the grid-index curvature is comparable to \(|S\cos y|/P\). The second-derivative sum estimate used in §2, divided by \(P\), gives
\[
 O_\epsilon\!\left(\zeta+\sqrt{|S|/P}+(P|S|\zeta)^{-1/2}\right)=o(1),
\]
uniformly in \(\theta\) and \(d\). Also \(J_0(2MS)\to0\): split the integral at small neighborhoods of the two stationary points, use integration by parts on the complement, and then shrink the neighborhoods.

3. **\(|S|\to1\).** First discard slopes \(t=d/P\) near the endpoints of \([0,1]\), and small intervals around resonances \(5kp/t\in\mathbb Z\) or \(5kp/(1-t)\in\mathbb Z\) in the remaining compact interval. There are finitely many resonances there. The exact unit law, and the fact that the unit integers in any interval have count \((1-1/p)\) times its length up to \(O(1)\), make the discarded prefix fraction arbitrarily small. For the other slopes remove \(|\sin y|\le\zeta\), at cost \(O(\zeta+P^{-1})\) in the mesh average since \(dx/dy=1-\gamma F'(y)\le2\). On each remaining core, \(F'(y)\) tends uniformly to \(+1\) or \(-1\) for each sign of \(S\). With \(f(j)=2M\delta(\theta+2\pi j/P)\), the derivative in mesh index is
\[
 \frac{f'(j)}{2\pi}=\frac{2M}{P}\frac{F'(y)}{1-\gamma F'(y)}.
\]
It tends uniformly on each such core to \(5kp/(1-t)\) or \(-5kp/t\), and hence stays away from every integer. Split at the finitely many curvature sign changes. The increments on each kept mesh interval are monotone and stay away from \(2\pi\mathbb{Z}\); telescoping using \(1/(\exp(i\Delta f)-1)\) bounds each such sum by a constant. This is uniform in the arbitrary prefix phase. First send \(P\) to infinity, then shrink \(\zeta\) and the excluded slope intervals. The good-prefix average tends to zero, as does \(J_0(2MS)\). No estimate for individual resonant slopes is needed.

Every subsequence has a further subsequence in one of the three regimes, which proves the all-tower asymptotic. Write \(S_{\mathrm{s}}=\sin(\tau N/2000)\) for the two stronger families and \(S_{\mathrm{w}}=\sin(\tau N/4000)\) for the four weaker ones. Each family has state mass \(GP/N=5(p-1)/p^3\). Consequently the normalized selected all-support trace, with all onsite terms and zero-generator words retained, is
\[
 \frac{5(p-1)}{p^3}
 \left[2J_0(2M S_{\mathrm{s}})+4J_0(2M S_{\mathrm{w}})\right]+o(1).
\]
Subtract exactly \(30(p-1)/p^3\) to exclude the zero-generator words. This expression does not establish recurrence to the shrinking near-zero sine window for the literal fixed coupling. It is an asymptotic for the designated prefix sums, not the full original trace or form factor.

## Reproducibility

- `computations/verification/replay_native_41_full_prefix_rank_two_secular.py`: 2070 exact field comparisons of direct shift/kick powers with the determinant coefficients and balanced Legendre formula.
- `computations/verification/replay_native_41_full_prefix_slope_census.py`: 423858 exact native 41-adic slope entries, covering all six forward rails at h=2,3,4.
- Both replays produce identical stdout in ordinary Python and with `-OO`. The full-even-tower asymptotic and compensation are proved analytically above, not inferred from the finite checks.
