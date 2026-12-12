# Pressure-typical orbit pairs require logarithmic, not mesoscopic, links. I: counting and fixed radii

12 December 2026. **BGS-TRACE-614**, no signed cancellation inferred. The objects are the actual rooted physical geometric trace pairs. All probabilities in this note are normalized *absolute* mass, not the signs of those pairs, not averaging external phases or couplings, and not a statement on spectral gaps. The shrinking-radius lower bound in §3 is separated from the fixed-radius two-sided law.

## 1. Roots, metric and pressure

Use odd \(N\to\infty\), \(a_*N\le m\le b_*N\), fixed positive \(a_*<b_*\), \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), \(\tau=10^{-80}\). Use \(A=[(\sqrt2,1),(-\sqrt2,1)]\) as columns, \(\|v\|_*=\|A^{-1}v\|_\infty\), and its quotient metric \(d\) modulo \(\mathbb Z^2\). Put \(\lambda=3+2\sqrt2,\ H=\log\lambda,\ B=5.829,\ \ell_*=\min_{z\in\mathbb Z^2\setminus0}\|z\|_*\) and
\[
 r_*=\ell_*/(4(1+B)),\qquad \delta_0=r_*/4.
\]
Both \(F^{\pm1}\) are \(B\)-Lipschitz. For segments at distance \(\le r_*\), small lifts propagate with no lattice jump since \((1+B)r_*<\ell_*\). The difference at date \(i\) of a segment on \([0,j]\) is bounded by the maximum of \(5^{-i}\) times the left distance and \(5^{i-j}\) times the right distance, by the two cones. Thus \(r_*\) is an expansivity radius, and sums of any fixed Hölder observable on any two such segments differ by \(O(1)\). These statements and the bounds
\[
 \phi=\log\|DF|_{E^u}\|_*,\quad \phi\ge\log5,\quad
 \|\phi-H\|_\infty\le10^{-60},\quad
 \|DF^{\pm j}(x)\|\le C\exp S_j^\pm\phi(x)
\]
follow from [physical native two encounter gibbs bound](physical_native_two_encounter_gibbs_bound.md), source contract and §1 (3)–(5). Here \(S_j^+\phi(x)=\sum_{i=0}^{j-1}\phi(F^i x)\), \(S_j^-\phi(x)=S_j^+\phi(F^{-j}x)\). In particular the unstable unit vector has unstable coordinate of absolute value 1, so the unstable multiplier differs from \(\lambda\) by at most \(10^{-70}\).

To avoid a name collision with the Hamiltonian denote the half potential by \(G=-\phi/2\), \(P=P_F(G)\), and let \(\mu\) be its equilibrium, the projection of the two-sided symbolic Gibbs measure \(\nu\). Write
\[
 \chi=\mu(\phi),\qquad {\mathfrak h}=P+\chi/2=h_\mu(F),\qquad D=2{\mathfrak h}/\chi.
\]
Since \(P_F(-\phi)=0\), \(2P\le{\mathfrak h}\le\chi\) by the variational principle. Hence \(D\le2\); \(P,{\mathfrak h},\chi\) differ from \(H/2,H,H\), respectively, by less than \(10^{-59}\). Here \({\mathfrak h}\) is entropy, not Planck's parameter.

