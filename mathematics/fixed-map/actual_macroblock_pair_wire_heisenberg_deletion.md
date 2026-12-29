# Heisenberg cancellation of every fixed repeated macroblock equality pattern

**Registry:** BGS-TRACE-1911. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Consequence of the actual equal-offset pair-only Heisenberg norm-gap theorem. This transfers that norm gap from the two consecutive identical histories to arbitrary interlaced pair classes in a chronological word, and combines it with the earlier ordered Kraus-wire strict-middle estimate. In particular every nontrivial repeated-block equality pattern with a fixed number of macroscopic blocks has vanishing actual signed contribution. The unrestricted all-distinct remainder is not controlled.

Use \(Q=\operatorname{Ad} U_N\) on the one-copy traceless Hilbert space \(\mathcal K\) of dimension \(D=N^2-1\). The orthogonal coordinate-offset projections \(P_c\) form a complete resolution of the identity on \(\mathcal K\). For any block length \(d\ge1\) and full offset record \(w=(c_0,\dots,c_{d-1})\), put
\[
 A_w=P_{c_{d-1}}Q\cdots P_{c_0}Q .
\]
These are the actual native chronological path operators. Retain the uniform one-copy block gap \(\kappa<1\) and ordered wire theorem of TRACE1893: for an equality partition \(\pi\) of \(k\) block positions,
\[
 \left|\sum_{w_C}\operatorname{Tr}
       A_{w_{C(k)}}\cdots A_{w_{C(1)}}\right|
 \le D\,\kappa^{(d-1)E(\pi)},\qquad
 E(\pi)=\sum_{C\in\pi}(|C|-2)_+ .
 \tag{1}
\]
The sum is over arbitrary independent choices of record per class; labels of different classes are allowed to coincide here. The exact equality pattern with inequalities between different classes is obtained by finite partition-lattice Möbius inversion.

Let \(A_{\mathrm{eq}}=\Pi_{\rm eq}(Q\otimes Q)\Pi_{\rm eq}\) on the equal-offset range in \(\mathcal K\otimes\mathcal K\). The newly independently reviewed actual classical all-power/semiclassical argument proves for a fixed \(p\in(2/3,1)\), at all sufficiently large native \(N\),
\[
 \|A_{\mathrm{eq}}^2\|\le1-\tfrac12N^{-p}.
 \tag{2}
\]
The independently reviewed map-dependent endpoint refinement also permits \(p=2/3\) and a positive fixed constant instead of \(1/2\). All the arguments below therefore apply at that endpoint as well, yielding a stretched exponential scale \(N^{1/3}\) for fixed repeated macroscopic blocks.

## 1. Tensorizing an arbitrary equality pattern

For every integer \(s\ge1\), define the operator on \(\mathcal K^{\otimes s}\)
\[
  K_s=\sum_w A_w^{\otimes s}
     =\big(\Pi_s Q^{\otimes s}\big)^d,\qquad
  \Pi_s=\sum_c P_c^{\otimes s}.
 \tag{3}
\]
The equality follows by expanding the d chronological steps; the same record is used on every factor. \(\Pi_s\) is an orthogonal projection (for \(s=1\) it is the identity). Hence \(\|K_s\|\le1\) for all \(s\), regardless of the record alphabet size. For \(s=2\), the first step maps into the equal-offset range, so
\[
 \|K_2\|\le\|A_{\mathrm{eq}}^{\,d-1}\|
       \le \exp\big(-c N^{-p}(d-2)_+\big)
 \tag{4}
\]
for a fixed \(c>0\). Here every factor is on the one-copy traceless space; restoring the scalar factor is a separate matter below.

Let \(R_k\) be the cyclic permutation of the \(k\) copies of \(\mathcal K\), in the orientation for which
\[
 \operatorname{Tr}_{\mathcal K^{\otimes k}}
      [R_k(B_k\otimes\cdots\otimes B_1)]
       =\operatorname{Tr}_{\mathcal K}(B_k\cdots B_1).
\]
This follows directly by summing the tensor matrix entries along the closed index cycle. For a fixed equality partition \(\pi\), reorder the \(k\) tensor positions by its classes, via a unitary permutation \(U_\pi\). Summing independently over each class record under the tensor trace then gives the **exact** signed subtotal
\[
 T_\pi=\operatorname{Tr}_{\mathcal K^{\otimes k}}
       [R_k U_\pi(\bigotimes_{C\in\pi}K_{|C|})U_\pi^*].
\]
This formula retains crossings and all chronological placement; it is not an absolute sum over records or an independence replacement for their phases. Since the trace norm of a unitary on this tensor space is \(D^k\), (3)–(4) yield, writing \(b(\pi)=|\{C:|C|=2\}|\),
\[
  |T_\pi|\le D^k \exp[-c\,b(\pi)N^{-p}(d-2)_+] .
 \tag{5}
\]
In particular arbitrary interlaced pair classes are controlled, without requiring the two occurrences to be consecutive.

## 2. Exact patterns and union of repeated histories

