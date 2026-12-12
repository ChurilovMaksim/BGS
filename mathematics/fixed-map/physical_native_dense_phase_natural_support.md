# Relative phase cancellation on full support and mesoscopic Hall tests

**BGS-TRACE-640**. Independently reviewed analytic source.

12 December 2026. **Working proof for independent audit** after global assignment I, IV, XIV and [physical_native_dense_phase_certified_amplification.md](physical_native_dense_phase_certified_amplification.md) (E), [physical_native_dense_phase_sharp_information_exponent.md](physical_native_dense_phase_sharp_information_exponent.md) (F), [physical_native_dense_phase_all_polynomial_harmonics.md](physical_native_dense_phase_all_polynomial_harmonics.md) (G). This is a signed, **unselected** result on natural events for the original rooted physical series, relative to the absolute mass *inside those events*. It is not an absolute trace-scale estimate.

## 1. Statement

Use the setting of I and F: odd \(N\to\infty\), \(m\asymp N\), fixed \(\tau=10^{-80}\), \(x,y\) independent actual physical roots with weights \(w=|\beta|/Z_m\), \(\zeta=\beta/|\beta|\), and \(\mathcal E\) the labelled binary incidence matrix at physical radius \(\delta=m^{-\alpha+o(1)}\). Write \(D=1+2P/\chi<2\), \(L=\log m\), \(R=\log(1/\delta)\). For the general estimate take
\[
              0<\alpha<1/D,\qquad
  1\le K\le m\delta^D\exp[-C_0\sqrt{L\log L}] .
 \tag{N1}
\]
Here \(K\) is an integer, and \(C_0\) is a sufficiently large constant. This includes the true quantum radius \(C/\sqrt N\), and \(K\) can be taken \(m^{1-\alpha D-o(1)}\). The exponent \(1-\alpha D>0\) can be extremely small. We make no finite-onset claim.

Let \(\mathcal L_K\) be the following partial incidence data:

* identify **all** rows and columns of degree \(<K\);
* keep the complete binary neighborhoods, with labels, of every such vertex.

For every fixed \(A>0\), uniformly for integers \(1\le |k|\le N^A\),
\[
 \boxed{\quad
 \sup_{|G|\le1}\left|
 \mathbb E[\zeta(x)^kG(\mathcal L_K,y)]\right|
                       \le C_A e^{-c_A m/L^2}.
 \quad}
 \tag{N2}
\]
This includes nonzero joint harmonics \(0<\max(|k|,|l|)\le N^A\) against arbitrary tests of \(\mathcal L_K\) alone, by absorbing the other phase and reversing lists when necessary. For the first harmonic and indeed for \(1\le |k|\le N/L^2\), only F's ordinary homoclinic formula (F7) is needed, not G.

Return to \(1/D_1\le\alpha<1/D\) and \(G_*\) of F. In particular \(G_*<1\). Take any of the following **natural** events \(\mathcal B\):

* no empty rows, no empty columns, or neither;
* all Hall inequalities for vertex subsets of size at most \(K\), on the first side, the second side, or both.

These are functions of \(\mathcal L_K\): any violating subset of size \(\le K\) consists entirely of vertices of degree \(<K\) and all their neighbors are recorded. Every event contains the perfect-matching event and requires at least one side fully supported. Hence by (XIV1)
\[
                  \Pr(\mathcal B)=\exp[-m^{G_*+o(1)}].
\]
The same applies to simultaneous Hall tests on all row subsets of sizes \(\le K\) and \(\ge m-K+1\), since a violating large subset yields a violating subset of the opposite side of size at most \(K\) (choose \(m-|S|+1\) non-neighbors). From (N2),
\[
 \boxed{\quad
 \frac{|\sum_{\mathcal B}\beta(x)\overline{\beta(y)}|}
      {\sum_{\mathcal B}|\beta(x)\beta(y)|}
                  \ \le\ C e^{-c m/(\log m)^2}.
 \quad}
 \tag{N3}
\]
The indicator in (N3) is the **whole** event; no tuning by phases or other selection is needed. Uniformly for all the nontrivial joint harmonics, arbitrary bounded tests of the retained low-degree data survive conditioning on \(\mathcal B\) with the analogous bound. The conclusions persist on restricting to distinct primitive orbits by I §1. The implication uses \(m^{G_*+o(1)}=o(m/L^2)\), and would not follow from the unrestricted-array bound \(\exp[-m^{2G_*-1+o(1)}]\).

The key is to use an **immutable reserve of ordinary exterior dates**. It certifies high degree for all but a tiny set of positions on the other side, even during all simultaneous substitutions of the free words. Ordinary, untilted local phase changes can therefore ignore the dense part of the graph. Hall inequalities involving two large shores are not decided by this data. We do **not** infer (N3) on the perfect-matching event by inclusion.

