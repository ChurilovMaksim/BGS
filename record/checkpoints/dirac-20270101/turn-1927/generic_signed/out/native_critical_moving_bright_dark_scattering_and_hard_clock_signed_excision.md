# Bright/dark necessity at the critical moving rank, and absolute-clock signed excision of critical native contacts

**Scope.** Literal zero-character unheated $U_N=e^{iN10^{-80}A_N}M_N$, original modular midpoint, along the native $41$-tower (the entry estimate also holds for all large odd $N$). The detector is defined inside an exact expansion of the unmodified trace. No removal of physical states is asserted to preserve individual path amplitudes. We prove two complementary results: an exponential bound on complete exact *typed contact records* for arbitrary moving detectors of critical joint rank, and a signed deletion of high site counts uniformly in the absolute sum over all Heisenberg clocks for stationary detectors. Earlier TRACE823–824 already extracted a short-return bright subspace and proved signed high-contact deletion **after** applying the fixed canonical smooth pulse. Our new scope is moving noncommuting projected records with arbitrary record masks, an absolute-clock estimate with arbitrary hard or irregular temporal weights and clock-dependent contact intervals, two independently marked colors, and explicit rank-critical structure. The high-visit part of the unmodified physical sequence is deleted, but the full native form factor remains unevaluated.

## 1. Original first-arrival blocks have an asymptotically tiny bright range

Let $W$ be a $D$-dimensional unitary with short-power estimate $\max_{x,y}|(W^j)_{xy}|\le C^j/\sqrt D$ in a fixed basis for $j\ge1$, $C\ge2$. At each time $s$ choose a coordinate-subset projection $P_s$ of rank at most $d$; $Q_s=I-P_s$. Put $B_{s,t}=P_t W Q_{t-1}W\cdots Q_{s+1} W P_s$, $A_{s,t}=P_t W^{t-s}P_s$. These are original first arrivals and unrestricted endpoint blocks, respectively. All $B_{s,t}$ are contractions, and the exact first-hit split gives
\[
 B_{s,t}=A_{s,t}-\sum_{s<u<t}A_{u,t}B_{s,u},\qquad
 \Vert B_{s,t}\Vert_{HS}\le\frac{d}{\sqrt D}\sum_{j=1}^{t-s}C^j
 \le 2\frac d{\sqrt D}C^{t-s}.                                  \tag{1}
\]
All HS norms here are ordinary. No rank or norm of $B$ has been divided by the dimension of its cell. At any date $t$, let $R_t\le P_t$ be the orthogonal projection onto the span of all left singular vectors of $B_{t-j,t}$ with singular values $>\delta$, $1\le j\le T$. Include only the allowed predecessor dates, or periodically extend the schedule when using cyclic clocks. With $E_t=P_t-R_t$ we have
\[
 \operatorname{rank}R_t\le 8\frac{d^2 C^{2T}}{D\delta^2},\qquad
 \|E_t B_{t-j,t}\|\le\delta\quad(1\le j\le T).                   \tag{2}
\]
The sum of squared HS bounds in (1) is at most $8d^2 C^{2T}/D$ by a geometric series; it is not multiplied by an unbounded number of clocks. A singular direction is retained in the span even if it is shared by several lags. This is purely a finite compression theorem on the actual original first arrivals.

Choose $T\to\infty$, $0<\delta<1$ so that $\delta8^T\to0$ and $dC^{2T}/(D\delta^2)\to0$. Such parameters exist whenever $d=o(D)$: for instance with $H=D/d\to\infty$, take $T=\lfloor\log H/[16\log(8C)]\rfloor$, $\delta=H^{-1/4}$. Then the bright rank is $o(d)$. For the physical pair $W=U_N\otimes\overline{U_N}$, $D=N^2,C=C_0^2$, $d\le N$ (in particular the full rank-$N$ coincidence space), choose any fixed $\zeta\in(0,1)$, $T=\lfloor\zeta\log N/[16\log(8C)]\rfloor$, $\delta=N^{-\zeta/4}$. Then $\operatorname{rank}R_t\le 8N^{5\zeta/8}\le N^\zeta$ for large $N$. The same argument for $d\le N^{1+a}$ with $0\le a<1$ has rank $\le N^{2a+\zeta}$, so fixed subfamilies or growing unions of affine-shift coincidence fibers can be retained as one cell.

## 2. Arbitrary moving schedules: dense dark visits are exponentially negligible even with arbitrary masks

