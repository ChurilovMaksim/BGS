# The true near-critical winding ensemble has a relative growing-order scalar moment gain

Let $U_N=e^{iN10^{-80}A_N}M_N$, $N=41^n$, with actual zero-fibre dual homoclinic holonomies $W_l=W_l(0)$ of TRACE1253. Write $b_l=P_s^B l\bmod\mathbb Z^2$ for the common stable/unstable homoclinic displacement and use its actual finite fibre maps. Let $\nu=h_*{\rm area}$ be the fixed literal geometric Gibbs probability in bare structural coordinates, exactly as in 8b385907 and 6b7deb73. Put $K=1+10^{-62}$ and $L=N^K\log(2N)$. Consider the following positive deterministic **measurement distribution on actual integer windings**, not on the physical coupling:
\[
  \omega_L(l)=Z_L^{-1}e^{-|l|_\infty/L},\qquad
  Z_L=\sum_{l\in\mathbb Z^2}e^{-|l|_\infty/L}.
\]
It has $Z_L\asymp L^2$. For any physical contraction $A$ in the zero fibre define
\[
  z_l=\operatorname{tr}_N(AW_l),\qquad M_s(A)=\sum_l\omega_L(l)|z_l|^{2s},\qquad
  \operatorname{tr}_N=\operatorname{Tr}/N .
\]
This covers in particular **one fixed actual $A=U_N^m$ at every integer clock**, without a clock average or any averaging of the physical map. There are fixed $c_*,c,D>0$ such that simultaneously for all real $1\le s\le c_*\log\log N$,
\[
 M_{s+1}(A)\le e^{-c e^{-Ds}\log N} M_s(A).                                     \tag{1}
\]
If $M_s(A)>0$, under the actual tilted winding probability $\omega_{L,s}^A(l)=\omega_L(l)|z_l|^{2s}/M_s(A)$,
\[
 \omega_{L,s}^A\{|z_l|\ge e^{-c e^{-Ds}\log N}\}
                     \le e^{-c e^{-Ds}\log N}.                                \tag{2}
\]
For the actual unitary $A=U_N^m$, and indeed for every op-bounded matrix $A$, its ordinary trace-coordinate second moment satisfies
\[
 N^2M_1(A)=\operatorname{tr}_N(AA^*)+o(1)\|A\|^2                              \tag{3}
\]
uniformly. In particular (1) gives a power gain in every adjacent fixed-order ordinary moment and a growing-order gain relative to the preceding actual moment, for a **local polynomial-size winding ensemble**, not just the exponentially large full compatible group of 6b7deb73.

The conclusions persist on the genuinely finite weighted subset $|l|_\infty\le L(\log N)^2$ after restricting and renormalizing, for unitary $A$. At every actual Heisenberg $m$, the case $A=U_N^m$ is then the corresponding moment/tail statement on the **true near-zero compatible twist subset** $\xi_l=B^{\lfloor m/2\rfloor}u_m(l)$ of TRACE1255, with the same weights and no altered return. The number of retained indices is $O(N^{2K}(\log N)^6)$ and they are distinct compatible twists. The unitary moment ratio also remains valid when $A$ contains arbitrary fixed intervening unitary factors or independent extra actual holonomy products, by conditioning: one winding draw must be from this full exponentially tapered law, not from an arbitrary logarithmic library alone. Nothing here determines the value at the distinguished original index $l=0$.

## 1. Exact local translation of the actual winding field

The stable map $S_l(\xi):E_\xi\to E_{\xi+b_l}$ and unstable map $U_l(\xi)$ of TRACE1253 use the real lifts $P_s^B l$ and $-P_u^B l$, respectively, which differ by the integer $l$. They obey exact composition
\[
 S_{l+k}(\xi)=S_k(\xi+b_l)S_l(\xi),\qquad
 U_{l+k}(\xi)=U_k(\xi+b_l)U_l(\xi).                                             \tag{4}
\]
Indeed at finite forward stable comparison time $t$ the middle physical cocycle factors cancel in the product. The remaining exact plane fractional Weyls have collinear stable displacements $B^tP_s^B k$ and $B^tP_s^B l$, whose symplectic product is zero. Their product is exactly the fractional Weyl for the sum, with no Weyl scalar ambiguity. Pass to the defining stable limits. The backward unstable proof is identical with collinear unstable lifts. This is the intrinsic composition between the actual fibres, not an arbitrary independent rephasing in different base charts.

Since $W_l=S_l^*U_l$, the consequence at zero is
\[
 W_{l+k}(0)= S_l(0)^*W_k(b_l)S_l(0) W_l(0).                                    \tag{5}
\]
Thus for each fixed $l$ and every $k$, the actual scalar $z_{l+k}$ is the normalized trace against $W_k(b_l)$ of the single contraction $A_l=S_l(0)W_l(0)A S_l(0)^*$ in that physical fibre. This remains true for arbitrarily large integer $l$. It does not assert that fixed-zero-fibre products of loops are the loop of their sum.

