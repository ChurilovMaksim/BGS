# Physical elimination of adaptive sparse coordinate-pair masks

4 December 2026. Actual fixed odd-\(N\) midpoint model, \(\tau=10^{-80}\). No spectral independence, no Haar replacement, no shrinking coupling.

**Theorem.** Let \(I\) be any integer interval of length \(O(N)\), not necessarily starting at zero. Uniformly in all position indices \(i,j\),
\[
 \sum_{m\in I}|(U_N^m)_{ij}|^2\ll 1+|I|/\log N .
\]
For \(I=(N,2N)\cap\mathbb Z\), any set \(E_N\) of ordered coordinate pairs (possibly chosen using the entire sequence \(U^m\) before summing, then fixed across \(m\)), and each bounded \(w\),
\[
 N^{-2}\sum_{m\in I}|w(m/N)|\sum_{(i,j)\in E_N}
 |(U^m)_{ii}\,\overline{(U^m)_{jj}}|
 \ll \|w\|_\infty\,|E_N|/(N\log N).
\]
Thus every such set of \(o(N\log N)\) coordinates is negligible, not just \(O(N)\). In fact each paired coordinate may use **two arbitrary, not necessarily diagonal matrix entries**. On a partition into intervals of length comparable to a small fixed multiple of \(\log N\), a time-dependent support can also vary within each block if \(E_b\) denotes the union of all its supports in that block: the bound is \(\ll N^{-2}\|w\|_\infty\sum_b|E_b|\). No assertion for an arbitrary independently chosen support of size \(o(N\log N)\) at each individual time.

### Step 1: a uniform short-time physical dispersive seed
The [fixed-map model](fixed_map_path_model.md) defines the exact midpoint Weyl basis, \(g\) with finite Fourier support and \(\|DX_g\|\le3000\), and the pullback convention \(G=S\circ\Phi_g^{\tau/(2\pi)}\) under \(U_N(\cdot)U_N^*\). Every entry of \(DG\) exceeds 1: the smallest entry of \(S\) is 2 and \(\|D\Phi_g^{s}-I\|\le e^{3000|s|}-1\), far inside the necessary margin. Thus the lifted first coordinate of \(G^k(q,p)\) has positive \(p\)-derivative at least 1 for \(k\ge1\). Its lift changes by \((S^k)_{12}\) as \(p\) ranges over one period (the kick lift is identity on lattice increments). Since \(\|S^k\|\ll 6^k\), for each arc of length \(\delta\) the total \(p\)-measure of its inverse image at any fixed \(q\) is at most \(C6^k\delta\). Indeed, at most \(|(S^k)_{12}|+2\) real translates meet the monotonically traversed interval, and each intersection has inverse length at most \(\delta\).

For each \(j\) use a smooth \(0\le b_j(q)\le1\) supported in a \(2\delta\)-neighborhood of \(q_j=j/N\), equal to 1 at \(q_j\), with \(\|b_j\|_{C^8}\ll\delta^{-8}\) uniformly in \(j\). It quantizes to the exact nonnegative diagonal multiplier. Hence
\[
 |(U^k)_{ij}|^2 \le \langle e_i,\,U^k\operatorname{Op}_N(b_j)U^{-k}e_i\rangle .
\]
For clarity, the one-step operator Egorov error is \(\ll N^{-2}\|f\|_{C^8}\): the finite midpoint Weyl commutator compares \(N\sin(\pi\omega(u,v)/N)\) with \(\pi\omega(u,v)\), with difference bounded by \(C N^{-2}|u|^3|v|^3\). Summing against the finitely many \(g\)-modes and smooth \(f\)-modes gives the norm estimate, since \(\sum_v(1+|v|)^3|\widehat f(v)|\ll\|f\|_{C^8}\). The finite Weyl operators all have norm one even before reduction of integer labels. Duhamel along the fixed smooth kick and exact cat Weyl covariance prove the one-step bound. With \(A_8\ge2\) an operator norm upper bound for pullback by \(G\) on \(C^8\), iteration costs at most \(C N^{-2} k A_8^k\|b_j\|_{C^8}\) (absorbing a fixed one-step factor into \(C\)). This is an actual conjugation estimate, not a phase linearization of \(U^k\).

