# Native raw signed-reversal macroblock classification and canonical sign-distinct reduction

**Registry:** BGS-TRACE-1938. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Twelfth-wave actual theorem.** In the original one-copy physical coordinate-offset path expansion of \(|\operatorname{Tr}U_N^m|^2\), complete repeated macroscopic coordinate-offset records may now be classified up to simultaneous sign reversal of every offset. Using the proved actual collective total-hop complementary logarithmic gap (TRACE1931) and the equal-offset critical gap (TRACE1909), all same-sign repetitions and all multiplicities at least three are stretched-exponentially small in their specified tensor sectors. Opposite-sign pairs have a genuine rank-one Bell limit on the traceless tensor. Their chronological closure with arbitrary free seams and arbitrary singleton blocks has an exact antipodal matching formula, uniformly O(1) even when the seam clocks are long. Finite signed equality-pattern subtraction consequently gives a new actual canonical reduction: retaining only nonzero full macroblock records mutually distinct even modulo whole-record sign reversal changes the canonical normalized statistic by O(1/N), for any fixed prescribed equal-length macroscopic block placement. The remaining sign-distinct unmarked interference is **not evaluated**.

## 1. Native setup, exact records and known gaps

Use the literal unchanged U_N at tau=10^-80, large odd N (in particular the intended 41^n tower), and Q=Ad U_N on End with ordinary Hilbert--Schmidt inner product. Write normalized scalar u=I/sqrt N and K=u^perp, D=N²−1. The actual physical coordinate-offset projections P_c of TRACE483 retain |j><j+c|, c mod N; they and Q reduce scalar and traceless subspaces, Q u=u, P_0 u=u, P_c u=0 for c!=0. In this proof Q,P_c without further notation are restricted to K except when explicitly discussing the full scalar contribution; Q on K remains unitary. For a full offset record w=(c_0,...,c_{d−1}), define its exact one-copy path operator
\[
        B_w=P_{c_{d-1}}Q\cdots P_{c_0}Q,\qquad
        -w=(-c_0,\ldots,-c_{d-1}).                         \tag{1}
\]
All native coordinate and phase conventions are kept; this is precisely the chronological full-offset record of TRACE1911, not a histogram or approximate position mask. At odd N, w=−w iff w=0 (identically zero record). The complete projection resolution gives sum_w B_w=Q^d. TRACE483 gives a uniform one-copy traceless contraction \(\sup_{c,c'}\|P_{c'}QP_c\|\le\kappa_0<1\) for sufficiently large N. Thus \(\|B_0\|\le\kappa_0^{d-1}\), first step included, and the same one-copy bound for every record; no dimension factor is needed for op norm.

On K⊗K use \(V_2=Q\otimes Q\),
\[
      P_-=\sum_cP_c\otimes P_c,\qquad P_+=\sum_cP_c\otimes P_{-c}.
\]
The actual prior gaps are:
- TRACE1909: on ran P_- in K⊗K, the equal-offset transfer A_-=P_- V_2 P_- satisfies \(\|A_-^2\|\le1-c_- N^{-2/3}\), c_->0 fixed at the actual literal map.
- TRACE1931: on the **full** two-copy End, the total-hop P_+ transfer has the two exact reducing fixed directions I and physical Swap; on their orthogonal complement its two-step norm is ≤1−c_+/(log N)^2, c_+>0 fixed. Restriction to its intersection with K⊗K gives the precise one-Bell-direction gap used below. These are maintained actual norm estimates on the exact projectors, not on a modified aperture; no high-order tensor norm assumption needed here.

Let e_1,...,e_D be an orthonormal basis of Hermitian traceless matrices; it is a real orthonormal basis of the Hermitian real subspace and a complex orthonormal basis of K. In that basis Q is real orthogonal, since conjugation preserves Hermitian matrices and their real Hilbert--Schmidt products. Put
\[
                         \omega=D^{-1/2}\sum_{i=1}^D e_i\otimes e_i .       \tag{2}
\]
This is the normalized maximally entangled vector in the two traceless End factors, fixed by Q⊗Q. On the full two-copy End the usual physical swap tensor is \(\mathrm{Swap}=\sum_{a,b}E_{ab}\otimes E_{ba}=u\otimes u+\sum_{i=1}^D e_i\otimes e_i\). This identity follows by orthonormal-basis invariance of the tensor pairing H⊗H*; no choice of complex-conjugating basis gauge. Normalized physical Swap/N consequently has component \(N^{-1}u\otimes u+(\sqrt D/N)\omega\). Both full fixed vectors (normalized identity and normalized Swap) belong to ran P_+; the latter also directly because paired coordinate offsets in E_ab⊗E_ba are opposite. P_+ and V_2 preserve the scalar/traceless tensor splitting. Therefore on K⊗K their full exact fixed span intersects in precisely the line C omega, and the TRACE1931 two-step estimate applies on ran P_+ orthogonal to omega. Its orthogonal projection Π_ω is reducing for A_+, also fixed by the adjoint. No trace inner product or tape-swap trace insertion is confused with this Bell projection.

