# Four winding fibres: quantitative separation of the actual smoothed factorial kernels

**BGS-TRACE-613.** 12 December 2026. **Scope.** The signed trace of a difference of positive pair kernels is the exact smoothed four-color subtotal at the pinned coupling. We prove that both signs of that difference have mass bounded below at the target normalization, even after deleting equal labels. If the pinned third factorial test stays bounded, its positive and negative parts recover the two separate positive masses up to a vanishing error. None of this determines the signed trace. This is an obstruction to a positive operator comparison, not a proof or disproof of TRACE-005.

Use the actual fixed \(\tau=10^{-80}\), every odd \(N\ge3\), and the convention of the [signed four-fibre identity](physical_native_four_fibre_cross_color.md). All asymptotics below are as \(N\to\infty\). Write \(e(x)=e^{2\pi i x}\). The fibre \(\mathcal H_\xi\), \(\xi\in(\mathbb Z/2)^2\), has character \(R_n=(-1)^{\xi\cdot n}\), and \(U_\xi\) denotes the descent of the same plane operator \(\zeta_N V\); \(U_0\) is the original pinned operator. In particular these are four powers of genuine one-step maps, not a growing set of clock-dependent characters.

## 1. Statement and normalization

Here the fibres are identified by **microscopic** translations, not the half-period symbol translations. For a half-integral Fourier frequency \(v=(k,l)\), let
\[
 W_v=\mathcal T_{(-l/N,k/N)},\quad r_\xi=(\xi_q/2,\xi_p/2),
 \quad B_\xi=W_{r_\xi}|_{\mathcal H_0},\quad
 V_\xi=B_\xi^* U_\xi B_\xi .
\]
Then \(B_\xi:\mathcal H_0\to\mathcal H_\xi\) is unitary and \(V_0=U_0\). Indeed \(R_nW_v=e(-n\cdot v)W_vR_n\); the shifted comb coefficients change by a permutation and unit phases. All kernel operators below act on the \(N^2\)-dimensional space \(\mathscr E=\operatorname{End}(\mathcal H_0)\), with inner product \(\mathrm{Tr}(B^*C)\). Write \(\mathrm{Tr}_{\mathscr E}\) for its ordinary unnormalized trace. Unlike the scalar trace, the trace norm of a difference of operators depends on the inter-fibre identifications. A class of allowable changes is given in §6; there is no assertion for arbitrary eigenbasis matching.

Let \(b\ne0\) be any admissible TRACE-005 test: real nonnegative Schwartz, \(\sup b<1\), \(\widehat b\in C^\infty_c\). Define
\[
 w(t)=|\widehat b(t)|^2,\quad
 K(s)=\int_{\mathbb R}b(x)b(x+s)\,dx,\qquad
 k_N(u)=\tfrac12\sum_{\ell\in\mathbb Z} K(N(u+\ell))
       =\frac1{2N}\sum_{m\in\mathbb Z}w(m/N)e(mu),\quad C_{b,N}=k_N(0).
\]
Here \(K\) is Schwartz and **strictly positive at every finite** \(s\): the nonzero bandlimited \(b\) is real analytic with isolated real zeros, and nonnegative. Put \(\kappa_b=\min_{|s|\le2}K(s)>0\). We have \(0\le k_N\le C_{b,N}=O_b(1)\), and \(k_N(u)\ll_{b,A}(1+N\|u\|_{\mathbb R/\mathbb Z})^{-A}\).

Choose any orthonormal eigenbasis \(e_i^\xi\) for each \(V_\xi\), with phases \(\theta_i^\xi\) in cyclic order including repetitions. The matrix units \(E_{ij}^\xi=|e_i^\xi\rangle\langle e_j^\xi|\) are orthonormal in \(\mathscr E\). Let \(\Pi_\xi\) project onto the span of exactly the \(N\) units \(E_{ii}^\xi\), **not the full 1-eigenspace** of \(\operatorname{Ad}(V_\xi)\) when eigenvalues repeat. Define
\[
 R_\xi=\frac1{2N}\sum_{m\in\mathbb Z}w(m/N)\operatorname{Ad}(V_\xi)^m,
 \qquad Q_\xi=R_\xi-C_{b,N}\Pi_\xi .
\]
They are positive on \(\mathscr E\): the eigenvalues on \(E_{ij}^\xi\) are respectively \(k_N(\theta_i^\xi-\theta_j^\xi)\) and that value times \(1_{i\ne j}\). All estimates are uniform in basis choices within degenerate eigenspaces.

