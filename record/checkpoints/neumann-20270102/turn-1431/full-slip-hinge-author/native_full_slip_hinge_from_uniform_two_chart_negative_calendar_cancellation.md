# The full unmarked slip at the physical pin: cancellation on every negative calendar, a growing spectral readout and a signed order-one wave

Use the unchanged fixed FM001 map, odd levels, band/parity rules, two trivial pins, distinct primitive once-counted flight union and its macroscopic box of 65ef97c7 (2). Write \(L=\log_\lambda N\), \(\lambda=3+2\sqrt2\), \(R=\lfloor bN\rfloor\), \(I=[L/2,2L]\cap\mathbb Z\), \(J=\lceil4L\rceil+2\), and \(m_j\) any allowed clock of parity \(j\). At the ordinary integer threshold \(l_j=(m_j+j)/2\) keep **the complete oriented slip \(d\)** of the unmarked once-count expansion, with no restriction at all on its two calendar dates. In units \(N^2/m_j^2\) its signed value is
\[
 H^{\rm all}_{d,N}(j)=-N^2\sum_{|r|,|s|\le R}(r+s-d-j+1)_+\,
                      a_{N,d}(r)\overline{a_{N,d}(s)}.                       \tag{1}
\]
As in 65ef97c7 this represents the original physical two-flag terms, up to exponential error after all placements; retain the unique positive slip orientation and original minus sign. Resolving a slip still requires its labelled terms: different slips need not have the same sign.

**Theorem.** Uniformly for \(1\le d\le .4 L\), \(1.05 L\le j\le J\), the sum over \((r,s)\notin I^2\) of the **absolute values of the original terms in (1)** is \(O(N^{-.015})\). This takes the modulus after each genuine signed two-flag coefficient, not inside its orbit integral. In particular:
1. Without multiplying by \(rs\), specifying either calendar, or using the low thresholds, the complete slip reads the cold short spectrum on a growing prefix:
\[
 \sum_{1\le d\le L/10} e^{d/50}
 \left|\sum_{j=\lceil1.05L\rceil}^{J} H^{\rm all}_{d,N}(j)
                        +|\operatorname{Tr}U_N^d|^2\right|\to0.              \tag{2}
\]
2. At every fixed \(d\), the full-slip masses of the separated velocity windows of 63d126b3 (3), taken inside \([1.05L,J]\), equal
\(-\sum_{v+w=\sigma}b_{v,N}\bar b_{w,N}+O_{d,\delta}(N^{-c_{d,\delta}})\), with the original orbit phases and stability factors. There is no truncation of the early or late end of either original maximal flag. At \(d=1\) this includes all ten physical packets, four pure negative masses about \(-1/4\), and the opposite-signed cross masses about \(+1/2,-1/2\) there.
3. At \(d=1\), set \(T=\lceil\log_{\Lambda_*}N\rceil+1\), \(\kappa=N\Lambda_*^{-T}\), \(e=0\) for odd and \(1\) for even \(m\), and \(j=2T+e-1\). At these two **predetermined** ordinary thresholds the complete slip (1) equals
\[
    -\kappa^2\Lambda_*^{-1-e}S_e(\kappa)+O(N^{-c_\tau}),                    \tag{3}
\]
with the actual two-sign aperture and \(S_e\) of 4caa24cf (3), \(\Lambda_*=J^u F(1/2,1/2)\). In original units its real part is less than \(-10^{-4}\) at all sufficiently large levels on both parities (the strict leading margin in 4caa §2 exceeds this bound). The same log-uniform empirical law and its separated quantiles hold for the full slip. This does not evaluate the sum over all slips, or the half-thresholds \(j=0,1\).

## Two different physical charts remove the cost of the distant unstable holonomy