## 2. An occupancy reserve at a stronger probability scale

Partition the physical torus into half-open standard squares \(Q\) of side comparable to \(\delta\) and diameter at most \(\delta/50\), with a fixed sufficiently small proportionality factor. The stationary half-potential law is \(\mu\). Put
\[
            p_*=\delta^D e^{-C_1\sqrt{L\log L}}
\]
with \(C_1\) large. Call a square heavy if \(\mu(Q)\ge p_*\). Then
\[
 \#\{\text{heavy squares}\}\le p_*^{-1},
 \qquad
 \mu\Big(\bigcup_{\text{not heavy}} Q\Big)\le L^{-4}.
 \tag{N4}
\]
For the second inequality use IV (25), (28), also for the comparable square masses. For a stationary \(z\), both \(T_\pm(z,\delta)\) are at most \(R/\chi+C_2\sqrt{L\log L}\) except with probability \(O(L^{-6})\). Indeed the events are bounded by a negative deviation of \(\phi\) at that deterministic time rounded up. For small \(s>0\) the centered exponential moment at time \(n\) satisfies
\[
 \int e^{s(n\chi-S_n\phi)}\,d\mu
     \le C \exp[n(p(1/2+s)-P+s\chi)]\le C e^{C n s^2}
\]
by Gibbs bounds and analyticity, likewise for the backward interval by stationarity. Taking \(n\asymp L,\ s\asymp C_2\sqrt{\log L/L}\) with a small proportionality constant proves the estimate for \(C_2\) large. Using the two stopping bounds in IV (25) gives (N4) on choosing \(C_1\) larger. Choose \(C_0>C_1+1\) in (N1). In particular
\[
     p_*^{-1}=o(m/L^2),\qquad K p_*^{-1}=o(m/L^2).
 \tag{N5}
\]

Use \(r=\lceil10^5(A+1)L\rceil,\ M=\lfloor m/r\rfloor\) cells of lengths \(r,r+1\) as in E §3, one at each segment of the cyclic word. In every cell designate its **first** date as reserve. Give this date a deterministic representative \(\widehat x_i\) depending only on its centered radius \(\lceil2L\rceil\) symbols, using any extension. The error from the actual position in every extension is \(O(5^{-2L})=o(\delta)\). No free words are touched by these representing windows, since all free words in §3 are in the cell middles. Do the same on \(y\), taking its code whenever available. The exponentially small exceptional targets without a period-preserving unique code can be discarded. A square is *uncovered* on the given list if fewer than \(K\) of its reserve representatives lie within \(\delta/20\) of the square. Write \(U\) for the union of such squares and \(U^{+}\) for its \(3\delta\)-neighborhood.

