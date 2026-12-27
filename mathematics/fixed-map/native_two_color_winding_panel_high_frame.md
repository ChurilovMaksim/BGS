# Exact same-endpoint two-color winding panels and the high-tensor bridge frame potential

**Status.** The finite same-endpoint bridge-to-holonomy comparison, its exact positive high-representation character criterion, and the explicit comparison ensembles below are proved. The required high-representation two-color moment of the literal native winding panels is **not evaluated**. No full balanced-degree-two gap, Heisenberg compatible fourth-moment evaluation, or pinned BGS conclusion is asserted. Registry: BGS-TRACE-1559.

## 1. True native winding panels for all two-color bridges

Use the literal unchanged map at $\tau=10^{-80}$, $N=41^n$, with dual hyperbolic toral map $B$, expanding eigenvalue $\lambda=3+2\sqrt2$, and genuine one-copy fibre unitary $V_\xi:E_\xi\to E_{B\xi}$. For a unitary $U$ on $\mathbb C^N$, write
$$\rho_r(U)=(\operatorname{Ad} U)^{\otimes r}.$$
Balanced actions discard all scalar central phases. We always use the same physical representative future sequence for the one-copy projective unitary and for its balanced tensor degrees, and the same fixed centered Markov chart choices. Therefore the degree-$r$ future cocycle and each of its length-$v$ representatives are the degree-$r$ balanced action of one-copy projective unitary representatives. This follows also directly by taking tensor powers in the convergent exact stable future-gauge limits. One may choose arbitrary scalar lifts of the projective one-copy matrices; every comparison and character quantity below is invariant under those choices.

Pinned source dependencies on main `91d25a6b39052faefd2650cfec09c28cf475b730`:

- [TRACE-1249, §§2--3: exact centered Markov bundle charts and stable future gauge](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md).
- [TRACE-1290, §§1--4: dimension-uniform symbolic regularity, true fractional Weyl comparisons and finite representative transfer](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md).
- [TRACE-1522, §1: exact true homoclinic stable/unstable holonomies and covariance](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md).
- [TRACE-1298: exact description of collective invariant tensors and stationary gap](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_all_fixed_degree_stationary_gap_and_independent_pair_clock_rigidity.md).

Take the finite unitary representative transfer on length-$(v-1)$ future word states. A length-$t$ admissible bridge path $P$ from initial state $s$ to terminal state $q$ determines all the representative factors in the product $M_{v,P,r}$ in degree $r$. In fact the path specifies the symbols through date $t+v-2$, sufficient for every one of the $t$ length-$v$ cylinders used by the product. Write $p_t(s,q)$ for the scalar forward transition and $B^{(r)}_{s,q}(t)=\mathbb E[M_{v,P,r}\mid s,q]$ for the conditional matrix average. A key fact is that the conditional law of paths given $s,q$ is uniform: each allowed scalar Parry transition probability is $\lambda^{-1}$ times an endpoint eigenvector ratio of the fixed primitive symbol transition, and these ratios telescope to an endpoint-dependent factor over a length-$t$ path. For the word chain these are the transitions appending one new last symbol at a step. Thus the product equals $\lambda^{-t}$ times the ratio of the last-symbol stationary Perron factors of $q$ and $s$; it is constant among such paths. Denote the number of paths by $J_{s,q}$, and omit pairs with no paths.

### Theorem 1 (same-endpoint winding panel)

