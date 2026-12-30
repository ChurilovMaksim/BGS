# The phase itself has a logarithmic common-spectator threshold: separated physical homoclinic flips erase the true relative W6 phase at every low order

Use the original ordinary W6 coefficients at every sufficiently large odd \(N\), on a fixed positive Heisenberg band \(aN\le m\le bN\) within the TRACE1962 model. Write \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(G_m=\operatorname{Fix}S^m\) in the structural torus. Draw \(r\ge2\) independent genuine roots \(Y_j\) with probabilities proportional to their actual magnitudes \(|\beta_{N,m}|\), and condition on all roots being primitive and on distinct geometric cycles, event \(B_r\). Observe the entire ordered array \(D=(Y_j-Y_1)_{j\ge2}\), on the **same clock** on every shore. Put \(\zeta=\beta/|\beta|\), \(P(Y)=\zeta(Y_1)\overline{\zeta(Y_2)}\); the other roots carry no phase charge. All constants below may depend on the fixed physical map and band, not on \(r,m,N\).

**Theorem.** For some \(c_*,c,C>0\), on every such clock and for all \(2\le r\le c_*\log m\),
\[
 \mathcal C_{m,r}:= E_{B_r}\,|E_{B_r}(P\mid D)|\ \le\ C\exp(-c m^{1/3}).               \tag{1}
\]
This is the normalized counting \(\ell^1\) norm of the **original corrected signed pair** after grouping it by *all* spectator displacements. Every complex test of the full displacement data of modulus at most one is allowed. Together with the recovery side of e035152b, on the **same** ensemble \(\mathcal C_{m,r}\to1\) if \(r\ge C_*\log m\), \(\log r=o(m)\), for a sufficiently large \(C_*\). Thus logarithmic order is necessary and sufficient **for recovery of this specific signed phase in mean coherence**, not only for identification of a positive-weight tuple. The constants need not agree. For every fixed \(r\), without an entropy-margin or upper bound on the fixed integer, (1) holds eventually. The earlier criterion fdd6f5b8 can give the faster \(O_r(e^{-c_r m})\) for its restricted fixed orders and also concerns more general phase harmonics. No all-harmonic/full conditional Haar statement for growing \(r\), uniformity on every fiber, unmasked two-root trace value or original microscopic sine law follows from (1).

## 1. Exact physical input and one resolvable local sign flip

Use the all-period exact ground/coherent plane-sector factorization of TRACE1249, TRACE1250 §1–3 (especially (2),(4)–(7)), equivalently *native_exact_quantum_modulus_pressure_zero_bloch_transfer.md* (2). Up to one common phase,
\[
 \beta(z)= \exp(S_m p_h(z)/2)\,
 e\!\left(N[Q_m(z)+S_m V_\tau(z)]\right)\exp(iS_m\theta_h(z))(1+O(e^{-c m})),        \tag{2}
\]
where \(e(x)=e^{2\pi i x}\), \(h=(2\pi N)^{-1}\), \(S_m f=\sum_{j=0}^{m-1}f\circ S^j\), with a uniformly exponentially small *per-root relative* remainder and the true winding quadratic refinement \(Q_m\). Set \(f_h=p_h/2\), \(g_h=p_h\). Work initially with exact normalized periodic Gibbs roots for \(f_h\) and the displayed phase of (2). At most \(O(r e^{-cm})\) in any bounded test is lost on restoring the whole normalized product law and true phases for \(r=O(\log m)\); one does not approximate a raw unnormalized exponential sum. The exact fundamental label gauge has \(g_h=-H+2\Re a_h\), \(\theta_h=\Im a_h\), with the logarithm of the normalized one-date ground scalar. Its norm bound \(|\gamma_h-1|<.0002\) is TRACE625 (W4); (W5) gives \(a_0\) real and \(\|a_h-a_0\|_\infty=O(h)\). In particular
\[
  \|g_h+H\|_\infty<.0005,\quad P_S(g_h)=0,\quad
  |P_S(f_h)-H/2|<.00025,\quad \|\theta_h\|_\infty=O(1/N).                        \tag{3}
\]
All three potentials are uniformly Hölder for at least one fixed positive exponent (TRACE1250 §2). For \(V_\tau\) specifically the authenticated bare action (H1) in *exact_homoclinic_potential.md* gives exponent \(\alpha=\log(5.8)/\log\lambda>0.9\). The exponent of \(\theta_h\) is not used quantitatively for fine angular localization.

