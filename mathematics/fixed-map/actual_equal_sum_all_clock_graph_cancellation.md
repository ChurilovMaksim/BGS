# Actual high-order equal-sum W6 graph cancellation at independently chosen Heisenberg clocks

**Registry:** BGS-TRACE-1897. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Fourth-wave actual native theorem.** Fix the literal map, coupling \(\tau=10^{-80}\), zero characteristic at odd \(N=41^n\). This result deletes a new marked all-order signed primitive-root sector at raw microscopic normalization, not merely a positive normalized probability. A second result gives genuine high-frequency joint angular equidistribution conditioned on the exact equal-sum graph of periodic roots. Neither result evaluates the full unmarked factorial trace sum, the full canonical pair scalar, or Sine₂. The only averaging in the signed sums is the original trace-to-local-statistics frequency sum; no new spectral ensemble is assumed.

## 1. Exact native interface

Let \(L\) be the bare linear structural toral map of the given root formula (\(S^{-1}\) in physical convention), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), \(D_m=|G_m|=\lambda^m+\lambda^{-m}-2\le e^{Hm}\). Fix a compact macroscopic band \(a_0N\le m\le b_0N\) with \(0<a_0<b_0<\infty\), \(b_0\le5\). The precise constants below are uniform in this band, for fixed graph order. Write \(b_m(x)\) for the actual complex full-root W6 amplitude on \(G_m\), in the common invariant-character convention, optionally restrict it to the genuine least-period-m root set \(P_m\) by setting it zero off \(P_m\). Its sum is the actual signed trace (up to the common unit scalar of the root formula); negative clocks use conjugates. For arbitrary full-root characters use the exact finite transform
\[
 \widehat b_m(\chi)=\sum_{x\in G_m}b_m(x)\overline{\chi(x)}.
\]
We use the following maintained native inputs:
\[
 |\widehat b_m(\chi)|\le N,\qquad
 \sum_{G_m}|b_m|^2\le C,\qquad
 |b_m(x)|\le C e^{-(H-\kappa)m/2},\qquad \kappa=3\cdot10^{10}\tau.       \tag{I}
\]
The full scalar cap is over **all** invariant Bloch characters, not just the physical zero one (TRACE1249 and the integer-dimension all-character W6 proof of TRACE625). The same cap on the primitive-root restriction is \(N+C\), by the uniform \(O(1)\) absolute imprimitive-root total (the pressure-zero repeat bound of TRACE1132 and its W6 companion cited in TRACE1881 and TRACE1887). The full-root quadratic diagonal and two-sided pressure modulus estimates are the maintained TRACE1208/1249/1312 root bounds. Primitive restriction can only decrease each positive square and upper modulus. On the primitive set the lower bound is \(c e^{-(H+\kappa)m/2}\). These are actual root arrays, never independently rephased.

