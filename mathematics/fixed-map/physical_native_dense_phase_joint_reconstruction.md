# Joint reconstruction from the matrix alone: a sharp raw obstruction even on perfect matchings

**BGS-TRACE-637**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after **bgs_20261212_global_assignment_XIV.md** (XIV), I, IV, V, [physical_native_dense_phase_sharp_information_exponent.md](physical_native_dense_phase_sharp_information_exponent.md) (F), and **bgs_20261212_transverse_pair_zoom_weibull.md** (T §2). No other root is provided to the observer in this result. The construction is geometric and uses the actual nonisometric physical map, not an ensemble of perturbed maps. No assertion is made for the unmasked coherent sum.

## 1. Statement

Use the notation of XIV: fixed physical \(\tau=10^{-80}\), odd \(N\to\infty\), \(m\asymp N\), rooted weights \(w(x)=|\beta(x)|/Z_m\), phases \(\zeta(x)\), independent \(x,y\), and the labelled matrix \(\mathcal E=(1_{\{d(F^i x,F^j y)\le\delta\}})_{i,j\bmod m}\) at \(\delta=m^{-\alpha+o(1)}\), where \(1/D_1\le\alpha<1/D_{1/2}\). In particular \(.499<\alpha<.501\). Put \(G_*=q_t+\alpha b_t=\alpha f_t\), \(\alpha D_t=1\), as in XIV; \(1-10^{-55}<G_*<1\). These strict bounds follow from F (F1), or directly I §1 and strict pressure curvature.

Let \(\mathcal J\) be the event that the **ordered pair of rooted physical period-\(m\) points** \((x,y)\) is uniquely determined by the matrix alone, among all such pairs. These are periods dividing \(m\), including boundary roots. Let \(\mathcal A\) be any one of: perfect matching \(\mathcal M\); no empty row or column \(\mathcal U_x\cap\mathcal U_y\); no empty row \(\mathcal U_x\); or no empty column \(\mathcal U_y\). Then
\[
 \boxed{
 \Pr(\mathcal J\cap\mathcal A)=\exp[-m^{G_*+o(1)}].
 }
 \tag{J1}
\]
For arbitrary integer harmonics \(k,l\), even varying, uniformly,
\[
 \sup_{|G|\le1}
 \left|\mathbb E[\zeta(x)^k\zeta(y)^l
                  G(\mathcal E)1_{\mathcal A}]\right|
              =\exp[-m^{G_*+o(1)}].
 \tag{J2}
\]
The exponents in these displays concern the asymptotic power of the negative logarithm, not a sharp coefficient. In particular with the actual raw first pair harmonic,
\[
 \boxed{
 \sup_{|G|\le1}
   \left|\sum_{x,y}\beta(x)\overline{\beta(y)}
                 G(\mathcal E)1_{\mathcal A}\right|
       = Z_m^2\exp[-m^{G_*+o(1)}].
 }
 \tag{J3}
\]
Consequently even with no support restriction the supremum has logarithmic growth rate \(2P\) per date. This last assertion is about its leading exponential rate only; it does not identify the sharp subleading exponent without a support restriction. All statements persist on restricting to distinct primitive orbits.

The upper bound in (J1) is (XIV1). The lower bound for \(\mathcal M\) implies all four. Since these are matrix events and a unique fibre admits exact phase alignment by a matrix test, (J2) then follows by sandwiching between \(\Pr(\mathcal J\cap\mathcal M)\) and \(\Pr(\mathcal A)\). This proves (J3) and the unrestricted growth rate by \(Z_m=e^{mP}(1+O(1/N))\). The discarded positive probability of imprimitive or identical-orbit roots is \(O(e^{-c m})\) by I §1, negligible here. The test establishing the lower bound is not asserted to be computationally efficient, local or specified independently of the sector phases.

The problem is thus geometric: construct enough pairs having both a perfect matching and unique joint realization. The method is a common deterministic catalogue of orbit segments, with a much longer freely chosen word in each orbit. Shifted **binary** comparisons force every alternative realization of the catalogue to induce an almost-commuting map of the torus. It corrects to the affine centralizer in the bare dynamics. Carefully included test pairs rule out every nonidentity candidate. This pins the catalogue to much better than the comparison tolerance, after which the other dates are forced by ordinary expansivity.

