# A polynomial force floor for the full, unmodified native Heisenberg return

Let $U_N=e^{iN\tau A_N}M_N$ be the original physical operator in odd dimensions, $\tau=10^{-80}$, and $aN\le m\le bN$. For true rooted coordinate histories let $Z_m(d)=\sum_x f(x)\overline{f(x+d)}$, $d\in(\mathbb Z/N)^m$, $f(x)=\prod U_{x_j,x_{j+1}}$, $r_j=6d_j-d_{j-1}-d_{j+1}$ modulo $N$. Put $\sigma=10^{-12}$, $H=\lfloor N^\sigma\rfloor$. There are $c,\eta>0$ such that at all sufficiently large odd $N$,
\[
 \boxed{\quad\sum_{\#\{j:|r_j|_N>2H\}\le\eta m/(\log N)^2}
       |Z_m(d)-\mathbf1_{\{d=0\}}|\ \le\ e^{-cm}.\quad}            \tag{1}
\]
This is an absolute sum over **complete** difference words of their coherent physical signed subtotals, not over their individual paths. In particular every subpower integer-force box is eventually exhausted by the identity with exponentially small absolute residual. The original signed nonidentity return on its canonical clock band is confined, up to exponential additive error, to a primitive-clean liftable part with more than $\eta m/(\log N)^2$ force entries larger than $2\lfloor N^\sigma\rfloor$ (intersect the force predicate with the signed primitive-clean restriction of TRACE2066 by using (1) on that predicate). The new necessary condition and TRACE495's requirement of at least $\eta' m/\log N$ above its logarithmic threshold can be imposed simultaneously by the triangle inequality. No value for the surviving scalar, the broad four-copy spectral radius, or the full Sine2 law is asserted. The dimension threshold is not practical or estimated.

We write $B_N(c',c)$ for the physical position-offset block of $\operatorname{Ad} U_N$ and remove the single reducing constant $W_0$ in fiber zero, with tilde as in TRACE478. The order and common sign of cyclic offsets can be reversed to match physical $d$; $L$ and the box are invariant. The exact complementary block-product trace is $Z_m(d)-\mathbf1_{d=0}$. All blocks are contractions. The proof uses the native one-block large-offset norm $C_\tau(1+\max(|c|_N,|c'|_N))^{-1/100}$ (TRACE478 (3)), the true finite-to-classical block comparison in TRACE495 (5), and its already proved integer excursion geometry (rechecked below). The improvement is a **native finite Weyl conic escape estimate with a quasipolynomial, not exponential-in-$H$, endpoint cost**, together with exponentially small couplings to the genuinely high horizontal alias sector. Directly trading the polynomial approximation error in TRACE495 (5) against $e^{CH}$ would not prove (1).

## 1. Exact finite weighted columns at low horizontal labels

