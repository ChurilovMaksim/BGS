# Uniform complete conditional Haar-2 channel at Heisenberg clocks in a vanishing dimensionless kick corridor

**Registry:** BGS-TRACE-1710. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Research draft, 27 December 2026.** This is an independent reconstruction of the weak-strength continuation, not a reconstruction of any unavailable finite-n receipt. It establishes a full same-return degree-two moment operator at each compatible deck, not merely its trace. It does not evaluate the literal growing-\(\beta=N10^{-80}\) limit, and the constants established here do not certify the reported finite \(n=34,\ldots,36\) numerical thresholds. No identity of the complete chartwise conditional law and a pinned zero characteristic is claimed.

## 1. Statement

Take \(N=41^n\), \(\beta=Nt\), and the unchanged ordinary midpoint physical score and bare metaplectic
\[
 A(x)=\sum_{w\in\mathcal S}g_w e(w\cdot x)W_w,\quad
 g_0=0,\quad B(x)=e^{i\beta A(x)}M_N,\quad
 B_m(x)=B(x)B(Rx)\cdots B(R^{m-1}x),
\]
where \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(R=T^t\), and \(MW_wM^*=W_{Tw}\) in the ordinary unreduced convention. The scalar term of the score can be removed without changing balanced moments. Write \(J(x_1,x_2)=(-x_2,x_1)\), \(e(u)=e^{2\pi i u}\), and \(D_m=R^m-I\), \(\Delta_m=|\det D_m|\).

Use the genuine all-compatible \(N\)-fold cover formula of TRACE522 and TRACE1613, with each \(h\in(\mathbb Z/N)^2\) represented by an integer pair; the true compatible return in this common cover chart is \(B_m(x)W_{Jh}\), with \(D_mx=h/N\). Scalars in the return chart and the choice of integer lift of the fixed h do not affect the balanced representation (changing representative as needed also translates the fibre). The relevant conditional operator on \(\mathcal K=\operatorname{End}((\mathbb C^N)^{\otimes2})\), with normalized HS norm, is
\[
 \mathfrak M^{(2)}_{h,m}
  =\frac1{\Delta_m}\sum_{D_mx=h/N}
       \mathscr R(B_m(x)W_{Jh}),\qquad
 \mathscr R(V)X=V^{\otimes2}X(V^{\otimes2})^* .
\]
This is the conditional *same-return* moment, with the two copies using the very same x, h and m. Let \(\Pi_{\rm H}\) be the orthogonal Haar projection onto \(\operatorname{span}(I,\mathrm{Swap})\) in \(\mathcal K\).

**Theorem.** There are absolute fixed constants \(C,c,b>0\) (depending on the fixed native symbol and cat but not N, h, β or m), with possibly large onset in N, such that for every sufficiently large tower N and
\[
       0<|\beta|\le b\,(\log(2N))^{-12},\qquad m\ge1 ,
\]
uniformly on every h,
\[
 \boxed{
 \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1
 \ \le C N^4\,\frac{(\log(2N))^{12}}{\beta^2}
       \exp\left[-\frac{c\beta^2 (m-1)}{(\log(2N))^{12}}\right].
 }\tag{1}
\]
Here \(\|\cdot\|_1\) is the trace norm of the **superoperator** acting on the \(N^4\)-dimensional HS space, not the trace norm of an \(N\)-by-\(N\) physical unitary. Consequently the bound controls operator norm, every fixed linear contraction of the degree-two matrix entries with test superoperator norm ≤1, and the full scalar fourth trace moment, since
\(\operatorname{Tr}_{\mathcal K}\mathscr R(V)=|\operatorname{Tr}V|^4\), \(\operatorname{Tr}\Pi_{\rm H}=2\).

