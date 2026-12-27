# One genuine local Laplace test with finite full-circle Gibbs residual above 0.870 on the first 33 native levels

**Independent reconstruction of the numerical assertion, not of its unspecified earlier test.** At the literal original \(U_N=e^{iN10^{-80}A_N}M_N\), zero character, take the \(33\) dimensions \(N=41^j,\ 1\le j\le33\). There are a single fixed interval \(I=[-20,20]\) and a single nonnegative continuous compactly supported function \(\phi\), common to every one of these dimensions, for which
\[
 P_N\!\left(F_\phi-K^{\rm circ}_{I,N}F_\phi\right)>0.870>
 0.7344,\qquad F_\phi(\xi)=e^{-\langle\phi,\xi\rangle}.
\]
The sign, normalization and kernel are exactly those of TRACE-1555 eq. (13) and TRACE-1584's condition (C), not a total variation statement, an arbitrary local observable, a finite exterior cutoff or an independent replacement of the true exterior. The test is an existence construction depending on the whole finite panel; its frequency may be enormous. It does not assert an effective low-frequency margin, a failure of (C) as \(j\to\infty\), or an asymptotic closed-spectrum counterexample.

## 1. A finite-panel Laplace separation lemma

Let finitely many deterministic circular configurations each have an **integer unfolded circumference** \(N\ge41\). Retain and periodically extend all their actual labels \(x_{N,i}\) in unfolded units. Let the common random origin in each case be uniform. Define \(\chi(y)=(1-4(|y|-20)_+)_+\), so it is 1 on \(I\) and vanishes off \([-20.25,20.25]\), strictly inside one period even for \(N=41\). On the unit circle choose the continuous tent-with-plateau \(g\) with \(0\le g\le1\), equal to 1 for \(\|t\|\le49/1000\), zero for \(\|t\|\ge1/20\), and linear on the intervening intervals. Write \(f(t)=e^{-10g(t)}\) and
\[
 q=\int_0^1 f(t)\,dt\le 1-(98/1000)(1-e^{-10})<903/1000 .
\]
For an integer \(K\) set \(\phi_K(y)=10\chi(y)g(Ky)\).

For every level the conditional full-circle Gibbs interior law, given its realized exterior and count \(k\), has a nonnegative joint \(L^1(I^k)\) density: it is the product of squared inside Vandermonde chords and all inside-to-exterior squared chords over the full original period, normalized; the integral is finite and strictly positive. For \(k=0\) the empty product is 1. The factor of the Laplace test on the untouched exterior is at most 1, and its interior factor is exactly \(\prod_{i=1}^k f(K y_i)\). Average the conditional densities against the original origins with count \(k\), giving one \(L^1\) subprobability density at each positive \(k\). Riemann–Lebesgue (or continuous trigonometric-polynomial approximation of \(f\) followed by the Riemann–Lebesgue lemma on \(I^k\)) gives
\[
 \limsup_{K\to\infty}\ P_N K^{\rm circ}_{I,N} F_{\phi_K}
       \ \le\ \mathbb E_s q^{\,n_s},\qquad n_s=\xi_s(I).
 \tag{1}
\]
Indeed only the simultaneous zero Fourier mode survives; the product integral is \(q^k\) times the mass of that count sector. First fix \(N\) when summing its finitely many count sectors. Since the panel is finite, there is one \(K_0\) beyond which all the inequalities (1) hold with error at most \(1/1000\). No independence among the resampled positions is assumed.

Take an integer \(L>K_0\). By finite simultaneous Dirichlet approximation applied to *all* the numbers \(Lx_{N,i}\), there is an integer \(k\ge1\) with \(\|k Lx_{N,i}\|<1/2000\) simultaneously; e.g., partition the finite torus into boxes of side \(1/2001\) and subtract two of the sufficiently many successive multiples in a common box. Use **this single finite** \(K=kL\) and \(\phi=\phi_K\) at all levels. The original points \(K(x_{N,i}-s)\bmod1\) then all lie within \(1/2000\) of the common \(-Ks\). Periodic images do not change this because \(KN\) is integer. The variable \(Ks\bmod1\) is uniform, so outside a set of origin probability at most \(1/10+1/1000\) the entire test is zero on all labels. In particular
\[
 P_N F_\phi\ge 899/1000.
 \tag{2}
\]
This construction yields an actual **one-particle Laplace test**, unlike using an indicator that a pair has one of the panel's special differences.

## 2. A positive native count bound, using actual finite input