For the angular theorem let \(w_m(x)=|b_m(x)|\) on the chosen root set, \(\zeta_m=b_m/w_m\) on its nonzero support, and \(Z_m=\sum w_m\). The total convention is the genuine absolute half-density pressure of TRACE1888: \(P=P_L(-\phi/2)>0\) and \(Z_m\asymp e^{Pm}\), with the same estimate after primitive restriction. For the elementary bounds below the letter \(P\) denotes this pressure, not the set \(P_m\). In particular \(P\ge(H-\kappa)/2\) by the root modulus floor. For the true integer harmonics put
\[
 b_{m,h}(x)=w_m(x)\zeta_m(x)^h,\qquad h\in\mathbb Z.
\]
The exact real-Planck Wiener harmonic transfer TRACE625 (W1),(W2) gives on this physical band, simultaneously over **every** full character,
\[
 |\widehat b_{m,h}(\chi)|\le C (1+|h|)N\,e^{C'|h|}
       \quad(h\ne0),\qquad 
 |\widehat b_{m,h}(\chi)|\le Z_m\quad\text{for all }h.             \tag{II}
\]
For \(h=\pm1\), use the sharper \(N+C\) primitive cap (N if full). Negative harmonics use conjugation and inverse character. Removing imprimitive endpoints costs at most their unchanged \(O(1)\) absolute amplitude for every h, hence does not affect (II). All norms here use the unnormalized transform with probability normalization of dual averages:
\[
 \mathbb E_{\chi\in\widehat G_m}|\widehat b_{m,h}(\chi)|^2
       =\sum_{G_m}|b_m|^2\le C.                                  \tag{III}
\]
No assumption of independent primitive phases or Haar quantum matrix entries appears.

## 2. Finite star-character inequality, including unequal periods

Let \(r\ge2\) be the number of shores (groups of root slots). Each shore has \(k\ge2\) root slots. Choose any periods \(m_{ij}\), \(1\le i\le r,\ 1\le j\le k\), in the above band; they can be independently chosen or repeated. Put \(M=\operatorname{lcm}_{ij}m_{ij}\) and \(G=G_M\). All \(G_{m_{ij}}\) are subgroups of G, because \(L^{m_i}x=x\) implies \(L^M x=x\). Let \(f_{ij}\) be any complex amplitude on its subgroup (full or primitive-restricted), extended by zero to G. Let \(\eta_i\in G\) be arbitrary offsets, with \(\eta_r=0\). Define the affine equal-sum score
\[
 S_\eta(f)=\sum_{\substack{x_{ij}\in G_{m_{ij}}\\
          \sum_j x_{ij}=\sum_j x_{rj}+\eta_i,\ i<r}}
                         \prod_{i,j}f_{ij}(x_{ij}).
\]
Using \(r-1\) independent uniform characters \(\chi_i\) of G for the equality constraints, with \(\gamma_i=\chi_i\) for \(i<r\) and \(\gamma_r=(\prod_{i<r}\chi_i)^{-1}\), this satisfies the exact star formula
\[
 S_\eta(f)=
 \mathbb E_{\chi_1,\ldots,\chi_{r-1}}
       \left[\,\omega_\eta(\chi)\prod_{i,j}
       \widehat f_{ij}(\gamma_i|_{G_{m_{ij}}})\right],            \tag{4}
\]
where \(\omega_\eta=\prod_{i<r}\chi_i(\eta_i)\) has modulus one. Signs in (4) correspond to the displayed conjugated transform. This follows by the exact delta identity \(\delta_{y,0}=\mathbb E_\chi\overline{\chi(y)}\). Crucially, after **omitting any one shore** \(i_0\), the remaining \(r-1\) effective characters \(\gamma_i\) are independent uniform on \(\widehat G\): their missing coordinate is uniquely determined by the product-one relation, so the change of free coordinates is a bijection of finite products. A uniform character on G restricts to a uniform character on each subgroup (restriction is surjective, by elementary finite abelian character extension; all fibres have equal size). Two slots on one shore need not have independent restrictions, and we never assert such independence.

For each nonomitted shore \(i\) choose two distinct slot indices \(a_i,b_i\). Take supremum bounds \(B_{ij}\ge\|\widehat f_{ij}\|_\infty\) for all unchosen slots, including every slot of omitted shore. Let \(L_{ij}=(\sum|f_{ij}|^2)^{1/2}\). Cauchy–Schwarz in the single uniform \(\gamma_i\) at each nonomitted shore, and independence **between** these characters, give
\[
 |S_\eta(f)|\le
       \prod_{i\ne i_0} L_{i a_i}L_{i b_i}
       \prod_{(i,j)\ {\rm unchosen}} B_{ij}.                     \tag{5}
\]
This holds for every offset, no comparison between grids or discarded coupling of the restrictions. It is an exact finite multilinear estimate and charges precisely two L² slots per nonomitted shore. In particular with two slots per shore, taking \(f_{ij}=b_{m_{ij}}\) or its conjugate (and primitive restriction if desired) and (I) gives
\[
                         |S_\eta(f)|\le C_r(N+C)^2              \tag{6}
\]
**independent of how many shores there are and of the lcm of their clocks**. Carrier size factors cancel by the probability normalization (III). Real atom multiplicity in root sets is not identified with a quantum spectral label multiplicity. For signed primitive sectors, root slots may coincide or lie in the same primitive orbit; (4)-(6) hold for this actual rooted selection without an unproved removal of coincidences.

## 3. Actual all-clock raw signed cancellation by gcd isolation

Set \(k=2\), \(r\ge3\) fixed, \(d=2r\). For every choice of \(d\) independently chosen positive macroscopic clocks \(m_{ij}\in[a_0N,b_0N]\), signs \(\epsilon_{ij}\in\{+1,-1\}\), and one offset vector \(\eta=\eta(N,\mathbf m)\) as above, let \(A_N(\mathbf m,\epsilon,\eta)=S_\eta(f)\) with \(f_{ij}=b_{m_{ij}}\) for sign +, \(\overline{b_{m_{ij}}}\) for sign -. Either full or genuinely primitive-restricted roots may be used, even separately at each slot. This is a precisely specified **marked part** of the products of actual W6 trace sums; no independent time evolution is imposed.

Then
\[
 \boxed{
 N^{-2r}\sum_{\mathbf m\in[a_0N,b_0N]^{2r}\cap\mathbb Z^{2r}}
    |A_N(\mathbf m,\epsilon,\eta(N,\mathbf m))|
     = O_{r,a_0,b_0}(N^{2-r})+O_{r,a_0,b_0}(N e^{-c N})
     \longrightarrow0.}                                       \tag{7}
\]
This is an unconditional raw signed bound, summed in absolute value **after** exact root summation at each individual clock tuple (not an absolute sum over roots). Signs may vary with the tuple; since their number is fixed to \(2^{2r}\), summing every sign choice preserves the same order. Arbitrary further bounded clock weights and restriction to the physical zero-sum signed frequency hyperplane cannot invalidate it. If for each tuple the offset condition is a disjoint union of \(K_N\) different offset vectors, its score is the sum of those scores, with right side multiplied by \(K_N\) as long as \(K_N=o(N^{r-2})\); this last claim is for an actual list of offsets, not any uncounted continuous aperture.

**Exact arithmetic isolation.** Regard the d slots as vertices, with all periods positive (negative trace times already use conjugation). Put an edge between two slots if \(\gcd(m_u,m_v)\ge\delta N\), for the fixed positive
\[
 \delta=\frac{a_0(H-\kappa)}{4H(d-1)} .
\]
Suppose slot v is isolated. The affine balance constraint relating its shore to one other shore expresses \(x_v\) as a signed sum of roots different from itself plus one fixed offset. This holds also on the reference last shore by using any of the other equalities. Therefore the integer toral endomorphism \(B_v=\prod_{u\ne v}(L^{m_u}-I)\) kills all the other roots in that equation; it sends \(x_v\) to a fixed right-hand side determined by offsets, possibly after reversing signs.

For each pair \(m_v,m_u\) the elementary polynomial Euclidean algorithm in \(\mathbb Z[t]\) gives
\[
 t^{\gcd(m_v,m_u)}-1
     =P_{vu}(t)(t^{m_v}-1)+Q_{vu}(t)(t^{m_u}-1)                \tag{8}
\]
with integer polynomials. To justify (8), subtract \(t^{a-b}(t^b-1)\) from \(t^a-1\) when a>b, and repeat the positive-degree Euclidean algorithm until the gcd appears. This works also for identical periods. Since \(x_v\) is killed by \(L^{m_v}-I\), multiplying the resulting identities on that root gives
\[
 B'_v x_v =\left(\prod_{u\ne v}Q_{vu}(L)\right)B_v x_v,\qquad
 B'_v=\prod_{u\ne v}(L^{\gcd(m_u,m_v)}-I).
\]
The right-hand side is fixed, independent of all other roots. Indeed expand the polynomial product; every term containing \(L^{m_v}-I\) annihilates \(x_v\), and all factors commute. Hence every contributing \(x_v\) belongs to one affine fibre of the toral endomorphism \(B'_v\). This fibre, if nonempty, is a coset of its kernel. The matrix is an invertible real integer matrix because L is hyperbolic, and its toral kernel size is exactly the absolute determinant. Therefore the number of possible labels at slot v is at most
\[
 |\det B'_v|=\prod_{u\ne v} D_{\gcd(m_u,m_v)}
       \le \exp\left(H\sum_{u\ne v}\gcd(m_u,m_v)\right)
       \le e^{H(d-1)\delta N}.                                 \tag{9}
\]
Intersecting the affine fibre with \(G_{m_v}\) or its primitive subset only decreases this count. Neither the lcm size nor an unproved coprimality rule for torus fixed groups is used. In particular repeated periods do not cause failure of (8)-(9); they simply cannot be isolated with the chosen small threshold.

Restrict amplitude \(f_v\) to precisely this affine fibre; the selected signed score is unchanged, and (I),(9) now give
\[
 \|\widehat f_v^{\,{\rm restricted}}\|_\infty
 \le\|f_v^{\,{\rm restricted}}\|_1
 \le C e^{H(d-1)\delta N-(H-\kappa)m_v/2}
 \le C e^{-a_0(H-\kappa)N/4}.
\]
In (5) omit the shore containing v. The two remaining sup factors consist of this exponentially small one and its companion of bound \(N+C\). All other slots are controlled by their actual L² energy. This gives
\[
 |A_N(\mathbf m,\epsilon,\eta)|\le C_r N e^{-cN}
\]
uniformly on **every** isolated-period tuple and every compatible offset. No assumption of cancellation in the small fibre is made.

**Locked component counting.** If the gcd graph has no isolated vertex, each connected component contains at least two slots, so there are at most r components. Each edge means \(m_u/m_v=p/q\) with positive integers \(p,q\le b_0/\delta\), a finite list independent of N. For each fixed labeled graph, take a spanning tree in each component and choose the edge ratios from this finite list. Once a single integer period in the band is chosen at the root of each component, every other period is determined by the tree ratios (noninteger or inconsistent choices can simply be discarded). There are \(O_r(N^r)\) such tuples, allowing repeated clocks and even multiple nontrivial components. There are finitely many labeled graphs and spanning choices at fixed d. On this locked set use (6), on its \(O(N^{2r})\) complement use the exponential isolation estimate, giving (7).

**Placement in actual factorial trace comparison.** The trace-to-local-statistics bridge TRACE001/002/003 expresses a translation-invariant order \(d=2r\) factorial test by the zero-sum frequencies \(\sum_{u=1}^{d} n_u=0\), with prefactor \(N^{-d}\) times a Fourier test \(\widehat\varphi(n_1/N,\ldots,n_{d-1}/N)\) and the set-partition Möbius combination of trace products. In its singleton-partition product with every \(|n_u|\in[a_0N,b_0N]\), write each actual \(\operatorname{Tr}U^{n_u}\) as its exact signed W6 rooted sum, with the appropriate harmless common scalar. Partition the \(2r\) resulting root slots into two-slot shores; selecting those roots whose toral sums on all r shores agree (or satisfy the specified offsets) selects an actual finite part of that product. For any bounded Fourier test in this compact band, its full normalized contribution is \(o(1)\) by (7), even without using the zero-sum time restriction. This remains true for any finite linear combination of such marked sectors. The same estimate can be used after other exact decompositions that produce the specified constraint and clock normalization. It is not claimed that every *connected* cumulant diagram has these constraints, or that its complement or the pair \(r=2\) is controlled. In particular the unmarked signed product generally contains all root choices, the distinct-geometric-orbit exclusion inside a selected raw score can require a separate signed estimate, and no removal of that unestimated exclusion is claimed at the raw scale. The full factorial comparison still lacks substantial information.

## 4. Genuine joint high-N angular law conditioned on exact common sum at equal period

There is also a phase statement for every fixed \(r,k\ge2\) within an explicit (extremely large) quantitative range. Fix one actual m in the macroscopic band for all \(d=kr\) slots. Use the same primitive-root positive weight \(w=w_m\) on each slot, zero off its support, \(Z=Z_m\), \(D=D_m\). Choose tuples of actual roots with positive weights \(\prod w(x_{ij})\), conditioning on the exact equal-sum graph \(\sum_jx_{ij}=\sum_jx_{rj}\) for all shores. The exponent in the weight is the actual W6 half-density pressure, not an independently sampled phase model. Its total weight equals
\[
 Z_{\rm bal}=\sum_{y\in G_m}(w^{*k}(y))^r
               \ge D^{1-r}Z^{kr},                             \tag{10}
\]
by Jensen for nonnegative convolution of unnormalized root weights (sum \(Z^k\)). In particular the conditioned ensemble is never empty. For the joint toral turn angles \(\theta_{ij}\) of the physical phases \(\zeta(x_{ij})\), any vector integer charge \(h=(h_{ij})\ne0\) gives the conditional harmonic
\[
 \mathbb E_{\rm bal} e^{2\pi i\sum h_{ij}\theta_{ij}}
   =S_0((b_{m,h_{ij}}))/Z_{\rm bal}.
\]
Select any charged slot v with \(h_v\ne0\), omit its whole shore in (5), and on each other shore use any two distinct slots for their L² energy. There are \(d-2(r-1)\) sup factors left. Bound the chosen charged one by (II), every other by Z. Thus
\[
 \left|\mathbb E_{\rm bal}e^{2\pi i\sum h_{ij}\theta_{ij}}\right|
 \le C_r (1+|h_v|)N\,e^{C'|h_v|}
                  \frac{D^{r-1}}{Z^{2r-1}}.                  \tag{11}
\]
The exact beneficial feature is that the cost here depends on **one detectable nonzero slot**, even if all other charges are arbitrarily large integers: their amplitudes always have unchanged moduli. Neither joint Haar of the compatible trace array nor independence of individual roots after conditioning is presumed.

If \(E_r=(2r-1)P-(r-1)H>0\), the final ratio in (11) is \(O(e^{-E_rm})\). In particular this holds under the literal explicit sufficient inequality \((2r-1)\kappa<H\). This is an enormous but finite range of graph orders; no uniform-in-r estimate is asserted. For each such fixed r,k choose \(c_0>0\) sufficiently small; every nonzero charge with \(\|h\|_\infty\le c_0m\) then has exponentially small conditional harmonic \(O(e^{-c m})\). It follows that the conditional law of all d **genuine full W6 sector phases** approaches product Haar on the d-angle torus, with axis-parallel box discrepancy \(O_{r,k}(1/m)\). For completeness, use the fixed-degree positive Jackson kernel construction in TRACE625 (W7) in each circle coordinate, with degree \(K=\lfloor c_0m/3\rfloor\). For each marginal its small-arc probability at length \(1/K\) is \(O(1/K)\) by the bounded relevant harmonics and the positive Fejér peak. Smoothing each arc indicator costs \(O(1/K)\) in expectation using this marginal bound and the quartic Jackson tails. For the product of smoothed indicators all Fourier coefficients are bounded by one, the number of relevant multiindices is \(O_d(K^d)\), and each nonzero harmonic is exponentially small. Telescoping the product cost gives \(O_d(1/K)\) without assuming coordinate independence. The constant coefficient is exactly product Haar volume. This is joint conditional angular uniformity at the **actual high N**, not a bounded-frequency classical surrogate. It nevertheless does not estimate an unnormalized graph signed sum to exponentially finer relative accuracy.

**Coincident roots or geometric orbits in this normalized conditional graph.** For any two different slots, impose the additional relation \(x_u=L^t x_v\), \(0\le t<m\), with both roots primitive. There are at most \(D^{d-r}\) such tuples. Before imposing balance it identifies one free variable. Keeping one shore as base, solve one variable in each other shore from the common-sum equation; the solved slot can always be chosen outside the two identified slots (if they lie in different shores each shore has at least one other slot; take either coincident shore as base; if both in one shore use that shore as base). Thus the imposed balance leaves at most \(d-1-(r-1)=d-r\) free coordinates. This is a count upper bound, valid regardless of any further accidental equalities. By the actual upper root floor in (I), the positive coincidence mass over all slots and t is at most
\[
 C_d\,m D^{d-r}\exp[-d(H-\kappa)m/2].
\]
Divide by (10), and use \(Z\asymp e^{Pm}\) with \(P\ge(H-\kappa)/2\). The conditional fraction is at most
\[
 C_d m\,e^{-(H-d\kappa)m}.                                      \tag{12}
\]
Thus if \(d\kappa<H\), the conditioning may further exclude **every** equality of primitive geometric orbits between slots and the angular law/box discrepancy remain unchanged up to an exponential error. This explicit second condition is separate from \(E_r>0\). The same argument does not prove that the *raw* signed coincidence contribution is small: \(Z_{\rm bal}\) may be exponentially large. Accordingly §3 excluded no cross-slot coincidences, as explicitly stated. No one claims that arbitrary shape conditioning or all-event positive relative errors give the needed raw precision.

**Sources and scope.** The all-order star identity, arithmetic kernel localization, locked period count and estimates (5)–(12) are supplied here. Prior exact inputs: native TRACE625 (W1,W2,W6,W7) genuine harmonics and full-character transport; TRACE1249 true pressure-zero Bloch transfer and diagonal; TRACE1208/1312 exact ground/full rooted modulus and uniform pressure estimates; TRACE1132 absolute imprimitive bound; TRACE1888 actual primitive absolute half-pressure and cyclic root geometry; TRACE1458 exact bare fixed sets; TRACE001–003 factorial trace bridge. The actual unmarked connected primitive interference does not reduce automatically to this exact equal-sum block. No replacement of fixed coupling, independent phase model, dimension normality or additional probabilistic origin is introduced.