In particular for \(\beta=N^{-a}\), \(0<a<1/2\), at every \(m\ge c_*N\) with any fixed \(c_*>0\) the error is \(O_{a,c_*,D}(N^{-D})\) for each fixed D. More generally (1) gives superpolynomial convergence for subpower vanishing \(\beta\) in its stated upper window at Heisenberg times (e.g. \(\beta=e^{-\sqrt{\log N}}\)), or whenever \(\beta^2 m/\log^{12}(2N)\) dominates \(\log N+\log(1/|\beta|)\). It says nothing about arbitrary larger subpower strengths. It improves the previous neutral/equivariant scalar fourth-moment result of TRACE550 in both deck localization and complete channel output, conditional on that theorem's established finite uncertainty input. The rate exponent 12 is inherited, not asserted optimal.

## 2. Full-cover transfer and exact bounded partial trace

Consider the full weighted Fourier Hilbert space \(\mathcal H_w=\ell^2_w(\mathbb Z^2;\mathcal K)\), **without** deck equivariance. Use the fixed exponential anisotropic weight from TRACE525,
\[
 w(k)=\exp[(|k_1-k_2/\sqrt2|-|k_1+k_2/\sqrt2|)/16].
\]
The norm uses \(\sum_k w(k)^2\|f(k)\|_2^2\). Set
\[
 \mathscr L_\beta f(x)=\mathscr R(B(x))f(Rx),\quad
 \mathscr L_0 f(x)=D_0f(Rx),\quad D_0=\mathscr R(M_N),\quad
 K f(x)=\sum_w g_w e(w\cdot x)[J_w,f(x)],\quad
 J_w=W_w\otimes I+I\otimes W_w .
\]
Then \(\mathscr L_\beta=e^{i\beta K}\mathscr L_0\) exactly. These are the operators of TRACE525 on the larger full cover, using the same actual ordinary Weyls. The weighted norm bounds are unchanged: \(\|K\|_w,\|K\|_{w^{-1}}\le15\), since the collective commutator norm ≤4, the fixed coefficient ∑|g_w|≤1.17 and a single shift costs at most 3.1. On ordinary base-\(L^2\) K is selfadjoint and \(\mathscr L_0\) unitary. The weighted \(\mathscr L_0\) is trace class: the shift sends each k into Tk and has singular value weight ratio \(w(Tk)/w(k)\le e^{-|k|_\infty/20}\). The absolutely summable scalar series times \(\dim\mathcal K=N^4\) gives \(\|\mathscr L_\beta\|_1\le CN^4\) for bounded β. Constants and matrix phases are unaffected by not imposing equivariance.

Let \(\Pi_\star\) denote the projection onto the **constant Fourier modes** with internal vector in \(\operatorname{ran}\Pi_{\rm H}\). This projection reduces \(\mathscr L_\beta\) and its restriction there is the identity: constants fixed by every conjugation are pointwise unchanged, and the weighted base-zero functional agrees with the ordinary base-zero one, where ordinary unitarity proves the corresponding left invariance. The same projection is fixed on each side by
\[
 \mathscr D_hf(x)=\mathscr R(W_{Jh})f(x-h/N),
\]
a unitary on the weighted space. No other base-zero vectors have been removed from the full-cover transfer.

**Exact partial trace.** \(\mathfrak M^{(2)}_{h,m}=\operatorname{Tr}_{\ell^2_w(\mathbb Z^2)}(\mathscr L_\beta^m\mathscr D_h)\). This can be seen directly: if \(F(x)=\mathscr R(B_m(x))\), the action on \(e(k\cdot x)v\) is
\[
 F(x)\mathscr R(W_{Jh})v\,e((T^m k)\cdot x-k\cdot h/N).
\]
Its base-diagonal block at k is \(\widehat F((I-T^m)k)\mathscr R(W_{Jh})e(-k\cdot h/N)\). Weight factors cancel on diagonal blocks. Summation over k is exactly the finite fibre average, by ordinary Fourier orthogonality on \(D_mx=h/N\): a Fourier frequency l survives only when \(l=(T^m-I)k\), and its mean is \(e(k\cdot h/N)\). Signs agree upon replacing k by −k. F is real analytic with absolutely summable Fourier series for every finite N,m, and the weighted operator is trace class, so the two diagonal sums are justified without analytic continuation past a divergent expansion. This identity is in the genuine common cover chart, not a collection of independently chosen eigenbases. Trace norm of the partial trace is at most that of its trace-class argument (duality with \(I\otimes C\), \(\|C\|\le1\)), and \(\operatorname{Tr}_{\rm base}\Pi_\star=\Pi_{\rm H}\). It therefore suffices to bound the actual powers on \(\Pi_\star^\perp\) in operator norm. A mere spectral-radius bound would not supply the desired complete channel.