The exact normalization of TRACE-005 is
\[
 \frac{\mathrm{Tr}_{\mathscr E}Q_\xi}{N}
 =\frac1{2N^2}\sum_{m\in\mathbb Z}w(m/N)(|\mathrm{Tr}\,U_\xi^m|^2-N)
 =M_{2,N}^{U_\xi}(b).
\tag{1}
\]
This is formula (2) of the [factorial comparison](../trace-bridge/all_order_process_closure.md) and the [formal trace statement](../../formalization/Bgs/TraceStatement.lean)'s Mstat at \(k=2\), including \(1/2!\). Put
\[
 A_0=\tfrac34 Q_0,\qquad A_1=\tfrac14\sum_{\xi\ne0}Q_\xi,\qquad
 H=A_0-A_1 .
\]
Then for \(D_{N,m}=|\mathrm{Tr}\,U_0^m|^2-\frac14\sum_\xi|\mathrm{Tr}\,U_\xi^m|^2\),
\[
 \frac{\mathrm{Tr}_{\mathscr E}H}{N}
 =N^{-2}\sum_{m\ge1}w(m/N)D_{N,m}
 =\Delta_{2,N}^{U_0}(b)-\tfrac14\sum_\xi\Delta_{2,N}^{U_\xi}(b).
\tag{2}
\]
The term \(m=0\) vanishes; the finite Haar reference cancels. For the canonical \(b_*=|\mathcal F^{-1}\phi|^2/(2(\int\phi)^2)\), \(\phi(t)=e^{-1/(1-t^2)}1_{|t|<1}\), this is exactly the first test's range \(1\le m<2N\). This is one subtotal, not the entire pinned discrepancy. In particular, we do not restrict \(m\) to short times in (1) or (2).

**Theorem.** Write \(H_\pm\) for the positive and negative parts with \(H=H_+-H_-\). Then
\[
 \min\left(\frac{\mathrm{Tr}_{\mathscr E}H_+}{N},
           \frac{\mathrm{Tr}_{\mathscr E}H_-}{N}\right)
 \ \ge\ \frac{3\kappa_b}{8}-O_b(1/\log N).
\tag{3}
\]
There are at least \(N-O_b(N/\log N)\) eigenvalues of \(H\) at least \(3\kappa_b/16\) and at least \(3N-O_b(N/\log N)\) at most \(-\kappa_b/32\). Thus this obstruction does not arise solely from equal labels, an isolated eigenvector, or one large spike.

The loss relative to disjoint positive masses,
\[
 \mathcal L_N=
 \frac{\mathrm{Tr}_{\mathscr E} A_0+\mathrm{Tr}_{\mathscr E} A_1-\|H\|_1}{2N}
 =\frac{\mathrm{Tr}_{\mathscr E} A_0-\mathrm{Tr}_{\mathscr E} H_+}{N}
 =\frac{\mathrm{Tr}_{\mathscr E} A_1-\mathrm{Tr}_{\mathscr E} H_-}{N},
\]
satisfies, for every integer \(1\le S<N/2\),
\[
 0\le \mathcal L_N\le C_b\left(\frac S{\log N}+
                  \frac{1+M_{3,N}^{U_0}(b)}S\right).
\tag{4}
\]
Only the **pinned** third factorial test appears. Its boundedness implies \(\mathcal L_N=O_b((\log N)^{-1/2})\); conversely a positive lower bound for \(\mathcal L_N\) on a subsequence forces \(M_{3,N}^{U_0}(b)\gtrsim_b\log N\) there (constant also depending on that lower bound). That would already violate the finite-Haar comparison since \(e_3(T_{N,b})\le(\int b)^3/6\). Neither alternative is assumed.

