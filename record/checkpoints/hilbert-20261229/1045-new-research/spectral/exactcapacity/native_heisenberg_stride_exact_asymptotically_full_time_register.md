# Asymptotically full **exact** time-register capacity of the unchanged native Heisenberg-stride propagator

**Theorem.** Take the actual zero-twist $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, $N=41^n$, $L=\lfloor a\log N\rfloor$ with the maintained native short-time constant, $q=\lfloor\sqrt{\log\log L}\rfloor$ (all statements below for sufficiently large $N$). Set
$$
 H=\lfloor L^{1/3-6/q}\rfloor,\qquad P=H+1.
$$
In every interval of $B\ge L$ consecutive strides, however late, all but an $o(1)$ fraction of the $d$ have a physical isometry $J:\mathbb C^r\to\mathbb C^N$ for which
$$
      J^*(U_N^d)^hJ=0\quad (1\le |h|\le H),\qquad
      r(H+1)=(1-o(1))N.                                                   \tag{1}
$$
Consequently $(x_t)\mapsto\sum_{t=0}^H (U_N^d)^tJx_t$ is an **exact** isometry on its full tensor clock/register, including arbitrary logical superpositions and after a passive ancillary extension. In particular (1) holds at almost every stride in a prescribed compact positive Heisenberg band. All exceptional fractions and losses are uniform in the starting point of the interval. The ratio tends to the dimension upper bound; we do not claim exact rank $\lfloor N/(H+1)\rfloor$ or localization on preassigned generator rows. The earlier global exact half-capacity construction attained the longer $H=L^{1/2-o(1)}$; at the height in (1) exact capacity improves from approximately one half to $1-o(1)$, not at every one of those longer heights. This is a genuine theorem on powers of the **original single map**, with no added kicks, marks or noise. Folded distribution is not unfolded microscopic statistics or the signed $-4/3$ assertion.

## 1. Relative hard-bin lower counts with only a *single* common offset

Write $\mu_d$ for the normalized counting measure on the actual eigenangles of $V=U_N^d$ in turns. The previously proved scalar stride estimate gives, for every $M\le L$,
$$
 \mathbb E_d\sum_{1\le k\le M}|\widehat\mu_d(k)|^2\le C M/L_*,
     \qquad L_* =L^{1-1/q-o(1/q)}.                                     \tag{2}
$$
Indeed normalized trace is the mean of diagonal generator matrix elements, hence its squared modulus is at most the mean of their squared moduli; use (4) of the native scalar-stride histogram note, or (1) of the folded-discrepancy/capacity note. Here $\mathbb E_d$ is just the uniform mean in the given consecutive interval.

Let $Q=\lfloor L^{2/3}/P\rfloor$, $T=PQ$, $w=L^{-3/4}$. Divide the circle into $T\asymp L^{2/3}$ equal consecutive half-open bins beginning at an offset $\alpha$. Write $I_j(\alpha)=[\alpha+j/T,\alpha+(j+1)/T)$ modulo one, $n_j=N\mu_d(I_j)$, for $0\le j<T$. Pick a fixed positive mean-one trigonometric kernel $K=F_{\lfloor L/6\rfloor}^{5}/\int F_{\lfloor L/6\rfloor}^{5}$, where $F_n(x)=n^{-1}|\sum_{j=0}^{n-1}e^{2\pi ijx}|^2$. Its degree is at most $L$, its Fourier coefficients have absolute value at most one, and $K(x)\le C L(1+L\operatorname{dist}(x,\mathbb Z))^{-10}$. The last bound follows from the geometric sum envelope and $F_n\ge cn$ on an interval of length $c/n$ at zero, so its tail beyond $w$ is $u\le C(Lw)^{-9}$. Erode each bin by $w$ at both ends and put
$$
 g_j= T\int (\mathbf1_{I_j^-}*K)\,d\mu_d,
       \qquad c_T=1-2Tw.
$$
Outside $I_j$, the convolution is at most $u$, inside it is at most one. Thus $T n_j/N\ge g_j-Tu$ without needing any global control on atoms. A uniform random common offset on the circle, used only to prove existence, gives $\mathbb E_\alpha g_j=c_T$. For each $d$, ordinary Fourier orthogonality integrates all cross terms in the **one parameter** $\alpha$ exactly. A frequency $k\ne0$ has coefficient at most $C\min(1,T/|k|)|\widehat\mu_d(k)|$, zero if $|k|>L$. Using (2), and summing dyadic shells $2^i T<k\le2^{i+1}T$ with weight $O(2^{-2i})$, proves
$$
   \mathbb E_{d,\alpha}\frac1T\sum_{j<T}|g_j-c_T|^2\le C T/L_* .    \tag{3}
$$
This is not an unjustified Fourier cutoff for the discontinuous bin: the smooth statistic is used **only for a one-sided count bound** and has the explicit uniform tail penalty.

For $0\le a<Q$, the $P$ bins $j=a+bQ$, $0\le b<P$, are exactly the rotations of the first by $b/P$. Put
$$
 m_a=\min\{\lfloor N/T\rfloor,n_a,n_{a+Q},\ldots,n_{a+(P-1)Q}\},
       \qquad M=P\sum_{a<Q}m_a .
