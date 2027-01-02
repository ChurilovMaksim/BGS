# Actual opposite critical-width conditional compression: complete moment graph law and a strict non-free fourth moment

**Native candidate; independent review required.** Keep the actual generic-center physical positive aperture \(C=\operatorname{AW}(g_N)\) of the native fb578bf1 and fcd58348, trace fraction \(a=\operatorname{tr}_N C\to0\) inverse iterated logarithmic, or the actual hard aperture \(P\) via its thin-margin profile. Write \(s=s_N\) for the opposite mesoscopic width, with \(s/a\to\lambda\in(0,\infty)\), and let \(f,g\) be fixed smooth compactly supported nonnegative real spectral profiles with \(I_f=\int f>0,\int g>0\). Retain the single uniform common origin \(\Theta\), the actual microscopic multiplier \(M_\Theta=E_{\Theta,f}^{(1/N)}\), the opposite multiplier \(E_\Theta=E_{\Theta+\omega,g}^{(s)}\) with \(\omega\) fixed away from zero modulo \(2\pi\) (in particular \(\pi\)), and for every fixed \(k\ge0\) the positive moment
\[
 H_{k,N}=\mathbb E_\Theta\operatorname{Tr}\bigl(M_\Theta C E_\Theta C
                              \cdots E_\Theta C\bigr),
\]
with \(k\) spectral factors \(E_\Theta\) and \(k+1\) apertures; for hard aperture use \(P\) everywhere. Write
\[
 \tau_\ell=\lim_N \frac{1}{a}\int g_N^\ell,\quad \ell\ge1,\qquad \tau_1=1,\quad 0\le\tau_\ell\le1
\]
for the fixed radial majority-threshold profile limits (hard case \(\tau_\ell=1\)). Here \(\tau_2\) is the soft constant already used in fcd58348. For a partition \(\pi\) of the time labels \(\{0,\dots,k\}\), let \(r=|\pi|\), \(v_j\) be the block of \(j\), and anchor the coordinate of \(v_0\) to \(x_{v_0}=0\). Define its graph integral
\[
 I_\pi(g)=(2\pi)^{-k}\!\int_{\mathbb R^{r-1}}
       \prod_{j=1}^k\widehat g(x_{v_j}-x_{v_{j-1}})\,
                         \prod_{v\ne v_0} dx_v,\qquad
 \widehat g(u)=\int g(y)e^{-iuy}\,dy .
                                                                            \tag{1}
\]
Empty products/integrals are one. This is a connected multigraph path, with loops and multiple edges allowed; the graph integral is finite by a spanning tree estimate. Then the actual native limit is
\[
 \boxed{
 \frac{H_{k,N}}{a^{k+1} I_f/(2\pi)}
 \ \longrightarrow\
 \sum_{\substack{\pi\text{ partition of }0,\ldots,k\\v_0=v_k}}
     \lambda^{k-r+1}\left(\prod_{v\in\pi}\tau_{|v|}\right) I_\pi(g).
 }\tag{2}
\]
Thus the trace-weighted spectral law of the actual positive conditional compression \(L_\Theta=C^{1/2}E_\Theta C^{1/2}/a\) (hard \(L_\Theta=P E_\Theta P/a\) on the physical range), weighted by \(C^{1/2} M_\Theta C^{1/2}\) and root-averaged with total normalization \(a I_f/(2\pi)\), converges weakly to a unique probability law having all moments (2). In the hard case the first three moments agree with those of the free compound Poisson law with cumulants \(\kappa_j=\lambda(2\pi)^{-1}\int g^j\), but the fourth has a **strictly positive extra crossing term**, so the actual law is not that free Poisson law. This is a native conditional compression statement, not an eigenphase law or an assertion of independence of the selected antipodal eigenvector marks. It retains the one common origin and uses only actual all-odd short Egorov, positive classical recurrence and relative Gibbs inputs of fb578bf1; no unaveraged nonzero-net short supertrace is needed. It does NOT prove native reflection-generator cancellation, canonical J2, or Sine2.

## 1. Exact net-zero expansion and short time calculus for every fixed order

