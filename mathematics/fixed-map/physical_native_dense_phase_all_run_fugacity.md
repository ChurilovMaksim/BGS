# A natural all-break generating function: uniform analytic control and its physical limit

Registry: **BGS-TRACE-650**.

12 December 2026. Independent working proof for audit. Use N = **bgs_20261212_dense_phase_natural_run_minimum.md**, R = **bgs_20261212_dense_phase_all_run_signs.md**, and the sources G, D, A cited there. Use also the global assignment notes I and III for the two-cone and stopping estimates. The critical new point is **all k**, including short arcs, arbitrary permutations and all rerootings. No signed use is made of an approximation that is only good through logarithmic k.

## F1. Statement

Use the actual odd-dimensional zero-boundary physical map, \(m\asymp N\), \(\tau=10^{-80}\), rooted coefficients \(\beta\), and the minimum \(b(E)\) of broken successor links over **all** perfect matchings in the labelled incidence matrix at \(d(x_i,y_j)\le\delta=N^{-1/2}\), exactly as in N §1. Put \(b(E)=+\infty\) with no perfect matching. For k finite write
\[
 U_k=\sum_{b(E)=k}|\beta(x)\beta(y)|,\qquad
 T_{=k}=\sum_{b(E)=k}\overline{\beta(x)}\beta(y).
\]
There is a constant \(C\), uniform in the clock band, such that
\[
                        U_k\le m(C\sqrt N)^k \qquad (1\le k\le m).
                         \tag{F1}
\]
Changing C accommodates the finitely many small dimensions. One has \(U_0=T_{=0}=m(1+o(1))\). Consequently, **uniformly on compact subsets of a fixed complex disk \(|t|<c\)**,
\[
 \boxed{\quad
 \frac1m\sum_{b(E)<\infty}\overline{\beta(x)}\beta(y)
             \left(\frac{t\sqrt N}{m}\right)^{b(E)}
       \longrightarrow
       \frac{\sinh(F_2 t^2/2)}{F_2 t^2/2}.
 \quad}                                                        \tag{F2}
\]
The value at zero is defined by continuity. On restricting to distinct primitive orbits, subtract 1 on the right. The coefficient \(F_2\) is the actual integrated physical constant in N11–N14; at this radius it lies strictly between .02121 and .02122. In (F2) no orbit pair is counted more than once and no truncation is part of the definition. The limit is analytic locally, not a claim of uniformity at growing t. **Weight one** for all matchings requires \(t=m/\sqrt N\to\infty\), far outside the conclusion. The unselected full trace also contains the nonmatching event. Neither is estimated here.

Indeed the zero-break event consists exactly of rotations by expansivity. On a primitive orbit it counts m choices of target per source, with equal coefficients; \(\sum_x|\beta(x)|^2=1+o(1)\) by G and area pressure and the imprimitive positive squared mass is exponentially small. Break numbers 1 and 2 are impossible by N §2. For any fixed \(k\ge3\) the leading cycle number r is at most \(\lfloor k/2\rfloor\), with \(r\equiv k\bmod2\); only \(k=4j\) can survive the normalization of (F2). N1 for exact k gives the limit at that coefficient as
\[
                    \frac{(F_2/2)^{2j}}{(2j+1)!} .
\]
The vanishing of all other fixed normalized coefficients follows from R1, or directly from the fixed-k estimates in F2 below. Normal convergence then follows from (F1) since \(N/m\) is bounded. These statements about the coefficients also hold for distinct primitive orbits by N and the same positive bound. Differentiation on smaller disks is consequently permitted.

Write \(R_0=\log(1/\delta)=\tfrac12\log N\), and \(H_\ell(z)=S_\ell\phi(z)\), the forward unstable expansion sum. Use the backward version with sums from \(-\ell\) to \(-1\) as in I. At each step
\(\log5\le\phi\le\log6\).
For any pair with an alignment of k strings,
\[
 \left|H_\ell(x_i)-H_\ell(y_j)\right|\le C\delta
 \quad\text{on each aligned string of length }\ell,\qquad
       |\beta(x)\beta(y)|\le C^{k+1}e^{-S_m\phi(x)}.              \tag{F3}
\]
This uses the geometric tails from the two endpoints of each matched string, the Lipschitz potential and G (5), not an assumption that the total variation \(k\delta\) tends to zero. Thus it suffices to count actual target roots per source against the source area weight. **We count coarse distinguishable targets rather than arbitrary permutations of short strings.**

