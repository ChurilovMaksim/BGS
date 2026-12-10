# The actual centered marked contact saturates the clustering factor on short Pell returns

Claim: **BGS-TRACE-379**.

**10 December 2026.** A microscopic bound for the original kicked matrix, not a phase-rounding example. Among its genuine unit-charge centered endpoint weights, local contacts can inflate the diagonal second moment by order $N/r$, the actual occupancy. This shows why logarithmic quantum variance alone cannot remove occupancy from a contact estimate. The positive result below also bounds the *absolute* contact, which is small here. The fixed-coupling interval of dimensions in this note is finite; no statement about the fixed-$\tau$ limit or the truth of BGS is made.

Let $r\ge23$ be odd, $N=u_r=((1+\sqrt2)^r-(1+\sqrt2)^{-r})/2$, and $0<|\tau|N^2\le1$. Write $G_N=\mathrm{Op}_N g$, $M=M_N$, $U=e^{iN\tau G_N}M$, with the original [ordinary midpoint versus modular Weyl convention](fixed_model_symmetry_theorem.md). Let $A=(E_{N,+1}+E_{N,-1})/2$ and $\mu=\int\cos\Phi_\tau$ be [the original endpoint and normalization](physical_full_pair_equivalence_two_primitive_marks_20261209.md). In *any* orthonormal eigenbasis of $U$, put $c_i=\langle i,Ai\rangle-\mu$, with eigenangles $\theta_i$ in turns, and count contacts including the diagonal:
\[
 E=\sum_{\|\theta_i-\theta_j\|\le1/N}|c_i|\,|c_j| .
\]
Then
\[
 \frac{\tau^2}{360000r^2}\le E\le\frac{18000000\tau^2}{r^2},
 \qquad \frac{N}{3.24\cdot10^{12}r}\le
 \frac{E}{\sum_i|c_i|^2}\le\frac {2N}r.                         \tag{1}
\]
At the literal $\tau=10^{-80}$ take every odd $23\le r\le105$. For example $r=105$, $N=7769927470067109254612252866121474934193$, gives enhancement $>2.28\cdot10^{25}$; at prime $r=103$ it exceeds $3.9\cdot10^{24}$. These are *relative* lower bounds; in particular they do not conflict with $E/N=o(1)$. The infinite family in (1) takes shrinking nonzero couplings. The obstruction uses the subprincipal **imaginary** part of the coherent endpoint; it is not asserted unchanged if the quantum observable is replaced by its Hermitian part.

## 1. Sub-spacing clusters are actual spectral subspaces

The [native Pell identities and support computation](uniform_orbit_overlap.md) give $M^r=\rho I$, $|\rho|=1$, and exact phase-free Weyl covariance with $C=((3,2),(4,3))$. For $1\le k<r$, put $d=\gcd(k,r)\le r/3$. The kernels of $C^k-I$ and $C^d-I$ modulo $N$ are equal by Bézout and $C^r=I$. Smith normal form bounds their size by $|\det(C^d-I)|=(\lambda^{d/2}-\lambda^{-d/2})^2$. Taking the trace of conjugation by $M^k$ in the orthogonal Weyl basis then gives $|\operatorname{Tr}M^k|<\lambda^{r/6}$. Discrete Fourier inversion on the rotated $r$-clock bounds each bare multiplicity within $\lambda^{r/6}$ of $N/r$, in particular by $2N/r$, since $N>\lambda^{r/2}/3$ and $\lambda^{r/3}>3r$. For prime $r$, $d=1$ and $|\det(C-I)|=4$ is coprime to odd $N$, so each such trace has modulus one and the upper bound improves to $N/r+1$.