## 2. Scales, coding and the marked catalogue

Use the small mixing one-step Markov coding of T §2, carried by the structural conjugacy \(\mathscr H\) from \(L_0=S^{-1}\) to \(F\). Use fixed short rectangles of diameter \(<r_*/4\) in the physical metric. There is a symbol \(*\) with an allowed constant word. Indeed the bare map has four fixed points, and the original pair of horizontal and vertical boundary spines in T §2 are on irrational-slope lines through zero, hence the only rational point on them modulo the lattice is zero. Their finitely many refinements under the bare dynamics have the same property. Any other fixed point is interior and gives a constant word. Choose by primitivity a fixed number \(p\) of connector letters joining \(*\) to each possible starting symbol, and each possible ending symbol to \(*\), depending only on the respective symbol. For \(*\) itself choose constant connectors. A template \(P(v)\) for any nonempty admissible word \(v\) consists of the word with these two connectors, surrounded on both sides by the constant symbol. Its distinguished main span is the occurrence of \(v\), not the connectors.

Set
\[
 h=\lfloor .08\log m\rfloor,\quad
 s=\lfloor .25\log m\rfloor,\quad
 D_0=\lceil 2\log m\rceil,\qquad
 b=m^{-.12}.
\]
In each of the two cyclic lists we will have the same prescribed catalogue of templates. Use constant pads of at least \(10D_0\) symbols between consecutive connector pairs, i.e. between the end connector of one main span and the start connector of the next. The occurrence of a template includes all its letters and enough padding to read every interval of radius \(D_0\) near its main span. Apart from one much longer free word, to be described below, all main spans have \(O(\log m)\) length. Include also a template for every nonempty contiguous subword of every prescribed main span of the catalogue, using its own canonical connectors. This rule closes under taking further subwords. It costs a factor at most \(O((\log m)^2)\) in template count. It does **not** apply to every subword of the long free word.

First include every admissible word of length \(\le2h+2p+4\). For each word \(w\) of length \(2h+1\), its canonical prototype \(z_w\) is the central physical point of the two-sided code \(P(w)\) with infinite constant pads. The prototypes form a \(C5^{-h}\)-net, since every point has a code whose central \(2h+1\) letters define such a word. The actual occurrence of this prototype at the center of the distinguished catalogue template differs by at most \(C5^{-D_0}\). This follows from the two-cone estimate I §1; in general a common centered radius \(a\) of letters gives distance \(\le C5^{-a}\).

For every pair of prototypes within \(b\), include a local product point \(v\) on the stable plaque of the first and the unstable plaque of the second, by a centered word of length \(2D_0+1\) coding \(v\). The plaques in T §2 are uniformly transverse Lipschitz graphs, so \(v\) is within \(C b\) of each prototype. Its forward separation from the first and backward separation from the second at date \(s\) are at most \(C b5^{-s}\) by cone contraction along those plaques. The centered codes in the catalogue guarantee at these dates an additional error at most \(C5^{-(D_0-s)}\). Both errors are \(o(\delta)\), since \(.12+.25\log5>.501\). The number of prototype words is \(O(e^{2Hh})=O(m^{.283})\) by the zero-potential Gibbs word estimates, \(H=\log(3+2\sqrt2)\). Thus the number of these extra templates before subword closure is \(O(m^{.566})\).

Two further parts of the catalogue are described in §§5–6: discriminator pairs for finitely many candidate affine maps, and a covering of heavy spatial cells. Every such point is included by a centered length-\(2D_0+1\) code, with all subwords as above. Finally the first and last \(4D_0+1\) letters of the long free word will be fixed, and copies of both these words with all their subwords are included in the catalogue. The free word itself has the same end connectors and constant pads as any template. We can choose the total catalogue length in advance by allocating a sufficiently large budget, using the unused positions as additional constant padding.

## 3. How binary comparisons link every prescribed date to a prototype

Consider any two lists containing the specified templates at the indicated dates and any two alternative period-\(m\) roots realizing exactly the **same labelled matrix**. Claims about the alternatives in this section use only this matrix equality, not any symbolic relation between the alternatives and the originals.

