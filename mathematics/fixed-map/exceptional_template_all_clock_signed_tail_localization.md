# Exceptional-force template removal at all late clocks and an exponential-density family

**Claim:** BGS-TRACE-1154.

**Scope.** Literal physical \(U_N\), fixed \(\tau=10^{-80}\), odd \(N=41^n\), zero character, and the exact full rooted W6 orbit amplitudes \(\beta_{N,m}\). All-clock extension of the *direction-only* absolute affinity in TRACE-1152 Part C, combined with the complete distinct-geometric signed covariance increment TRACE-1153. No super-Heisenberg jump-cut approximation, no termwise equality with the corrected model, and no new conclusion about canonical \(V_N\). The construction exhibits an \(\exp(c_\tau m)\) family of true excluded directions, outside the earlier low-count, long-blank, near-Planck excess and subexponential-order libraries at their valid scopes.

## 1. All-clock absolute direction removal

Retain the exact finite bare-invariant symmetric exceptional chord alphabet \(E\subset\mathbb T^2\) of TRACE-1152, with zero included, and a sufficiently small fixed \(\zeta>0\) as in that proof; decrease it also to less than \(1/8\). Set \(L_0=\lceil B\log(2N)\rceil\) with the fixed large \(B\) from the dense split, \(r=r(a)\) the original centered nonzero digit count, \(q=q(a)\) the number of dates \(\operatorname{dist}_\infty(L^j a,E)\ge\zeta\), and choose the fixed sufficiently small \(\kappa_\tau>0\) of TRACE-1152. Define the complete selected direction family
\[
 \mathcal T_{N,m}=\{0\ne a\in G_m:\ \text{no cyclic zero-digit blank of length }L_0,\quad
          q(a)\le\kappa_\tau r(a)/\log(em/r(a))\}.
\]
For each fixed \(a_0>0\), uniformly for **all** \(m\ge a_0N\) and sufficiently large \(N\) at the literal pin,
\[
 \sum_{a\in\mathcal T_{N,m}} W_m(a)
   \ \le C\exp[-c_\tau m/\log(2N)],\qquad
 W_m(a)=\sum_x|\beta_{N,m}(x)\beta_{N,m}(x+a)|.
 \tag{T}
\]
In particular \(C_m(a)=\sum_x\overline{\beta_{N,m}(x)}\beta_{N,m}(x+a)\) has the same absolute sum bound. It applies after arbitrary restriction to distinct geometric orbits, since that restriction only decreases the absolute affinity sum.

**Proof.** No jump cutoff at late clocks is used. The support-sensitive physical affinity
\[
 W_m(a)\le C\exp(Cm/N^2-c_\tau r(a))
 \tag{P}
\]
from physical_arithmetic_radical_suppression_20261204.md §1 formula (2) is all-clock valid: its separated-time Gibbs statistic is uniform in \(m\), and the exact literal wide-strip Gaussian-sector prefactor \(\exp(Cm/N^2)\) follows at a uniform large odd \(N\) threshold from the explicitly all-period extension in physical_affine_normalizer_partner_suppression_20261202.md (last section, using the exact Gaussian cocycle rather than a signed-interval contour comparison). Its proof needs no upper linear-in-\(N\) band condition.