Write $x=N\tau$. The raw coefficients of the kick have $C_0=\sum_n(|\Re g_n|+|\Im g_n|)<2$. Along the entire unitary path $e^{itxG_N}M$, $0\le t\le1$, its norm-distance to $M$ is at most $2|x|$. Normal resolvent stability locates the spectrum within circular turn-distance $\arcsin(|x|)/\pi\le |x|/2$ of the bare spectrum. The closed component arcs have diameter at most $|x|\le1/N$; different arcs are more than $1/N$ apart. Eigenvalues vary continuously as a multiset along the path and cannot change components. Consequently $E=\sum_B(\sum_{i\in B}|c_i|)^2$ for the $r$ physical clusters $B$. In particular
\[
 \frac1r(\sum_i|c_i|)^2\le E\le(2N/r)\sum_i|c_i|^2.             \tag{2}
\]

## 2. A finite-fibre Hessian detects the real return generator

We record the principal finite-fibre error, which is different from the classical quadratic coefficient $1-\mu$. For a real displacement $w$ put $G(w)=\mathrm{Op}_N[g(\cdot+w/N)]$, $G=G(0)$, and $H(w)=-N^2((G(w)+G(-w))/2-G)$. The native Fourier masses satisfy
\[
 C_1=(2\pi)\sum |g_n|_1|n|_1<48,\qquad C_2=(2\pi)^2\sum |g_n|_1|n|_1^2<2050 .
\]
Here $|g_n|_1=|\Re g_n|+|\Im g_n|$; the ordinary and modular coefficient magnitudes agree. With the [physical edge displacements](primitive_edge_normalization.md), take the countable list
\[
 (w,k)=(\lambda^{-l}u,l),\quad(\lambda^{-l}s,-l-1),\qquad l\ge0,
 \quad u=(1/2,-1/(2\sqrt2)),\quad s=-\lambda^{-1}(1/2,1/(2\sqrt2)),\quad \lambda=3+2\sqrt2.
\]
Write $p=\|w\|_\infty$. Then $\sum p<1$, $\sum(1+|k|)p^2<1$, from $\lambda>5$. Define the Hermitian operators $H=\sum M^kH(w)M^{-k}$ and $h=\sum H(w)$. Both have norm at most 1025; for $h$ this also bounds its coefficient $\ell^1$-norm. One has, uniformly in $N$,
\[
 \|A-I+i(\tau/N)H\|\le 10000\tau^2 .                             \tag{3}
\]

To prove (3), each actual factor before conjugating by $U^k$ is $D(w)=e^{ixG(w)}e^{-ixG}$. The first Dyson insertion around $G$ is $ix\int_0^1 e^{itxG}(G(w)-G)e^{-itxG}\,dt$, with remainder at most $x^2\|G(w)-G\|^2/2$ by two Duhamel integrations with unitary exact and reference evolutions. The centered insertion uses $-H(w)/N^2$, of norm at most $C_2p^2/(2N^2)$. Replacing its $G$-conjugates by itself costs at most $x^2\|G\|C_2p^2/(2N^2)$, and replacing its $U^k$-conjugate by its $M^k$-conjugate costs at most $2|k|x^2\|G\|C_2p^2/(2N^2)$. The individual Dyson remainder costs $C_1^2\tau^2p^2/2$. Each $D(\pm w)-I$ has norm at most $C_1|\tau|p$; the error between either full product and $I$ plus the sum of its linear deviations is at most $(C_1|\tau|\sum p)^2/2$ by exact unitary telescoping. Sum these estimates, center the two products, and pass in norm to their physical edge limits. This proves (3) without assuming a perturbative estimate with an unbounded word length.

Let $\mathcal P X=r^{-1}\sum_{j=0}^{r-1}M^j X M^{-j}$, $G^\#=\mathcal P G$, and form the exact Hermitian commuting observable
\[
 B=\frac{\rho^{-1}U^r-(\rho^{-1}U^r)^*}{2i r x}.
\]
All normalized matrix traces below are denoted by $\operatorname{tr}$. The physical product $\rho^{-1}U^r=\prod_{j=0}^{r-1}\exp(ix M^jG M^{-j})$ has first derivative $irG^\#$ at zero, and second derivative norm bounded by $r^2\|G\|^2$ for all real $x$. Thus $\|B-G^\#\|\le2r|x|$, and first-order telescoping also gives $\|B\|\le2$. This exact $B$, diagonal in any eigenbasis of $U$, is essential: a degeneracy-splitting hypothesis or a choice of basis adapted to the bare cat would not suffice.