First observe: whenever an occurrence in the first list and an occurrence in the second have identical letters on the relative interval \([-h,D_0]\), the comparison at their respective offsets \(+s,+s\) is a hit. Indeed they agree there to centered radius \(\min(s+h,D_0-s)\), and \(.33\log5>.501\). Similarly a common interval \([-D_0,h]\) guarantees a hit at offsets \(-s,-s\). In either case the two alternative central positions have distance at most
\[
                     \delta\,5.829^s=O(m^{-.057})
 \tag{J4}
\]
by I §1, since \(.499-.25\log(5.829)>.057\). This estimate uses only the alternative **actual positions** and the hit, not the original code. Comparisons are always between different lists. On chains of such links one may alternate copies of a template in the two lists; its central representatives at the same relative date have a direct comparison whenever their centered words of radius \(D_0\) agree.

Write \(Z_w\) for the alternative position corresponding to the chosen prototype occurrence in the first list. We claim every date of the prescribed catalogue, including connectors and pads, and the dates within \(D_0\) of either end of the free word, have alternative positions within \(C m^{-.057}\) of \(Z_w\), where \(w\) is the **original** centered short word at that date.

Here are explicit links, to address especially the extra templates themselves. Around a date \(j\) in the catalogue, the displayed word of radius \(D_0\) involves at most one main span and its connectors, other than constant padding; write that template as \(P(v)\). If no nonconstant portion is present, use the constant prototype. If the short interval \([j-h,j+h]\) misses the main span entirely and is to its left, its starting symbol is \(*\) since \(2h>p\), and the canonical template of that centered short word agrees with the original on the whole past interval \([j-D_0,j+h]\). Use (J4). For the right side use the future interval instead. This includes positions within a connector.

Otherwise crop the main span at its left end to \(j-h\) if it starts earlier, keeping the corresponding date in this new template. This step preserves the interval from \(j-h\) through \(j+D_0\) because the right connector and right padding are unchanged. Likewise crop its right end to \(j+h\) if it ends later, preserving the past through \(j+h\). These are valid subword templates and each operation gives a link (J4). The remaining nonempty main span is contained in the short interval. Let \(b'\) be its right endpoint in the aligned time coordinates. In this cropped template read the displayed word from \(j-h\) through \(\max(j+h,b'+p+1)\); the last symbol is \(*\), and its length is at most \(2h+p+2\). This **short auxiliary word**, possibly including connector symbols, has its own template in the universal list. It agrees with the cropped template on the future from \(j-h\), since after its last symbol its own connector is constant. Its first \(2h+1\) symbols give the desired \(w\); their canonical template agrees with it on the past through \(j+h\). These last two links complete a bounded-length chain. All statements about infinite pads here need only the specified radius \(D_0\), which the chosen finite pads provide. If a chain ends in the second list, use the direct hit to the first prototype.

For dates near either end of the long free word, or on its adjacent connectors and pads, first transfer to the copy of the corresponding end word in the other list. The centered radius \(D_0\) matches there by the fixed \(4D_0+1\) end letters and common connectors whenever the date is within \(D_0\) of that end or its \(D_0\)-context meets that end from outside. Farther pad dates with no such context are already handled by the preceding argument, including a context seeing just a connector. This proves the claim without requiring templates for the unknown interior of the free word.