Fix $s,q$ with $p_t(s,q)>0$, and choose any reference path $P_0$. Supply every path with the *same* terminal infinite future continuation extending $q$ and with the deterministic common initial past for the first symbol of $s$ used in the true future gauge. Both choices are admissible, by the Markov property. The finite representative products do not depend on these additional symbols. Let $\xi_P$ be the true physical starting point of the resulting full two-sided code. There is a genuine integer winding $l_P\in\mathbb Z^2$ for every $P$, with $l_{P_0}=0$, and one common reference-fibre Hilbert-space identification $C_0$ such that
$$\boxed{\
\left\|M_{v,P_0,r}^*M_{v,P,r}
-C_0\rho_r(W_{l_P}(\xi_{P_0}))C_0^*\right\|_{\rm op}
\le e_{v,t},\qquad
e_{v,t}=C_r(\lambda^{-(v-1)}+t e^{-b v}).
\ }$$
Here $W_l=S_l^*U_l$ is the actual physical loop of TRACE-1522. The bound is uniform over all endpoint words, reference paths, paths, and large $N$, with fixed $b>0$. The unwrapped labels satisfy
$$ |P_u^B l_P|\le C\lambda^{-(v-1)},\qquad |P_s^B l_P|\le C\lambda^t.$$
In particular transporting the reference fibre to date $u$ by the actual chronological unitary replaces all labels by $B^u l_P$ and preserves the spectrum of the aggregate panel. Their expanding and contracting widths are bounded respectively by $C\lambda^{u-(v-1)}$ and $C\lambda^{t-u}$. The balanced choice $u$ near $(t+v-1)/2$ when $t\ge v-1$ gives both widths $O(\lambda^{(t-v+1)/2})$.

Set
$$\mathcal A_{s,q,r}=J_{s,q}^{-1}\sum_{P:s\to q}\rho_r(W_{l_P}(\xi_{P_0})).$$
Then the **whole relative panel**, not just selected rare pairs, satisfies
$$\left\|B^{(r)}_{s,q}(t)^*B^{(r)}_{s,q}(t)
-C_0\mathcal A_{s,q,r}^*\mathcal A_{s,q,r}C_0^*\right\|_{\rm op}
\le2e_{v,t}.$$
Repeated windings, if any symbolic ambiguity is retained, are simply counted with their path multiplicity; no claim about surjectivity onto a whole rectangular lattice window is needed.

**Proof.** Denote the reference starting point by $\xi_0=\xi_{P_0}$. Because all chosen starting codes have identical full pasts and share their initial length-$(v-1)$ word, they are in the same local unstable plaque and agree for $v-1$ forward dates. In the fixed linear Markov geometry with sufficient initial chart-window memory the real local unstable displacement $b_P$ from $\xi_0$ to $\xi_P$ obeys
$$ b_P\in E^u_B,\qquad |b_P|\le C\lambda^{-(v-1)}.$$
Here the contraction estimate follows by following the common forward-word unstable subinterval through its $v-2$ future dates, when its extent is uniformly bounded in a fixed Markov rectangle. The integer difference of one in the exponent is absorbed in $C$. At boundaries the same assertion follows on the closed local symbolic plaques by continuity; alternatively choose interior deterministic pasts and a generic shared continuation, as permitted in the chart construction.

At terminal time $t$ the **entire** futures coincide, so $B^t\xi_0$ and $B^t\xi_P$ lie on a common local stable plaque. Let $\zeta$ be their common canonical terminal future representative and let $c_0,c_P$ be the bounded real stable displacements from their respective actual terminal points to $\zeta$. Thus $d_P=c_0-c_P$ is the bounded real stable displacement from $B^t\xi_0$ to $B^t\xi_P$. The exact real lift relation is
$$n_P=B^t b_P-d_P\in\mathbb Z^2.$$
Define $l_P=-B^{-t}n_P$. Because $B\in SL_2(\mathbb Z)$ this is integral, with
$$-P_u^B l_P=b_P,\qquad B^tP_s^B l_P=d_P.$$
These signs fix the physical holonomy orientation: the initial small leg is the **unstable** leg of $l_P$, while the forward terminal leg is its **stable** leg.

The exact stable future-gauge construction of TRACE-1249 identifies the future coordinate fibre at a physical point with the fibre at its canonical future representative by the true stable holonomy and the selected local charts. Indeed for two points with common future, the charts agree after sufficiently many shifts and the fractional Weyl middle transport has identity balanced coordinate matrix. The defining finite stable gauge limit is therefore the actual normalized stable holonomy. At a canonical initial representative this gauge is the identity in its own chart. At the terminal point it is stable transport along $c_P$ to the same $\zeta$ for every $P$.

