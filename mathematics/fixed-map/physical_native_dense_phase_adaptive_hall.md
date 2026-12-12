# Adaptive exact Hall queries, sparse reports, and a relative signed cut-search theorem

**BGS-TRACE-646**. Independently reviewed analytic source.

12 December 2026. **Working proof for independent audit** after O = [dense phase occupation interaction](physical_native_dense_phase_occupation_interaction.md), N = [dense phase natural support](physical_native_dense_phase_natural_support.md), E = **bgs_20261212_dense_phase_certified_amplification.md**, F and G. The staircase argument for a single Hall query was also independently suggested in the audit. All phases are those of the genuine rooted physical coefficients.

## 1. Statement

Keep O's setting, two independent rooted laws \(w(x),w(y)\), \(m\asymp N\), fixed \(\tau=10^{-80}\), and the binary incidence matrix \(\mathcal E\) at \(\delta=m^{-1/2+o(1)}\). Use a translated regular grid \(\mathcal Q\) of side \(v=m^{-1/2+o(1)}\), the entire source histogram \(n(x)\), \(L=\log m\), and \(\zeta(x)=\beta(x)/|\beta(x)|\).

The input to an observer is \(n(x)\) and the complete partner root \(y\). The exact **row record** at date i is its square \(Q(x_i)\) together with its entire binary neighborhood \((\mathcal E_{ij})_{j\bmod m}\). In any order, adaptively from all answers to date, the observer may:

* ask directly for the records at at most \(c_A m/L\) dates;
* run any finite number of **local scans**. At a specified date ask any Boolean predicate of its row record. On no, the response is just no; on yes the whole record is returned. Only distinct dates ever giving a yes are charged. Up to \(s=m^{1-\kappa}\) such dates are allowed, for any fixed \(\kappa>0\);
* make up to \(D=m^{o(1)}\) exact Hall queries. Each specifies **any** subset S of the target dates and returns the integer
\[
            H(S)=\#\{i:\text{some }j\in S\text{ has }\mathcal E_{ij}=1\}.
\]
There is no size restriction on S, and one may test \(H(S)\ge |S|\) or retain the full count.

Here \(A>0\) is fixed and \(c_A>0\) sufficiently small, e.g. \(10^{-7}/(A+1)\). The procedure may stop at any time. For a complex output \(G\) of modulus \(\le1\), require the output to be zero on any run exceeding one of the caps. The tree may be arbitrarily large but must be finite for each m. Then
\[
 \boxed{\quad \sup_{\text{all such procedures},\;1\le|k|\le N^A}
          |\mathbb E[\zeta(x)^k G]|
                   \ \le\ \exp[-m^{1-o(1)}].\quad}
 \tag{A1}
\]
The \(o(1)\) is uniform for fixed parameter sequences and A. The test can include an arbitrary phase of \(y\). A joint harmonic with nonzero x-coordinate is therefore included. Interchange the roles for the symmetric statement. As usual one may restrict to distinct primitive orbits.

In particular take any adaptive list of up to \(D\) exact target-shore Hall constraints, where even the successive sets may depend on the previous exact counts and on the source histogram and the other root. One may use the indicated direct row observations as well. For the unselected event \(\mathcal B\) that they all pass, if no over-budget rejection occurs then all perfect matchings pass. Thus by (XIV1), \(\Pr(\mathcal B)\ge\exp[-m^{G_*+o(1)}]\), with \(G_*<1\), and
\[
  \boxed{\quad
       \frac{|\sum_{\mathcal B}\beta(x)\overline{\beta(y)}|}
            {\sum_{\mathcal B}|\beta(x)\beta(y)|}
                          \le \exp[-m^{1-o(1)}].
       \quad}
 \tag{A2}
\]
More generally the same conclusion holds whenever the accepted probability is \(\ge\exp[-m^{1-\eta}]\) for some fixed \(\eta>0\). An example of the local scans is the search for an augmenting edge from any proposed source date to a specified set of target dates; an arbitrarily long failed search has no positive-report cost. The result does not presume that *every* perfect-matching search can be done under these caps.

