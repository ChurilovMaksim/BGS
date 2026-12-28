# Dense interlaced pair-only record deletion at every macroscopic clock

**Companion candidate to TRACE-2063; resolves the paired-record regime left by TRACE-1893 (3)–(7) for sufficiently long block records.** Keep exactly the actual native one-body signed offset histories and scalar one-axis projectors of the primary statement. Fix a positive band \(aN\le m\le bN\) and \(0<\epsilon\le1\). Split the original chronological clock, with no change of origin, as \(m=kd+r_0\), \(k=\lfloor m/d\rfloor\), \(0\le r_0<d\), \(2\le k\). Take an arbitrary deterministic block length
\[
                  C_\epsilon\log(2N)\le d\le m/2 .
\]
There is no divisibility assumption on \(m\), and the remainder is wholly unconditioned.

For the first \(k\) length-\(d\) offset words define decoded records
\[
          w_i=(d_{id+j}-b_{i,j})_{0\le j<d}\in(\mathbb Z/N)^d,
                  \quad 0\le i<k,
\]
where all \(b_{i,j}\) are arbitrary preset residue shifts. Let \(\rho(\gamma)\) be the exact equality partition of these decoded records in a full original offset history \(\gamma\in(\mathbb Z/N)^m\). Set \(J(\pi)=\sum_{B\in\pi,\ |B|\ge2}|B|\): this counts **every** block record belonging to a repeated class, including classes of size exactly two. Then for any complex test \(|f(\pi)|\le1\) on partitions (possibly depending on \(N,m\)) supported where \(J(\pi)\ge\epsilon k\),
\[
 \boxed{\quad
   \sum_\gamma f(\rho(\gamma)) C_m^{\rm sb}(\gamma)
       = f(\rho(0))+O(e^{-c_\epsilon m}).\quad}                   \tag{1}
\]
Here \(\rho(0)\) is the equality partition of the actual zero offset history after the same preset shifts, not necessarily the one-class partition. The error is uniform over all allowed deterministic shifts, block lengths, tests and macroscopic clocks for sufficiently large odd \(N\).

In particular a completely interlaced doubleton partition contributes only its explicitly known scalar membership plus an exponentially small error, whether required by equality alone or by exact inequality of every different class. The same holds for any selected union of exact patterns with positive repeated-record density, counted once. This allows \((N^d)^{k/2}\) different paired assignments. TRACE-1893 allowed arbitrary interlaced triple-and-higher record patterns but required excess \(\sum_B(|B|-2)_+\); that statistic is zero for doubletons, so its general wire bound does not imply (1). We use the actual fixed two-tape distinct-weight gap TRACE-2059, not a phase-blind Kraus norm hypothesis.

## 1. Simultaneous all-record folding with one original chronological seam

For the unmarked remainder put \(L=Q^{r_0}\) on the one-copy adjoint space \(\mathcal K\), also when \(r_0=0\). For a prescribed record \(w_i\) at block \(i\), let
\[
              B_i(w_i)=\prod_{j=0}^{d-1}(P_{-(w_{i,j}+b_{i,j})}Q).
\]
By TRACE-2057 (14) and free projector completeness, summing the unrestricted last \(r_0\) offsets gives the trace of \(B_0(w_0)\cdots B_{k-1}(w_{k-1})L\). Apply the trace–tensor identity (6) in the primary statement with \(k+1\) factors, including \(L\). The single cyclic seam permutes these physical tapes in their **original** time order, even after regrouping tensor coordinates into the classes of a chosen partition \(\pi\). A permutation of tensor coordinates is unitary; the resulting conjugate of the original seam is still one transitive cycle.

Let \(S(\pi)\) denote the fully signed sum with the equalities prescribed by \(\pi\) (distinct classes may choose the same decoded record). At each class \(B\) of size \(r\) independently sum over its entire common decoded record. On its \(r\) tapes this yields the operator
\[
  M_B=\sum_{w\in(\mathbb Z/N)^d}\bigotimes_{i\in B}B_i(w)
        =\prod_{j=0}^{d-1}(R_{B,j}Q^{\otimes r}),
        \qquad
  R_{B,j}=\sum_{x\bmod N}\bigotimes_{i\in B}P_{-(x+b_{i,j})}.
                                                                    \tag{2}
\]
For a singleton this is exactly \(Q^d\). The equality in (2) is a direct finite expansion with all within-class copies at a given block date sharing the same exact label; the labels at different dates remain free. Tensor products over classes followed by the regrouped seam and the remainder give **exactly** \(S(\pi)\), without cross-class approximation.

Every \(M_B\) and \(L\), prior to the seam, preserves each tape's scalar/traceless flag. The single transitive seam thus excludes from the ordinary trace every sector except the all-scalar and the all-traceless. This is the sector argument of TRACE-2063 §1 extended to any conjugate of the cyclic tape permutation. In particular there is no exponentially growing sum over flag sectors. The scalar term is \(1_{\{\pi\preceq\rho(0)\}}\), where \(\preceq\) is refinement. On the all-traceless sector, for each class pair up disjoint tapes as in TRACE-2063 §2. For every internal block edge the subprojection onto exact common shifted labels is bounded by the tensor product of its fixed two-tape affine character blocks of weights \(+1,-1\). The actual TRACE-2059 constant \(\vartheta_2<1\) is independent of every class size and affine choice. Hence
\[
      \|M_B|_{\mathcal K_*^{\otimes |B|}}\|
             \le\vartheta_2^{(d-1)\lfloor |B|/2\rfloor}.           \tag{3}
\]
There is no gap claim for an arbitrary growing-degree tensor projection. The only seam is terminal; no extra last-to-first contraction is counted in (3).

