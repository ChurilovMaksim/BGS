# Cumulative collective gauge and harmonic degree: an actual compatible Heisenberg corridor below exponent 1/8

**Registry:** BGS-TRACE-1787. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new theorem, requiring independent review before integration.** Same actual native weak triangular real dimensionless coupling $\beta=Nt_N$, $N=41^n$, exact full compatible-deck weighted cover, ordinary balanced mixed-tensor moment and convention as `heisenberg-strong-growing-genus.md` (SHA 251890eba1ab54145518fa630fdae6728845b0ac2eb022f65af89dce5472f5f9), `heisenberg-adaptive-kinetic-block.md`, and `heisenberg-harmonic-kinetic-degree-corridor.md` (final SHA 238256ecb6795880f7139dce8a17d03ecc4653a11245308e3fa342f5e635e211). The latter harmonic reduction has been independently audited. This new mechanism exploits the arithmetic smallness of the **cumulative generator discrepancy on each individual pair of tensor legs**, then its collective commutator against the generator, and a bounded positive nonunitary gauge over a short arithmetic block. It is not a replacement of true chronological products by independent conditional channels. No fixed physical $\tau$ asymptotic or pinned spectral limit claimed.

## 1. Statement

Put $s=\beta^2$, $X=Ns$, and let $r=r_N\ge1$ be integral. For $L\ge1$ define the deterministic growth envelope
\[
   M_N(L)=L^{4/5}+(1+n)^2\sqrt N+N^{1/4}L^{1/2}+(1+n)^{1/4}L^{3/4},
   \qquad H_N=\sqrt N\max(r^2,r(1+n)^2).
\]
Suppose
\[
      X\to\infty,\qquad \frac{X}{N}r^2 M_N(H_N)\to0 .                     \tag{1}
\]
Then the uniform exponential moment error and downstream strong trace-norm and relative individual genus conclusions of the harmonic/strong native theorem hold. In particular with absolute $c,C>0$ (independent of $r,N,m,h$) for all $m\ge1$ and every compatible deck $h$,
\[
   \boxed{\|\mathcal M^{(r)}_{h,m}-P_{N,r}\|_{2\to2}
               \le C\exp[-c\beta^2(m-1)].}                              \tag{2}
\]
At $m\ge aN$, ordinary superoperator trace norm obeys $N^{2r}C_a e^{-c_a X}$, hence tends to zero faster than any power if $r\log N=o(X)$. Relative matched-distinct-index entry and individual higher unitary Weingarten genus recovery follow as in the previous theorem under $(r+G)\log N=o(X)$, with the same positive adjacent-genus recurrence and its relative Haar tail. Not a relative estimate for arbitrary signed cancellations.

For $r=G=\lfloor N^\gamma\rfloor$, $X=N^u$, $\gamma>0$, sufficient conditions simplify to
\[
   \gamma<u,\qquad
   u+\tfrac{18}{5}\gamma<\tfrac35,\quad
   u+2\gamma<\tfrac12,\quad u+3\gamma<\tfrac12,\quad
   u+\tfrac72\gamma<\tfrac58 .                                           \tag{3}
\]
Every $0<\gamma<1/8$ permits such $u$ (take $u$ sufficiently close above $\gamma$). E.g. $\gamma=2/17$, $u=1/8$ satisfies all inequalities: $u+3\gamma=65/136<1/2$. This improves the sufficient harmonic $1/10$ and former collective $1/16$ corridors. Not a sharp threshold assertion. For fixed r, (1) includes $X\to\infty$, $X(1+n)^2=o(\sqrt N)$; stronger fixed-degree weak thresholds previously known elsewhere are not superseded.

## 2. Individual pair discrepancies and cumulative commutators on the full internal fibre

At each degree $1\le d\le r$, use the full ordinary normalized HS fibre $\mathcal K_d=H^{\otimes d}\otimes\bar H^{\otimes d}$. The actual positive effective generator and its bare orbit are
\[
  G=\sum_v c_v C_v^*C_v\ge0,\qquad G_j=D^j G D^{-j},\qquad
  \bar G=P_n^{-1}\sum_{j=0}^{P_n-1}G_j,\qquad P_n=5N/41,
\]
where fixed finite weights $c_v>0$ and exact bare ordinary Weyl conjugation $D$ are those of the previous native renewal. Write each transported collective Lie differential $D^j C_v D^{-j}$ on the $2d$ labelled left/right legs as a sum of $2d$ signed unitary one-leg operators $A_{j,v,i}$; on right use the ordinary vectorization transpose, with signs retained. This is the exact sum, not a simultaneous basis of commuting Weyl matrices on the same leg. Different legs commute, same leg need not. Expand
\[
  G_j=\sum_v c_v\sum_{i,k=1}^{2d} B_{j,v,ik},\qquad
           B_{j,v,ik}=A_{j,v,i}^*A_{j,v,k} .
\]
Each term has norm one and is supported on at most the two indicated legs. The same-leg terms are identity, independent of $j$, and their discrepancy below vanishes. $\|G_j\|\le Cd^2$, each $G_j,\bar G\ge0$.