## 2. Uniform cost of a large Hall boundary

For a fixed set \(S\) put \(U_S=\bigcup_{j\in S}B_d(y_j,\delta)\), using closed balls. For \(0<r\le\delta\) one has
\[
       \mu\{z:d(z,\partial U_S)\le r\}
                   \ \le\ C(r/\delta)^{d_--1}
 \tag{A3}
\]
uniformly in the entire partner, the number of balls and the set S. Here \(\mu\) is the stationary half-potential law; \(d_->1.999\) is as in IV.

Work in local lifts of the eigenbasis sup metric. Cover the torus by axis-parallel squares of side \(\delta/2\) with bounded overlap of their fixed dilates, using for instance a maximal \(\delta/10\)-separated net. Read each square inside a concentric square of side \(\delta\). Every translated radius-\(\delta\) square intersected with that larger square is either the whole square, empty, or a rectangle attached to at least one of the four corners: an interval of length \(2\delta\) cannot cut the side of length \(\delta\) at both ends. This also allows zero-width intersections. Group by corner, assigning any one possible corner. For each group the union has inside the box a single monotone staircase frontier, up to the boundary of the box. Its total horizontal and vertical length is \(O(\delta)\), because the varying frontier is a nonincreasing graph in coordinates from its corner, with the vertical steps filled in. The boundary of the full union is contained in these four frontiers and the box edges. Hence for \(r\ll\delta\), the r-strip in the smaller square is covered by \(O(\delta/r)\) balls of radius \(C r\), even at all steps and endpoints. Apply IV (28) to each ball at its center and compare to the mass of the larger box by doubling. Sum over the net with bounded overlap. Larger r costs just a fixed constant. This proves (A3) without a factor \(|S|\); \(S=\varnothing\) is harmless.

## 3. Simultaneous local tests and their mixed differences

