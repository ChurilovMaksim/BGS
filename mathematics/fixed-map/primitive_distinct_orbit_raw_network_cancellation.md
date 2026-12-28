# Primitive distinct-orbit deletion in actual all-clock signed constraint networks

**Registry:** BGS-TRACE-1898. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Fifth-wave actual marked theorem; companion to the fourth-wave common-sum and two-basis raw W6 network theorems (TRACE1897).** The new step is an exponential estimate for every noncollapsed pair of orbit-coincident root slots, even in a dense graph, without estimating the absolute sum of the unmerged roots. It permits exact primitive geometric-orbit exclusion at the *raw* microscopic normalization. No additional origin, kick average, sign independence or replacement phase ensemble is used. It is not a reduction of the full unmarked factorial trace sum to these networks.

## 1. Statement and native inputs

Use the literal odd \(N=41^n\) map, fixed \(\tau=10^{-80}\), native W6 root amplitudes in the common invariant-character convention, and a fixed compact time band \(a_0N\le m\le b_0N\), \(0<a_0<b_0\le5\). Write \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), and
\[
 G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2),\quad D_m=|G_m|=\lambda^m+\lambda^{-m}-2.
\]
Let \(P_m\subset G_m\) be the genuine least-period-\(m\) roots. Set the actual primitive W6 amplitude \(b_m(x)=0\) outside \(P_m\). Its unnormalized finite Fourier transform, counting norms, and unchanged positive modulus satisfy the maintained fourth-wave inputs
\[
 \sup_{\chi\in\widehat G_m}|\widehat b_m(\chi)|\le N+C,\qquad
 \sum_{G_m}|b_m|^2\le C,\qquad
 \max_{G_m}|b_m|\le C e^{-(H-\kappa)m/2},\quad \kappa=3\cdot10^{10}\tau<H/2. \tag{1}
\]
The same bounds hold after conjugation. Here TRACE625 and TRACE1249 give the full-character cap; TRACE1208/1249/1312 give the pressure/modulus and quadratic bounds; TRACE1132 gives the absolute imprimitive \(O(1)\) restriction error. These are actual amplitudes, not independent samples. Genuine primitive roots are necessary below for unique rerooting.

Take a fixed integer matrix \(C_0\) of size \(r\times s\), no zero column, with two disjoint unimodular \(r\)-column minors \(B_1,B_2\). For independent positive clocks \(\boldsymbol m=(m_1,\ldots,m_s)\) in the band, put \(G=G_M\), \(M=\operatorname{lcm}_v m_v\). Choose \(f_v=b_{m_v}\) or its conjugate, and arbitrary fixed affine offset \(\eta=\eta(N,\boldsymbol m)\in G^r\). Let
\[
 A(\boldsymbol m)=\sum_{\substack{x_v\in P_{m_v}\\ C_0x=\eta}}\prod_vf_v(x_v),\qquad
 A_{\rm dist}(\boldsymbol m)=\sum_{\substack{x_v\in P_{m_v}\\ C_0x=\eta\\ \text{all geometric }L\text{-orbits distinct}}}\prod_v f_v(x_v). \tag{2}
\]
Signs and offsets may vary arbitrarily with the clock tuple. Then
\[
 \boxed{N^{-s}\sum_{\boldsymbol m}|A_{\rm dist}(\boldsymbol m)-A(\boldsymbol m)|
 \le C\bigl(N^{\lfloor s/2\rfloor-2r}+N^{K}e^{-cN}\bigr)}. \tag{3}
\]
Here \(c>0,K<\infty\) are constants depending only on the fixed matrix, order, band and native input; in fact one may take \(K=2s\) by the crude counting below. Combining with the fourth-wave raw theorem gives exactly the same vanishing regime \(\lfloor s/2\rfloor<2r\) for \(A_{\rm dist}\). This includes the two-slot common-sum star with \(r_{\rm shores}\ge3\), and all paired connected loopless incidence networks with \(e<2(v-1)\) including trees and graphs with bridges. All bounds take the absolute value **after** exact root summation at each clock tuple. A bounded Fourier weight or restriction to physically sum-zero frequencies is allowed. A list of \(K_N\) offset vectors costs at most \(K_N\) by summing the actual scores.

