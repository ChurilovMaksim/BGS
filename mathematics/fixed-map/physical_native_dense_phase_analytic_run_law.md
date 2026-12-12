# An all-ranks analytic law for the minimum number of broken links

12 December 2026. **Working proof for independent audit.** Inputs: **bgs_20261212_dense_phase_natural_run_minimum.md** (N), **bgs_20261212_dense_phase_all_run_signs.md** (R), and the physical Gibbs, weight, cone and displacement inputs A, G, D there. The high-rank estimate below is independent of the signs and works at **every fixed radius**, including 1. No use of the almost-everywhere result for longer signed thresholds.

## H1. Statement

Let \(E_{ij}=1_{\{d(x_i,y_j)\le R/\sqrt N\}}\), \(R>0\) fixed, \(m\asymp N\), odd N, in the original physical convention of N. Define \(b(E)\) as in N and set the generating kernel to zero when \(b(E)=+\infty\), including at parameter zero. At exact level k denote the signed and absolute sums by
\[
        T_k=\sum_{b(E)=k}\overline{\beta(x)}\beta(y),\qquad
        U_k=\sum_{b(E)=k}|\beta(x)\beta(y)| .
\]
There is a constant C depending on the band and R, not on k, such that
\[
                     U_k\le m (C\sqrt m)^k\qquad(1\le k\le m). \tag{H1}
\]
More strongly the bound for \(k\le m^{1/3}\) has a factorial tail in k as quantified below. At fixed R and for some fixed \(t_0>0\), locally uniformly in complex \(|t|<t_0\),
\[
 \boxed{\quad
 \frac1m\sum_{x,y\in{\rm Fix}(F^m)}\overline{\beta(x)}\beta(y)
       \left(\frac{t\sqrt N}{m}\right)^{b(E)}
     \longrightarrow \frac{\sinh w}{w},
 \qquad w= \tfrac12 t^2 F_2(R).
 \quad} \tag{H2}
\]
The quotient is continued at zero. The same formula with the constant term 1 removed holds on distinct primitive orbits. The coefficient is
\[
 F_2(R)=\frac2\pi\int\left[\operatorname{Si}(q_a A_a R^2)
                                  -\operatorname{Si}(A_a R^2)\right]da
\]
in N14 notation. The absolute counterpart replaces \(F_2(R)\) by the positive two-jump cell volume \(4R^2\int c_a(q_a-1)\,da\). In particular this is a **sum over every finite minimum**, not a rank cutoff. The fugacity of a break is \(O(m^{-1/2})\); it is not the unweighted full form factor.

We first prove H1. All constants C below may change. Write \(G_0=\log m\), \(\Phi_i=\sum_{a_i\le j<a_{i+1}}\phi(x_j)\) for the unstable log expansion along the ith half-open string, in the actual unit adapted unstable frame; \(\log5\le\phi\le\log6\) and \(\phi\) is Lipschitz. Use the source cut and permutation notation of N. A given alignment fixes y uniquely from x by expansivity. In every accepted alignment we have
\[
 d(x_{a_i},x_{a_{\pi(i)}})\le C/\sqrt m,\qquad
 \sum_{j}|\,\phi(x_{s(j)})-\phi(y_j)\,|\le C k/\sqrt m, \tag{H3}
\]
where \(s(j)\) is the source matched to target date j. These follow from the incoming last hit and the cone bound on each string. In particular the absolute pair weight is \(\le C^k e^{-S_m\phi(x)}\) by G (5). We may count with multiplicity for positive upper bounds unless we explicitly count a union; when using a count of **distinct targets** no alignment multiplicity is allowed.

## H2. A chronological tilted bound

Use the area Gibbs code with exponential distortion as in G. Uniformly for \(1\le T\le G_0\) and a fixed sorted layout with permutation \(\pi\) of r cycles, the source mass subject to the first condition of H3 obeys
\[
 \sum_{\rm H3} e^{-S_m\phi(x)}
       \exp\!\left(\sum_i\min(T,\Phi_i)\right)
       \le m^C C^k e^{Tr}. \tag{H4}
\]
The polynomial prefactor is harmless here because we use H4 only for \(k\ge m^{1/3}\). No independence is imposed on adjacent cuts.