## 3. Full-cover absolute Schur reduction for small residuals

Let P be base-zero projection onto **all** \(\mathcal K\) and Q=I−P, not merely neutral total-zero. In the previous subsection's weight, \(\|Q\mathscr L_0Q\|\le20/21\); \(D=D_0|_P\) is unitary. \(PKP=0\) since every score Fourier mode is nonzero. Let \(Y=e^{i\beta K}-I\). By fixed small \(\beta\), uniformly whenever \(|z|\ge.99\), \(R_\beta(z)=(z-Q\mathscr L_\beta Q)^{-1}\) and \(R_0(z)\) are bounded by an absolute constant; their difference is \(O(|\beta|)\). The usual absolute weighted-norm Taylor bounds \(\|Y-i\beta K\|\le C\beta^2\), \(\|Y-i\beta K+\beta^2 K^2/2\|\le C|\beta|^3\) hold by the exponential series, as in TRACE525.

For any HS-weighted unit input X in \(\Pi_\star^\perp\) with \(\|(z-\mathscr L_\beta)X\|\le\varepsilon\), the Q equation gives
\[
 \|QX\|\le C(|\beta|\|PX\|+\varepsilon)
\]
by invertibility of its Q block. For small \(\beta,\varepsilon\), \(\|PX\|\ge1/2\). Let \(f=PX/\|PX\|\) and \(g=Df\), unit vectors orthogonal to the two invariant lines. Insert the exact Q equation in P. Expanding direct and cross terms exactly as TRACE525 gives
\[
 zf=g+\beta^2 S(z)g+E,\qquad
 S(z)=-\tfrac12 PK^2P-\sum_{j\ge1}PK(z^{-1}\mathscr L_0)^jKP,\quad
 \|E\|\le C(|\beta|^3+\varepsilon).\tag{2}
\]
All generated modes in \(Kg\) have nonzero base frequencies, so the sum converges geometrically in the weighted norm for \(|z|\ge.99\). The normalization and resolvent-weighted residual cost at most an absolute multiple of \(\varepsilon\), including the cross factor \(O(\beta)\). In particular \(\|S(z)\|\le C,\ \|S(z)-S(\zeta)\|\le C|z-\zeta|\) for \(\zeta=z/|z|\) and this annulus, by the resolvent identity (or the weighted geometric series). Equation (2) implies directly \(||z|-1|\le C(\beta^2+\varepsilon)\) and
\[
 \|Dg-\zeta g\|=\|g-\zeta f\|\le C(\beta^2+\varepsilon).\tag{3}
\]
No eigenphase diagonalization or normality of the weighted transfer is assumed. The proof also covers \(|z|>1\), since (2) forces it into a small annulus near one if an approximate kernel existed.

