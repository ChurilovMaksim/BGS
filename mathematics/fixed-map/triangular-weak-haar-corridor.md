# Diffusive-length four-leg observability and the full weak Heisenberg corridor in Hilbert–Schmidt operator norm

**Registry:** BGS-TRACE-1721. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Research draft, 27 December 2026.** A separate asymptotic refinement, not a renaming of the finite n=34–41 packet. It uses the actual common-cover transfer, native small-residual lemma and partial-trace identity from F6/F7, and the stationary-root setup of F8. The new points are the primitive unit-root dichotomy, a triangular distribution of bare dates, a dimension-free power bound and a summable *whole* conditional Fourier diagonal. The norms in the two corollaries differ and must not be interchanged.

## 1. Statement

Use \(p=41,N=p^n,\ B(x)=e^{i\beta A(x)}M_N\) with the actual physical midpoint score in F6. Let \(\mathfrak M^{(2)}_{h,m}\) be the complete, balanced same-return superoperator in the common cover chart at each compatible deck h and time m, as in F6 (the average of conjugation by \((B_m(x)W_{Jh})^{\otimes2}\) on \(D_mx=h/N\)). The Haar moment is its orthogonal comparison projection \(\Pi_{\rm H}\) on the span of identity and swap in \(\mathcal K=\mathrm{End}((\mathbb C^N)^{\otimes2})\). The norm \(\|\cdot\|_{2\to2}\) below is the operator norm on this normalized Hilbert–Schmidt space; \(\|\cdot\|_1\) is the strong trace norm of this \(N^4\)-dimensional **superoperator**, without normalization.

There are fixed absolute \(C,c_0>0\) (depending on the native score and cat but not \(N,\beta,h,m\)) such that all sufficiently large tower N and all real \(0<|\beta|\le10^{-12}\), all compatible h and all integers \(m\ge1\) satisfy
\[
  \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_{2\to2}
        \le C\exp[-c_0 g_N(\beta)(m-1)],\qquad
  \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1
        \le C N^4\exp[-c_0g_N(\beta)(m-1)],
 \quad g_N(\beta)={\beta^2\over(1+\sqrt N\,\beta^2)^2}.
 \tag{1}
\]
In particular at \(m\ge aN\), fixed \(a>0\), the conditional 2→2 error tends uniformly to zero for **every** vanishing sequence \(\beta\to0\) for which \(N\beta^2\to\infty\), even \(\beta=1/\log\log(3N)\) eventually. For the unnormalized superoperator trace norm, hence also the unnormalized fourth trace moment, this proof gives superpolynomial convergence if
\[
      {\min(N\beta^2,\ |\beta|^{-2})\over\log(2N)}\longrightarrow\infty.
 \tag{2}
\]
For example this covers every fixed \(\beta=N^{-a}\), \(0<a<1/2\), and every subpower vanishing \(\beta=N^{-o(1)}\) additionally satisfying \(\beta=o((\log N)^{-1/2})\). It does not assert trace-norm or fourth trace convergence for every slower vanishing \(\beta\). It is not a diamond norm, a statement about one pinned characteristic, any higher tensor degree or the literal fixed \(t=10^{-80}\), \(\beta=Nt\) as \(N\to\infty\).

## 2. Smoothed angular observation without logarithmic loss

Put \(K=\lceil 10^8\sqrt N\rceil\). Use the nonnegative probability measure on dates
\[
  \omega_j=K^{-2}\#\{0\le i,l<K:\ i+l=j\},\qquad
  0\le j\le 2K-2 .
\]
This is an auxiliary deterministic test on the one actual near-mode; it does not change the physical return distribution. It has \(\max\omega_j\le1/K\). For large N, \(2K<P_n=5p^{n-1}\), hence the supported native directions \(v_j=T^j(7,0)\) are distinct. As in F8 the split orbit is additively equivalent to \((u,u^{-1})\), \(u=\mu^j,\ \mu=3+2\sqrt2\); modulo \(q=p^s\), \(\mu\) has order \(P=5p^{s-1}\). Any nonzero conjugation frequency of additive order q has phase \(e_q(Au+B/u)\), with A or B a unit.

