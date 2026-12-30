# The whole microscopic pair-tail barrier reduces to one positive integrated pre-Heisenberg trace cap: no control of individual tiny gaps or Heisenberg clocks needed

For the unchanged deterministic spectrum of the original odd-dimensional pinned operator (or any circular \(N\)-point spectrum, with multiplicities allowed), set \(p_m=\operatorname{Tr}U_N^m\), \(u_m=p_m/N\), and
\[
 P_N(Q)=\frac1N\sum_{1\le m\le Q}\frac{|p_m|^2}{m},\qquad
 T_N(B)=\int_B^{N/2} k_N(L)q_N(L)\,dL,
\]
where \(q_N\) and \(k_N\) are the exact count excess and spatial discriminant kernel of the sharp-floor companion. All these quantities are finite for \(B>0\), even if the full discriminant is zero and its logarithmic energy infinite. The time cut \(Q\) below can be **any arbitrarily small fixed positive fraction of \(N\)**. No native estimate of this trace cap is assumed or claimed. This is a new scalar cap sufficient to close the missing ordinary-pair integrability step, strictly weaker than bounding the full discriminant.

**Theorem.** For integers \(Q\ge2\), \(0<B<N/2\), the original exact, positive tail energy obeys
\[
 T_N(B)\le \frac{\pi^2}{4}P_N(Q)+\frac{2}{B}\left(\frac NQ\right)^2\left[1+2\frac QN P_N(Q)\right],                 \tag{1}
\]
\[
 T_N(B)\ge \frac{8\sin^2(\pi/8)}{\pi^2}P_N\!\left(\left\lfloor\frac{N}{8B}\right\rfloor\right)-\frac1{4B},      \tag{2}
\]
with empty prefix interpreted as zero. Consequently the following conditions are equivalent along any diverging sequence of dimensions:

* \(P_N(\lfloor\varepsilon N\rfloor)=O(1)\) for **one** fixed \(\varepsilon>0\), which may be chosen below 1 or arbitrarily small but fixed; equivalently the same bound holds for every fixed positive fraction (with constants depending on that fraction).
* \(T_N(B)=O(1)\) for one fixed \(B>0\), equivalently for every fixed \(B>0\).
* The *radially smoothed* log-discriminant difference at one fixed unfolded smoothing scale \(a>0\) is bounded per particle, namely
\[
 E_{N,a}^{\rm soft}=\frac1N\sum_{m\ge1}\frac{e^{-am/N}}m\big[|p_m|^2-N^2\mathbf1_{N\mid m}\big]=O(1),             \tag{3}
\]
equivalently for every fixed \(a>0\).

Any of these conditions implies uniform \(\mathbb E C_s^2\log(2+C_s)\) for every fixed unfolded window size \(s>0\), and therefore actual intensity preservation and full ordinary two-point convergence under any weak subsequential common-origin law; the limit is hyperuniform, although it need not be simple without an additional small-gap bound. Under weak Sine₂ along the original pin it implies the original canonical \(V_N\to8/3\), hence \(J_{2,N}\to-4/3\) via the already established TRACE2279 signed decomposition, and all original fixed order-two pair tests. In particular if weak Sine holds but that canonical value fails by any fixed amount along a subsequence, **every** fixed positive pre-Heisenberg trace prefix \(P_N(\lfloor\varepsilon N\rfloor)\) must diverge along that subsequence. A proof of an integrated logarithmic ramp cap at just one fixed fraction of the Heisenberg time is sufficient for the pair-integrability step; uniform control of individual gaps, arbitrary Heisenberg-time traces or the full discriminant is unnecessarily strong for that step. This does not itself establish weak Sine₂ or bound the actual prefix.

### Exact shifted Fejér block bound

