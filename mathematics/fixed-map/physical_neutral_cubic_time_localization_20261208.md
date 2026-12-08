# Signed frequency localization for the actual cubic neutral star

Let \(U=K_NM_N\) be the original fixed-\(\tau\) map at odd \(N\), let \(V=\operatorname{Ad} U\) on traceless operators, and use the exact difference bands \(E_b=D_b|_0\) of the [neutral translation experiment](physical_temporal_affine_offset_ramp_20261208.md). Let \(A_3(m)\) be the expected squared ordinary trace when three clocks are marked, with the center prescribed and two leaves jointly uniform among pairs of remaining clocks. Their auxiliary Weyl translations are averaged subject to zero total translation. The other clocks are the unchanged physical propagator. This is not the bare trace form factor.

Write \(M_\ell=\sum_{(u,v)\ne(0,0)}|T_{u,v}|^\ell\) for the actual kick's Weyl transition matrix. The [fourth-moment estimate](physical_deck_fourth_moment_20261208.md) gives \(M_4=O_\tau(N^{1-\eta})\) for some \(0<\eta<1\). Also \(M_2=N^2-1\), so \(M_3\le\sqrt{M_2 M_4}=O_\tau(N^{3/2-\eta/2})\). By the exact weighted permutation representation \(E_b:W_v\mapsto e_{v,b}W_{Sv+b}\), \(\sum_b\|E_b\|_{S_\ell}^\ell=M_\ell\). The scalar trace contributes exactly one, supported at \(b=0\).

## Exact cyclic average and relative-frequency filtering at one time

Choosing the two other clocks determines precisely three nonnegative gap lengths \(a,c,d\) with sum \(m-3\), and conversely. No factor of three remains:
\[
 A_3(m)-1={1\over\binom{m-1}{2}}
 \sum_b\sum_{a+c+d=m-3}\operatorname{Tr}(V^a E_b V^c E_b V^d E_b).
 \tag{1}
\]
In an eigenbasis of \(V\), where \(x,y,z\) represent three eigenvalues on the unit circle, the temporal kernel before normalization is
\(h_n(x,y,z)=\sum_{a+c+d=n}x^a y^c z^d\), \(n=m-3\). It obeys
\[
  (x-z)h_n(x,y,z)=h_{n+1}(x,y)-h_{n+1}(y,z).
  \tag{2}
\]
This follows either by coefficient cancellation or multiplying the rational generating series in \(n\). Let \(\chi_\delta\) be a smooth angular cutoff equal to one for \(|\arg w|\le\delta\), zero for \(|\arg w|\ge2\delta\), with a fixed rescaled profile. The Wiener norm of \((1-\chi_\delta(w))/(1-w)\) is \(O(\delta^{-1})\), while that of \(\chi_\delta\) is \(O(1)\). For the quotient, the \(L^2\) costs of it and its derivative are \(O(\delta^{-1/2})\) and \(O(\delta^{-3/2})\); Cauchy–Schwarz below and above frequency \(\delta^{-1}\) gives the result. It is defined to be zero near \(w=1\).

Use (2) to extract a far mask on any ratio \(x/z\), with optional near masks on the other ratios. The \(O(m)\) monomials of the numerator and each Wiener monomial give products of powers of \(V\) and the original \(E_b\)'s; trace Hölder costs only \(M_3\) after summing \(b\). Hence for \(m\asymp N\) the signed, softly cut off complement of all three relative angles lying within \(O(N^{-1/2})\) is \(O_\tau(N^{1-\eta/2})\). A telescoping expansion of one minus the product of the three near masks counts the complement without repeated selection. This is cancellation of the actual signed time sum, not a bound for individual placements of the leaves.

## A microscopic-frequency sector after a smooth time average

For \(w\in C_c^\infty((0,\infty))\) define the pair-scale weighted average
\[
 \mathcal P_3=N^{-2}\sum_m w(m/N)(A_3(m)-1).
\]
Its kernel is the sum over the nonnegative gap orthant with coefficients
\(\psi_N(t)=w((t+3)/N)/(N^2\binom{t+2}{2})\), \(t=a+c+d\).
This expression is set to zero outside the positive \(t\asymp N\) support, before interpreting the denominator. The \(j\)-th differences of its zero extension are \(O_{w,j}(N^{-4-j})\). Multiplying by \(1-x\) gives the \(a=0\) face and a difference in the bulk. Applying this in \(k\) distinct coordinates gives total coefficient \(\ell^1\) mass \(O_{w,k}(N^{-1-k})\). Indeed, a summand involving \(\ell\) differences has \(3-k+\ell\) free coordinates of size \(O(N)\). With a far cutoff in a chosen individual coordinate one can divide by \(1-x\) there using functional calculus on \(V\), at operator norm cost \(O(\delta^{-1})\). Optional near cutoffs in the individual coordinates cost \(O(1)\). It follows that if selected variables are restricted to be outside radii \(\delta_j\), their signed contribution is
\[
  O_{w,\tau}\left({M_3\over N}\prod_{j}(N\delta_j)^{-1}\right).
  \tag{3}
\]
In particular choosing \(N^{-1/2}\), \(N^{-3/4}\), \(N^{-5/6}\) respectively for one, two, three simultaneous far variables shows that the three absolute angles about \(1\), in descending order, lie in these three nested collars up to \(O_{w,\tau}(N^{-\eta/2})\) signed error. Here and below a collar is implemented by smooth multipliers, not a hard equality of spectral sums.