At each original contact arrival, split the block into the two **actual** output types $R_t B_{s,t}$ and $E_t B_{s,t}$, tagged bright and dark. Summing the types exactly returns $B_{s,t}$ and leaves all its first-hit interiors unchanged. There can be arbitrarily many bright visits. For a full time record of gap lengths $\ell_i>0$ with total $m$ and dark count $k_D$, the product of successive typed block norms is at most the product of scalar weights: bright $1$ at any length, dark $\delta$ through $T$ and $1$ thereafter. This remains true with contractive marks interposed **after** each typed output. For $r=1/8$, tilt the record by $r^m r^{-T k_D}$. The one-gap tilted positive generating sum over both types obeys
\[
 q\le \frac{r}{1-r}+\delta r^{-T}\frac r{1-r}+
              r^{-T}\frac{r^{T+1}}{1-r}<\frac12                 \tag{3}
\]
for large $N$. Summing $q^k$ over all $k\ge1$ therefore costs at most one. For any fixed $\epsilon>0$, summing the products of typed norms over all records with $k_D\ge(1+\epsilon)m/T$ is $\le r^{\epsilon m}$, since the total exponent $m-Tk_D\le-\epsilon m$. This is independent of all bright counts and of all interior durations.

There are two exact trace uses. In the anchored partition of the companion moving cone theorem (81211437), the endpoint cells partition the basis of $W$, so normalization by $D$ and root rank summation gives the same bound on the full trace with arbitrarily chosen schedules per cell. For the unanchored calendar at one clock, interpret the arbitrary $m$-date schedule as periodic, expand $I=P_s+Q_s$ at **every** date, and use cyclic trace invariance. Any word with $k>0$ original hits can be rooted at precisely its $k$ hit dates. Expand each original hit by $P_s=R_s+E_s$; this does not change $k$. The rooted chronological cyclic product is a product of the original typed blocks around the circle, now all $k$ types specified (including at the root on its return). Divide the sum over rooted descriptions by $k$, including words of proper period, since root *dates* are distinguished. This is exact even for a nonstationary schedule. The zero-hit word is separate and never qualifies for the dark-heavy event. The total normalized absolute amplitude of all such grouped records is therefore at most
\[
                         (md/D) r^{\epsilon m}.                \tag{4}
\]
Indeed trace modulus is at most $d$ times product norm, there are $m$ possible starting dates, and $1/k\le1$. Arbitrary bounded complex masks on the complete unrooted timed and typed records are allowed after attaching their same value at each root. There is no assumed equivalence with W6 geometric encounter counting. Absolute values are taken *after* completing the amplitudes in individual first-arrival interiors, not before that signed summation.

## 3. What the bright spectrum contains, and what remains uncontrolled

For the stationary full native coincidence projection $P$ onto labels $(x,x)$, $W=U_N\otimes\bar U_N$ has the exact invariant normalized identity $\iota=N^{-1/2}\sum_x e_x\otimes\bar e_x$. Then $B_1\iota=\iota$, $B_j\iota=0$ for $j>1$, and the corresponding reducing identities hold for adjoints. Hence $R$ in (2) contains $\iota$ exactly when $\delta<1$, and may be split as $R=|\iota\rangle\langle\iota|\oplus R_{\rm scatt}$ with rank $R_{\rm scatt}\le N^\zeta-1$. The identity contribution to the marked normalized trace is $v^m/N^2$ if bright tag $v$ is used. It is an exact deterministic mode, not a random eigenvector. The remaining small subspace consists of selected singular directions of original first-arrivals; no invariant dynamics or uniform scattering norm on that entire subspace is assumed. The identity mode alone obstructs the uncolored uniform per-record bound at rank exactly $N$.

In the stationary zero affine *split* stabilizer basis of TRACE1178 (not the raw position basis), TRACE1195 gives $\|P'W^jP'\|\le C_jN^{-\kappa_j}$ for every fixed positive lag, where $P'$ is the centered diagonal algebra and the min lift length is $\gg\sqrt N$. Thus over any prescribed fixed finite lag range the centered first-arrival bound is also polynomially small by the same Volterra split. For such split detectors (if working only at that fixed lag range) the bright projection may be chosen to consist of the identity alone, at any fixed threshold tending more slowly than those bounds. Diagonal selection can allow a very slowly growing range; it cannot be identified with the logarithmic $T$ above without additional work. This is not a claim of operator mixing of raw position squared entries. The genuinely nontrivial dense bright subtotal at longer logarithmic lags will instead be signed-excised by §4, irrespective of its unknown internal dynamics.

## 4. General hard-clock rank excision through the analytic trace phase