Write \(t=\lfloor s/2\rfloor,\ k=s-t\) for \(s\ge2\). The normalized complete twisted coefficient \(c_h\) is the mean of this phase times \(e_P(hj)\) over the period. From F8's exact half-conductor calculation,
\[
 |c_h|\le(p/5)p^{-t} R_t(h),\qquad
 R_t(h)=\#\{u\in(\mathbb Z/p^t)^\times: Au^2+\gamma h u-B=0\},
 \tag{3}
\]
where \(\gamma\) is a unit depending on s but **not** on h or the coset. Indeed \((\mu^5)^{p^{k-1}}=1+p^k\alpha\bmod p^s\) for a unit \(\alpha\), giving the exact character \(e_{p^t}(\alpha^{-1}h x)\) at \(1+p^kx\), and \(\gamma=\alpha^{-1}\). Summing inside each of the five cosets over \(u=u_0+p^kx\) gives the displayed stationary congruence with no logarithm assumption.

Two observations sharpen F8 *together*:

1. If exactly one of A,B is a unit, there is at most **one simple unit root** for any h: for nonunit A, B unit the residue polynomial is linear or has no root; for A unit, B nonunit it becomes \(u(Au+\gamma h)\) modulo p, and at its only possible unit root the derivative is \(Au\ne0\bmod p\). Nonunit stationary roots of the quadratic are **irrelevant** to (3). Thus \(R_t(h)\le1\) in these cases. If both A,B are units, square completion gives \(R_t(h)\le2p^{d_h/2}\), \(d_h=\min(t,\operatorname{val}_p((\gamma h)^2+4AB))\). Now the RHS of \(h^2=-4AB/\gamma^2\bmod p^j\) is a unit. Therefore \(\{h:d_h\ge j\}\) occupies zero or two classes modulo **\(p^j\)**, not just modulo \(p^{\lceil j/2\rceil}\). Both roots in h are simple even when the stationary root in u coalesces.
2. Fourier completion with these triangular date weights yields the majorant \(W(0)=1,\ W(h)\le\min(1,(P/(2K|h|))^2)\) for centered nonzero h. It is the square of the absolute length-K Dirichlet mean, valid also for \(K>P\) and for the convolution of two intervals with the same sign. On any one congruence class of step D,
\[
  \sum_{h\ {\rm in\ class}}W(h)\le 1+{2P\over K D}.
 \tag{4}
\]
Remove the point closest to zero. The ith remaining point by increasing distance has \(|h|\ge iD/2\). The sum of \(\min(1,(P/(KDi))^2)\) is at most the integral of the same decreasing function from 0 to infinity, equal to \(2P/(KD)\). No logarithm or wrap cost appears.

For the two-unit case, use \(p^{d_h/2}=1+\sum_{j=1}^{t}(p^{j/2}-p^{(j-1)/2})1_{d_h\ge j}\) with (4). The weighted layer mass is at most
\[
 1+2P/K+\sum_{j=1}^t (p^{j/2}-p^{(j-1)/2})(2+4P/(K p^j))
 \le 2p^{t/2}+(2+4/(\sqrt p-1))P/K
 <2p^{t/2}+3P/K .
\]
The one-unit case is easier by (4) at D=1. Fourier completion, (3), and \(2p/5<17\) now yield the *log-free* bound
\[
 \left|\sum_j\omega_j e_q(A\mu^j+B\mu^{-j})\right|
   \le 34p^{-t/2}+51\,P/(Kp^t).
 \tag{5}
\]
For \(s\ge12\), \(t\ge6\), \(P/p^t\le\sqrt q\le\sqrt N\) for this p, so (5) is \(<34/p^3+51/10^8<.0005\). For \(1\le s\le11\), the complete **real** mean is below .837803 by the exact small-conductor test (s=1), or at most \(17/41\) by the simple untwisted stationary test for \(s\ge2\). For each fixed first summand i in \(j=i+l\), the incomplete second length-K interval differs from this complete mean by at most \(2P/K\) regardless of its start. Averaging over i preserves this bound. Hence the real smoothed mean is below .84 at all nonzero low frequencies, uniformly for large N. Neither the low real bound nor (5) claims a stronger pointwise estimate for every raw twisted coefficient.