Fix \(n=e_1\), \(w=(S^m-I)^{-1}n\bmod1\), and \(\xi=-P_s n=P_u n\bmod1\). Both orientations \(n'=\pm n\) will be used. For \(a=-P_s n'\bmod1\) define the real homoclinic increment
\[
 B_F(z,a)=\sum_{j\in\mathbb Z}[F(S^j(z+a))-F(S^j z)] .
\]
Tails are absolutely summable because the flat representatives of \(S^j a\) have size \(O(\lambda^{-|j|})\). For \(F=\theta_h\) the terms are also \(O(1/N)\). Splitting at a sufficiently large constant times \(\log(2N)\), depending only on its fixed Hölder exponent, gives \(\|B_{\theta_h}(\cdot,a)\|_\infty=O(\log(2N)/N)\). Define the **classical principal, local** unit phase
\[
 T_{\pm,N}(z)= e\!\left(N[Q_\infty(\pm n)+\omega(z,\pm n)+B_{V_\tau}(z,\pm\xi)]\right).
\]
Its ordinary \(1/4\)-Hölder seminorm is \(O_\tau(1+N)\). Indeed the \(j\)-th action increment's change over starting-point distance \(d\) is \(O(\min(\lambda^{\alpha |j|}d^\alpha,\lambda^{-\alpha|j|}))\); interpolating to \(d^{1/4}\) leaves the summable \(\lambda^{-(\alpha-1/2)|j|}\). The integer character and constant term satisfy the same coarse seminorm bound.