Let $Z$ be ANY finite contraction of dimension $D$ (not necessarily normal), and let $R$ be an orthogonal projector of rank $b$. Write $Z_0=(I-R)Z(I-R)$ restricted to the complement. Native TRACE824 used the following phase bound against a specially smooth pulse. Here we retain its entire Fourier $\ell^2$ content. For $|z|<1$, $H(z)=R(I-zZ)^{-1}R|_{\operatorname{ran}R}$ has real part at least $I/2$: congruence by $I-zZ$ reduces $2\Re (I-zZ)^{-1}-I$ to $I-|z|^2Z^*Z\succeq0$. The normalized holomorphic log $g=\operatorname{Tr}\log H$, $g(0)=0$, has $|\Im g|\le \pi b/2$ by the principal complex log of its right-half-plane eigenvalues. The complementary determinant identity gives $m[z^m]g=\operatorname{Tr}Z^m-\operatorname{Tr}Z_0^m$. At radius $r<1$, the imaginary part has nonzero positive Fourier coefficients $r^m[z^m]g/(2i)$ and conjugate negatives. Parseval and monotone passage $r\uparrow1$ yield the exact dimension-free inequality
\[
 \sum_{m\ge1}\left|\frac{\operatorname{Tr}Z^m-\operatorname{Tr}Z_0^m}{m}\right|^2
                       \le \frac{\pi^2 b^2}2.                   \tag{5}
\]
In particular for $m\le BN$ and any $N$ (not necessarily $\sqrt D$), the **sum of absolute clock errors** after normalization by $D$ is at most $C_B bN^{3/2}/D$, by Cauchy–Schwarz. This is uniform in contractions and is an unsmoothed statement; any deterministic complex weights of modulus at most one can be included. No bound on a possibly diverging original trace energy is needed.

For the stationary detector of §1, fix $P,R,E,Q$ and use the exact finite polynomial
\[
 p_m(u,v)=\operatorname{Tr}[(Q+uE+vR)W]^m,
 \quad q_m(u)=\operatorname{Tr}[(Q+uE)W_0]^m,\qquad |u|,|v|\le1,
\]
where $W_0$ is the complement compression. The projections are mutually orthogonal, so the first operator is contractive; compression commutes with the tags. Apply (5) at every $(u,v)$ without taking any maximum coefficient or absolute path sum. Thus $D^{-1}\sum_{m\le BN}|p_m(u,v)-q_m(u)|\le C_B bN^{3/2}/D$ uniformly in the bidisk. For arbitrary intervals $I_m,J_m\subset\{0,\ldots,m\}$ (may vary with the date, their endpoints even adapted to $W$), use two Dirichlet kernels to extract the sum over $k_D\in I_m,k_B\in J_m$ of coefficients of $p_m-q_m$. On the circle the unnormalized finite interval kernel has modulus bounded by $\min(BN+1,C_1/\|\theta\|_{\mathbb T})$ independently of its endpoints, and its envelope has integral $O_B(\log(2N))$. Triangle inequality under both integrals and the uniform clock $\ell^1$ bound give
\[
 \frac1D\sum_{m\le BN}\left|\sum_{k_D\in I_m,k_B\in J_m}[u^{k_D}v^{k_B}](p_m-q_m)\right|
           \le C_B\frac{bN^{3/2}}D\log^2(2N).                  \tag{6}
\]
Empty intervals cost zero. If $0\notin J_m$, $q_m$ contributes exactly zero. In particular for the physical pair $D=N^2,b\le N^\zeta$, any fixed $0<\zeta<1/2$, the complete signed mass of records with nonzero bright visits, resolved by arbitrary clock-dependent rectangular count windows, goes to zero in the **absolute** sum over all clocks. A union of at most polylogarithmically many rectangles is also harmless. For the total uncolored visits, set $u=v$ and use one interval kernel, with error $O_B(b\log(2N)/\sqrt N)$. This uses the original coefficients, not coefficients from a newly chosen basis for the position paths: the polynomial at $u=v$ is the original contact count polynomial. The two-color grouping does depend on the chosen actual $R$, as explicitly stated. No general assertion is made for arbitrary exponentially numerous non-factorized signed contact masks in the bright sector.

Finally $W_0$ is a contraction. Its complete first-return matrix on $E=P-R$ equals $E B_j E$ for the **original** return $B_j$ on $P$: on the complement, each internal miss is in the unchanged $Q$ space. Thus all its contacts are dark and satisfy the short op bound (2). The tilted proof (3) and unanchored expansion (4) apply directly (one type only) to $q_m$. For $m\in[aN,BN]$ with fixed $a>0$, after combining (6) at $u=v$ with that exponential bound, the original exact physical synchronous site-count polynomial $p_m(\zeta_0,\zeta_0)=\operatorname{Tr}(((I-P)+\zeta_0P)W)^m$ satisfies
\[
 \sum_{aN\le m\le BN}\frac1{N^2}
  \left|\sum_{j\ge K_m}[\zeta_0^j]p_m(\zeta_0,\zeta_0)\right|
 \le O_B(N^{-1/2+\zeta}\log(2N))+O_{a,B}(N e^{-c_\epsilon N}), 
 \quad K_m\ge (1+\epsilon)m/T.                                 \tag{7}
\]
The bound holds for every choice of such thresholds and all bounded clock weights without smoothness. Since $\zeta$ may be selected arbitrarily small, this improves the kind of high-site shell excision proved after one averaged pulse: cancellation across clock errors need not be invoked at all. The $m/z$ factor and the dimensions in (5) are crucial for that upgrade. The low-contact full trace and joint long-flight scattering remain open. No implication to $V_N\to8/3$, to a single selected geometric W6 contribution, or to the full weak Sine limit is taken here.
