# Exact parity–Abel curvature test for native uncensored pair uniform integrability, from one actual counting length

Use the untouched zero-character native $U_N$, $\tau=10^{-80}$, $N=41^n$, with simple ordered eigenangles $u_i$ unfolded on $\mathbb R/N\mathbb Z$ and periodic lifts. All expectations below are over the sole common uniform origin, with periodic half-open translated window of unfolded length $L$. Put $Q_L=C_{U_N,L}$ and define for real $0\le z<1$ the bounded unweighted count character $F_N(z,L)=\mathbb E z^{Q_L}$, with $0^0=1$, and the already established actual parity curve $P_N(L)=\mathbb E(-1)^{Q_L}$. Define the forward rank-pair measures
\[
 M_N={1\over N}\sum_{i=1}^{N}\sum_{h=1}^{N-1}\delta_{u_{i+h}-u_i},
 \qquad M_N^z={1\over N}\sum_{i,h} z^{h-1}\delta_{u_{i+h}-u_i},
 \qquad T_{N,H}={1\over N}\sum_i\sum_{h\ge H}^{N-1}\delta_{u_{i+h}-u_i}.
\]
At the actual physical pin the distinct-pair nonresonance and the exact parity curvature identity of the regulator-free parity theorem (source SHA cf2547310e1de6bdc1ab0e6edfaefd1a536abab92ec4e87a251d095c3ac374d0) give $M_N=|P_N''|/4$ on $(0,N)$.

**Theorem (exact one-length criterion).** The following conditions are equivalent along the literal tower:

* The family of ordinary local squared counts $Q_L^2$ is uniformly integrable for every fixed $L>0$. This is precisely the count-square uniform integrability needed to transfer uncensored local second factorial moments under any convergent weak local point law.
* For every fixed $R>0$, $\lim_{H\to\infty}\limsup_N T_{N,H}((0,R])=0$. It is enough to require this for one chosen $R>0$.
* For every fixed $R>0$, there is no Abel endpoint loss in the *actual* positive pair measure:
\[
 \lim_{z\uparrow1}\limsup_{N\to\infty}
 \left[\tfrac14|P_N''|-{\partial_L^2 F_N(z,\cdot)\over(1-z)^2}\right]((0,R])=0. \tag{1}
\]
Here compare positive measures at each finite $N$ before taking ordered limits, and the inclusion of the endpoint $R$ is literal even if it is an atomic pair distance.
* For one chosen fixed $L_*>0$ (hence every fixed length), the following scalar vanishes in the ordered limit:
\[
 \boxed{\lim_{z\uparrow1}\limsup_{N\to\infty}
 \left[\tfrac14\int_{(0,L_*)}(L_*-r)d|P_N''|(r)
  -{F_N(z,L_*)-1+(1-z)L_*\over(1-z)^2}\right]=0 .}          \tag{2}
\]
This is a direct condition on two actual unmarked scalar interval readouts, with no eigenstate marking, no change of the physical parameter, and no new randomization. Replacing the order of the limits would not test UI: for each fixed $N$ the bracket vanishes as $z\uparrow1$ automatically.

There are two further useful precise statements. The complete physical Euler void cardinality sequence at this same fixed interval length (native count tomography, source native_full_euler_counting_cardinality_tomography_and_negative_gap_shell.md, SHA256 0d202a75fade0e31dc8afa3d08231d2bf6c6a5ddf1b7da5f074007a2e579bbe5) recovers **the unbounded quadratic count tail itself**, uniformly over every cutoff $H$, in absolute origin $L^1$ with $O_L(N^{-1})$ error if its allowed radial parameter is chosen as $\ell=N^{10}$. Hence signed quadratic-tail cancellation in that one void sequence, not merely its bounded occupancy tests, is equivalent to the condition above. Also the actual all-Weyl short ordered gauge comparison has vanishing difference of the *regulated* scalar in (2) down to explicitly shrinking $1-z$ (see section 4). Neither statement proves the endpoint uniformity for the distinguished fixed native pin.

## 1. Exact positive rank curvature at every Abel parameter