Let \(\nu_{g_h}\) be the actual energy Gibbs equilibrium on bare labels. The exact joint homoclinic Haar identity for its *quantum-corrected* representative (TRACE1250 (4), §5) gives for each of the two nonzero \(n'\), at every sufficiently large fixed odd \(N\),
\[
 \int T_{\pm,N}(z)\exp(iB_{\theta_h}(z,\pm\xi))
                       \exp(B_{g_h}(z,\pm\xi)/2)\,d\nu_{g_h}(z)=0.                  \tag{4}
\]
The real positive multiplier lies between fixed \(c_0,C_0>0\), uniformly in \(h\) by the uniform Hölder bound and the fixed pulse's tails. For any angle \(u\) of modulus one, (4) and \(|T|=1\) imply that \(\Re(\bar u T_{\pm,N})\le .6\) on a set of \(\nu_{g_h}\)-mass at least \(c_1>0\), uniformly in \(u,h\): use cutoff \(1/2\) before discarding the uniformly \(o(1)\) ground-phase increment. The same holds for the conjugate of either unit phase. This is **not** assuming a zero homoclinic mean in the half-density equilibrium or zero for a finite-\(m\) arbitrary lag.

Here is the quantitative conversion to local symbolic evidence at the true half density. Use the fixed primitive Markov coding of the linear torus, chosen with rectangles of diameter below expansivity. If symbols agree on the centered times \([-q,q]\), the torus points have distance \(\le C\lambda^{-q}\) (stable/unstable endpoints; the same chart bound used in the physical pressure-disk source). With \(q=\lceil10\log(2N)\rceil\), the oscillation of \(T_{\pm,N}\) on a centered cylinder tends uniformly to zero. Let \(E(u,\pm)\) be the union of centered length \(2q+1\) cylinders meeting the preceding good set after pullback. Every point of these cylinders has \(\Re(\bar u T_{\pm,N})\le .7\) for large \(N\); their energy-equilibrium mass is at least \(c_1\). The construction also applies with the conjugated \(T\).

Write \(\mu_f,\mu_g\) for the corresponding symbolic equilibria. For every word \(v\) of length \(l\), the uniform finite Gibbs cylinder bounds for the compact Hölder families \(f_h,g_h\), (3), and
\(\|(f_h-P(f_h))-(g_h-P(g_h))\|_\infty<.001\) give
\[
 \mu_f([v])\ge c_2 e^{-.001 l}\mu_g([v]).
\]
Hence each \(E(u,\pm)\) has \(\mu_f\)-probability at least \(c_3 N^{-.03}\), independently of the required angle and sign. Uniform Gibbs constants follow from the common Hölder spec/positive transition bounds in *weighted_periodic_equidistribution.md* and TRACE1249/1250; \(g_h\to g_0\) in a weaker fixed Hölder norm and likewise \(f_h\). Disjoint symbolic words, rather than overlapping physical images, are summed in this comparison. The small exponent is a genuine numerical consequence of the physical potential oscillation, not a local central limit theorem.

## 2. Simultaneous separated common translations factor with no exponential cardinality loss

Put \(J=\lfloor\sqrt m\rfloor\); choose \(J\) interior dates \(i\) equally spaced up to integer rounding (e.g. \(i_j=\lfloor (j+1/2)m/J\rfloor\), \(0\le j<J\)). Distances between neighbors on the cyclic clock are at least \(g=\lfloor m/J\rfloor-1\asymp\sqrt m\); each centered \(q\)-word stays within the linear word \([0,m)\) for large \(m\). At date \(i\) use the shift \(v_i=S^{-i}w\). For a binary subset \(b\in\{0,1\}^J\) write \(v_b=\sum_i b_i v_i\). All translations are within the actual period group. Their subset sums need **not** be assumed distinct in this proof.

For any of \(F=f_h,\theta_h,V_\tau\), write \(D_F(z,v)=S_mF(z+v)-S_mF(z)\). Uniformly over \(z,b\) and signs \(\pm\),
\[
 \left|D_F(z,\pm v_b)-\sum_i b_i D_F(z,\pm v_i)\right|
                  \le C mJ e^{-c g}.                                               \tag{5}
\]
Indeed \(\|S^j v_i\|_{\mathbb T^2}\le C\lambda^{-\operatorname{dist}_m(j,i)}\) by the exact periodic Green representatives. At each date \(j\) designate a nearest \(i\) in the full list, not just the occupied list. All other pulses are at least \(g/2\) away. A telescoping change of inputs and the uniform Hölder bound compare both sides at that date to the single nearest pulse term, with error \(CJ e^{-cg}\). Summing dates proves (5), also for arbitrary chosen signs on individual supported pulses. In particular removing the other pulses changes a *single* increment \(D_F(z-b_i v_i,v_i)\), when evaluated at \(z-v_b\), by \(O(mJ e^{-cg})\): use (5) at \(z\) for the two translations \(-v_b\) and \(-v_b+v_i\), and subtract. This works even when \(b_i=1\).

Write \(W(x)=\prod_j\exp(S_m f_h(x_j))\) for the positive product, \(\Pi(x)\) its corrected pair phase from (2) without the relative remainder, and \(Z=\sum_{G_m}\exp S_m f_h\). For each \(i\), let \(a_i(x)=W(x+v_i)/W(x)\) and \(\omega_i(x)=\Pi(x+v_i)/\Pi(x)\), where an unindexed translation moves every copy by the same amount. There is a fixed \(K\ge1\) such that \(e^{-Kr}\le a_i\le e^{Kr}\): a single \(D_{f_h}\) is bounded by the summable Hölder geometric tail for the finite period pulse. The bare winding phase in \(\Pi\) is **balanced**. By TRACE1250 (2), for \(v_b=(S^m-I)^{-1}\sum b_i S^{-i}n\) the common self-quadratic term cancels, leaving exactly
\[
 e\left(N\omega(x_1-x_2,\sum_i b_i S^{-i}n)\right)
     =\prod_i e\left(N\omega(S^i(x_1-x_2),n)\right)^{b_i}.
\]
Thus no uncancelled arithmetic pairwise chirp is discarded, and the difference \(x_1-x_2\) is itself unchanged by a common translation. Equation (5) for both phase potentials and log moduli now gives, uniformly pointwise for all \(b,x\),
\[
 W(x+v_b)/W(x)=\left(\prod_i a_i(x)^{b_i}\right)\exp O(\eta_m),\qquad
 \left|\Pi(x+v_b)/\Pi(x)-\prod_i\omega_i(x)^{b_i}\right|\le C\eta_m,\qquad
 \eta_m=CmJ(N+r+1)e^{-c g}.                                             \tag{6}
\]
Constants allow any \(r=O(\log m)\). They do not multiply by \(2^J\).

The needed change of measure is exact. Let \(M\) have density \(2^{-J}Z^{-r}\sum_b W(x+v_b)\) relative to counting measure on \(G_m^r\). Equivalently draw a fair uniform subset \(b\) independently of a fresh tuple \(Y\) with independent normalized \(f_h\)-periodic roots, and set \(x=Y-v_b\). For every \(|\psi(D)|\le1\), invariance of \(D\) under a common translation gives
\[
 E[\psi(D)\Pi]= E_M\!\left[\psi(D)\frac{\sum_b W(x+v_b)\Pi(x+v_b)}
                                            {\sum_b W(x+v_b)}\right].
\]
All denominator weights are **positive**. From (6) the modulus of that ratio is at most
\[
              \prod_i\frac{|1+a_i(x)\omega_i(x)|}{1+a_i(x)}+C\eta_m.               \tag{7}
\]
Bound the uniform signed approximation error by \(\eta_m\sum_b\prod a_i^{b_i}\) before dividing by the positive denominator comparable to \(\prod_i(1+a_i)\). No common translation is claimed to preserve the original product law, no independence under \(M\) is assumed, and no small factor is divided by a signed sum.

## 3. Multiplication of genuine local losses without independence across dates

Fix the subset \(b\) in the shifted-mixture sampling and all the fresh roots other than \(Y_1\). At \(x=Y-v_b\), the ratio \(\omega_i(x)\) is uniformly \(o(1)\)-close to
\[
 T_{+,N}(S^iY_1)\overline{T_{+,N}(S^iY_2)}
 \quad(b_i=0),\qquad
 \overline{T_{-,N}(S^iY_1)}\,T_{-,N}(S^iY_2)
 \quad(b_i=1).                                                            \tag{8}
\]
To see this use the single-increment consequence of (5) to discard the other common pulses, at phase cost \(O(NmJ e^{-cg})\). The balanced bare character is independent of every shift and the constants \(Q_m(\pm w)\) cancel in the pair. For \(b_i=1\) the increment goes from \(Y-v_i\) to \(Y\), hence the **conjugate** negative-pulse phase at \(Y\). For one pulse and a periodic \(z\), the centered finite \(D_F(z,\pm w)\) differs from \(B_F(z,\pm\xi)\) by \(O(m e^{-c m})\), since \(\|S^j(\pm w\mp\xi)\|\le C\lambda^{-m+|j|}\) on the centered interval; this is the fixed-generator case of TRACE1250 (6)'s proof. The \(V_\tau\) error costs \(N\); the remaining single \(\theta_h\) increment is \(O(\log N/N)\) by §1. **Only the sign test (8)** makes this \(o(1)\) simplification. It was not substituted in the exact multi-pulse amplitudes of (6); hence there is no polynomial error floor in (7).

The second root in (8) now prescribes an arbitrary angular target for each date, fixed independently of \(Y_1\). Use the good word events \(E_i\) from §1, with the appropriate orientation and target. On such a word \(\Re\omega_i\le .8\) for all large \(m,N\); outside it (7)'s individual factor is always \(\le1\). Since \(|1+a\omega|^2/(1+a)^2=1-2(1-\Re\omega)a/(1+a)^2\) and \(a\in[e^{-Kr},e^{Kr}]\), the individual factor is at most \(1-c_4 e^{-Kr}{\bf1}_{E_i}\). This uses no cancellation from the spectators and no further assumptions on their phases.

For completeness, passage from separated word events to an actual periodic-root estimate has two distinct ingredients. First the symbolic \(f_h\)-Gibbs equilibrium has the following uniform minorization. For a past cylinder (or union thereof) \(A\) and future cylinder event \(E\) with a gap of at least a fixed bridging length, \(\mu_f(A\cap E)\ge c_5\mu_f(A)\mu_f(E)\). For the minimal gap this follows by joining each pair of words by an admissible bridge of that one fixed length in the primitive subshift. The bridge potential is bounded; uniform Gibbs cylinder estimates/bounded distortion on each of the two words give the stated product lower bound. Longer gaps are handled by extending the past event by all admissible words up to the last fixed bridge and summing. The same argument applies to a nonnegative function of the previous word events by finite summation. Thus successive conditioning, not statistical independence, gives
\[
 \int\prod_{i=1}^{J}(1-c_4 e^{-Kr}{\bf1}_{E_i})\,d\mu_f
 \le (1-c_6e^{-Kr}N^{-.03})^J.                                         \tag{9}
\]

Second this **upper** bound transfers with a single constant to the finite positive periodic-root sum. Choose for each \(z\in G_m\) any coding and its length-\(m\) word covering dates \([0,m)\). These chosen words are distinct: two periodic roots with the same small-rectangle name stay within the expansivity distance at every integer time by periodicity. The coding need not itself be period \(m\). By the uniform Gibbs cylinder lower bound and \(Z_m(f_h)\ge c\,e^{mP(f_h)}\) (uniform periodic pressure near the actual half potential as in TRACE1249/TRACE1921; alternatively compare \(f_h\) to \(p_0/2\) pointwise to \(O(N^{-2})\) on this band), the normalized weight of \(z\) is at most \(C\mu_f([\mathrm{word}(z)])\). Every chosen centered \(E_i\) is decided by that word. Sum over the disjoint chosen cylinders, then bound by the entire equilibrium expectation in (9). This argument does not assume a one-to-one entire Markov coding or take a product of \(J\) comparison constants. It remains valid for the fixed, arbitrary spectator-dependent targets since (9) is uniform.

Applying (9) in the mixture representation after conditioning on \(b,Y_2,\ldots,Y_r\), and averaging them back, bounds (7) by \(C\exp[-c J e^{-Kr}N^{-.03}]+C\eta_m\). Take \(c_*=1/(8K)\), or any smaller positive constant. Then \(e^{-Kr}\ge m^{-1/8}\), \(J\asymp m^{1/2}\), and \(m\asymp N\), giving exponent \(1/2-1/8-.03>1/3\). The uniform \(\eta_m\) is itself \(O(e^{-c'\sqrt m})\) after polynomial factors. This proves the claimed bound for the unconditioned ground-factor law. Restore the exact (2) amplitudes. Finally \(1-\Pr(B_r)\le C r^2m e^{-c_7m}\) by the original proper-root count and maximal half-density weight (TRACE651/1921 and e035152b §1). The difference of any \(|\psi P|\le1\) expectation after this conditioning is at most twice that lost probability. Taking the supremum over \(\psi(D)\) equals exactly \(\mathcal C_{m,r}\); therefore (1) holds under the actual primitive distinct law.

**Credit and scope.** FM001/FM006, the genuine physical ground formula TRACE625/1249, the previously proved *exact* fixed-\(N\) homoclinic mean for the energy equilibrium TRACE1250, bare action H1 and paired P5–P6, existing Gibbs coding/equidistribution, TRACE1921 and TRACE1962, and the independently audited e035152b logarithmic positive-origin/large-\(r\) signed reconstruction are prior inputs. TRACE1862 already uses positive binary pulse libraries and proves signed autocorrelation on an original *two-root displacement library*, not the conditional phase behavior under an arbitrary complete equal-clock spectator configuration. Our sparse simultaneous common flips are applied **inside each entire \(r\)-root displacement fiber**, with an exact change to a fair mixture of translated product laws and one conditioned charged root. The matching thresholds refer to one original signed pair with positive spectators, not to an arbitrary charge vector and not to the scalar pin.