For every pair of prototypes at distance \(\le b\), compare both first-list prototype centers to their common product point in the second list from §2, at the offsets \(s\) and \(-s\) respectively. Both comparisons hold as proved there. Consequently
\[
          d(Z_w,Z_{w'})\le 2\delta\,5.829^s
                      \le C m^{-.057}
          \quad\text{if }d(z_w,z_{w'})\le b .
 \tag{J5}
\]
The cost of these links is the square of the *short* word count, not the square of the full catalogue size.

## 4. Correcting near commutation

Take a standard periodic triangular grid of mesh \(\asymp m^{-.123}\). At each vertex choose a prototype within \(C5^{-h}=O(m^{-.128})\), and assign the value \(Z_w\) there. Prototypes chosen at adjacent vertices are within \(b\) for large \(m\). By (J5) each triangle's three assigned values have diameter \(O(m^{-.057})\). Interpolate affinely in common short target lifts, modulo the lattice. This gives a continuous \(T_m:\mathbb T^2\to\mathbb T^2\): on an edge the independent choices of common lifts differ by one fixed integer vector, so the two interpolations agree. In particular
\[
  \operatorname{Lip}(T_m)\le C m^{.123-.057}\le m^{.08},\qquad
  d(T_m(z),Z_w)\le C m^{-.057}
       \quad\text{if } d(z,z_w)\le b/3 .
 \tag{J6}
\]
The second statement follows by comparison with the three adjacent prototypes and (J5). At every prescribed date from §3 the alternative position is therefore \(O(m^{-.057})\) from \(T_m\) of the original one.

We have \(\|F T_m-T_m F\|_\infty=o(1)\) in the torus metric. Indeed for any \(z\) choose a first-list prototype date whose true position \(x_i\) is within \(C5^{-h}+C5^{-D_0}\) of \(z\). Both this date and the next are prescribed, so the alternative dynamics and (J6) give the assertion at \(x_i\). Propagate the estimate to \(z\) by (J6), since \(m^{.08}5^{-h}=o(1)\).

Conjugate \(T_m\) by \(\mathscr H\) to \(T'_m=\mathscr H^{-1}T_m\mathscr H\), which commutes with \(L_0\) up to a uniform \(o(1)\) by uniform continuity of the fixed conjugacy inverse. Write a lift \(T'_m(z)=A z+v(z)\) with integral \(2\times2\) matrix \(A\) and continuous periodic \(v\). This notation for the lift suppresses reduction modulo 1. The integer matrix is the induced map on the two fundamental loops; \(\mathscr H=\mathrm{id}+\) periodic correction is homotopic to the identity, so it is also the integer matrix of \(T_m\). Lifting the two coordinate segments, (J6) bounds all its entries by \(C m^{.08}\le m^{.1}\). The elementary lift facts follow, for instance, by lifting a continuous map from the simply connected plane through the torus quotient and taking its constant integral increments on lattice translations.

The lifted difference
\[
       (A L_0-L_0 A)z+ v(L_0 z)-L_0v(z)
\]
is within \(o(1)\) of the lattice uniformly on the plane. By connectedness it is within \(o(1)\) of a **single** integer vector \(n\). Boundedness in \(z\) gives \(A L_0=L_0 A\). Let \(c=(I-L_0)^{-1}n\), whose reduction is a bare fixed point. Then the bounded periodic vector field \(u=v-c\) satisfies \(u\circ L_0-L_0u=o(1)\) uniformly. Projecting on the two eigenlines and summing the geometric forward or backward series gives \(\|u\|_\infty=o(1)\); the inverse bound is independent of \(m\), without an a priori uniform bound required on the size of \(v\). Hence for some candidate in the finite family
\[
 \mathcal P_m=
 \{P_{A,c}=\mathscr H(A\,\mathscr H^{-1}(\cdot)+c):
       A\in M_2(\mathbb Z),\ |A_{ij}|\le m^{.1},
       \ A L_0=L_0 A,\ L_0 c=c\bmod1\}
 \tag{J7}
\]
we have \(\|T_m-P_{A,c}\|_\infty=o(1)\). This family has \(O(m^{.4})\) members and every member commutes exactly with \(F\). We have not assumed the alternative defines a homeomorphism.

It follows that at any prescribed date whose entire radius-\(D_0\) neighborhood is prescribed, the alternative position is within \(C5^{-D_0}\) of \(P_{A,c}\) of the original position. Indeed this pair of positions follows true trajectories staying within a fixed small tolerance throughout that interval by the preceding estimates. Apply I §1 at the center. In particular this applies to every designated catalogue point carried on a length-\(2D_0+1\) template, including the additional ones below. The coarse uniform correction \(o(1)\) alone would **not** locate such points at scale \(\delta\); the orbit segment around each point is essential.

## 5. Excluding nonidentity affine candidates by finitely many comparisons

First, among all maps in (J7), with the entry bound removed, the only nonconstant globally 1-Lipschitz map is the identity. To see it, a 1-Lipschitz torus map has a nonexpanding lift in the same norm on the whole plane, by partitioning any segment into small pieces and lifting. Thus its integral matrix \(A\) is nonexpanding by testing on long lattice translations, then by homogeneity and continuity. The integral centralizer of \(L_0\) consists of matrices
\(\left(\begin{smallmatrix}a&2b'\\ b'&a\end{smallmatrix}\right)\), as follows by equating entries. Its two real eigenvalues are \(a\pm\sqrt2 b'\). If both moduli are \(\le1\) then \(b'=0,\ a=0,1,-1\). With \(A=0\) the conjugated affine candidate is constant. Otherwise \(A=\sigma I,\ \sigma=\pm1\), and a nonexpanding lift must itself be affine of the form \(\sigma z+a'\). In the eigenbasis write the lift as \(\sigma z+\widetilde v(z)\). Along each positive coordinate direction the corresponding component \(\sigma\widetilde v_i\) is nonincreasing by the sup norm inequality; each positive translation preserves Haar measure, so the continuous difference vanishes identically. That line is dense on the quotient because its slope in standard coordinates is irrational. Thus both components are constant.

To rule out a nontrivial such isometry, write \(F=K L_0\) with \(K(z)=z+r(z)\) the lifted Hamiltonian kick at time \(t_*=\tau/(2\pi)\), \(r\) periodic. Its mean displacement is zero by integrating the periodic Hamiltonian vector field along its area-preserving flow. Commutation of \(\sigma z+a'\) with \(F\) implies, on averaging the lift identity, \(L_0a'=a'\bmod1\), and then \(r(\sigma z+a')=\sigma r(z)\). The four fixed points have both standard coordinates 0 or \(1/2\), by \(L_0\equiv I\bmod2\) and determinant \(|\det(L_0-I)|=4\).

For the corrected plane kick \(g_0\) in **odd_trace_and_algebraic_rigidity.md** (5.2), the kick field \(X=(-\partial_p g_0,\partial_q g_0)\) satisfies
\[
 \|r/t_*-X\|_\infty\le 3\cdot10^6 t_*
\]
by the bounds \(300,20000\) on field and derivative in **exact_amplitude.md** (3) and integration of the flow. But every nonidentity choice above has \(\|X(\sigma z+a')-\sigma X(z)\|_\infty>.01\). Here is a direct check. The difference of Hamiltonians \(g_0(\sigma z+a')-g_0(z)\) has gradient, up to sign and coordinate exchange, equal in norm to that field difference. If \(a'_q=1/2\), its seventh \(q\)-cosine after averaging over \(p\) has amplitude \(1.8\), since the original amplitude is .9. If \(a'_q=0,\sigma=-1\), its first \(q\)-sine has amplitude .02 after the same average. Indeed \(r_0(q)=1+\cos(2\pi q)-\cos(14\pi q)-(\cos(12\pi q)+\cos(16\pi q))/2\) in the symbol, so the first sine of \(r_0(q)\sin(2\pi q)\) has coefficient 1. Finally \(a'_q=0,\sigma=1,a'_p=1/2\) changes the averaged mixed \(p\)-cosine of phase \(\alpha_0\) by amplitude .02 since \(\int r_0=1\). In each case the corresponding complex Fourier coefficient of the derivative has modulus at least \(.02\pi>.01\). This is incompatible with the literal displacement bound. Thus there is no nonidentity nonconstant 1-Lipschitz candidate.

There is a fixed \(\xi>0\) such that **every** nonidentity candidate in (J7) has a pair \(z,z'\) with robustly different comparisons at scale \(\delta\), for all large \(m\):
\[
 \begin{split}
 &d(z,z')\le(1-\xi)\delta,\quad
 d(P_{A,c}z,P_{A,c}z')\ge(1+\xi)\delta,\\
 &\hspace{35mm}\text{or the same reversed.}
 \end{split}
 \tag{J8}
\]
For the constant candidate this is immediate. If no pair of distance \(\le\delta/2\) has image separation \(>2\delta\), the entries of \(A\) are absolutely bounded independently of \(\delta\). Indeed divide either fundamental coordinate loop into \(O(1/\delta)\) arcs whose distances from the initial point of each arc are \(\le\delta/2\). The image of each whole arc lies in the \(2\delta\)-ball about its initial image, so its lift has endpoint displacement at most \(2\delta\) in the fixed norm. Sum to bound the integer increments, using norm equivalence. Therefore all candidates with large entries already have a robust expanding pair. For the remaining finite set of nonidentity nonconstant maps, choose for each a pair stretched by a factor \(1+c>1\), as guaranteed above. Partition its shortest torus segment into at most \(d(z,z')/((1-\xi)\delta)+1\) pieces of length \(\le(1-\xi)\delta\). If none of these pieces has image separation \(\ge(1+\xi)\delta\), the stretched endpoints contradict the triangle inequality for \((1+\xi)/(1-\xi)<1+c\) and small enough \(\delta\). Take the minimum slack over the finite set.

Include both points of one such witness for each nonidentity candidate as designated catalogue points, each coded over \([-D_0,D_0]\). This prescription depends only on the map, scale and candidate family in (J7), not on any alternative realization. Original occurrences in different lists approximate the witness points to \(C5^{-D_0}\). This accuracy also survives applying every candidate up to \(o(\delta)\): the structural conjugacy and its inverse are Hölder with exponent at least .95. The first is A (A4); for the inverse, physical points separated by \(d_1\) stay within a fixed small tolerance through \(\pm(\log(1/d_1)/\log 5.829-O(1))\) by the Lipschitz bound, and uniform continuity followed by bare cone expansion gives the claimed exponent since \(\log\lambda/\log5.829>.95\). Thus the error under (J7) is \(\le C(m^{.1}5^{-.95D_0})^{.95}=o(\delta)\). By the final paragraph of §4 the actual alternatives at these two dates are themselves within \(C5^{-D_0}\) of the candidate images of the true occurrences. The single labelled comparison in (J8) now contradicts equality of the two matrices. It follows that \(P_{A,c}\) in §4 is necessarily the identity.

We have proved the following deterministic consequence for the catalogue: at **every** prescribed date the alternatives are \(o(1)\) from the originals, and at every designated center with the full prescribed neighborhood they are \(O(5^{-D_0})=o(\delta)\) from the originals. No information on the free interior was used.

## 6. Many freely chosen lists are forced by this catalogue

Use a regular periodic square grid in standard coordinates of side \(v\asymp\delta\) so small that each cell has diameter \(\le\delta/10\) in the physical metric. Give grid boundaries a fixed half-open convention. A cell \(Q\) is heavy if \(\mu(Q)\ge 1/m\), where \(\mu=\mu_{1/2}\). By XIV (XIV3), or the moment bound V (46) at \(t=t_\alpha\),
\[
 \#\{\text{heavy cells}\}
     +m\,\mu\{\text{light cells}\}
   =\sum_Q \min(1,m\mu(Q))
   \le m^{G_*+o(1)} .
 \tag{J9}
\]
Include the geometric center of each heavy cell as a designated catalogue point with its centered \([-D_0,D_0]\) coding. The same catalogue prescription will be used in both lists. The count in (J9), the universal and bracket counts in §2 and the \(O(m^{.4})\) discriminator count suffice even after adding the subword templates and multiplying by their padded lengths. In particular for any fixed \(0<\epsilon<(1-G_*)/4\), the budget
\[
                        M_{\rm cat}=\lceil m^{G_*+\epsilon}\rceil
\]
is sufficient for all large \(m\), including the two still-to-be-decided end words, their subwords, and the connectors and pads around the free word. The remaining free length \(m-M_{\rm cat}\) tends to infinity and is asymptotic to \(m\).

Choose a word of this free length under the stationary half Gibbs law \(\nu\). For each date with its centered radius \(D_0\) entirely in the free word, forbid a word of that radius whenever **some** extension at the central date is farther than \(\delta/4\) from every heavy center. The stationary probability of such a forbidden event is at most \(m^{G_*-1+o(1)}\) by (J9): the whole centered cylinder projects to diameter \(O(5^{-D_0})\), so a forbidden word has all its central projections in light cells. This includes boundary choices.

The probability of avoiding every forbidden event is at least \(\exp[-m^{G_*+o(1)}]\) in the sense of a lower bound with arbitrarily small fixed positive exponent slack. Use the elementary avoidance induction F §2 (F4)–(F5) on the stationary line of words, with \(O(\log m)\) neighbors and \(p_0\le C m^{G_*-1+o(1)}\). For clarity about line endpoints, condition on finite exterior words leaving a bounded bridge on either side of the forbidden interval, enlarging the ambient line by extra symbols at the two ends before taking this conditional expectation. The stationary Gibbs bounds on the concatenated word, summed over these bridges of fixed length chosen by primitivity, give a conditional bound \(C\) times the stationary forbidden probability, independently of the exterior words. Any set of nonneighbor avoidance events is measurable with respect to such exterior symbols. The induction therefore gives a conditional bound \(2p_0\) after any previous avoidances and a lower bound \((1-2p_0)^m\ge e^{-4m p_0}\). This step uses \(G_*<1\), however close it is to 1.

Among the avoiding words choose a common pair of initial and terminal strings of length \(4D_0+1\) whose joint mass is at least the preceding lower bound divided by \(\exp[O(D_0)]\), by pigeonhole. These are precisely the two end words required in §2. Complete the catalogue with their copies and contiguous subwords, deciding its entire order, pads and connectors once. Every such free word now extends to a period-\(m\) code by using the identical complementary word in the prescribed positions. By Gibbs bounds or direct distortion on the free segment, the probability of its periodic realization is at least \(e^{-C M_{\rm cat}}\) times its stationary word probability. Indeed the free segment contributes its Gibbs exponential up to a constant, the prescribed part has bounded potential per date and normalized periodic partition sums are bounded. Different free words give different labelled symbolic words. Discarding all ambiguous boundary codes and passing to the actual law by I (1) costs only an exponentially small mass and constant factors. Thus there is a set \(\mathcal Q\) of actual roots of mass
\[
                         w(\mathcal Q)\ge e^{-C m^{G_*+\epsilon}}.
 \tag{J10}
\]

For **every pair** \(x,y\in\mathcal Q\) the matrix uniquely determines both roots. Indeed any alternative pair agrees with each at all prescribed positions to \(o(1)\), by §§3–5. At any remaining free date in the first list the true position is within \(\delta/4\) of a heavy center by avoidance. Its corresponding designated date in the second list is a hit because that catalogue position approximates the center to \(o(\delta)\). The alternative at that designated date is itself within \(o(\delta)\) of the original by §5. Hence the alternative free position differs from the original by at most \(2\delta+o(\delta)\). Apply the same reasoning with lists reversed. The two alternatives now remain uniformly within a fixed expansivity tolerance of the respective originals at all dates and hence at all integer times by periodicity. They equal the originals. In particular a candidate pair was **not** assumed to share the free-word constraints or the prescribed catalogue. The layout constraints were applied only to the actual pair used to generate the matrix.

## 7. Adding a perfect matching without changing the exponent

For roots of \(\mathcal Q\), every free interior date lies within \(\delta/4\) of one of the heavy centers. Each such ball meets a bounded number of grid cells. All other dates number at most \(M_{\rm cat}+2D_0+2\). Thus by (J9) at most \(C m^{G_*+\epsilon}\) cells of the grid are occupied by any one root in \(\mathcal Q\). There are at most \(\exp[O(m^{G_*+\epsilon}\log m)]\) possible histograms, since the total grid has polynomial size and entries are at most \(m\). If two of these histograms agree, an arbitrary within-cell pairing gives a perfect matching. Cauchy–Schwarz applied to the unnormalized histogram masses of roots in \(\mathcal Q\) gives
\[
 \Pr(\mathcal J\cap\mathcal M)
 \ \ge\ \Pr\{x,y\in\mathcal Q,\ \mathrm{hist}(x)=\mathrm{hist}(y)\}
 \ \ge\ w(\mathcal Q)^2\exp[-O(m^{G_*+\epsilon}\log m)]
 \ \ge\ \exp[-m^{G_*+2\epsilon}]
\]
for large \(m\), by (J10). The slack can be taken arbitrarily small. This proves (J1)–(J3).

Thus even after discarding all the other-root coordinates from the observer, the perfect-match sector permits a matrix-selected coherent subtotal of exponential growth rate \(2P\). The statement is a limitation on **uniformity over all matrix tests**. It gives no such lower bound on the unselected physical sum, and does not assert that a typical perfect matching has a unique pair of realizations.