For the actual root coefficient \(\beta(p)\), \(p\in{\rm Fix}F^m\), set \(b_p=|\beta(p)|,\ Z=\sum b_p,\ Z_2=\sum b_p^2,\ w(p)=b_p/Z\). For any set \(\mathcal A\) of ordered rooted pairs put
\[
 V(\mathcal A)=\sum_{\mathcal A} b_p b_q,\qquad
 W(\mathcal A)=\sum_{\mathcal A}\beta(p)\overline{\beta(q)},\qquad
 \Pr(\mathcal A)=V(\mathcal A)/Z^2=(w\otimes w)(\mathcal A).
\]
Uniformly, including nonprimitive roots,
\[
 b_p=e^{S_m G(p)}(1+O(N^{-1})),\quad
 Z=e^{mP}(1+O(N^{-1})),\quad Z_2=1+O(N^{-1}).
 \tag{1}
\]
The **pointwise relative** input is [physical native two short links absolute bound](physical_native_two_short_links_absolute_bound.md), §2 (5); see also [physical exact tripling primitive pressure](physical_exact_tripling_primitive_pressure.md), “Exact growth-rate identity and actual Gaussian factors”, using [Gaussian cocycle and modulus](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md) (4.8), (5.11), (6.1), (8.6)–(8.7), (9.5). Partition sums use [weighted periodic equidistribution](weighted_periodic_equidistribution.md) §§2–5, replacing the normalized potential there by \(G-P\) for the first sum and \(-\phi\) for the second. This replacement is legitimate: pressure equality and projection of equilibrium follow by the same full-support almost-everywhere isomorphism and invariant lift; the symbolic spectral gap and partition sum (3.3) use a fixed real pressure-zero Hölder potential; (4.1) and (5.2)–(5.5) use only its Gibbs bounds, primitivity and geometric coding. In particular both symbolic and geometric periodic boundary mass are exponentially small *after* normalization, including geometric roots without a period-preserving lift. The identification with area applies to \(-\phi\) only; it is **not** assumed for \(G\). For the inverse map use its genuine fine mixing Markov code. The same proof for small fixed real perturbations gives the pressure tilt used below.

The imprimitive single-root mass is \(O(1)\): if \(2\mid m\), roots fixed by \(F^{m/2}\) cost \(O(1)\) by the \(-\phi\) sum; the other divisors \(d\le m/3\) cost \(O(m\exp[(H/3-\log(5)/2)m])\) by conjugacy to the cat and (1). Thus pairs with at least one imprimitive root have probability \(O(e^{-mP})\), **not necessarily small absolute mass**. Pairs on one orbit have \(V\le mZ_2\), by \(2b_pb_q\le b_p^2+b_q^2\) and at most \(m\) choices for each endpoint given the other. The same absolute-distribution conclusions below hold after conditioning on distinct primitive orbits, with exponentially small change in probability.

## 2. A once-counted partition and the exact assignment entropy

Let \(C:i\mapsto i+1\) on \(\mathbb Z/m\mathbb Z\), \(p_i=F^i p,\ q_i=F^i q\). Fix \(0<\delta_m\le\delta_0\). An assignment is a permutation \(\sigma\) with \(d(q_i,p_{\sigma(i)})\le\delta_m\) for every \(i\). Define
\[
 \pi=\sigma C\sigma^{-1}C^{-1},\quad n=|\operatorname{supp}\pi|,\quad
 E=m-\#\{\text{cycles of }\pi\text{ including singleton cycles}\}.
\]
Thus \(n\) counts the cyclic breaks \(\sigma(i+1)\ne\sigma(i)+1\). The excess \(E\) is even and \(n/2\le E\le n\); equivalently it is the minimum transposition length of \(\pi\), by splitting cycles and the unit change of cycle count under each transposition. Let \(E_{\min},n_{\min}\) be the two separate minima over assignments, \(+\infty\) if none. Zero is exactly the same-orbit case, by expansivity. Given \(\pi\), \(\pi C\) must be a long cycle; conversely each such \(\pi\) gives **exactly \(m\)** candidate permutations \(\sigma\) by the free choice of \(\sigma(0)\), then \(\sigma(i+1)=\pi C\sigma(i)\). Given \(\sigma\), either root determines at most one other root by expansivity at \(2\delta_m\), regardless of primitivity. Hence any one \(\sigma\)'s partial matching has \(V\le Z_2\). No extra root factor is needed.

