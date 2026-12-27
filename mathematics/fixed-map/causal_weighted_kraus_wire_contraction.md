# Inhomogeneous Kraus-wire contraction with bounded causal interactions between labels

**Companion to BGS-TRACE-1893.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Prospective companion to the ordered Kraus-wire theorem. This is a general finite-dimensional signed operator estimate, not merely a count of the constrained words. It enlarges the exact coherent equality-pattern argument to unequal time-block lengths, position-dependent instruments, arbitrary reversible relabeling and genuinely interacting bounded masks. The crucial restriction on the masks is their causal support on the labels that have already appeared and have not yet been erased.

Let \(H\) be a finite-dimensional complex Hilbert space, and let \(A_{j,w}\in\operatorname{End}(H)\) for \(j=1,\ldots,k\) and \(w\) in the finite label set associated with that position. Suppose positions are partitioned into classes, each having a common finite label set \(W_C\). Position-specific maps from the shared label to the actual position label are allowed, provided that they are bijections (absorb them in \(A_{j,w}\)). Assume
\[
  \sum_{w\in W_C}A_{j,w}^{*}A_{j,w}\le I,\qquad
  \sum_{w\in W_C}A_{j,w}A_{j,w}^{*}\le I .
\]
For singleton classes impose separately the coherent bound \(\|\sum_w A_{j,w}\|\le b_j\); this does not follow from the first two inequalities. For every position strictly between the first and last position of its own class, assume \(\sup_w\|A_{j,w}\|\le\kappa_j\).

For every gap between successive positions (including the gaps immediately after a first occurrence and immediately before a last occurrence), let \(L\) denote the classes that have started and are still live. Choose finitely many complex-valued masks \(F_\gamma\) on the product of the label sets of some subset of \(L\) at that gap, with \(\|F_\gamma\|_\infty\le f_\gamma\). Their product can couple distinct interlaced labels, and need not be positive or factor by class. Define
\[
  T_F=\sum_{(w_C)} \left(\prod_{\gamma} F_\gamma((w_C)_{C\in L_\gamma})\right)
 A_{k,w_{C(k)}}\cdots A_{1,w_{C(1)}} .
\]
Then
\[
 \boxed{\quad \|T_F\|\le
  \prod_{\{j:\,C(j)\text{ singleton}\}} b_j\,
  \prod_{\{j:\,j\text{ strict middle occurrence}\}}\kappa_j\,
  \prod_\gamma f_\gamma. \quad}
\]
In particular \(|\operatorname{Tr}T_F|\le (\dim H)\) times this product. There is no cost depending on any label alphabet size, number of simultaneously stored labels, crossing number, or number of nonfactorizable interactions.

**Proof.** At a first occurrence introduce a register \(\ell^2(W_C)\) by the map \(v\mapsto\sum_w |w\rangle\otimes A_{j,w}v\). Its squared norm is at most \(\|v\|^2\) by the first completeness inequality. At a last occurrence erase precisely that register through \(\sum_w |w\rangle\otimes v_w\mapsto\sum_w A_{j,w}v_w\); the adjoint is \(v\mapsto\sum_w|w\rangle\otimes A_{j,w}^*v\), a contraction by second completeness. Other live registers carry tensor identities. Between those two occurrences apply the controlled operator with blocks \(A_{j,w}\), of norm at most \(\kappa_j\). Singletons are summed coherently at their sole occurrence, of norm at most \(b_j\). Every causal mask is a diagonal multiplication on its live registers, with operator norm at most \(f_\gamma\); several masks at one gap multiply. Tensor order changes are unitary permutations. Expanding the registers in their label basis, each creation chooses one label, strict intermediate operations retain it, and each erasure performs the exact coherent sum. Consequently the composite is precisely \(T_F\), with no conjugation of the chronological product or implicit probabilistic measurement. Norm submultiplicativity proves the estimate.

For the actual traceless coordinate-offset instrument of TRACE483, take each position to be one native block of length \(d_j\), \(A_{j,w}=P_{c_{d_j-1}}Q\cdots P_{c_0}Q\), with full record alphabet and \(Q=\operatorname{Ad} U_N\) restricted to traceless End. Both completeness identities are exactly \(I\) by unitarity and the complete orthogonal offset partition; singleton coherent sum is \(Q^{d_j}\), and middle occurrence norm is at most \(\kappa^{d_j-1}\). For classes coupling actual blocks of different lengths the full record alphabets have different sizes (for \(N>1\)), so a full-alphabet bijection is impossible. Choose a common finite shared label set and injectively map it into each corresponding native record alphabet; the two completeness sums over those subalphabets are then inequalities, and the same middle supremum bound holds. A singleton restricted to a subalphabet still requires its separately verified coherent bound. No arbitrary linear mixture of native word operators is asserted to preserve these estimates. For example equal block lengths, arbitrary chronological equality classes, and a phase or indicator testing two simultaneously live words are covered at full strength. If the effective number of strict-middle within-block transitions \(\sum_{j\ {\rm strict\ middle}}(d_j-1)\) is at least \(c m\) for a fixed \(c>0\) on a macroscopic clock and the masks have product norm at most one, the native signed subtotal is exponentially bounded rather than taking absolute values word by word. Length-one blocks do not contribute a factor of \(\kappa\).

**Scope and sharp boundary.** Arbitrary global masks of labels that never coexist in memory are not included, and the bound is genuinely false for them. For the disjoint two-pair order \(w,w,v,v\), take \(H=\mathbb C^n\), orthonormal bases \(e_w,f_v\) with \(|\langle f_v,e_w\rangle|=n^{-1/2}\) (standard and normalized Fourier bases), and a fixed unit vector \(e_0\). Use
\[
 A_{1,w}=|e_w\rangle\langle e_0|/\sqrt n,\quad
 A_{2,w}=|e_w\rangle\langle e_w|,\quad
 A_{3,v}=|f_v\rangle\langle f_v|,\quad
 A_{4,v}=|e_0\rangle\langle f_v|/\sqrt n.
\]
At every position both completeness sums are at most \(I\) (for instance the first position gives \(|e_0\rangle\langle e_0|\) and \(I/n\)). The product is \(n^{-1}\langle f_v,e_w\rangle|e_0\rangle\langle e_0|\). Choose the joint mask \(F(w,v)=\overline{\langle f_v,e_w\rangle}/|\langle f_v,e_w\rangle|\), of modulus one. Then the norm of the signed sum is \(\sqrt n\), although there is no singleton or strict middle cost. The two labels are never simultaneously live, so this counterexample exactly identifies the restriction, rather than contradicting the theorem. The estimate gives no contraction from a class with just two occurrences and cannot alone control the all-distinct dense remainder. Without the coherent singleton hypothesis even the empty repeated-class case fails (take \(A_w=I/\sqrt{|W|}\)). Without the second completeness inequality the last-occurrence map need not be a contraction. This is a general signed operator theorem with an exact native interface; it does not assert the missing BGS limit.