For \(Q\ge2\), let \(F_Q(t)=Q^{-1}|\sum_{j=0}^{Q-1}e(jt)|^2\), \(e(t)=e^{2\pi it}\). Define
\[
 S_Q=\sum_{|h|<Q}(1-|h|/Q)|u_h|^2\le1+2(Q/N)P_N(Q).
\]
With \(\mu\) the normalized empirical measure on the turn circle, for every integer \(c\)
\[
 0\le \sum_{|h|<Q}(1-|h|/Q)|u_{c+h}|^2
 =\iint e(c(x-y))F_Q(x-y)\,d\mu(x)d\mu(y)
 \le\iint F_Q(x-y)\,d\mu(x)d\mu(y)=S_Q .                         \tag{4}
\]
Nonnegativity is the exact sum, while the last inequality follows by taking absolute values under the nonnegative Fejér kernel. This is valid for shifted blocks at arbitrarily large clocks and does not presume independent phases. Any consecutive interval of at most \(Q\) integers has an integer midpoint with distances at most \(Q/2\), so its unweighted squared normalized trace mass is at most \(2S_Q\). Splitting positive clocks \(m>Q\) in successive length-\(Q\) blocks gives
\[
 \sum_{m>Q}\frac{|p_m|^2}{m^2}\le 2(N/Q)^2 S_Q\sum_{j\ge1}j^{-2}<4(N/Q)^2 S_Q .                      \tag{5}
\]
No cardinality estimate of root orbits and no discriminant argument enters this block bound.

### Positive spatial tail, in both directions

The exact count variance Parseval is
\[
 v_N(L)=2\sum_{m\ge1}\frac{|p_m|^2}{\pi^2 m^2}\sin^2(\pi mL/N).
\]
For \(B\le L\le N/2\), \(q_N(L)\ge0\), \(q_N(L)\le v_N(L)\), and \(k_N(L)\le\pi^2/(4L^2)\). Extend the low-clock integrals to \((0,\infty)\), using \(\int_0^\infty \sin^2(cL)L^{-2}dL=\pi |c|/2\), which follows directly by integration by parts and the Dirichlet integral (or Parseval for an interval). This bounds the low-frequency contribution to \(\int_B^{N/2}v_N(L)L^{-2}dL\) by exactly \(P_N(Q)\). For higher clocks simply integrate \(L^{-2}\) from \(B\), using (5). Multiplication by \(\pi^2/4\) proves (1).

For the reverse use \(k_N\ge L^{-2}\) on the nonnegative excess, paying only \(1/(4B)\) for subtracting the clock variance. For each \(1\le m\le N/(8B)\), integrate its nonnegative sine-square term just on \([N/(8m),N/(4m)]\subset[B,N/2]\). On this interval \(\sin^2(\pi mL/N)\ge\sin^2(\pi/8)\) and \(\int L^{-2}dL=4m/N\). Summing those retained positive terms gives (2), even though different clocks use different integration intervals. This direction would not be justified by simply treating a signed truncated trace series as the energy.

### Equivalences and consequences

If one fixed-fraction prefix is bounded, (1) gives bounded \(T_N(B)\) for every fixed \(B\). Conversely (2) gives a bounded prefix at one fixed positive fraction from a tail bound at one fixed \(B\). To obtain larger fixed fractions of \(N\) directly, use (4) in consecutive \(Q\)-blocks as in (5), now with factor \(N/m\) instead of \(N^2/m^2\). For any fixed \(M>Q\) at most a fixed multiple of \(N\),
\[
 P_N(M)-P_N(Q)\le 2(N/Q)S_Q\sum_{j=1}^{\lceil M/Q\rceil}j^{-1}.
\]
This is uniformly bounded when \(Q/N\) is a fixed positive fraction and \(P_N(Q)\) bounded. The series in (3) differs from its nonnegative trace part only by the explicit constant \(\log(1-e^{-a})\). A bounded soft energy dominates a bounded fixed-fraction prefix by multiplying by at most \(e^{aQ/N}\), and the reverse follows by the same shifted-block estimate with the convergent weight \(e^{-ajQ/N}/j\) in all remote blocks. This proves all equivalences; no simplicity is needed. In the simple case (3) is the radially regularized log chord difference relative to the clock, but no limit as the radial parameter tends to 1 at fixed \(N\) is taken here.