Choose $S=\lfloor N^\kappa\rfloor$ with small fixed $\kappa>0$ as in 8b385907 (4). For $|k|_\infty\le4S$, TRACE1308 gives the uniform actual all-fibre normalized-HS approximation of $W_k(b_l)$ by the positive discrete anti-Wick operator of $e(k\cdot h)$ with its common quadratic scalar. Testing against $A_l$ in normalized trace costs no dimension factor because $\|A_l\|_{2,N}\le1$. Dropping the scalar costs $O(S^2/N)$ on this small box. Put the coherent expectation of $A_l$ on each shifted physical mesh cell, then push forward by $h$ exactly as in 8b385907 §1. We get a measurable $f_l$ on the structural torus with $|f_l|\le1$ and
\[
  z_{l+k}=\int e(k\cdot x) f_l(x)\,d\nu(x)+O(\epsilon_N),\quad
  \int f_l\,d\nu=z_l,\quad S^3\epsilon_N=o(1).                                 \tag{6}
\]
All errors are uniform in the center $l$, contraction $A$, and the small shifts $k$. The only use of long native return is through the fixed actual exterior when choosing $A$. Formula (5), not trace invariance under translating a non-periodic box, is what makes (6) valid at every center.

## 2. Positive polynomial-tapered second moment

We use 409f0374 for the entire centered integer square. For $r\ge N^K$ with $r/N^K$ bounded below by a fixed positive number and bounded above polynomially, its proof gives $\sum_{l\in Q_r}|\operatorname{Tr}(AW_l)|^2\le C|Q_r|\|A\|^2$, with one constant on this range. Its quantitative proof also gives the asymptotic mean $\operatorname{tr}_N(AA^*)$ uniformly when $r/N^K\to\infty$ polynomially bounded. The bound at $r=\lfloor N^K\rfloor$ follows from the fixed-inflation square envelope (9) of that source, not a sharp limit at bounded inflation.

For the weight $\omega_L$, the region $|l|_\infty\le L/\sqrt{\log(2N)}$ contributes only $O(1/\log N)\|A\|^2$ to the ordinary second moment: its weight per point is $O(L^{-2})$ and its whole square energy satisfies the preceding uniform upper bound, since this radius equals $N^K\sqrt{\log(2N)}$. For the complement, one may write the monotone exponential weight as a positive mixture of centered square indicators by
$e^{-r/L}=\sum_{j\ge r}(e^{-j/L}-e^{-(j+1)/L})$. The mixture for the full weighted average has near-zero total mass $O((r/L)^3)$ from radii $j<r$, and its actual energy for those small squares is bounded by the previous estimate. For $L/\sqrt{\log(2N)}\le j\le N L$, all radii meet the quantitative sharp covariance corridor with inflation at least $\sqrt{\log(2N)}$; hence their errors are uniformly $o(1)\|A\|^2$. The remaining mixture above $NL$ has exponentially small mass, costing at most $N^2\|A\|^2$ per ordinary squared trace. The mixture weights sum precisely one. This proves (3). These operations involve only positive second moments, no uncontrolled sum of individual exponentially many Fourier errors.

## 3. Weighted local high-tail and adjacent relative moment estimate

Use the **same fixed actual convolution/Gibbs cutoffs** of 6b7deb73 §§2–3, which depend on $\nu$ but not on the center or physical exterior in (6). In detail for each admitted integer $r$ the cutoff $g_r$ of degree $S$ in each variable has ordinary Lebesgue squared Fourier norm at most $C e^{-q_r}$, $0\le g_r\le1$, and missing probability under $\nu^{*r}$ at most $C(e^{-q_r}+S^{-1/2})$, where
\[
 q_r=d\,e^{-2b_0r}\frac{\log S}{1+r}.
\]
Its large-spectrum count is the actual sparse centered jump-word bound of 8b385907 (10), used in 6b7deb73 (8). No uniform Rajchman decay or independent physical phase law is postulated. Let $t_r=\eta e^{-D r}\log S$ as in that source and choose its stipulated constants and small growing-order range with the strict tariff margin (9).

Raising (6) to integer power $r$ costs at most $r\epsilon_N$ by the contraction bound. The actual scalar powers hence have the same local emission via an independent structural product law $\nu^{\otimes r}$, pushed by summing to $\nu^{*r}$; this is a representation of powers of the **one** actual scalar, not independent exterior operators. Exactly the cutoff Cauchy argument (10) of 6b7deb73 yields at every $l$ with $|z_l|\ge e^{-t_r}$,
\[
 \sum_{k\in Q_S}|z_{l+k}|^{2r}\ge c\,e^{q_r-2rt_r}.                            \tag{7}
\]
At every center $l'$, the same fixed-law large-spectrum packing gives the bound (11) there for the number of $k\in Q_S$ such that $|z_{l'-k}|\ge e^{-t_r}$. This is a true index count: by (6) each shifted scalar contributes its actual $\nu^{*r}$ Fourier coefficient with uniform additive error, and Gram packing retains repeated values if any. Its upper bound is
$C\exp(2rt_r+C_3(t_r+1)[1+\log(\log S/(t_r+1))])$.

