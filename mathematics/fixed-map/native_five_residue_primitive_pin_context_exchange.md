# Superpolynomial purely geometric interference on five fixed microscopic residues, with almost every raw position known

This is a theorem for the actual unmodified $U_N=e^{iN\tau A_N}M_N$, odd $N$, literal $\tau=10^{-80}$, uniformly on $a_0N\le m\le b_0N$. In rooted cyclic physical position words set $f(x)=\prod U_{x_j,x_{j+1}}$, $d=y-x$, $r=Ld=(6I-S-S^{-1})d$. There are two purely geometric once-counted classes of actual nonrotation pairs with
\[
 d_j\in\{0,\pm4\},\qquad r_j\in\{0,\pm4,\pm24\},\qquad
 r\ne0,\quad\operatorname{per}(r)=m,\quad r\text{ clean, liftable},\quad\sum r_j=0. \tag{1}
\]
Both paths in every pair have **identical site-occupation histograms**. No phase, modulus, operator entry, or Fourier test of a whole word is used to specify either class. Both classes use the same observation: the entire exact $d$ and every ordered raw coordinate of both words except on **one consecutive block of $L$ common dates**. In particular every nonzero displacement and both labels at its site are revealed exactly. The classes are distinguished only by whether the last inlet in that common block equals the observed inlet of a specified partner. Denote their signed pushforwards of $f(x)\overline{f(y)}$ by $M_=,M_{\ne}$ (delete exact rotations in each). For constants $c,C>0$ the two real signed totals and the full-record counting TV satisfy
\[
  M_=(\mathrm{all})\ge e^{cH},\qquad
  \|M_=+M_{\ne}\|_{\ell^1}\le e^{-cH},\qquad L\le C H.             \tag{2}
\]
Here one can take $H=(\log N)^2$, or $H=c_0N/(\log N)^2$ for a sufficiently small fixed $c_0>0$. More generally the same proof works when $H/\log N\to\infty$ and $H\le c_0N/(\log N)^2$. Thus the two genuinely opposite subtotals can be superpolynomial with merely $O(\log^2N)$ raw dates unrevealed, or $\exp(cN/\log^2N)$ with only $O(N/\log^2N)=o(N)$ unrevealed. The same opposite growth and small absolute compensation hold in a canonical nonnegative window (use $H=(\log N)^2$ or a uniform interior subband). All five literal residues stay fixed as $N$ grows, deep inside the native central force region: there is **no** large-residue Ward/Taylor cutoff in this argument.

## 1. Four microscopic lattice steps are nearly a diagonal phase change in the *true* single-step kernel

Put $D_{xx}=e_N(x)$, $(Tz)_x=z_{x+1}$. In the native midpoint convention the bare kernel is a scalar times $N^{-1/2}e_N[-8^{-1}(3x^2-2xy+3y^2)]$. For a shift by four this gives exactly
\[
 M_{u,a+4}=e_N(u-3a-6)M_{ua},\qquad
 T^4M=e_N(-6)D^{-3}MD.                                             \tag{3}
\]
Write $E=e^{iN\tau A_N}$. For a fixed Weyl shift $W_h$, Duhamel gives $\|[E,W_h]\|\le N\tau\|[A_N,W_h]\|$. Each actual generator mode $W_{k,l}$ of coefficient $c_{kl}$ contributes at most $2\pi|k h_2-l h_1|/N$ before its coefficient, since its Weyl commutation phase is an ordinary full exponential. The physical Wiener sum is $\le79/50$, $|k|+|l|\le9$. It follows, uniformly in $a$, in **unweighted Euclidean norms**,
\[
 \big\|U_{\cdot,a+4}-e_N(-3a-6)D U_{\cdot,a}\big\|_2<100\tau,\qquad
 \big\|(U_{a+4,v}-e_N(v-3a-6)U_{a,v})_v\big\|_2<700\tau.          \tag{4}
\]
For the second bound commute $T^4$ across $E$ in (3) and commute $D^{-3}$ back across it; the norm error is at most $2\pi\cdot7\cdot9(79/50)\tau$. The signs in (3) refer to $f(x)$ in the displayed orientation. The argument does not linearize the large parameter $N\tau$.