Here are details. Work first with the stationary Gibbs law of the two-sided code. In a block of symbols \([p,q)\), every realization has sums \(S_{p,q}\phi\) agreeing up to a fixed constant by summable variations. Write \(V(p,q)\) for their infimum; a block has probability \(\asymp e^{-V(p,q)}\) by the pressure-zero Gibbs property. Choose a sufficiently fine Markov coding, with diameter below the cone tolerance. A block around a date a extending at least \(T/2\) in each direction in this expansion metric fixes its position to \(C e^{-T/2}\), allowing a fixed additive loss in the endpoint sums. Indeed the two realized orbit segments stay uniformly close; the unstable difference at a is bounded by the inverse forward expansion up to a constant, and similarly the stable difference by the backward unstable expansion. For example use the local bracket to split the two trajectories, bound each leaf length by pulling back from the appropriate endpoint, and apply bounded distortion along the tracking segments (the sum of distances is bounded by the two cones). The reciprocal stable expansion holds up to a bounded endpoint factor by area preservation and the bounded transverse determinant.

For a cut a write \(e(a)\) for the first \(n>a\) with \(V(a,n)\ge T/2\), and \(b(a)\) for the last \(p<a\) with \(V(p,a)\ge T/2\). Both depend just on the indicated words, by monotonicity of the positive sums under extension. Both endpoint sums are \(T/2+O(1)\), and the words have length \(O(1+T)\). The endpoints \(e(a)\) are nondecreasing with a. Start the observed prefix sufficiently far before the first cut and reveal it through \(e(a)\) at each successive cut (half-open convention). The event of each specified prefix at its stopping endpoint is a cylinder. At every cut except the chronologically first one of its cycle, choose among earlier cycle labels one at smallest distance d along that cycle. By H3, the current cut position is within \(Cd/\sqrt m\) of that earlier one, hence within \(Cd e^{-T/2}\) of a fixed previous-prefix representative. Testing this enlarged ball using the current \([b(a),e(a))\)-word representative is sufficient. The test is measurable at that prefix and its stationary probability for a fixed center is \(\le C d^2 e^{-T}\) by area and the block diameter.