Set \(p=41,\ T=5N/41,\ D=N/T=41/5\). The bare spectrum has \(T\) equally spaced teeth in unfolded units of separation \(D\), with at least eight labels at every tooth (eight primitive split-coordinate cycles), by TRACE-807 §2. An arc of length between \(4D\) and \(5D\) contains four or five bare teeth at a uniformly random origin; the chance it has four equals \(5-\text{length}/D\). We show, uniformly over our actual panel, that
\[
 \mathbb E_s q^{n_s}
  \le {\tfrac18}q^{32}+{\tfrac78}q^{40}+1/128 .
 \tag{3}
\]

**Levels \(1\le j\le29\).** Replay the exact Cayley barrier argument of [TRACE-807 §§1–2](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_41_cayley_spectral_barriers.md) with its \(j=31\) parameters \(\epsilon=1/1600,\gamma=0.9\). The all-level algebra it needs is explicit: the nonzero Weyl labels are primitive modulo 41, and their orbit lengths are exactly \(T\) because the two split multiplier eigenvalues \(\lambda^{\pm1}\) both have order \(T\) and a primitive vector has a unit component. Thus the same HS rail ceiling, Wiener mass \(a<1.151\), and exact bare multiplicities apply. At these smaller levels \(s^2N=10^{-160}N^3\), \(\log T\), and the tangent remainder bound \((as)^3T/(3\epsilon)\) only decrease from their \(j=31\) values. In particular the two one-sided barrier failure fractions are each \(<1.5\cdot10^{-5}\), using the explicit \(W/T<612,\ s^2N<9.75\cdot10^{-11},\ a^2<1.325\) in that proof. Hence all but a fraction \(\beta<3/100000\) of the teeth retain at least eight true fixed-coupling labels within \(\epsilon D\) in unfolded units. Only this statement about *good teeth*, not just a scalar return, is used.

Count the \(m=4\) or \(5\) teeth in the concentric subarc of length \(1999/50=39.98\) of \(I\). It leaves adequate margin: \(\epsilon D<0.01\). The probability of \(m=4\) is less than \(1/8\) because \(39.98>(39/8)D=39.975\). If \(B_s\) selected teeth are bad, the full original count satisfies \(n_s\ge8(m-B_s)\). Convexity on \(0\le B_s\le m\) gives
\[
 q^{n_s}\le q^{8m}+(B_s/m)(1-q^{8m})\le q^{8m}+B_s/4.
\]
By uniform origin, \(\mathbb E B_s=\beta(39.98/D)<5\beta\), so its contribution divided by four is below \(1/128\). This proves (3) on the first 29 levels.

**Levels \(30,31,32,33\).** Work in unfolded shortest-arc distance, with unweighted empirical label measures. TRACE-997 and [TRACE-1013, “Exact finite transport inputs”](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_finite_microscopic_count_and_selected_near_through32.md) give \(W_1<D c_j\) with \(c_j=1345/10^{12},353/10^9,965/10^7\) respectively for \(j=30,31,32\). Every one of these unfolded values is \(<1/4\). [TRACE-1600 §3](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_n33_cartan_transport_upper_palm_tails.md) gives \(W_1<.233+.01614=.24914<1/4\) at \(j=33\), using its true two-leg eigenphase matching, not folding or a scalar recurrence.

Use the same coupling of bare positions \(y_i\) to actual \(x_i\), and count \(M_s=\#\{i:y_i-s\in I,\ x_i-s\notin I\}\). For a displacement \(d_i\) along the circle, the measure of origins that place only the *former* endpoint in the arc is at most \(d_i\); only one boundary is crossed in the exiting direction. Therefore \(\mathbb E_s M_s\le N^{-1}\sum_i d_i<1/4\). The full bare interval of length 40 contains \(m=4\) or 5 teeth, with \(\Pr(m=4)=5/41<1/8\), and hence at least \(8m\) labels. Thus \(n_s\ge(8m-M_s)_+\). Convexity yields \(q^{n_s}\le q^{8m}+M_s/(8m)\le q^{8m}+M_s/32\) (also if \(M_s>8m\)). This proves (3) on the remaining four levels.

Combining (1)–(3) with the fixed \(K\) gives the lower bound
\[
 {899\over1000}-{1\over1000}
 -{1\over8}\left({903\over1000}\right)^{32}
 -{7\over8}\left({903\over1000}\right)^{40}
 -{1\over128}
   > {8706\over10000}>0.7344 .
\]
All displayed decimal finite constants are rational bounds. The choice of \(\phi\) is common but is intentionally tailored to the **finite** panel; the synchronization proof does not choose a single useful frequency on the infinite tower. A large finite residual can therefore coexist with asymptotic condition (C). The branch-#519 unified manuscript audited contained no string '0.7344' or '0.3471'; no identity with the prior agent's particular test is asserted. This independent proof proves that numerical existence claim, for the stronger threshold stated, without relying on the screenshot.