For the fixed spectral profiles, write
\[
 \alpha_q=\widehat f(q/N)/(2\pi N),\qquad \beta_d=s\widehat g(sd)/(2\pi).
\]
The complete spectral Fourier series are absolutely convergent at each finite N. Common-origin integration imposes the exact relation \(q=-\sum_{j=1}^k d_j\). With the same covariance orientation as fcd58348, the resulting signed phase is \(e^{-i\omega\sum_j d_j}\); the word trace consists of successive conjugates of \(C\) at cumulative times \(t_0=0,t_j=\sum_{\ell=1}^j d_\ell\), possibly in reverse order or with every sign inverted, which gives the same formula after relabeling/simultaneous orientation choice. Define \(T(t)=\int\prod_{j=0}^k g_N(F^{t_j}x)\,dx\). Then
\[
 H_{k,N}=\frac{I_f}{2\pi}
      \sum_{d_1,\ldots,d_k\in\mathbb Z}
        \left(\prod_{j=1}^k\beta_{d_j}\right)
               e^{-i\omega t_k} T(t)+o(a^{k+1}),                             \tag{3}
\]
where the displayed classical sum can be restricted to \(|d_j|\le D=\lceil a^{-A}\rceil\) initially and restored where convenient by its Schwartz tails. We detail the uniform errors. For every fixed \(k\), \(\sup|\alpha|\le C/N\), \(\sum|\beta|\le C\), and the tails of each \(\beta\) outside \(D=\log^{o(1)}N\) beat any prescribed power of \(a\); an ordinary trace bound \(N\) gives \(o(a^{k+1})\) tail cost. For hard aperture replace each of its \(k+1\) factors by its actual thin-margin smooth positive \(C\) only AFTER the exact origin integration, costing \(O(\eta_N)\) where \(\eta_N=\|P-C\|_1/N\) can be chosen \(o(a^{k+1})\) by that thin profile approximation (choose a fixed margin exponent depending on the requested fixed \(k\)). The hard aperture itself remains unchanged. Ordinary short-time trace Egorov and AW/Weyl multiplication with finitely many derivatives give \(N T(t)+N^{o(1)}\) uniformly through \(kD=\log^{o(1)}N\); after multiplying \(\alpha\) this error is \(N^{-1+o(1)}=o(a^{k+1})\). Replacing \(\alpha_{-t_k}\) by \(\alpha_0=I_f/(2\pi N)\) costs \(O(kD/N)=o(a^{k+1})\), since \(\widehat f\) has bounded derivative. Bounded \(\ell^1\) product sums control every error just stated. No signed orbit sum or long-clock Egorov is used.

The physical profile has area mean \(a+N^{-1+o(1)}\). Its powers \(g_N^\ell\) (\(\ell\) fixed) have the same radial nonincreasing layer-cake approximation and negligible tail as \(g_N\); the majority-threshold limit in 2aaf71fc yields \(\int g_N^\ell/a\to\tau_\ell\). In the hard-margin approximation all these limits are one, since the non-unit boundary has vanishing relative area. No rate of convergence to \(\tau_\ell\) is required.

## 2. Positive short recurrence suffices for all near-but-distinct time clusters

Use \(L=C_L\log(1/a)\), choosing \(C_L\) large depending only on the fixed order and desired fixed error power. The actual generic-center short recurrence from Chazottes--Collet arXiv:1007.0171v2 Proposition 4.1 (printed p15), as authenticated in fb578bf1 and 2aaf71fc, gives for some fixed \(\eta>0\)
\[
 \sum_{1\le |d|\le (k+1)L} R(d)=O(a^{1+\eta}),
 \quad R(d)=\int g_N(x)g_N(F^d x)\,dx .                                    \tag{4}
\]
This follows from the polynomial-in-radius recurrence and exceptional-set bounds in the exponential tower case with logarithmic cutoff (the additional fixed factor \(k+1\) is admissible); no generic mixing estimate is applied to an arbitrarily sharp time-dependent physical product. The same relative Gibbs cylinder separation of fb578bf1 applies to any fixed number of observations and to their powers: approximate each profile by local symbolic cylinder values of window length \(O(\log(1/a))\), \(L^1\) error \(O(a^M)\) via radial layer cake; for clusters separated by \(\ge L\), telescope the relative Ruelle prefix-cylinder estimate over the fixed number of clusters. Cluster span is immaterial for that relative estimate, and all values are bounded by one. This gives
\[
 T(t)=\prod_{\mathcal C}\int
          \prod_{v\in\mathcal C}g_N(F^{t_v}x)^{\ell_v}dx
             +O(a^M),                                                      \tag{5}
\]
uniformly when distinct times are split into consecutive clusters separated by gaps \(\ge L\); here \(v\) denotes a block of the exact time equality partition and \(\ell_v\) its multiplicity. For a single cluster the formula is trivial. Choose the fixed error exponent \(M>k+2\) so the summed error is negligible by bounded \(\ell^1\) coefficient product in (3).