## 2. A nontrivial half-character in the correct covering dynamics

We prove the key pairwise estimate for any two **different** fibres \(\xi,\eta\) and any permutation \(\pi\):
\[
 \frac1N\sum_{i=1}^N
 \langle E_{i,\pi(i)}^\xi,R_\eta E_{i,\pi(i)}^\xi\rangle
             \ll_b\frac1{\log N}.
\tag{5}
\]
It also holds for arbitrary subcollections of this sum with the same denominator. No bound on level multiplicities is used.

On the four-sheet torus \(\widetilde X=\mathbb R^2/2\mathbb Z^2\), use normalized area. Let \(g\) be the corrected symbol (5.2) of the [odd trace identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) (including \(r(q+1/2)\) in the mixed term). Take \(F=\Phi_g^{-\tau/(2\pi)}\circ L\) with the Hamiltonian lift starting at the identity, and \(T=\widetilde F^{-1}=S\circ\Phi_g^{\tau/(2\pi)}\) on \(\widetilde X\). This is the actual lifted map, not an arbitrary translate by a sheet. It commutes with the integer deck translations modulo 2 because \(S\equiv I\bmod2\). It is mixing Anosov: the small equivariant conjugacy to the linear map lifts to this cover (the bounded periodic displacement solves the lift equation; any potential integer discrepancy vanishes by smallness). The linear cover map is mixing by its hyperbolicity. The smooth invariant area is the equilibrium state for the negative unstable log Jacobian, with the same Markov-coding and Gibbs inputs as [the diagonal phase-modulus paper](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §3 and [native positive mass](physical_native_relinking_positive_mass.md) §2, here applied on the mixing cover.

Use the orthogonal direct sum of the four comb spaces, writing \(\mathcal V=\bigoplus_\xi U_\xi\). The quantization of \(f\) on \(\widetilde X\) is \(\operatorname{Op} f=\sum_{v\in(\tfrac12\mathbb Z)^2}\widehat f(v)W_v\), where the frequency set means \((\tfrac12\mathbb Z)^2\), **not** a finite quotient. Each \(W_v\) permutes the four spaces unitarily. With \([v,u]=v_1u_2-v_2u_1\) the exact law is \(W_vW_u=e^{-\pi i[v,u]/N} W_{v+u}\). The integer part of this calculus is the corrected ordinary Weyl convention; no modular division by 2 is applied to a half-integral label.

We record the quantitative Egorov details to isolate the time horizon. The weighted Fourier sum \(\sum_v(1+|v|)^p|\widehat f(v)|\) is bounded by \(C_p\|f\|_{C^{p+3}}\) by integration by parts. The Weyl product gives
\[
 \|\operatorname{Op}f\operatorname{Op}h-\operatorname{Op}(fh)\|_{\rm op}
   \le C N^{-1}\|f\|_{C^4}\|h\|_{C^4}.
\]
For \(1\)-periodic \(f\) its trace on any fibre divided by \(N\) differs from its integral by at most \(C N^{-4}\|f\|_{C^4}\): only labels in \(N\mathbb Z^2\) can have nonzero trace, by conjugation by the two integer-frequency generators. Their unit phases do not affect the tail bound. For the kick the commutator \(iN[\operatorname{Op}g,\operatorname{Op}f]\) has coefficient factor \(2N\sin(\pi[v,u]/N)\) on modes \(v,u\), differing from \(2\pi[v,u]\) by at most \(\pi^3|[v,u]|^3/(3N^2)\). The latter linear factor is precisely the derivative of \(f\circ\Phi_g^{t/(2\pi)}\) at zero in the stated sign convention. Duhamel, fixed-time \(C^6\) bounds of the Hamiltonian flow, and exact metaplectic covariance \(W_v\mapsto W_{S^Tv}\) therefore give
\[
 \|\mathcal V^j\operatorname{Op}(f)\mathcal V^{-j}
            -\operatorname{Op}(f\circ T^j)\|_{\rm op}
        \le C N^{-2} C_0^j\|f\|_{C^6},\qquad j\ge0.
\tag{6}
\]
Indeed composition by the fixed smooth map \(T\) has bounded operator norm on \(C^6\), and the finite telescoping sum is dominated by a larger \(C_0>1\) to the \(j\)-th power. Nothing uses Egorov at \(j\asymp N\).

Transport \(V_\eta^k V_\xi^{-k}\) back to \(\mathcal H_\xi\) by \(B_\xi\). Since \(B_\eta B_\xi^*\) is \(W_r\) up to an irrelevant phase for \(r=r_\eta-r_\xi\), this gives exactly
\[
 Y_k=(W_r^*\mathcal V^k W_r\mathcal V^{-k})|_{\mathcal H_\xi},
 \qquad a_k=\overline f(f\circ T^k),\quad f(x)=e(r\cdot x).
\]
The section \(f\) has a nontrivial deck character and zero cover mean. The **product** \(a_k\) is 1-periodic. In particular (6) and the product estimate give \(Y_k=\operatorname{Op}(a_k)|_{\mathcal H_\xi}+O_{\rm op}(C_1^k/N)\).

## 3. Uniform control of the four times, including collisions

For the fixed half-character \(f\) just defined there are constants \(C<\infty\), \(0<\rho<1\) such that, for all \(s,k\ge0\),
\[
 \left|\int_{\widetilde X}
      f\,\overline{f\circ T^k}\,\overline{f\circ T^s}\,
      (f\circ T^{s+k})\right|\le C\rho^{\min(s,k)} .
\tag{7}
\]
Only a separation between the **first** date and the other three is needed. A bare assertion of two-point mixing applied to an observable with growing derivatives would not suffice.

Here is a proof using the usual mixing Markov partition and Ruelle–Perron–Frobenius gap for the Hölder potential on the cover. The precise inputs are the mixing-code theorem and gap used in [the diagonal phase-modulus paper](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §3 (Bowen, Markov partitions; Parry–Pollicott, Zeta functions and the periodic orbit structure of hyperbolic dynamics, chapters 2 and 4). Pass to a one-sided potential by a Hölder coboundary and normalize its transfer \(P\) by the leading eigenfunction so \(P1=1\) and the one-sided Gibbs marginal \(\mu\) is invariant for \(P^*\). For any allowed past word \(w\) of length \(\ell\), \(\|P^\ell 1_{[w]}\|_{C^\theta}\le C\mu[w]\) in a fixed matching-distance Hölder norm. On allowed futures this function is the exponential of the sum of the normalized potential along the unique prefixed word. Its logarithmic oscillation on futures agreeing for \(j\) symbols is \(O(\theta^j)\), by summing a geometric tail; admissibility depends only on the first future symbol in a one-step code. The uniform sup bound by \(C\mu[w]\) follows from bounded distortion and the positive minimum mass of a first-symbol cylinder. This proves the claimed norm bound, also across different first symbols. Consequently \(\|P^\ell h\|_{C^\theta}\le C\|h\|_\infty\) for **any** function constant on length-\(\ell\) words, by summing against \(\mu[w]\). The spectral gap applied for \(g_0\) further dates gives covariance \(O(\rho_0^{g_0}\|h\|_\infty\|h'\|_\infty)\) against any bounded future test \(h'\) after that gap. This estimate passes to two-sided codes by translating the time origin.

Approximate each of the four fixed smooth factors by a cylinder of radius \(\lfloor\min(s,k)/4\rfloor\) around its own date. The sup errors are exponentially small in that radius by Hölder coding. The earliest factor has mean zero up to the same error; all other factors together are one bounded future test separated by at least \(\min(s,k)/2-O(1)\) symbols. The cylinder estimate proves (7) uniformly, including \(s=k\) and nearby dates; the case of zero minimum needs only boundedness.

Put \(J=\lfloor c_0\log N\rfloor\) with \(c_0>0\) sufficiently small. In any eigenbasis of \(V_\xi\), multiply the diagonal entries of \(V_\eta^k\) by the corresponding inverse \(\xi\)-phases; their moduli are the diagonal moduli of \(Y_k\) on \(\mathcal H_\xi\). Conjugation by powers of \(U_\xi\) preserves the diagonal in the lifted basis \(B_\xi e_i^\xi\) of \(\mathcal H_\xi\). Orthogonal projection onto it is Hilbert–Schmidt contractive. For \(0\le k<J\), therefore,
\[
 \begin{split}
 d_k&:=N^{-1}\sum_i|\langle e_i^\xi,V_\eta^k e_i^\xi\rangle|^2\\
 &\le N^{-1}\left\|J^{-1}\sum_{a=0}^{J-1}U_\xi^a Y_k U_\xi^{-a}\right\|_{\rm HS}^2
 \le C J^{-2}\sum_{a,b=0}^{J-1}\rho^{\min(k,|a-b|)}+O(N^{-1/2})\\
 &\le C(\rho^k+J^{-1}).
 \end{split}
\tag{8}
\]
To justify the middle line, (6), the product bound and the normalized single-fibre trace estimate replace each normalized trace of a product by \(\int\overline{a_k\circ T^a}(a_k\circ T^b)\), with error at most \(C_2^{1+4J}/N\) after enlarging a fixed \(C_2>1\). All symbols are products of a bounded number of fixed factors at dates at most \(2J\), hence their \(C^6\) norms grow at most exponentially in \(J\). Choose \(c_0\) with \(4c_0\log C_2<1/2\). Shift the earlier time to zero, use (7), then use \(\rho^{\min(k,s)}\le\rho^k+\rho^s\).

Average the spectral measures of \(\operatorname{Ad}(V_\eta)\) at the \(N\) matrix units \(E_{i,\pi(i)}^\xi\), giving a probability measure \(\nu\) on the phase circle. Its \(k\)-th Fourier moment is the average of \(\langle e_i^\xi,V_\eta^k e_i^\xi\rangle\overline{\langle e_{\pi(i)}^\xi,V_\eta^k e_{\pi(i)}^\xi\rangle}\), so has magnitude \(\le d_k\) by Cauchy–Schwarz. The nonnegative polynomial \(P_J(u)=J^{-2}|\sum_{a<J}e(au)|^2\) has Fourier coefficients of size at most \(1/J\) and is \(\ge4/\pi^2\) when \(\|u\|\le1/(2J)\). Thus \(\int P_J\,d\nu=O(1/J)\) by (8). Pointwise \(k_N\le C_b P_J+O_{b,A}((J/N)^A)\) by the Schwartz tail outside that interval. Integrating gives (5) for the entire Heisenberg kernel, without interchanging an individual long-time trace with a classical estimate.

## 4. Both signs survive deleting the equal-label terms

For each fibre take all consecutive eigenphase pairs in cyclic order for which the forward gap is at most \(2/N\), and also their reverses. At least \(N/2\) forward gaps qualify since the sum of all forward gaps is 1. This includes the closing gap and allows ties. For \(N\ge3\) the two orientations are distinct. Their matrix units span a space of dimension at least \(N\) with projection \(P_\xi\). The own-fibre bound and (5) give
\[
  Q_\xi\ \ge\ (\kappa_b/2) P_\xi,\qquad
  \mathrm{Tr}_{\mathscr E}(P_\xi Q_\eta)\ll_b N/\log N\quad(\xi\ne\eta).
\tag{9}
\]
Indeed the selected units are contained in two full permutations. In particular \(\mathrm{Tr}_{\mathscr E}(P_\xi P_\eta)\ll_b N/\log N\). Testing \(H\) on \(P_0\) gives the first lower bound in (3). On \(\operatorname{ran}P_0\), the positive term is at least \(3\kappa_b/8\) and the negative compression has trace \(O_b(N/\log N)\). Delete the spectral space of that compression above \(3\kappa_b/16\) and apply min–max to get the claimed positive eigenvalue count.

For the other sign put \(P'=P_1+P_2+P_3\) where \(1,2,3\) label the nonzero characters. Let \(D\) concatenate orthonormal bases of these ranges. Then \(DD^*=P'\), the Gram matrix \(G=D^*D\) has size \(d=\sum_{\xi\ne0}\mathrm{rank}(P_\xi)\ge3N\), and \(\mathrm{Tr}(G-I)^2=\sum_{\xi\ne\eta,\ \xi,\eta\ne0}\mathrm{Tr}_{\mathscr E}(P_\xi P_\eta)=O_b(N/\log N)\). Let \(P=1_{[1/2,\infty)}(P')\). The nonzero eigenvalues of \(G,P'\) agree, so
\[
  \mathrm{rank}(P)\ge d-O_b(N/\log N),\qquad
  \mathrm{Tr}_{\mathscr E}(PP')\ge d-O_b(N/\log N).
\]
Since \(P\le2P'\), (9) gives \(\mathrm{Tr}_{\mathscr E}(P Q_0)\ll_b N/\log N\). But \(A_1\ge(\kappa_b/8)P'\). Testing \(-H\) on \(P\) gives the second lower in (3). Its positive term on this range is at least \(\kappa_b/16\); deleting the compression of \(A_0\) above \(\kappa_b/32\) gives the negative eigenvalue count by min–max. No sum of noncommuting projections was assumed to be a projection.

## 5. Charging omitted pairs to the actual cubic test

Take \(P(S)\) to project onto the pinned matrix units with nonzero cyclic **label index** difference \(\pm1,\ldots,\pm S\). The variational formula for the positive trace of a self-adjoint operator gives
\[
 N\mathcal L_N\le
 \mathrm{Tr}_{\mathscr E}[(I-P(S))A_0]+\mathrm{Tr}_{\mathscr E}[P(S)A_1].
\]
The second term is \(O_b(NS/\log N)\) by (5) on \(2S\) permutations. For the first, divide the unfolded circle of circumference \(N\) into half-open unit cells, with pinned counts \(n_a\). The **same** test \(b\) has
\[
 \frac1N\sum_a n_a^3\le C_b(1+M_{3,N}^{U_0}(b)).
\tag{10}
\]
Indeed \(\int b(x)b(x+u)b(x+v)\,dx\) has positive minimum for \(|u|,|v|\le1\) by nonnegativity, analyticity and continuity. In the exact periodized form of \(M_{3,N}=(1/6)\int_0^1\sum_{i,j,k\,\rm distinct} b_N(\theta_i-\alpha)b_N(\theta_j-\alpha)b_N(\theta_k-\alpha)\,d\alpha\), unfold one factor. For a triple in one cell retain the term with both relative lift indices zero; this contributes at least the stated positive minimum divided by \(6N\) per ordered triple. Use \(n^3\le C(n+n(n-1)(n-2))\) and \(\sum n_a=N\). This handles multiplicities and does not rely on bounded occupancy.

Write \(r(i,j)=N\|\theta_i^0-\theta_j^0\|\). For every omitted unequal pair, **both** cyclic index distances exceed \(S\). Choose the orientation of a shorter geometric arc between its endpoints, taking the zero-length arc within the tie block for identical phases. This arc contains at least \(S\) other listed labels between them, even if some phases coincide. For any one intervening \(k\), \(r(i,k)\le r(i,j)\). Therefore, for \(A>3\), the omitted sum of the \(k_N\) weights is bounded by
\[
 \frac{C_{b,A}}{S}\sum_{i,j,k}
       (1+\max\{r(i,j),r(i,k)\})^{-A}
 \ \le\ \frac{C'_b}{S}\sum_a n_a^3 .
\tag{11}
\]
For the last inequality replace distances by cyclic cell distances, changing them by at most 1; each pair of integer offsets \(u,v\) contributes at most \(\sum_a n_a n_{a+u} n_{a+v}\le\sum_a n_a^3\) by Hölder. The remaining two-dimensional offset sum converges uniformly. Equations (10)–(11) prove (4). For its converse along a subsequence with loss at least \(\epsilon>0\), take \(S=\lfloor\epsilon(\log N)/(2C_b)\rfloor\) and enlarge \(N\) first. The finite Haar upper bound is that of the [factorial comparison](../trace-bridge/all_order_process_closure.md) (4).

## 6. Gauge scope and a check on the logical boundary

The argument is robust under microlocally smooth changes of identification. One precise version is as follows. Suppose \(B_\xi:\mathcal H_0\to\mathcal H_\xi\) are exact unitary identifications satisfying
\[
 \|B_\xi-(\operatorname{Op}b_\xi)|_{\mathcal H_0}\|_{\rm op}\le\epsilon_N=o(1),
 \quad b_\xi(x+n)=(-1)^{\xi\cdot n}b_\xi(x),\quad
 \sup|b_\xi|\le C,\quad \|b_\xi\|_{C^6}\le D_N=N^{o(1)},\quad D_N\ge1 .
\]
Then every occurrence of \(1/\log N\) in (3), its eigenvalue-count errors, (4) and (5) can be replaced by \(h_N=(1+\log D_N)/\log N+\epsilon_N\). The conditional loss becomes \(O_b(\sqrt{h_N})\) when the third test stays bounded. These bounds depend on the fixed sup bound. A fixed smooth scalar gauge is included.

Indeed \(B_\eta B_\xi^*\) on \(\mathcal H_\xi\) is approximated by the quantization of \(f=b_\eta\overline{b_\xi}\) with error \(O(\epsilon_N+D_N^2/N)\) by the product law; the restriction lands in \(\mathcal H_\eta\) by character type. The exact identification and its adjoint have norm 1, so substitution into each unitary echo costs this order without exponential amplification of \(\epsilon_N\). The later conjugations are unitary and products of operator-norm-close approximations to those unitary echoes cost additive errors. The symbol calculus errors in (8) become \(O(\epsilon_N+D_N^8 C_2^{1+4J}/N)\) after increasing \(C_2\); the latter term is still a negative power by choosing \(c_0\) with slack. The cover mean of \(f\) vanishes by its nontrivial character, and the cylinder approximation in (7) costs \(C D_N^2\rho^{\min(s,k)}\) or the constant sup bound, whichever is smaller up to constants. Summing \(\min(1,D_N^2\rho^t)\) over \(t\ge0\) costs \(O(1+\log D_N)\). Averaging (8) over \(k<J\) now gives \(O(h_N)\) and the Fejér argument and the rest follow unchanged.

For calibration, at \(\tau=0\) the same cover proof works (indeed a linear cover map). The signed trace in (2) is then identically zero by the half-period translation calculation of the [signed four-fibre identity](physical_native_four_fibre_cross_color.md). Yet (3) still holds in the microscopic identification. The visually similar half-**period** translation \(\mathcal T_{w/2}\) in that earlier note need not satisfy this last gauge hypothesis; its Fourier index grows like \(N\). At zero kick it makes all four adjoints identical, and in degeneracies one can choose matched eigenbases. This is a useful exact example of why neither the positive-mass separation nor a preferred identification determines a scalar signed trace, and why the conclusion is not an assertion of all-gauge separation. At fixed literal coupling the value of (2) remains open.

## 7. A rational lower bound for the canonical first test

For \(b_*=|\mathcal F^{-1}\phi|^2/(2I^2)\) with \(\phi(x)=\exp(-1/(1-x^2))1_{|x|<1}\), \(I=\int\phi\), set \(f(s)=\mathcal F^{-1}\phi(s)/I\). It is real and even, \(|f'|\le 2\pi<7\), and \(f(s)\ge1/2\) for \(|s|\le1/6\) by integrating \(\cos(2\pi sx)\) on the support. The [exact replay](../../computations/verification/replay_native_four_fibre_kernel_separation.py) certifies
\[
 |f(j/8)|>1/80\quad (j=0,2,4,6,8,10,12,14,15).
\]
Every \(s\in[0,2]\) is within \(1/8\) of one such node \(y\). Throughout \(|u-y|\le1/1120\) we have \(|f(u)|\ge1/160\) and \(|u-s|<1/6\). Hence for either sign of \(s\) by evenness,
\[
 \kappa_{b_*}\ge
 \frac{2}{1120}\frac{1}{2\cdot160^2}\frac18
 =\frac1{229376000}.
\]
In particular each lower limit in (3) is at least \(3/1835008000\). This is a conservative positive constant for the two parts, not a lower bound for their difference.

Here are certificate details. By evenness evaluate both the cosine numerator and the zero-frequency denominator on \([0,1]\). For \(t=(1-x^2)^{-1}\), \(e^{-t}t^r\le r!\) gives \(|(e^{-t})'|\le4\), \(|(e^{-t})''|\le4\cdot4!+8\cdot3!+2\cdot2!=148\), with smooth extension at 1. Thus the product with the indicated cosine has second derivative \(<500\), since \(2\pi|y|<13\). The composite midpoint rule on 512 equal pieces costs at most \(500/(24\cdot512^2)\) in either integral. At each rational midpoint the replay encloses \(e^{-t}\) by 0 and \(10^{-6}\) for \(t\ge16\), otherwise by the alternating 11th and 12th partial polynomials for \(e^{-t/32}\) raised to power 32. For cosine, reduce its argument in turns to \([-1/2,1/2]\), use Machin's formula and alternating arctangent bounds for \(\pi\), and bound the degree-21 Taylor error by \(|x|^{22}/22!\), adding \(10^{-14}\) for the angle uncertainty. Rounding the individual factors outwards to denominator \(10^{12}\) before multiplication, summing and adding the quadrature errors yields rational endpoint bounds; the denominator is strictly positive. No floating-point decision enters this certificate.

## 8. Abstract finite-family consequence

The argument is not inherently restricted to four colours. Suppose a fixed family of \(q\ge2\) equal-dimensional sectors is identified on one \(N\)-dimensional space, and the analogue of (5) holds for every ordered pair of distinct sectors and every permutation, with \(O_b(1/\log N)\) uniform constants. Use the same kernels \(R_i,Q_i\) and set \(A_0=(q-1)Q_0/q\), \(A_1=q^{-1}\sum_{i\ne0}Q_i\), \(H=A_0-A_1\). Then
\[
 \min\left(\mathrm{Tr}H_+/N,\mathrm{Tr}H_-/N\right)
 \ge \frac{(q-1)\kappa_b}{2q}-O_{b,q}(1/\log N).
\]
There are at least \(N-O_{b,q}(N/\log N)\) eigenvalues at least \((q-1)\kappa_b/(4q)\) and at least \((q-1)N-O_{b,q}(N/\log N)\) eigenvalues at most \(-\kappa_b/(8q)\). The same loss bound (4) holds. Indeed test the distinguished good-neighbour projection against the other \(q-1\) terms and take the Gram cut at \(1/2\) of the \(q-1\) other projections; the trace of the squared Gram error has \(O(q^2)\) summands. The variational estimate for the loss uses just the one distinguished cyclic-index projection as before.

A sufficient hypothesis for (5) is precisely the lifted echo property used in §§2–3: on a mixing finite cover with the stated uniform bounded-past versus future cylinder estimate, each distinct-sector echo has principal symbol \(\overline f(f\circ T^k)\) for a fixed bounded Hölder section with cover mean zero, and each normalized trace of the products of its two time translates up to \(J=c\log N\) differs from its four-factor integral by \(O(N^{-\delta})\) uniformly for some \(\delta>0\). The transfer and Fejér proof then applies unchanged. No general existence of such intertwiners, metaplectic descent, or mixing is claimed beyond the verified system.