The companion exact adaptive threshold inequality (2) of *Finite discriminant energy forces true two-point compactness and hyperuniformity* controls \(\mathbb E C_s^2g_{B,s}(C_s/(K B))\) from \(T_N(B)\). Take \(B=s\) fixed and \(K=4\); bounded tail and \(g_{s,s}(c/(4s))\sim\log c\) give the asserted logarithmic count bound, hence the same uniform local intensity and pair convergence proof and the canonical truncation argument from *A quantitative energy-controlled local-to-canonical pair transfer for the literal fixed pin*. For finite quantitative use there, replace the full \(E_N\) everywhere by \(T_N(1)\) in the count-tail/second-moment estimates, which were derived only from that integral already; combine with (1). Thus all the explicit \((\log K)^{-1}+L^{-1}\) cutoff rates hold with \(1+E_N\) replaced by \(C_\varepsilon[1+P_N(\lfloor\varepsilon N\rfloor)]\). The proof of hyperuniformity uses only the bounded tail at \(B=1\) and the sinc comparison on \([L/2,L]\) in that companion, so it remains valid at the limiting law. Full simplicity no longer follows because collisions could have arbitrary microscopic energy below the cutoff. The canonical signed conclusion under weak Sine and a bounded prefix follows from the same TRACE2279 relation, and divergence on every failing subsequence follows by the bounded-subsequence contradiction. Note that the original one-sided lower bound on \(V_N\) under weak Sine without such a cap is TRACE1004.

### Connection to the already maintained literal Krylov exterior

The unitarily compressed prefix and soft-energy equivalence in the actual native exterior is already part of TRACE1869, *Regularized spectral energy and staircase transfer through the actual Krylov opening and Clark mean*, equations (2)–(5); it is not claimed as new here. For the actual tower and its stated cyclic seeds/residual logarithmic aperture \(A_k\), that theorem gives a bounded difference of square-root normalized prefixes at \(Q\asymp N\), namely \(\pi\sqrt{Q/(2N)}+o(1)\), and the corresponding soft series at any fixed \(a>0\). Hence the sufficient hypothesis above is also equivalent to the original exterior's normalized prefix/soft cap, with its contraction power traces rather than any manufactured unitary spectrum. In particular TRACE1869's sufficient actual Clark mean estimate \(\bar D_v=O(N)\) would imply the entire ordinary-pair integrability step under weak Sine just proved. The maintained history explicitly says that neither this bound nor the exterior strong prefix is known; exact short logarithmic Krylov geometry alone is insufficient. Our new step is the passage from the regularized scalar prefix to spatial logarithmic count control and the canonical\(\ -4/3\) conditional conclusion, not an evaluation of that remaining native exterior.

### Scope controls: shrinking prefix and full energy cannot replace the stated equivalence

Bounded soft energy does not bound the full discriminant, even if spectra are simple and converge weakly to Sine₂: in the two-endpoint-defect construction of the companion, use an energy-saturating weak-Sine base and modify just two guarded adjacent positions symmetrically to gap \(e^{-N^2}\). Its weak law remains Sine; the full energy grows by \(2N+O(N^{-1})\) per particle, whereas the squared normalized trace block cost stays bounded at every fixed fraction. To check the latter, moving two labels changes each trace by at most 4, so \(P_N(Q)\) of the modified spectrum is at most twice its old value plus \(32 H_Q/N\); (2) and the bounded energy of the base give the old bound. Thus the new hypothesis genuinely ignores arbitrarily deep inverse-gap tails.

Conversely a shrinking relative prefix by itself is insufficient in general. Let \(q_j\to\infty\), choose odd \(M_j>q_j\) with \(M_j\to\infty\), odd \(r_j\to\infty\), and odd cell size \(S_j=r_j^2\), and put \(N_j=M_jS_j\). In each of \(M_j\) period-identical cells of length \(S_j\), start with a unit clock and compress a consecutive block of \(r_j\) sites to a tiny diameter \(r_j^{-1}\) at its barycentre. This gives simple spectra of intensity one, with a shifted-lattice weak local law since only fraction \(r_j/S_j\to0\) of the sites moved (and the periodic extension argument for uniform origin gives a simple union bound). The trace vanishes exactly for \(0<m<M_j\) by the true spatial repeat of period \(S_j\), so \(P_{N_j}(q_j)=0\) and \(q_j/N_j\to0\). Nevertheless at every fixed \(s>0\), complete clustered windows occur with probability \((s-r_j^{-1})/S_j\), contributing nonvanishing squared-count tails and divergent logarithmic count moment. Thus no general theorem merely assuming a bounded prefix \(Q_N=o(N)\) can guarantee ordinary pair uniform integrability. This is a deterministic lattice comparator, not a native counterexample and not a weak-Sine comparator. No claim is made that the actual map has such cause of failure. It explains the fixed positive fraction quantifier in the sufficient cap.