For each integer $q\ge0$, direct finite geometric summation or two discrete differences in $q$ give
\[
 z^q-1+(1-z)q=(1-z)^2\sum_{h=1}^{q-1}(q-h)z^{h-1}.        \tag{3}
\]
The sum is empty at $q=0,1$. This identity also holds for complex $z$, with the polynomial convention at $z=0$. A cyclic window of length $L<N$ contains a consecutive arc of the ordered points. For a forward pair $i,i+h$, the set of uniform origins for which both occur in that order within this window has length $(L-(u_{i+h}-u_i))_+$: the allowed origins are between the right endpoint minus $L$ and the left endpoint, on one lift. If present in that order, all intermediate levels also belong to the window, so their local index difference is exactly $h$. This counts every unordered-in-window increasing pair once, including across the periodic seam; endpoint ambiguities of a finite spectrum have zero origin measure. Since the exact one-level intensity gives $\mathbb E Q_L=L$, average (3) and use that overlap to obtain
\[
 B_N(z,L):={F_N(z,L)-1+(1-z)L\over(1-z)^2}
     =\int_{(0,N)}(L-r)_+\,dM_N^z(r),\qquad
 {\partial_L^2F_N(z,\cdot)\over(1-z)^2}=M_N^z\quad(0<L<N). \tag{4}
\]
The second equality is in the sense of positive Radon measures; no seam atom is included. In particular at $z=0$ this is the nearest-neighbor void curvature. For $z\in[0,1)$ these are increasing positive measures as $z\uparrow1$. At $z=-1$ the sign $(-1)^{h-1}$ gives the actual parity curvature before taking variation; the native absence of coincident directed pair distances is what identifies its variation with $M_N$, not a general claim for arbitrary repeated pair distances. At the endpoint the unweighted triangular integral is exactly
\[
 B_N(1,L):=\int_{(0,N)}(L-r)_+\,dM_N(r)
                 ={1\over2}\mathbb E[Q_L(Q_L-1)] .        \tag{5}
\]
These identities concern all native pair distances and their actual forward ranks.

## 2. UI, rank tails, and order of limits

For $N>4R$ fixed relative to a given $R>0$, consider a forward rank-$h\ge H$ pair with positive distance $d\le R$. Under a length-$2R$ window its probability of appearing in forward order is $(2R-d)/N\ge R/N$, including the case $d=R$. Any occurrence forces $Q_{2R}\ge h+1\ge H+1$. The number of all increasing pairs in that window is $Q_{2R}(Q_{2R}-1)/2$. Summing shows
\[
 R T_{N,H}((0,R])\le {1\over2}\mathbb E[Q_{2R}^2
                                    {\bf1}_{Q_{2R}\ge H+1}].   \tag{6}
\]
Conversely, in a length-$R$ window with $q=Q_R\ge2H$, the number of its increasing pairs of forward rank at least $H$ is
$\sum_{h=H}^{q-1}(q-h)=(q-H)(q-H+1)/2\ge q^2/8$.
All their forward distances are at most $R$, and their occurrence probability is at most $R/N$. Thus
\[
 \mathbb E[Q_R^2 {\bf1}_{Q_R\ge2H}]
                       \le 8 R T_{N,H}((0,R]).               \tag{7}
\]
Equations (6)–(7) show rank-tail tightness equivalent to local-square UI. One fixed $R>0$ suffices: (7) gives UI for that length, and any larger fixed length can be covered by finitely many windows of this same length, with common deterministic relative starts. Stationarity gives the same marginal count law for each, and the square of the sum is bounded by the number of windows times the sum of their squared counts. Finite sums of uniformly integrable nonnegative families are uniformly integrable; all smaller lengths are dominated by the fixed one. Conversely UI at all fixed lengths yields (6) at every $R$. These arguments apply also if the law is not assumed to converge; finitely many initial dimensions do not affect the tail criterion.

For $H\ge2$, the native ranks $h<H$ contribute normalized total mass at most $H-1$ on any interval, since each rank has exactly $N$ directed arcs. Therefore exactly
\[
 \begin{split}
 (1-z^{H-1})T_{N,H}((0,R])&\le (M_N-M_N^z)((0,R]),\\
 (M_N-M_N^z)((0,R])&\le (H-1)(1-z^{H-2})+T_{N,H}((0,R]).
 \end{split}                                                     \tag{8}
\]
For the lower bound choose $z=1-1/H$ so the first factor stays bounded below by an absolute positive constant for all $H\ge2$. The upper bound first chooses $H$ large and then $z$ close to one. This proves (1) with the claimed order of limits, and also the sufficiency of testing one radius.

For the scalar criterion (2), its bracket is precisely $\Delta_N(z,L)=B_N(1,L)-B_N(z,L)$. By (3)–(5) it is the expectation of the nonnegative function
$\sum_{h=1}^{q-1}(q-h)(1-z^{h-1})$ at $q=Q_L$. For $q\ge2H$ this function is at least $(1-z^{H-1})q^2/8$, so
\[
 \mathbb E[Q_L^2{\bf1}_{Q_L\ge2H}]
               \le {8\Delta_N(z,L)\over 1-z^{H-1}}.        \tag{9}
\]
Conversely on $q\le H$ the function is at most $H^2(1-z^{H-1})$ and on its complement at most $q^2/2$. This gives the required UI equivalence by the same ordered limits, with just one length. No second-moment bound was assumed in the proof.

If the actual local point law converges weakly along a subsequence (in particular if it is weak Sine), the fixed-character functions $F_N(z,L)$ converge at deterministic window endpoints by bounded count tests. They are uniformly Lipschitz in $L$, because a nested interval's additional labels change $z^q$ by at most $(1-z)$ times the additional count, whose exact mean is the length increment. Thus at fixed $z<1$ the positive distributional curvature in (4) converges vaguely to the curvature of that limiting count character on compact interior lengths. These weighted measures have total mass at most $1/(1-z)$ for each $N$; this step needs no count-square moment. The missing endpoint uniformity (1)–(2) is precisely what permits removal of this rank regulator and transfer of the uncensored pair law. One cannot instead equate the absolute variation of the *limiting* signed parity curvature with the limiting absolute pair measure: odd/even rank contributions can overlap and cancel in a continuous limit even though native finite atoms are distinct.