## 2. A nested projection loss lemma and all imposed signed classes

We first record an elementary loss comparison that preserves the two-step gap scale under adding extra equality constraints. Let V be any unitary, P≤R orthogonal projections, A=RVR restricted to ran R, B=PVP restricted to ran P. For unit x∈ran P write y=PVx and z=RVx. Define
\[
 L_1=\|(I-P)Vx\|^2,\qquad L_2=\|(I-P)Vy\|^2.
\]
Then \(1-\|B^2x\|^2=L_1+L_2\). The first R-loss is at most L_1, and z−y=(R−P)Vx has squared norm ≤L_1. The second R-loss is
\[
 \|(I-R)Vz\|^2\le2\|(I-R)Vy\|^2+2\|(I-R)V(z-y)\|^2
                   \le2L_2+2L_1.
\]
Thus
\[
              1-\|A^2x\|^2\le3(1-\|B^2x\|^2).            \tag{3}
\]
If ||A²||≤1−delta with 0<delta<1, (3) implies ||B²||≤sqrt(1−delta/3)≤1−delta/6. Indeed 1−(1−delta)^2≥delta. This compares **losses** rather than subtracting square-root norm errors, and keeps the original gap exponent under arbitrary subprojections. No claim that ||B²||≤||A²|| in general is used.

For one imposed sign class of s≥1 block positions, pick prescribed relative signs \(\epsilon_i\in\{+1,-1\}\), with representative sign positive, and define the full tensor sum over **nonzero** records
\[
  M_{\boldsymbol\epsilon}(d)=\sum_{w\ne0}\bigotimes_{i=1}^s B_{\epsilon_i w},\qquad
  \Pi_{\boldsymbol\epsilon}=\sum_c\bigotimes_{i=1}^s P_{\epsilon_i c} .      \tag{4}
\]
All factors act on K, and each summand in the latter projector is orthogonal to the others; s=1 gives identity. With V_s=Q^{⊗s}, expanding at every column date gives exactly
\[
 M_{\boldsymbol\epsilon}(d)=(\Pi_{\boldsymbol\epsilon} V_s)^d
                                      -B_0^{\otimes s}.                   \tag{5}
\]
The zero subtraction is the same tensor B_0 for every sign. Each actual M has norm ≤1+κ_0^{s(d−1)}, uniformly in all sign choices at fixed s.

Classify (5) as follows.

* A singleton has \(M=Q^d-B_0=Q^d+O(\kappa_0^{d-1})\) in op norm (the choice of sign of the unused representative is irrelevant).
* An opposite-sign pair has projector P_+ in either order. The exact fixed-line identity and the complementary TRACE1931 norm gap give
\[
                 M=\Pi_\omega+O(e^{-c d/(\log N)^2}+\kappa_0^{2(d-1)})     \tag{6}
\]
in op norm for d≥3, reducing c if necessary. Specifically \((P_+V_2)^d=A_+^{d-1}P_+V_2\), first projection into its range, and \(\Pi_\omega P_+V_2=\Pi_\omega\) since both adjoints fix omega. Remaining norm powers contract as claimed. This is the actual true opposite-sign whole-record tensor, not a squared-magnitude approximation of the individual B_w.
* A same-sign pair has projector P_- (both relative signs negative is the same sum), and TRACE1909 gives norm \(O(e^{-c d N^{-2/3}}+\kappa_0^{2(d-1)})\).
* Any s>=3 has two equal relative signs by pigeonhole. On those two tensor factors put the same-offset projector P_-, with identity on the other factors (a chosen permutation of the s factors is harmless); call this R. The full sign-class projector P=Pi_epsilon is a subprojection of R. The V_s compression on ran R is exactly A_- tensor Q on the other s−2 legs, so its two-step norm is ≤1−c_-N^-2/3. The nested comparison (3) transfers the same gap scale to P. The same first-step and zero-record handling proves
\[
                 \|M\|\le O(e^{-c d N^{-2/3}}+\kappa_0^{s(d-1)})            \tag{7}
\]
for every such class. No unproved all-s collective complementary gap is invoked; any future one is a different stronger input.

