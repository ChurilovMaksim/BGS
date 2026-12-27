# An arithmetic Fourier sieve inside each compatible native deck

> **Superseded for novelty: do not register this arithmetic sieve as a new scalar theorem.** A later source audit found the main-branch December 4 unmarked all-winding coefficient bound already implies a strictly stronger sieve by the finite pullback $x\mapsto Nx$ on the characteristic grid. The last section's contrast with TRACE-501/502 alone is true but incomplete as a global novelty claim. Use **moving-aperture-excursion.md** for the separate real-center operator theorem and precise comparison.

**Review draft, 27 December 2026.** This result assumes the native analytic inputs of TRACE-1613 (unmerged PR #519, head 55fa9da5d3592569ece1ffceb689dc223926c411), particularly its §§1–3,5, and the sources TRACE-1317, 1551, 1426 and 522 identified there. It is not a proof of a pinned spectral limit, conditional Haar-2, or a full unitary design. The absolute Fourier sum here is for the *second*, not fourth, moment.

## 1. Statement

Fix the literal physical coupling $\tau=10^{-80}$, $N=41^n\to\infty$, and a fixed Heisenberg band $\alpha N\le m\le bN$, $0<\alpha<b$. Write $e(s)=\exp(2\pi i s)$ and use the exact ordinary integer midpoint Weyls and one-body cocycle $B(x)$ of TRACE-1613; in particular $Q=\operatorname{Ad} U_N$ is the pinned one-copy adjoint. Put
\[
 T=\begin{pmatrix}3&2\\4&3\end{pmatrix},\quad R=T^\mathsf{t},\quad
 J(v_1,v_2)=(-v_2,v_1),\quad L=JTJ^{-1},\quad
 D_m=R^m-I,\quad K_m=\ker(D_m:\mathbb T^2\to\mathbb T^2),\quad
 \Delta_m=|\det D_m|,\quad H_m=\mathbb Z^2/(T^m-I)\mathbb Z^2.
\]
Thus $H_m=\widehat K_m$, $\Delta_m=\lambda^m+\lambda^{-m}-2$ and $\lambda=3+2\sqrt2$. For a fixed integer representative of $h\in(\mathbb Z/N)^2$ and $k\in H_m$, choose an integer representative of $k$ and define
\[
 F_h(x)=|\operatorname{Tr}(B_m(x)W_{Jh})|^2,\qquad
 C_h(k)=\frac{1}{\Delta_m}\sum_{D_m x=h/N}e(k\cdot x)F_h(x).
\]
Replacing $k$ by $k+(T^m-I)w$ multiplies $C_h(k)$ by the unit phase $e(w\cdot h/N)$, so its modulus is intrinsic.

**Theorem.** For every $P>0$ there is $c=c(P,\alpha,b,\tau)>0$ such that, uniformly in $m,h$, for
\[
 \log(2Q_*)\le c\,\frac{m}{(\log N)^3(1+\log\log N)^3},
 \qquad
 \boxed{\quad\sum_{\substack{k\in H_m\\1<\operatorname{ord}(k)\le Q_*}}
       |C_h(k)|=O_P(N^{-P}).\quad}                                      \tag{1}
\]
The bound is on the union of **all** orders up to the cutoff and on the **sum of absolute values**, not only each individual mode. The cutoff constant and onset can be very small and very large respectively; no numerical onset at modest $n$ is implied.

If $S\le K_m$ and the exponent of $S^\perp\subset H_m$ is at most $Q_*$, then at every $x_0$ with $D_mx_0=h/N$,
\[
 |S|^{-1}\sum_{x\in x_0+S}F_h(x)=1+O_P(N^{-P}).                          \tag{2}
\]
Indeed on $x_0+K_m$ the indicator of $x_0+S$ is $(|S|/\Delta_m)\sum_{k\in S^\perp}e(k\cdot(x-x_0))$; its $k=0$ term is TRACE-1613, and all others are bounded in (1). In particular $S=(R^d-I)K_m$ with $d\mid m$ has index $\Delta_d$: its defining homomorphism has kernel $K_d\subset K_m$, and finite image index equals kernel size. The quotient is killed by $\Delta_d$, because the integer adjugate of $R^d-I$ commutes with $R$ and preserves $K_m$. Thus (2) holds for every coset whenever
\[
  d\mid m,\qquad d\le c'\frac{m}{(\log N)^3(1+\log\log N)^3}.
\]
For example choose $d=\lfloor N/(\log N)^4\rfloor$ and a multiple $m$ in $[5N/4,7N/4]$. There is such a multiple for all sufficiently large $N$. The coset index grows like $\lambda^d$, and for this choice (2) is superpolynomially accurate (for any fixed $P$ its bound eventually holds).

## 2. Exact twisted Fourier relift, including the seam

Let $s_N=\lceil 64\tau N\rceil$ and cut the actual adjoint kick Taylor expansion at that degree. TRACE-1613 §5 bounds the one-step error on the real cover, including the pin, by $\varepsilon=2^{-s_N}$ for all sufficiently large $N$. Write $Q^{\mathrm c}$ for the pinned **cut** step. The cut lifted innovations satisfy $|u(n)|,|s(n)|\le16s_N$, where $u(v)=v_1+v_2/\sqrt2$, $s(v)=v_1-v_2/\sqrt2$. Set $a=2048\tau N$ and $G=\{v:|u(v)|,|s(v)|\le a\}$. For any real $c\bmod N\mathbb Z^2$, not necessarily an integer, let $P_c$ retain the ordinary Weyl residues with a representative in $c+G$. The offset of a retained residue from $c$ in $G$ is unique because this aperture has diameter less than a fundamental $N$-period in every relevant coordinate. Put
\[
 \mathcal T_m^{\mathrm c}(c)=P_{T^mc}Q^{\mathrm c}P_{T^{m-1}c}
   \cdots P_{Tc}Q^{\mathrm c}P_c .
\]
For each $k$ choose the representative for which $p=(T^m-I)^{-1}k\in[0,1)^2$. Before any approximation of the cut transfer,
\[
 C_h^{\mathrm c}(k)=
 \sum_{\substack{z\in(\mathbb Z/N)^2\\(T^m-I)z=k\bmod N}}
        e(h\cdot z/N)\operatorname{Tr}\mathcal T_m^{\mathrm c}(z-p).        \tag{3}
\]

Here $F_h^{\mathrm c}$ and $C_h^{\mathrm c}$ mean the same finite-cover sample of the trace of the **cut adjoint product** including the deck insertion, not the squared modulus of a separately cut one-body amplitude. To prove (3), take the Fourier diagonal of $M_{e(k\cdot x)}\mathscr L_{\mathrm c}^m\mathscr D_h$, with $\mathscr L f(x)=\operatorname{Ad}B(x)f(Rx)$ and $\mathscr D_h f(x)=\operatorname{Ad}W_{Jh}f(x-h/N)$. On an incoming $e(l\cdot x)W_d$ the deck factor is $e(h\cdot(d-l)/N)$, evaluated **before** the marked multiplication. This diagonal equals the displayed finite-cover sample: for each Fourier coefficient of the cut product, the diagonal condition is that its frequency plus $k$ lies in $(T^m-I)\mathbb Z^2$; this is precisely orthogonality on $K_m$, and the translate gives the deck phase. Finitely many Fourier coefficients are involved; $T^m-I$ is injective on the integer lattice, so there is no appeal to an infinite-dimensional trace norm.

In detail, for each closed internal path $d_m=d_0$ the diagonal base frequency obeys $l_m=l_0-k$, while the step rule is $l_{j+1}=Tl_j+n_j$ and $d_{j+1}=Td_j+n_j\bmod N$. With $z=d_0-l_0\bmod N$, the residue difference at time $j$ equals $T^jz$. Closure is exactly $(T^m-I)z=k\bmod N$. Set $r_j=l_j+T^jp$. Then $r_{j+1}=Tr_j+n_j$ and $r_m=r_0$. Extending this forced recurrence periodically, stable forward and unstable backward iteration give at all dates
\[
 |s(r_j)|\le\frac{16s_N}{1-\lambda^{-1}},\qquad
 |u(r_j)|\le\frac{16s_N}{\lambda-1},
\]
so $r_j\in G$. This uses real, not integer, coordinates. The internal physical label thus belongs to $T^j(z-p)+G\bmod N$. Conversely on a closed path of the displayed compressed cut maps, lift its uniquely small offsets $r_j\in G$ by $d_j=T^j(z-p)+r_j\bmod N$. They have fractional parts $T^j p\bmod\mathbb Z^2$, so $l_j=r_j-T^j p$ are integers. The integer $r_{j+1}-Tr_j$ is congruent mod $N$ to the physical cut innovation. The strict chart margin from TRACE-1613, $8\sqrt2\,a+9s_N<N$, identifies the two as integers. At the seam $T^m(z-p)=z-p\bmod N$, so uniqueness for the same final physical label gives $r_m=r_0$ and $l_m=l_0-k$. Hence the match is bijective, including every coefficient. Fixed ordinary physical Weyl representatives are used on both sides, so internal ordinary-half alias phases are already included in their actual matrix elements. No phase is introduced by an affine real reindexing. The only exterior factor is the incoming $e(h\cdot z/N)$. For different lifts $p\mapsto p+w$, $k\mapsto k+(T^m-I)w$, the same physical centers use $z\mapsto z+w$, giving exactly the phase change checked above.

The sampled cut error is at most $N^2m\varepsilon(1+\varepsilon)^m$ per character. Returning to the true pinned $Q$ in every compression costs at most $N^4m\varepsilon(1+\varepsilon)^m$ per character (at most $N^2$ sectors, each trace costs at most its dimension $N^2$). At most $\sum_{q\le Q_*}q^2\le(Q_*+1)^3$ characters have order below the cutoff because $H_m$ has rank at most two. Thus for $m\asymp N$ all these errors together are $O_P(N^{-P})$: $\log Q_*=o(N)$ and $\tau$ is held fixed and positive. One must not use this last summation beyond the stated clock range without redoing the error budget.

## 3. A single informative date with logarithmic padding

For the true $Q$, let $c_j=T^jc$, $y_j=Jc_j/N\bmod1$, so $y_{j+1}=Ly_j$. Choose fixed $\epsilon_0>0$ small enough that the centered lift $v$ of $\|y\|<\epsilon_0$ satisfies $\|Lv\|_\infty<1/2$. Call a date informative when $\|y_j\|\ge\epsilon_0$. Take $J_0=\lceil C_J\log\log(3N)\rceil$. The genuine translated coherent cutoffs of TRACE-1613 §2 work for arbitrary real $c_j$: on $d\in c_j+G$ the *ordinary* cutoff tested at $Jd/N-y_j$ equals one exactly, while every Fourier term of the smooth translated cutoff acquires only a unit phase. The support separation and Hölder/Fourier bounds there are uniform under such translations, and the transported phase uses $y_{j+t}=L^t y_j$. No rationality or discrete translation operator is assumed.

Consider a window of $M$ steps, $M\asymp A\log N$ (integer and centered at an informative $t$). For normalized $F_0$ in the starting aperture put $F_{j+1}=P_{c_{j+1}}QF_j$, $e_j=QF_j-F_{j+1}$ and $\delta=\sum\|e_j\|_2^2=1-\|F_M\|_2^2$. The Hilbert–Schmidt norm is normalized. Let $D_j=\sum_{l\in\mathcal L}\|(R_l-e(l\cdot y_j))F_j\|_2^2$ with $\mathcal L=\{(7,0),(0,1),(1,0)\}$ the anchors in TRACE-1613. Retaining $\delta$, rather than its upper bound one, in that proof gives
\[
 D_t\le C(\eta+J_0^2\delta),\qquad
 \sum_{J_0\le j\le M-J_0}D_j\le C(M\eta+J_0^3\delta),\quad
 \eta=\lambda^{-2J_0}+J_0N^{-\gamma}.                                      \tag{4}
\]
Indeed the transported cutoff at a fixed lag $s$ costs a uniform small symbol error plus $C|s|\sum_{\rm between}\|e_i\|^2$ by the unitary telescope, including negative lags. Summing over lags gives the pointwise $J_0^2$ cost; after summing also over dates each error appears in at most $|s|$ intervals at lag $s$, giving $J_0^3$. The symbol comparison here is just the polylogarithmic $J_0$ from the unmerged input.

Write $Y_j=|F_j|-\operatorname{tr}_N|F_j|I$. The matrix absolute-value inequality from TRACE-1613 gives $\|QY_j-Y_{j+1}\|_2^2\le 2\|e_j\|_2^2$; the unphased anchor defects are bounded by twice their phased counterparts on $F_j$. Apply the phase-uniform joint gap $c/\log N$ of TRACE-1551 to the time Fourier transform of $f(j/M)Y_j$, with $f$ smooth, supported in the middle half and one on the middle third. Parseval and (4) give
\[
 \frac1M\sum_{M/3\le j\le 2M/3}\|Y_j\|_2^2
       \le C(\log N)^2\{\eta+J_0^3\delta/M+M^{-2}\}.                        \tag{5}
\]
The free transport residual contributes $O(\delta)$ to the squared sum; the change of taper contributes $\sum_j O(M^{-2})\|Y_j\|_2^2=O(1/M)$ **before** division by $M$. Also
$|\|Y_j\|_2-\|Y_t\|_2|\le\sqrt{2M\delta}$, by summing the norm transport differences.

Whenever $\|F_M\|_2>1/2$, the native trace/polar test in TRACE-1613 §3 at an informative middle date gives $\|Y_t\|_2^2+D_t\ge c_*>0$: if $Y_t$ is small, $F_t$ is close to a sufficiently large scalar multiple of its unitary polar extension; the unitary trace test at one of the two basis holonomies with $|\operatorname{tr}_N W_l|\ge b_*>0$ then forces its phased defect. These constants depend on the fixed threshold and the native system but not the fractional center or denominator. Choose $C_J$ sufficiently large that $(\log N)^2\eta=o(1)$, then $A$ sufficiently large to bound the $A^{-2}$ taper contribution in (5), then $c_0$ sufficiently small. If
\[
 \delta\le\delta_0=\frac{c_0}{(\log N)(1+\log\log N)^3},
\]
(4), (5) and the norm variation make $\|Y_t\|_2^2+D_t<c_*$, a contradiction. Indeed $J_0^3\delta(\log N)^2/M=O(c_0/A)$ (constants may depend on $C_J$), and $M\delta=O(Ac_0)$; one chooses $c_0$ only after $A$. If $\|F_M\|_2\le1/2$, loss is already at least $3/4$. Thus every padded informative window has operator norm at most $\sqrt{1-\delta_0}$.

Put $V_m(y)=\#\{0\le j<m:\|L^j y\|\ge\epsilon_0\}$. Drop the at most $O(M)$ dates next to the ends, then greedily select disjoint length-$M$ windows around informative dates: each chosen midpoint rules out at most $2M+1$ possible midpoints. By submultiplicativity all gaps cost at most one, so for a uniform $C$,
\[
 \|\mathcal T_m(c)\|\le C\exp[-a_N V_m(Jc/N)],\qquad
 a_N=\frac{c_1}{(\log N)^2(1+\log\log N)^3}.                              \tag{6}
\]
Removing the endpoint dates only costs a bounded multiplicative factor. There is no Diophantine restriction in (6).

## 4. Counting sparse excursion words before summing sectors

All pairs $(k,z)$ in (3) whose $k$ has order at most $Q_*$ inject into the finite $L$-invariant set
\[
 \mathscr Y=\{y\in\operatorname{Fix}L^m:\operatorname{ord}(Ny)\le Q_*\},
 \qquad (k,z)\longmapsto J(z-p)/N.
\]
Indeed $-NJ^{-1}y$ recovers $p\bmod\mathbb Z^2$ and hence $k$, and then $z$ is determined mod $N$. Only $k=z=0$ yields $y=0$. Distinct points are at distance at least $1/(NQ_*^2)$ in torus sup norm: the least common multiple of the orders of $Ny,Ny'$ is at most $Q_*^2$. Put $\ell=2\lceil C_2\log(2NQ_*^2)\rceil+1$ with $C_2$ large, and $r=\lfloor m/\ell\rfloor$.

To code a point $y$ take the centered lifts $v_j\in[-1/2,1/2)^2$ for $0\le j<\ell$. The integer jumps $Lv_j-v_{j+1}$ take only a fixed finite set of values. Two points with the same jump word have a lift difference evolving by $L$ on the whole window, bounded at both endpoints. Stable and unstable projections from the respective endpoints bound the *middle* difference by $C\lambda^{-(\ell-2)/2}<1/(NQ_*^2)$, forcing equality at that time and hence at time zero. Jumps can be nonzero only following an informative date, by the choice of $\epsilon_0$. The all-zero word has the origin as its unique preimage. Consequently for $j\ge1$
\[
 \#\{y\in\mathscr Y\setminus\{0\}:V_\ell(y)=j\}
   \le \sum_{i=0}^j{\ell\choose i}C_3^i\le (C_4\ell)^{C_5j}.
\]
No maximal-entropy or probabilistic assertion is used. Divide $m$ into $r$ consecutive $\ell$-windows and a remainder. Dropping the remainder, the geometric-mean to arithmetic-mean inequality gives
\[
 e^{-a_N V_m(y)}
 \le \frac1r\sum_{i=0}^{r-1}e^{-a_N r V_\ell(L^{i\ell}y)}.
\]
The maps $L^{i\ell}$ permute $\mathscr Y\setminus\{0\}$. Therefore
\[
 \sum_{y\in\mathscr Y\setminus\{0\}}e^{-a_N V_m(y)}
   \le\sum_{j\ge1}[(C_4\ell)^{C_5}e^{-a_Nr}]^j .                         \tag{7}
\]
For the cutoff in (1), with $c$ sufficiently small depending on $P$, $a_Nr\ge(P+C_6)\log N$, while $\ell=O(N)$. This makes (7) $O(N^{-P-3})$. Each returned compression has trace at most $N^2$ times its norm. Equations (3), (6), (7) and the total cut error finish (1), uniformly in $h$.

## 5. Genuine new Fourier range and exact limitation

For a nonzero character $k$ of order $q$, every representative satisfies $qk=(T^m-I)w$ with $w\ne0$ an integer vector. Since $|s(w)u(w)|=|w_1^2-w_2^2/2|\ge1/2$,
\[
 q\,\max(|s(k)|,|u(k)|)\ge\sqrt{\Delta_m/2}.
\]
For $q=e^{o(m)}$ these modes have no representative in the previously controlled radius $e^{.8m}$ (even before the additional physical $N$ factor in that radius convention), because $\frac12\log\lambda>.8$. The improvement concerns individually unaveraged original deck indices and new arithmetic directions *within* them; an exponentially fine spatial rectangle and an arithmetic subcoset are distinct observables.

For completeness, these averages alone do not characterize the pin. The rank-two group $H_m$ has a character $\chi$ of maximal order $M\ge\sqrt{\Delta_m}$. On the physical twist group $K_m$ compare the nonnegative arrays
\[
 F_{\rm peak}(\theta)=N^{-2}\left|\sum_{j=0}^{N^2-1}\chi(\theta)^j\right|^2,
 \qquad F_{\rm null}(\theta)=1-\Re\chi(\theta).
\]
On each actual lift $x=x_0+y$, $y\in K_m$, use $\theta=Nx=Nx_0+Ny\in K_m$. All nonconstant frequencies in those arrays pulled back to $y$ have order at least $M/N^3\gg Q_*$: they are powers $N j$ with $0<|j|<N^2$. Both have mean one on every coset tested by (2), and no coefficients of order in (1), but take values $N^2$ and $0$ at the pin. These are elementary finite positive arrays only, not the native cocycle or a time-consistent surrogate. The remaining high-conductor Fourier sum at zero, including its signs, is not estimated here. Since the trace at zero is $\sum_{k\in H_m} C_0(k)$ for $h=0$ (choose the origin section), (1) leaves that sum on high orders; it does not prove that the weighted pinned trace statistic tends to $8/3$.