## 3. Exact absolute-error recovery of the actual unbounded tail from one signed void channel

Use the exact one-interval cardinality tomography (6) in native_full_euler_counting_cardinality_tomography_and_negative_gap_shell.md, at this same fixed length $L$ (endpoint convention irrelevant in origin probability). In its notation the actual signed void-channel shells are $D_{j,0}(x)$ and for every integer $0\le n\le N$ the actual occupancy indicator is recovered in origin $L^1$ by
\[
 \left\|(2-{\bf1}_{n=0})\sum_j\cos(\pi n\sqrt{j/\ell})D_{j,0}
                     -{\bf1}_{Q_L=n}\right\|_{L^1(dx/N)}
                 \le C_L\left((1+n)\ell^{-1/2}+e^{-\ell}\right).
\]
The theorem allows all $\ell\ge N^2$, with no upper bound, and the same constant through the admissible count labels. Define for $H\ge1$
\[
 \mathcal T^{\rm Euler}_{N,H}(x)=
   2\sum_{n=H}^{N}n^2\sum_{j\ge0}
                 \cos(\pi n\sqrt{j/\ell})D_{j,0}(x).
\]
The inner signed sums are the complete physical cardinality sequence of that theorem, not individually replaced histories; the absolute summability used there permits each finite outer n sum. By the triangle inequality and $\sum_{n\le N}n^2(1+n)=O(N^4)$,
\[
 \left\|\mathcal T^{\rm Euler}_{N,H}
            -Q_L^2{\bf1}_{Q_L\ge H}\right\|_{L^1(dx/N)}
     \le C_L(N^4\ell^{-1/2}+N^3e^{-\ell})
     =O_L(N^{-1})\quad (\ell=N^{10}).                       \tag{10}
\]
Uniformity over $H$ is explicit. Thus a single native signed void sequence at one length recovers unbounded count-square tails in absolute error, and the equivalent UI criterion is $\lim_{H\to\infty}\limsup_N\int|\mathcal T^{\rm Euler}_{N,H}|dx/N=0$ (or the same signed integral, by (10)). This is not a bound for that tail. In particular the previously proved universal Gram identity for cardinality shells and their uniformly bounded Fourier-channel masses is invariant under translation of the count-channel labels by the actual occupancy. It does not bound the locations of those shifts, so cannot by itself control the weighted sum (10). An additional signed tail estimate is needed; no cancellation or moment bound is inferred from uniform bounded occupancy readouts alone.

## 4. Actual all-Weyl path transfers the rank-regulated scalar but not its endpoint

For the true native tower let $V_N(s)$ be the ordered centered all-Weyl short gauge path of native_all_weyl_path_microscopic_operator_stability.md (SHA256 465fe678ec81eefba357c42bcecb11a22f1e9f53d23b63d96b3639d955961e8e), total Wiener length $A_N=o(\sqrt{\log N})$. The common-origin sharp-window projection trace-norm stability of that actual theorem gives
$\sup_s\mathbb E\|P_{V(s)}(X,I)-P_U(X,I)\|_1\le C_L\eta_N$ at a fixed interval length $L$, with $\eta_N=(A_N/\sqrt{\log N})^{1/2}$ (zero length exact). The rank difference is bounded by the projection trace-norm difference. Since $|z^q-z^{q'}|\le(1-z)|q-q'|$ for nonnegative integers and $z\in[0,1]$, it follows that
\[
 \sup_s |F_{V(s)}(z,L)-F_U(z,L)|\le C_L(1-z)\eta_N,
 \qquad
 \sup_s |B_{V(s)}(z,L)-B_U(z,L)|\le C_L\eta_N/(1-z).       \tag{11}
\]
The second bound uses equal exact intensity, not count-square moments. Identity (3) remains valid for any counted labels including coincident points, so the scalar regulated statistic has its same meaning for comparison gauges even if eigenvalue multiplicities occur. In particular it transfers absolutely when $1-z=\delta_N\downarrow0$ with $\eta_N=o(\delta_N)$ on this actual all-Weyl path. The factor $1/(1-z)$ is essential for the endpoint: this is controlled rank-truncated pair stability, not uniform endpoint control of (1)–(2). If one instead has a specified trace-norm-close comparison, the sharper microscopic projector estimate of the exact Cayley refinement gives the analogous statement with its projection error. No choice or distribution of gauge is presumed to supply the desired missing Abel uniformity for the original fixed physical $U_N$.

The proof identifies the precise extra input needed to turn any future weak Sine law for this actual family into the uncensored pair law: one of the ordered-limit conditions (1), (2), the tail-UI condition quantified by (9), or the equivalent signed quadratic tail criterion (10), at only one fixed length. It does not assume or prove this input or the ultimate canonical limit.