Let $P_{uv}=|U_{uv}|^2$, $q_a(u,v)=P_{ua}P_{av}$, $\sum q_a=1$, and $b=a+4$ ordinary (the opposite orientation will be included by conjugation). Put $K^{ab}_{uv}=U_{u,a}\bar U_{u,b}U_{a,v}\bar U_{b,v}$. Cauchy in each unit row/column and tensor-product telescoping in (4) imply
\[
 \sum_{u,v}|K^{ab}_{uv}-e_N(6a+12-u-v)q_a(u,v)|<800\tau,\quad
      \|q_a-q_b\|_1<1600\tau,\quad \sum|K^{ab}|\le1.              \tag{5}
\]
These are truly uniform in the exact source label $a$. The four-image amplitude bound in *native_clean_primitive_one_site_occupation_transfer*, §1, gives $\max P\le5/N$. Alternatively the coarser native TRACE473 bound suffices everywhere in this proof on changing the harmless constants. Thus
\[
 (1-25\cdot1600\tau)/N^2\le\langle q_a,q_b\rangle\le25/N^2.       \tag{6}
\]
The lower bound uses $\|q_a\|_2^2\ge N^{-2}$ and $\|q_a\|_\infty\le25/N^2$.

Use the geometrically known eight bins $\sigma(u,v)=\lfloor8((u+v)\bmod N)/N\rfloor$. For a fixed pair of centers $\{a,a+4\}$, allow the two distinct centers to be swapped in either orientation only when the two endpoint contexts lie in the same bin. With two independent flat stochastic links $J_{xy}=1/N$ the integrated swap factor is
\[
 W_{\{a,b\}}=\frac2{N^2}\sum_{\sigma}\Big|\sum_{u,v:\sigma(u,v)=\sigma}
                                              K^{ab}_{uv}\Big|^2,\qquad
                  c_*/N^2\le W_{\{a,b\}}\le 2/N^2 .               \tag{7}
\]
Indeed the phase in (5), apart from a constant, is the negative of $2\pi(u+v)/N$. Project its sum on each arc's bisector. The sum of the eight resulting moduli is at least $\cos(\pi/8)-800\tau$, whence Cauchy proves (7) with $c_*=1/8$ for instance. The integrated **absolute** sum on that pair is at most $2/N^2$, including both orientations. No assertion says the true phases or the real parts are well controlled on every individual pair.

## 2. Once-counted matching entropy using only the two microscopic displacements

Write $n=\lfloor\sqrt{NH}\rfloor$, $G=\lceil 10\log_2N\rceil$. Use $n+2$ predetermined isolated dates $3+\ell(G+2)$, $0\le\ell<n+2$. Choose $c_0$ small depending on $a_0$ so these dates lie inside an arc of span $<m/3$, $2(n+2)<m/2$; the seam gap is $>m/2$. Let $i,j$ be the first two (the badge). At these two centers demand mutually exchanged labels $\{a,a+4\}$ in either orientation, $0\le a\le N-5$, and the same **outgoing** neighbor $v$ on both dates. In the equal-inlet class also demand the same preceding neighbor $u$ on both dates; in the other class require the preceding neighbors different. The badge factor on equal inlets is individually $q_a(u,v)q_{a+4}(u,v)$, since the four directed edges are literally the same in the two paths. With two flat links its integrated weight $L_N$ is between $cN^{-3}$ and $CN^{-3}$ by (6), summing both ordered orientations and $N-4$ distinct lower labels.

On the other $n$ dates take any partial matching. At unmatched dates nothing is changed (arbitrary center). At each matched pair swap its centers, which must be the two elements of an allowed unordered label edge
\[
 \mathfrak E=\{\{8h,8h+4\}:0\le h<\lfloor N/8\rfloor\}.
\]
Test only equality of the two geometric inlet-plus-outlet bins from (7). No label edge may be assigned twice to *active remote* pairs. The badge is distinguished and does not consume a remote edge. Every other date is common. For fixed $(x,y)$ the inactive centers are exactly those with $d=0$; each active remote date displays its unordered label edge, shared with exactly one other active date. The partial matching, edge assignments and orientations are therefore all recovered, even if an inactive center or the badge uses a label from an active edge. Thus these are once-counted physical coordinates, not sums over possibly duplicated matchings.