An actual partition can prioritize: same orbit; distinct but one imprimitive; the already once-counted completed family with its own good-source and ordering rule; then every other pair by \((E_{\min},n_{\min})\) and the lexicographically least \(\sigma\) minimizing \((E,n)\) in that order; finally no assignment. The label of the selected \(\sigma\) need not attain both separate minima. Apply the partition to rooted pairs; one can use canonical roots first and then take all rotations for a rotation-invariant primitive partition. This is a true decomposition, not an assertion that the uncovered bins are themselves full phase turns.

With \([a,b]\) the unsigned Stirling numbers of the first kind, the exact number of candidates at \(E=e\), **including** the \(m\)-fold choice, is
\[
 \#\{\sigma:E=e\}=
  1_{2\mid e}\frac{2}{m+1}[m+1,m-e].
 \tag{2}
\]
This is the classical Hultman-number formula, with index \(m-1\) and the extra \(m\)-fold rotation factor; see M. Bóna and R. Flynn, [Corollary 1](https://arxiv.org/abs/0811.0740), via Stanley. No novelty is claimed for (2). Here is a self-contained derivation. For a uniform \(\pi\) in a class of cycle counts \(c_j\), its probability that \(\pi C\) is long equals
\[
 \int_0^1\prod_{j\ge1}[(1-x)^j-(-x)^j]^{c_j}\,dx .
\]
Indeed on \(V_0={\bf1}^{\perp}\subset\mathbb C^m\), the determinant \(\det(I-\rho|_{V_0})\) selects long cycles with value \(m\). A conjugacy average on \(\wedge^k V_0\) is scalar: on the full permutation exterior basis commuting entries vanish for \(I,J\) differing by two or more elements on each side (transpose two in \(I\setminus J\)); diagonal entries are constant and the remaining exchange entries are one common multiple, with signs, of \({\bf1}\wedge\iota_{\bf1}\), by permutation transitivity. Subtract that multiple on the full space; the subtracted operator vanishes on \(\wedge^k V_0\). Denote the trace of \(\pi\) there by \(\chi_k(\pi)\). As \(\chi_k(C)=(-1)^k\), the selector gives \(\sum_k\chi_k(\pi)/(m\binom{m-1}k)\). Integrate \(x^k(1-x)^{m-1-k}\) and use \(\sum\chi_k(\pi)t^k=\prod_j(1-(-t)^j)^{c_j}/(1+t)\) to obtain the integral. The \(j=1\) factors are 1.

Weight the class by \(t^{\sum c_j}m!/\prod j^{c_j}c_j!\) and sum:
\[
 \sum_{\pi:\pi C\ {\rm long}}t^{\#\rm cycles(\pi)}
 =m![z^m]\int_0^1\left(\frac{1+xz}{1-(1-x)z}\right)^t dx
 =\frac1{m+1}\sum_{j=0}^m t^{\underline j}t^{\overline{m-j}}
 =\frac{t^{\overline{m+1}}-t^{\underline{m+1}}}{m(m+1)} .
\]
The middle step is binomial expansion and beta integration; the sum telescopes using \((t+m-j)-(t-j)=m\). Taking the indicated coefficient and multiplying by \(m\) proves (2). Consequently
\[
 V(E_{\min}\le r)\le Z_2\sum_{0\le e\le r,\ 2\mid e}\frac{2[m+1,m-e]}{m+1}
 \le m Z_2\sum_{e\le r}\frac{[m(m-1)/2]^e}{e!}.
 \tag{3}
\]
For the last upper bound drop the long-cycle condition, then use elementary symmetric polynomials in \(1,\ldots,m-1\). In particular \(r\le(\gamma+o(1))m/\log m\) gives log upper bound \((\gamma+o(1))m\) by Stirling's bound. Every \(r=o(m/\log m)\) sector has \(V\le e^{o(m)}\), an exponentially small *fraction*, not a small absolute error.

## 3. Periodic Bowen upper bound and unsupported long runs

At any fixed radius \(\rho\le r_*/3\), true orbit segment \(z,Fz,\dots,F^{j-1}z\), and \(1\le j\le m\), one has
\[
 w\{q:\max_{0\le i<j} d(F^i q,F^i z)\le\rho\}
 \le C e^{S_j G(z)-jP}\le C e^{-c_0 j},\qquad c_0=P-\sup G>0.
 \tag{4}
\]
For the free continuation of length \(m-j\) choose a maximal \(\rho\)-separated set in its Bowen metric, using separation \(>\rho\). It spans with closed radius \(\rho\). Each continuation ball contains at most one eligible periodic root: two would remain within \(2\rho\) for the entire period, impossible by expansivity. The potential differs by \(O(1)\) on each close part. The weighted sum of the separated continuation centers at potential \(G-P\) is \(O(1)\): use one lift per center to a genuine Markov code of diameter less than \(\rho\), so continuation words are distinct, then the stationary Gibbs lower bound. If \(j=m\) take the empty word of mass one. Apply (1). By (1), \(w(F^j q)/w(q)=1+O(N^{-1})\) uniformly in every offset \(j\), so a nonzero starting date in (4) costs only a bounded factor. The constant in (4) can be fixed for a chosen \(\rho\) and all smaller radii by monotonicity. The same estimate holds for \(\mu\): normalized periodic measures converge weakly by (3.4), (5.5) of the cited source and (1); use open Bowen balls at a slightly larger fixed radius and Portmanteau, then restrict to the closed ball at the desired radius, with \(2\rho<r_*\).

Suppose \(\delta_m=m^{-\alpha+o(1)}\) for fixed \(\alpha\ge0\), always \(\delta_m\le\delta_0\). Put \(d_0=\lfloor\log((r_*/3)/\delta_m)/\log B\rfloor\). A matched contiguous forward run of length \(L\) extends both ways by \(d_0\) steps at coarse tolerance \(r_*/3\), using \(F^{\pm1}\) Lipschitz. For any *fixed source date*, condition on the whole source. The date belongs to some matched run of length \(L\) with probability at most
\[
 C m L\exp[-c_0(L+2d_0)]\qquad(L+2d_0\le m)
 \tag{5}
\]
by (4): there are \(L\) positions inside the run and \(m\) target starts. No union over assignments occurs. For
\(L=\lceil((1+\epsilon)/c_0-2\alpha/\log B)\log m\rceil\) with positive coefficient, (5) is \(m^{-\epsilon+o(1)}\). Thus except with probability \(m^{-\epsilon/2+o(1)}\), at most a fraction \(m^{-\epsilon/2}\) of source dates are so supported. Every forward run of length at least \(L\) would consist entirely of supported dates. The remainder forces
\[
 n_{\min}\ge(1-m^{-\epsilon/2})m/L,\qquad E_{\min}\ge n_{\min}/2.
 \tag{6}
\]
For \(\alpha>\log B/(2c_0)\), already \(L=1\) implies no complete assignment with probability tending to one. The sharper typical-center threshold and the improvement removing the factor \(1/2\) for excess are separate.

## 4. A cyclic observation lemma

For a fixed arbitrary finite fine Markov code and potential \(G-P\), use [physical native two short links absolute bound](physical_native_two_short_links_absolute_bound.md) §3 (6)–(9), last paragraph, with this potential: the proof uses only the normalized Ruelle gap and positivity. For \(s\le m\) specified word intervals with free gaps at least \(A_0\log m\) cyclically, the symbolic periodic law of their words is bounded above by twice the product of their stationary word laws, for large fixed \(A_0\). Indeed the factor is \(\exp O(\theta^{\lfloor d/2\rfloor}+s q_0^{d-\lfloor d/2\rfloor})\), \(0<q_0,\theta<1\). Sum over **arbitrary unions** of atom tuples, with no cardinality loss. Transfer to actual \(w\) by (1) at constant multiplicative cost, plus \(O(e^{-cm})\) for boundary roots if needed. A property defined using the unique code off the boundary may simply count the boundary as exceptional. No additive \(O(N^{-1})\) is introduced on rare events.

Two useful consequences:

* For a stationary event of probability \(p_0\) determined by an interval of length \(O(\log m)\) about a date, let \(X\) count its occurrences on any deterministic interval of dates \(I\). Then
\[
 \Pr_w(|X-|I|p_0|>T)\le C\log m\,
 \exp\!\left[-c\min\left(\frac{T^2}{m p_0},T\right)/\log^2m\right]+Ce^{-cm}.
 \tag{7}
\]
The zero-probability case is by omission. Split into at most three intervals of length \(\le m/2\), then into residue classes of step \(A_1\log m\) rounded up, \(A_1\) large enough for the cyclic gaps. A total deviation forces one class to deviate by \(T/(C\log m)\); apply the product comparison to that event and the elementary independent Bernoulli Bernstein bound there. The estimate is intentionally loose in logarithms.
* For \(K\asymp m/\log m\) consecutive cores of common length \(l\asymp\log m\), separated from the cyclic seam by a leftover interval longer than twice the padding plus \(A_0\log m\), observe the core words padded on both sides by \(O(\log m)\). Map each to one of at most \(m^{1-\zeta}\) labels for a fixed \(\zeta>0\). Their empirical label law has \(\ell^1\) distance \(\le(\log m)^{-4}\) from the stationary law except with probability \(O(\exp[-c m/\log^9m])\). Partition core indices by a sufficiently large **constant** step, so their padded intervals have the required free gaps, including the seam. Each class has \(\asymp m/\log m\) samples. For any subset of labels use Hoeffding after the product comparison; take the union over at most \(2^{m^{1-\zeta}}\) subsets and the fixed classes. Since total variation is half the \(\ell^1\) norm this proves the claim. Boundary errors are paid once or remain negligible.

Finally under \(\mu\) the averages \(S_n\phi/n\) have exponential tails outside every fixed neighborhood of \(\chi\), as do full-period averages under \(w\). For the former, the Gibbs cylinder bounds for \(G-P\) and \(G+t\phi-P(G+t\phi)\) on the same words give the moment bound \(C_t e^{n(P(G+t\phi)-P)}\), using bounded distortion. For the latter use (1) and the corresponding real tilted partition sum. Differentiability at zero with derivative \(\chi\) and small signed \(t\) prove both by Chernoff. In particular
\[
 w(q)\le C_\xi e^{-({\mathfrak h}-\xi)m}
 \quad\text{except on a set of }w\text{-mass }O_\xi(e^{-c_\xi m})
 \tag{8}
\]
for each fixed \(\xi>0\). Together with the candidate count (3) and expansivity this improves the lower threshold to \({\mathfrak h}\) at **any** admitted radius: \(E_{\min}<({\mathfrak h}-\eta)m/\log m\) has exponentially small probability for any fixed \(\eta>0\).

## 5. The matching upper bound at fixed radius

For **fixed** \(0<\delta\le\delta_0\) and every fixed \(\eta>0\),
\[
 \Pr\!\left\{({\mathfrak h}-\eta)m/\log m\le E_{\min}\le n_{\min}
                 \le({\mathfrak h}+\eta)m/\log m\right\}
 \ge 1-C_\eta\exp(-c_\eta m/\log^{10}m).
 \tag{9}
\]
In particular a linear lower bound and typical nonexistence of all assignments are both false at these radii.

Choose a fixed periodic square grid in standard torus coordinates so fine that points in one or two side-adjacent squares are within \(\delta\) in \(d\); its common translation, fixed for each \(m\), will be chosen below. Let \(l=\lfloor\log m/({\mathfrak h}+\eta/2)\rfloor\), \(a=\lceil t\log m\rceil\), with \(t,\xi>0\) sufficiently small that
\[
 ({\mathfrak h}+\xi)(1/({\mathfrak h}+\eta/2)+2t)<1 .
\]
Partition the first \(Kl\) dates into length-\(l\) cores, where \(K=\lfloor(m-\lfloor m/\log^2m\rfloor)/l\rfloor\). The final reserve has \(r=m-Kl\asymp m/\log^2m\) dates. Observe each core with \(a\) padded dates at each end. Retain words of stationary probability at least \(e^{-({\mathfrak h}+\xi)(l+2a)}\); there are \(\le m^{1-\zeta}\) for some \(\zeta>0\), even allowing one extra bad label on decreasing \(\zeta\). The discarded mass is \(O(m^{-c})\) by the Gibbs bound and the preceding exponential deviation estimate.

Each padded word projects at each core date to diameter \(\le C5^{-a}\) by the two cones. Choose the grid translation by averaging over one period of the grid so that \(\mu\)-mass within distance \(C'5^{-a}\) of its seams is \(O(5^{-a})\). Discard every word not prescribing a unique square at each core date. Its extensions are then within such a seam neighborhood at some core date, costing \(O(l5^{-a})\) in total. This is a deterministic existence choice, not a phase average. Collapse all bad words to a single label. Apply §4 to each of the two roots; match equal good labels in arbitrary one-to-one order up to the smaller multiplicity, identifying dates in natural order along each matched core. The unmatched core dates number \(O(m/\log^4m)\) on each side. Every deleted matched pair has identical grid labels, so the remaining discrepancy of counts in **each** cell is exactly its original discrepancy.

For completeness the grid counts themselves are controlled even if \(\mu\) is singular. Enclose each square from outside and inside by unions of words of symmetric radius \(a\) whose projections intersect it or lie in it, respectively. Their stationary probability gap is \(O(5^{-a})\) by the same seam choice. Apply (7) to the full and reserve counts with \(T=m/\log^4m\). Except with probability \(O(\exp[-c m/\log^{10}m])\), the original per-cell discrepancies are \(o(r)\) and both reserve counts in every cell are \(\gg r\): full support of \(\mu\) on a compact space gives a positive uniform lower bound for all translates of a fixed-size square by an inscribed ball and a finite net. The finite connected grid routes the discrepancies along any spanning tree, with each edge carrying \(o(r)\) integer units (sum of subtree discrepancies). Send excess from a cell to its neighbor along each oriented edge with this multiplicity; each outgoing and incoming total is smaller than the corresponding remaining counts. Match the rest within the cell. This uses every date exactly once and only \(\delta\)-close assignments.

Each matched core contributes at most one cyclic run and each remaining date at most one. Thus \(n\le K+r+O(m/\log^4m)\le({\mathfrak h}+\eta)m/\log m\) for large \(m\), proving (9). In particular (9) is about minima in the full geometric assignment space. It does not impose port chart walls, first crossings, minimum separated cuts, or cancellation.

## 6. Consequence for the completed local cells

Each pair of a completed separated-cell family admits a forward assignment when \(\delta_m\) contains its shadow tolerance. In particular the common-gap completed transpositions in **bgs_20261212_all_orders_cap_completion.md** use \(\Delta=\sqrt{\lfloor N^{1/8}\rfloor/(2\pi N)}\), tolerance \(C\Delta\) (the cap extension is \(O(\Delta)\) in its fixed product chart and the periodic shadow is \(O(\Delta)\) away), and a common gap \(L\asymp\sqrt{m\log m}\). Unmoved source labels extend the port permutation by fixed points; hence \(E\le n\le m/L\). More generally *any* union with admissible tolerance and a uniform \(n=o(m/\log m)\) is covered by (3). Its absolute mass is at most \(\exp(o(m))\), while the distinct primitive complement has absolute mass \(e^{2mP}(1+o(1))\). This proves that charging that complement by a small absolute bound cannot finish the argument. Neither (3) nor (9) estimates the signed sum of the complement. Even a vanishing probability or stretched-exponentially small probability need not imply absolute mass \(o(N)\).