Two variants sharpen this geometry. First discard all time tuples with at least one gap below \(2L\), \(L=N^{1/2+\eta/4}\), using smooth cutoff profiles in each coordinate. Their contribution is \(O_{w,\tau}(M_3L/N^2)=O_{w,\tau}(N^{-\eta/4})\), by their fraction at each \(m\). On the retained tuples there are no faces, and taking \(k\) differences in one coordinate costs \(O_{w,k}(L^{-k})\) relative to the original \(O_w(N^{-1})\) coefficient mass. Hence each angle is at most \(O(N^{-1/2-\eta/8})\) up to power-small signed error, using sufficiently large fixed \(k\). Second, at least one gap is macroscopic, at least \(c_w N\) on the support. Partition the time kernel into three smooth pieces, each vanishing unless its selected coordinate is \(\gg_w N\), for example by normalizing the sum of three smooth increasing cutoffs supported away from zero at scale \(N\). Arbitrarily many differences along that coordinate have no faces and each costs \(O_w(N^{-1})\). For any fixed \(\varepsilon>0\), its adjoint spectral angle must therefore be within \(O(N^{-1+\varepsilon})\) of \(1\), up to a power-small total signed error. This gives a truly microscopic collar on at least one of the three adjoint spectral variables.

## Rank bound and an exact clustering dichotomy

For a spectral projection \(P\) of \(V\) of rank \(R\), \(\sum_b\|P E_b\|_{S_2}^2\le R\) because \(\sum_bE_bE_b^*=I\), by unitarity and the weighted permutation entries. For a trace with \(P\) or any bounded spectral multiplier supported on \(P\) at one slot, Hölder with exponents \((2,4,4)\), first on the trace and then in \(b\), bounds the sum by \(R^{1/2}M_4^{1/2}\). Interleaved powers of \(V\) and the other bounded spectral cutoffs do not change this estimate. In particular for every fixed \(\varepsilon>0\) and \(A>0\) the last macroscopic-gap partition gives
\[
 |\mathcal P_3|\ \le\ C_{w,\tau,\varepsilon,A}
 \left(\frac{\sqrt{R(C N^{-1+\varepsilon})M_4}}{N}+N^{-A}\right).
 \tag{4}
\]
Here \(R(\delta)\) counts the traceless adjoint eigenangles in the collar, which are the original ordered phase differences at separation at most \(\delta\), with the scalar mode removed. The \(N-1\) traceless diagonal matrices in any eigenbasis of \(U\) contribute negligibly by this estimate. Extra near-diagonal modes are not assumed negligible; the exact multiplicity of the unit adjoint eigenvalue is not assumed to be \(N-1\).

Let \(Q_N(s)\) count all ordered original phase pairs at circular distance \(\le s\), including the diagonal. For any fixed \(c>0\),
\[
 R(C N^{-1+\varepsilon})\le Q_N(C N^{-1+\varepsilon})
      \le C_{c,C}N^{\varepsilon} Q_N(c/N). \tag{5}
\]
Partition the circle into bins of width between \(c/(2N)\) and \(c/N\). There are \(O_{c,C}(N^\varepsilon)\) allowed relative bin offsets, and for each offset \(j\) the occupancy dot product is bounded by the sum of squared occupancies by Cauchy–Schwarz. Within a bin the phase distances are \(\le c/N\). Thus a single bounded microscopic pair count per level, or even \(Q_N(c/N)=O(N^{1+\kappa})\) for \(\kappa<\eta\), forces \(\mathcal P_3=o(1)\). Conversely a subsequence on which the average stays bounded away from zero forces \(Q_N(c/N)\gg N^{1+\eta-\varepsilon}\) for each fixed \(c>0\) and each sufficiently small \(\varepsilon>0\) on that subsequence. Such clustering is incompatible with convergence to the full sine-kernel pair law. Neither a physical near-pair upper bound at this scale nor the physical nonvanishing of \(\mathcal P_3\) is established here.

A [finite modular replay](../../computations/verification/physical_neutral_cubic_time_replay.py) checks (1), (2), and the difference identities including their faces. It is not a proof of the analytic estimates, the physical near-pair count, or any Lean proposition.