We first prove for the original **area** field \(G_{d,h}\) of bd53b09d, uniformly for \(1\le d\le .4L\), \(-30L\le t\le0\),
\[
 |G_{d,h}(t)|\le C\lambda^{d/2-t}e^{10^{-5}d}
       \left[N^{-.99}+\frac{1+|t|+d+\log N}{N}\right].                     \tag{4}
\]
The plane aperture and number of fixed short anchors are as in bd53 (3). At one positive branch center \(P\) in bare coordinates, the input has \((1-\lambda^d)u_0\in\lambda^{-t}U\), \((1-\lambda^{-d})s_0\in V\). The full plane for that anchor is used exactly once, **not** a single fundamental piece. Split each of the two allowed intervals of the bare **output** unstable coordinate \(\lambda^d u_0\) into half-open subintervals of one sufficiently small fixed maximum width, choosing equal fixed widths except the last. There are \(O(1+\lambda^{-t})\) per anchor, uniformly in \(d\). Let \(p_i\) be the actual input axis point at the bare preimage of a tile's center column, and \(q_i=G p_i\) for the actual fixing lift \(G\) of \(F^d\). They lie on the same lifted unstable axis but may be separated by a polynomially long true leaf arc. Use **separate** normalized physical product charts there, both in the unit-unstable, dual-stable gauge of 11f97d1f/bb7a. Denote the local input labels by \((u,s)\), put \(\rho=J^uF^d(p_i)\), \(v=\rho u\). In the output chart the actual target and crossing are
\[
          q=(v,s/\rho),\qquad z=(v,\psi_i(s)).                               \tag{5}
\]
Here \(\psi_i\) is the true unstable holonomy from the stable transversal at \(p_i\) to that at \(q_i\), not a bounded-derivative surrogate. To verify (5), the normalized chart dynamics is diagonal by preservation of area on the two normalized axes. Throughout the \(d\) steps the bare unstable offset of the moving input from the moving center is at most the fixed output tile width times \(\lambda^{k-d}\), and its stable offset is bounded by the fixed initial width times \(\lambda^{-k}\). Hence all intermediate moving boxes are uniformly bounded. Equivariant \(H\) and the true cone put them inside uniformly bounded plane product charts. Such fixed boxes, if larger than a local atlas margin, have the same uniform bounds by the bounded-range holonomy argument of 82698a05 §1, compactness modulo the torus, and the normalization construction of bb7a §1. No global derivative cost of the length between \(p_i,q_i\) is charged to either local density. Crossing \(z\) lies on the stable line of \(q\) and on the unstable plaque through \(p\); the latter transports **only the transverse label** to \(\psi_i(s)\). Its image in the output chart is uniformly bounded because it corresponds to the same *bounded bare stable label* as the input. The output tile and both sign intervals give products of intervals in \(v,s\) by the leaf-preserving conjugacy. Endpoints of the cuts have zero area.