The absolute FGR expression applies to every g, not just exact bare eigenvectors. From ordinary Fourier unitary covariance and K selfadjoint, it is
\[
 \mathcal L_\zeta(g):=-\Re\langle g,S(\zeta)g\rangle
   =\lim_{H\to\infty}\frac1{2H}\Big\|\sum_{j=0}^{H-1}
                           (\zeta^{-1}\mathscr L_0)^j Kg\Big\|^2_{\mathrm{ordinary}}
 \ \ge\ \tfrac12\sum_{v\in{\cal I}_1}|g_v|^2\|[J_v,g]\|^2.\tag{4}
\]
The correlations have finite support because the native 32 nonzero **integer base frequencies** meet a bare T-orbit finitely often. Different base orbits are orthogonal; each singleton native orbit contributes its own norm and other whole orbits contribute nonnegative squared sums. This is the exact TRACE525 orbit-square calculation, independent of equivariance. The set \({\cal I}_1\) consists of all singleton Fourier modes in the native support; only the four \((\pm1,\pm1)\) are omitted by the exact T-orbit check in TRACE527/540. In particular all \(\pm e_1,\pm e_2\) and the true routing directions used by TRACE550 are observed. Crucially \(\pm 2e_1\) are ALSO present as singletons: the exact Fourier-coordinate table in TRACE1609 gives \(g_{(2,0)}=-10i/4000\). Its sign is irrelevant but its nonvanishing matters, and these modes are alone in their full integer T-orbits. The mechanism below is therefore about exposed physical scores, not an arbitrary extra Lie generator.

## 4. Constant-fibre phase transport forces a uniform FGR loss

Use total ordinary Weyl residue \(d=a_1+a_2\bmod N\) on the two-copy basis \(W_{a_1}\otimes W_{a_2}\). D permutes these sectors by T, and for each v the Lie operator \([J_v,\cdot]\) sends sector d to d+v. Consequently squared costs over different d are orthogonal. Write \(g=g_0+g_\perp\) with total d=0 and d≠0; these two projections commute with D. The two invariant vectors lie in d=0.

**Neutral component.** If \(\|g_0\|\ge1/\sqrt2\), normalize it. Its coordinates on \(W_a\otimes W_a^*\) have zero coefficient at a=0 and zero mean on the punctured group (orthogonality to the two invariant vectors). The graph identity \(\|[J_v,g_0]\|^2=4\sum_a\sin^2(\pi[v,a]/N)|f(a+v)-f(a)|^2\) is exact (TRACE525). Apply the existing finite uncertainty alternative TRACE550 §1: either the unweighted sum of the eight routing graph energies is at least \(c l^{-12}\), or \(\|Dg_0-\zeta g_0\|/\|g_0\|>d l^{-4}\), where \(l=\log(2N)\). These constants depend only on the fixed native directions. For \(|\beta|\le b l^{-12}\) and \(\varepsilon\ll\beta^2 l^{-12}\), (3) rules out the second alternative eventually. Its first gives \(\mathcal L_\zeta(g)\ge c l^{-12}\) using (4) and the physical nonzero routing-mode weights (≥1/800 as in TRACE527). This uses the genuine GRAPH alternative of TRACE550, not its scalar fourth-moment theorem or its old \(|\beta|\le10^{-32}\) assumption; the absolute Schur comparison here supplies its own sufficient weak-phase budget.

**Nonzero component.** A new simple observation avoids an unproved high-sector holonomy extraction. There is an absolute \(\gamma>0\) and \(L=\lceil C_\lambda\log(2N)\rceil\) such that each nonzero \(d\bmod N\) is detected by some \(v=T^j e_1,\ |j|\le L\):
\[
      \|[v,d]/N\|_{\mathbb R/\mathbb Z}\ \ge\ \gamma .\tag{5}
\]
For explicit proof choose e.g. \(\gamma=1/16\). If all centered scalars \(b_j=[T^je_1,d]/N\bmod1\) satisfy \(|b_j|<\gamma\), the trace-six characteristic recurrence \(b_{j+1}-6b_j+b_{j-1}=0\bmod1\) holds as an exact real identity on this interval because \(8\gamma<1\). Its two-ended homogeneous solution, roots \(\lambda^{\pm1}\), has \(b_0,b_1=O(\gamma\lambda^{-L+1})<1/N\) when the fixed \(C_\lambda\) is sufficiently large, forcing both zero. But the pair \(e_1,Te_1\) has determinant 4, a unit modulo \(41^n\), so symplectic nondegeneracy forces d=0, contradiction. No primitive-conductor hypothesis other than odd tower modulus coprime to 4 is used.