## 3. Weighted mixed energy and full four-leg observability

Put \(\Gamma_{2K}=\{(\mu^j,\mu^{-j}):0\le j<2K\}\bmod N\). The ordered-difference argument in the n34–36 long-orbit packet gives for **every** \(2K<P_n\)
\[
 E^+(\Gamma_{2K})\le2(2K)^2+(p/5)(1+16n)(2K)^3/N .
\]
For clarity, equality of differences from \((u_1,u_2)\) and \((u_3,u_4)\) implies \((u_1-u_2)(u_3-u_1)(u_3+u_2)=0\bmod N\), with the last factor a unit because the order-5 residue subgroup omits minus one. For unequal first two entries, \(v=\operatorname{val}_p(u_1-u_2)\) confines \(u_3\) to one class modulo \(p^{n-v}\). It meets the length-\(2K\) arc at most \(1+2K/P_{n-v}\) times; the remaining parameter is determined. Expanding \(p^v\) by divisibility layers and counting unequal exponent differences divisible by \(P_r=5p^{r-1}\) gives \(\sum p^v\le(1+16n)(2K)^2\). Equal-pair differences contribute a further \((2K)^2\).

Since each \(\omega_j\le1/K\), the weighted matched quadruple sum is at most \(K^{-4}E^+(\Gamma_{2K})\). On each N-dimensional mixed Weyl representation, classical finite trace orthogonality and \(\|V\|^4\le\mathrm{Tr}((V^*V)^2)\) give
\[
 \left\|\sum_j\omega_j W_{v_j}^*\otimes W_{v_j}\right\|^4
 \le 8N/K^2+(8p/5)(1+16n)/K .
 \tag{6}
\]
The decomposition is exact: \(x+y\) is invariant in the paired position coordinates and relative labels are \((a,2b)\), an invertible linear change because N is odd. There are N-dimensional blocks rather than one \(N^2\) cost. The right Weyl family has the same bound. As \(K\ge10^8\sqrt N\), the first term is at most \(8\cdot10^{-16}\), the second tends to zero (\(n=\log_pN\)); thus the mixed spectral norm is \(<.001\) for all sufficiently large N.

Write \(\mathcal C_v X=[W_v\otimes I+I\otimes W_v,X]\). The native four-leg squared identity holds for any probability weights on the bare dates:
\[
 \sum_j\omega_j\|\mathcal C_{v_j}X\|_2^2\ \ge\ .30\|X\|_2^2
 \quad(X\perp I,\mathrm{Swap}) .
 \tag{7}
\]
Here is the quantitative route. The two same-side terms cost at most \(4(.001)\|X\|^2\) by (6). In each fixed total label d the sum of the two opposite-slot potentials is upper bounded by \(4\eta+(1+.84)(1+2p^{22}/N)\), \(\eta=.0005\): in each chart \(R(a)+R(d-a)\le2\eta\) off \(E=\{a:\mathrm{ord}(a)\le p^{11}\text{ or }\mathrm{ord}(d-a)\le p^{11}\}\), and at most \(1+.84\) on it. The chart bases are \((W_a\otimes W_{d-a})\) and the same operators times swap on the right, with overlap \(1/N\). Their E projections have sum norm at most \(1+|E|/N\). At \(d=0\), a=0 vanishes in **each** expectation by orthogonality to I and swap. Subtract twice this potential bound from the diagonal 4, along with the same-side cost, obtaining \(4-8\eta-2(1+.84)(1+2p^{22}/N)-.004>.30\) eventually. The fixed-v output sectors d+v are orthogonal; one can sum the inequalities over d. The shape of the chart proof is unchanged by the nonuniform weights.

## 4. Native near-residual contradiction at the new scale