In the orthonormal ordinary Weyl basis $W_{k,c}$ the physical block $B_N(c',c)$ selects input/output second labels $c,c'$. Write $v=(k,c)$ in centered integer coordinates, $T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$. Bare conjugation is exact $v\mapsto Tv\bmod N$ up to unit phases. A kick commutator on a lifted frequency $t$ gives shifts $n=(h,l)$ from the literal finite Weyl table, with coefficient of modulus $2N|\sin(\pi\det(n,t)/N)|\,|c_n|$. Integer lifts can be kept for any fixed insertion history: wrapping and the ordinary/finite Weyl parity affect only unit phases, and $N|\sin(\pi z/N)|\le\pi|z|$ holds on every lift. We will also use the crude global $2N|c_n|$. Here $\sum|c_n|\le79/50$, $|h|+|l|\le9$, $|l|\le1$. The physical kernel is the absolutely convergent matrix-exponential commutator series for every finite $N$.

Use $u=k+c/\sqrt2$, $s=k-c/\sqrt2$ and $M(v)=\max(|u|,|s|)=|k|+|c|/\sqrt2$. Bare $T$ multiplies $u,s$ by $\lambda=3+2\sqrt2,\lambda^{-1}$. On nonzero centered modes $M\ge1/\sqrt2$. Write $R_0=10^6$, $V(x)=16\log^2(1+x/R_0)$. Assign to $v$ weight $w(v)=e^{V(M(v))}$ if $|s|\ge2|u|$ (stable), $e^{-V(M(v))}$ if $|s|\le |u|/2$ (unstable), and $1$ otherwise. No continuity of this weight is required. We call $|k|\le N/64$ horizontally low and restrict the vertical labels here to $|c|,|c'|\le H=o(N)$. For true matrix coefficients $Q_{\beta\alpha}$ of $\operatorname{Ad}U_N$,
\[
 \sup_{\alpha\ne0\ {\rm low},\,|c|\le H}
 \sum_{\beta\ne0\ {\rm low},\,|c'|\le H}
       \frac{w(\beta)}{w(\alpha)}|Q_{\beta\alpha}|\le\rho<1.         \tag{2}
\]
All modes except the exact scalar may be used, with constants independent of $N$. Here and below a frequency classified by geometric proximity is its actual centered output label, not a chosen semiclassical representative.

**Core.** For $M=M(\alpha)$ call $M(\beta-T\alpha)\le M/100$ the core in the lifted plane. No wrapping occurs at this core for the indicated low input. Stable-to-stable there gives $M(\beta)\le M/4$ since $\lambda^{-1}+0.01<1/4$. Stable-to-neutral/unstable loses at least the input's entire positive exponent. Neutral sends to unstable with $M(\beta)\ge2M$ because $|u|\ge M/2$ and $|s'|\le0.19M$. Unstable stays unstable with $M(\beta)\ge5M$. Thus each ratio is at most $e^{-d(M)}$ where
\[
 d(M)=\min\{V(M)-V(M/4),\ V(2M)-V(M),\ V(M)\}.
\]
It is nondecreasing: $xV'(x)$ is increasing, so differences under fixed positive dilations are increasing. One has $d(1/2)>10^{-13}$ by $x/(1+x)\le\log(1+x)\le x$ (for the second difference use both endpoints). If $M\ge R_0^2$, $d(M)\ge4\log M$: use $\log(1+M/R_0)\ge\frac12\log M$, $\log[(1+M/R_0)/(1+M/(4R_0))]\ge\log2$, and $\log[(1+2M/R_0)/(1+M/R_0)]\ge1/2$. Unitarity gives Euclidean column norm one. The number of core grid outputs is at most $100(1+M)^2$ by integer counting, so their unweighted column sum is at most $10(1+M)$. The weighted core sum is less than $1/4$ if $M\ge R_0^2$.

For $M\le R_0^2$ use the better small-kick bound rather than the dimension of a core: the total absolute mass of the order-$j$ insertion histories is at most
\[
       (1000\tau)^j {j+L_0-1\choose j},\qquad L_0=\lceil 16M\rceil+2.             \tag{3}
\]
Indeed $M(T\alpha)\le6M$, each shift increases $M$ by at most 9, $|\det(n,t)|\le 18M(t)$, and $2\pi(79/50)18(6M+9i)\le 2000(16M+i+2)$ would already suffice; for the displayed 1000 use $|\det(n,t)|\le9\sqrt2 M(t)$, so $2\pi(79/50)9\sqrt2\cdot9< 1200$. More precisely from $|l|\le1$, $|h|+|l|\le9$ one gets total multiplier $\le2\pi\sqrt2\sum |c_n|(|h|+|l|)M(t)< 71 M(t)$ using the **actual** table bound $2\pi\sum |c_n|(|h|+|l|)<50$ of TRACE495. Hence $71(6M+9i)<1000(L_0+i)$, giving (3). Equivalently a harmless change of 1000 to 2000 throughout works from the coarser inequalities alone. The total is at most $(1-1000\tau)^{-L_0}\le1+10^{-60}$ on this range. Thus the core costs at most $(1+10^{-60})e^{-10^{-13}}$.

**Tails, including aliases.** Every physical history ending outside the centered core requires $j\ge M/1000$ nontrivial insertions. If $j<M/1000$, the lifted motion from $T\alpha$ has norm $\le9j<M/100$, and the low input ensures its two coordinates are in $(-N/2,N/2)$ even before centering. If $j\ge M/1000$, then $L_0/j\le16003$ and (3), $\binom{j+L_0-1}j\le[e(1+L_0/j)]^j$, bound the mass by $(10^8\tau)^j$. For any true endpoint of such a history, centering both coordinates can only reduce the norm, giving $M(\beta)\le6M+9j\le6009j$. Also $M\le1000j$. The unwanted factor of $w(\beta)/w(\alpha)$ is at most $\exp[16(7009)j/R_0]<e^j$, by $\log^2(1+x)\le x$. Thus the total weighted tail is at most $\sum_{j\ge1}(3\cdot10^8\tau)^j<10^{-70}$. Together these prove (2), say with $\rho=1-10^{-14}$. This bounds true column absolute values by histories only where needed; it uses the true unit column norm on the large core. The finite scalar is exactly reducing, so no weight at zero is needed.

## 2. Genuine horizontal alias channels and why their jumps are exponentially small

Classical branch oscillation is necessary in the high horizontal sector; (2) alone makes no claim there. Let $P_{\rm lo},P_{\rm hi}$ be the complementary horizontal projections in each allowed vertical fiber. There is $c_\tau>0$ so that both mixed blocks have norm $\le e^{-c_\tau N}$, uniformly in $|c|,|c'|\le H$.

For low input $|k|\le N/64$, if $|k|\le N/512$ then $|3k+2c|<N/100$ eventually, so an output $|k'|>N/64$ requires order $\gg N$ in horizontal shifts. If $N/512<|k|\le N/64$, then $N/160<|4k+3c|<N/10$ eventually; a low *vertical* $|c'|\le H$ requires order $\gg N$ in vertical shifts. In both tests reduction modulo $N$ cannot help a history of $j<N/10^5$ steps. For the reverse block start at low output using $\operatorname{Ad} U_N^*$: the inverse kick is **before** $T^{-1}$ and $T^{-1}=\left(\begin{smallmatrix}3&-2\\-4&3\end{smallmatrix}\right)$. Relative to $T^{-1}(k',c')$ the accumulated displacement in either coordinate is at most $40j$. The same split at $N/512$ gives a discrepancy larger than $N/300$ in the required horizontal or vertical coordinate, respectively; $j<N/10^5$ is impossible. In both directions the absolute high-order tail is bounded by $\sum_{j\ge N/10^5}(2N(79/50)\tau)^j/j!\le e^{-cN}$. Even a full polynomial matrix-size factor is harmless. Thus the expanding bare map cannot leak across this horizontal partition at small kick order *while both vertical labels remain small*; assuming that from just a horizontal cutoff would be false.

For the high-to-high block use the genuine uniform native-to-classical estimate TRACE495 (5):
\[
 \|J_N\widetilde B_N(c',c)J_N^*-\widetilde K^\tau_{c'c}\|
        \le C_\tau(N^{-1/100}+(1+H)^2/N).
\]
Here $J_N$ is the usual step embedding and $K^\tau$ the smooth classical four-branch operator, not the finite bare matrix. The ordinary Weyl basis in each position-offset fiber is the grid Fourier basis up to fixed scalar phases. An embedded high-horizontal basis function has continuous Fourier support only at its grid residue modulo $N$, hence entirely at $|k|>N/64$. The smooth physical kernel formula of TRACE478 (4),(5), as a sum over the four local inverse branches of a smooth degree-four submersion in momentum, gives $\|\partial_y K^\tau_{c'c}(x,y)\|_{L^2_{xy}}\le C_\tau(1+H)$: derivatives of the reciprocal Jacobians are bounded and the exponent introduces at most one $c,c'$ factor. The branch sum is periodic in $y$, since branch permutations or integer changes of lifts preserve the integral-frequency exponential. By Parseval its input-horizontal tail HS norm is at most $C_\tau(1+H)/N$. Therefore the true high-to-high block norm in each specified pair of vertical fibers is at most $C_\tau(N^{-1/100}+(1+H)^2/N)$. An exact bare finite matrix substituted for this high-alias computation would be incorrect.

## 3. Sum of genuine open low-vertical word norms with a quasipolynomial price

For $|c|\le H$, either the conic weight equals one, or $|k|\le3|c|/\sqrt2$ and $M\le4H$. Thus endpoint weight ratios are at most $\exp(2V(4H))$, **even with unrestricted horizontal endpoints within the low sector**. From (2), summing every input endpoint in at most $N(2H+1)$ ways and summing the nonnegative compatible Fourier paths, we get for every open all-low-horizontal run of length $\ell$
\[
   \sum_{|c_0|,\dots,|c_\ell|\le H}
   \big\|\widetilde B_{\rm lo,lo}(c_\ell,c_{\ell-1})\cdots
           \widetilde B_{\rm lo,lo}(c_1,c_0)\big\|
     \le A_H\,\rho^\ell,\quad
      A_H=10N^2\exp(32\log^2(1+4H/R_0)).                          \tag{4}
\]
Upper-bound the matrix norm by the sum of absolute entries; there is no product-to-sum interchange of signed traces. A high-horizontal run has the same bound, since after its first vertical choice each edge costs at most $(2H+1)C_\tau(N^{-1/100}+(1+H)^2/N)=o(1)$ for our $\sigma$. Include $\ell=0$ on either type. Expand each full product into its horizontal runs and crossings; for each of $q$ specified crossing edges pay at most $(2H+1)^2e^{-c_\tau N}$ for its freely chosen endpoints. The $q+1$ remaining runs satisfy (4) and one initial type chooses all the run types. Thus the sum of **full** low-vertical word norms is at most
\[
      2 A_H[\rho + A_H(2H+1)^2 e^{-c_\tau N}]^\ell
         \le 2 A_H\,\rho_1^\ell,\qquad \rho<\rho_1<1.              \tag{5}
\]
This already gives the complementary absolute return bound for all differences in a polynomial-width box. For the full force assertion the subexponential endpoint price in (5) must also be paid at each excursion. For fixed $\sigma$, eventually $\log(2A_H)\le50\sigma^2(\log N)^2$.

## 4. Pay for every possible modular wrap outside the low-vertical box

Use the open recurrence counting of TRACE478 and TRACE495 with a **new outer cutoff** $R=\lfloor N^\beta\rfloor$, $\beta=10^{-3}$, $B=2H$, and at most $D=2B+1\le N^{2\sigma}$ successors at a good force site. Start at a fixed adjacent pair of offsets. Classify consecutive edges of height $h_j=\max(|d_j|_N,|d_{j+1}|_N)$ as base $h\le H$, intermediate $H<h\le R$, or high $h>R$. An intermediate run has length $\le J=\lceil2\log_3 R\rceil+5$: before a wrap is possible the integer recurrence's larger endpoint grows outwards by $5h-B\ge3h$, and $8R+B<N$ precludes a wrap within this range. A high stretch bracketed by nonhigh edges must attain a site maximum $\ge(N-B)/8$, since at a nonwrapped maximum exceeding $H$ its force magnitude would be at least $4|d_j|>B$. From the first high edge (height at most $7R+B$) to the wrapped maximum the growth per step is at most factor nine. Thus every such stretch has length at least $(\log N)/4$ eventually. A complete nonbase excursion contains at least one such stretch by the same maximum principle. Since $J<0.003\log N$ eventually, at least half the edges of a complete excursion are high, and in an incomplete end of length $v$ there are at least $v/2-3J$ high edges: at most two high stretches meet a boundary, and intervening intermediate stretches count at most one more than the high stretches. These are geometric bounds on **actual centered residues**, not a discard of modular aliases. The same count is valid when the open interval has no base edge.

Use the actual large-offset one-block bound at every high edge, with the convenient eventual upper majorant $\theta=N^{-\beta/110}$. After reserving $\rho_1^v$ a complete excursion with specified start costs at most
\[
   w_N=\sum_{v\ge(\log N)/4}(D\sqrt\theta/\rho_1)^v
          \le \exp[-(\beta/2000)(\log N)^2]                     \tag{6}
\]
for large $N$, since $2\sigma\ll\beta/220$. This counts at most $D^v$ successors from a fixed preceding pair, not $N^2$ unrelated starts per excursion. Either incomplete end costs at most $\theta^{-3J}/(1-D\sqrt\theta/\rho_1)=\exp[O((\log N)^2)]$ after reserving the same decay. As in the conditional open-row proof of TRACE495 (7), sum segments backwards from any fixed current starting pair; matching segment endpoints may be relaxed for a nonnegative majorant. At most two incomplete ends occur, with polynomially many choices of their lengths. For fixed start set of the complete excursions sum their lengths using (6); each new base stretch costs $2A_H$ by (5), with at most three additional such factors. Summing over all subsets of the $\ell$ edges to majorize the possible starts produces $(1+2 A_H w_N)^\ell$. Since $50\sigma^2<\beta/2000$, there are constants $C<\infty$ and $\rho_1<\rho_2<1$ giving the uniform open row bound for $\ell$ good successors
\[
       \exp[C(\log N)^2]\rho_2^\ell.                              \tag{7}
\]
No unlimited $A_H$ reset or subtraction of signed quantities at excursion boundaries has been made.

At the cyclic cut take at most $N^2$ initial pairs, bound the complementary matrix trace by $N$ times its norm, and keep both terminal equality constraints until dropping them only for the positive majorant. If $q$ specified dates are unrestricted, pay at most $N$ ways at each wildcard, use (7) for the at most $q+1$ good intervals, and pay at most $\binom mq\le m^q$ placements. The total is bounded by $N^3(Nm)^q e^{C(q+1)(\log N)^2}\rho_2^{m-q}$. Sum over $q\le\eta m/(\log N)^2$ with $\eta>0$ small enough compared with $|\log\rho_2|/C$. All polynomial factors are absorbed on the compact Heisenberg band, proving (1).

**What changes at the original pin.** TRACE495 gave a logarithmic threshold with $m/\log N$ exceptions, and TRACE478 a fixed threshold. Here the actual pin cannot be supported on subpower forces even after allowing order $m/(\log N)^2$ unrestricted dates, in a total-variation statement over all complete difference fibers, including all their nontrivial lifts and modular wraps. Additive suppression does not extend to an arbitrary refinement by individual position-path tests. Neither this nor the previously proved geometric compensation inside selected microscopic path records bounds the remaining polynomial-to-macroscopic force sector.