For any v the elementary Newton identity
\[
     2W_v\otimes W_v=J_v^2-J_{2v}
\]
uses unreduced integer ordinary Weyls (\(W_v^2=W_{2v}\)); any normalized modular-half convention amounts to consistent phases. Therefore
\[
 \|[W_v\otimes W_v,X]\|
    \le2\|[J_v,X]\|+\tfrac12\|[J_{2v},X]\| .
\]
On sector d the left-hand commutator norm is exactly \(|1-e([v,d]/N)|\,\|X_d\|\) by multiplying the two Weyl factors. Orthogonality of the shifted sectors and (5) imply
\[
 \sum_{|j|\le L}\big(\|[J_{T^je_1},X]\|^2+
                        \|[J_{2T^je_1},X]\|^2\big)
       \ge c\|X_\perp\|^2.\tag{6}
\]
No estimate on the mass of a particular d or its bare orbit is needed. This is the direct degree-two specialization of the Newton/phase mechanism of TRACE1604; it uses only the true singleton score \(2e_1\), not that paper's auxiliary polylogarithmic Lie frame.

For X=g, (3) and unitary telescoping imply \(\|D^{-j}g-\zeta^{-j}g\|\le |j|\delta\) with \(\delta=C(\beta^2+\varepsilon)\). Ordinary metaplectic covariance exactly conjugates \(J_v\) to \(J_{T^jv}\), and \(\|[J_v,\cdot]\|\le4\). Thus each transported defect is ≤ corresponding original \(e_1\) or \(2e_1\) defect plus \(4|j|\delta\). Summing squares in (6) yields
\[
 c\|g_\perp\|^2\le C L
   \big(\|[J_{e_1},g]\|^2+\|[J_{2e_1},g]\|^2\big)+C L^3\delta^2.\tag{7}
\]
The final term tends to zero uniformly in the stated corridor and residual. If \(\|g_\perp\|\ge1/\sqrt2\), it follows that these exposed seed defects sum to ≥\(c/l\). By (4), \(\mathcal L_\zeta(g)\ge c/l\), which is stronger than needed.

Combining the two cases, there exists \(c_1>0\) independent of dimension and h such that every approximate kernel considered in §3 has
\[
                       \mathcal L_\zeta(g)\ge c_1 l^{-12}.\tag{8}
\]
The alternatives are on two orthogonal projections of the exact full-cover P-vector, without requiring the nonzero part to have a single total or a fixed deck orbit.

## 5. Residual lower bound, Cauchy power, and complete conditional Haar law

On \(\Pi_\star^\perp\) choose radius \(r=1-c_2\beta^2 l^{-12}>.99\) and residual threshold \(\varepsilon=c_3\beta^2 l^{-12}\) (small fixed \(c_2,c_3>0\)). Suppose \(|z|\ge r\) and a unit vector has residual ≤ε. Equations (2)–(4) and (8) give after squaring in the original P-norm,
\[
 |z|^2
  \le 1-2c_1\beta^2 l^{-12}
           + C\big(|\beta|^3+\varepsilon+\beta^4+
                   \beta^2||z|-1|\big).
\]
All errors are genuine operator or residual estimates; no condition number of a bare eigenspace enters. By (3), the last term is \(O(\beta^4+\beta^2\varepsilon)\). Choose b in the upper phase window sufficiently small relative to \(c_1,C\) so \(C|\beta|^3\le c_1\beta^2 l^{-12}/4\); choose \(c_3\) small similarly, then \(c_2\) sufficiently small. For large N the squared inequality contradicts \(|z|\ge r\). This proves the uniform smallest-residual inequality, not only excluding eigenvalues. All nonzero z in this range therefore lie in the resolvent set: on the complement, \(\mathscr L_\beta\) is compact so \(z-\mathscr L_\beta\) is Fredholm index zero, and the positive lower bound gives injectivity and hence surjectivity. Its inverse norm is ≤\(1/\varepsilon=C l^{12}/\beta^2\).

