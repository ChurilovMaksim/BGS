# The local and gap laws along mixed odd prime towers

Fix a nonempty finite prime set \(P\) consisting of odd primes. Let \(N=\prod_{p\in P}p^{a_p}\) with every \(a_p\to\infty\), and use the [canonical fixed cat and prescribed kick](fixed_map_path_model.md) at real shrinking coupling
\[
 |\tau_N|N^{3/2}d(N)^{1/4}\longrightarrow0,
 \qquad d(N)=\prod_{p\in P}(a_p+1).
\]
Then the full uniform-origin local limit and the level-centered nearest-neighbor gap law are given below. This extends the [one-prime result](odd_prime_tower_local_law_20261130.md) to arbitrary mixtures of split and inert primes, including locally exceptional first lifts and non-coprime local clock orders. The prime set stays fixed, and the coupling tends to zero as specified.

For each \(p\) let \(r_p=\operatorname{ord}_p S\), \(\kappa_p=v_p((3+2\sqrt2)^{r_p}-1)\) in the quadratic coordinates, and let \(r'_p\) be \(r_p\) with all prime factors in \(P\) removed. Set
\[
 R_0=\operatorname{lcm}_{p\in P} r'_p,\qquad
 h=\frac{\prod_{p\in P}p^{\kappa_p}}{R_0},\qquad
 Q=\frac{\prod_{p\in P}r_p}{R_0}.
\]
Let \(A_p\) be independent Haar variables in \(\mathbb Z_p\), and \(Y\) an independent uniform variable on \([0,1)\). Put
\[
 c_p=\frac{(p-(2/p))p^{\kappa_p-1}}{r_p},\qquad
 m_p(x)=
 \begin{cases}
   c_p(1+v_p(x)),&2\text{ splits mod }p,\\
   c_p\mathbf1_{\{v_p(x)\ {\rm even}\}},&2\text{ is inert mod }p.
 \end{cases}
\]
Here \((2/p)\) is the Legendre symbol, and the value at \(x=0\) is immaterial. The limiting random measure is
\[
 \mathcal X=\sum_{j\in\mathbb Z}
    Q\left(\prod_{p\in P}m_p(A_p+j)\right)\delta_{h(j+Y)} .
\]
Its intensity is one, since the expected mark is \(Q\prod_{p\in P}(p^{\kappa_p}/r_p)=h\). It is not Sine₂: all finite nonzero pair separations are in \(h\mathbb Z\).

## Tensor spectrum and shared clock factors

Write \(N_p=p^{a_p}\) and \(\beta_p=(N/N_p)^{-1}\bmod N_p\). In the residue position basis the periodic odd Weyl operator for a label \((l,k)\) is the tensor product of the Weyl operators with the same local label and additive character \(e_{N_p}(\beta_p\,\cdot)\). Indeed the shift is componentwise, and for every residue \(b\) one has \(e_N(b)=\prod_p e_{N_p}(\beta_p b)\). The inverse of two in the Weyl exponent reduces to the local inverse. For each factor the nonzero unit \(\beta_p\) only changes the central character, not Weyl orthogonality or the symplectic label action. In the split model the dilation still implements the same diagonal action with this character. In the inert model the generator still permutes the periodic Weyl basis and hence has the same squared trace and support characterization. The tensor product of the corresponding bare lifts is an implementer for \(S\) at \(N\). By Weyl irreducibility it differs from \(M_N\) by a scalar. [Periodic Weyl convention and model](fixed_map_path_model.md) · [Prime-tower bare spectrum](odd_prime_tower_local_law_20261130.md#exact-arithmetic-input-and-bare-limits).

For large exponents the local periods are \(s_p=r_p p^{a_p-\kappa_p}\), and the global period \(r=\operatorname{lcm}_p s_p=R_0\prod_p p^{a_p-\kappa_p}\). The latter identity uses the eventual dominance of each growing \(p\)-valuation over the bounded valuations in the other local periods. After common rotations, local site indices are \(j_p\bmod s_p\); tensor products map them to the global site
\[
    j=\sum_{p\in P}(r/s_p)j_p\bmod r .
\]
The map is onto: the generating multipliers \(r/s_p\) have greatest common divisor one. Every fiber therefore has size \(\prod_p s_p/r=Q\).

Let \(B_p=\max_{p'\ne p}v_p(r_{p'})\) (zero when there is no such prime) and \(L_p=a_p-\kappa_p-B_p\). Eventually \(L_p>0\). In the displayed sum the \(p\)-th multiplier \(r/s_p\) is a \(p\)-adic unit and all others are divisible by \(p^{L_p}\). A global site is called good if \(v_p(j)<L_p\) at every \(p\). On every fiber over a good site one has \(v_p(j_p)=v_p(j)\) separately for each \(p\). By the exact local layer computations the local mark there is \(m_p(j_p)=m_p(j)\). In particular, each local terminal correction is supported on \(p^{a_p-\kappa_p}\mid j_p\): split layers below \(\kappa_p\) map into that subgroup; inert layers below the retained folded orders map there as well because their original indices are all divisible by that power and it divides \(s_p\). Thus the exact multiplicity of every good global site is \(Q\prod_p m_p(j)\), even when local clock orders overlap.

The fraction of globally bad sites is at most \(\sum_p p^{-L_p}\). In addition their total multiplicity is \(o(N)\): badness at \(p\) is equivalent on each fiber to its \(p\)-th index being divisible by \(p^{L_p}\), and there are only \(s_p/p^{L_p}=O_P(1)\) such local indices. Their multiplicities are \(O_P(a_p+1)\) each by the exact local layers. Hence the fraction of tensor levels above all bad sites is at most \(\sum_p O_P((a_p+1)/N_p)\). These two bounds have different uses; site-count control alone would not suffice for a level-centered quantity.

## Random origin and the gap probabilities

Represent the common uniform origin by an integer part modulo \(r\) and an independent fractional shift of the \(h\)-grid. Its residue classes modulo \(p^{L_p}\) couple to the corresponding independent residues of \(A_p\) exactly by CRT, since their product divides \(r\). Each fixed \(j\) has the predicted multiplicity except on the union of the bad residue classes. The probability of disagreement on any fixed bounded interval tends to zero because it meets only a bounded number of sites. This gives the bare uniform-origin limit.

For the level law let \(I_j=\mathbf1_{\{\prod_p m_p(A_p+j)>0\}}\). Forward gaps are ordered cyclically with individual eigenlevels counted with multiplicities. The limiting mass of zero is
\[
 1-\frac{\Pr(I_0=1)}{h}
   =1-\frac1h\prod_{\substack{p\in P\\2\ {\rm inert}\bmod p}}\frac{p}{p+1}.
\]
The mass of \(h d\), \(d\ge1\), is
\[
 \frac1h\Pr(I_0=I_d=1,\ I_1=\cdots=I_{d-1}=0).
\]
Indeed there is one positive gap per occupied site and its length depends only on the next occupied site; the zero remainder is the complementary fraction of all \(N\) gaps. For any fixed \(d\), count the \(d+1\) windows of site marks by the same residue coupling; \(r/N=1/h\) supplies the normalization. There are no positive limiting gaps beyond \(h D\), where \(D\) is the product of the inert primes (empty product one). Every block of \(D\) sites contains a site having all inert residues nonzero, and every bad-site failure in such a block occurs on a fraction \(o(1)\) of starts. The limiting weights are rational: for each \(p\) condition on residues mod \(p^L>D\), so at most one test site has valuation \(\ge L\); the remaining high valuation's parity has an explicit geometric probability.

For example \(P=\{3,7\}\) has \((r_3,\kappa_3)=(4,1)\), \((r_7,\kappa_7)=(3,1)\), \(Q=3\), \(h=21/4\). The exact local prediction has marks \(6(1+v_7(A_7+j))\mathbf1_{\{v_3(A_3+j)\ {\rm even}\}}\), and the level gap masses are \(6/7,2/21,1/21\) at \(0,21/4,21/2\). The shared factor three in the two clocks contributes the fiber size, not an extra independent grid. For \(P=\{3,5\}\), with both primes inert, the same residue formula gives masses \(5/6,4/45,1/18,1/45\) at \(0,15/4,15/2,45/4\). The positive probabilities there come from unnormalized occupied-site event probabilities \(1/3,5/24,1/12\) at one, two and three steps: enumerate the \(A_3\bmod27,A_5\bmod25\) classes, giving the exceptional high-residue marks probabilities \(1/4\) and \(5/6\), respectively, and count the first occupied successor within 15 steps.

## Transfer to the original kicked spectra

The [literal odd chronological block bound](log_free_chronological_return_20261130.md#common-bounds-for-the-fourth-moment-and-the-full-chronological-commutator) gives
\[
 A_0=O_P(|\tau_N|N^{3/2}),\qquad Z=O_P(\tau_N^2 N^3\sqrt{d(N)})
\]
because \(K(N)=\prod_{p\in P}(1+1/p)\) is fixed. Under the hypothesis both vanish, so the normalized squared power differences are \(o(1)\) uniformly for \(j\le r\) by the [balanced expansion](log_free_chronological_return_20261130.md#a-quadratic-trace-expansion-which-does-not-accumulate-errors-at-each-scale). For the largest even \(J\le r\), we have \(N/J\to h\). The [capped comparison](capped_window_count_transfer_20261130.md#a-finite-comparison-for-arbitrary-unitaries) transfers each local Laplace functional and count law; the [sorted-gap transfer](dyadic_gap_law_20261130.md#transport-handles-sorted-gaps-and-ties) transfers bounded Lipschitz gap tests because the mean capped unfolded matching distance tends to zero. Neither statement extends to fixed nonzero \(\tau\) from this argument.