Fix an exact equality partition with \(r\) distinct time values, and sort these values in increasing order. Cluster them by joining consecutive gaps \(<L\), giving \(h\) clusters. If \(h<r\), there is at least one multi-time cluster. Choose its least time as representative and express the other distinct times as integer offsets, with adjacent positive gaps \(<L\); thus all offsets are \(O(kL)\). The cluster containing \(t_0=0\) has its representative fixed after its offsets are chosen. For each fixed pattern of clusters, their internal order and offsets, the graph obtained from the path \(v_0,\dots,v_k\) by contracting every cluster is connected. Choose a spanning tree of its \(h\) vertices. Every tree edge contributes one factor \(|\beta_{u-v+c}|\) for integer representative difference plus a fixed offset; all other \(k-h+1\) edges contribute at most \(Cs\) each. Sum the representatives along the tree, dropping all remaining ordering and distinctness restrictions: by \(\ell^1\) summability of \(\beta\), the resulting absolute coefficient weight is at most \(C_k s^{k-h+1}\), uniformly in the chosen offsets. Loop edges are among the non-tree edges. This argument works whether or not endpoints lie in the same cluster.

A singleton cluster's physical integral in (5) is \(O(a)\). For a multi-time cluster of \(r_c\ge2\) distinct values, use \(0\le g_N\le1\) to bound the integral by the pair \(R(d)\) at its first two consecutive times; \(d\) is a positive gap \(<L\). Sum that gap using (4), and all its remaining \(r_c-2\) gaps/offsets using \(O(L^{r_c-2})\). The cluster's summed bound is \(O(a^{1+\eta} L^{r_c-2})\). Representative-free product (5) and the uniform tree estimate give, for every partition/order/cluster pattern with at least one non-singleton cluster,
\[
 C_k s^{k-h+1} a^h\, a^\eta (1+L)^k=o(a^{k+1}),
\]
because \(s\asymp a\). There are finitely many patterns for fixed \(k\). Thus every near-but-distinct time pattern is negligible in the actual signed moment, by a positive comparison applied only to these classical short trace visits.

For the remaining separated distinct times, (5) gives
\[
 T(t)=\prod_{v\in\pi}\int g_N^{\ell_v}
                  +O(a^M)
     =a^r\prod_v(\tau_{\ell_v}+o(1))+O(a^M).                               \tag{6}
\]
The resulting replacement is legitimate after the fixed equality partition coefficient sum \(O(s^{k-r+1})\), another instance of the same spanning tree bound with \(h=r\). To restore all distinct-time choices including the excluded near gaps for this deterministic baseline, impose one nonzero short representative difference \(<L\) and sum over its \(O(L)\) possible offsets, contracting that pair of vertices for the coefficient estimate. This gives \(O(L s^{k-r+2})\) instead of \(O(s^{k-r+1})\); multiplied by \(a^r\) it is \(o(a^{k+1})\). Requiring the representatives of an exact equality partition to be distinct can itself be removed for calculating its leading coefficient: for any additional equality constraint the same contraction bound gives \(O(s^{k-r+2})\) (no \(L\) factor). This last statement only permits restoring lattice coordinates in each fixed deterministic partition baseline; it does not merge physical profiles or double-count their actual equality masses. There are finitely many pairs. We may also restore the short-wave cutoff tails in each graph sum: along a spanning tree containing any specified non-loop edge with \(|d|>D\), use its \(\ell^1\) tail in place of its \(\ell^1\) sum; loop edges have fixed \(d=0\). Again negligible at the needed relative power.

## 3. Graph-integral lattice limit and opposite endpoint constraint

For partition \(\pi\) the now-unrestricted representative sum is a lattice in \(r-1\) variables, with anchored vertex \(v_0\). The cumulative time differences along the path give the coefficient
\[
 s^k(2\pi)^{-k}\!
   \sum_{\mathbf n\in\mathbb Z^{r-1}}
      \prod_{j=1}^k\widehat g(s(n_{v_j}-n_{v_{j-1}}))
                       e^{-i\omega n_{v_k}},\quad n_{v_0}=0.                \tag{7}
\]
As a function of its \(r-1\) real vertex coordinates, the graph product is Schwartz: the path graph is connected, every coordinate is a sum of spanning-tree differences from the anchored vertex, and every edge factor is Schwartz in its argument. Product derivatives and the same tree bound give all polynomially weighted seminorms. If \(v_k=v_0\), the phase in (7) is identically one and the lattice Riemann sum (or Poisson summation) gives \(s^{k-r+1}(I_\pi(g)+o(1))\). If \(v_k\ne v_0\), Poisson summation of this Schwartz product has all dual arguments \((2\pi\mathbf l+\omega e_{v_k})/s\); the fixed separated \(\omega\) makes their distances from zero uniformly \(\gtrsim 1/s\), with rapid decay summable over \(\mathbf l\). Hence (7) is \(s^{k-r+1}O_M(s^M)\) for every fixed \(M\). This is a genuine oscillatory endpoint cancellation, not replacing the nonzero phase by absolute values. The one-vertex case has no free coordinate and endpoints necessarily coincide.