Consequently for \(j\ge0\), on the complement,
\[
 \|\mathscr L_\beta^j(I-\Pi_\star)\|
     \le r^{j+1}\sup_{|z|=r}\|(z-\mathscr L_\beta|_{\Pi_\star^\perp})^{-1}\|
     \le C l^{12}\beta^{-2} e^{-c_2\beta^2j/l^{12}}.
\]
Use Cauchy's operator power formula on the contour enclosing its whole spectrum. The finite multiplicity Haar-reducing projector was removed before this formula. Multiplying by the first trace-class factor gives, for m≥1,
\[
 \|\mathscr L_\beta^m(I-\Pi_\star)\mathscr D_h\|_1
      \le CN^4 l^{12}\beta^{-2} e^{-c_2\beta^2(m-1)/l^{12}},
\]
since \(\mathscr D_h\) is unitary. The exact partial-trace identity from §2 and its norm contraction prove (1). This is uniform in every h; it is not obtained by multiplying a mean-error estimate by the number of decks. All timing claims follow by substituting the actual weak β. ∎

## 6. Boundaries, predecessor comparisons and what has not been recovered

* Main TRACE522 supplies the genuine finite cover, and #519 TRACE1613 §5 gives its first-moment deck flat trace. We use its cover convention for the actual same-return channel and do not infer degree-two mixing from its first-moment result.
* Main TRACE525 supplies the anisotropic absolute Schur/FGR formulas and singleton-score positivity; TRACE527/540 identify the fixed modes and exact orbit intersections. TRACE550 supplies the neutral finite uncertainty alternative. TRACE1609 supplies the Fourier coefficient table at \(2e_1\), and TRACE1604 supplies the earlier auxiliary Newton-identity framework. The new mechanism is (5)–(8) on the complete unaveraged-deck cover, replacing the missing nonzero-total coercivity by an actual observed-modes argument via the Schur transport residual; additionally it uses a genuine resolvent estimate and complete partial trace to obtain the operator-valued statistic. No claim is made that any of the ingredients independently has no prior mathematical precedent.
* The weighted-space compact transfer is in the spirit of [Faure–Roy, Ruelle–Pollicott resonances for real analytic hyperbolic maps](https://arxiv.org/abs/nlin/0601010) and the fixed matrix-fibre extension treated in TRACE525. No generic compact-extension mixing hypothesis is assumed in the proof.
* The complete channel gives all balanced degree-two entry observables in the *specified common cover chart*. It is not a Haar measure in total variation (the actual fibre distribution is finite), not mixing of multiple independent return times, and not pinning of one distinguished compatible characteristic. It does not assert r≥3 or growing genus; Newton's two-variable identity and the neutral graph alternative have genuinely degree-two scopes.
* At literal \(t=10^{-80}\), the values of \(\beta^2N\) on \(n=34,35,36\) are approximately \(10^{4.504},10^{9.342},10^{14.181}\). The inherited \(l^{-12}\) loss and unspecified constants in (1) do **not** give the alleged error \(<10^{-500}\) at n34, and the earlier TRACE550 relative theorem is also outside its stated \(|\beta|\le10^{-32}\) window there. At n34, even with no log loss, an estimate of the form \(N^4e^{-c\beta^2m}\) at m=5N/4 needs an exponent coefficient \(c\gtrsim.0415\) for that precision. The \(\operatorname{Tr}\) coherent magnetic factor from TRACE1609 gives lower bounds at n≤33 and may decay thereafter, but its decay alone cannot certify that complementary two-copy rates have such a large positive lower bound. The previous unpublished finite receipts were not recovered; no finite number is reconstructed by extrapolating them.
* The general \(\beta=N^{-a},\,0<a<1/2\) corridor **is proved**, including precise uniform deck output and complete channel control as above. More aggressive subpower phases outside \(b l^{-12}\) and all fixed literal strengths growing as \(N10^{-80}\) remain separate problems. A major finite-onset improvement, e.g. sharp order-one long-arithmetic orbit FGR coercivity with a controlled relative Schur remainder, would be required to certify n34. No such input is presumed.