In the position state the Weyl diagonal is zero unless the momentum-index shift is a multiple of \(N\); zero shift gives precisely the \(p\)-average evaluated at \(q_i\). All nonzero multiples together give at most \(C N^{-5}\|b_j\circ G^k\|_{C^8}\) by the lattice tail over modes of size at least \(N\). Take \(\delta=N^{-1/20}\) and \(H=\lfloor c\log N\rfloor\) for any sufficiently small fixed \(c>0\) with \(c\log6\le1/40\) and \(c\log A_8\le1/20\). Thus the short dispersion bound
\[
 \sup_{i,j,\ 1\le k<H}|(U^k)_{ij}|^2=O(N^{-1/40})
\]
holds uniformly, from \(6^k\delta\), operator Egorov, and the alias tail. No arithmetic condition besides the original odd-\(N\) Weyl quantization is needed.

### Step 2: translate the estimate to any block, also for off-diagonal entries
Write the spectral projectors \(P_\alpha\) of the actual unitary, with eigenphases \(\theta_\alpha\) and \(w_{i\alpha}=(P_\alpha)_{ii}\ge0\). Set
\(F_H(t)=\sum_{|k|<H}(1-|k|/H)e^{ikt}\ge0\).
For \(c_i(m)=(U^m)_{ii}\), the Fejér quadratic form at zero is
\[
 L_i=\sum_{\alpha,\beta} F_H(\theta_\alpha-\theta_\beta) w_{i\alpha}w_{i\beta}
 =1+2\sum_{k=1}^{H-1}(1-k/H)|c_i(k)|^2=1+o(1)
\]
uniformly in \(i\) by Step 1. For every integer center \(m_0\) and every \(i,j\), expand
\(\sum_{|k|<H}(1-|k|/H)|(U^{m_0+k})_{ij}|^2\).
Use the projector inequality \(|(P_\alpha)_{ij}|\le\sqrt{w_{i\alpha}w_{j\alpha}}\), remove the unimodular factor \(e^{im_0(\theta_\alpha-\theta_\beta)}\), and apply Cauchy–Schwarz in \((\alpha,\beta)\) with the **positive** kernel \(F_H\). This yields an upper bound \(\sqrt{L_i L_j}\). On \(|k|\le H/2\) the Fejér coefficients are at least \(1/2\). Covering the exact integer set in \(I\) by \(O(1+|I|/H)\) such blocks proves the first assertion, including abrupt or open endpoints. Cauchy in time bounds the summed absolute product for any two entries per block by \(O(1)\). Summing those bounds over any selected fixed set, or over the union of supports within each block, proves the rest.

This does not follow from near-flat \(|U_{ab}|\) for the one-step matrix alone. It uses short physical logarithmic dispersion plus spectral positivity to control long windows. No inference about the sign of the dense \(N^2\)-coordinate aggregate, or about a moving operator-norm projection, follows. This is separate from signed classical orbit-displacement families. The core theorem will hold for any fixed sufficiently smooth midpoint kick preserving the strictly positive derivative cone; the stated literal model satisfies all bounds by direct norm estimates.
A further time-dependent quadratic variant: put c(m)_i=(U^m)_{ii}. For any (possibly adaptive at every m) matrices W_m with sup_m||W_m||_op≤B_N, the normalized sum of |c(m)^*W_m c(m)| over m in the original window is O(B_N/log N), since ∑_m||c(m)||_2²≪N²/log N by the theorem. Thus o(log N) operator-norm weights can vary arbitrarily with time. The all-ones physical readout has norm N and is not in this class. The same arithmetic-free translated Fejér idea exists for scalar p_m in [resolvent frontier](fixed_map_resolvent_frontier.md); the new input here is uniform coordinate dispersion, and the off-diagonal weighted sandwich extends the long averaged bound to all individual matrix entries.

The [exact synthetic replay](../../computations/verification/physical_adaptive_pair_fejer_replay_2026-12-04.py) passes normal Python and `-OO`: 11,952 translated weighted inequalities (9,792 off-diagonal) and the same number of central block estimates, using nonuniform rational orthogonal bases, fourth-root phases and Fraction arithmetic. It checks the shifted Fejér interface, not physical dispersive or asymptotic statements.
