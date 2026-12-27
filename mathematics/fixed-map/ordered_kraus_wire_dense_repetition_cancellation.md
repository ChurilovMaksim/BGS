# Ordered Kraus-wire contraction and signed cancellation of repeated offset histories

**Registry:** BGS-TRACE-1893. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Prospective TRACE1893 (or coordinating registry number assigned by parent). A general operator theorem with a genuine signed application to the unchanged native closed coordinate histories. The new ingredient is that arbitrarily interlaced repeated records can be summed **coherently** using a register at their first, middle and last occurrences, without paying their exponentially large number of possible labels. The operator bound depends only on repetitions **in excess of two per class**. No proof of the complete pair-only or distinct-record sectors, the canonical plateau or BGS is claimed.

## 1. General ordered wire theorem

Let \(\mathcal K\) be a finite-dimensional Hilbert space, of dimension \(D\). At each chronological step \(t=1,\ldots,k\) take a finite operator family \((A_{t,w})_{w\in\mathcal W}\) on this same space, satisfying the two exact completeness identities and an unconditioned sum bound
\[
   \sum_w A_{t,w}^*A_{t,w}=I,\qquad
   \sum_w A_{t,w}A_{t,w}^*=I,\qquad
   \left\|\sum_w A_{t,w}\right\|\le1.                                  \tag{1}
\]
Assume \(\|A_{t,w}\|\le\eta_t\le1\). These hypotheses apply to exact histories of a projective instrument made of unitary evolution between orthogonal complete partitions, not to an arbitrary collection of signed path weights. The alphabet and time families may depend on the dimension. Different classes can also have different alphabets, provided occurrences within a single class have the same alphabet.

Fix any partition \(\pi\) of the chronological steps (classes need not be consecutive, nested or noncrossing). At each \(t\) a prescribed bijection \(g_t:\mathcal W\to\mathcal W\) may relabel the variable for its class, e.g. reversal or translation of a block record. Write
\[
 S_\pi=\sum_{(w_C)_{C\in\pi}}\ A_{k,g_k(w_{C(k)})}\cdots
                                  A_{1,g_1(w_{C(1)})}.                 \tag{2}
\]
The class assignments are arbitrary, including the possibility of equality of two different class variables; inequality restrictions will be handled separately. Let \(M(\pi)\) be the set of all chronological **middle occurrences**, i.e. those \(t\) that are neither the first nor last occurrence of their class (none for singleton or doubleton classes). Then
\[
    \boxed{\quad \|S_\pi\|\le\prod_{t\in M(\pi)}\eta_t,\qquad
       |\operatorname{Tr}(B S_\pi)|\le \|B\|_1\prod_{t\in M(\pi)}\eta_t
                   \quad}                                               \tag{3}
\]
for any fixed terminal matrix \(B\). For \(\eta_t=\eta\), the exponent is exactly
\[
       E(\pi)=|M(\pi)|=\sum_{C\in\pi}(|C|-2)_+.
\]
There is no factor per class in (3), and no factor \(|\mathcal W|\), not even if records are interlaced. If \(B=I\) (or a unitary seam), its trace consequence pays at most \(D\) once.

**Coherent register proof.** Start with a vector in \(\mathcal K\), and no auxiliary register. For each nontrivial class \(C\) introduce a separate finite memory space with orthonormal basis \(|w\rangle_C\). All intermediate spaces are tensor products of \(\mathcal K\) and exactly the currently active memory spaces, in any fixed consistent order. At its first occurrence use the map
\[
        x\longmapsto\sum_w A_{t,g_t(w)}x\otimes|w\rangle_C .
\]
This is an isometry by the first completeness identity. It acts as the identity on the other registers. At every middle occurrence use the block-diagonal controlled operator \(A_{t,g_t(w)}\) on the component indexed by that label; its norm is at most \(\eta_t\). At its last occurrence **erase the register coherently**, by the linear map
\[
        \sum_w x_w\otimes|w\rangle_C
                    \longmapsto\sum_w A_{t,g_t(w)} x_w .
\]
The map has norm one by the second completeness identity: its adjoint is \(y\mapsto\sum_wA_{t,g_t(w)}^*y\otimes|w\rangle_C\), an isometry. This is not a measurement, partial trace, or an erasure followed by independent phase averaging. Singleton classes simply apply \(\sum_w A_{t,w}\), of norm at most one. Tensor identities and permutations of other active registers are isometric, regardless of crossings. Expansion of this exact chronological circuit, from no registers at the beginning to none at the end, gives exactly (2); the label chosen at creation remains unchanged until its annihilation, summing once over the desired assignments. Multiplying the gate norms proves (3). The proof also allows scalar weights of modulus at most one at individual occurrences of a **nontrivial** class depending on that class label, since creation and erase then have norm at most one by the same positive operator bounds, and controlled middle weights only decrease the norm. A weighted singleton requires its coherent weighted sum to satisfy the last bound of (1) separately; arbitrary unit-bounded singleton weights need not retain that bound. This does not allow an arbitrary joint phase-dependent weight of all labels at once.