Write \(a_p,a_q\) for the two local physical area densities, positive with uniformly bounded direct and reciprocal sup norms and \(.99\)-Hölder norms on these boxes. The two-chart exact exchange half-Jacobian from bd53 (5), in variables \(v,s\), is
\[
 \rho^{-1/2}\sqrt{\psi_i'(s)}
                  \sqrt{a_p(v/\rho,s)a_q(v,\psi_i(s))}\,dv\,ds.              \tag{6}
\]
The physical foliations have globally coherent orientations; equivalently use the absolute derivative. Each finite-distance holonomy is \(C^1\) by the finite iteration proof of 82698a05, with no need for a uniform bound on that derivative. On either transverse sign interval \(I_i\), Cauchy–Schwarz gives
\[
  \int_{I_i}\sqrt{|\psi_i'|}\,ds\le\sqrt{|I_i|\,|\psi_i(I_i)|}\le C.         \tag{7}
\]
It is essential that this is a half-density and that it is integrated in its true transverse coordinate.

On a fixed tile the actual level-one rotor admits a lift \(\Phi\). By connection invariance on the input unstable segment and the curvature area rectangle, its longitudinal derivative is exactly, up to the one physical orientation,
\[
  \partial_v\Phi(v,s)=\pm\int_{s/\rho}^{\psi_i(s)}a_q(v,y)\,dy .            \tag{8}
\]
For instance, take two neighboring input points on the same unstable plaque. The input unstable arc, when transported by \(G\), is the arc between their two \(q\)'s. The two original crossing paths complete it to the narrow strip between the two output unstable plaques with stable labels \(s/\rho,\psi_i(s)\); integration in the output chart yields (8). This does not rechoose the deck phase of any tile. The two transverse labels in (8) differ in the **bare output stable coordinate** by \((1-\lambda^{-d})s_0\in V\), separated from zero by the actual maximality failure, even at a distant deck crossing. The points on the output stable transversal therefore have physical plane separation bounded below: use uniform continuity of the inverse equivariant conjugacy at small distance, or the local inverse Hölder bound, on the lifted plane. The bounded output chart has uniformly bounded coordinate map and inverse. Thus \(|\psi_i(s)-s/\rho|\ge c>0\). In the \(v\) direction (8) has constant sign, \(c\le|\partial_v\Phi|\le C\), and a uniform \(.99\)-Hölder seminorm. The factor under the second square root of (6) also has uniform \(.99\)-Hölder norm in \(v\); no derivative of \(\psi_i\) is taken in that estimate.

Remove the imaginary W6 insertion temporarily. With the true phase variable \(w=\Phi(v,s)\) the one-tile integral in \(v\) after factoring out \(\sqrt{|\psi_i'|}/\sqrt\rho\) is a Fourier integral on an interval of bounded length with uniformly bounded \(C^{.99}\) amplitude. Translating by \(1/(2N)\), including unmatched boundary strips, bounds it by \(C N^{-.99}\) even on the last short tile. For the actual imaginary insertion, \(\|v_h\|_\infty=O(1/N)\) and the tail proof of bd53 §3 bounds \(|D_d v_h|\le C(1+d+|t|+\log N)/N\): the incoming unstable length is \(O(1+\lambda^{-t})\) in the true cone by the equivariant lift, the outgoing stable arc is bounded, contraction and the minimum of the Hölder tail with the sup bound cost only logarithmically many dates, and the signed short sum costs \(O(d/N)\). Use (6),(7) before restoring this nonconstant factor. The per-tile bound now carries \(\rho^{-1/2}\le\lambda^{-d/2}e^{10^{-5}d}\). Summing at most \(C\lambda^d\) anchors and the stated tiles proves (4). A bound on the derivative of the long holonomy, a claim of cancellation between tiles, or a global constant physical density is unnecessary.

## Join the two physical shores; remove the macroscopic tail with actual signed data

At fixed precision, 907d3fe2 (6) first allows truncation to \(|r|,|s|\le C_0\log(2N)\) at total error \(O(N^{-5})\) in (1), including absolute values and hinges/placements: a nonzero hinge at our positive \(j\) forces \(r+s\ge d+j\), so an index more negative than this box forces the other to be comparably positive. The known exponential positive-index tail beats all finite-box powers of \(N\) upon taking a fixed large \(C_0\). We do **not** assume this unspecified \(C_0\) small. A second bound sharpens this to the explicit \(30L\) needed for the near-bare geometric rates. At any date in the macroscopic box the genuine Fourier cap and diagonal Gram proof of 907d §1 give
\[
                       |a_{N,d}(r)|\le C N^{19}.                              \tag{9}
\]
Indeed 361c76ec §2 has normalized Wiener norm \(O(m^{18})\) for ONE entire maximal hard flag including both adjacent failures; multiply two such flags and both physical character bounds \(CN\), then take the square root on the original Gram diagonal. This uses full-root coefficients, not an absolute sum over orbits.

For \(30L<s\le C_0\log(2N)\), take a diagonal schedule \(r=s,k=\lfloor m/2\rfloor\), with both durations at least \(\lceil m/2\rceil\). Its signed value is bounded by the true positive mass bd53 (1). Here \(E=2s-d,Q_*=d,B_*=2s\) since \(s\ge2d\). Using 65ef (1),
\[
 |a_{N,d}(s)|\le C \lambda^{d/2-(2\beta-1)s}e^{\omega d/2}+O(e^{-c m/2}).
\]
Consequently the part with a positive index larger than \(30L\), or a negative index smaller than \(-30L\) forcing it, is negligible by (9) even after all polynomial-in-log counts, original \(N^2\), and all stated slips. This argument uses bd53 only on a fixed logarithmic window, not directly on the entire macroscopic diagonal.

In the remaining box choose the actual pair starts at nearest integer \(k=(m+s-d-r)/2\) with a fixed tie rule. Both durations are within \(1/2\) of \((m+r+s-d)/2\), hence admissibly above half for every nonzero hinge. Changing to this representation for each summand is valid by 65ef (1), which matches the same \(a(r)\bar a(s)\) uniformly in \(k\) at the original pin. In bd53 (2) we have \(E=r+s-d\ge j\), \(Q_*=d+(-r)_++(d-s)_+\le 62L+2\), \(B_*\le 62L+2\). Since \(\omega<10^{-5},\ 1-\beta<10^{-7}\), the rescaled remainders per entry are \(O((1+\log N)^2N^{-1.049})+O_M(N^{2-M})\). Its common real multiplier is bounded.

If one index, say \(r\), lies below \(L/2\), its partner is positive, \(s\ge d+j-r\ge .55L\). For \(r\le0\) use (4); for \(0\le r\le L/2\) use the actual small-annulus bound 11f97d1f (6): the bracket's first term is at most \(N^{-.995}\), with the indicated \(N^{.004}\) budget and the genuine imaginary correction. Together these give \(|G(r)|\le C\lambda^{d/2-r}N^{-.98}\). At the other end the actual positive-area shell envelope bb7a §1 (or the absolute bound in the proof of 11f (6)) gives \(|G(s)|\le C\lambda^{d/2-s}e^{10^{-5}(d+s)}\le C\lambda^{d/2-s}N^{.001}\). Thus the absolute signed product after \(N^2\) is \(O(N^{2-.98+.001-1.05})=O(N^{-.029})\). If both indices are at least \(L/2\) but one exceeds \(2L\), the same positive-area bounds at both ends cost at most \(N^{.002}\); now \(r+s-d\ge2.1L\), saving at least \(.098\) powers after \(N^2\). The at most cubic logarithmic count/hinge weight leaves \(O(N^{-.015})\). This proves the claimed total of absolute terms outside the central rectangle. It is not a termwise modulus estimate before quantum interference on one tile.

## Why removing the low thresholds is legal for the spectral measurement

For \(d\le L/10\) start from the triangular-sweep 63d126b3 (2) on the central rectangle. We check that its central contribution at \(0\le j<1.05L\) is already power-small. On that rectangle 226ed1d8 §§2–3 gives summed absolute per-shore error \(\sum_I |NG-W|=O(N^{-.19})\), leading absolute mass \(O((1+\log N)N^{.050001})\) and the central two-flag remainder after \(N^2\) is \(O(N^{-.89})\) even with logarithmic weights as in 63d §1. The true two-shell calendar template is \(W=\sum_X A_X R_d(X)^{-1/2}(D_X(r)-D_X(r+1))\), with \(|D_X(r)|\le C\min(N/R_r(X),R_r(X)/N)\), exact cyclic shell extension to all integer dates, and \(\sum_X R_d(X)^{-1/2}\le C N^{.050001}\). For all positive and negative integer \(r\), \(|\log R_r(X)-r\log\lambda|\le10^{-5}|r|\). In particular the majorant decays geometrically away from a window \([.999L,1.001L]\), with uniform tail costs: for \(r\le .6L\), its sum with any fixed polynomial date weight is \(O(\mathrm{polylog}(N)N^{-.399})\); outside \(I\) it is \(O(\mathrm{polylog}(N)N^{-.499})\). All absolute date moments on the full line are polynomially logarithmic. Thus first extending **only the model** to the full line and taking both finite differences of the hinge, as in 63d §2, leaves the model convolution \(r+s=d+j\) up to \(O(\mathrm{polylog}(N)N^{-.13})\) per low \(j\); the common real multiplier \(1+O(1/N)\) does not affect an upper bound. On this anti-diagonal \(d+j\le1.15L+1\), so at least one date is \(\le.6L\) for large \(N\). The uniform tail above beats the full \(O(N^{.100002})\) mass of root pairs. Each low central hinge is consequently power-small, also after summing these thresholds, the stated slips and \(e^{d/50}\). For the high thresholds replace the central hinge with all of (1) by the exterior estimate; \(e^{d/50}\le N^{.0012}\), and logarithmic counts fit the margin. This proves (2). The ten masses and the two genuine parity waves follow by the same replacement in 63d (3) and 4caa (4): velocities are all within \(10^{-5}\) in exponent of the bare speed, so these windows can be chosen strictly inside the measured range. No claim is made for combined different slips, the unmatched flight complement, or the complete cold BGS law.