By invariance $\operatorname{tr}(H G^\#)=\operatorname{tr}(hG^\#)$. In raw modular Weyl coefficients $h_n=g_n N^2\sum_w[1-\cos(2\pi n\cdot w/N)]$. For each $n$, the real part of $g_n$ times the conjugated sum of coefficients in its modular $C$-orbit is positive. Indeed the [native nonoverlap proof, §§4–8](uniform_orbit_overlap.md) excludes every different supported label except the two forward pairs $(1,-1)\mapsto(1,1)$ and its negative, and the reverse pairs. There is no nontrivial return of a supported label to itself within the period. For the special four labels $|g_n|^2=25/4000000$ while the real cross term is $-7/4000000$; all others contribute just $|g_n|^2$. Therefore no cancellation is needed to discard all but $n=(\pm7,0)$, $w=u$. There $g_n=9/20$. Using $1-\cos(2\pi t)\ge8t^2$ for $|t|\le1/2$ gives
\[
 r\operatorname{tr}(H G^\#)\ge 2(9/20)^2\cdot8(7/2)^2=39.69.         \tag{4}
\]
The scalar $\mu$ is real. Hence (3)–(4) and the norm estimate on $B-G^\#$ yield
\[
 \left|\Im\operatorname{tr}[(A-\mu I)B]\right|
 \ge\frac{|\tau|}{N}\left(\frac{39.69}{r}-(2050r+20000)N|\tau|\right)
 \ge\frac{39|\tau|}{Nr}.                                             \tag{5}
\]
For the last inequality $N>500000r^2$ for $r\ge23$: check $u_{23}=318281039$, then use the increasing Pell growth: $u_{r+1}>2u_r$ for $r\ge2$. This is an actual signed covariance, not just a generic upper bound for weights.

## 3. Fourth moments prevent concentration of this covariance on a negligible subset

Normalized Schatten norms are used. The Fourier support of $h$ is in the original 32-label set. Only three of the $r$ periodic correlations of $h$ against its translated copies can be nonzero, at $0,\pm1$, by the same native no-overlap lemma. Each is bounded by $1025^2$; hence
\[
 \|\mathcal P H\|_2=\|\mathcal P h\|_2\le\sqrt3\,1025/\sqrt r .
\]
Diagonal entries of $H$ in an eigenbasis of $U$ are unchanged on averaging the first $r$ exact $U$-conjugates. Their difference from the bare conjugate average in operator norm is at most $2050 r N|\tau|$. Hilbert--Schmidt diagonal contraction, (3), and $1-\mu\le60000\tau^2$ from $|\Phi_\tau|\le200\sqrt3|\tau|$, prove
\[
 \|c\|_{2,\mathrm{av}}\le 3000 |\tau|/(N\sqrt r).                 \tag{6}
\]
Here all vector norms use probability $1/N$ on the labels; the constants just use $N>500000r^2$, $N^2|\tau|\le1$.

The fourth moment of the *bare arithmetic* generator satisfies $\|G^\#\|_4<16/\sqrt r$. Split the $r$ terms into four consecutive intervals of lengths $L\le\lceil r/4\rceil$; each can be conjugated to start at zero. In a product of four transported Weyl factors a nonzero trace requires the four frequency vectors to sum to zero modulo $N$. Each coordinate has magnitude at most $16\lambda^{L-1}$, from $C^j=((a,b),(2b,a))$, $a+b\sqrt2=\lambda^j$. There is **no wrap**: $64\lambda^{r/4}<N$ since $N>\lambda^{r/2}/3$ and $\lambda^{r/4}>192$. Thus the vector equation is integral. On every nonzero supported $(k,l)$, the two real projections $|\sqrt2 k\pm l|$ are between $\sqrt2-1$ and $9\sqrt2+1$, and scale by $\lambda^{\pm j}$. Since $\lambda^3(\sqrt2-1)>3(9\sqrt2+1)$, the two largest time indices differ by at most two, and so do the two smallest: otherwise the largest (respectively smallest) projection cannot cancel. Among ordered quadruples of time indices there are at most $24\cdot9L^2$ possibilities, by choosing the smallest and largest and the two gaps. At each such tuple the sum of absolute mode-product coefficients is at most $C_0^4$; modular Weyl phases have modulus one. This proves $\|\sum_{j<L} M^j G M^{-j}\|_4\le216^{1/4} C_0\sqrt L$. Sum the four Schatten norms, using $\sum\sqrt L\le2\sqrt r$. The previous perturbation bound therefore gives
\[
 \|B\|_4\le17/\sqrt r.                                               \tag{7}
\]

Write $b_i\in\mathbb R$ for the diagonal of $B$. Equations (5)–(7) and Hölder interpolation give
\[
 39|\tau|/(Nr)\le |\operatorname{tr}[(A-\mu I)B]|
 \le \|c\|_{4/3,\mathrm{av}}\|B\|_4
 \le \|c\|_{1,\mathrm{av}}^{1/2}\|c\|_{2,\mathrm{av}}^{1/2}\|B\|_4,
 \quad \|c\|_{1,\mathrm{av}}\ge |\tau|/(600N\sqrt r).
\]
Now (2), (6), and this lower first moment imply both statements of (1). In particular the loss is the full order $N/r$ of the occupancy, not just the large cardinality of a cluster with no proven mass in it.

**Beyond the sub-spacing-cluster regime.** The proof of (3)–(7) actually needs only $0<r^2N|\tau|\le10^{-5}$: substitute this bound into (5) and the errors $[(2050r+70000)N|\tau|]\sqrt r$ in (6) and $2r^{3/2}N|\tau|$ in (7). The intervals about the $r$ bare phases are still separated by more than $1/N$, but can have diameter $|x|>1/N$. Partition each interval into $K=\max(1,\lceil N^2|\tau|\rceil)$ subintervals of length at most $1/N$, assigning shared endpoints consistently. Cauchy over at most $rK$ cells and the unchanged first and second moment estimates show that the two lower bounds in (1) still hold **divided by $K$**; the two upper bounds there remain unchanged. At $\tau=10^{-80}$ this conclusion applies at every odd $23\le r\le183$; for example at $r=151$ the lower bound for relative enhancement is still $>6.49\cdot10^7$. At some larger indices that relative lower bound becomes smaller than the trivial one. No infinite fixed-parameter extension is claimed.

## 4. A fixed high charge can change an actual full Heisenberg band macroscopically at these dimensions

This paragraph **changes the fixed charge**, not the map. At the literal $\tau=10^{-80}$ choose $J=10^{78}$, the already normalized charge from [the high-charge edge coefficient calculation](primitive_edge_normalization.md). Let $A^{(J)}=(E_{N,J}+E_{N,-J})/2$, $\mu_J=\int\cos(J\Phi_\tau)$ and $c_i^{(J)}=\langle i,A^{(J)}i\rangle-\mu_J$. At **all** odd $23\le r\le105$,
\[
 E_{1/N}(c^{(J)})/N>10^{-4}N/r .
\]
Indeed $1-\mu_J>0.0102$: with $b=|J\tau|=1/100$, the native bounds $209.1<\int(\Phi_\tau/\tau)^2<209.2$, $\|\Phi_\tau/\tau\|_\infty<41$, and the quadratic and quartic cosine inequalities give $1-\mu_J\ge b^2(209.1)(1/2-41^2 b^2/24)>0.0102$; also $\mu_J>0.98$. Meanwhile each translated factor at real displacement differs from the original in norm by at most $2C_0N|\tau|$, even if $J/N$ is enormous. At $R=110$ the first $R$ terms at each end cost at most $8RN|\tau|$; the remaining displacements cost $48|J\tau|\lambda^{-R}\sum p$. Since $N\le u_{105}<7.77\cdot10^{39}$ and $\lambda>5$, this gives $\|E_{N,\pm J}-I\|<10^{-37}$. Thus every actual diagonal weight has real part $>0.01$, and (2) applies with these weights. The lower bound exceeds $7.39\cdot10^{33}$ at $r=105$. Even at every odd $107\le r\le183$, use only $R=8$: the endpoint norm error is bounded by $64N|\tau|+48|J\tau|5^{-8}<0.0002$. The subdivided-cell argument gives $E_{1/N}(c^{(J)})/N>10^{-4}N/(rK)$, in particular $>9786$ at $r=183$. Formula (8) below is not asserted throughout this extended range.

This discrepancy is visible on the entire actual Heisenberg band, not just in an auxiliary absolute contact. Let $Y_{m,J}$ be the mean of the two opposite marked traces before squaring (the common J-squared phase is immaterial), and put $\mathcal E_J=N^{-2}\sum_{N<m\le2N}|Y_{m,J}|^2$, $\mathcal E_U=N^{-2}\sum_{N<m\le2N}|\operatorname{Tr}U^m|^2$. Then
\[
 \sqrt{\mathcal E_J}/\mu_J-\sqrt{\mathcal E_U}
       >0.009\sqrt{N/r}.                                               \tag{8}
\]
For the exact centered words at each $m$ split off the first and last 110 factors, again costing at most $8RN|\tau|$. For the middle factors, the explicit stable and unstable translations have total size at most $J\lambda^{-R}(\sum p)/(N(1-\lambda^{-m}))$. Hence for either sign the phased trace differs from $\operatorname{Tr}U^m$ by $<10^{-37}N$, so the unnormalized root energies differ by $<10^{-37}\sqrt N$. For $m=qr$, $M^m$ is scalar. The return product estimate of §2 gives $\|\rho^{-1}U^r-I\|_2\le r|x|(\|G^\#\|_2+2r|x|)$; the [exact native second moment](uniform_orbit_overlap.md) gives $\|G^\#\|_2^2=1650797/(4000000r)$. Telescoping $q$ powers, $\|\rho^{-q}U^m-I\|_2\le 2N^2|\tau|(0.65/\sqrt r+2rN|\tau|)<0.28$ for the whole interval under $N^2|\tau|\le1$, $N>500000r^2$, $r\ge23$. The unitary squared-chord identity implies $|\operatorname{tr}U^m|>1-0.28^2/2$. At least $N/r-1$ such times occur in the band, giving $\sqrt{\mathcal E_U}>0.92\sqrt{N/r}$. These two high-charge readouts are genuinely distinct noncentral data at all these times, since their native denominator grows as $\lambda^{m/2}$ and exceeds $2J$. Combine with the above bounds on $\mu_J$ to prove (8). At $r=105$ this exceeds $7.7\cdot10^{16}$. These large finite effects reflect a fixed classical normalization which the finite fibre cannot yet resolve at such a large charge. They neither contradict fixed-charge quantum ergodicity nor establish a fixed-parameter asymptotic failure. For unit charge the absolute behavior is very different as (1) specifies.

**Reproduction.** The [exact arithmetic replay](../../computations/verification/replay_pell_centered_mark_contact.py) recreates the native 32 raw coefficients, all literal-tower modular support correlations, the guards and the fourth-moment support count at three finite block lengths. With `--matrix` it also independently checks the sign and $O(\tau^2)$ remainder on actual $N=7$ matrices at 190 decimal digits for a five-factor truncation at each end, at both the literal coupling and a stress value. This small matrix is outside the quantified tower; it is a regression, not evidence for the infinite assertion. No matrix of the large dimensions is diagonalized.

The [full-window response calculation](pell_signed_full_band_edge_response.md) evaluates a signed Heisenberg correction, using the same actual observable rather than taking absolute contacts.
