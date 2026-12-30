# Deterministic near-macroscopic Weyl occupation on every logarithmic window, including every narrow physical charge

In the original odd-level fixed kicked map let \(Q=\operatorname{Ad}U_N\) on the true Hilbert–Schmidt Weyl space. All norms are its operator or vector norms; normalized versus ordinary HS makes no difference to the inequalities. Let \(\Pi_\perp\) discard the scalar/Bell Weyl and let \(H_R\) be the orthogonal projection onto centered modular Weyl labels \(u_N(d)\le R\), where \(u_N(d)=\min_{z\in\mathbb Z^2}|d+Nz|\). No measurement is made in any of the trajectories in the conclusions. For constants \(A,C,c>0\), all sufficiently large native levels, and every radius \(2\le R\le N/(\log N)^A\), put \(L_N=\lceil C\log N\rceil\). Then for **every** integer \(t\),
\[
 {1\over L_N}\sum_{j=t+1}^{t+L_N}Q^{-j}(I-H_R)Q^j
 \ \ge\ c\left({\log(N/R)\over\log N}\right)^2\Pi_\perp.       \tag{1}
\]
In particular for each fixed \(\beta<1,\ 0<\beta\), **every** true initial traceless state has a fixed positive fraction of its squared Weyl mass beyond \(N^\beta\) on average over every logarithmic window. Equivalently a fixed fraction of its dates have a fixed positive amount of that mass, with constants allowed to depend on \(\beta\). This is an unaveraged original unitary operator inequality, not a survival probability along a monitored path.