Consequently, in one-copy projective notation the true future word product of path $P$ is the physical product $S_{c_P}(B^t\xi_P)V_{\xi_P}^{(t)}$ written in the initial and common terminal fractional-Weyl reference charts; $S_{c_P}$ here denotes the true stable transport for that real leaf displacement. Comparing two start charts uses the fractional transport $T_{b_P}$; since the centered start chart choices coincide, its balanced coordinate matrix is identity. Same-leaf composition gives
$$S_{c_P}(B^t\xi_P) S_{d_P}(B^t\xi_0)=S_{c_0}(B^t\xi_0).$$
The reference-relative physical product is therefore
$$
(V_{\xi_0}^{(t)})^* S_{d_P}(B^t\xi_0)^* V_{\xi_P}^{(t)}T_{b_P}.
$$
By the exact stable covariance and $B^tP_s^Bl_P=d_P$, this is exactly $S_{l_P}(\xi_0)^*T_{b_P}$. The true unstable leg $U_{l_P}(\xi_0)$ differs from $T_{b_P}$ by at most $C\tau|b_P|$ in operator norm, by the small real leaf comparison of TRACE-1290/1522. Replacing $T_{b_P}$ by this true unstable transport thus produces the actual $W_{l_P}(\xi_0)=S_{l_P}(\xi_0)^*U_{l_P}(\xi_0)$, with the displayed error in each fixed balanced degree. All endpoints and same-leaf composition identities here are exact; no finite-time classical approximation of a long physical propagator is used. Converting to the finite representatives changes each length-$t$ unitary word by at most $Ct e^{-bv}$, and two such replacements in the relative product cost at most twice this. This proves the first assertion.

For completeness multiply the conditional average of these comparisons by the single reference word. Since every summand is unitary,
$$\|M_{v,P_0,r}^*B^{(r)}_{s,q}(t)-C_0\mathcal A_{s,q,r} C_0^*\|\le e_{v,t}.$$
Both matrices being compared are contractions, so taking their squared positive products costs at most $2e_{v,t}$. This proves the panel survival estimate. Exact covariance $W_{Bl}(B\xi)=V_\xi W_l(\xi)V_\xi^*$ proves the central-date statement. $\square$

An alternative exact groupoid identity for the same panel follows from the same-leaf holonomy compositions of TRACE-1522:
$$
W_{l+h}(\xi)=S_l(\xi)^*W_h(\xi+b_l)S_l(\xi) W_l(\xi) .
$$
Thus the relative character of two members of a reference panel equals the character of their difference winding at the homoclinically translated base, by conjugation and cyclic trace. The single-reference panel avoids having to bound base variation of large-winding characters separately.

## 2. Positive fourth-minus-second character criterion for the remaining high sectors

For $N\ge3$, let $\mathcal K=\operatorname{End}(\mathbb C^N)$, with collective adjoint representation $\mathcal K=\mathbf1\oplus\mathcal K^0$. The traceless adjoint representation $\mathcal K^0$ is irreducible under $SU(N)$ (its complexified invariant subspaces are ideals of the simple Lie algebra $\mathfrak{sl}_N$). In degree two $\mathcal K^{\otimes2}$ has exactly two trivial copies by the collective permutation commutant theorem of TRACE-1298. Its adjoint multiplicity is exactly four: that same invariant theorem gives
$$\dim\operatorname{Fix}\mathcal K^{\otimes2}=2,\qquad
\dim\operatorname{Fix}\mathcal K^{\otimes3}=6,$$
and the Hilbert-space representation $\mathcal K$ is self-dual via the nondegenerate conjugation-invariant trace pairing. Hence
$$
6=\dim\operatorname{Hom}_{SU(N)}(\mathcal K,\mathcal K^{\otimes2})
=2+\dim\operatorname{Hom}_{SU(N)}(\mathcal K^0,\mathcal K^{\otimes2}).
$$
This avoids needing a particular classification of the remaining irreducibles.

