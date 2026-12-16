# Poisson allocation of the physical rotation ramp and a signed nonrotation meeting deficit

**BGS-TRACE-798 (scoped).** The original odd-dimensional zero-character map is \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\). All traces are unnormalized. All configurations below are literal **coordinate words**, not classical periodic orbits; in particular the rotation ramp must not be identified with, or added to, the separately defined classical same-primitive sector.

Let \(x,y\in(\mathbb Z/N)^m\) be rooted cyclic words, \(\mathscr A(x)=\prod_{j\in\mathbb Z_m} U_{x_j x_{j+1}}\), and \(k(x,y)=\#\{j:x_j=y_j\}\). Write \(D^{\mathrm{rot}}_{m,k}\) for the signed subtotal \(\mathscr A(x)\overline{\mathscr A(y)}\) over \(k(x,y)=k\) and \(y\) a cyclic rotation of \(x\), and \(B^{\mathrm{dist}}_{m,\ge1}\) for the subtotal over \(k(x,y)\ge1\) and \(y\) **not** a rotation of \(x\). The rotation weight is nonnegative. These definitions count ordered rooted pairs, not chosen offsets with multiplicity.

## 1. Complete rotation contact law

For fixed \(0<a<b\), uniformly over \(aN\le m\le bN\) and with \(t=m/N\),
\[
 \sum_{k\ge0}\left|D^{\mathrm{rot}}_{m,k}
             -m e^{-t}\frac{t^k}{k!}\right|=O_{a,b}(1).
 \tag{1}
\]
Here and below the constants may depend on the fixed native model. The new issue is the number of **aligned single-site** contacts in a rotation. [FM-021 §§1–4](position_chain_mixing.md) supplies the unrestricted coordinate-rotation ramp \(m+o(1)\) and the two actual hypotheses \(P_{xy}=|U_{xy}|^2\le C/N\), \(\|P-J\|\le \rho<1\) eventually, with \(J_{xy}=1/N\). [The collision crossover](../trace-bridge/collision_crossover.md) treats all unordered chords at \(m\asymp\sqrt N\), not the translated directed edges below at \(m\asymp N\).

Let \(\mu_m(x)=\prod_j P_{x_j x_{j+1}}\) be the unnormalized actual Markov-loop weight, whose mass \(Z_m=\operatorname{Tr}P^m=1+O(N\rho^m)\). For a fixed shift \(d\in\mathbb Z_m\), set \(M_d(x)=\sum_j \mathbf1_{x_j=x_{j+d}}\) and \(G_d(z)=\sum_x\mu_m(x)z^{M_d(x)}\). On coefficient series use \(\|\sum a_k z^k\|_A=\sum|a_k|\), so \(\|(z-1)^r\|_A=2^r\).

**Exact constraints and gap estimates.** For a nonempty selection of \(r\) starts, pin the \(v\) involved dates with \(c\) equality classes. A pinned labelling has exact cyclic weight the product of \(v\) entries of \(P^{g_i}\), where all chronological gaps \(g_i\ge1\), \(\sum_i g_i=m\). This follows by summing the disjoint unpinned intervals, including the cyclic seam. Every \(P^g\) has entries \(\le C/N\) by stochasticity; hence the weight summed over labels satisfying the equalities is at most \(C^v N^{-(v-c)}\), without requiring distinct labels in distinct classes.

More strongly put \(E=P-J\). Every row and column of \(E\) has squared norm \(\le(C-1)/N\), since the squared sum of a stochastic row or column of \(P\) is at most \(C/N\). For \(g\ge2\), use \(P^g-J=E E^{g-2}E\) to get \(|N(P^g-J)_{xy}|\le(C-1)\rho^{g-2}\). Define \(\eta(1)=C\), \(\eta(g)=(C-1)\rho^{g-2}\) for \(g\ge2\); thus \(\eta\in\ell^1\). This entrywise estimate is the same elementary input used in [the coordinate one-anchor theorem](physical_coordinate_unweighted_one_anchor_20261204.md).

**Nondisjoint selections.** Exclude \(d=0\) and, only when \(m\) is even, \(d=m/2\). A subset of the directed translation edges \(j\mapsto j+d\) has path and full-cycle components. All full cycles have at least three edges. For \(r\) edges, \(c\) nonempty components and \(s\) full cycles, \(v=r+c-s\), so the equality rank is \(r-s\). Put \(u=r-c\); each full cycle contributes at least two units to \(u\), hence
\[
 r-s\ \ge\ c+\lceil u/2\rceil .
\]
In the nondisjoint case \(u\ge1\). Count choices by choosing \(c\) distinct canonical anchors (the path head, or the least date in a full cycle), sorting them, choosing the ordered positive lengths with sum \(r\) and the path/cycle flags. This is at most \(\binom mc\binom{r-1}{c-1}2^c\le \binom mc 4^r\). Both the mass of one graph and its independent baseline \(N^{-r}\) are bounded by \(C^{2r} N^{-c-\lceil u/2\rceil}\). The total coefficient-norm cost of these errors, including the \(2^r\) factor, is
\[
 \ll \sum_{c\ge1}\binom mc (8C^2/N)^c
             \sum_{u\ge1}(8C^2)^u N^{-\lceil u/2\rceil}=O_b(N^{-1}).
 \tag{2}
\]
The first series is bounded by \(\exp(8C^2 b)\); the second is \(O(N^{-1})\) by separating odd and even \(u\). In particular cycles of order three are not discarded from the exact expansion.

**Disjoint selections.** The \(2r\) pinned dates are distinct. Replace the \(P^{g_i}\) by \(J\) by telescoping the normalized product, whose factors are bounded by \(C\). The error in the mass of one selection is at most \(C^{2r}N^{-r}\sum_i\eta(g_i)\). To sum the gap weights, dominate the actual gaps by all ordered pairs of distinct pinned endpoints. Pairs from the same selected edge give at most
\[
 r\binom mr(\eta(d)+\eta(m-d)).
\]
For endpoints from different selected edges, fix their two endpoint offsets in \(\{0,d\}\); for each starting date and prescribed nonzero gap there is at most one other starting date. Thus the cross-edge sum is at most \(4m\|\eta\|_1\binom{m-2}{r-2}\), taken as zero at \(r=1\). After multiplying by \(2^r C^{2r}N^{-r}\) and summing in \(r\), factorial domination gives \(O_b(\eta(d)+\eta(m-d)+N^{-1})\), with no time-dependent cutoff. The fixed count \(r=0\) contributes the exact normalization difference \(Z_m-1\).

The identity \(z^{M_d(x)}=\prod_j(1+(z-1)\mathbf1_{x_j=x_{j+d}})\), (2), and the disjoint bound now give
\[
 \|G_d-(1+(z-1)/N)^m\|_A
 \ll_b \eta(d)+\eta(m-d)+N^{-1}+|Z_m-1|
\]
for the allowed shifts. Summing \(\eta\) over shifts costs \(O(1)\). For each of the at most two excluded shifts use instead \(\|G_d-B\|_A\le Z_m+1\) for the binomial probability PGF \(B\): its coefficients and those of \(G_d\) are nonnegative. No growth of a pathological PGF outside the unit circle is estimated. It follows that the multinomial sum over **all** shifts differs in coefficient norm from \(mB\) by \(O_{a,b}(1)\). To replace binomial by Poisson, the one-variable exponential Taylor error in \(A\) is \(O(N^{-2})\), and both one-step probability PGFs have norm one. Telescoping the powers gives \(\|B-\exp(t(z-1))\|_A=O_b(N^{-1})\).

For a primitive coordinate word every offset is a distinct rooted partner. The overcount for all proper-period words is at most \(m^2 N(C/N)^{m/2}\): for a period \(p\mid m\), \(p<m\), the weight is bounded by \(\operatorname{Tr}[(P^{\circ(m/p)})^p]\le N(C/N)^{m-p}\), since the row sums of the entrywise powers are at most \((C/N)^{m/p-1}\). This is negligible on the compact band; the bound also controls the sum over contact classes of the overcount because the rotation weights are nonnegative. This proves (1). It yields an \(O(1/N)\) total-variation error for the rotation-averaged contact law divided by its total mass.

## 2. Canonical no-meeting contribution and exact first-return subtraction

Set \(V=\operatorname{Ad}_{U_N}\) on matrix Hilbert space, \(D\) the orthogonal projection onto coordinate-site diagonal matrices, \(Q=I-D\), \(H=QVQ|_Q\). Then \(\operatorname{Tr}H^m\) is precisely the entire same-date no-meeting trace ([TRACE-762](physical_native_pinned_killed_cone.md)). Its rotation subtotal, and only that subtotal, is \(D^{\mathrm{rot}}_{m,0}=m e^{-m/N}+O(1)\). For the canonical squared tent \(w(t)=16(1-4|t-3/2|)_+^2\),
\[
 N^{-2}\sum_{m\ge1}w(m/N)D^{\mathrm{rot}}_{m,0}
 =2176e^{-5/4}-896e^{-3/2}-2432e^{-7/4}+O(N^{-1}).
 \tag{3}
\]
The main term \(\int t e^{-t}w(t)\,dt\) follows by Riemann summation, and is \(0.891584003297983495\ldots\). For the elementary antiderivative use \(w(t)=256(t-a)^2\) with \(a=5/4\) on the left and \(a=7/4\) on the right: an antiderivative is \(-256e^{-t}[p+p'+p''+p''']\) with \(p=t(t-a)^2\). The three endpoint coefficients give (3); no numerical value is used in the proof. The canonical **distinct-coordinate** no-meeting signed contribution remains wholly unestimated.

In the splitting \(D\oplus Q\) of \(V=\left(\begin{smallmatrix}P&B_0\\C_0&H\end{smallmatrix}\right)\), the established exact first-return transfer is
\[
 \mathfrak F(z)=zP+z^2B_0(I-zH)^{-1}C_0,\quad
 I-\mathfrak F(z) \text{ a Schur complement of } I-zV .
\]
For each fixed \(k\ge1\), the full \(k\)-visit trace is \(\frac{m}{k}[z^m]\operatorname{Tr}\mathfrak F(z)^k\), the formal log determinant identity of [the complementary determinant note, §3](../spectral_research/proofs/research_round7_2026_10_21/r7_return_schur_discriminant_identity.md#3-exact-signed-trace-cycles-at-every-time). Subtract its once-counted rotation subtotal \(m e^{-t}t^k/k!+O(1)\) from (1); the bound is uniform jointly in \(k\) in coefficient \(\ell^1\). In particular the one-first-return trace \([z^m]\operatorname{Tr}\mathfrak F(z)\) has a known rotation piece \(t e^{-t}+O(1/N)\) on positive compact Heisenberg bands. Its remaining nonrotation coefficient is not evaluated pointwise.

## 3. Actual signed deficit for nonrotation **meeting** words

The next bounds concern \(B^{\mathrm{dist}}_{m,\ge1}\), not the distinct no-meeting scalar in §2. Put \(g(z)=-\log\det(I-\mathfrak F(z))\), normalized by \(g(0)=0\). Inside the disk the unitary colligation gives \(\|\mathfrak F(z)\|\le|z|\): for \(u\in D\) set \(h=z(I-zH)^{-1}C_0u\in Q\); then \(zV(u+h)=\mathfrak F(z)u+h\). Thus the analytic principal logarithms of eigenvalues of \(I-\mathfrak F(z)\) have arguments in \((-\pi/2,\pi/2)\), and \(|\Im g(z)|\le N\pi/2\). The coefficients \(g_m=[z^m]g\) are real: \(V,D,Q\) are real on the real Hilbert space of Hermitian matrices, and the exact formal determinant identity is real there. Equivalently swapping the two words conjugates every term and preserves the visit event. In particular
\[
 m g_m=\operatorname{Tr}V^m-\operatorname{Tr}H^m
       =\sum_{k\ge1}D^{\mathrm{rot}}_{m,k}+B^{\mathrm{dist}}_{m,\ge1}.
 \tag{4}
\]

**Abel signed test.** The analytic disk map \(\tanh(g/(2N))\) has modulus at most one. At real \(0<r<1\) its value is real; Schwarz–Pick cancels its derivative factor \(1-\tanh^2(g/(2N))\), giving \(|g'(r)|\le2N/(1-r^2)\). For \(r=e^{-c/N}\) the normalized absolute total meeting trace is therefore bounded by
\[
 N^{-2}|r g'(r)|\le\frac{1}{N\sinh(c/N)}\le\frac1c.
\]
By (1), \(N^{-2}\sum_m e^{-cm/N}\sum_{k\ge1}D^{\mathrm{rot}}_{m,k}\to c^{-2}-(c+1)^{-2}\). Domination at both clock ends follows from the positive ramp upper \(m\operatorname{Tr}P^m\le C m\). Using \(c=1/2\) in (4) proves
\[
 \limsup_N N^{-2}\sum_{m\ge1}e^{-m/(2N)}B^{\mathrm{dist}}_{m,\ge1}
 \ \le\ 2-\frac{32}{9}=-\frac{14}{9}.
 \tag{5}
\]

**One fixed smooth compact post-Heisenberg test.** Choose any fixed nonnegative smooth \(\phi\) of integral one supported in \([-1/8,1/8]\), \(R=5/2\), and
\[
 h=(1-|\cdot|/R)_+*(\phi*\widetilde\phi),\qquad
 w_*(t)=h(t-4)/t \ \ (t>0), \qquad w_*(t)=0\ \ (t\le0).
\]
Here tilde means reflection. This is one fixed nonnegative smooth weight supported in \([5/4,27/4]\), not the canonical tent. We have \(\int h=R\), \(h(0)\le1\), and \(h=u*\widetilde u\) with \(u=R^{-1/2}\mathbf1_{[-R/2,R/2]}*\phi\). Consequently \(K_N(\theta)=\sum_n h(n/N)e(n\theta)\ge0\) pointwise: it is \(\int_0^{1/N}|\sum_j u(x+j/N)e(j\theta)|^2 dx\), by expanding and joining the translated intervals. Its bandwidth is at most \(11N/4\) and mean \(h(0)\). The sine test is exactly
\[
 \sum_{m\ge1}m w_*(m/N)\sin(2\pi m\theta)
       =N K_N(\theta)\sin(8\pi N\theta).
\]
All nonconstant Fourier modes of \(|\sin(8\pi N\theta)|\) are multiples of \(8N\), outside the kernel's bandwidth. Thus its product integral with \(K_N\) is exactly \(2h(0)/\pi\). Pairing \(\Im g(re(\theta))\) with that sine polynomial gives half of \(\sum m w_*(m/N)r^m g_m\). The strip bound on \(\Im g\) and \(r\uparrow1\) (finite coefficient list) bound the absolute normalized total in (4) by \(2h(0)\le2\).

On the other hand the rotation-meeting part tends to \(\int h(t-4)(1-e^{-t})\,dt\), by (1). The Laplace transform of the triangle is \((e^R+e^{-R}-2)/R\le e^R/R\), and that of the smoothing probability at argument \(-1\) is at most \(e^{1/4}\). Hence
\[
 \int h(t-4)e^{-t}\,dt\le R^{-1}e^{-5/4}<2/15,
 \qquad \int h(t-4)(1-e^{-t})\,dt>71/30.
\]
Here \(e^{5/4}>3\) already follows from three positive Taylor terms. Subtraction from (4) proves the strict, genuinely signed original-map bound
\[
 \limsup_N N^{-2}\sum_{m\ge1}w_*(m/N) B^{\mathrm{dist}}_{m,\ge1}
 \ <\ -11/30 .
 \tag{6}
\]
There is no phase/dimension average, modified quantum map, or positivity assumption on the nonrotation sector in (5)–(6). The cancellation is among genuine coordinate words having at least one aligned equal site. Neither the sign of the genuine **no-meeting distinct-cycle remainder** nor the full canonical band or its CUE comparison follows. The rotations in (1)–(6) have not been identified with a geometric stationary-orbit decomposition.


[Verification scope](../../evidence/research/20261216_native_rotation_meeting/README.md).
