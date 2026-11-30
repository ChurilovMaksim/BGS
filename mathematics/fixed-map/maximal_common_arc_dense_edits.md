# Exact signed deletion with a long common block and arbitrarily edited complement

Project proof, 30 November 2026; independently reviewed in the exact stated scope. This uses the physical coordinate expansion of the original odd-dimensional \(U_N\) at fixed \(\tau=10^{-80}\), with flatness and Markov mixing inherited from [BGS-FM-021](position_chain_mixing.md). It is not a statement about a chosen alignment, the stationary classical-orbit expansion, or the full Heisenberg defect.

Let \(U\) be unitary, \(P_{uv}=|U_{uv}|^2\), \(J_{uv}=1/N\), \(\max P=q\le C/N\), \(\|P-J\|\le\rho<1\), and \(N\ge C\ge1\). Use rooted cyclic coordinate words \(x,y\) of length \(m\), with \(a(x)=\prod_iU_{x_i,x_{i+1}}\). Let \(1\le h_0<m/2\) be an integer. Define \(\mathcal L_{m,h_0}\) to contain all ordered rooted pairs \((x,y)\) which are **not** rotations of one another and share at least one contiguous directed substring of length at least \(m-h_0\), at *any* relative positions. Count the pair once, with neither its alignment nor the endpoints marked. Both arbitrary unmatched substrings can have up to \(h_0\) vertices; there is no restriction on the counts or positions of coincidences inside them.

With \(H=m^2h_0\) one has
\[
 \left|\sum_{(x,y)\in\mathcal L_{m,h_0}}a(x)\overline{a(y)}\right|
 \le 4 H N^2\rho^{m-h_0-1}
    + (H^2+Hm) C^{1+h_0}N^{h_0}(C/N)^{m/2}.       \tag{1}
\]
Consequently for each fixed \(0<a\le b<\infty\) and \(\delta>0\), the signed mass is exponentially small in \(N\), uniformly at every \(aN\le m\le bN\) and every admissible \(h_0\le(1/2-\delta)m\). Reverse cyclic rotations may also be excluded at extra cost \(Hm C^{1+h_0}N^{h_0}(C/N)^{(m-2)/2}\), which remains negligible. This reaches a linear unmatched segment, unlike a bound based on taking absolute values of all its individual entries. It does not assume pointwise flat relative phases or independence.

## Proof

For a relative shift between the two position circles, find maximal cyclic runs of identical aligned letters. A nonrotation pair matching on at least \(m-h_0\) consecutive sites has a maximal such run of that size, still strictly shorter than \(m\). At its two ends the label pairs at the immediately adjacent, unmatched positions must differ. Conversely any identical block with both adjacent mismatches is maximal for that shift. A *marked presentation* consists only of the start of this run in \(x\), its start in \(y\), and its length \(n=m-h\), \(1\le h\le h_0\). Thus there are at most \(H\) fixed geometries. Include rotation pairs at first if they happen to admit a mark at a wrong alignment, and remove them later.

**Fully sum the unmatched strings before bounding their mass.** Write \(a,b\) for the first and last label of the common run. Its signed contribution from the internal links is a chain of \(P\)-transitions; after summing interiors it is \((P^{n-1})_{ab}\). Write \(u,l\) for the first and last labels of the unmatched string in \(x\), and \(v,k\) for those in \(y\). After summing their internal labels freely, including all repetitions anywhere in either string or with the common block, their signed factor is
\[
 F_h(b,a)=
 \sum_{\substack{u\ne v\\ l\ne k}}
 U_{bu}\overline{U_{bv}}\,
 (U^{h-1})_{ul}\overline{(U^{h-1})_{vk}}\,
 U_{la}\overline{U_{ka}}.
\]
For \(h=1\) there is exactly one site in each string and \((U^0)_{ul}=\mathbf 1_{u=l}\) enforces this; no case with \(h=0\) occurs. For any \(j\ge0\) put \(T_j=|U^j|^{\circ2}\) (entrywise absolute square). Inclusion–exclusion on the two literal inequalities gives the exact matrix identity
\[
             F_h=T_{h+1}-P T_h-T_h P+P T_{h-1}P.        \tag{2}
\]
Every \(T_j\) is doubly stochastic, so each of these four entries is at most one, and their signed combination has modulus at most four. For fixed \(a\), replacing the common chain by \(J\) gives
\[
 \sum_b J_{ab}F_h(b,a)=0.
\]
This follows directly by summing \(U_{bu}\overline{U_{bv}}\) over \(b\) with \(u\ne v\), while \(l\ne k\) is independent of \(b\). Equivalently, all four terms of (2) have column sum one. Consequently the full marked contraction is bounded by
\(4N^2\rho^{n-1}\) since every entry of \(P^{n-1}-J\) has modulus at most \(\rho^{n-1}\). Summing over \(H\) choices gives the first term in (1). In particular, there is no factor \(N^h\) here from expanding the two arbitrary strings and taking termwise absolute values.