Use the F7 full-cover quantitative lemma for \(0<|\beta|\le10^{-12}\). Write
\[
 c_\beta={.01\over(1+34K\beta^2)^2},\qquad
 \epsilon=10^{-6}c_\beta\beta^2 .
\]
Then \(0<c_\beta\le.046\). For any weighted unit vector in the complement of the reducing constant-Haar subspace with residual \(\le\epsilon\) at \(|z|\ge1-c_\beta\beta^2\), F7 produces unit \(g\perp I,\mathrm{Swap}\), \(\zeta=z/|z|\), with singleton score \(I(g)\le2.00002c_\beta\) and \(\delta=\|Dg-\zeta g\|\le4.2\beta^2\sqrt{c_\beta}\), \(D=\mathscr R(M_N)\). True native coefficients \(\pm(7,0)\) each have modulus .45, and their commutator norms are equal since the collective Weyl is normal. Hence \(\|\mathcal C_{(7,0)}g\|\le\sqrt{I(g)/.405}\). Exact bare covariance and unitary telescoping give for all \(j\le2K-2\)
\[
 \|\mathcal C_{v_j}g\|\le \sqrt{c_\beta}\,[\,2.223+33.6K\beta^2\,].
\]
Its square is \(\le.01(2.223)^2<.05\), contradicting (7). Thus the unit-circle lower-residual inequality is proved on the entire Haar complement, with \(\epsilon=10^{-8}\beta^2/(1+34K\beta^2)^2\asymp g_N(\beta)\), where the fixed constant \(10^8\) in K enters only the numerical comparison. This bounds all candidate vectors, not only eigenvectors. Taking \(\beta\) smaller at fixed N does not invalidate F7; all constants there are relative to the actual small c.

## 5. Dimension-free power estimate; why the resolvent prefactor is absent

Let \(\mathcal T=\mathscr L_\beta=e^{i\beta\mathscr K}\mathscr L_0\) on F6's full weighted Fourier Hilbert space, with P the base-constant projection **onto the whole internal space**, Q its complement. To avoid a false passage from spectral radius to powers, first establish an independent uniform bound
\[
                 \sup_{j\ge0}\|\mathcal T^j\|\le M              \tag{8}
\]
with absolute M. The split for \(\mathscr L_0\) reduces P,Q; \(\|Q\mathscr L_0Q\|\le20/21\), \(\|\mathscr K\|\le15\) in the weighted norm. Thus \(\|Q\mathcal TQ\|\le q_0<.96\) and \(\|Q\mathcal TP\|,\|P\mathcal TQ\|\le30|\beta|\) throughout our fixed phase window (applied with the corresponding orthogonal projection / bare weight ratio). For **constant initial input**, \(\|P\mathcal T^jP\|\le1\) in the weighted norm, since P has weight one and the *actual* transfer is unitary on ordinary base \(L^2(\mathbb T^2;\mathcal K)\). These ordinary and weighted Fourier coefficients agree on a constant initial input: at each finite j its translates are finite products of entire matrix multipliers on a compact real torus. This assertion is not made for arbitrary weighted initial data. Recursing
\[
 Q\mathcal T^{j+1}P=(Q\mathcal TQ)Q\mathcal T^jP+
                       Q\mathcal TP\,P\mathcal T^jP
\]
gives \(\sup_j\|Q\mathcal T^jP\|\le30|\beta|/(1-q_0)\), and a uniform bound \(M_P\) for \(\|\mathcal T^jP\|\). For initial Q the exact first-P-visit formula is
\[
 \mathcal T^jQ=(Q\mathcal TQ)^jQ+
  \sum_{\ell=0}^{j-1}\mathcal T^{j-1-\ell}P\mathcal TQ
                  (Q\mathcal TQ)^\ell Q .
\]
The Q-prefix terms form a summable geometric series and the P-initiated remaining factors are bounded by \(M_P\). This proves (8) on the entire weighted space, with M independent of N, \(\beta\), the dimension of \(\mathcal K\) and j. In particular it holds after restriction to the reducing complement \(Z\) of the constant-Haar subspace, where \(S=\mathcal T|_Z\).