## F2. At most \(m^{1/3}\) breaks

Take \(J=C_0\log m\) and the clusters in N §2. For each k-cut schedule and source there is at most one target, by expansivity. Let r be the number of permutation cycles, t the number of short gaps, a the number of components after temporal clustering and u the number carrying a forced repeat test, in N6. The positive source bound there can be written
\[
       C^k m^{-(k-t-a+u)}.
\]
Indeed in each of the u components use the length of the chosen repeated cycle, instead of k, in the displacement estimate; the product of their squared lengths is \(\le C^k\) since the cycles are disjoint. A nonrepeated component uses at least two clusters, so \(a-u\le\min(r,(k-t)/2)\). These bounds may use N's exponentially small additive coding errors (there are \(\exp(o(m))\) schedules here). The number of permutations with r cycles is at most \(2^k k!/r!\): order the cycles, list their positive lengths in order, and ignore cyclic overcounting within each cycle. There are \(m\binom mk\) choices of the cuts and target origin. The fraction with at least t short gaps is bounded by \(2^k(C kJ/m)^t\) by N §2. This gives
\[
 \frac{U_k}{m N^{k/2}}\le
   C^k \sum_{t,r}\frac{(kJ)^t}{r!}
            m^{\min(r,(k-t)/2)-k/2}+O(e^{-c'm}).
                         \tag{F4}
\]
In particular this is \(\le C'^k\) since \(kJ/\sqrt m=o(1)\). At fixed k every term vanishes except possibly \(t=0,r=k/2\), which requires \(4\mid k\) by the parity of N §2. The improved repeated-cycle count and this low-k estimate were also independently observed in the minimum-run audit.

## F3. Stopping comparisons for the entire remaining range

We now take \(k\ge m^{1/3}\), so fixed powers of m and \(\exp(C\sqrt[4]m+C\log^2m)\) may be absorbed into \(C^k\). Constants below can increase and do not depend on k.

We use these elementary consequences of hyperbolicity and the stationary area coding:

1. For a long code segment with a specified left and right portion about a date, of expansion lengths at least \(V-O(1)\) on both sides in one realization, all realizations have their positions there at distance at most \(C e^{-V}\), and subinterval expansion sums differ by \(O(1)\). These are III (17) with unequal endpoints and I's bounded distortion. They use the physical map and invariant frame, not the bare constant exponent.
2. If \(d(z,z')\le C e^{-V}\) and \(H_\ell(z)\le V+C'\), the expansion sums through these dates differ by \(O(1)\), and the endpoint distance is \(O(e^{-V+H_\ell(z)})\). The same statement holds backwards. To see this, up to the first time the sum reaches \(V-C''\), integrate the frame bound \(\|DF^j\|\le C_1 e^{H_j}\) on the initial segment. Under the inductive estimate on distances, the distortion exponent on that segment is at most \(C_2 e^{-V}\sum_{i\le j}e^{H_i}=O(e^{-C''})\) by geometric growth; take the implicit distance constant large, then \(C''\) large. In reverse time use the one-step Lipschitz estimate at the new inverse endpoint before the distortion bound. Only boundedly many steps remain beyond this stopping time, so the claim follows throughout. Up to the smaller threshold \(V-C''\) distance can be made smaller than any given coarse tolerance by choosing \(C''\) large.
3. Given a true physical period-m root, one may assign it **any** bi-infinite small Markov code and read a single word of length m, starting at a chosen seam. At a fixed seam, different roots always give different words by expansivity and periodicity. The weight \(e^{-S_m\phi}\) is bounded by a constant times the stationary cylinder probability of this word by Gibbs bounds. Thus even without any free separation between specified disjoint word intervals, their joint probabilities under the weighted roots are bounded above by \(C^{a+1}\) times the independent stationary product if there are a intervals. Split the full word into the specified words and intervening gaps, use Gibbs distortion and sum the gap probabilities after dropping compatibility. For a union of tuples use the same bound by addition. A factor m suffices to allow the seam to vary with the root or the tuple. In particular we never sum an exponentially small *additive* boundary error over factorially many possibilities in the present range.
4. The number of words of length \(\ell\) admitting a realization with \(H_\ell\le U\) is at most \(C e^U\), since each has stationary area probability at least \(C^{-1} e^{-U}\). In particular these words code the corresponding orbit segments to a fixed small tolerance. The same argument gives \(\#\{y\in{\rm Fix}(F^m):S_m\phi(y)\le U\}\le C e^U\).

Use the Markov rectangles strictly smaller than a fixed expansivity and cone tolerance throughout, refining a fixed number of times if necessary. Statement 3 works equally well for roots without a period-preserving symbolic code.

## F4. Long strings, stopping gaps and encodings

For each pair choose a minimal alignment. A source string is **long** if its expansion sum is at least \(R_0\), and otherwise short. Denote their numbers by h and \(s=k-h\). If \(h=0\) the target has total expansion at most \(k(R_0+1)\) by (F3), for large m. F3.4 and the bounded total source area weight give (F1) for this part directly.

Suppose \(h\ge1\). In source order record only the h long strings, of lengths \(l_i\), and the intervening gaps, of lengths \(g_i\ge0\), the latter aggregating **all** intervening short strings. Let \(u_i\) denote the first source point after the ith long string, \(v_i=F^{g_i}u_i\) the start of the next long string. These points coincide when the gap is empty. Indices are cyclic. The target order of the long strings determines a permutation \(\pi\) from endpoints i to beginnings indexed by the \(v_j\)'s, i.e. the target bridge leaving the ith long string ends at the arc starting from \(v_{\pi(i)}\). Drop the single-cycle restriction on the resulting order for upper bounds. Take m choices for each of the marked source and target starts, which is an overcount. All subsequent bounds allow overcounting of witnesses but not a factorial charge for short-string permutations.

Let \(s_i\) and \(s'_i\) be the number of short strings inside the ith source gap and the ith target bridge, with both totals s. Record their two weak compositions at cost \(C^k\). With \(U_i=H_{g_i}(u_i)\) and \(U_i'\) the actual expansion sum in the corresponding target bridge (after string i), set
\[
 b_i=\lfloor s_i(R_0+1)-U_i\rfloor,\quad
 b'_i=\lfloor s'_i(R_0+1)-U_i'\rfloor,\quad
 H_i=s'_i(R_0+1)-b'_i .
\]
These integers are nonnegative by (F3), with zero in empty gaps, and
\[
 0\le H_i-U_i'<1,\qquad
       \sum_i b_i\le\sum_i b'_i+Ck ,                            \tag{F5}
\]
since both sums of expansions use the same short strings up to their \(O(\delta)\) individual errors. For now fix these integer profiles. We will sum them with an exponential slack bound, not pay a logarithmic factor per gap.

Mark a long string as **medium** if \(R_0\le H_{l_i}<2R_0\) on it, and let b be the number so marked. Record the marked subset at cost \(2^h\). As a medium length is \(\le C R_0\) in ordinary dates, the number of possible long length tuples with sum \(\le m\) is bounded by
\[
 \frac{m^h}{h!}\min\left(1,(C h R_0/m)^b\right).               \tag{F6}
\]
Indeed without the restriction there are \(\binom mh\) positive length tuples. Otherwise choose the medium lengths directly and bound the remaining count by \(m^{h-b}/(h-b)!\). The source gap lengths have not yet been counted.

### Counting targets once the source is known

For a bridge from \(u_i\) to \(v_{\pi(i)}\), let its ordinary length be \(\ell\), its initial true target point w and \(w'=F^\ell w\). Necessarily
\[
 d(w,u_i)\le C\delta,\quad d(w',v_{\pi(i)})\le\delta,
 \qquad |H_\ell(w)-H_i|\le1.                                  \tag{F7}
\]
Use one step from the last preceding hit for the first inequality. For fixed actual x and source gap lengths:
* If \(H_i\le R_0+1\), there are at most C choices of \(\ell\) and of a coarse bridge code sufficient to distinguish targets. Indeed apply F3.2 to w and \(u_i\). Then \(H_\ell(u_i)=H_i+O(1)\), pinning \(\ell\) within a bounded interval. Through expansion \(R_0-C'\) every such bridge follows the forward trajectory of \(u_i\) within a small fixed tolerance, and at most a bounded number of dates remain; encode these by fixed small rectangles. A self-loop with an **empty target bridge**, i.e. \(\pi(i)=i,\ s'_i=0\), necessarily has \(g_i>0\): otherwise consecutive maximal strings would join. No analogous assertion on the gap lengths is required for nonempty bridges.
* If \(H_i>R_0+1\), the corresponding number is at most
\[
                     C(1+H_i)e^{(H_i-2R_0)_+}.                 \tag{F8}
\]
There are at most \(C(1+H_i)\) choices of \(\ell\). Follow the two given source endpoints forward and backward to expansion \(R_0-C'\), with \(C'\) sufficiently large, using the stopping times of those **source endpoints**. F3.2 shows that every admissible bridge stays in a small fixed tolerance there. Clip the wings if they meet. Otherwise the intervening segment has expansion at most \(H_i-2R_0+O(1)\), so use F3.4. Thus the whole bridge is determined within a small fixed tolerance.

Over all bridges, a fixed list of these lengths and codes determines at most **one** y. At dates of long strings every allowed y must be within \(\delta\) of the same source positions, and at the remaining dates two choices are uniformly close by the bridge codes. Use expansivity on the period. In particular, (F7) is a necessary condition in the small-bridge count; the number of possible source-to-target assignments within any bridge will not be used.

## F5. Independent source clusters at stopping lengths

For each source gap i use one contiguous code word covering the gap, padded on both sides to expansion
\[
    V_i=\begin{cases}
       R_0-C_0 & \text{if neither incident long string is medium},\\
       R_0/2-C_0 & \text{otherwise}.
    \end{cases}
\]
The first type is called enhanced. Take in each direction the first time the expansion reaches \(V_i\); use the interval from the left stopping date through the right stopping date. Both are measured from the corresponding near endpoint, \(u_i\) on the left and \(v_i\) on the right. These words **are disjoint**: on an intervening medium string both incident pads stop at half budget less \(C_0\), otherwise each stops at budget at most \(R_0-C_0\). The overshoot is \(\le\log6\), so a fixed large \(C_0\) leaves unused dates even with inclusive endpoints.

For each layout and choices of the source gap lengths and paddings, replace these words by independent draws with the stationary area law, as in F3.3. Write \(\bar u_i\) for the independent projection at the corresponding initial gap date and \(\bar v_i=F^{g_i}\bar u_i\). By F3.1 the two endpoints in the original tuple and the replacement are respectively within \(C e^{-V_i}\), and every sum used to define the lengths is preserved to \(O(1)\). Always enlarge tests to necessary conditions under these replacements. There is no claim that the different dates **within** a cluster are independent.

The summation over the unknown source \(g_i\) and pad lengths costs only a fixed factor per cluster when a single endpoint is tested. More precisely, after this summation the marginal law at either \(\bar u_i\) or \(\bar v_i\) is bounded by a constant times area, and the total independent comparison costs \(C^h\), besides the optional seam factor m. Indeed stationarity lets us put time zero at \(\bar u_i\). Each of the sums
\[
      H_{g_i}(\bar u_i)=s_i(R_0+1)-b_i+O(1)
\]
specifies \(g_i\) up to a bounded number of choices for a given \(\bar u_i\), by monotone growth. The two pad lengths likewise have a bounded number of choices, using the fixed \(g_i\). For the other marginal change variables to \(\bar v_i\) for each \(g_i\) and use the backward sum instead. The independent products may be summed separately after dropping the total cyclic length constraint. In this argument first take the union of the allowed word tuples for each length choice, use the independent upper comparison, and only then sum the resulting positive integrals. This avoids any assumption of independence of adaptively chosen stopping windows.

### Ordinary edges and empty loops

For each target bridge of small expansion \(H_i\le R_0+1\), with \(j=\pi(i)\ne i\), the independent draws at \(\bar u_i,\bar v_j\) satisfy a necessary relation whose conditional cost in either endpoint with the other fixed is at most
\[
                         C e^{H_i-R_0}.                        \tag{F9}
\]
Indeed choose a split date p in (F7) so the two parts of the true bridge have expansion \(H_i/2+O(1)\), including the possibility of a zero part. By (F7) and the endpoint replacement, each side may use an initial error \(O(e^{-R_0/2})\). Apply F3.2 from its endpoint:
\[
 \begin{split}
  d(F^p\bar u_i,F^{-p'}\bar v_j)&\le C e^{(H_i-R_0)/2},
               \qquad p'=\ell-p,\\
  H_p(\bar u_i)&=H_i/2+O(1),\\
  H_{p'}(F^{-p'}\bar v_j)&=H_i/2+O(1).
 \end{split}
\]
With \(\bar u_i\) fixed there are at most C choices of p. For each \(p'\) change variables from \(\bar v_j\) to \(F^{-p'}\bar v_j\) by invariance of area. In this latter variable the number of \(p'\)'s is bounded by the last line. The area of the ball in the first line gives (F9). Fixing the other endpoint is identical with time reversed. In particular there is no summation cost of order \(R_0\) for a small bridge. The two actual endpoint times in this relation need not be read off from the independent draws; the enlarged condition suffices. When \(s'_i=0\) and both clusters are enhanced, the cost improves to \(C e^{-2R_0}\) by directly comparing the two positions at that date.

For an empty self-loop \(s'_i=0,\ \pi(i)=i\), (F7) forces
\(d(\bar u_i,F^{g_i}\bar u_i)\le C e^{-R_0/2}\) with \(g_i>0\). At a fixed \(g_i\) this costs \(C e^{-R_0}\) by the uniform displacement density D §1. Sum over the at most \(C(s_i+1)(1+R_0)\) possible lengths, with the same bounded pad choices. These isolated loop charges are used separately, not in a forest elimination.

## F6. Forest summation and closing the estimate

In counting permutations on h labels with r cycles use \(\le 2^h h!/r!\) as in F2, cancelling the factorial of (F6). Retain from each nonloop cycle a forest of small edges where (F9) is used. One may discard all large edges \(H_i>R_0+1\). If the entire nonloop cycle is small, drop one edge as specified below. A small self-loop is either empty, estimated by D, or is dropped. The total conditional costs on the kept nonloop edges multiply: remove leaves in turn, using the one-endpoint marginal from F5. Isolated vertices cost at most C. Empty loops are separate components. This proves the claimed forest accounting also for paths of length zero.

After dividing the target count by \(e^{kR_0}=N^{k/2}\), distribute \(e^{2R_0}\) from the layout \(m^h\le C^h e^{2hR_0}\) to each of the h edges. Thus the normalization available on edge i is \(e^{(1-s'_i)R_0}\). Together with (F7)–(F9) and the coarse bridge codes this gives:
* For a kept small edge the cost is \(\le C e^{s'_i-b'_i}\), with the additional factor \(e^{-R_0}\) for an empty edge whose endpoints are enhanced. For an empty self-loop the cost is instead bounded by \(C(s_i+1)(1+R_0)\).
* On a large edge \(s'_i\ge2\). The bound (F8) after normalization is
\[
 C(1+H_i)\exp((1-s'_i)R_0+(H_i-2R_0)_+)
      \le C^{1+s'_i} e^{-b'_i/2}.
\]
Indeed the exponent is at most \(-(R_0+b'_i)/2+s'_i\) by splitting at \(H_i=2R_0\), and the factor \(1+H_i\le(1+s'_i)(1+R_0)\) is absorbed.
* In a cycle of small edges with at least one nonempty bridge, drop a nonempty edge. Even with no constraint its normalized cost is \(\le C^{1+s'_i}e^{-b'_i/2}e^{R_0/2}\), since \(b'_i\le s'_i(R_0+1)\) and \(s'_i\ge1\). This includes all nonempty small self-loops. Call their collective number of dropped edges \(r_+\).
* In a nonloop cycle of empty edges with at least one doubly enhanced edge, retain such an edge and drop a **different** edge. The gain \(e^{-R_0}\) cancels the loss \(e^{R_0}\) completely. In all remaining nonloop, all-empty cycles drop one edge at cost \(e^{R_0}\) per cycle. Their number \(r_0\) is at most \(2b\), since each such cycle contains at least one nonenhanced cluster, incident to a medium string.

There is an overall slack factor \(e^{-\sum b'_i/2}\). Summation of both integer lists costs at most \(C^k\) by (F5): bound this factor by
\(e^{Ck-(\sum b'_i+\sum b_i)/4}\)
and sum two geometric products. Also \(\prod_i(1+s_i)\le2^s\). Let \(r_1\) count empty self-loops, so \(r\ge r_++r_0+r_1\). The only remaining losses apart from \(C^k\) and polynomial factors in m are at most
\[
 \begin{split}
 &\frac{e^{R_0 r_+/2}e^{R_0 r_0}(1+R_0)^{r_1}}{r!}
       \min(1,C h R_0/m)^b\\
 &\hspace{5mm}\le
 \frac{(C m^{1/4})^{r_+}}{r_+!}
 \frac{(C\sqrt{h R_0})^{r_0}}{r_0!}
 \frac{(1+R_0)^{r_1}}{r_1!}\\
 &\hspace{5mm}\le
       \exp[C m^{1/4}+C\sqrt{hR_0}+1+R_0]\le C'^k .
 \end{split}                                                    \tag{F10}
\]
For the second factor use \(b\ge r_0/2\) and \(e^{R_0}=\sqrt N\asymp\sqrt m\). The first line may be maximized over the actual cycle types at fixed r before counting permutations. Summing over remaining integer parameters costs only polynomial factors. The last estimate uses \(h\le k,\ k\ge m^{1/3}\), also absorbing all such polynomial factors and the two temporal origins and the seam. This proves (F1) on the entire remaining range.

## F7. Odd part of the same all-break law

In a possibly smaller but still fixed complex disk, write \(H_N(t)\) for the left side of (F2), put \(w=F_2t^2/2\), and define \(S_j(w)=\int_0^1 u^{j-1}\cosh(wu)\,du\). Then
\[
 \boxed{\quad
 \sqrt N\,\frac{H_N(t)-H_N(-t)}2
       \longrightarrow \frac{F_3t^3}{12}
                         \big[S_1(w)+3S_3(w)\big].
 \quad}                                                         \tag{F11}
\]
This is also valid on distinct primitive orbits. In fact through \(k\le c_0\log m\) use R1. For \(k=4j-1,\ p=2j-2\), the normalized coefficient after multiplication by \(\sqrt N\) tends at fixed k to
\[
          \frac{(F_2/2)^p}{p!}\frac{F_3}{12}
                          \int_0^1 u^p(1+3u^2)\,du.
\]
This follows from \(P_2=1-2s,\ P_3=(1+3(1-2s)^2)/4\) by evenness in \(1-2s\). For \(k=4j+1\) there is an extra \(N^{-1}\) after the displayed normalization. The absolute normalized R1 leading coefficients are bounded by \(C^k\), since \((m)_k/m^k\le1\), each profile has at most three nondimer cycles and its integral is bounded by 1. The same holds for the full coefficients on this logarithmic range by uniform R1. For larger k, (F1) gives a geometric tail after the extra \(\sqrt N\) if the fixed disk is decreased until \(C\sup(N/m)|t|<e^{-2/c_0}\) throughout it. Normal convergence and summing over even p prove (F11). The expression detects a genuine three-cycle contribution and does not require a rate in the even part.