**Unmark by an absolute bound only on ambiguous presentations.** Fix one marked geometry \(f\). Merge its \(n=m-h\) matched pairs into one variable each, retaining the other \(2h\) sites as separate variables. If an additional graph of equality constraints on these variables has rank \(d\), its absolute mass is at most \(C^{1+h}N^h q^d\). Indeed, among the first common vertex and the \(2h\) unmatched sites let \(d_0\) be the equality rank restricted to these initial variables. There are at most \(N^{1+2h-d_0}\) labelings. Reveal the common forward \(P\)-chain; exactly \(d-d_0\) later visits hit a prescribed class, costing at most \(q\) each, and all unconstrained row sums are one. The other \(2(h+1)\) single \(U\)-factors cost at most \(q^{h+1}\). Use \(Nq\ge1\) to obtain the stated bound. Discarding the adjacent mismatch indicators in this **absolute** estimate can only increase it.

For two distinct maximal run geometries \(f,g\) on the same rooted pair, their relative shifts must differ: two maximal runs of one shift are disjoint and cannot both have length greater than \(m/2\). Every one of \(g\)'s at least \(m-h_0\) matched pairs therefore imposes a nontrivial extra equality on the variables merged by \(f\); this remains true if either site was unmatched by \(f\). The graph of those constraints has degree at most two, including edge multiplicities, because each \(f\) variable contains at most one \(x\) copy and one \(y\) copy and each of these participates at most once in \(g\). Orient each edge from its source copy \(x_i\) to its target copy \(y_{g(i)}\), viewed in the merged variables. There are no loops and each variable has at most one edge of each orientation type (outgoing/incoming), so every component with edges is a path or a directed cycle, including a directed two-cycle if its edges are parallel. The rank equals the number of edges minus the number of cycles. Every cycle lies entirely among positions in the source domain of \(g\), since only those have an outgoing edge. It must also lie among positions matched by \(f\), since an unmatched copy cannot carry both directions. If the relative shift is \(d'\not\equiv0\pmod m\), such a cycle is a full orbit of translation by \(d'\), i.e. a residue class modulo \(t=\gcd(d',m)\le m/2\). The unmatched complement of the \(g\)-run is a consecutive circular interval of \(h_g\) positions and meets exactly \(\min(h_g,t)\) of those residue classes. Thus there are at most \(\max(0,t-h_g)\) cycles, and the equality rank is at least
\[
           m-h_g-\max(0,t-h_g)=m-\max(h_g,t)\ge m/2 .
\] Summing the absolute bound over at most \(H^2\) choices bounds the weight of ambiguous marked pairs, without dividing by or guessing an alignment multiplicity. The difference between marked and once-counted sums costs at most this ambiguous marked mass: if \(D\ge2\) choices describe one pair, the discrepancy multiplier is \(D-1\le D\).

If \(y\) is a rotation of \(x\), a full translating witness \(g\) aligns everything, and it necessarily uses a different shift from \(f\) because the latter records two unequal adjacent letters. Its \(m\) edges are all nontrivial, so \(d\ge m/2\); at most \(Hm\) choices cover all such marks. If reverse rotations are also removed, the analogous full matching \(g\) has at most two positions in agreement with \(f\), from the congruence \(2i=\text{constant}\pmod m\) on the source run. Its equality rank is at least \((m-2)/2\), again over at most \(Hm\) choices. This proves all bounds, including periodic words and ties in root position.

Finally \(N^{h_0}(C/N)^{m/2}=C^{m/2}N^{-(m/2-h_0)}\); the assumed fixed margin \(\delta\) absorbs all \(C^{O(m)}\) factors and polynomial marks. The first term in (1) is already exponentially small by the positive Heisenberg band and \(\rho<1\).

This is a rotation-union result; it neither bounds an arbitrary signed subset of \(\mathcal L_{m,h_0}\) nor identifies the sign of what survives after its deletion. In particular the total plateau correction cannot be inferred from (1).

## Reproducibility and formalization boundary

See the [proof-scope audit](../../record/audits/20261130-coordinate-alignment/scope.md) and the [portable exact replay](../../computations/verification/bgs_coordinate_alignment_replay.py). The finite checks do not prove the asymptotic claims. No external refereeing, proof-assistant certification, or world-priority claim is made for the analytic argument.