Write \(\omega_N=\log(N/R)/\log N\). For a spectral arc of \(Q\) of angular radius \(\Delta\le c'\omega_N/L_N\), its exact spectral projection \(E\) on the traceless space satisfies
\[
 E(I-H_R)E\ \ge\ c''\omega_N^2 E .                               \tag{2}
\]
This covers *every vector* in every such actual charge band (including a centered stationary space or a microscopic \(1/N\) band), arbitrary multiplicities, and every actual traceless eigenspace. These are positive observation and restricted-norm bounds, not statements about the number or angular spacings of the original eigenvalues. In particular (1) does not by itself give a spectral-statistics universality limit.

## One genuinely native weighted comparator and a short propagation estimate

Use the true symmetric periodized Gaussian multiplier of TRACE1325, at inverse scale \(D=\sqrt{RN}\):
\[
 d_D(d)=\frac{\sum_z e^{-|d+Nz|^2/D^2}}{\sum_z e^{-|Nz|^2/D^2}},
 \quad K=d_D^{1/2},\qquad S=KQK .
\]
This auxiliary is used only to prove a sparse projection estimate. Its noise is **not** inserted in (1). In the range under consideration \(D\to\infty\), \(N/(D\sqrt{\log N})\to\infty\) for \(A>1\), so the genuine simultaneous small-noise native theorem applies. Its proof provides fixed \(p,C_0>0,\ 0<r<1\) and positive diagonal weights \(q=q_{p,N}\) such that, on the traceless space,
\[
 \Vert q S^k q^{-1}\Vert\le C_0 r^k,\qquad
 q(d)+q(d)^{-1}\le C_0(1+u_N(d))^p.                              \tag{3}
\]
Specifically these are TRACE1325, “Logarithmic relaxation and uniform all-clock noisy correlations”, the weighted-resolvent circle estimate for the actual symmetric matrix, also written in the proof of TRACE1328, “Optimal relaxation across the full simultaneous noise scale”. The chosen circle lies strictly outside the actual traceless classical spectral radius. The weight construction is fixed before the choice of admissible radii. Uniformity here follows also sequentially: any violating sequence of such \(R,N\) continues to satisfy both displayed small-noise conditions, with the same fixed conic weight and limiting transfer. For nonoccurring levels one can extend the sequence by an arbitrary admissible scale.

For the actual finite modular first Sobolev norm \(\|f\|_{H_*^1}^2=\sum_d(1+u_N(d))^2|f_d|^2\),
\[
 \|Q^k f\|_{H_*^1}\le C_1^k\|f\|_{H_*^1}.                        \tag{4}
\]
Indeed the bare linear label map increases \(1+u_N\) by a bounded multiplicative factor. In the exact kick generator each fixed Fourier jump \(u\) has coefficient bounded by \(C(1+u_N(d))\) by the true sine formula; ordinary choices of phases at a fold have modulus one. The shortest modular distance is Lipschitz under the fixed shift. Thus the commutator of the weight \(1+u_N\) with the generator followed by the inverse weight has bounded row and column sums independently of \(N\). The unweighted generator is skew-Hermitian. The weighted evolution is its sum with a bounded perturbation, and integration over one fixed kick gives (4). This is a whole-input operator estimate, not a sum of individual column norms.

For each centered label \(d\), \(0\le 1-K(d)\le C(1+u_N(d))/D\) uniformly. For \(u_N(d)\ge D\) use the contraction bound. Otherwise use the principal Gaussian term and bound the replica tail by \(C e^{-c(N/D)^2}\), uniformly less than \(D^{-1}\) in our range by increasing \(A\). Positivity and \(d_D\le1\) follow from the positive Fourier representation in TRACE1325. In particular for every \(k\ge0\),
\[
 \|(I-K)Q^kH_R\|\le C C_1^k (1+R)/D .
\]
Since \(S\) is a contraction, telescope its \(h\)th power about the actual \(Q\) and use \(Q-KQK=(I-K)Q+KQ(I-K)\). Absorbing the sum into an exponential gives the full native one-block estimate
\[
 \|(Q^h-S^h)H_R\|\le C e^{C_2 h}(1+R)/D.                          \tag{5}
\]
There are no restrictions such as \(R=o(N^{2/3})\) from a one-step leading-order Egorov expansion, because everything in (5) is a finite quantum operator. In particular this argument never uses a high-frequency unweighted classical approximation to the exact unitary.

## Finitely or sparsely many tests, followed by removal of every test

Put \(g=\log(N/R)\), \(h=\lfloor\kappa g\rfloor\) for a sufficiently small fixed \(\kappa>0\), and take
\(J=2+\lceil C_3[1+\log(2+R)/h]\rceil\), with \(C_3\) sufficiently large independently of \(R,N\). In our range \(h\to\infty\), \(h\asymp g\), \(J\asymp1+\log(2+R)/g\), \(Jh\asymp\log N\). Because \(H_R\) commutes with \(q\), (3) and \(\|S\|\le1\) give
\[
 \Vert(S^h H_R)^J\Vert_{\perp}
 \le C(1+R)^{2p}(C_0r^h)^{J-1} <1/4 .
\]
To see exactly why the polynomial cost is paid only once, leave the first \(S^h\) in its unweighted norm, insert \(q^{-1}\) next to the first \(H_R\) and \(q\) next to the last \(H_R\); the interior is a product of the \(J-1\) weighted powers and commuting orthogonal projections. For large \(h\) absorb \(C_0\) into half the decay exponent. From (5), \(J\) times the one-block replacement error is \(O(J e^{-g/4})=o(1)\), taking \(\kappa\) small and then \(A\) large in \(g\ge A\log\log N\). All original and comparison factors are contractions in unweighted space. Consequently
\[
 \|(Q^h H_R)^J\|_\perp \le 1/2 .                                  \tag{6}
\]
The rightmost factor here tests at date zero. For any unit traceless \(w\), telescope (6) against the *unitary* \(Q^{hJ}\) from the right:
\[
 1/2\ \le\ \sum_{i=0}^{J-1}\|(I-H_R)Q^{ih}w\|,
 \qquad
 \sum_{i=0}^{J-1}\|(I-H_R)Q^{ih}w\|^2\ge {1\over4J}.               \tag{7}
\]
In particular the values on the right are on the true unmeasured trajectory, not on successive postselected survivors. Apply (7) to \(w=Q^{t+1+a}v\) for each \(0\le a<h\). Those grids partition the entire consecutive block of \(Jh\) dates, giving a total \(\ge h/(4J)\). Extend it by nonnegative terms to the uniform \(L_N\ge Jh\), with \(Jh/L_N\) bounded below (since \(J h\asymp\log N\)). This gives (1) on the traceless space. Every summand kills the scalar and is positive, which establishes the full operator inequality.

Finally for a unit vector in the arc in (2), centered at \(e^{i\theta}\), the spectral theorem gives \(\|(Q^j-e^{ij\theta})v\|\le j\Delta\). Therefore the square root of the mean occupation on the first \(L_N\) dates is at most \(\|(I-H_R)v\|+L_N\Delta\). By (1) that same square root is at least \(\sqrt c\,\omega_N\); choose \(c'<\sqrt c/2\) and square. This concludes (2). The bound remains compatible with unitarity, arbitrary spectral degeneracy, and large excursions of a single state at particular dates.