TRACE-1152's seam-safe coding bound for fixed \(q\),
\(\binom m q |E|^{q+1}C^{2q}\), and the bound \(r\ge m/L_0\) are exact combinatorial statements for all \(m\). At fixed original \(r\) sum over \(q\le\kappa_\tau r/\log(em/r)\). As in TRACE-1152, the count is at most a fixed polynomial in \(m\) times \(\exp(\eta_\tau r)\), where \(\eta_\tau<c_\tau/2\) by reducing the fixed \(\kappa_\tau\) if needed. Applying (P), summing the at most \(m\) values of \(r\), and using \(m/N^2=o(m/L_0)\) gives
\[
 \sum_{\mathcal T_{N,m}}W_m(a)
 \le C\operatorname{poly}(m)\exp[-c_\tau' m/L_0].
\]
For \(m\ge a_0N\) the ratio \((m/L_0)/\log(2m)\) tends to infinity uniformly in \(m\) (monotonicity of \(m/\log(2m)\) for large \(m\)). Absorb the fixed polynomial, giving (T). The individual analytic jump-cut error from TRACE-1152 is deliberately not summed here; its aggregate bound there was limited to \(m\asymp N\).

## 2. Exponentially many actual selected directions with high original digit density

The four protected half-grid fixed points have exactly zero actual kick force, and \(L\equiv I\bmod2\). Thus \(\bar a_*=(1/2,0)\bmod\mathbb Z^2\) is a nonzero member of \(E\), fixed by bare \(L\) modulo the torus. Choose a large fixed integer \(T\) as below. For every sufficiently large integer \(m\), use an even number \(s=2\lfloor m/(2T)\rfloor\) of impulses at distinct edges of the length-\(m\) cycle, beginning with an impulse at edge \(0\). Pair the successive cyclic gaps. Distribute \(m\) amongst the \(s/2\) paired sums \(M_i\in\{\lfloor m/(s/2)\rfloor,\lceil m/(s/2)\rceil\}\); for \(m\) sufficiently large relative to fixed \(T^2\), \(2T\le M_i\le 2T+2\). In each pair independently choose first gap \(T-1\) or \(T+1\) and set its second gap to \(M_i\) minus that choice. All gaps belong to \([T-1,T+3]\). Put identical integer digits \(n_j=(1,-1)\) at the selected impulse edges, zero elsewhere, including the exact prescribed cyclic sum.

There is a unique cyclic **real** solution \(b_{j+1}=Lb_j+n_j\) by invertibility of \(I-L^m\). It can be expressed as the absolutely convergent sum of the bounded two-sided responses to all periodically repeated impulses. For a single impulse on edge \(j\), write \(n_j=s_0(1,1/\sqrt2)+u_0(1,-1/\sqrt2)\), with \(s_0=(1-\sqrt2)/2\) and \(u_0=(1+\sqrt2)/2\). The stable response begins at \(j+1\) with coefficient \(s_0\), the unstable response at \(j\) with coefficient \(-\lambda^{-1}u_0=s_0\); away from these edge endpoints each decays by \(\lambda^{-1}\) per step on its respective side. Its ordinary maximum-coordinate norm is at most \((\sqrt2-1)/2<.208\) times \(\lambda^{-\operatorname{dist}}\), where distance is to the nearer edge endpoint. The pulses of the repeated schedule are separated by at least \(T-1\). At every integer vertex at most one impulse edge is at distance less than \((T-3)/2\); the other geometric tails are bounded by \(4\cdot .208\,\lambda^{-(T-3)/2}/(1-\lambda^{-(T-1)})\). Thus, taking \(T\) sufficiently large, all \(b_j\) lie strictly inside the centered cell, with \(\|b_j\|_\infty<.21\). This proves the periodic sum is the actual centered-lift solution, not a spurious lattice branch.

Choose a fixed integer \(D\) so \(2(.208)\lambda^{-D}/(1-\lambda^{-1})<\zeta/2\). Outside the neighborhoods of the impulse-edge endpoints with distance less than \(D\), every \(b_j\) has norm less than \(\zeta/2\): even summing both tails at all integer distances \(\ge D\) gives the stated bound. Write \(B_D=2D+3\), a safe upper bound on the number of vertices in each bad neighborhood. Let
\[
 a_j=\bar a_*+b_j\bmod\mathbb Z^2 .
\]
Then \(a_j=L^ja_0\bmod\mathbb Z^2\) for the starting chord \(a_0\), since the template is \(L\)-fixed modulo the torus and the increments are integers. Periodicity gives \(a=a_0\in G_m\). There are at most \(B_Ds\) dates not known to be close to \(\bar a_*\), hence \(q(a)\le B_Ds\). At every adjacent pair of known close-to-template dates write the **original centered** representatives as \((Q_j,P_j)\). They satisfy \(.5-\zeta\le |Q_j|\le .5\), \(|P_j|\le\zeta\), independently of the half-open seam. The first coordinate of the original centered digit satisfies
\[
 |Q_{j+1}-3Q_j+4 P_j|\ge 3(.5-\zeta)-.5-4\zeta=1-7\zeta>0 .
\]
Thus \(r(a)\ge m-2B_Ds\). When \(T>4B_D+10\), the bad neighborhoods are disjoint with many good-good edges between them; the longest original zero-digit run is at most \(B_D+1\). In particular these are dense, nonzero actual windings for large \(N\), with no long blanks. Nonzeroness also follows from the presence of good template dates separated from zero. Further choose \(B_D/T\le\min(1/8,\kappa_\tau/8)\). Since \(s\le m/T\), then \(r\ge m/2\), \(\log(em/r)<2\), and \(q\le\kappa_\tau m/8\le\kappa_\tau r/\log(em/r)\). Thus all these directions lie in \(\mathcal T_{N,m}\).

All \(2^{s/2}\) pulse schedules give distinct \(b_0\) modulo the lattice: each \(b_j\) is centered, different digit words imply different centered cyclic solutions, and equal \(b_0\bmod\mathbb Z^2\) would give identical torus evolution and hence identical centered word. Translation by \(\bar a_*\) remains injective. For \(m\ge4T\) their count is at least \(\exp[(\log2)m/(4T)]\). They are outside the old low-digit-count family since \(r\ge m/2\); they are outside all long-blank criteria since blanks have constant length, and the near-Planck excess budget of TRACE-1151 is exactly zero at large \(N\). At the valid scopes of the prior mixed rational-order removal, at most \(O(R^3)\) torus points have order \(\le R\), by summing the at most \(h^2\) points of each \(h\)-torsion set. For \(\log R=o(m)\) this is only \(\exp(o(m))\) points (in particular the \(R=\exp(c m/\log m)\) earlier threshold). Removing all such low-order directions still leaves \(\exp(\Omega_\tau(m))\) eligible directions. This exhibits genuine positive entropy of the complete selected family, not just finitely many exceptional chords or a subexponential approximation family.

## 3. Exact signed high-clock increment survives the removal

Let \(D^\ne_{N,m}\) be the exact W6 sum over distinct geometric orbit pairs, and remove precisely those distinct pairs with direction in \(\mathcal T_{N,m}\) for \(m\ge a_0N\), retaining all terms for \(m<a_0N\). This is a full direction selection on the exact coefficients, before any super-Heisenberg cutoff comparison. By (T) the difference in the signed distinct coefficient is bounded in modulus by \(C e^{-c_\tau m/\log(2N)}\) at every deleted clock. For fixed unfolded intervals \(I_i,I_j\) the Jackson covariance factors satisfy
\[
 N^{-2}|\widehat f_{i,+}(m/N)\widehat f_{j,+}(m/N)|
 \le C_{i,j}\min(N^{-2},m^{-2}),\quad |c_{K,m}|\le1 .
\]
The total removed contribution in each Jackson covariance expectation, and hence in their difference, is at most
\[
 C_{i,j}\sum_{m\ge a_0N}\min(N^{-2},m^{-2})e^{-c_\tau m/\log(2N)}
   =O(e^{-c_{\tau,a_0}N/\log(2N)}).
\]
With the exact parameters \(N^2/\log N\ll K_0<K_1\ll N^2\) of TRACE-1153, the **remaining** complete signed distinct-geometric-orbit covariance increment (W6, including repeated orbits in the underlying exact expansion) is therefore still
\[
 -\Gamma_{ij}\log(K_1/K_0)+o(1),\quad
 \Gamma_{ij}=(2\pi^2)^{-1}\sum_v s_i(v)s_j(v).
\]
The analogous band normalization in TRACE-1129 §4 is likewise unchanged in its own super-Heisenberg range. The construction in §2 means an exponentially large family of actual directions with almost entirely nonzero digits is absent from this remaining signed cancellation. All sparse directions and other surviving directions, including high escaping paths, are explicitly retained. This gives direction-level localization of complete compulsory signed compensation, not its term-by-term source. No estimate is claimed for individual sharp-forward products, for a cut path sub-selection at \(m\gg N\), for extrapolating the high-clock cancellation to \(m\asymp N\), or for the canonical \(V_N\) limit.