Taking the tensor product across all classes, and the unitary free remainder, then multiplying by the unitary seam and taking the trace on the all-traceless sector gives
\[
 \big|S(\pi)-1_{\{\pi\preceq\rho(0)\}}\big|
      \le N^{2(k+1)}\vartheta_2^{(d-1)\sum_{B\in\pi}\lfloor |B|/2\rfloor}
      \le N^{2(k+1)}\vartheta_2^{(d-1)J(\pi)/3}.                 \tag{4}
\]
The rank bound is simply the dimension of all \(k+1\) adjoint tapes; since \(d\) is at least logarithmic, this is a manageable cost. For the last inequality use \(\lfloor r/2\rfloor\ge r/3\) for all integers \(r\ge2\), and both sides contribute zero at singletons. This is why the argument gains at each pair rather than only at a third occurrence: the coupled two-tape gap is used before the chronological seam, not the one-tape Kraus-register norm alone.

## 2. Arbitrary exact pattern tests, with overlaps paid once

Write \(T(\pi)\) for the actual signed sum with exact decoded equality partition \(\pi\). Then \(S(\pi)=\sum_{\rho\succeq\pi}T(\rho)\) exactly. Work with the centered quantities by subtracting the scalar pattern membership from each. A merger of classes cannot decrease \(J\), since already repeated block records remain repeated. The finite partition-lattice Möbius inversion of TRACE-1893 §2 therefore gives, for every \(\pi\) with \(J(\pi)\ge\epsilon k\),
\[
 |T(\pi)-1_{\{\pi=\rho(0)\}}|
       \le k! N^{2(k+1)}\vartheta_2^{(d-1)\epsilon k/3}.
\]
Indeed the total absolute Möbius coefficients over coarsenings of a partition with \(s\) classes equals \(s!\le k!\), by the familiar permutation-cycle count. There are at most \(k^k\) partitions. Summing against the completely arbitrary bounded function \(f\) in (1) now bounds the full centered error by
\[
     k^{2k}N^{2(k+1)}\vartheta_2^{(d-1)\epsilon k/3}.             \tag{5}
\]
This is the justified signed union, not the triangle sum of individual offset histories.

Let \(\lambda_2=-\log\vartheta_2>0\). For \(k\ge2\), \(2(k+1)\log N\le3k\log N\). Also \(k\le m\le bN\), so \(2k\log k=O_b(k\log(2N))\). Choose \(C_\epsilon\) large enough, depending only on the fixed constants, that those two costs together are at most \(\lambda_2(d-1)\epsilon k/6\). Since \(dk>m-d\ge m/2\) and \(d-1\ge d/2\) for large \(N\), (5) is bounded by \(\exp[-\lambda_2\epsilon m/24]\). This proves (1).

## 3. Prescribed near-class constraints without a transitive approximate relation

A second direct variant of (4) allows an arbitrary deterministic partition \(\pi\) with \(J(\pi)\ge\epsilon k\). For each nonsingleton class \(B\) require, at all but \(\lfloor\delta d\rfloor\) of its folded dates, that its original label tuple belong to any prescribed shifted common-label set of the form (1) in the primary statement, possibly trimmed to an arbitrary subset of common labels. Defects and label choices within different classes are independently unrestricted; all singleton classes and the final remainder stay free. Do not define an approximate equality partition of all observed records, and do not infer a union over overlapping such choices.

For each class, sum its defect schedules as in TRACE-2063 §2, now **before** the tensor trace: the product norm on the all-traceless class space has bound
\[
      \exp[dH(\delta)]\,
       \vartheta_2^{\lfloor |B|/2\rfloor(d-1-2\delta d)}
                        \quad (|B|\ge2).
\]
This follows directly by summing the algebraic products of exact good and complement projectors, with the same adjacent-edge loss. The trace is taken only after forming the independent tensor product of all class sums. Choose the fixed \(\delta\) from the primary proof, or smaller; for large \(d\), this bound is at most \(\exp[-c_0 d\lfloor |B|/2\rfloor]\) with fixed \(c_0>0\): use \(H(\delta)<\lambda_2(1-2\delta)/4\) and \(d-1-2\delta d\ge3(1-2\delta)d/4\). Then the full signed trace, after subtracting one precisely if the zero history obeys all class conditions, has absolute error at most
\[
             N^{2(k+1)}\exp[-(c_0/3)dJ(\pi)] .
\]
Increasing \(C_\epsilon\) gives \(O(e^{-c_\epsilon' m})\). This covers arbitrary interlaced classes, growing class sizes and a positive fixed defect fraction, without counting arbitrary unconstrained labels or employing a growing-degree gap.

**Boundary.** TRACE-1893 already proved its general one-tape Kraus-register excess theorem for arbitrary relabelings, including reversals. The present coupled-fold argument substantially extends its paired-record coverage for long blocks and coordinatewise preset shifts; it does not claim that broader relabeling scope, an arbitrary ordering within a block, or the same exponential rate for bounded block lengths. The result is a genuine complete coherent signed deletion at every macroscopic clock even when all classes are doubletons, and includes all once-counted equality-pattern unions described in (1). It does not show that the remaining signed primitive histories satisfy any such repetition pattern, evaluate their full sum, or solve the fixed-map BGS conjecture. The TRACE-2061 microscopic comparators are not used in this proof.
