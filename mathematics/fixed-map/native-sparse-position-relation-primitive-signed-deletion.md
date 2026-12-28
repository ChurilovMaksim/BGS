# Complete primitive signed deletion on sparse microscopic position-relation calendars

Candidate at exact base `438ecf4bc3327c28d70726da1d167acd656d549a`, native zero characteristic. This is a true subtotal of the unmarked positive/conjugate word expansion, with no replacements, random marks on the output or finite-clock averaging. It removes exponentially many signed histories collectively, not the entire primitive force profile array. Input: TRACE2053 Eq.(1) at degree one on the traceless *diagonal* in the actual position modulation; TRACE557 Eq.(4) uniform actual position kernel $b_N=\max_{x,y}|U_{xy}|^2\le C/N$ for some fixed finite $C$. TRACE2057,2064,2066 give the original scalar paths, forces and retained residue. All constants here may depend on the fixed map and on this gap.

## General position masks and exact signed observable

At each cyclic date $t=0,\ldots,m-1$, prescribe an arbitrary set $K_t\subset\{(x,y)\in(\mathbb Z/N)^2:x\ne y\}$. Permit every diagonal $(x,x)$ and the edges of $K_t$. Define the *nonidentity* score on complete cyclic two-color paths as
\[
 S(K;f)=\sum_{\substack{x,y\in(\mathbb Z/N)^m;\,x\ne y\\\forall t,\;x_t=y_t\text{ or }(x_t,y_t)\in K_t}} \prod_t U_{x_{t+1},x_t}\overline{U_{y_{t+1},y_t}}\ f(Ld),
 \qquad d_t=y_t-x_t,\quad L=6I-S-S^{-1}.
\]
The writing convention is forward propagation, and the cyclic transpose convention of the original path product is obtained by reversing all dates. The inequality $x\ne y$ excludes only the globally identical word, not partial diagonal visits. For $f$ on the finite force group $G=(\mathbb Z/N)^m$ write $f(r)=\sum_v f_v e_N(v\cdot r)$ with normalized coefficients, $\|f\|_{A}=\sum_v|f_v|$.

There exist fixed $c>0$, $\rho<1$ and $N_0$ such that with
\[
 H=\#\{t:\ |K_t|\le cN,\ |K_{t+1}|\le cN\},
\]
for every $m$, every such family (with *no* constraint on the other dates), and every $f$,
\[
 |S(K;f)|\le \|f\|_A\,[N^2\rho^{H}+N\theta^m]. \tag{1}
\]
In fact the full vector of exact force-profile nonidentity subtotals has unnormalized counting $\ell^2$ norm at most $N^2\rho^H+N\theta^m$. Thus $H\gg\log N$ yields superpolynomial suppression on the nominal Heisenberg band if $\|f\|_A$ costs a fixed polynomial, and $H\ge\alpha m$ yields exponential suppression when $m\asymp N$. The allowed relations need not be Cartesian products, affine graphs, time periodic, mutually consistent, or aligned with any arithmetic orbit. They may change completely at successive times. Even at small-cardinality dates *all* diagonal sites are always retained. The bound is uniform over prescribed deterministic masks, not a simultaneous signed union over all possible adaptive masks.

**Proof.** In Hilbert--Schmidt matrices let $D$ project onto the position diagonal, $E_t$ onto coordinate units $e_x e_y^*$ indexed by $K_t$ and $P_t=D+E_t$. All $P_t$ fix identity and are orthogonal projections; $E_t$ lies in its orthogonal complement. Expand the ordinary trace of the cyclic product of $P_{t+1}\operatorname{Ad}(U)P_t$, inserting $P_0$ at the cyclic seam (or quotient unused zero dimensions). Every allowed two-color path appears exactly once with its two unitary amplitudes. To insert $f=e_N(v\cdot r)$ note $v\cdot Ld=(L^Tv)\cdot d$: a local conjugation by $Z^{-(L^Tv)_t}$ gives exactly the factor $e_N((L^Tv)_t(y_t-x_t))$ on the time-$t$ matrix unit. The added unitary is diagonal on matrix units, fixes identity and commutes with every $P_t,E_t,D$; hence it does not change any norm bound. This uses full force characters with no frequency, date or support restriction.

