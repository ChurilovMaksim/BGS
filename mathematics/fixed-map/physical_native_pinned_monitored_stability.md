# Hilbert--Schmidt stability of the physical monitored-return statistic

**BGS-TRACE-761.** For the original zero-character fixed-strength map
\(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), the leading fixed-time sheet kernel is a valid substitute for the monitored first-return mean at radius \(e^{-A/\sqrt N}\) with a sufficiently large fixed \(A\). This removes the operator-norm precision requirement from that comparison. It does not show decay of the return mean, evaluate the unmarked form factor, or assert Heisenberg-time agreement of the two operators.

## M1. Monitored statistic

For \(Q_a=I-|a\rangle\langle a|\) and, initially, any unitary \(U\) of dimension \(N\), put
\[
 f_{U,a}(z)= z\langle a,U(I-z Q_a U)^{-1}a\rangle,\qquad
 R_U(z)=(I-z U)^{-1},\qquad h_{U,a}=(R_U)_{aa}.
\]
Thus the coefficient of \(z^m\) detects a return to the initial site at step \(m\), after projecting away that site at every intervening step. Resolvent algebra gives
\[
 (I-z Q_aU)^{-1}|a\rangle=R_U|a\rangle/h_{U,a},\qquad
 f_{U,a}=1-h_{U,a}^{-1}.                                           \tag{M1}
\]
For \(0\le r<1\) define the nonnegative observable
\[
 \mathcal R_N(U;r)=\frac1N\sum_a\int_0^{2\pi}
                    |f_{U,a}(r e^{i\theta})|^2\,\frac{d\theta}{2\pi}.
\]
For a unitary this is the mean monitored probability of return before an independently chosen geometric clock with survival \(r^{2m}\). Indeed the sum of the coefficient moduli squared is at most one by the norm-loss telescope for powers of \(Q_aU\); Parseval gives the weighted probability.

## M2. An averaged stability bound