Let
\[
 R(\pi)=\sum_{C\in\pi}(|C|-1)
\]
be the number of repeated positions counted beyond the first in each class. For each class of size 2, its contribution is one, while for a class of size at least 3, \( |C|-1\le 2(|C|-2)\). Therefore
\[
    b(\pi)+E(\pi)\ge R(\pi)/2.
\]
Also \(R\) cannot decrease under coarsening of a partition. For every coarsening \(\rho\ge\pi\), either \(E(\rho)\ge R(\pi)/4\) or \(b(\rho)\ge R(\pi)/4\). Apply (1) in the first case, (5) in the second. For \(d\ge4\), the common upper bound is
\[
  |T_\rho|\le D^k\exp[-c' R(\pi)d/N^p]
 \tag{6}
\]
after decreasing the fixed positive constant \(c'\), since the strict-middle gap is uniform. If \(k\) is fixed, the finite Möbius coefficients add only a constant factor. In general their absolute sum over coarsenings of any partition of k positions is at most \(k!\), already proved in the ordered wire theorem, and the number of partitions is at most \(k^k\). Hence if \(F\) is any uniformly bounded function of the exact equality partition supported on \(R(\pi)\ge R_0\ge1\), its exact signed subtotal satisfies
\[
 \left|\sum_{\text{all full offset records}} F(\text{equality pattern})\,
                 \operatorname{Tr}\big(A_{w_k}\cdots A_{w_1}\big)\right|
 \le \|F\|_\infty\, k^{2k} D^k e^{-c' R_0 d/N^p}.
 \tag{7}
\]
This includes the union of **all** non-all-distinct equality patterns when \(k\ge2\) is fixed. For \(kd\asymp N\) and fixed \(k\), (7) is polynomial times \(e^{-c_k N^{1-p}}\), in particular smaller than every inverse polynomial. It also permits growing \(k\ge2\), provided \(d\asymp N/k\), with:
- if at least a fixed positive fraction of positions are repeats, \(R_0\ge\epsilon k\), any \(k=o(N^{1-p}/\log N)\) gives exponential smallness of this subtotal at stretched exponential scale \(N^{1-p}\);
- if \(R_0=1\), \(k=o(N^{(1-p)/2}/\sqrt{\log N})\) gives the upper bound \(\exp[-c''N^{1-p}/k]\) after the polynomial/counting cost.

The inequalities concern the raw trace of selected native coordinate histories before Heisenberg averaging. Multiplying by any polynomial in \(N\), summing over \(O(N)\) macroscopic clocks for which the block partition and these uniform bounds apply, or inserting bounded clock weights does not spoil a fixed-k suppression.

The divisibility of \(m\) by \(k\) is not needed for this marked sector, and arbitrary free gaps are allowed. Prescribe \(k\) disjoint chronological cyclic blocks of the same length \(d\) at deterministic locations, separated by unmarked seams of lengths \(r_1,\ldots,r_k\ge0\), with total \(m=kd+\sum r_i\). Summing each unmarked seam gives the literal norm-one operator \(Q^{r_i}\). Insert those fixed gates in the ordered wire product: (1) is unchanged because they act on the system with tensor identities on live registers. In (5) place each seam unitary \(Q^{r_i}\) next to its chronological block in the corresponding tensor factor. Multiplication by these fixed unitaries does not increase the operator norm of the tensorized transfer; the same cyclic trace estimate applies. In particular the conservative trace-norm cost \(D^{2k}\) is valid (even \(D^k\) suffices with this placement). The extra logarithmic prefactor is still \(O(k\log N)\), so (7) and all its stated fixed/growing regimes hold whenever the marked total \(kd\asymp N\). In particular choosing \(d=\lfloor m/k\rfloor\) leaves only one short free remainder, covers prime clocks too, and incurs at most one extra factor \(D\).

The removed one-copy scalar direction cannot be treated as an ordinary traceless path. On the full endomorphism space it contributes exactly one to the all-zero offset word, and zero to every other word. Thus for any such equality mask the full raw subtotal is the traceless subtotal above plus the explicitly known scalar contribution \(F(\text{all equal})\). If the entire full all-zero offset word is removed rather than just its scalar, its traceless trace is separately bounded by \(D\kappa^{m}\) using the one-copy block gap at every step. If one instead removes the pattern whose marked blocks are all zero with all seams free, its traceless score is the chronological trace of the product of \((P_0Q)^d\) blocks and the fixed seam unitaries. Each zero block has norm at most \(\kappa^{d-1}\), giving \(D\kappa^{k(d-1)}\); this and the whole full zero word have the same required stretched exponential suppression. This carries the same stretched exponential cancellation to the actual nonzero-record repeated-pattern sector.

## Scope

All selected patterns here concern complete repeated coordinate-offset BLOCK RECORDS (not single coordinate values, unordered multisets, or arbitrary approximate equality). Equal block length is necessary in the tensor identity (3) as written; variable actual words require separate matching maps. Equation (7) gives no improvement for the all-distinct block equality pattern, and most unmonitored histories may belong there. It is an actual Heisenberg-relevant signed sector theorem different from merely ruling out exact peripheral eigenvalues or bounding pair-only consecutive words at polynomially late times. It does not imply the complete unmarked canonical statistic or all-order BGS.