Use O §§2–4 with
\[
 a=L^{2/3}+10|\log(v\sqrt m)|+10|\log(\delta\sqrt m)|
                                      +10\log(D+2)=o(L),
 \qquad
 T=\left\lceil(\log(|k|N)+4a)/\chi\right\rceil .
 \tag{A4}
\]
All O estimates on the four physical pulse choices remain valid. Define the certification radius \(h_i\) of each cell for its **complete vector of row records**, including every incidence bit and square address. Conditional on \(y\), the union of nonzero-radius neighborhoods has size \(>M/8\) with probability \(O(e^{-c m})\) by E (E10): disagreement forces either the full-incidence shell of E §5 or the grid shell of O §4. The union of their enlarged events still satisfies the required \(e^{-.2 s'r}\) bound at positive radius \(s'\), with \(r=\lceil10^5(A+1)L\rceil,\ M=\lfloor m/r\rfloor\).

Use O's good exterior cells, adding to the exterior-row defect the incidence shell of width \(m^{-12}\) about **any** of the m points of y, using both tests in the removed \(q_i\)-mass. The proof of N §3 and O §3 gives at least \(M/2\) good cells except with probability \(O(e^{-c m})\), uniformly in y. At the interior rows of the free word add the same \(m^{-12}\) shell exclusion for **all four** representative choices. This costs \(o(1)\) uniformly at each exterior: use (E6), the guards, IV (28) and the union of \(O_A(mL)\) tests as in N §3. Thus a fixed positive mass of quartets still has **full** radius-zero certificates for all four records. They need not give the same incidence matrix.

For any prescribed list \(S_1,\dots,S_d,\ d\le D\), apply an additional exclusion on interior rows of the four representatives:
\[
       d(x_j^{ab},\partial U_{S_i})\le\delta e^{-a}
                     \quad\text{for some }i\le d .
\]
The conditional \(q_i\)-mass lost is \(O_A(LD e^{-(d_--1)a})=o(1)\) by (A3), (E6) and the central guard accuracy. On those remaining, every binary indicator \(1_{x_j\in U_{S_i}}\) depends on **at most one pulse bit**, by O (O7), because the weaker shift is \(o(\delta e^{-a})\). At the exterior rows neither perturbation can change any incidence bit by the full-shell exclusion. The analogous assertion for the grid index is O §3. These bounds hold uniformly over any one list; no simultaneous exclusion over all possible adaptive paths is asserted.

At a good cell the following local estimate holds, writing \(C_i\) for the cell and \(R_j\) for a row record. Let \(|z_Q|=|t_l|=1\) be arbitrary, and take **arbitrary** local masks \(D_j(R_j)\in\{0,1\}\). Then
\[
 \left|\mathbb E_{q_i}\left[
   1_{\{h_i=0\}}e^{i\vartheta_i}
   \prod_{j\in C_i}\left(D_j(R_j) z_{Q(x_j)}
                     \prod_{l=1}^d t_l^{1_{x_j\in U_{S_l}}}\right)
             \right]\right|
   \ \le\ (1-c_A' e^{-10a})\,\Pr_{q_i}(h_i=0).
 \tag{A5}
\]
Indeed for each of the surviving quartets the unit twists have mixed ratio one on every row. If all four members pass all the masks, O (O6), (O10) give the required angular loss. If even one member fails, the absolute loss is instead at least a fixed fraction of the starting word's mass by the uniform quartet mass comparisons. Each quartet gives the indicated deficit against the **unmasked** positive mass, irrespective of the masks. Sum over the disjoint quartets. It is essential here that the local masks are restrictions, not arbitrary complex phases of the full row records.

## 4. Charging the adaptivity, not the number of transcripts

We detail the bookkeeping since the direct row responses need not have small entropy.

Fix \(y\) and a deterministic procedure. First restrict to O §5's list of typical histograms, using \(s_m=\lceil m e^{-14a}\rceil\) with (A4). The omitted positive probability is \(\le e^{-c s_m}\), and the log number of retained possibilities is \(o(M e^{-10a})\). Next enumerate the following guesses for a nonzero run:

1. the histogram \(\mathbf n\) from this list;
2. the **set of addresses** \(B_+\) at which some local scan ever gives a yes;
3. the ordered list of Hall answer integers, including its exact length \(d\le D\).

The log costs of the last two enumerations are \(O((s+1)L)\) and \(O((D+1)L)\), both \(o(M e^{-10a})\). The same proof permits the larger cap \(s\le m e^{-14a}\). No local answer strings, no sets of Hall queries and no direct-query addresses are enumerated here.

For each fixed guess reveal all records on \(B_+\) in advance to the simulator, not to the observer. Use the forced histogram at the start. Simulate each local scan using the true row record if its address is in \(B_+\), and force the answer **no** otherwise. Use the true answers to direct row queries, choosing their addresses in the order supplied by the simulated transcript. At each Hall query read the next forced integer and record the requested subset \(S_l\). Reject a run with inconsistent list lengths, a violation of the observer's caps, or a guessed address in \(B_+\) never producing a yes in the simulation. The simulation can be defined to reject any invalid off-tree path. For consistency on the other scans, require the product of the local predicates **for no**, one at each such simulated test; tests of the same date combine into a single \(0/1\) mask on that record. These are the \(D_j\) of (A5). For the forced aggregate inputs require
\[
                    n(x)=\mathbf n,\qquad
                    H(S_l)=h_l^{\rm guess}\quad(1\le l\le d).
\]
Each condition is imposed by normalized Fourier integration on a circle per count. This is an exact identity, since all counts are integers. The integrand carries precisely the grid and union twists in (A5) and a harmless constant factor. Every actual nonzero run contributes to exactly one successful guess: the masks restore all the forced no answers, and the Fourier conditions restore all the aggregate values. Conversely the simulation with these checks follows the true run by induction along the queries.

We now bound the contribution of **one** aggregate guess at fixed Fourier variables. Use E (E5) and the exact-radius partition at a fixed exterior. Fix a radius pattern \(\mathbf h\), a smooth correction pattern \(\mathbf s\), and first expose all free words in the union of their touched neighborhoods
\[
       \mathcal T=B(\mathbf h)\cup T(\mathbf s),\qquad
       |\mathcal T|\le |B(\mathbf h)|+3\sum_i s_i .
\]
At this pattern all labels and constraints on the touched union depend only on its words; at the remaining cells their radius-zero constraints are independent one-word events, and each complete vector of row records depends only on its own free word. This is E §6's factorization under the product law. Ignore zero-probability patterns. Among the remaining cells expose the entire one-word variable of each cell queried directly by the simulator, including the preliminary revelations for \(B_+\). These extra cells number at most
\[
                        s+c_A m/L\le M/16
\]
for large m. The choice of the next such cell is a function only of already exposed data, fixed guesses and the simulated responses. In particular the no masks on the unexposed cells are **not consulted** during the simulation.

Conditionally on this transcript of exposed words, every remaining cell still has its product law conditioned only on its individual \(h_i=0\). The simulated output, requested \(S_l\)'s and every no-mask function are fixed. Thus (A5) applies independently to all unexposed good cells, uniformly in the actual choices so made. The already exposed cells cost their absolute conditional mass since all masks have modulus at most one. Summing over simulated paths costs at most **one**: a deterministic exposure tree partitions the conditional product law, and the same lower bound for the number of unexposed good cells holds on every path. In particular we have not multiplied by the number of possible responses to even a single full-row question.

For at least \(M/2\) good cells and \(|B(\mathbf h)|\le M/8\), the resulting upper bound, with E (E5)'s smooth factors restored, is
\[
 \Pr_0(\mathbf h\mid\mathscr E)\,
       e^{-.05r\sum_i s_i}
       \exp[-c_A' e^{-10a}(5M/16-3\sum_i s_i)_+] .
 \tag{A6}
\]
As in O §4, summation over the smooth choices and radius patterns costs at most \(C_A e^{-c_A'' M e^{-10a}}\), with \(O(e^{-c m})\) errors by the exceptional exterior and radius estimates. Normalized Fourier integration does not increase this upper bound. The total guess count \(\exp[o(M e^{-10a})]\) fits the loss, and the atypical histogram error \(O(e^{-c s_m})\) is itself \(\exp[-m^{1-o(1)}]\). The real-\(h\) phase and pointwise positive-law transfers are exactly E §3 as in O. This proves (A1)–(A2).

## 5. What this gives for exact matching

For example, the observer may start from the inner all-points-to-target graph of O §1, which is known from the histogram and y if its source copies are not individually labelled. A spatial scan may request all actual records in any chosen source cell satisfying a local frontier test. It costs only positive reports, and those reports give labelled copies that can be subtracted from the anonymous histogram capacities. Negative answers on a long search receive exactly the multiplicative treatment above. One may stop on a full certified matching, or on a genuinely violated Hall cut, or declare the test unresolved on exhausting the budgets.

In particular, a search producing one or both kinds of genuine certificate on a family of mass at least \(e^{-m^{1-\eta}}\) has the relative bound there by (A1). To extend this to the full metric perfect-matching event one needs a proof that the remaining **accepted** unresolved family has negligible mass relative to that event, or a signed estimate directly on it. No such proof is used above. Requiring a complete scan of every row with any possible boundary incidence is too expensive in a dense graph; successful positive reports, not the number of failed tests, are the resource controlled here.

## 6. Both low-degree shores can also be given for free

Assume additionally \(\operatorname{diam} Q\le\delta/10\). There is a fixed sufficiently large \(C_*\) for which the complete data \(\mathcal L_K\) of N §1 may be supplied at the start of the procedure of §1 for all integers
\[
              1\le K\le m v^{D_{\rm dim}}
                         \exp[-C_*\sqrt{aL}].
 \tag{A7}
\]
Here \(D_{\rm dim}=1+2P/\chi\) is the dimension, **not** D the number of Hall queries. Thus one may take \(K=m^{1-D_{\rm dim}/2-o(1)}\), a growing power on the literal map.

For each grid square observe the true occupancies \(n_Q(x),n_Q(y)\), available from the input. Let \(\mathcal U\) be the union of all squares on which at least one of those occupancies is \(<K\). A source date outside \(\mathcal U\) has high degree by the matching target occupancy; a target date outside \(\mathcal U\) has high degree for the same reason. Scan for every source row whose square is within \(2\delta\) of \(\mathcal U\), returning its entire record. These reports determine both shores of \(\mathcal L_K\): every possibly low row was reported, and the only possibly low columns are in \(\mathcal U\), with every incident row reported. The selection predicate uses only the row square and known histograms.

We prove that the number of such reports is \(\le m e^{-16a}\) except with probability at most \(\exp[-m^{1-o(1)}]\). As in N (N4), put
\[
                p_* = v^{D_{\rm dim}} e^{-C_1\sqrt{a L}}.
\]
Taking \(C_1\) sufficiently large in the same stopping and centered exponential moment proof gives \(\mu(\cup_{\mu(Q)<p_*}Q)\le e^{-100a}\), since \(a=o(L)\) and the deviation size is now proportional to \(\sqrt{aL}\). Choose \(C_*>C_1+1\). The number of heavy squares is at most \(p_*^{-1}=m^{D_{\rm dim}/2+o(1)}\), smaller by a fixed power than m. Furthermore
\[
               K p_*^{-1}\le m e^{-\sqrt{a L}}=o(m e^{-100a}),
\]
since \(a=o(L)\).

For either list and a fixed subset of heavy squares of total mass \(\ge e^{-90a}\), use the first dates of the cells in E as in N §2. At each such date keep the centered radius-\(\lceil2L\rceil\) words whose **entire** projections lie in the chosen union. Their stationary probability is at least a fixed positive constant times the union mass: take the central half of each square, use IV (28) and \(5^{-2L}=o(v)\). If all chosen occupancies are \(<K\), there are at most \(K p_*^{-1}\) such marks. The lower-tail argument in N §2 with mean \(\ge c M e^{-90a}\) gives probability \(\le C e^{-c' M e^{-90a}}\), since the relative mixing loss per gap \(O(e^{-c r})\) is negligible on this scale. The subset count \(2^{1/p_*}\) is absorbed. Thus except with probability \(\exp[-m^{1-o(1)}]\), the heavy part of \(\mathcal U\) is a union of at most two such low-mass subsets, each of mass \(\le e^{-90a}\).

There are at most \(2^{2/p_*}\) resulting possible enlargements if one adds *all* light squares as well. Each candidate has \(\mu\)-mass \(\le 3 e^{-90a}\). Its \(4\delta\)-neighborhood has mass \(\le C e^{-89a}\) by applying IV (28) at each square and summing; the loss is at most \(C(\delta/v)^{d_+}\) with \(d_+<3\), and \(\log(\delta/v)\le a/10\) by (A4). Thus an excessive number of reports forces \(m e^{-16a}\) dates in a fixed such neighborhood for one of these candidates. Use the enlargement of O §5 at the word scale \(2L\), with the spare margin in the \(4\delta\)-neighborhood. A disjoint extraction \(j\asymp m e^{-16a}/L\) gives the upper bound
\[
            \binom mj C^{j+1}(C e^{-89a})^j
                          \le e^{-c a j}
\]
since \(\log(m/j)=16a+O(\log L)\). Summing over the candidate choices still costs only \(\exp[-m^{1-o(1)}]\). This proof did not assume independence of the selected low-occupancy cells and the source positions.

The reports just described, together with any \(m^{1-\kappa}\) reports in §1, fit the enlarged scan cap \(m e^{-14a}\) of §4. On overflow simply reject, charging the proved small **positive** probability. This proves the stated extension, and in particular (A2) on accepting all the small-shore Hall tests of N **simultaneously** with the large adaptive target-shore tests of A, since every true perfect matching passes these constraints and the overflow loss is smaller than the matching probability.