$$
The cap is necessary for the rank estimate in §3. Since $Tm_a/N\ge1-T/N-2Tw-Tu-\max_b|g_{a+bQ}-c_T|$, Cauchy over $a$ and (3) give
$$
 \mathbb E_{d,\alpha}(1-M/N)\le T/N+2Tw+Tu+C\sqrt{PT/L_*}=o(1).      \tag{4}
$$
Indeed $PT/L_*=L^{-5/q+o(1/q)}$, $Tw=O(L^{-1/12})$, $Tu=O(L^{2/3-9/4})$. Taking the square root of the uniform right-hand bound as a Markov threshold shows that on all but $o(1)$ of the strides one can select an offset with $M/N=1-o(1)$. Choose it avoiding every true eigenangle at a bin endpoint: the forbidden set is finite for fixed $d$, and one may use twice the mean conditional deficit bound if necessary to retain a positive measure of acceptable offsets. No common offset over *different* strides is asserted.

## 2. A finite alternating-spectrum rank-one fact, including its sign

If distinct angles $s_1<t_1<s_2<t_2<\cdots<s_m<t_m<s_1+2\pi$ (in this paragraph in radians), and $D$ is any unitary with simple spectrum $\beta_j=e^{it_j}$, there exists a unitary $\widetilde D$ with spectrum $\alpha_j=e^{is_j}$ such that $\operatorname{rank}(D-\widetilde D)\le1$. Here is a proof to fix both orientation and normalization. Write $u=\prod_j\alpha_j/\beta_j=e^{i\Delta}$, $-2\pi<\Delta=\sum_j(s_j-t_j)<0$, and $R(z)=\prod(z-\alpha_j)/\prod(z-\beta_j)$. Its simple-pole residues $c_j$ give $p_j=-c_j/[\beta_j(u-1)]>0$: writing each root difference as a centered sine times $2i$ times its midpoint exponential leaves
$$
 p_j=-\frac{\prod_l\sin((t_j-s_l)/2)}{\sin(\Delta/2)\prod_{l\ne j}\sin((t_j-t_l)/2)} .
$$
The sine ratio excluding $\sin(\Delta/2)$ is positive by strict alternation, while that last sine is negative. At zero $R(0)=u$; its partial fraction expansion therefore gives $\sum_j p_j=1$. In a $D$ eigenbasis let $v_j=\sqrt{p_j}$. The determinant lemma gives the characteristic quotient for $\widetilde D=(I+(u-1)vv^*)D$ as $1-(u-1)\sum_j p_j\beta_j/(z-\beta_j)=R(z)$. This proves the fact including $m=1$. Repeated phases in the **full** native spectrum do not invalidate it: each layer below uses at most one eigenvector per open bin.

## 3. Isolating the comparator defect rather than changing the physical spectrum

For each selected bin $a+bQ$ choose $m_a$ independent actual eigenvectors (at ties use an orthonormal eigenbasis). Assign one to each of layers $1\le\ell\le m_a$. The layers are reducing, mutually orthogonal for the actual $V$. In layer $\ell$ each occupied bin contains exactly one selected phase. Its *left endpoint* and its true interior phase strictly alternate around the circle in the occupied-bin cyclic order, irrespective of how many intervening bins are absent. By §2 there is a layer comparator $\widetilde V_\ell$ differing in rank by at most one from that genuine restriction $V_\ell$. Its angle set, the occupied left endpoints, is an exact union of full $P$-cycles under rotation by $1/P$, since layer membership depends only on $a$, not on $b$.

Consequently $\widetilde V_\ell$ has an exact wandering isometry $J_\ell$ of rank $m_\ell'/P$, where $m_\ell'$ is that layer's dimension. In its orthonormal comparator eigenbasis take on each full cycle the vector with all $P$ entries $1/\sqrt P$; its first $P$ translates are an orthonormal basis for the cycle. This step uses eigenvectors of the **constructed** comparator, not an assumption that it commutes with the genuine propagator. Impose on the logical domain the $H$ equations
$$
            (V_\ell-\widetilde V_\ell)\widetilde V_\ell^t J_\ell x=0,
                       \qquad 0\le t<H .
$$
Each has rank at most one. Their common kernel has dimension at least $m_\ell'/P-H$ (or zero if this is negative). On this kernel induction gives $V_\ell^tJ_\ell x=\widetilde V_\ell^tJ_\ell x$ for *all* $0\le t\le H$. Thus the restricted code is exactly wandering for the **unchanged** $V_\ell$. Taking its orthogonal sum over nonempty layers, of which there are at most $\lfloor N/T\rfloor$ by the explicit cap, gives
$$
                Pr\ \ge\ M - P H\lfloor N/T\rfloor.                    \tag{5}
$$
The deterministic loss fraction $PH/T=O(L^{-12/q})$ tends to zero; (4) and the upper bound $Pr\le N$ prove (1). The argument is finite-dimensional after (2). It needs neither gap simplicity at finite $N$ nor a non-resonance hypothesis nor a modification to any output unitary. Equal generator-basis packet and prescribed starting-subspace constraints are not part of this capacity statement.