For d in any fixed positive macroscopic band, (6) errors and all suppression errors in (7) are at most C exp(−cN^{1/3}); in (6) the actual error is even smaller eventually. All norm estimates here concern the sign-reversed **full** record class before chronological closure. They do not purport to apply to arbitrary label-dependent weights or soft matches.

## 3. Chronological seam graph for all surviving imposed patterns, including singletons

Prescribe k fixed, disjoint ordered blocks of d steps in a single length-m cyclic physical Q history, indexed a=1,...,k, separated by deterministic free seam lengths b_a>=0 (immediately after block a), with m=kd+sum_a b_a. Assume d≥a_1 N for fixed a_1>0, m in a fixed positive bounded macroscopic band. The full signed selected subtotal in K is the trace of the product of those actual per-block B operators with the free seam powers Q^{b_a} between them. The exact cyclic permutation tensor identity of TRACE1911/1923 embeds this trace into K^{⊗k}: sum independently over prescribed sign classes, group their tensors (5) by a permutation of factors, and close the original cyclic wire with the tensor product of seam powers and the cyclic replica permutation. The terminal factor is a norm-one unitary and trace prefactor at most D^k. This is just the identity Tr[R_k(C_k⊗...⊗C_1)]=Tr(C_k...C_1) in its fixed chronological orientation, with seams multiplied after each C_a. Alternatively expand all boundary matrix entries directly, as we do for the leading terms below. No separate cyclic wrap record match is imposed through a free seam.

If there is any class of size>=3 or any same-sign pair, (7) and the other bounded factors suppress the exact weak imposed subtotal by O_k(D^k e^{-cN^{1/3}}) (constants fixed order and band). Otherwise each nonsingleton class is an opposite-sign pair and all other blocks are singletons. Replace each paired tensor by its exact Bell leading projection (6), and singletons by Q^d. Telescoping costs at most O_k(D^k e^{-cN^{1/3}}), by the norm-one leading factors and uniformly bounded error factors at fixed k. We now compute the leading scalar, not merely its trace-norm bound.

Suppose q>=1 is the number of opposite-sign pairs, with 2q paired block positions in chronological cyclic order \(a_1,\ldots,a_{2q}\); their induced perfect matching is pi on these 2q positions. Collapse every intervening singleton Q^d and free seam Q^{b_a} along the original chronological cycle (all are powers of the same Q). Let g_t>=0 be the total number of these free steps from the output of paired block a_t to the input of next paired block a_{t+1}, indices mod 2q. It includes all free seams on that interval and all singleton block lengths there, but not the lengths of the paired blocks themselves. The paired internal transfers are now represented by their Bell projector and no extra Q^d factor on those paired blocks. This collapse is exact for the leading tensor, and g_t may be macroscopic or zero.

In the Hermitian ON basis used in (2), a paired leading projector has matrix entries
\[
 D^{-1}\,\delta_{x_a,x_b}\delta_{y_a,y_b}
\]
for the two inputs (x_a,x_b) and two outputs (y_a,y_b); all entries real. Thus each matched class contributes one input variable and one output variable in [D], with a normalization factor D^-1. For the chronological connection y of paired position a_t to x of a_{t+1}, the seam entry is \((Q^{g_t})_{x_{\mathrm{class}(t+1)},y_{\mathrm{class}(t)}}\). The exact leading scalar is D^-q times the sum over the q input and q output variables of the product of these 2q entries. This is the precise Bell loop contraction; no trace-square or positivity shortcut.

Its boundary graph is bipartite between input and output class variables, every vertex has two edges, one for each paired occurrence of that class. Therefore it is a disjoint union of even cycles (including two parallel edges), say c cycles. The product sum along each cycle is the ordinary trace of the product of its edge matrices, transposing those traversed backward. Every edge matrix is real orthogonal Q^{g_t}, so that trace is at most D in absolute value (transpose is the inverse). Different cycles factor. We obtain
\[
               |Z_{\rm leading}|\le D^{c-q}\le1.                       \tag{8}
\]
No dimension of the singleton tensor factors remains; they have been exactly collapsed as actual free powers. If c<q the bound is <=D^-1. If c=q, every component is a double edge: chronological successor in the induced 2q paired cycle carries pairs to pairs. Equivalently pi commutes with the 2q-cycle; since its centralizer consists of its own rotations and pi is a fixed-point-free involution, this means uniquely pi(t)=t+q mod 2q (antipodal in the **induced order of paired positions**, not in the original k positions with singleton blocks included).