This proof generalizes the familiar row-column contraction of a sum \(\sum_w A_w X A_w\) for completely positive Kraus families. It is an operator-valued coherent identity on an arbitrary interlaced repetition diagram; no commuting or symmetric assumptions on the matrices are imposed.

## 2. Arbitrary tests of the exact equality pattern

For a sequence of labels in the original comparison alphabets (with the specified \(g_t\) relabelings undone), let \(\rho\) be its exact equality partition: two steps are in the same class iff their labels agree. For unit-bounded complex \(f\) defined on all partitions, put
\[
    T_f=\sum_{w_1,\ldots,w_k}
              f(\rho(w_1,\ldots,w_k)) A_{k,g_k(w_k)}\cdots A_{1,g_1(w_1)} .
\]
Here assume alphabet common across all time slots for equality comparisons; operators otherwise remain arbitrary as above. If \(f\) vanishes outside \(E(\rho)\ge E_0\) and \(\eta_t\le\eta\le1\), then
\[
             \|T_f\|\le k^{2k}\eta^{E_0},\qquad
             |\operatorname{Tr}(B T_f)|\le\|B\|_1 k^{2k}\eta^{E_0}.
                                                                         \tag{4}
\]
As usual if the support is empty the sum is zero. Indeed write exact-partition sum \(T_\pi\), so \(S_\pi=\sum_{\rho\succeq\pi}T_\rho\). The Möbius inversion on partition lattice gives \(T_\pi=\sum_{\rho\succeq\pi}\mu(\pi,\rho)S_\rho\). The defect \(E\) cannot decrease under merging classes, since \(x\mapsto(x-2)_+\) is superadditive on nonnegative integers. If \(\pi\) has \(\ell\) classes,
\[
   \sum_{\rho\succeq\pi}|\mu(\pi,\rho)|=\ell!.
\]
For closure, the Möbius function equals the product of \((-1)^{b-1}(b-1)!\) over blocks of \(\rho\) with \(b\) constituent \(\pi\)-classes (the partition recurrence follows by summing signs of permutations of each block, zero for size greater than one). Summing absolute values over all coarsenings counts permutations of the \(\ell\) original class labels, classified by their disjoint cycles. There are at most \(k^k\) partitions (e.g. encode each label's class minimum). Combining (3) and \(\ell!\le k^k\) gives (4), with no false inference about signed sums on arbitrary subsets.

If the class equality condition is prescribed without requiring distinct labels between classes, (3) itself pays no \(k^{2k}\). If some classes are singleton, their records are genuinely *unobserved*: summing them to the full operator is exact, not an absolute relaxation. A test of exact partitions includes arbitrary choices of which patterns with large excess are retained. The bound is not an absolute sum over individual full words or over arbitrary unknown phase labels; it is signed at that finer level.

## 3. Application to the actual native coordinate-history form factor

Adopt actual \(U_N\) at fixed literal \(\tau=10^{-80}\), \(N=41^n\). On End with ordinary Hilbert--Schmidt inner product (orthonormal matrix units) put \(Q=\operatorname{Ad} U_N\) and \(u=I/\sqrt N\). Let \(\mathcal K=u^\perp,\ D=N^2-1\); the full \(Q\) and the position-offset coordinate orthogonal projections \(P_c\), \(c\in\mathbb Z/N\), reduce the common splitting. \(P_c\) retains the ordinary matrix basis vectors \(|j\rangle\langle j+c|\); \(u\) lies exactly in \(P_0\). Denote restrictions to \(\mathcal K\) by the same symbols in this section. The independent physical input is BGS-TRACE-483, `physical_native_single_step_offset_entropy.md` §1: for every sufficiently large odd native \(N\) there is **one fixed** \(\kappa<1\) such that
\[
                      \sup_{c,c'}\|P_{c'} Q P_c\|\le\kappa
                    \quad\text{on }\mathcal K.                         \tag{5}
\]
The theorem uses the actual noncollinear native analytic Fourier witnesses and the ordinary uniform-offset transfer; no rate in \(\tau\to0\) is asserted.

Split any clock \(m=kd+r_0\) with \(0\le r_0<d,\ k\ge1,\ d\ge1\) into \(k\) successive d-step blocks from a fixed original cyclic time origin, and one unmarked remainder. At one block its offset record \(w=(c_0,\ldots,c_{d-1})\in(\mathbb Z/N)^d\) has exact coherent matrix
\[
       A_w=P_{c_{d-1}}Q P_{c_{d-2}}Q\cdots P_{c_0}Q .
\]
This is the actual matrix-product coefficient of the offset-record restriction in the original coordinate path expansion of \(|\operatorname{Tr}U_N^m|^2=\operatorname{Tr}Q^m\): inserting the identity \(\sum P_c=I\) at every chronological vertex supplies exactly the true signed products \(\prod U_{x_{t+1},x_t}\overline{U_{y_{t+1},y_t}}\) on \(y_t-x_t=c_t\), in the corresponding indexing convention. No intermediate measurement is performed on that signed full trace. The two completeness identities in (1) follow by summing projections in reverse/forward order, canceling the adjacent unitary factors; \(\sum_w A_w=Q^d\), and \(\|A_w\|\le\kappa^{d-1}\) by (5) with the unconstrained rightmost \(Q\). Relabeling of block words via predetermined permutations (including reversing the order of its labels, sign reversal, or translating each offset) does not change any norm or completeness identity. Let \(\pi_{\rm act}\) be the exact equality pattern of the records after such predetermined relabelings, and \(f\) any unit-bounded function of that pattern.

The exact all-root cut of the full **raw coordinate path history trace** against this \(f\) is the traceless sum from §2 plus its scalar line. On the scalar line there is only one possible *original* record, identically zero at every vertex; its exact trace contribution is \(f(\pi_{\rm sc})\), where \(\pi_{\rm sc}\) is the equality pattern of its relabeled words. For identity relabelings this is the one-block partition. The remainder \(Q^{r_0}\) on the traceless space is unitary; use it for the terminal \(B\). Hence for \(f\) supported on \(E(\pi_{\rm act})\ge E_0\),
\[
 \left|Z_{m,N}(f)- f(\pi_{\rm sc})\right|
          \le (N^2-1)\, k^{2k}\kappa^{(d-1) E_0}.                      \tag{6}
\]
Here \(Z_{m,N}(f)\) is the original weighted **signed** coordinate path sum with the indicated marker, not a phase-averaged or repeated-probability statistic. If the test merely imposes specified equality relations and leaves all other labels unconstrained, the sharper bound \((N^2-1)\kappa^{(d-1)E(\pi)}\) holds by (3), without the \(k^{2k}\) factor. In particular with any fixed \(d\ge2\) there are predetermined triple-wire constraints on a positive fraction of the full clock giving exponentially small error, although the number of admissible record assignments may be \((N^d)^{k/3}\). Because arbitrary equality partitions can interlace their classes across the entire clock, this is a genuinely dense chronological cancellation, not a carry-sparsity estimate.

For exact-pattern marks take \(E_0=\epsilon k\), any fixed \(\epsilon>0\). On a fixed macroscopic band \(a_0N\le m\le5N\), choose the block size \(d\ge C_\epsilon\log(2N)\) and \(d\le m/2\), with \(k=\lfloor m/d\rfloor\) and the remainder left free. Since \(\log k\le\log(5N)\) and \((d-1)k\ge c m\) (at most one partial block, \(d\le m/2\)), the exponent of (6) is at most
\[
  2\log N +2k\log k - |\log\kappa|(d-1)\epsilon k
                         \le -c_\epsilon m
\]
for large \(N\) by enlarging the fixed \(C_\epsilon\). This allows **every clock** in the band, including prime clocks; divisibility is unnecessary. The exact equality pattern of the complete block records can be tested by any bounded function on this high-excess range, requiring no small-entropy bound on their possible offset strings. The entire signed sum over raw histories with this pattern and not identically zero offset is exponentially small: indeed the all-zero raw offset word has contribution \(1+O(D\kappa^m)\) by scalar splitting and (5) (its marked contribution is that times \(f(\pi_{\rm sc})\)). Subtract its actual contribution, not a putative operator average. The normalization \(N^{-2}\sum w(m/N)\) then also gives exponential deletion for this class across any fixed macroscopic band. A chosen block size/relabeling may vary deterministically with the clock; simultaneous union over different scales or relabelings is not authorized by (6) without new overlap accounting. Nor is the theorem an estimate of all displacement-root signatures \(a\in G_m\): the exact selection here is on **raw discrete coordinate offset records**, after coherent summing of their common position labels.

## 4. Stronger absolute-after-inner-sum result for any genuinely periodic offset record, folded scalar identity

If \(m=kd\), \(k\ge3\), consider all raw offsets whose chronological word is \(k\) exact repetitions of a length-d word \(w\). Use the closed block
\[
 K_w=P_{c_0}Q P_{c_{d-1}}\cdots Q P_{c_1}Q P_{c_0}
\]
on \(\mathcal K\), with \(d\) unitary factors (for \(d=1\), \(K_w=P_{c_0}QP_{c_0}\)). Cyclic invariance and idempotent projectors make that full offset's centered trace exactly \(\operatorname{Tr}K_w^k\). Then \(\|K_w\|\le\kappa^d\) and the positive completeness budget over *all* open histories with initial and final offset labels contains the closed subset:
\[
                \sum_w\|K_w\|_{\rm HS}^2\le D.
\]
By trace ideal Hölder, for \(k\ge2\), \(|\operatorname{Tr}K_w^k|\le \|K_w\|^{k-2}\|K_w\|_{\rm HS}^2\). Thus
\[
     \boxed{\ \sum_w|\operatorname{Tr}K_w^k|
                      \le D \kappa^{d(k-2)}
                      \le D\kappa^{m/3},\quad k\ge3.\ }                 \tag{7}
\]
This is absolute **after the full inner coherent trace for each word**, stronger than the general marked signed bound. The only scalar-exception word is zero; subtract its exact scalar component 1, or its entire signed allzero word to restrict to nonzero word pairs. The family has \(N^d\) possible records even when \(d\sim m/3\), far beyond exponential-in-m fixed-entropy lists. The case \(d=1\) is already a consequence of the earlier individual offset gap, but (7) covers arbitrarily long base words through the semigroup and positive completeness. For an arbitrary union of periodic words whose minimal period is at most \(m/3\) and divides \(m\), positivity of the **after-root absolute** summation allows an upper union bound over all such divisors (at most \(m\)), so this entire genuine periodic-offset family is also deleted. For \(k=2\) the exponent vanishes; that case cannot be swept into this claim.

## 5. Pair-only patterns: sharp abstract boundary and exact native operator target

The dependence on excess \(E\) cannot be removed using just (1) and arbitrarily strong single-step norm gaps. Take a normalized real symmetric Sylvester Hadamard matrix \(Q\) on dimension \(D=2^p\), rank-one coordinate projections \(P_c\), and let \(A_w\) be the same open length-d history matrices. Every block \(P_{c'} Q P_c\) has norm \(D^{-1/2}\), so even a vanishing one-step \(\kappa\) is available. Rank-one history matrices satisfy \(\operatorname{Tr}A_w^2=(\operatorname{Tr}A_w)^2\); the cyclic product in \(\operatorname{Tr}A_w\) is real with modulus \(D^{-d/2}\), hence
\[
                   \sum_{w\in[D]^d}\operatorname{Tr}A_w^2
                         =D^d D^{-d}=1
\]
for every \(d\). Two exact repeated blocks therefore have a nondecaying **signed** value even with the gap hypothesis as strong as possible. There is also a crossed-pair example: for the chronological pattern \(w,v,w,v\), \(A_vA_w\) is rank one, the same computation of its cyclic \(2d\)-word gives \(\sum_{w,v}\operatorname{Tr}(A_vA_w)^2=1\). More generally concatenate arbitrary independently assigned words into one long word, then repeat that concatenated word exactly twice; all class sizes are two, and the same norm computation gives 1. All examples preserve the original orientation (no use of backward powers or an adjoint replacement). We make no assertion about exact distinctness of the different free label variables in these comparator identities; if required, its diagonal overlaps in the two-class example are exponentially small (\(D^{-d}\) total). Direct sums can scale this obstruction while preserving the same block-gap argument within the summands. These are abstract unitary comparators, not native cat maps.

For the literal pair-only repeated-word event on \(\mathcal K\) there is an exact folded reduction which isolates what would have to be proved additionally. Let
\[
  \Pi_{\rm eq}=\sum_c P_c\otimes P_c,\qquad V=Q\otimes Q,
\]
and let \(R\) interchange the two folded tapes (\(R(x\otimes y)=y\otimes x\)). Then
\[
             \sum_{w}\operatorname{Tr}A_w^2
                 =\operatorname{Tr}\!\left[R(\Pi_{\rm eq}V)^d\right].
                                                                         \tag{8}
\]
This follows by expanding the d projectors and applying the exact swap-trace identity \(\operatorname{Tr}[R(B\otimes B)]=\operatorname{Tr}(B^2)\); \(R\) commutes with the simultaneous evolution and with \(\Pi_{\rm eq}\). The whole compression is on the two **one-copy traceless** factors, not on all End of the physical two-particle space. Its equal-offset constraint is
\(y_1-x_1=y_2-x_2\bmod N\) in the original q coordinate ordering, not the much stronger equality of the two multisets of q coordinates. Hence the already proved multiset-fold gap cannot just be substituted in (8).

There is one exact native invariant-geometry simplification, although not a gap estimate. The ordinary antiunitary \(J:X\mapsto X^*\) on End commutes with \(Q\) and sends \(P_c\) to \(P_{-c}\). In any real Hermitian orthonormal basis \(F_\alpha\) of \(\mathcal K\), the normalized vector \(\Omega=D^{-1/2}\sum_\alpha F_\alpha\otimes F_\alpha\) is fixed by \(V\), since \(Q\) is real orthogonal in that basis. In the complex matrix-unit expansion its numerator is \(\sum_{i,j}E_{ij}\otimes E_{ji}-u\otimes u\). Its two offsets are opposite, and for odd \(N\) they agree iff both are zero. The surviving numerator is exactly the diagonal traceless maximally entangled vector, of squared norm \(N-1\). Thus
\[
                     \|\Pi_{\rm eq}\Omega\|^2=\frac{N-1}{N^2-1}
                                                =\frac1{N+1}.         \tag{9}
\]
The universal two-traceless invariant is mostly missed by this particular equal-offset projector. But (9) does not exclude other native exact or nearly invariant tensor states supported in the same equality constraint. A quantitative spectral/finite-block estimate for (8) on its actual full range, including its nonnormal and near-resonant directions, or a more specific signed trace argument is still missing. One cannot infer it merely from the one-copy gap (5) or from (9). The crossed diagrams in the general ordered-wire bound have the same unresolved pair-only boundary.

Consequently §§1–4 give a robust semigroup principle: all higher repeated-record multiplicities at suitable mesoscopic scales collectively cancel, leaving genuinely pair-only or highly diverse records as a fundamentally different problem. This addresses an extensive dense set of **raw path constraints** but not the complete unmarked dense complement. It does not claim that generic native histories necessarily have high excess.

## 6. Verification and source boundary

The exact physical input (5), raw cyclic trace interpretation and scalar splitting are BGS-TRACE-483, `physical_native_single_step_offset_entropy.md`, SHA256 2474b548efcdb0cc0b18ab5c0b6d23063d47aee4fad07c0a6ba27853560b11aa. That source obtained individual word/low-entropy union bounds and a separate operational measurement entropy theorem. The new signed sums pay neither the full word entropy nor an arbitrary per-path mask; the exact equality-partition test, ancilla-wire composition, Möbius extension, and the full-period repeated-block Schatten-ideal sum are the present work. Existing multiset-fold or Weyl-fold compensation theorems use other exact constraints and are not claimed here. The abstract row-column identities are standard Hilbert-space facts; no external priority is claimed. Exact rational finite checks and Lean algebraic kernels are separate; this is not a full analytical Lean formalization of TRACE483 or the general operator theorem.