Here is a self-contained power-from-residual lemma, stronger here than a direct Cauchy prefactor. Suppose \(S\) has \(\sup_j\|S^j\|\le M\) and \(\|(I-e^{-i\theta}S)u\|\ge\epsilon\|u\|\) for all real \(\theta,u\). For integer \(J\ge4\), set \(a_j=\min(j,J-j)\) for \(0\le j\le J\), zero elsewhere. For \(F(\theta)=\sum a_j e^{-ij\theta}S^j u\) the coefficients of \((I-e^{-i\theta}S)F\) are exactly \((a_j-a_{j-1})S^j u\), with zero endpoints. Hilbert-valued finite Parseval gives
\[
 \epsilon^2\sum a_j^2\|S^j u\|^2
   \le \sum |a_j-a_{j-1}|^2\|S^j u\|^2 .
\]
On the left \(\|S^j u\|\ge\|S^J u\|/M\); on the right it is \(\le M\|u\|\). The scalar sums yield \((\sum|\Delta a|^2/\sum a^2)^{1/2}\le 8/J\) (direct even/odd sums, or use the middle half and the unit slope). Thus \(\|S^J\|\le8M^2/(J\epsilon)\). Choose \(J_0=\lceil16M^2/\epsilon\rceil+4\), giving \(\|S^{J_0}\|\le1/2\). Split arbitrary powers into such blocks and one remainder, bounded by M using (8). Since \(\epsilon\le1\), this proves
\[
                       \|S^j\|\le 2M e^{-c' \epsilon j} .\tag{9}
\]
There is **not** a prefactor \(1/\epsilon\) in (9). Neither ordinary unitarity alone nor spectral radius alone would give this estimate on the anisotropic space.

## 6. The actual entire deck partial trace in 2→2

For weighted base index k let \(\iota_k:\mathcal K\to\mathcal H_w\) be the isometric embedding \(v\mapsto w(k)^{-1}e(k\cdot x)v\) and let \(\iota_k^*\) be its Hilbert adjoint. The exact deck translation-plus-Weyl \(\mathscr D_h\) is block diagonal and unitary on each base index. Therefore
\[
   \|\mathcal T\mathscr D_h\iota_k\|
       \le e^{15|\beta|}\,{w(Tk)\over w(k)}
       \le e^{15|\beta|}e^{-|k|_\infty/20}.                 \tag{10}
\]
This includes k=0. Let \(\Pi_*\) be the constant Fourier projection with internal target \(I,\mathrm{Swap}\); it reduces \(\mathcal T\), and \(\mathcal T\Pi_*=\Pi_*\). Each \(\mathscr D_h\) also fixes it pointwise on both sides. For \(m\ge1\),
\[
 (\mathcal T^m-\Pi_*)\mathscr D_h
  =\mathcal T^{m-1}(I-\Pi_*)\mathcal T\mathscr D_h .
\]
By F6's exact matrix-valued partial trace, \(\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\) is the **sum over every** k of \(\iota_k^*(\mathcal T^m-\Pi_*)\mathscr D_h\iota_k\); no distinguished zero block or averaging over decks is substituted. Take its operator norm and sum the individual operator norms. Equations (9)–(10) give
\[
 \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_{2\to2}\le
  2M e^{15|\beta|}e^{-c'\epsilon(m-1)}
                        \sum_{k\in\mathbb Z^2}e^{-|k|_\infty/20}.
\]
The scalar sum is finite and independent of N and h. F6's trace-class identity at each finite N justifies the partial trace, and (10) separately gives uniform absolute convergence in the claimed **operator** norm. No \(N^4\) factor enters before converting to the stronger trace norm, where \(\|E\|_1\le N^4\|E\|_{2\to2}\). This proves (1).

Finally \(g_N(\beta)\asymp\min(\beta^2,(N\beta^2)^{-1})\). For Heisenberg lower clocks the two asymptotic assertions follow, with the dimension factor retained in the strong norm. A model example (independent of this dynamics) illustrating the distinction is \(E_N=\epsilon_N I\) in dimension \(N^4\) with \(\epsilon_N\downarrow0\) slowly: operator-norm smallness alone does not force \(\mathrm{Tr}E_N\to0\). No missing trace/diamond control is ascribed to the weak-norm result.