Both words have the same ordinary occupancy histogram, $d$ has zero ordinary sum, isolated support in the short arc and exactly values in (1). Here \emph{ordinary} uses the nonwrapping assigned label edges, including at the badge. Zero centered sum of $r$ follows by linearity, and the deck vanishes by $\sum_j3^{m-j}(L_m d)_j=0\bmod \gcd(4,3^m-1)$, using $3^m=1$ and $6-3-3^{-1}=0$ as in TRACE2064/484. Every residue in (1) is eventually clean. Nonzero $d$ has no nontrivial period because its zero run exceeds half the clock. If $(S^p-I)L_md=0$, the recurrence for $(S^p-I)d$ propagates two zeros, while its support has size at most $2(n+2)<m/2$. Therefore $p$ must be a full period, and $r\ne0$ also follows from the same recurrence applied to $d$. No primality of $N$ is needed.

## 3. The true flat-link expansion is relative for each assigned matching

For all unselected common dates, exact summation gives stochastic bridges $P^g$ between the participating centers' endpoints, including those of unmatched dates if they are kept as identity factors. FM021 and $\max P\le5/N$ give $P^g=J(1+E)$ entrywise with $|E|\le\epsilon_G=5(1/2)^{G-2}$ for $g\ge G$. For a fixed matching of size $s$ and distinct assignments of its $s$ label edges, the all-flat sum factors as
\[
                        Z_0=L_N\prod_{e} W_e>0,                    \tag{8}
\]
with each unmatched singleton integrating to exactly one. This statement remains true for crossed/braided date matchings: flat links decouple their endpoint variables. The ratio of the integrated *absolute* factor to its positive flat integral is one for the equal badge and every singleton, and at most $2/c_*$ for an assigned pair by (7).

Expand the product of the $n+2$ link factors $1+E$. A term with $l$ perturbed links touches at most $2l$ factors, so after bounding these links by $\epsilon_G^l$, untouched factors integrate *exactly*, and the integrated absolute factors at their touched neighbors lose at most $(2/c_*)^{2l}$. Consequently the true assigned sum differs from (8) by at most
\[
 Z_0\{(1+(2/c_*)^2\epsilon_G)^{n+2}-1\}=o(Z_0)                  \tag{9}
\]
uniformly over all sizes and assignments. This comparison does not assume pointwise sign of any remote exchange. All assignments include both orientations; the resulting total is real.

For a fixed $s$ the number of partial matchings is $(n)_{2s}/(2^s s!)$, and the number of injections into $\mathfrak E$ is $(\lfloor N/8\rfloor)_s$. The total of (8) is at most $L_N\exp(Cn^2/N)$ by the exponential series, also true with $2/N^2$ in place of each $W_e$. For a lower bound take $s=\lfloor c' n^2/N\rfloor$ with small fixed $c'>0$: then $2s\le n/2$, $s\le\lfloor N/8\rfloor/2$ eventually. Use $(n)_{2s}\ge(n/2)^{2s}$, $(\lfloor N/8\rfloor)_s\ge(N/20)^s$, $s!\le s^s$ and (7). This single size already contributes at least $L_N(c_*n^2/(160Ns))^s\ge L_N2^s$ after fixing $c'$. Hence (9) gives equal-inlet mass $\ge cN^{-3}\exp(c'H)$ (with adjusted constants) and eventually $\ge\exp(cH)$, because $H/\log N\to\infty$.

## 4. Conditional compensation with both microscopic centers already exposed