The previously proved arithmetic comparison at *each individual pair*, not merely its sum, is crucial. On every consecutive translated interval of integer length $1\le l\le P_n$ the corresponding pair average minus its complete orbit mean $\bar B_{v,ik}$ has operator norm bounded by $C[A_N(l)+B_N(l)]$, where
\[
 A_N(l)=O(l^{-1/5}+(1+n)^2\sqrt N/l),\qquad
 B_N(l)=O((N/l^2+(1+n)/l)^{1/4}).                              \tag{4}
\]
Indeed the earlier adaptive proof explicitly treats every opposite-side Weyl pair via the primitive pure-character comparison (possibly fixed slot permutation), and each same-side pair by restricted additive energy. Spectators are identities. This remains true in the reversed chronology of any translated interval: arithmetic **sums** of any contiguous suffix equal sums of a consecutive interval. Thus each pair's partial cumulative discrepancy on a block of length $L\le P_n$ is bounded by $C M_N(L)$, also for fractional times, since for integer $l\le L$ the bound is $l(A_N(l)+B_N(l))\le C M_N(l)\le C M_N(L)$ by fourth-root subadditivity; a fractional last term costs at most 2, absorbed since $M_N(L)\ge1$. Same-leg terms cost zero.

Let $G(t)$ be the actual stepwise constant list of $G_j$ in any **one consecutive block and the order in which the product acts** (reverse the indexing if the written product acts from right to left; never change the actual product), $0\le t\le L$. Define the selfadjoint cumulative discrepancy
\[
    F(t)=\int_0^t[G(u)-\bar G]du .                              \tag{5}
\]
Expand $F(t)=\sum_v c_v\sum_{i,k}F_{v,ik}(t)$, with each $F_{v,ik}$ supported on its one/two specified legs and $\|F_{v,ik}(t)\|\le C M_N(L)$ by (4). Therefore
\[
 \begin{split}
 \|F(t)\| &\le Cd^2 M_N(L),\\
 \|[G_j,F(t)]\|+\|[\bar G,F(t)]\| &\le Cd^3 M_N(L),\\
 \|[F(t),F'(t)]\| &\le Cd^3 M_N(L)\quad\text{a.e.}           \tag{6}
 \end{split}
\]
For the commutator, each fixed pair term $F_{v,ik}$ commutes exactly with all $B_{j,w,ab}$ on disjoint legs. There are only $O(d)$ ordered pairs $(a,b)$ overlapping the at most two legs $(i,k)$, not $O(d^2)$. Each surviving commutator has norm $\le2\|F_{v,ik}\|$; sum using fixed $\sum_v c_v$ twice and $O(d^2)$ terms of $F$. This proves (6) for **every** $G_j$, averaged for $\bar G$, and for $F'=G(t)-\bar G$. No cancellation between physical seeds assumed or any inference of commutator smallness solely from the already-summed generator estimate. All these estimates proved on full $\mathcal K_d$; they carry to the harmonic reducing fibre because $G_j,\bar G,F$ preserve it, not because individual two-leg monomials necessarily do.

## 3. Chronological contractive products: a cumulative exponential gauge

Let $P(t)$ solve the bounded operator equation
\[
       P'(t)=-s G(t)P(t),\qquad P(0)=I .                         \tag{7}
\]
At integer time the solution is the exact ordered product of positive contractions $e^{-s G_j}$, and $\|P(t)\|\le1$ for every fractional or integer time. This uses positivity on the entire internal Hilbert fibre, not positivity of the original weighted Fourier transfer. Define
\[
            Y(t)=e^{sF(t)}P(t) .                                  \tag{8}
\]
This is a nonunitary positive gauge, used only inside this finite arithmetic block. It does **not** retime or replace the physical transfer $\mathcal T$. Assume $s d^2 M_N(L)$ is small enough that $\sup_{0\le t\le L}s\|F(t)\|\le1$. Then $\|e^{\pm sF(t)}\|\le e$ and, more importantly, $\|Y(t)\|\le e$ from actual contractivity (no accumulated Grönwall amplification).

For a.e. $t$, differentiate the exponential using the exact Duhamel formula for bounded matrices:
\[
 \left(\frac{d}{dt}e^{s F(t)}\right)e^{-sF(t)}
     =s\int_0^1 e^{u s F(t)}F'(t)e^{-u s F(t)}du .              \tag{9}
\]
For any bounded $A$, $0\le u\le1$, integration of the same-generator conjugation commutator gives
\[
 \| e^{u sF}A e^{-u sF}-A\|\le u s\,e^{2s\|F\|}\|[F,A]\| . \tag{10}
\]
Combining (7)–(10) and $F'=G(t)-\bar G$, the first-order terms cancel **exactly**:
\[
 Y'(t)=[-s\bar G+\mathcal E(t)]Y(t),\quad
 \begin{split}
 \mathcal E(t)={}&s\int_0^1(e^{usF}F'e^{-usF}-F')du\\
              &-s(e^{sF}G(t)e^{-sF}-G(t)),\
 \|\mathcal E(t)\|\le{}& Cs^2 d^3 M_N(L).                    \tag{11}
 \end{split}
\]
The final bound is (6), and $e^{2s\|F\|}\le e^2$. No extra factor $d$ from a naive norm product, and no smallness of $s d^2 L$. The mild Duhamel formula against $e^{-s t\bar G}$ (a contraction by positivity) together with $\|Y(t)\|\le e$, $Y(0)=I$, gives
\[
 \|Y(t)-e^{-s t\bar G}\|\le Cs^2d^3 t M_N(L).
\]
Undo the gauge at the **actual endpoint**: $P(t)=e^{-s F(t)}Y(t)$, $\|e^{-sF(t)}-I\|\le s\|F(t)\|e^{s\|F(t)\|}$ by integration, so
\[
 \boxed{\|P(t)-e^{-s t\bar G}\|
            \le C\{s d^2 M_N(L)+s^2 d^3 t M_N(L)\},\qquad 0\le t\le L.} \tag{12}
\]
This gives the same bound for any truncated translated block. The endpoint term is the true residual cumulative discrepancy, not an assertion that the gauge vanishes at block endpoint. For arbitrary $j\ge1$ divide the actual product into complete blocks of length $L$ and a final incomplete one (if any), telescope against contractions. The first term in (12) repeats at most $j/L+1$ times; the lengths in the second sum are exactly $j$. Together with the inherited whole-cover renewal estimate, we obtain the harmonic-restricted P-block comparison
\[
 \boxed{\begin{split}
  \|x_j-e^{-j s\bar G}D^j\|\le C\{&d^2s+j d^3|\beta|^3\\
           &+s d^2 M_N(L)(j/L+1)+j s^2d^3 M_N(L)\}.
 \end{split}}                                                       \tag{13}
\]
The arithmetic list is always the exact $G_j$ after peeling off bare D as in the earlier proof. The gauge is only applied to that positive product, not to the full $P\mathcal T^jP$ or an averaged deck law itself. This is valid for $j<L$ as well: one truncated block, no missing end-block cost. No condition on total kinetic time needed for (13) beyond renewal smallness $d|\beta|$ and the block condition $s d^2 M_N(L)$.

## 4. Harmonic degree dependent kinetic comparison under the wider corridor

Use the already independently reviewed exact harmonic reduction from `heisenberg-harmonic-kinetic-degree-corridor.md` §§2–3: $\mathcal H_d=\bigcap\ker E_{ik}^*$ for all Bell contractions, orthogonal reducing for the genuine full mixed-tensor representation, Lie differentials, weighted transfer, G and all bare conjugates, and compatible deck endpoint. On $\mathcal H_d$ the native homogenized Haar-complement gap is
\[
       \bar G|_{\mathcal H_d}\ge(\lambda_*d-Cd^2N^{-1/6})I .      \tag{14}
\]
No assumption that individual Bell chart projectors commute. The lower-degree insertion subspace embeds via the exact isometric polar intertwiner into a direct sum of degree $d-1$ representations (all multiplicities, no dimension loss), so general moment norm is controlled by maximum of the harmonic levels and trivial degree-zero difference. We only need the gap on nonzero harmonic spaces.

Condition (1), since $H_N\ge\sqrt N r^2$ and $M_N(H_N)\ge\sqrt N r$, implies $Xr^3/\sqrt N\to0$, hence $r=o(N^{1/6})$ and $\beta^2 r\to0$. Then (14) gives $\bar G|_{\mathcal H_d}\ge(\lambda_*/2)dI$ uniformly $1\le d\le r$ eventually, so Haar on each positive harmonic space vanishes. Also $r^2|\beta|\to0$ because $Xr^4/N=(Xr^3/\sqrt N)(r/\sqrt N)\to0$.

Choose any slowly increasing $\ell_N\to\infty$ with
\[
       L=\lceil H_N\ell_N\rceil\le P_n,qquad s r^2 M_N(L)\to0 . \tag{15}
\]
Such a choice exists: $H_N/N\to0$ from $r=o(N^{1/6})$ and logarithmic n, and $M_N(H_N\ell)\le\ell M_N(H_N)$ for $\ell\ge1$ (exponents $\le1$), allowing sufficiently slow $\ell_N$. Integer rounding harmless since $H_N\to\infty$ and envelope fixed. The remaining averaging term tends to zero:
\[
 \begin{split}
  rL^{-1/5}&\le N^{-1/10}r^{3/5}\ell_N^{-1/5}=o(1),\\
  r(1+n)^2\sqrt N/L&\le\ell_N^{-1},\\
  r N^{1/4}L^{-1/2}&\le\ell_N^{-1/2},\\
  r(1+n)^{1/4}L^{-1/4}&\le r^{1/2}(1+n)^{1/4}N^{-1/8}\ell_N^{-1/4}=o(1).
 \end{split}
\]
Therefore $r M_N(L)/L\to0$. For fixed sufficiently large $C_*>0$ choose each harmonic level's own kinetic time
\[
               j_d=\left\lceil\frac{C_*}{s d}\right\rceil .       \tag{16}
\]
It diverges uniformly in $d\le r$, and $j_d\le(C_*+1)/(s d)$ eventually. At this time (13) is bounded by a fixed constant times
\[
        r^2 s+r^2|\beta|+r M_N(L)/L+s r^2 M_N(L)=o(1).         \tag{17}
\]
In fact the boundary repeat factor $j_ds d^2 M/L\le C d M/L$ and remaining incomplete block costs $s d^2M$; the cumulative gauge term $j_d s^2 d^3 M\le C s d^2 M$. This does not require $j_d\ge L$; if $j_d<L$ there is exactly one truncated block and same bound (13). A possible coarse upper bound $s d^2 L$ has been replaced by the true cumulative discrepancy (12). Renewal initial error $d^2s$ and long error $j_d d^3|\beta|^3=O(d^2|\beta|)$ match (17); no dimension-hidden constant.

Gap (14) and (16) thus give P-P actual harmonic norm $\le e^{-C_*\lambda_*/2}+o(1)<1/3$ for large fixed $C_*$. The previously established full weighted P/Q off-diagonal bounds $O(d|\beta|)$, Q-Q $O(q^{j_d}+d^2\beta^2)$ and uniform end powers apply exactly to each reducing harmonic fibre. Hence its full actual weighted operator power at $j_d$ has norm $\le1/2$, and tiling the true powers as in the harmonic theorem gives $C e^{-c\beta^2 d j}$. The exact full-cover vector-valued partial trace is $\sum_k \iota_k^*\mathcal T^m\mathcal D_h\iota_k$ (the unitary deck endpoint acts first, preserving the base-column weight). It retains its fixed weighted first-column shrink $e^{-|k|_\infty/20}$ and gives harmonic conditional moment norm $\le C'e^{-c\beta^2 d(m-1)}$. Isometric lower-degree recursion uses identical actual matrix law and Haar at every d, hence the maximum over levels yields (2) due $d\ge1$. This uses the harmonic finite-kinetic-time premise, not multiplication of conditional group averages or extraction of the physical pin.

## 5. Exponents, strong genus and boundary

For polynomial $r=\lfloor N^\gamma\rfloor$, $\gamma>0$, eventually $H_N=\sqrt N r^2$ (dominates $r(1+n)^2\sqrt N$). The four contributions of $s r^2 M_N(H_N)$ are, up to fixed constants,
\[
 X N^{-3/5}r^{18/5},\quad X r^2(1+n)^2N^{-1/2},\quad Xr^3 N^{-1/2},\quad Xr^{7/2}(1+n)^{1/4}N^{-5/8} .
\]
These are exactly (3) and imply (1) with strict exponents. Under $\gamma<1/8$ each strict inequality holds at $u=\gamma$ and hence for a sufficiently small independent increase to $u>\gamma$. The root/genus condition $(r+G)\log N=o(X)$ follows for $G=r$. Ordinary dimension factor $N^{2r}$ and relative matched-entry factor $N^{2r-1+2G}$ from the previous proven theorem are both absorbed by $e^{-c_aX}$ at $m\ge aN$ with this same additional condition. The Haar adjacent-genus relative tail $C_Wr^3/N^2\to0$ by $r=o(N^{1/6})$. Nothing about the topology of arbitrary physical orbit diagrams or cancellation of a signed sum is asserted.

The novelty is the **coefficientwise support-local commutator of cumulative arithmetic discrepancies**, followed by bounded exponential gauge (9)–(12), combined with independently proved harmonic reduction. It is a quantitative refinement using genuine existing native arithmetic pair bounds, genuine native weak renewal, true weighted cover and same-matrix compatible deck law; these inherited inputs are essential. No fixed-$\tau$ limit, no unaveraged pin, no claimed sharpness of $1/8$, and no quantitative statement about the original signed BGS remainder. This exact proof must pass independent mathematical/falsification review and finite controls before registry integration.