Let $\mathcal V_{\mathrm{high}}$ be the orthogonal complement of the complete trivial and adjoint isotypic subspaces. It is canonically preserved by the balanced collective action, the unitary bridge maps, chart changes and the bridge forms. For a one-copy unitary $U$, its high-sector character is therefore
$$
\chi_{\mathrm{high}}(U)
=|\operatorname{Tr}U|^4-2-4(|\operatorname{Tr}U|^2-1)
=|\operatorname{Tr}U|^4-4|\operatorname{Tr}U|^2+2.
$$
This expression may be negative for individual $U$. Its pair-panel average below is nonnegative.

For the conditional same-endpoint path panels, let $u_P$ be any scalar lift of a one-copy future representative word, and define the relative character quantity
$$\mathscr E_{s,q}=
\mathbb E_{P,P'\mid s,q}\,
\chi_{\mathrm{high}}(u_P^*u_{P'}),$$
with independent conditional draws. All scalar choices cancel. On the high subspace its exact nonnegative meaning is
$$
\boxed{\quad
\mathscr E_{s,q}=\operatorname{Tr}_{\mathrm{high}}(B^{(2)}_{s,q}(t)^*B^{(2)}_{s,q}(t))\ge0 .
\quad}$$
Indeed expand the square of the matrix average and use the representation product identity. This is a true positive two-color relative path moment, not a fourth moment of a single compatible return.

By Theorem 1, with the actual uniform winding panel at the single reference fibre,
$$\mathscr E_{s,q}=
\frac1{J_{s,q}^2}\sum_{P,P'\,|\,s,q}\chi_{\mathrm{high}}
     (W_{l_P}(\xi_0)^*W_{l_{P'}}(\xi_0))
+O(N^4 e_{v,t}).$$
Both terms before the error are nonnegative, being traces of positive squared matrix averages. The trace error bound follows from Theorem 1 and $\dim \mathcal V_{\mathrm{high}}\le N^4$; no derivative bound on individual characters or replacement by a leading classical-phase sum is needed. With $t$ polynomial and $v=C\log N$ for a sufficiently large fixed $C$, the error is an arbitrarily high inverse power after increasing $C$.

Define the scalar weighted high frame excess
$$
\mathscr E_s=\sum_q p_t(s,q)\mathscr E_{s,q},\qquad
\overline{\mathscr E}=\sum_s\pi_s\mathscr E_s .
$$
On the high departing fibre the bridge survival matrix $I-H_{s,t}$ is positive, of trace $\mathscr E_s$. Thus
$$\lambda_{\min}(H_{s,t}|_{\mathrm{high}})\ge (1-\mathscr E_s)_+ .$$
In particular a genuine native estimate $\overline{\mathscr E}\le1-c$ implies an averaged high-sector bridge gap at least $c$. Combining with the independently derived positive adjoint-sector bridge estimate of TRACE-1554 (a newer result beyond the pinned main) and Doeblin burn-in from the homoclinic-translation bridge proof gives the full complementary gap after at most an additional $O(\log N)$ clock. To combine the blocks rigorously, apply the burn-in so the adjoint gap is bounded below **at every start** by a constant $a>0$, then use monotonicity of the positive bridge forms with clock. The full complement at any start has gap at least $\min(a,h_{s,\mathrm{high}})\ge a h_{s,\mathrm{high}}$ since $a,h_{s,\mathrm{high}}\in[0,1]$ (reduce $a$ if necessary). Hence averaging preserves a positive constant. If the high-frame-excess bound were established at $t=o(N/\log N)$ with the indicated memory and actual approximants, the positive bridge theorem would yield the compatible Heisenberg fourth moment. This **is only a sufficient, unproved, high-spectrum moment estimate**.

There is also a precise trace-norm interpretation. In the usual weighted-L² realization of the predecessor transfer $L$ on the complement, each forward probability block is $K_{q,s}=p_t(s,q)B_{s,q}$. The squared Hilbert--Schmidt norm of $L^t$ on the high word space is
$$
\|L^t_{\rm high}\|_{\rm HS(L^2(\pi))}^2
=\sum_{s,q}\frac{\pi_s}{\pi_q}
\operatorname{Tr}_{\mathrm{high}}(K_{q,s}^*K_{q,s}).
$$
This follows by taking the orthonormal word basis vectors with weight $\pi_s^{-1/2}$; the predecessor block equals $(\pi_s/\pi_q)K_{q,s}$. On the other hand
$$
\overline{\mathscr E}
=\sum_{s,q:p_t(s,q)>0}\frac{\pi_s}{p_t(s,q)}
\operatorname{Tr}_{\mathrm{high}}(K_{q,s}^*K_{q,s}).
$$
Thus if $|p_t(s,q)/\pi_q-1|\le\eta<1$ (the relative scalar word mixing condition after the word memory plus a primitive-symbol mixing time), these quantities are comparable with factors $1\pm\eta$. This is a nonnormal two-color echo/Gram observable. Ordinary chronological periodic traces and one-color Weyl coefficient fourth sums do not directly control it.

## 3. Exact parity--Weyl obstruction to replacing the two-color estimate by one-color flatness

Here is a transparent comparison in odd dimension $N\ge3$. It is **not** the native map or a counterexample to its BGS conjecture.

Let $T_a$, $a\in(\mathbb Z/N)^2$, be the ordinary centered finite Weyl unitaries; phases in their product formula can be arbitrary consistent conventions. Let $J$ be parity, $J|x\rangle=|-x\rangle$, on the cyclic position basis. Put $U_a=JT_a$, with $a$ uniformly distributed. Every left translate of the uniform Weyl family is an exact one-design, since
$$\frac1{N^2}\sum_a T_a X T_a^*=\frac{\operatorname{Tr}X}{N}I.$$
For every $a,b$,
$$|\operatorname{Tr}(T_bU_a)|=1.$$
Indeed the product is a scalar times $T_cJ$ for a single Weyl label $c$. The diagonal trace of a reflection-translation has just one nonzero entry because the equation $2x=c_1\pmod N$ has a unique solution at odd $N$, and the nonzero diagonal entry has modulus one. Thus normalized Weyl coordinates are **exactly flat**,
$$\sum_b|N^{-1}\operatorname{Tr}(T_b U_a)|^4=N^{-2},$$
the minimum possible for a unit vector of $N^2$ coefficients. Nevertheless $U_a^*U_c=T_a^*T_c$, whose trace has modulus $N$ only when $a=c$ and zero otherwise. The pair frame moments are exactly
$$\mathbb E_{a,c}|\operatorname{Tr}(U_a^*U_c)|^2=1,\qquad
\mathbb E_{a,c}|\operatorname{Tr}(U_a^*U_c)|^4=N^2.$$
The high excess is consequently $N^2-2$, rather than tending to zero.

More directly, the uniform collective Weyl twirl in degree two projects onto
$$\operatorname{span}\{T_b\otimes T_{-b}:b\in(\mathbb Z/N)^2\},$$
of dimension $N^2$: on the tensor of two Weyl operators the scalar adjoint character is the character of the sum of their labels, and its average is zero unless that sum vanishes. The two Haar invariants are included in this subspace. The traceless adjoint isotypic subspace has zero uniform Weyl average by exact one-design, so the remaining Weyl-invariant space of dimension $N^2-2$ lies entirely in $\mathcal V_{\mathrm{high}}$. On it the degree-two average of $JT_a$ acts unitarily as $\rho_2(J)$. Hence its positive survival Gram has eigenvalue one throughout this extra subspace and its bridge gap there is zero. This demonstrates that maximal one-color Weyl incompressibility and exact one-copy Choi positivity alone do not control the new relative moment.

**Including exact full projective group generation is still insufficient.** Choose $G\in SU(N)$ diagonal with powers dense in the determinant-one diagonal torus; choose $F\in SU(N)$ a scalar calibration of the discrete Fourier matrix. Take a mixture of the three exact one-design panels
$$
\{JT_a\}_a,\quad \{JGT_a\}_a,\quad \{JFT_a\}_a
$$
with respective weights $1-2\varepsilon,\varepsilon,\varepsilon$, uniform internally, where $\varepsilon=e^{-N}$. The mixture remains an exact one-design. The average normalized Weyl fourth sum is at most $N^{-2}+2\varepsilon$ because each normalized coordinate vector has squared-norm one. The relative matrix group contains the Weyls and $G,F$ (use the indexed identity Weyls in the panels). Its closure contains $SU(N)$: the diagonal torus is contained exactly, as is its Fourier conjugate. In the complexified Lie algebra the Fourier conjugate of a diagonal rank-one projection minus $I/N$ has every off-diagonal entry nonzero. Averaging its conjugates by the diagonal torus against individual distinct roots isolates all off-diagonal matrix units, and the traceless diagonal algebra is already present. The resulting connected Lie group is $SU(N)$. This argument uses no dimension-uniform word-length estimate.

Yet the pair fourth moment is at least $(1-2\varepsilon)^2N^2$ by just the main-panel--main-panel pairs, and the exact one-design still gives second relative moment one. Its high excess is therefore at least $(1-2\varepsilon)^2N^2-2$. On the extra Weyl-invariant subspace the degree-two average $A$ of the mixture satisfies
$$\|AX\|\ge(1-2\varepsilon)\|X\|-2\varepsilon\|X\|=(1-4\varepsilon)\|X\|.$$
Consequently $\langle X,(I-A^*A)X\rangle\le8\varepsilon\|X\|^2$ throughout that subspace, and the min-max principle gives at least $N^2-2$ high Gram eigenvalues at most $8e^{-N}$. This comparison includes exact full generated group, exact one-design, and vanishing one-color Weyl fourth sums simultaneously. It is not claimed to have the native chronological bridge law.

**Optional uniform high-mixed variant.** Replace $J$ by a suitable deterministic $V_N\in U(N)$. It can be chosen so that all three matrices $V_N,V_NG,V_NF$ have
$$\max_a |\operatorname{Tr}(T_a V_NG_*)|/N\le N^{-3/4},
\qquad
\max_{a,b\ne0}|\operatorname{tr}_N(T_a^* V_NG_* T_b (V_NG_*)^*)|\le N^{-1/4},$$
where $G_*$ runs over $I,G,F$, and $\operatorname{tr}_N=\operatorname{Tr}/N$. To prove existence, sample Haar $V_N$; each of its three fixed right translates is Haar. For the first bound $\mathbb E|\operatorname{Tr}(T_a V_N)|^{2k}=k!$ for $N\ge k$, by the same collective invariant theorem (or Haar character orthogonality). Markov's inequality at unnormalized threshold $N^{1/4}$, then the $N^2$-label union, gives probability $O_k(N^{2-k/2})$, tending to zero for fixed $k>4$.

For the second bound write $A=T_a^*$ and $C=T_b$, both traceless of operator norm one. The fixed-degree unitary Haar integration formula expands the unnormalized $2k$th absolute moment of $\operatorname{Tr}(A V_N C V_N^*)$ into sums over two permutations on $2k$ symbols. Each term is an entry of the inverse Haar contraction Gram matrix times products of traces along the two permutations' cycles (the conjugated factors use $A^*,C^*$, still traceless of norm one). The Gram matrix entries are $N^{\#\mathrm{cycles}(\sigma^{-1}\tau)}$; for fixed $k$, dividing by $N^{2k}$ yields identity plus an operator error $O_k(N^{-1})$. Thus all inverse entries are $O_k(N^{-2k})$. A surviving product of traces has no singleton cycle on either side, and so each cycle product has at most $k$ factors of size at most $N$. The integer number of terms is fixed for each $k$. The unnormalized absolute moment is therefore $O_k(1)$ and the normalized moment is $O_k(N^{-2k})$. Union over $N^4$ pairs at threshold $N^{-1/4}$ gives $O_k(N^{4-3k/2})$. Taking one sufficiently large fixed $k$ and union over the three right translates proves the claimed simultaneous existence. The formula just used is the standard unitary contraction/Weingarten integration identity; its inverse-Gram bound also follows directly by projecting the $2k$-fold tensor moment onto the permutation invariant span of TRACE-1298.

Right Weyl translations only phase-permute the trace coordinates and multiply the incoming Weyl label under conjugation by a scalar. Hence every individual member of the rare-gate mixture with this $V_N$ now satisfies the displayed uniform one-step high-mixed bound and normalized Weyl fourth sum at most $N^{-3/2}$. Pair relative products, exact group generation, one-design and the bad high frame-potential and small-gap estimates are unchanged because the shared left factor $V_N$ cancels in each relative pair. This additional comparator does not assert fixed higher powers or any of the literal cocycle's geometric conditions.

## Remaining native problem and suggested independent guards

Theorem 1 removes the need to identify a rare prescribed homoclinic pair in a symbolic bridge, and identifies the entire true pair moment with one-reference-fibre winding panels. The native high-sector excess in §2 remains an estimate of actual **two-color relative** products, or equivalently their positive bridge-Gram trace. The common true polynomial tight Choi frame of [TRACE-1293](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_common_frame_and_fixed_winding_nonpair_joining.md) is only a one-design. One-color fourth incompressibility, even uniform flatness and one-step high mixed Weyl decay, does not imply the needed two-color estimate by the comparison above. A quantitative native collective-root or other relative two-color dynamical estimate that handles the non-adjoint irreps without assuming exact stationarity is still needed. The bridge criterion concerns genuine compatible-grid averaged moments only.

Independent guards: (i) check the terminal stable composition and the signs $n=B^tb-d$, $l=-B^{-t}n$, $-P_ul=b$, $B^tP_sl=d$ on finite integer hyperbolic models; (ii) check exact Parry endpoint telescoping and that a length-$t$ path specifies precisely all length-$v$ representative factors; (iii) verify Gram trace character subtraction, including the multiplicity four via the $r=2,3$ invariant counts, and that positivity pertains to the full pair average not an individual character; (iv) exact odd-$N$ Weyl parity fixture (trace modulus one, relative second =1, fourth =$N^2$, zero-total collective Weyl invariant rank $N^2$); (v) exact finite mixture inequality $\|AX\|\ge(1-4\varepsilon)\|X\|$ and min-max consequence. Lean guards can certify the finite character subtraction, scalar probability telescoping, weighted positive trace/spectral bound and mixture error inequalities without asserting the earlier native physical holonomy theorems.


## Necessary panel size for the strong trace criterion

The character satisfies \(\chi_{\rm high}(U)=(|\operatorname{Tr}U|^2-2)^2-2\ge-2\). Self-pairs in a panel of size \(J_{s,q}\) have character \(N^4-4N^2+2\), so \(\mathscr E_{s,q}\ge (N^2-2)^2/J_{s,q}-2\). Thus \(\overline{\mathscr E}\le1-c\) requires \(\sum_{s,q}\pi_s p_t(s,q)/J_{s,q}\le(3-c)/(N^2-2)^2\). When all word states are reachable, the exact Parry endpoint telescoping and bounded Perron factor ratios imply the sum is comparable to \(\lambda^{v-2-t}\). Hence this strong trace criterion cannot succeed before \(t\ge v+4\log_\lambda N-O(1)\). This does not obstruct weaker operator-gap criteria.