Take $L=\lceil A H\rceil$ with fixed $A$ sufficiently large. Hide precisely the consecutive $L$ dates immediately preceding $i$, including its inlet $u$; they all lie in the long common seam, and $d=0$ on them. All other raw letters, both centers at $i,j$, both outgoing neighbors and the inlet $u'$ at $j$, the complete $d$ and therefore $r$ are observed. Given those outside values the union of our two classes puts *no restriction* on the hidden common word; the badge's outgoing-neighbor and remote tests depend exclusively on the exposed data. If $w$ is the last exposed site before this block and $b\ne a$ are the observed centers at $i$, summing the hidden common word gives its only variable factor
\[
 \sum_u (P^L)_{wu}U_{u,a}\bar U_{u,b}
   =\sum_u ((P^L)_{wu}-1/N)U_{u,a}\bar U_{u,b},\qquad
 |\cdot|\le\epsilon_L/N,\quad\epsilon_L=5(1/2)^{L-2}.             \tag{10}
\]
This is exact column orthogonality at the actual microscopic $b=a\pm4$ and \emph{fixed} $a,b$, not a high-frequency remainder. The $L-1$ other hidden letters have already been summed as positive Markov links. It is not necessary to spread or forget a nonzero-force site label.

To bound counting TV, apply (10) separately on each outside record, then sum the absolute values of its remaining factors. In that nonnegative majorant the common bridges not ending at the cut have entries $\le(1+\epsilon_G)/N$ on summing their raw interiors. The exposed initial part of the seam ends at $w$ and sums to one over $w$ (positive row-stochastic chain). The $1/N$ in (10) replaces just the missing flat link ending at the first inlet. Thus there are still two flat factors per remote pair and one per singleton, the now-unlinked badge costing at most a fixed polynomial $N^5$ by counting its at most two centers and three endpoints with each remaining amplitude at most one. For each fixed assignment (all orientations included) the remote integrated absolute is at most $(2/N^2)^s$. Summing their combinatorial counts as in §3 gives
\[
 \|M_=+M_{\ne}\|_{\ell^1}
 \le N^5\epsilon_L(1+\epsilon_G)^{n+2}\exp(Cn^2/N)
 \le e^{-cH} .                                                      \tag{11}
\]
First (11) includes possible rotations; both word-exchange orientations are always permitted, so the real signed totals are conjugation invariant. All rotations in these two classes are positive, counted once, and miss the native extensive TRACE473 detector by (1). Their complete mass is $O(me^{-c' m})$, so deleting them costs this amount even in record TV. This proves (2). In the equal class not every individual remote word has positive real part; (9), rather than pointwise positivity, is what controls the true totals. The result gives no sign for each individual unequal-inlet pair.

**Additional deterministic microscopic lower bound without remote amplification.** Use just the two badge dates, varied within the first third of the cycle with both intervening stochastic bridges at least $C_D\log N+2$, and hide $L=\lceil C_D\log N\rceil$ dates before the earlier badge (the seam from the later one is always long). Full $d$ fixes their unordered dates and the earlier cut, so the families are disjoint. The equal-inlet sum is $(1+o(1))L_N$ per date pair, by the positive relative bridge estimate. Thus it is $\asymp N^{-1}$ over $\asymp m^2$ choices, with every contributing weight individually nonnegative. By (10) the residual on these records is $O_D(N^{-D})$ with $C_D$ increased. The opposite unequal-inlet subtotal already occurs on precisely these two microscopic nonzero displacements at known centers and does not require the remote geometric tests.

**Inputs and scope.** Fixed native generator and Weyl/midpoint bare kernel, FM021 position mixing, TRACE473 physical flatness and positive rotation detector, TRACE2064/484 primitive-clean deck, and the linked fixed one-step comb bound (or substitute TRACE473's coarse bound throughout). The matched-exchange decomposition uses the independent earlier local-swap insight, but the prior scheme on predetermined matched dates selected actual phases, used differences up to a constant fraction of $N$, and did not give (7) or (10). Here no Fourier/Taylor Ward detector can apply at these bounded forces in the $N\tau\to\infty$ limit. The union is not all pairs on five-residue profiles; the omitted records and complete known force-fibre compensation must not be identified with the new conditional classes. This controls genuine signed interference inside central primitive physical histories, not the full pin or spectral Sine2.