We prove the stronger partition-specific estimate in (10), and identify the only elementary fused pairs that evade exponential suppression. The argument in §§2–3 needs no two-basis assumption: the latter is only used to bound the remaining exactly diagonal sectors in §4.

## 2. Exact orbit partition expansion

For a partition \(\pi\) of the labeled slots \(\{1,\ldots,s\}\), let \(A_\pi\) be the score (2) constrained to all slots of each block lying on the same geometric orbit, with no restriction between blocks. Then
\[
 A_{\rm dist}=\sum_{\pi}\mu(\hat 0,\pi) A_\pi,
 \qquad \mu(\hat 0,\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!. \tag{4}
\]
Indeed for any tuple its actual coincidence partition is \(\sigma\) and the multiplier is \(\sum_{\pi\le\sigma}\mu(\hat0,\pi)=1_{\sigma=\hat0}\), the exact finite partition-lattice Möbius identity. This is at least-equality fusion, NOT an assertion that the block representatives have distinct orbits. Incompatible clock assignments vanish: least periods are equal within any block. For a clock-compatible block \(B\), fix its least labeled anchor \(a\), one root \(y_B=x_a\in P_{m_B}\), and shifts \(t_a=0\), \(0\le t_v<m_B\) with \(x_v=L^{t_v}y_B\). These shifts are unique because the anchor is primitive. Thus \(A_\pi\) is the exact sum over at most \((b_0N)^{s-|\pi|}\) shift choices of the signed fused score
\[
 S_{\pi,t}=\sum_{\substack{y_B\in G_{m_B}\\ \sum_B F_B y_B=\eta}}\prod_B g_B(y_B),\quad
 F_B y=\sum_{v\in B} c_v L^{t_v}y,\quad
 g_B(y)=\prod_{v\in B} f_v(L^{t_v}y), \tag{5}
\]
where \(c_v\) is the integer column \(v\) of \(C_0\), and \(F_B:G_{m_B}\to G^r\) is an honest integer toral map. The primitive support of the factors imposes the intended restriction. No missing or extra multiplicity is hidden in (5).

Fourier inversion on \(G^r\) gives
\[
 S_{\pi,t}=\mathbb E_{\gamma\in\widehat G^r}[\omega_\eta(\gamma)\prod_B \widehat g_B(F_B^*\gamma)], \tag{6}
\]
with \(|\omega_\eta|=1\) and \(F_B^*\gamma=\gamma\circ F_B\) restricted to \(G_{m_B}\). This is the probability-normalized character average; the root sum retains counting normalization. For any finite group homomorphism \(F:K\to G^r\) and complex \(g:K\to\mathbb C\), independent uniform dual characters give the exact pushforward Parseval identity
\[
 \mathbb E_{\gamma\in\widehat G^r}|\widehat g(F^*\gamma)|^2
 =\sum_{z\in G^r}\Big|\sum_{y\in F^{-1}(z)}g(y)\Big|^2
 \le |\ker F|\,\|g\|_2^2. \tag{7}
\]
The equality is just character orthogonality and the inequality is Cauchy on the genuine fibres, all of size \(|\ker F|\) when nonempty. The map need not be injective, splitting or unimodular. This step survives arbitrary shared characters with other blocks because we will take a supremum on those factors; independence of the factors is never inferred.

## 3. Exponential deletion of every triple and every noncollapsed pair

For \(k=|B|\ge2\), \(L\) is a permutation of \(G_{m_B}\) preserving primitive root support, and (1) gives
\[
 \|g_B\|_1\le C_k e^{-(k-2)(H-\kappa)m_B/2},\qquad
 \|g_B\|_2^2\le C_k e^{-(k-1)(H-\kappa)m_B}. \tag{8}
\]
For the first inequality use Cauchy on any two original factors and sup on the rest; for the second take the energy of one factor and squared sup on the rest. Hence triples or larger blocks have exponentially small transform supremum. A pair has bounded transform supremum and exponentially small root \(L^2\). For singleton blocks use the actual cap \(N+C\).

For a pair \(B=\{a,v\}\) with shift \(t\), \(F_B y=c_a y+c_vL^t y\). If \(t\ne0\pmod m\), replace it by the integer representative \(d\) with \(|d|\le m/2\), preserving the same toral map on \(G_m\). Choose a row with at least one of the corresponding integer coefficients \(a',b'\) nonzero. The integer \(2\times2\) matrix \(T=a'I+b'L^d\) has determinant
\[
 \det T=a'^2+b'^2+a'b'(\lambda^d+\lambda^{-d}).
\]
For nonzero \(d\), \(\lambda^d\) is irrational: its quadratic conjugate is \(\lambda^{-d}\ne\lambda^d\), so rationality is impossible. Thus neither eigenvalue \(a'+b'\lambda^{\pm d}\) can vanish unless both coefficients vanish. If \(d=0\), choose a row with \(a'+b'\ne0\), which exists precisely when \(c_a+c_v\ne0\). In all these cases \(T\) has nonzero integer determinant and
\[
 |\ker F_B|\le |\ker(T:\mathbb T^2\to\mathbb T^2)|=|\det T|
 \le C_{C_0} e^{H m/2}.
\]
Here \(L\in SL_2(\mathbb Z)\) implies its negative powers remain integral. Apply (7),(8) to obtain the uniform estimate
\[
 \mathbb E_{\gamma}|\widehat g_B(F_B^*\gamma)|\le
 \sqrt{\mathbb E_{\gamma}|\widehat g_B(F_B^*\gamma)|^2}
 \le C e^{-\frac12(H/2-\kappa)m}. \tag{9}
\]
The only untreated case is the **exact collapsed pair** \(d=0,c_a=-c_v\), whose entire fused column is zero and whose transform is exactly the scalar \(\sum_{x\in P_m} f_a(x) f_v(x)\). We do not treat it by (9). In particular opposite-sign amplitudes on opposite columns with the same root give the actual positive energy; the raw fixed-clock scalar is not small merely because it was a coincidence. The matrix determinant argument is a physical toral mechanism replacing that unjustified inference. The use of a shortest representative is essential for the uniform exponential gain over *every* nonzero lag; no exceptional large lag remains.

Using the singleton sup cap, all paired sup bounds and triple sup bounds in (6), if a specified shift pattern includes one triple or one noncollapsed pair, its signed score has absolute value at most \(C N^s e^{-cN}\). For each clock tuple summing all such shift choices costs at most \(C N^{s-|\pi|}\le C N^s\). The total number of clock tuples is at most \(C N^s\); after the normalization \(N^{-s}\), the contribution of these terms is bounded by \(C N^{2s}e^{-cN}\). This deliberately loose polynomial is immaterial. The exponential bound used actual signed summation and full-character transport on the *other* unmerged slots, not their enormous root counting \(L^1\) norm. It is valid for arbitrary fixed nonzero integer columns, without any rank condition.

## 4. Remaining collapsed diagonals and preservation of the raw power

Any remaining nonsingleton partition consists only of singleton blocks and \(p\ge1\) pairs, each exactly opposite column and shift zero. There is only one possible surviving shift pattern, not \(m^p\). Set \(u=s-2p\), let \(J\) be the singleton slots, and let
\[
 B'_\nu=B_\nu\cap J,\qquad g=|B'_1|+|B'_2|\ge\max(0,2r-2p).
\]
Now (5) factors into the product of the \(p\) bounded diagonal scalars and the exact affine network with the \(u\) original singleton columns, every one still nonzero. Offsets may depend arbitrarily on pair clocks, but the constraint itself no longer contains any pair variable. Fourier inversion may still be taken over the full ambient \(G^r\). On each partial basis \(B'_\nu\) the effective characters are independent uniform on \(\widehat G\): they are literally a subset of the original full unimodular basis coordinate map. Restriction to each singleton root subgroup remains uniform. Cauchy between the two partial-basis products gives bound \(C N^{u-g}\), with the empty product interpreted as one. In particular no basis of the reduced network need span all of the original constraints. An improved factor with both \(L^2\) and Fourier sup exponentially small improves this estimate regardless of its basis membership.

For \(u\ge2\) choose \(\delta=a_0(H-\kappa)/(4H(u-1))\) and make the period graph **only on singleton slots**, linking a pair when their gcd is at least \(\delta N\). If singleton \(v\) is isolated, choose a row with nonzero coefficient \(c\) on it. Apply \(B=\prod_{j\in J\setminus\{v\}}(L^{m_j}-I)\) to that affine row, killing every other (singleton) root. On \(G_{m_v}\) replace its factors by \(L^{\gcd(m_j,m_v)}-I\) using the integer polynomial Euclidean identity \(t^{\gcd(a,b)}-1=P(t)(t^a-1)+Q(t)(t^b-1)\). The resulting nondegenerate endomorphism \(c\prod_{j\ne v}(L^{\gcd(m_j,m_v)}-I)\) sends every feasible \(x_v\) to one fixed toral value. Its kernel size is at most \(|c|^2e^{H(u-1)\delta N}\). By (1) restricting the root amplitude to this one affine fibre therefore leaves \(S_{\pi,t}\) unchanged and reduces its \(L^1\), hence both its \(L^2\) and Fourier sup, to \(C e^{-a_0(H-\kappa)N/4}\). This construction never includes the pair clocks in the gcd product. Otherwise the singleton period graph has components of size at least two; a spanning tree in each shows that there are at most \(C N^{\lfloor u/2\rfloor}\) locked tuples, since each edge imposes a rational period ratio of bounded numerator and denominator. For \(u=1\), use the same isolation proof with empty endomorphism product (the equation \(cx=\eta_i\) pins at most \(|c|^2\) roots), so every tuple is exponentially small. For \(u=0\), the singleton score is simply \(1_{\eta=0}\), and count the empty tuple as one. In all cases there are at most \(C N^p\) independent choices of pair clocks. Including the diagonal coefficients bounded by (8), we get the sharper partition-specific bound
\[
 N^{-s}\sum_{\boldsymbol m}|A_\pi(\boldsymbol m)|
 \le C\left(N^{\lfloor u/2\rfloor-p-g}+N^{2s}e^{-cN}\right). \tag{10}
\]
The power on the right is needed only if every nonsingleton block is a pair whose two columns are opposite; otherwise the entire partition has exponential estimate from §3. Since \(g\ge2r-2p\), its exponent is at most \(\lfloor u/2\rfloor+p-2r=\lfloor s/2\rfloor-2r\). This proves (3) after the finite Möbius sum in (4). The result on \(A_{\rm dist}\) now follows from the existing unfolded two-basis theorem and the triangle inequality. The common-sum star is the particular integer matrix of its shore equations with two unimodular bases obtained by taking either of the two slot copies on each nonreference shore. Paired incidence networks have the two original spanning-tree bases as in TRACE1897. The actual factorial bridge admits the same bounded weights and zero-sum-clock restrictions because (3) is already a sum of absolute values over the whole band.

## 5. Genuine persistent diagonal, and remaining frontier

The collapsed exception cannot be removed at fixed clock by any general exponential statement. For example take a two-slot one-row matrix \((1,-1)\) at equal clock \(m\), zero offset and opposite-sign amplitudes. The unexcluded score is \(\sum_{x\in P_m}|b_m(x)|^2\); the primitive distinct score is exactly zero because equality of toral roots is required. This is a genuine physical root diagonal, not an artificial phase model. Its scalar is in fact \(1+O(e^{-c m})\): the full rooted diagonal is \(1+O(e^{-c m})\) by TRACE1249, and the imprimitive square mass is at most the full-root modulus cap from (1) times the absolute imprimitive \(O(1)\) bound (see also TRACE1868, `literal-primitive-log-and-clark-transfer.md`, §1). The collapsed contraction survives at the per-clock raw normalization even though after the independently chosen clock sum it gains one inverse power of N from clock identification. The same exceptional matching on a paired graph can create products of such diagonal scalars. No claim that every nontrivial coincidence term is exponentially small is made; the remaining power in (10) is explicit, and the dense graph regime \(\lfloor s/2\rfloor\ge2r\) is not generically settled by (3). A lower bound on the positive diagonal is not used in cancellation or in any of the estimates above.

This completes a true primitive distinct-geometric-orbit version of the marked raw two-basis estimate. No assertion identifies all physical nontrivial connected terms with fixed additive matrices of this kind. The full unmarked interference, non-network relations and arbitrary dense graphs beyond the stated power condition remain open. All group, determinant, partition and norm steps are exact and finite. External input is exactly the maintained native W6 bounds and the previously checked arithmetic isolation and partial-basis argument, restated here to specify their scope.