In that case take reps t=1,...,q. The seam t and its matched seam t+q have common input variable and common output variable, so their two entries multiply with the SAME row and column. Since Q is real orthogonal, the sum on a double-edge component is exactly the Hilbert--Schmidt product \(\sum_{x,y}(Q^{g_t})_{xy}(Q^{g_{t+q}})_{xy}=\operatorname{Tr}_{\mathcal K} Q^{g_t-g_{t+q}}\). Hence
\[
 \boxed{\quad Z_{\rm leading}=\prod_{t=1}^q
             \frac{\operatorname{Tr}_{\mathcal K}Q^{g_t-g_{t+q}}}{D}
        =\prod_{t=1}^q\frac{|\operatorname{Tr}U^{g_t-g_{t+q}}|^2-1}{N^2-1}
            \quad\text{in the induced antipodal case}.\quad}            \tag{9}
\]
Negative powers use unitary inverses; at zero difference each factor is exactly one. The second equality is the full one-body adjoint trace minus its one scalar eigenvalue. The seam powers and singleton factors have not been treated as positive transition matrices; their precise free trace is retained. Non-antipodal cases have bound D^-1, not a claim that arbitrary boundary products are positive. Equations (8)–(9) work for every fixed opposite-pair+singleton imposed relation, arbitrary chosen positions/free seam lengths, q>=1, and any allowed d. For q=0 there is no such gain: replacing all singleton sums by Q^d gives the actual unmarked Tr_K Q^m, up to the exponentially small zero-block exclusion error.

For example two matched chronological blocks w and −w with no other matches have leading normalized traceless trace at the difference of the two remaining chronological gap lengths. If the gaps are equal their raw signed subtotal tends to 1. This is a genuine sign-reversed record contribution to the original physical coordinate-path trace, distinct from the suppressed two equal-sign records. For r=2q fully opposite-paired blocks with no singleton and equal paired seams, only the antipodal pairing survives to leading one; unlike simultaneous separate traces, there is no extra Wick multiplicity in this one closed chronological wiring. With singleton blocks, induced antipodality may be compatible with unequal original spacings and the trace factors in (9) remain the actual ones.

## 4. Exact sign-equivalence partition subtraction

Restrict all k marked block records to be nonzero. For each tuple of records define its exact relation a~b iff w_a=w_b or w_a=−w_b. It is an equivalence partition with a uniquely determined relative orientation inside each class, once the smallest index is chosen as positive representative. Odd N ensures uniqueness because a nonzero record cannot equal minus itself. An imposed signed partition specifies its classes and those relative signs but allows different class representatives to be equal up to sign. Its exact version also requires them inequivalent. Every tuple of nonzero records has exactly one such exact signed partition.

The exact score of any signed partition is obtained from its imposed score by INCLUSION-EXCLUSION over the finite events that two distinct chosen class representatives agree with sign + or with sign −. There are at most \(2\binom{k}{2}\) events, so the total coefficient sum is bounded by the fixed constant 2^{2 binom(k,2)}, independent of N and d. For an intersection of such events build a signed graph on the representative classes. A cycle whose product of relative signs is negative forces w=−w in that connected component, impossible for the nonzero records at odd N, and its intersection is empty. Otherwise each connected component fixes all signs relative to one representative (path products well-defined), yielding exactly another imposed signed partition formed by merging the original classes. Distinct graph components are independent nonzero representative choices. This is exact constraint logic, not a sign-blind Möbius expansion that could count inconsistent cycles.

Every coarsening of a partition with at least one repeated class still has a nonsingleton class. If an imposed class of the coarsened partition has size≥3 or two equal orientation signs, (7) suppresses its raw subtotal as above. Otherwise at least one opposite pair survives and (8)–(9) bound its raw subtotal by 1+O_k(D^k e^{-cN^{1/3}}), independent of how many singleton classes remain. Consequently the exact signed score of EVERY specified nonzero-record partition with a repetition up to sign is O_k(1), uniformly in N and the chosen clocks/free seams. For a finer explicit formula, when an original partition already contains only opposite pairs and singletons, the only nonsuppressed coarsenings merge disjoint pairs of its singleton classes with opposite signs. Each such pair uses precisely one negative equality event of the inclusion-exclusion graph; extra edges would either make a larger class or be inconsistent. Thus the leading exact score is the alternating sum over these partial opposite matchings of singleton positions, with coefficient (−1)^{number of extra pairs}, and each term is computed by (8)–(9). For an original suppressed class, every consistent coarsening likewise has a suppressed class, so the exact score is stretched-exponentially small. No cancellation is assumed between independent signed patterns.

