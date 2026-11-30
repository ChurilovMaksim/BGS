# Signed deletion of sparse edits with rearranged common coordinate blocks

Project proof, 30 November 2026; independently reviewed in the exact stated scope. The flatness and mixing hypotheses below hold for the original odd-dimensional \(U_N=e^{i10^{-80}NA_N}M_N\) by [BGS-FM-021](position_chain_mixing.md). All pair phases and weights are then for that same fixed operator, with no averaging of coupling, dimension or matrix. This does **not** evaluate the remaining Heisenberg trace defect.

## Exact class and estimate

Let \(U\) be \(N\)-dimensional unitary, \(P_{uv}=|U_{uv}|^2\), \(J_{uv}=1/N\), \(q=\max P_{uv}\le C/N\), \(\|P-J\|\le\rho<1\), \(N\ge C\ge1\). The two rooted length-\(m\) words \(x,y\) have coordinate circles \(V=\mathbb Z/m\mathbb Z\); write \(a(x)=\prod_i U_{x_i,x_{i+1}}\). A witness is a partial bijection \(f:D\to E\) between subsets of the two circles, with \(x_i=y_{f(i)}\) on \(D\). Exactly \(h(f)=m-|D|\) positions on each side remain unmatched.

Its runs are the maximal nonempty source intervals in \(D\) on which \(f(i+1)=f(i)+1\). Thus each run is a contiguous directed common block; a run ending at \(i\) has either \(i+1\notin D\) or \(f(i+1)\ne f(i)+1\). Exclude full-circle translations as witnesses (they have no genuine terminal cut). Require, only at the end of a run of length at least \(\ell\) vertices,
\[
                         x_{i+1}\ne y_{f(i)+1}.
\]
Shorter runs and unmatched letters and their placements are otherwise unrestricted.

Fix integers \(R\ge3,Q\ge0,\ell\ge1\). Let \(\mathcal A_{m,R,Q}^{[\ell]}\) be the set, counted **once per ordered rooted pair**, admitting one such witness of \(1\le r(f)\le R\) runs and \(h(f)\le Q\). Set \(B=[16(R+Q)+Q]\ell\), \(H=R m^{3R}\). If \(m>Q+RB\), then
\[
 \left|\sum_{(x,y)\in\mathcal A_{m,R,Q}^{[\ell]}}
             a(x)\overline{a(y)}\right|
 \le H C^{R+Q}N^{R+Q}\rho^{m-Q-RB}
      + H^2 C^{R+Q}N^Q(C/N)^{8(R+Q)}.                  \tag{1}
\]
Excluding forward cyclic rotations costs at most \(Hm C^{R+Q}N^Q(C/N)^{8(R+Q)}\). Excluding reverse cyclic rotations costs at most \(Hm C^{R+Q}N^Q(C/N)^{(m-Q-2R)/2}\).

On any fixed band \(aN\le m\le bN\), \(0<a\le b<\infty\), take \(R+Q\le\sqrt{aN/(80\ell)}\). The first term and reverse overlap are exponentially small in \(N\), the second and forward overlap are \(O(\exp[-c(R+Q)\log N])\). Fixed \(\ell\) allows \(R,Q\asymp\sqrt N\). For \(R\ge Q,\ \ell=1\), the class includes every nonrotation ordered pair at coordinate Hamming distance at most \(Q\) from **any** rotation of the other word: match all equal aligned sites. Their common runs occur between mismatches, and the terminal successor labels differ by definition. This includes pairs whose occupation arrays differ, so they cannot appear in any block permutation of an entire word.

The finite estimate also allows larger \(Q\) when few matched runs are used. If \(m-Q-RB\ge aN/2\) and \(R+Q\le c_\rho N/\log N\) for sufficiently small \(c_\rho>0\) depending on the band and \(\rho\), the same decay statements follow. In particular with fixed \(R,\ell\) it permits \(Q\) of order \(N/\log N\).

## Proof

**Geometry count and equality bound.** Specify each of \(r\) runs by its source start, length, and target start, at most \(m^{3r}\) geometries. Keep actual partial maps as witnesses rather than their potentially redundant descriptions. At fixed geometry \(f\), merge the \(m-h\) matched pairs of positions into one variable each, and keep the remaining \(2h\) unmatched variables separate. Internal links of common runs multiply as stochastic \(P\) edges. All other \(2(h+r)\) single \(U\) factors cost at most \(q^{h+r}\). An additional graph identifying merged position-variables has rank \(d\) (number of variables minus number of components). Let \(d_0\) be the rank of its induced identifications among the \(r+2h\) common starts and unmatched vertices. There are at most \(N^{r+2h-d_0}\) start/unmatched choices. Reveal the open chains in forward order; exactly \(d-d_0\) later visits must hit a specified label, with conditional probability at most \(q\) each; unrestricted row sums are one. Therefore the constrained absolute total at this geometry is at most
\[
 (Nq)^{r+h} N^h q^d (Nq)^{-d_0}\le C^{r+h}N^h q^d,   \tag{2}
\]
using \(Nq\ge1\). No independence of overlapping equality constraints is assumed.