Let \(a'\) precede a in chronological order, \(e'=e(a')\). Conditional on the prefix through \(e'\), the expected product of this test and
\(\exp(\min(T,V(a',a)))\) is at most \(C d^2\). Indeed sum over all candidate \([b(a),e(a))\)-words. If \(b(a)\ge e'\), the conditional probability is at most C times its stationary probability by Gibbs concatenation, summing over any gap. If \(b(a)<e'\), an admissible overlapping word has conditional probability at most
\[
             C\exp(S_{b(a),e'}\phi)\times
                         \text{its stationary probability}.
\]
This follows by cancelling the given prefix in the Gibbs cylinder bounds. Moreover
\[
 S_{b(a),e'}\phi
    = S_{b(a),a}\phi + S_{a',e'}\phi - S_{a',a}\phi
    \le T-V(a',a)+C .
\]
These identities use signed interval subtraction, also if \(a<e'\). Thus the tilt times the probability multiplier is at most \(C e^T\) in both cases. The candidate words, despite varying endpoints, define disjoint stationary events because both stopping endpoints are read from the word itself. There is no factor proportional to T. At a first occurrence of a cycle discard the test and bound the tilt by \(e^T\); the gap preceding the very first cut is cyclic and its tilt is charged to that first root. Replacing all V by true sums costs \(C^k\).

Finally the product of the \(d^2\) factors is at most \(C^k\): in a cycle of length z the labels whose distance from all earlier labels is at least j are pairwise j-separated, at most \(Cz/j\) of them. Sum \(\log d\) over dyadic levels. To transfer to periodic source mass, extend a periodic coding word by \(C G_0\) symbols at either end. Its stationary cylinder probability is at least \(m^{-C} e^{-S_m\phi(x)}\), the extended cylinders of distinct rooted codes are disjoint, and the enlarged prefix tests still pass. Alternatively the identical argument uses a small Bowen ball on the extended interval about each physical source orbit: these balls are disjoint by expansivity, have area at least \(m^{-C}e^{-S_m\phi(x)}\) by the Gibbs Bowen-ball estimate, and every date in the original period is determined within \(O(m^{-2})\) by the cone estimate with large pads. The tilt sums change by a bounded amount by distortion. This second argument does not require any periodic coding boundary exception. It proves H4 for the full geometric sum.

For use here and below the fixed-small-radius area Bowen-ball estimate is simply comparability to \(e^{-S_n\phi}\): in a local stable/unstable rectangle take stable length a small fixed constant and unstable length a constant times \(e^{-S_n\phi}\). Stable segments contract, and up to the first possible small-scale exit the unstable segments have bounded distortion by summing their backward contractions. A sufficiently small leading constant prevents that exit, giving the lower bound. Conversely tracking over the whole segment gives the same upper length bound by the bracket argument above. The product charts have bounded Jacobian above and below.

## H3. Small and intermediate ranks

For \(k<m^{1/3}\) use N5–N7's **positive** count with gap threshold \(C\log m\), not H4. It does not require \(k\le c\log m\): in this range at least one gap is long, \(k/\sqrt m=o(1)\), the cyclic atom comparison is uniform on increasing the fixed logarithmic constant, and the coding errors are still exponentially small after \(\exp(O(k\log m))\) schedules. Improve the factor \((k+1)^{2u}\) in N6 to \(C^k\) by using just the length of the chosen repeated cycle for each root displacement; those cycles are disjoint and the product of their squared lengths is at most \(C^k\). With r cycles there are at most \(2^k k!/r!\) permutations (list ordered cycle lengths then divide by \(r!\)). Denote by t the number of short gaps. We have \(a-u\le\min(r,(k-t)/2)\), since each nonrepeated component has at least two temporal clusters. Thus the total divided by \(m m^{k/2}\) is at most
\[
 C^k\sum_{r,t}\frac{(k\log m)^t}{r!}
                  m^{\min(r,(k-t)/2)-k/2}
       +O(e^{-cm}). \tag{H5}
\]
This is at most \(C^k\). In fact using
\(\min(r,(k-t)/2)\le r/6+5(k-t)/12\)
gives a factorial tail: after increasing C, \((k\log m)m^{-5/12}\le1\), and if \(r\ge k/4\) retain \(1/\lfloor k/4\rfloor!\), otherwise retain \(m^{-k/24}\le (k+1)^{-k/10}\) for sufficiently large k in this range. This proves H1 for small k and the asserted stronger control.

For \(m^{1/3}\le k\le\sqrt m\), classify gaps of **time length** at least \(\lceil G_0/\log5\rceil\) as long and all others as short. Let L and \(s=k-L\) be their counts. For a specified list of s short lengths, at most
\[
                 C^k m^{C}\,m^L/L!
\]
layouts are possible, by choosing their locations among the k gaps, choosing a first cut and composing the remaining length into L positive parts. This bound also covers \(L=0\). The target origin costs another m. Choose \(T=G_0/2\) if \(r\le s\), \(T=G_0\) otherwise. Each long gap pays \(e^{-T}\) by H4, and for each short length l one can sum
\(\exp[-\min(T,l\log5)]\) at constant cost over all \(l\le C G_0\). Using \(k!/L!\le k^s\) and the permutation count above gives
\[
 U_{k,L,r}\le m^C C^k (m e^{-T})^L k^s e^{Tr}/r!.
\]
Since \(k^r/r!\le e^k\), at \(r\le s\) this is bounded by
\(m^C C^k m^{(L+r)/2} k^{s-r}\le m^C C^k m^{k/2}\).
At \(r>s\) it is at most
\(m^C C^k m^r k^{s-r}\le m^C C^k m^{k/2}\), since \(r\le k/2\). All polynomial prefactors are absorbed by increasing C in this range.

## H4. The entropy bound for high ranks

Assume \(\sqrt m\le k\le C_*m/G_0\), put \(\alpha=\log k/G_0\), \(T=\log k\), and call strings with **actual** \(\Phi_i\ge T\) long. Write \(L,s\) for the counts of long and short, and
\(S=\sum_{\rm short}\Phi_i\). Each long time length is at least \(G_0/(2\log6)\), each short one at most \(C G_0\). Let \(\mathcal E(k,L,u)\) be the Boolean union of all accepted alignments of these counts with \(u\le S<u+1\), \(0\le u\le CkG_0\) integral. In this section the absolute weight is for **distinct pairs** in the union. For some fixed \(\sigma>0\) it satisfies
\[
       W(k,L,u)\le C^k m^C\,m^{(1-\sigma)L} e^u. \tag{H6}
\]
The power saving in L is needed only for \(\alpha\) close to 1.

Start with the aligned long intervals only. In the target order merge any consecutive ones with intervening gap \(w<\gamma G_0\), \(\gamma=10^{-2}\), if the alignment offsets agree. Such a gap has the same time length and no other long arc in the source, because its length is less than every long length. The two orbits are within a fixed small tolerance on it by the forward Lipschitz bound \(6^{w+1}R/\sqrt N=o(1)\) from the preceding endpoint, and then within \(R/\sqrt N\) by the two-cone estimate using both endpoints. Thus the merged interval still tracks. If all gaps merge cyclically, the two orbits are rotations by expansivity and cost \(O(m)\). Otherwise there remain \(B\le L\) merged intervals with the same lower length bound, and all target gaps shorter than \(\gamma G_0\) have differing offsets across them. The sums of \(\phi\) over all uncovered source dates and all uncovered target dates are each \(\le u+1+Ck/\sqrt m\) by H3 and positivity. Each total uncovered time length is \(\le C k G_0\).

For fixed B specify the B merged source starts, the target order, a target origin, and the lengths \(v_i,w_i\) of the source and target gaps respectively. The source starts and source gaps determine the interval lengths. The count before choosing the gaps is at most \(m\binom mB B!\le m^{B+1}\). This describes a **cover** of the union, not a count of arbitrary permutations of the omitted short arcs. It is permissible to forget all matching constraints inside the gaps.

Write \(\rho(x)=e^{-S_m\phi(x)}\). For a fixed x the \(\rho(y)\)-mass following these intervals is bounded by
\[
 C^B\exp\!\left[-\sum_{\rm merged}\Phi_x
                        -c\sum_i\min(w_i,G_0)\right]. \tag{H7}
\]
To verify this for the full geometric periodic set, use disjoint small m-step Bowen balls about y of area comparable to \(\rho(y)\), as in H2. On such balls each required segment tracks the corresponding x segment within a fixed small tolerance. In fact on the y orbit itself this remains true through the first \(\min(w_i,\lfloor .02G_0\rfloor)\) dates of the next gap, by the forward Lipschitz bound from the last matched point (one extra iteration included). These augmented intervals are disjoint in target time. For ordinary area, simultaneous tracking on disjoint intervals costs at most \(C^B\) times the product of single-interval upper bounds: take a sufficiently fine Markov code, sum the words on each interval meeting the tracking test, and use the Gibbs upper concatenation inequality \(C^{B}\prod\mu[\text{word}]\), summing over any intervening gaps. Each such word union remains in a slightly enlarged fixed-tolerance Bowen tube, with mass at most C times the exponential of minus the actual expansion sum. Any cyclic seam can be placed at an interval start. Since \(\phi\ge\log5\), the pads prove H7. No additive coding error is multiplied by an exponential number of targets.

There is also a source-only gain when target gaps are narrow. If \(w_i<\gamma G_0\), the source position at the preceding interval's source end (first date after that interval), advanced by \(w_i\), is at distance
\[
          \le C\,6^{w_i+1}/\sqrt m\le m^{-.45}
\]
from the next interval's source start, for large m. These two source dates are distinct by the differing offsets. Let b count the narrow target gaps. Their source constraints have \(\rho(x)\)-mass at most
\[
                       C^B m^{-.02 b}+O(e^{-cm}). \tag{H8}
\]
Indeed use one source cluster per **source** gap, including both its interval end and its successor start, padded at both ends by \(\lfloor .04G_0\rfloor\) symbols. Such blocks have free separation \(\ge .19G_0\) for large m by the lower bound on the merged lengths. The shifted end dates just used are still covered with a margin \(\ge .029 G_0\). Any extension therefore keeps their tests at radius at most \(m^{-.04}\), since \(.029\log5>.04\). G §3 gives an upper product comparison \(C^B\), allowing a single additive coding error; alternatively apply the Gibbs upper concatenation bound after extending the periodic word by logarithmic pads, at cost \(m^C\), harmless throughout H6. In the independent area product, the graph on these B source clusters has at most one incoming and one outgoing tested edge at each vertex, by the target ordering. Thus it consists of paths and cycles, with isolated loops allowed. Retain a spanning forest of the nonloop edges and all loops; there are at least \(b/2\) retained tests. Each tree edge costs \(C m^{-.08}\) by a leaf integral and each loop costs the same by the nonzero true lag displacement estimate D. This proves H8, even allowing a decrease of the exponent.

Now the absolute pair weight is bounded by
\(C^k \rho(x)\rho(y)e^{S_m\phi(x)}\), or by the same bound with y instead of x. Use H7 and the bound on the uncovered expansion to cancel the whole merged expansion, then sum over x using H8. The coding error in H8 is harmless here since \(B=O(m/\log m)\); if needed for a very large fixed \(C_*\), use the logarithmic-pad version of H8 with no additive error. Taking the transposed estimate without its additional near-edge tests gives the same bound with v replacing w and without \(m^{-.02b}\). Their geometric mean bounds the mass for fixed data by
\[
  C^k m^C e^u\,
      m^{-.01 b}\exp[-c'\!\sum_i(\min(v_i,G_0)+\min(w_i,G_0))].
\]
For every nonnarrow w use half of its exponential to gain \(m^{-c'\gamma/2}\); together with the narrow tests this gains \(m^{-\sigma B}\) for a fixed \(0<\sigma<1/4\). The rest sums over all gaps at cost \(C^k\), since \(\sum_i(v_i+w_i)\le C kG_0\) permits insertion of \(\exp[-\sum_i(v_i+w_i)/G_0]\) at cost \(C^k\), and
\[
           \sum_{n\ge0}\exp[-c''\min(n,G_0)-n/G_0]\le C .
\]
This proves H6 after summing \(B\le L\). When \(L=0\), simply use the uncovered bound for the entire x expansion and \(\sum\rho\le C\), with no merged intervals at all.

## H5. Combining the two estimates

For the same \(k,L,u\), H4 gives a second bound. A specified ordered short length list \(\ell_1,\ldots,\ell_s\) costs at most
\[
 C^k m^C (m/k)^L k^s e^{-u}
\]
in the layout and source sum: use \(e^{Tr}/r!=k^r/r!\le e^k\), sum permutations and layouts as in H3, and use that the short tilt is exactly S. If any layout contributes, then \(\sum\ell_i\le (u+1)/\log5\). As a result for every fixed \(\xi>0\),
\[
 W(k,L,u)\le C_\xi^k m^C (m/k)^L k^s e^{-(1-\xi)u},\qquad
 W(k,L,u)\le C^k m^C (m/k)^L(kG_0)^s e^{-u}. \tag{H9}
\]
The first bound uses \(\sum_{\ell\ge1}e^{-\xi\ell\log5}<\infty\); the second just uses the maximum short length.

For \(.5\le\alpha\le1-\sigma\), interpolate the **first** H9 estimate with the weaker H6 obtained by dropping \(\sigma\) there, using exponent \(\theta=1/(2\alpha)\) on H9 and \(1-\theta\) on H6. Choose \(\xi=\sigma\), so \(1-(2-\xi)\theta\le0\). The powers of m on the L and s factors respectively are
\[
       \theta(1-\alpha)+(1-\theta)=1/2,
            \qquad \theta\alpha=1/2 .
\]
For \(\alpha\ge1-\sigma\), use the geometric mean of the **second** H9 and the full H6. The L exponent is \((2-\alpha-\sigma)/2\le1/2\); the s term is \((kG_0)^{s/2}\le (C_*m)^{s/2}\). Thus in all cases \(W\le C^k m^C m^{k/2}\). There are only polynomially many L,u. Every pair at level k belongs to at least one such union. This finishes H1 in this range, absorbing the polynomial.

Finally for \(k>C_*m/G_0\), take \(C_*\) a sufficiently large fixed constant. The total absolute weight is at most \(e^{Cm}\) by the elementary root count and G (5), which is bounded by \(m^{k/2}\) by choice of \(C_*\). This completes H1.

## H6. Resummation

For fixed k, N and R prove the leading coefficient by area integration. The fixed-k derivation works at any fixed R without assuming nonzero margins when read as an additive estimate: the constants are bounded, the discarded defect counts lose powers of m, and the local error is \(O(m^{-1/2})\) against the positive scale. For the limit H2 we need only that all levels other than multiples of 4 have \(T_k=o(m(m/\sqrt N)^k)\). This follows from the cycle parity bound and N6–N8 at fixed k (for \(k=1,2\) there are no such permutations). At \(k=4j>0\) only \(2j\) transpositions survive, with coefficient
\[
       \lim \frac{T_{4j}}{m}\left(\frac{\sqrt N}m\right)^{4j}
             =\frac{(F_2(R)/2)^{2j}}{(2j+1)!}.
\]
Indeed the connected-class integral is \(1/(2j+1)\). The absolute case is the same local calculation with unit phase and positive cell volume. At zero breaks the primitive rotations give \(1+o(1)\) after division by m by G (5) and the area periodic normalization, with imprimitive diagonal negligible; there is no zero level on distinct primitive orbits. H1 gives a geometric majorant on a fixed disk about zero in t. Termwise passage to the limit proves H2, the absolute version and local uniform convergence, including derivatives on smaller disks. In particular the analytic law uses no truncation of the observable.
