# Power-saving Liouville-entropy horizon uniformly for all macroscopic Weyl pulses

In the notation of `native_liouville_entropy_trace_energy_horizon.md` (proof source ed9dd851), put $h_\ell=\int\log J^u_F\,d\ell$ and $P_*=P_F(-\tfrac12\log J^u_F)$. This strengthening uses a short-time quantitative estimate only on small elementary blocks; their number may be large but is independent of dimension. The final estimate concerns the **literal deterministic quantization**, not a random unitary, a measured evolution, or an averaged external source.

**Theorem.** For every fixed $c<2/h_\ell$ and fixed integer $s\ge0$ there is $\delta(c,s)>0$ with
\[
 \max_{1\le m\le c\log N}\ \max_{\#\{j:k_j\ne0\}\le s}
 N^{-1}\left|\operatorname{Tr}\big[(W_{k_m}U_N)\cdots(W_{k_1}U_N)\big]\right|
       \le C_{c,s} N^{-\delta(c,s)}.                                      \tag{10}
\]
All $k_j$ are arbitrary full-grid Weyl indices mod $N$, with no small-index, separation, or distinctness condition. Any fixed physical or modular midpoint phase conventions differ on a mark by a scalar of modulus one. In particular with $s=0$ the unmarked conclusion is a **pointwise polynomial saving** up to any fixed subcritical multiple. With $s=1$, for every such $m$ the Weyl coefficients of the single physical $U_N^m$ have point masses at most $C^2N^{-2\delta}$. Their total squared mass is exactly one, by Weyl orthogonality. Therefore any adaptively chosen $o(N^{2\delta})$ Weyl sites carry $o(1)$ mass uniformly on this horizon. The same applies to the actual product with $s-1$ arbitrary interposed pulses followed by one variable readout pulse. This is a joint conclusion for the whole grid, not a simultaneous limit in which a separate $o(1)$ may depend on the mark.

**Comparison.** The classical constant $2/h_\ell$ is strictly larger than the absolute half-pressure clock $1/P_*$. The unmarked oscillatory TRACE-651 (L1), using Leclerc, gives some other horizon $1/P_*+a$, with a polynomial raw-trace saving already. No inequality between that unspecified horizon and $2/h_\ell$ is asserted; in the scalar case use the larger of the two lower bounds. The mechanism below concerns arbitrary macroscopic terminal and interposed pulses and requires neither the signed Fourier-decay input nor a numerical estimate of the tiny fixed-coupling gap.

## 1. Block quantum concentration with an explicit positive exponent

Choose the fixed positive finite-symbol alphabet $d_i,D_i$, scores $c_i$, mean $u$ satisfying (5) in the companion. Choose the smooth $0\le\chi\le1$ supported in $[u-\eta,u+\eta]$, identically one on $[u-\eta/2,u+\eta/2]$. For every block of length $L$ the true score filter $C_{L,N}$ is its coherent sum of quantum words; Fourier inversion and the POVM contraction give $\|C_{L,N}\|\le\|\widehat\chi\|_1$ with a fixed Fourier convention. There exist constants $a_0,A_0,C>0$ (depending on this fixed alphabet, not $L,N$) such that
\[
 \|U^{-L}C_{L,N}-I\|_{2,N}\le C(e^{-a_0L}+N^{-1}e^{A_0L}).                  \tag{11}
\]
Here the second summand is useful only at short logarithmic clocks. The point is to use (11) in a bounded number of such blocks, not to discard its second term on a full long orbit.

For clarity, normalized torus Weyl quantization obeys the fixed-symbol quantitative bounds
\[
 \|\operatorname{Op}b\|\le\sum|\widehat b|,\quad
 \|\operatorname{Op}b\operatorname{Op}a-\operatorname{Op}(ba)\|
 \le C N^{-1}\|b\|_{C^r}\|a\|_{C^r},\quad
 \|U^{-1}\operatorname{Op}bU-\operatorname{Op}(b\circ F)\|
 \le C N^{-1}\|b\|_{C^r},                                                   \tag{12}
\]
for a fixed large $r$ (e.g. 12). The first two follow by Fourier expansion and $|e^{i\theta}-1|\le|\theta|$ for the ordinary sine phase. For the last, the exact metaplectic covariance handles $L$ of TRACE-113, and Duhamel for the fixed kick time replaces the Weyl commutator divided by $ih$ by the Poisson bracket: the physical Hamiltonian has fixed finite Fourier support, and $|\sin t-t|\le |t|^3/6$ costs at most $C N^{-2}\sum(1+|n|)^3|\hat b(n)|$, uniformly for the smooth symbols transported over this **one** time. Absorb the finite composition bounds and use summable Fourier derivatives; the displayed weaker power suffices. Recurrence, the chain rule, and bounds $\|b\circ F^j\|_{C^r}\le C_re^{C_rj}\|b\|_{C^r}$ give operator error $N^{-1}e^{Cj}$ at $j$ for each fixed $d_i$.

Put $b_j=d_{\sigma_j}\circ F^j$. A partial product of $b_j$ has $C^r$ norm $\le Ce^{CL}$: $0\le b_j\le1$, and its Leibniz terms differentiate at most $r$ individual factors, with a polynomial in $L$ choices. Induct on the interaction-picture word using (12); the unexpanded factor $U^{-j}D_iU^j$ is a contraction, and $\|\operatorname{Op}(\prod_{i<j}b_i)\|\le Ce^{Cj}$. Hence each full word differs from $\operatorname{Op}(\prod b_j)$ in operator norm by $\le CN^{-1}e^{CL}$. Summing all $|I|^L$ words costs another fixed exponential in $L$, already contained in $A_0$. The classical filtered symbol
\[
 a_L(x)=\sum_{\sigma}\chi(L^{-1}\sum c_{\sigma_j})\prod_{j=1}^Ld_{\sigma_j}(F^jx)
\]
is between zero and one and has $C^r$ norm $\le Ce^{CL}$. For a symbol $g$ of this norm, discard Fourier modes beyond $|n|_\infty<N/3$, at Wiener cost $O(N^{-1}e^{CL})$; the remaining Weyl modes are exactly Hilbert--Schmidt orthonormal, including composite odd $N$. Therefore $\|\operatorname{Op}(1-a_L)\|_{2,N}\le\|1-a_L\|_{L^2(\ell)}+CN^{-1}e^{CL}$.

It remains to bound this genuine classical $L^2$ norm. For the deterministic trajectory of $x$ initially uniform in area, sample independent letters with the specified *classical* probabilities $d_i(F^jx)$. Then $(1-a_L)^2\le1-a_L$ and its integral is at most the probability of a score displacement at least $\eta/2$. For the centered score the exponential moment is exactly $\int\exp(S_L f_t)\,d\ell$, up to an inconsequential shift of initial time, where
\[
 f_t(x)=\log\sum_i d_i(x)e^{t(c_i-u)}=t(\bar a(x)-u)+O(t^2).
\]
The Gibbs upper bound for geometric equilibrium $\ell$ and a maximal separated Bowen cover give $\limsup L^{-1}\log\int e^{S_L f_t}d\ell\le P(-\phi+f_t)$, since $P(-\phi)=0$. More explicitly, on each Bowen ball the oscillation of $S_L f_t$ is bounded independently of $L$ for this fixed Hölder potential (or first use radius $r_0$ with error $L\omega_{f_t}(r_0)$ and then let $r_0\downarrow0$). Each ball has area $\le C_{r_0}\exp[-S_L\phi(x)]$. The resulting weighted separated sum has the claimed pressure upper exponent. Uniqueness of the equilibrium for $-\phi$ gives $P(-\phi+t(\bar a-u))=o(|t|)$ at zero: by the variational principle and upper semicontinuity of entropy for an expansive map, all limit points of equilibria as $t\to0$ are the unique equilibrium $\ell$, on which the perturbation has zero mean. The uniform $O(t^2)$ in $f_t$ changes pressure by at most that amount. Choose one small $t>0$ and one $t<0$ so that the exponential Markov bounds each decay $Ce^{-2a_0 L}$. Taking a square root gives (11). The finite score sampling computes only a positive classical weight inside this proof.

## 2. Uniform seam geometry and marked trace bound for all Weyl labels

Use centered residue representatives, with $W$'s plane action $e^{2\pi i k(Q+l/2N)}\psi(Q+l/N)$, allowing a harmless global sign for raw convention. At an impulse the phase and amplitude of the original edge are replaced **exactly** by
\[
 S_v(Q,q)=S(Q+l/N,q)+(k/N)(Q+l/2N),\qquad B_{h,v}(Q,q)=B_h(Q+l/N,q).
\]
Its canonical map is $T_{(-l/N,k/N)}F$, and its quadratic part differs from the original by linear and constant terms only. For simplicity we do not attach $d_i$ to an impulse date. The exact odd-sector trace reduction used for (3) still applies: every extra Weyl is a finite translation normalizing the integer deck lattice (indeed commuting with it in this sector); the product has unchanged linear monodromy and the same uniformly strictly concave cyclic Hessian. Thus its original sector cosets label precisely the rooted periodic solutions of $x_{j+1}=Fx_j+v_j$ with the given cyclic impulses, once each, and all external scalar weights have modulus one. To see the labeling directly, the lifted action in any chosen deck class has everywhere uniformly negative definite Hessian bounded above by a negative constant, including the affine changes in the quadratic edges. It has a unique critical point; its first derivatives match momenta on successive edges, with the specified deck at the seam. Conversely every such orbit supplies a critical configuration; changing its initial lift changes exactly the ordinary $(L^m-I)$-deck class. Each Weyl shift descends the comb; integer deck shifts change only constant phases of the critical value. No smallness of $k,l$ relative to $\sqrt N$ is used.

At each translated edge, centering this phase at its actual critical trajectory cancels the affine modulation, and shifts the output evaluation back to the ordinary $F x_j$. The resulting centered kernel is **exactly the same** $K_h(x_j)$ on the single fixed Gaussian Hilbert space, with the same Jacobian and coercive contour, not a kernel estimate that grows with $k$ or $l$. The fixed alphabet $d_i$ on nonimpulse dates has the relative divisors $d_i(Fx_j)$ and normalized kernels from (3). Split the chain at impulse dates into at most $s+1$ runs of ordinary $F$ steps, including the terminal translated edge in the preceding run. Within each run the normalized graph-product expansion works also before taking a cyclic trace: its rank-one term has norm and trace norm $\le C\exp(r\epsilon_N)\prod_{j<r}\gamma_0(F^j x)$ and the residual is bounded by the same norm (trace norm for its first factor). Extend a finite itinerary by arbitrary letters in both directions along the true $F$-orbit; no identification of the endpoint lines is necessary in this bound. Multiplying run norms with one trace norm costs $C^{s+1}$, not one constant per date.

For clarity, each driven root corresponds bijectively to an undriven root $z\in\mathrm{Fix}F^m$. On cyclic lifts write $F=L+g$ with $\|Dg\|$ tiny. The difference satisfies
\[
 w_{j+1}-Lw_j=g(F^jz+w_j)-g(F^jz)+v_j.
\]
The bare cyclic stable/unstable Green kernel is the periodic sum of an exponentially decaying kernel; its $\ell^1$ norm with a sufficiently small positive exponential weight is bounded uniformly in $m$. Applying it to the Lipschitz nonlinear difference is a contraction, both without a weight and in norms weighted by distance to any fixed impulse set (use $|\mathrm{dist}(j,S)-\mathrm{dist}(k,S)|\le\mathrm{dist}(j,k)$). Centered representatives have $|v_j|\le1$. Thus if $S$ denotes the nonempty set of impulses,
\[
 |w_j|\le C e^{-c_0\mathrm{dist}(j,S)}
 \le C\sum_{r\in S}e^{-c_0\mathrm{dist}(j,r)}
\]
(up to translating the date convention by one). Conversely applying the same contraction based at the driven orbit with forcing $-v_j$ gives the unique inverse; the periodic difference is on the lift with the same final deck displacement. For $S$ empty use $w=0$. This is the finite cyclic Green proof of the one-seam continuation in TRACE-1496/1524, now by linear superposition in the forcing bound, not in the nonlinear solutions. For each fixed Hölder function $g_1$, $\sum_{j<m}|g_1(x_j)-g_1(F^jz)|\le C_{g_1}s$ by subadditivity of the Hölder powers. Apply this to $\phi$ and $\log\gamma_0$; the latter is Hölder since the Gaussian family is smooth and its forward/backward graph contractions are strictly below one (choose a small exponent $\alpha>0$ so contraction times $\mathrm{Lip}(F^{\pm1})^\alpha<1$). The product of native zero-order scalar moduli thus differs by at most $e^{Cs}$ from the original periodic product, to which the unmarked Gaussian Hill normalization applies exactly. This also supplies a uniform unfiltered bound $C_s\exp[(P_*+\eta+\epsilon_N)m]$ for any number of pulses at most $s$, all grid labels included.

## 3. Complete filter, step estimate and source scope

Fix $c<2/h_\ell$, with margin $1-ch_\ell/2>0$. Choose $\eta>0$ sufficiently small compared with this margin. Choose a fixed $b>0$ so small that $2A_0 b<1/2$ and $(s+1)b\|\phi\|_\infty$ also fits in the margin. Split each maximal run of **nonimpulse** dates into blocks of lengths between $b\log N$ and $2b\log N$, discarding at most $b\log N+O(1)$ dates per run (simple division by $\lceil b\log N\rceil$ suffices). Leave the discarded dates and the impulse dates unfiltered and retain them as actual factors. There are a bounded number of long blocks, depending only on the fixed $c,b,s$. On each, (11) gives $\|C_{L,N}-U^L\|_{2,N}\le C N^{-\delta_1}$ for fixed $\delta_1>0$. Telescoping the product, with Weyl and ordinary unfiltered factors unitary and $\|C_{L,N}\|\le\|\widehat\chi\|_1$, changes the **normalized trace** by at most $C_{c,b,s}N^{-\delta_1}$. There is no sum of errors over exponentially many histories in this step.

On the other hand expand the filtered trace into its nonnegative score coefficients, apply the marked-edge bound on each driven root, and tilt the supported scores by $e^{-c_i/2}$ as in (7). For each filtered date this adds the factor $e^{-\phi(Fx_j)/2+\eta}$ in addition to the common factor $e^{(u+\eta)/2}$ per filtered date. Replacing the sum of $\phi$ along the driven dates by the corresponding original orbit sum costs $e^{Cs}$, including the date-index shift around the finite seams; missing unfiltered dates are at most $(s+1)b\log N+O(s+1)$, costing at most $\exp[\|\phi\|_\infty((s+1)b\log N+O(s+1))/2]$. Since $h_\ell>0$, using all $m$ dates in the upper scalar $e^{(h_\ell/2+2\eta)m}$ weakens the bound. The original periodic sum is now geometric, $\sum_z e^{-S_m\phi(z)}\le C_\eta e^{\eta m}$. The normalized result therefore has size
\[
 C_{c,s,\eta}N^{-1}\exp\big[(h_\ell/2+3\eta+\epsilon_N)m
           +\tfrac12\|\phi\|_\infty(s+1)b\log N\big],
\]
which is uniformly $O(N^{-\delta_2})$ for some $\delta_2>0$ by the choices above, even if a small clock has no eligible block. This proves (10). All order-of-choice statements are first $c,s$, then $\eta$, the finite alphabet, $b$, and only last $N\to\infty$. No growing number of impulses or threshold equality is included in this assertion.

For $s=0$ the established pointwise saving makes the Fejér $\ell^1$ prefix of the short-trace capacity/mesoscopic-rigidity packet available at every $c<2/h_\ell$, and gives the all-start Bessel upper bound on the unmarked canonical statistic with coefficient at most $(h_\ell/2)\int w$ after multiplying the unnormalized squared sum by $\log N/N^3$. For the positive deficiency use the larger of this explicit entropy horizon and the independently established TRACE-651 horizon; the two improvements over absolute pressure have different inputs and are not compared. No pulse impulse is present in any conclusion about the original scalar. There is still no order-one Heisenberg estimate or proof of the sine law.

Sources: the complete finite physical and thermodynamic inputs in the entropy-horizon companion; the connected/Gibbs facts in [Bowen--Ruelle (1975)](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B42%5D.pdf); TRACE-1496 `native_full_translated_root_weyl_sewing.md` and TRACE-1524 `native_full_macro_translated_terminal_mark_field.md` for the established terminal geometry (their later proportional-time approximation is **not** used); the separate scalar TRACE-651 `physical_native_raw_leclerc_pressure_prefix.md` for the historical comparison. Finite tests, not an asymptotic proof, accompany this result.