**Exact once-counting and protected suffixes.** For every \(f\)-run \(i_1,\ldots,i_n\) with \(n>B\), protect its matched pairs from \(i_B\) through \(i_n\). At each eligible presentation let \(D\) be the number of all eligible competitor maps for the same pair. Exact weight \(1/D\) makes the sum once-counted even for periodic words and differing run counts. Replace it by \(1/\widetilde D\), where \(\widetilde D\) retains only competitors \(g\) agreeing with \(f\), including being defined, on every protected suffix.

If \(g\) fails on any protected set, it did not agree for \(\ell\) consecutive positions among the first \(B\) of that run. Such an agreement would force continuation within that \(f\)-run: at the first attempted departure, the \(g\)-run has length at least \(\ell\), but its actual next \(y\) symbol equals \(y_{g(i)+1}=y_{f(i+1)}=x_{i+1}\), forbidden even if \(g(i+1)\) is undefined. Partition the first \(B\) positions into intervals of length \(\ell\). At least \(B/\ell\) fail to agree, at most \(Q\) because \(g\) is undefined, so at least \(B/\ell-Q\) of \(g\)'s matches impose nontrivial equalities between distinct merged variables for \(f\). The graph of these edges has degree at most two including parallel multiplicities: a merged variable has one source and one target copy, each used at most once by \(g\), and an unmatched variable has just one copy. Paths, cycles and two-edge parallel components have rank at least half their edge count. Thus the rank is at least \(8(R+Q)\). The difference of reciprocal weights is bounded by one. Bound it via (2) over at most \(H^2\) pairs of geometries to obtain the second term in (1).

**Exact simultaneous contractions.** For the fixed \(f\), the exterior mask \(1/\widetilde D\) times its eligibility indicator does not depend on the shared labels at \(i_{B+1},\ldots,i_n\) in any protected run. An agreeing \(g\) matches each of these source positions to the same target; its injectivity means they cannot occur in nontrivial equality checks. None of these free positions can be a successor in a tested mismatch on either word: its preceding matched pair belongs to the protected set and advances consecutively in both words under both maps. Fix the first protected vertex \(i_B\) and all exterior letters.

Each protected run then sums independently to
\[
                  \sum_v(P^{n-B})_{zv}U_{vu}\overline{U_{vw}},
\]
with \(u\ne w\) by eligibility at the end of the long run. The \(J\)-part vanishes by column orthogonality. Its modulus is at most \(\rho^{n-B}\), since \(P^j-J=(P-J)^j\) and the two columns have norm one. All free variables are disjoint between protected runs, even when exterior head values coincide. Their exponents sum to at least \(m-h-rB\). If \(r_*\) protected runs were contracted, the other unshared factors have modulus bounded by \(q^{h+r-r_*}\). The remaining open chain sums are at most one for each of the \(N^{r+2h}\) possible start/unmatched choices. Since \(N^{r+2h}q^{h+r-r_*}\le C^{R+Q}N^{R+Q}\), this proves the first term in (1) after summing geometries.

**Rotation overlaps.** If a full forward rotation \(g\) matches the same pair, \(f,g\) cannot agree for \(\ell\) consecutive positions, because the first later termination of that \(f\)-run violates visibility with \(g\) still advancing. Thus at least \(\lfloor m/\ell\rfloor-h\ge16(R+Q)\) defined \(f\)-matches disagree with \(g\). For a matching reverse rotation \(g\), the composition \(g^{-1}f\) has slope \(-1\) within each run, so it fixes at most two source positions per run. At least \(m-Q-2R\) defined matches disagree. Both cases impose the same degree-at-most-two equality graph after merging \(f\)'s matched variables, and rank at least half the number of disagreeing matches. Equation (2) over at most \(Hm\) geometries proves the quoted exclusions (periodic repetitions can only overcount the absolute bound).

## Comparison and exact limitation

At \(Q=0\) this gives the previous visible or relaxed complete block-permutation classes. The difference of the signed sums at \(Q>0\) and \(Q=0\) is negligible since both classes independently satisfy (1). This is for the **specified difference of sets**, not an arbitrary census-specified subset. Densely unmatched pairs, more highly fragmented shared blocks and the interactions between those sectors remain. In particular there is no evaluation here of the negative ramp-to-plateau correction above \(m=N\).

## Reproducibility and formalization boundary

See the [proof-scope audit](../../record/audits/20261130-coordinate-alignment/scope.md) and the [portable exact replay](../../computations/verification/bgs_coordinate_alignment_replay.py). The finite checks do not prove the asymptotic claims. No external refereeing, proof-assistant certification, or world-priority claim is made for the analytic argument.