Let \(V\) be any second matrix of dimension \(N\) with \(\|V\|\le b\), \(b>0\). Set \(E=V-U\), \(r'=rb<1\). The formula defining \(f_{V,a}\) is used only at radii with \(r\|V\|<1\). The exact difference is
\[
 f_{V,a}(z)-f_{U,a}(z)
  =z\langle a,(I-z VQ_a)^{-1}E(I-zQ_aU)^{-1}a\rangle .             \tag{M2}
\]
For example, multiply the difference of the two resolvent expressions before taking the site matrix element, on its left by \(I-zVQ_a\) and on its right by \(I-zQ_aU\); the remaining factor is \(V-U\).

For any contraction \(W\) and \(|w|<1\), writing \(G=(I-w W)^{-1}\), one has
\[
 G+G^*-I=G(I-|w|^2 W W^*)G^*
         \ \ge (1-|w|^2)GG^* .
\]
In particular \(\Re G_{aa}\ge 1/2\), and the row analogue of (M1), with \(W=V/b\) and \(w=bz\), gives
\[
 \big\|\langle a|(I-zVQ_a)^{-1}\big\|^2
  \le \frac{2\Re G_{aa}-1}{(1-r'^2)|G_{aa}|^2}
  \le \frac1{1-r'^2}.
\]
Using (M1) for the right endpoint and summing (M2) gives
\[
 \frac1N\sum_a\int |f_{V,a}-f_{U,a}|^2
 \le \frac{4r^2}{N(1-r'^2)}
       \int\|E R_U(r e^{i\theta})\|_{\mathrm{HS}}^2\,\frac{d\theta}{2\pi}
 = \frac{4r^2\|E\|_{\mathrm{HS}}^2}{N(1-r'^2)(1-r^2)}.              \tag{M3}
\]
The last equality is Fourier orthogonality and \(\|EU^j\|_{\mathrm{HS}}=\|E\|_{\mathrm{HS}}\). All Hilbert--Schmidt norms here are unnormalized. Minkowski bounds the difference of the two square roots \(\sqrt{\mathcal R_N}\) by the square root of the right side. For unitary \(V\), at \(r=e^{-1/\sqrt N}\), the multiplier of \(\|E\|_{\mathrm{HS}}\) is \(1/(\sqrt N\sinh(1/\sqrt N))\le1\). This is an averaged estimate, not a bound for one selected site.

## M3. Nuclear and low-rank perturbations

When both \(V,U\) are unitary there is also a nuclear-norm bound, which permits errors of order one on a small subspace. By (M1), \(|f_{V,a}-f_{U,a}|^2\le8|(R_V-R_U)_{aa}|\): use the two lower bounds \(|h|\ge1/2\) and the upper bound \(|f_{V,a}-f_{U,a}|\le2\). The sum of absolute diagonal entries is at most the nuclear norm. For a singular-value decomposition \(E=\sum_j s_j u_j v_j^*\), the resolvent identity gives
\[
 \int\|R_V-R_U\|_1\,\frac{d\theta}{2\pi}
  \le r\sum_j s_j\int\|R_Vu_j\|\,\|R_U^*v_j\|\,\frac{d\theta}{2\pi}
  \le \frac{r\|E\|_1}{1-r^2}.
\]
The last step is Cauchy--Schwarz and Fourier orthogonality for each unit singular vector and its unitary powers. In particular
\[
 \left|\sqrt{\mathcal R_N(V;r)}-\sqrt{\mathcal R_N(U;r)}\right|
  \le \left(\frac{8r\|V-U\|_1}{N(1-r^2)}\right)^{1/2}.          \tag{M3a}
\]
This gives stability at \(r=e^{-1/\sqrt N}\) under nuclear error \(o(\sqrt N)\), independent of (M3).


When both \(V,U\) are unitary and \(\operatorname{rank}(V-U)\le d\), the difference \(R_V-R_U\) has rank at most \(d\) and operator norm at most \(2/(1-r)\) on the circle. From (M1), \(|f_{V,a}-f_{U,a}|\le4|(R_V-R_U)_{aa}|\) and also \(|f_{V,a}-f_{U,a}|\le2\), since both functions are Schur. The sum of absolute diagonal entries is at most the trace norm, yielding
\[
 |\sqrt{\mathcal R_N(V;r)}-\sqrt{\mathcal R_N(U;r)}|
       \le 4\sqrt{d/(N(1-r))}.                                    \tag{M4}
\]
More generally, for the two unitaries let \(s_1\ge\cdots\ge s_N\) be the singular values of \(V-U\). Since \(U^*V-I\) is normal, replacing only the \(d\) largest rotation eigenvalues of \(U^*V\), and acting as the identity on the other eigenvectors, gives an intermediate unitary. Apply (M4) to the rank-\(d\) part and (M3) to the remaining tail:
\[
 |\sqrt{\mathcal R_N(V;r)}-\sqrt{\mathcal R_N(U;r)}|
 \le4\sqrt{d/(N(1-r))}
       +\frac{2r}{\sqrt N(1-r^2)}
                       \left(\sum_{j>d}s_j^2\right)^{1/2}.
\]
At the monitored scale this permits a change of rank \(o(\sqrt N)\) together with \(o(1)\) Hilbert--Schmidt tail. In particular a matrix change of low rank *before* exponentiating a Hamiltonian cannot be substituted without a separate estimate for its unitary time step.

## M4. Application to the actual leading phase kernel

Let \(V_N^{\rm lead}\) be the explicit one-step matrix in (8.1)--(8.2) with \(R=1\) of [the fixed-power sheet construction](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md). It is the leading finite sum of phases of the original kick and bare chirp, not a changed classical map or coupling. That construction proves
\(\|V_N^{\rm lead}-U_N\|_{\mathrm{HS}}=O(N^{-1/2})\)
and therefore \(\|V_N^{\rm lead}\|\le1+C/\sqrt N\) for a fixed \(C\).
At \(r_N=e^{-A/\sqrt N}\) with any fixed \(A>\max(1,C)\), take \(r'_N=r_N(1+C/\sqrt N)\). Then both \(1-r_N^2\) and \(1-r_N'^2\) are comparable to \(N^{-1/2}\). By (M3),
\[
 \left|\sqrt{\mathcal R_N(V_N^{\rm lead};r_N)}
                -\sqrt{\mathcal R_N(U_N;r_N)}\right|=O_A(N^{-1/2}).
\]
No polar correction is needed at this slightly smaller radius. Alternatively, the polar unitary of the leading kernel is a nearest unitary in Hilbert--Schmidt norm and has the same \(O(N^{-1/2})\) error; (M3) applies to it at \(e^{-1/\sqrt N}\).

The physical coefficient square sum is at most one, so Hölder gives
\(\mathcal R_N(U_N;e^{-1/\sqrt N})\le
\mathcal R_N(U_N;r_N)^{1/A}\).
Consequently decay at \(e^{-1/\sqrt N}\) is equivalent to decay for the *explicit leading kernel* at \(r_N\). The inequality does not claim that either side tends to zero. It also does not justify replacing the prescribed map by another quantization in the full signed band at times of order \(N\).

For the specific principal four-sheet matrix \(W_{0,N}\)
of [the polar-WKB comparison](polar_wkb_quantization_stability.md),
the existing estimate \(\|W_{0,N}-U_N\|_{\rm op}=O(N^{-1})\)
also gives \(\|W_{0,N}-U_N\|_{\rm HS}=O(N^{-1/2})\).
Its norm bound \(1+O(N^{-1})\) permits \(A=1\) directly
in (M3), without polar correction. This is an application to
the monitored statistic of that earlier construction, not a
new WKB remainder estimate. The previously proved unmarked
comparison through \(O(N^{-2})\) matrix approximants
(TRACE-115/116) is unchanged.

There is a second physical use of (M3a). For the weak Jacobi layers of [TRACE-755](physical_native_pinned_return_channels.md) around \(\mathcal Z=(\tfrac17\mathbb Z/\mathbb Z)\cup\{\tfrac12\}\), the elementary quadratic-vanishing estimate H2 gives \(\|B\|_1\le C L^3/N^2\) for any selected deletion or real attenuation within \(L/N\) of those zeros. This part of H2 uses only the number of selected bonds and their size, and also holds throughout \(1\le L=o(\sqrt N)\). For the actual interpolating unitary \(V=e^{i\tau N(A_N-sB)}M_N\), \(0\le s\le1\), Duhamel gives \(\|V-U_N\|_1\le C|\tau| L^3/N\). Hence at \(r=e^{-1/\sqrt N}\)
\[
 \left|\sqrt{\mathcal R_N(V;r)}-\sqrt{\mathcal R_N(U_N;r)}\right|
           \le C\sqrt{|\tau|}\,(L/\sqrt N)^{3/2}=o(1).
\]
This comparison is uniform over the chosen weak layer and the interpolation. It does not claim that deleting an ordinary, nonweak bond induces a low-rank change of the evolved unitary, or that the cut first-return mean vanishes.

## M5. A related microscopic resolvent comparison

For the unpolarized principal \(W_{0,N}\) just described, the same source
gives \(W_{0,N}^*W_{0,N}=I+O_{\rm op}(N^{-2})\).
At \(r=e^{-1/N}\) define
\[
 p_a(U;\theta)=(1-r^2)\|(I-r e^{i\theta}U)^{-*}e_a\|^2
\]
and the analogous quantity for \(W_{0,N}\). The inverse identity,
\(\|W_{0,N}-U_N\|_{\rm op}=O(N^{-1})\), and the bounds
\(\|(I-r e^{i\theta}W_{0,N})^{-1}\|,\|(I-r e^{i\theta}U_N)^{-1}\|
 =O(N)\) give a constant-factor comparison of these two nonnegative
quantities for every \(a,\theta\), in both directions. Also
\(\int p_a(W_{0,N};\theta)\,d\theta/(2\pi)=1+O(N^{-1})\) uniformly,
by Fourier orthogonality and the two singular-value bounds on
\(W_{0,N}\), summed against \((1-r^2)r^{2m}\).
Thus the averaged weighted tail condition
\[
 \frac1N\sum_a\int p_a(U;\theta)
     {\bf1}_{p_a(U;\theta)>\delta\sqrt N}\,\frac{d\theta}{2\pi}
 \longrightarrow0\quad\text{for each fixed }\delta>0
\]
holds at one endpoint if and only if it holds at the other. This is
a transfer of a test, not a proof of the test for the original family.