On the complement of the identity decompose the allowed space at $t$ into traceless diagonal and $E_t$. The diagonal-to-diagonal block norm is at most $\theta<1$ by TRACE2053. From arbitrary diagonal to $E_{t+1}$, the sum of squared entries of that block in the normalized unit matrix-element bases is
\[
 \sum_{(i,j)\in K_{t+1}}\sum_k |U_{ik}\bar U_{jk}|^2\le b_N |K_{t+1}|,
\]
since each row sums to one in squared moduli. For the reverse leg the column version gives $b_N|K_t|$. The offdiagonal-to-offdiagonal block has individual entries $U_{ik}\bar U_{jl}$ of magnitude at most $b_N$ and thus squared Hilbert--Schmidt norm bounded by $b_N^2|K_t||K_{t+1}|$. These Frobenius bounds dominate their respective operator norms; the normalized HS convention weights all coordinate basis vectors identically and introduces no $N$ here. On any good edge the scalar $2\times2$ norm majorant is bounded entrywise by
\[
 \begin{pmatrix}\theta&\sqrt{Cc}\\\sqrt{Cc}&Cc\end{pmatrix}.
\]
Taking $c$ small enough for its maximum row sum $\rho<1$ gives the contraction. On other edges the projection and unitary act contractively. No commutation of different projections or norm-to-eigenvalue inference is used. Hence the complete cyclic transfer on the identity complement has norm $\le\rho^H$. The identity contributes exactly one to its trace, the rest at most $N^2\rho^H$. The completely diagonal path subtotal is $\operatorname{Tr}(|U_{ij}|^2)^m$ in the sense of trace of the $m$-th matrix power (not power of the trace), independent of the character because $d=0$. It is $1+O(N\theta^m)$ by the same diagonal gap. Subtracting these two *actual* signed sums gives (1) at each character with the stated constants. Triangle inequality in the normalized character expansion gives arbitrary $f$; finite normalized Parseval on all force characters gives the squared-norm claim for the force-resolved array.

## Actual complete primitive clean-liftable mask on the retained paths

For the explicit family applicable to the frontier, require at every allowed offdiagonal pair $|y-x|_N<\delta N/9$, with $\delta=10^{-75}$ literal. This is independent of the sparse-date condition. Other dates may thus have up to order $\delta N^2$ possible offdiagonal edges, with no restrictions on temporal repeats, physical winding of the separate words, or which spatial labels occur. For the centered integer lifts $\tilde d_t$ of any allowed difference, the integer $6\tilde d_t-\tilde d_{t-1}-\tilde d_{t+1}$ has modulus $<8\delta N/9$. It is therefore itself the centered lift $\tilde r_t$; every such path is all-clean. In the deck expression of TRACE2064 §4 / TRACE484, $h_m=\gcd(4,3^m-1)$ divides four, so $3$ is invertible modulo $h_m$, $3^{-1}=3\bmod h_m$, and $3^m=1\bmod h_m$. Summing these integer recurrences against the cyclic weights $3^{m-t}$ gives $(6-3-3^{-1})\sum_t3^{m-t}\tilde d_t=0\bmod h_m$. Multiplication by $N^{-1}$ is legitimate since $N$ is odd. Thus the required deck vanishes; no positivity or force-only masking argument has been used. In this small-difference class $r=0$ forces $d=0$: the integer recurrence gives $6\max_t|\tilde d_t|\le2\max_t|\tilde d_t|$, hence all zero.

The indicator of primitive *force* has the exact expansion $\mathbf1_{\operatorname{per}(r)=m}=\sum_{p\mid m}\mu(m/p)\mathbf1_{S^p r=r}$ by Möbius inversion. Each subgroup indicator has normalized Fourier $\ell^1$ norm exactly one by finite character orthogonality (including the whole group). Hence $\|f_{\rm prim}\|_A\le\sum_{p\mid m}|\mu(m/p)|\le m$. Applying (1) **after** resolving the primitive force, not by monotonicity of signs, gives
\[
 |S(K;\mathbf1_{\mathrm{primitive\ clean\ liftable\ force}})|\le m(N^2\rho^H+N\theta^m). \tag{2}
\]
For $m\in[5N/4,7N/4]$ and $H\ge\alpha m$ this signed subtotal is exponentially negligible on each clock and after canonical weighting. Even a logarithmically growing number of good neighboring dates suffices at the quantified polynomial precision. This is a complete coherent subtotal of all original paths obeying the stated position relation and the residual's force test, *inside* the primitive clean-liftable signed lattice, not a claim that any full force fiber is exhausted or its complementary unconstrained total is known. Multiple independently stated masks cannot be unioned without controlling overlaps. No new proof of native $V_N\to8/3$, all-order TRACE005 or Sine$_2$.

**Distinction.** TRACE2066 removes *temporally imprimitive forces*, including all offsets; (2) admits arbitrary primitive time behavior and all recurring/offdiagonal positions within changing spatial relations. TRACE1400/1407 concern rearranging chronology in another word-certificate decomposition, not this position-relation pinching. TRACE1924 is about same-sign energy-basis relabelings under an energy-tightness assumption, not this two-color physical transfer. The present elementary Frobenius argument does not assert maximal possible mask size.