Now sum (7) on the high event with the actual weight $\omega_L(l)$. Under the translation $l'=l+k$ the weight at $l'-k$ is at most $e^{S/L}\omega_L(l')$ by the triangle inequality for the sup norm. Each high-event translation is counted within the above packing bound. All sums are nonnegative here; Tonelli makes the infinite exponentially tapered count valid. The strict exponent margin of 6b7deb73 (9) therefore gives
\[
 \omega_L\{|z_l|\ge e^{-t_r}\}\le e^{-q_r/2} M_r(A)                             \tag{8}
\]
after increasing the uniform dimension threshold (there is more than enough fixed constant room in (9) for the factor $e^{S/L}$). Importantly the right side is the actual preceding moment **in this same weighting**, not its value on a larger sharp box or on exponentially many other compatible twists. This is why the taper was chosen. Since $|z_l|\le1$, the normalized tilted upper is also $e^{-q_r/2}$. On the complementary set the next factor $|z_l|^2\le e^{-2t_r}$; hence
$M_{r+1}(A)\le(e^{-2t_r}+e^{-q_r/2})M_r(A)\le e^{-t_r}M_r(A)$.
No division by a possible tiny absolute moment was needed.

For real $s$, use $r=\lceil s\rceil$ and the monotonicity of the tilted tail and adjacent ratio for $X=|z_l|^2\in[0,1]$ exactly as in 6b7deb73 §4 (nonnegative covariance of increasing functions), with its small constant ceiling buffer. Since $t_r\ge c e^{-Ds}\log N$, this gives (1),(2). The identically zero moment case has zero adjacent moments; no normalized tilt is then asserted.

## 4. Actual finite compatible subset, truncation, and physical pulse interleaving

If $A$ is unitary then (3) and Jensen give $M_s(A)\ge (c/N^2)^s$ for every admitted $s\ge1$. The excluded exponential-weight tail beyond $L(\log N)^2$ has probability $O((1+\log^2N)e^{-(\log N)^2})$, by a direct two-dimensional shell sum. Since normalized absolute moments are at most one, the tail and renormalization are negligible relative to all the admitted moments and to the stretched exponential factors (1),(2). Thus, with harmless weakening of their fixed $c$, (1),(2) persist for the renormalized finite winding subset and every unitary $A$. This also shows that independent additional true loop products interleaved by any fixed unitaries can be included: condition on every other actual draw, use (1) on the one full tapered pulse with unitary exterior $A$, then integrate. The same integer high-event inequality (8) applies conditionally and integrates with the true preceding conditional moments, so its normalized tilted version and then the real-order conclusion persist. This requires neither higher unitary tensor designs nor a claim about a sole logarithmic library's atoms.

For the original choice $A=U^m$, let $m\asymp N$. The actual finite loop identity TRACE1253 (6), and TRACE1255 (7) in the centered chart, give
\[
 \left|\operatorname{tr}_N V_{\xi_l,m}-z_l\right|
   \le C(\tau|l|+|l|^2/N)\lambda^{-m/2},\qquad
 \xi_l=B^{\lfloor m/2\rfloor}u_m(l).
\]
Here the trace at $\xi_l$ equals trace at the shifted starting twist by actual cyclic conjugation. The retained $|l|=O(N^K(\log N)^3)$ are polynomial, and the balanced shift matrix has norm $O(\lambda^{-m/2})$, so all these points are in the same tiny physical chart. The annihilator lower bound of TRACE1255 gives injectivity on this polynomial box. Its cardinality is $O(N^{2K}(\log N)^6)$. The exponential trace approximation is negligible relative to $(c/N^2)^s$ even for $s=O(\log\log N)$. It transfers adjacent moment and ordinary second-moment estimates directly. For tails use the actual high-event bound (8) at a slightly stronger threshold (and the finite truncation estimate); a constant shortening of the stated exponent yields (2) also for the true compatible traces. No new exterior is substituted for the native $V_{\xi_l,m}$.

**Scope and principal boundary.** The proof is of a local actual weighted winding high-moment ladder, uniform in the fixed *physical* exterior and therefore valid on the near-zero true compatible subset at each fixed actual clock. It does not infer a 2-design from a first design or randomize the literal pin. The probability of the distinguished original index $l=0$ is only of order $N^{-2K}\log^{-2}N$; the strict entropy/large-spectrum exponent gained here need not dominate $2(K-1)$ or produce the moment orders comparable to $N/\log N$ needed for a direct prescribed-point argument. The full fixed-strength canonical value $V_N$ and Sine-2 therefore remain open.