At fixed k the number of exact signed partitions is bounded, e.g. by 2^k k^k, including every orientation choice. They are disjoint path families on all nonzero records. Their complete repeated-up-to-sign union therefore has actual signed subtotal O_k(1) per clock, even allowing bounded coefficients depending only on the exact signed partition (use the corresponding finite sum of absolute pattern scores). The remaining all-singleton pattern is the sign-distinct full-record remainder, not estimated by the Bell bound. This evaluates no arbitrary weights depending on within-record phases or partial offset histories; the exact equality patterns were essential to the tensor inversion.

## 5. Original canonical reduction, with zero-block and scalar handling

On the traceless one-copy space consider also the actual union that at least one of the k prescribed entire marked blocks has identically zero offset record. For any imposed set of such zero blocks, sum all OTHER block records freely to Q^d and all free seams to Q^{b_a}. Each term in the finite inclusion-exclusion for the union contains at least one B_0 of norm≤κ_0^{d−1}, all other factors contractions. Its signed chronological trace has modulus ≤D κ_0^{d−1}. Summing the at most 2^k−1 terms makes this union exponentially small at d~N. This directly controls the zero-block union on K; no assumption about a zero-record trace being exactly zero was made.

For clarity the full End scalar component is handled separately, not by using any of the K gaps on it. It contributes exactly 1 to the full identically zero offset word (all offsets over the whole clock zero), and zero if any offset is nonzero. If all marked block records are nonzero the scalar is automatically absent, even with arbitrary free seams. Thus the retained family of nonzero and **sign-distinct** full records has the same signed path sum whether on full End or on K. On all full paths \(\operatorname{Tr}_{\rm End}Q^m=|\operatorname{Tr}U^m|^2=1+\operatorname{Tr}_{\mathcal K}Q^m\). Combining the exact disjoint decomposition into zero-block union, repeated-up-to-sign nonzero patterns, and the retained sign-distinct nonzero family, let \(Z_{\rm sd}(m)\) be the actual original raw coordinate-path subtotal for that retained family, free seams unmarked. Then uniformly on any fixed positive macroscopic clock band, at any fixed deterministic placement satisfying d>=a_1N,
\[
                 \boxed{\quad |\operatorname{Tr}U_N^m|^2
                                  =Z_{\rm sd}(m)+O_k(1).\quad}        \tag{10}
\]
The error includes the exact scalar 1, all exponentially small zero-block terms, and the finite signed repeated-equivalence subtotals O_k(1). It does not assert a pointwise small error after division by N rather than no normalization; at the actual canonical averaging scale it is enough for the following reduction.

For the native canonical test (literal w(t)=16(1−4|t−3/2|)_+², or any uniformly bounded fixed compact positive clock weight), V_N=N^-2 sum_m w(m/N)|Tr U_N^m|², there are O(N) clocks. For any fixed k≥2 prescribe such blocks and free seams deterministically for each clock in the band (e.g. d=floor(m/k) and one free remainder, making it valid also for prime clocks). Then (10) gives
\[
                    \boxed{\quad V_N=
              N^{-2}\sum_m w(m/N)Z_{\rm sd}(m)+O_k(N^{-1}).\quad}   \tag{11}
\]
The selected family changes with the actual clock and block specification; no averaging over specifications or phase twisting was used. This is an actual new deterministic reduction of the original **unmarked weighted canonical statistic** to the sign-distinct full-block-record remainder, stronger than sign-blind elimination of repeated equal words alone. It does not evaluate that remainder. The order O(1) protected reversal-pair subtotals are consistent with their being negligible after canonical normalization (there are O(N) clocks and N^-2). Their sum over arbitrarily many overlapping block placements was not estimated here; (11) applies to any one deterministic fixed-k choice per clock, not all such unions. No growing-k, broad monitoring, approximate word equality, nonzero pure phase bias, or BGS conclusion is asserted.

**Dependencies.** Exact raw adjoint-coordinate word expansion and one-copy gap TRACE483; exact chronological macroblock tensor identity TRACE1911; true equal-offset critical gap TRACE1909; actual collective total-hop logarithmic gap TRACE1931. Their full statements are maintained native results. New proof: nested projection loss comparison (3), traceless Bell limit (6), signed consistency and finite inclusion-exclusion, actual chronological contraction (8)–(9), and canonical normalization (10)–(11). No all-order collective gap or external mathematical theorem is assumed. The finite and Lean companions verify constituent arithmetic/wiring only, not the native analytic gaps or the unmarked remainder.