For every fixed \(b>0\), under the actual positive periodic law, and also under the comparable symbolic law and E's \(\mathbb P_0\), we have
\[
                     \Pr\{\mu(U^{+})>b/L\}
                             \le C_b e^{-c_b m/L^2}.
 \tag{N6}
\]
Indeed \(\mu(U^+)\le C\sum_{Q\subset U}\mu(Q)\) by doubling in IV (28), since each square contains a comparable ball. Thus by (N4) some subset \(S\) of the heavy squares of total mass \(\ge c b/L\) must all be uncovered. For fixed \(S\), mark a reserve date when its representative lies within \(\delta/20\) of their union. Its stationary mark probability is at least \(\mu(\cup_{Q\in S}Q)\), since a true position in that union ensures the mark. All these squares being uncovered forces fewer than \(K\#S=o(m/L^2)\) marks.

Here is the large-deviation comparison including the periodic seam. Cut the cyclic word in a gap between reserve windows. The law of a full period of symbols under the periodic Gibbs law is bounded above by a constant times the stationary length-\(m\) cylinder law, by ordinary Gibbs distortion on the whole word and bounded normalized periodic partition sums. On the stationary line the joint probabilities of any specified vector of marks are bounded by
\((1+C e^{-c r})^M\) times their independent values by the relative transfer estimate in K §6 (or I §4), since the intervening gaps are \(\ge r/2\). In detail, transfer a prefix cylinder by its length, divide by its probability to get uniformly bounded Hölder norm, then transfer over the gap; the resulting density is \(1+O(e^{-c r})\). Sum positive atoms and iterate. Thus the loss in the log probability is \(o(m/L^2)\). The independent count has mean \(\ge c_b M/L\asymp_b m/L^2\) or larger, so the lower-tail bound follows by exponential Markov. Sum over at most \(2^{1/p_*}\) subsets using (N5). This proves (N6).

## 3. A locally certifiable label that retains both shores

Fix \(y\) with \(\mu(U_y^+)\le b/L\) in (N6). Use the free words, completions, smooth expansion and conditional product law of E §§3–4, with the larger cell lengths of G §6. Thus the free word in a cell has length \(B=\lceil2000(A+1)L\rceil\); take two guards of \(\lceil20(A+1)L\rceil\) letters each, leaving a central interval \(I_i\) of the free word. Fix all symbols \(\mathscr E\) of \(x\) outside the free words. The set \(U_x\) now depends **only on \(\mathscr E\)**. Assume \(\mu(U_x^+)\le b/L\), postponing the exception by (N6). The reserve property gives, simultaneously for all free-word fillings,
\[
 \begin{split}
 & y_j\notin U_x\quad\Longrightarrow\quad
                      \deg(y_j)\ge K,\\
 & x_a\notin U_y\quad\Longrightarrow\quad
                      \deg(x_a)\ge K .
 \end{split}
 \tag{N7}
\]
Indeed the \(K\) witnesses in each case have true distance \(\le\delta/50+\delta/20+o(\delta)<\delta\) from any position in that square.

Let \(J=\{j:y_j\in U_x\}\), fixed at this exterior, with no assumption on its cardinality. For each source row record the flag \(\deg(x_a)<K\), all its incident bits at columns in \(J\), and, if flagged, its entire binary row. Call this a reduced row. The full set of these records, together with \(J\), determines \(\mathcal L_K\) exactly: the other columns are high by (N7), and each column in \(J\) is fully recorded. A row with high degree and no neighbor in \(J\) has a common **neutral** value. In particular it is neutral at every position outside \(U_y\cup (U_x)^{+\delta}\), where the latter superscript indicates a \(\delta\)-neighborhood.

For the whole cell use the block \(Z_i\) of its reduced rows. Define its minimal certification radius \(h_i\) exactly as in E §4 for these blocks. The event \(\{h_i=s\}\), and \(Z_i\) on this event, still depend only on the indicated local free words at fixed exterior. A disagreement of reduced blocks at fixed exterior necessitates disagreement of a true incidence bit, since \(J\) is frozen. In particular the large-neighborhood estimate (E10) applies unaltered (indeed these radii can only decrease from the full-array radii, and the touched union is a subset).

For \(s=0\) take the single-cell representative completion of E §3. In “interior” rows \(a\in I_i\), label a free word bad if any representative position lies in \((U_y)^{+2\delta}\cup(U_x)^{+2\delta}\). Here the exponent \(+2\delta\) denotes a neighborhood, not the \(3\delta\)-neighborhood \(U^+\). At every fixed exterior the total single-word \(q_i\)-mass removed is at most
\[
                            C_A b .
 \tag{N8}
\]
To see it, every such entire \(B\)-word cylinder has a corresponding position in \(U_y^+\cup U_x^+\) by the guards and common-word distortion in distance. The uniform comparison \(q_i(u)\le C\nu[u]\) in E (E6) and stationarity at each of the \(O_A(L)\) dates give (N8). At a retained word, every central row is neutral **for all choices of the other free words**, by (N7) and the halo margin.

For all the “exterior” rows \(a\in C_i\setminus I_i\), remove words for which some representative distance to a target date is within \(m^{-12}\) of \(\delta\). Call a cell good at the fixed exterior if this removal has \(q_i\)-mass \(\le1/L\). The probability of fewer than \(M/2\) good cells is \(\le Ce^{-c m}\) under \(\mathbb P_0\), uniformly in \(y\), by the exterior-defect proof of E §4, now with no tilt. Briefly the stationary conditional law of a free filling given its exterior and halo is comparable to \(q_i\); a bad representative forces a true position in the doubled shell. By IV (28) its mass at a fixed target point is \(O((m^{-12})^{d_--1})\) by covering the shell, with \(d_->1.999\). A union over \(O_A(mL)\) comparisons and Markov at \(1/L\) cost at most \(m^{-8}\). At least \(M/10\) disjoint enlarged cells can be extracted if half fail. The cyclic Gibbs upper bound \(C^{j+1}\) times the product of the stationary failure probabilities for \(j\) disjoint enlarged cells, and \(2^M\) subset choices, give the exponential estimate. This exterior test used **full** bits in these rows, so did not introduce dependencies through \(U_x\).

After both removals, \(h_i=0\): the interior is neutral and the exterior bits survive arbitrary completions, since the halo position error is \(O(5^{-\lfloor r/5\rfloor})\). In addition two such words which differ only on a fixed-length central subword have identical \(Z_i\), since their exterior rows have representative displacement \(o(m^{-12})\) by the common letters.

## 4. Constant local angular contraction without a tilt

Use the fixed distinct central words \(u,u'\) of F §3, with common endpoints. They give a bijective substitution between compatible fillings carrying these respective subwords. In the notation of E §3, \(q_i\) assigns comparable masses to corresponding words by (E6) and bounded common-word distortion on the two unchanged pieces. At every exterior, **before** removals, a collection of starting \(u\)-words of \(q_i\)-mass at least \(c_A>0\) has
\[
     |e^{i\vartheta_i(u_{\rm full})}
                -e^{i\vartheta_i(u'_{\rm full})}|\ge 1/2 .
 \tag{N9}
\]
Here \(\vartheta_i\) includes the harmonic \(k\). For clarity, the proof of F §6 applies with ordinary stationary \(\mu\), not the finite tilt. The central \(u\)-cylinder contains all codes of a fixed open ball. In a smaller ball take a maximal disjoint packing at radius \(C/(|k|N)\). On each ball the leading phase \(e(kN[B_0(z)+c_m])\) of (F7) traverses several turns since \(\partial_q B_0\ge1/2\). The bounded derivative gives a subball of fixed relative radius where the chord distance from 1 exceeds 1; by doubling in IV (28) these subballs have a uniform positive total \(\mu\)-mass. At the larger range (G1), use (G11) and freeze the additional factor \(\exp(i k\Theta_{h_N})\) on each packing ball by (G10), with oscillation \(o(1)\). The same argument for the resulting translated angle works. No Fourier decay of \(\mu\) is needed.

Project onto the middle of a \(B\)-word with a bounded number of end letters removed, then join both ends to the prescribed exterior by fixed bridges. The lower comparison of (E6) gives comparable \(q_i\)-mass, and the displacement at the center is \(O(5^{-900(A+1)L})\), so the phase separation holds with room to spare by (F7) or (G11). In the single-cell representative the outside completion is unchanged by substitution and the change of the local angle equals the full periodic angle change up to \(o(1)\), by E (E4) and the common letters well beyond both sides of the transplanted subword. This proves (N9).

Choose the fixed \(b>0\) in (N6)–(N8) small enough relative to this positive mass and the uniform word-ratio bound. At a good cell at least a fixed positive \(q_i\)-mass of starting words remains after removing exceptions on **both** members of each pair, by (N8), the \(1/L\) shell bound and comparability. The pairs are disjoint. They have the same reduced label with \(h_i=0\) by §3. For two masses \(s,t>0\) with unit phases \(z,z'\), the deficit
\[
                s+t-|sz+tz'|
                    \ \ge\ \frac{st|z-z'|^2}{2(s+t)}
\]
is bounded below by a constant times \(s\) on these pairs. Summing gives
\[
    \sum_z\left|\mathbb E_{q_i}
       [e^{i\vartheta_i}1_{\{h_i=0,\ Z_i=z\}}]\right|
                       \ \le\ (1-c_A)\Pr_{q_i}(h_i=0).
 \tag{N10}
\]
An additive constant saving implies this relative version since the probability on the right is at most 1. Unlike F (F16), no exponentially tilted rare local event is being purchased.

## 5. Summation

At a fixed exterior, \(J\) is fixed and an arbitrary joint test of \(\mathcal L_K,y\) is a bounded joint test of the reduced labels. Apply E §§5–6 with (N10) replacing (E9). In more detail, for a fixed vector \(\mathbf h\) of actual minimal radii, the nonzero-radius cells touch only their union \(B(\mathbf h)\), which has size \(\le M/8\) outside an event of \(\mathbb P_0\)-probability \(O(e^{-c m})\). A smooth correction choice \(\mathbf s\) in E (E5) touches at most \(3\sum_i s_i\) cells and costs at most \(e^{-.05r\sum_i s_i}\). At the remaining individual sites \(h_i=0\), so their measures push onto their own labels independently. The untouched good sites each contribute (N10) relative to their radius-event probability. All other site constraints depend only on the touched union. As in E (E11) this yields the bound
\[
 \Pr_0(\mathbf h\mid\mathscr E)\,
 e^{-.05r\sum_i s_i}
 e^{-c'_A(3M/8-3\sum_i s_i)_+}
\]
when at least half the cells are good. The smooth choice sum costs at most \(2e^{-c''_A M}\) apart from the pattern probability, since the one-site correction series is \(O(e^{-.04 r})\) and \(M e^{-.04 r}\to0\). On exceptional exteriors or radius patterns use just the pattern probability times the smooth cost. Thus summing over patterns, then averaging the exterior and target, uses the occupation exceptions (N6) only once on each side. The smooth expansion and overall normalization are exactly those of E §3, including the exponentially small transverse error and boundary deletion; positive comparisons are never substituted for the signed law. This proves (N2) and completes the proof of (N3).

This result is compatible with high-bias phase-adapted masks inside perfect matchings. It leaves open the signed sum on the exact full-matching event. In particular one cannot drop the unrecorded high-degree incidences from a large Hall test merely because every individual vertex has many neighbors.