Multiplying these graph sums by (6) and using \(a^r s^{k-r+1}/a^{k+1}\to\lambda^{k-r+1}\) proves (2). No level set of cubic or higher spectral ratios is assumed.

## 4. Unique conditional positive moment law

At finite \(N\), define the positive measure in (2) by
\[
 \nu_N(B)=\frac{\mathbb E_\Theta\operatorname{Tr}
       (C^{1/2}M_\Theta C^{1/2}\,{\bf1}_B(L_\Theta))}
                       {a I_f/(2\pi)},\qquad
 L_\Theta=C^{1/2}E_\Theta C^{1/2}/a .
\]
This is a probability measure on \([0,\infty)\), because the common-origin mean of \(M_\Theta\) equals \((I_f/(2\pi N))I\). Positive trace pairing and cyclicity give its \(k\)-th moment precisely \(H_{k,N}/(a^{k+1} I_f/(2\pi))\), including \(k=0\). The hard case uses \(C=P\). Bounded first moments give tightness; for each fixed power, bounded moments of one higher order give uniform integrability and its prescribed limit along every weak subsequence.

The spanning tree integral gives \(|I_\pi(g)|\le C_g^k\): integrate the tree edge factors with their \(L^1\) norms and bound the remaining factors by sup norms (the tree change of variables has determinant modulus one). Multiplying by the bounded \(\tau\)'s and fixed \(\lambda\), the absolute sum of the limiting \(k\)-th moments is at most \(C^k(k+1)^{k+1}\), since this bounds the number of partitions of \(k+1\) labels. Thus the even moments satisfy Carleman's sufficient determinacy condition \(\sum_{j\ge1} m_{2j}^{-1/(2j)}=\infty\), by comparison to the harmonic series (a vanishing even moment is already determinate). Existence follows from subsequential tightness, and uniqueness from this condition, so the complete averaged conditional spectral measure converges. This does not claim almost-sure conditional law convergence or uniform moments of raw eigenphase counts.

## 5. Hard case: exact strict excess over the free compound Poisson fourth moment

For hard aperture all \(\tau_\ell=1\). At \(k=1,2,3\) the endpoint-joined partitions give the first three moments of the free compound Poisson law with cumulants \(\kappa_j=\lambda(2\pi)^{-1}\int g^j\):
\[
 m_1=\kappa_1,\quad m_2=\kappa_2+\kappa_1^2,\quad
 m_3=\kappa_3+3\kappa_2\kappa_1+\kappa_1^3.
\]
These evaluations use only Fourier convolution around a simple path cycle, with loops contributing \(\widehat g(0)/(2\pi)\). At \(k=4\), identify the final time vertex with the first; the partitions are precisely all partitions of the four cyclic vertices \(0,1,2,3\). Four distinct vertices form a 4-cycle, yielding \(\kappa_4\); one vertex yields \(\kappa_1^4\). Three vertices (one pair equal) give four adjacent-pair partitions with loop and 3-cycle, yielding \(4\kappa_1\kappa_3\), and two opposite-pair partitions with two 2-cycles, yielding \(2\kappa_2^2\). Two vertices give four singleton/triple and two adjacent-paired partitions, each with two loops and a 2-cycle, yielding \(6\kappa_1^2\kappa_2\). There is **one more** two-vertex partition, the alternating crossing \(\{0,2,4\},\{1,3\}\). Its path uses the interblock edge four times with alternating orientation, so its contribution is
\[
              \lambda^3(2\pi)^{-4}\int_{\mathbb R}|\widehat g(x)|^4dx>0 .
\]
Positivity is strict since \(\widehat g(0)=I_g>0\) and \(\widehat g\) is continuous. Therefore
\[
 m_4=\kappa_4+4\kappa_1\kappa_3+2\kappa_2^2+6\kappa_1^2\kappa_2+\kappa_1^4
            +\frac{\lambda^3}{(2\pi)^4}\int|\widehat g|^4 .                 \tag{8}
\]
The first five terms are exactly the free moment-cumulant noncrossing partition formula; (8) proves the opposite critical-width local weighted compression law is not that free Poisson law. The first two moments also reproduce the strict positive equal-width centered hard whole-output second moment of fcd58348. This is a structural resonance-scale deviation from an independent free subspace model, not an evaluation of microscopic spectral counts, individual eigenvector marks, or the native rank-one generator.
