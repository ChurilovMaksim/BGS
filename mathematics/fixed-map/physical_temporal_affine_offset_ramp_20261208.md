# The signed ramp under affine constraints on the relative Weyl differences

**Scope.** The original fixed-coupling odd-dimensional kicked cat at times \(N<m<2N\). We evaluate the signed contribution of a class of paired Weyl histories on which the relative differences satisfy a prescribed sparse system of temporal relations with few violations. These histories can change their difference on nearly every chronological step. The class may be nonlocal in time. Its complement, and hence the unmarked pair law, is not evaluated.

Write \(F_w=W_wM\), \(U=\sum_w\alpha_wF_w\), \(p_w=|\alpha_w|^2\), and \(\nu\) for the actual ordered complex weight of a pair of words of length \(m\) in the squared ordinary trace. Use \(G_N=(\mathbb Z/N)^2\) for Weyl labels. All inputs are from the physical [full-deck Weyl estimate](physical_full_deck_weyl_matrix_20261208.md) and the [original dihedral ramp](physical_weyl_dihedral_ramp_20261208.md), including \(p_{\max}=O_\tau(N^{-1/21})\).

For each relative forward rotation or reverse alignment \(\rho\) of the target define the measured offsets \(b_i=x_i-y_{\rho(i)}\). Prescribe a graph on the \(m\) source clocks, with at most \(C m\) edges and \(o(m)\) connected components before any edge removal. The graph and maps may vary with \(N,m,\rho\), with the component hypothesis uniform over the allowed alignments. An oriented edge prescribes
\[
 b_j=A_{ij}b_i+a_{ij}, \qquad A_{ij}\in\operatorname{GL}(G_N).
\]
Here \(A_{ij}\) means an invertible linear automorphism of the two-dimensional modular label group. Reversing an edge uses its inverse affine relation. Allow at most \(\gamma m\) violated edges, with \(\gamma>0\) sufficiently small depending on \(C\) and the fixed coupling. Let \(E_\rho\) be the resulting Boolean event.

**Claim.** For a forward \(\rho\), \(\nu(E_\rho)=\mathbf 1_{\{0\text{ is eligible}\}}+O_\tau(e^{-c_\tau m})\); for a reverse \(\rho\), \(\nu(E_\rho)=O_\tau(e^{-c_\tau m\log N})\). The same forward and reverse errors absorb all relative rootings and their intersections. Thus the exact union over all dihedral \(\rho\) has mass \(m+O_\tau(e^{-c_\tau m})\) when the relations are linear, and in the affine case its main term counts the forward rootings for which the all-zero offset schedule is eligible. Constants account for \(C\), and the bounds are asymptotic in the specified band. A chronological cycle of identity edges gives the piecewise-constant unknown-offset ramp: offsets may take all \(N^2\) values with a small density of changes. That instance contains the ordinary forward/reverse near-zero sector at a sufficiently smaller threshold, since one nonzero offset creates at most two chronological changes.

## 1. Exact local transfers

For a fixed forward relative rotation recut the target word to identity alignment. The step operator on normalized Hilbert–Schmidt space at offsets \(x_i-y_i=b\) is
\[
 D_b(X)=\sum_w\alpha_{w+b}\overline{\alpha_w}\,F_{w+b}X F_w^*.
\]
If \(v\mapsto Sv\) denotes the bare Weyl action (or the inverse in the corresponding convention), this is the monomial operator
\[
 D_b(W_v)=T_{Sv+b,Sv}W_{Sv+b}.
\]
It follows by filtering the displacement \(u-Sv=b\) in the exact Weyl expansion of \(\operatorname{Ad} U\). Both the scalar line and its orthogonal complement are invariant under every \(D_b\). For \(b=0\) the scalar action is identity, and for \(b\ne0\) it is zero, by the identity column and trace row of \(\operatorname{Ad} K\). On the traceless subspace put \(w(b)=\|D_b|_0\|\). The all-deck bound gives
\[
 w(b)\le \min\bigl(q_\tau,C_\tau(1+d(b))^{-1/21}\bigr),\qquad
 \sum_b w(b)^{45}\le C_\tau,\quad q_\tau<1.
\]
Indeed \(d(b)\le d(Sv+b)+d(Sv)\), and a two-dimensional deck lattice has \(O(R^2)\) points at radius at most \(R\).

At a fixed reverse alignment the exact doubled transfer is
\[
 B_b=\sum_w\alpha_{w+b}\overline{\alpha_w}\,F_{w+b}\otimes F_w^*.
\]
The two Weyl factors now have the same commutator multiplier, as in the published reverse transfer. Factor \(W_b\otimes I\) and absorb scalar Weyl phases into the summands, leaving the doubled representation \(W_w\otimes W_{-w}\) between fixed unitary factors. In any irreducible doubled block the matrix element is bounded by Cauchy–Schwarz:
\[
 \left|\sum_w\alpha_{w+b}\overline{\alpha_w}e_w
            \langle g,V_w f\rangle\right|^2
       \le \sum_w p_w|\langle g,V_w f\rangle|^2,\qquad |e_w|=1.
\]
Here \(\sum_w p_{w+b}=1\). The rank-one doubled Weyl bound of the original ramp bounds this last expression by \(C_\tau N^{-1/42}\), uniformly in \(b\). Thus \(\sup_b\|B_b\|\le C_\tau N^{-1/84}\).

## 2. Temporal graph constraints without time-ordered components

First impose all edges of one selected subgraph as exact equalities, omitting some edges altogether. Within any connected component a choice of one root offset determines every other offset by invertible affine maps. Cycle constraints may restrict which root values are possible, or make the component inconsistent. Call a component short if it has fewer than \(H\) vertices, for \(H\) fixed sufficiently large.

Fix the root offsets of all long components temporarily. Sum all short components simultaneously. Their allowed schedules are an affine subcoset of the product group of per-slot offsets, or the empty set. Fourier character averaging over the annihilator exactly imposes the subcoset; the affine displacement supplies a scalar character of modulus one. In the actual expansion of the kick such characters are produced by independent Weyl translations at the corresponding slots. The resulting average inserts unitary channels \(\operatorname{Ad}U_z\) at the short-component slots, or unitary doubled operators \(U_z\otimes U_z^*\) for reverse alignment, interspersed with the selected long-component transfers. It has norm cost at most one for each such short-component insertion; there is no assumption that the connected components are contiguous in chronological time.

Now sum the long roots. For a forward component of size \(s\) and its affine maps \(b\mapsto b_i(b)\), Hölder across its \(s\) positions gives
\[
 \sum_{\text{admitted }b}\prod_{i=1}^{s} w(b_i(b))
   \le \prod_{i=1}^{s}\left[\sum_{b\in G_N}w(b_i(b))^s\right]^{1/s}
   =\sum_{b\in G_N}w(b)^s\le C_\tau q_\tau^{s-45}.
\]
Choose \(H\) so this is at most \(\exp(-c_\tau s)\) for every \(s\ge H\). For reverse components the bound is \(N^2(C_\tau N^{-1/84})^s\le\exp(-c s\log N)\) for all \(s\ge H\) and sufficiently large \(N\), by increasing \(H\). These estimates and the trace dimension \(N^2\) bound the signed masses of the nontrivial forward part and the entire reverse transfer. The forward scalar part is exactly the eligibility of the all-zero schedule.

For an exact violated-edge set \(J\), expand each edge failure as \(1-\mathbf1_{\rm edge}\). Each of the at most \(2^{|J|}\) terms now omits at most \(|J|\) graph edges. Its graph has at most \(o(m)+|J|\) components, hence at most \(H(o(m)+|J|)\) short slots in total. The rest are controlled by the preceding long estimates. Summing the choices \(|J|\le\gamma m\) costs at most \(\exp(m[C h(\gamma/C)+\gamma\log2+o(1)])\), with \(h\) the binary entropy. Choose \(\gamma\) sufficiently small that both the density of short slots and this combinatorial cost are absorbed. This proves the claimed separate signed masses. The forward scalar can equivalently be read directly by evaluating the exact event on the all-zero vector; no absolute estimate is applied to that scalar cancellation.

## 3. Count all relative alignments only once

Fix two distinct alignments and two prescribed eligible offset schedules, one for each. Their bipartite graph on the upper and lower words is the union of two perfect matchings with affine difference constraints. Components are determined by the relative permutation of those matchings, which is either a nonidentity rotation or a reflection: there are at most \(m/2+1\) components, including possible parallel-edge components. In each consistent component the letters are fixed translates of one free variable. Using shifted Cauchy–Schwarz on two amplitude factors and \(\sqrt{p_{\max}}\) for the rest gives a component bound \(p_{\max}^{(s-2)/2}\) for \(s\) vertices. The full absolute weight is thus at most \(N^2 p_{\max}^{m/2-1}\), since both trace factors are bounded by \(N\).

An eligible schedule has at most \(N^{2(o(m)+\gamma m)}\exp(m[C h(\gamma/C)+o(1)])\) choices: select the failed edges and one variable for each remaining component. For two schedules this is absorbed by the above \(p_{\max}\) power for smaller fixed \(\gamma\). The sum of absolute weights of all intersections is \(\exp(-c m\log N)\). Subtracting overlaps proves the once-counted dihedral statement, without applying a positivity assumption to the full signed trace.

## 4. A sparse neutral dephasing obstruction

At one forward lag consider the separate exact generating observable whose weight is \((1-p)^{\#\{i\ne0:b_i\ne b_0\}}\), with \(p\in[0,1]\). This is the average hard star constraint obtained by selecting leaves independently with probability \(p\), imposing common offset with clock 0 for each selected leaf. Given the selected leaves, the common-offset component has size \(1+\mathrm{Bin}(m-1,p)\). It need not be consecutive. All unselected clocks have the full unitary adjoint, and the traceless bound for the common-offset component uses the same Hölder inequality. Enlarging the constant to include sizes below 45 gives
\[
     |Z_{\rm star}(1-p)-1|
        \le C_\tau N^2[1-p(1-q_\tau)]^{m-1}.
\]
Thus a vanishing fraction \(p_N\) with \(m p_N\gg\log N\) already gives a limit of 1 in the auxiliary average of the squared unnormalized trace. The random representation uses only a single compensating Weyl translation at the root and zero algebraic sum of the translations. At \(p=0\) the same observable is exactly the unknown unmarked \(|\operatorname{Tr}U^m|^2\). The estimate does not imply closeness for a small deterministic perturbation of \(U^m\) or authorize exchanging these limits.

For comparison only, take the different kick \(K=M^*\), with \(U=I\) and flat \(p_w\) (the original bare cat has only one fixed Weyl label for odd \(N\)). Its same-label channel \(D_0\) is the exact scalar depolarizer, but each \(D_b\) on the full operator space is a rank-one coordinate projection, since \(I-S\) is invertible modulo odd \(N\). In the chronological or star examples the equal-offset operators sum to the identity, so the signed value is \(N^2\), not 1. This exhibits the dependence on the genuine kick phases beyond the matched probabilities. It is not a counterexample for the literal fixed-coupling map.

## 5. A finite, signed recovery at pair-law resolution

At \(s\) specified slots of a forward lag, require \(b_i=\sigma_i(b)\) for one unknown \(b\in G_N\), where each \(\sigma_i\) is a prescribed permutation fixing zero. The other slots are literal unmarked adjoints. In the trace, Schatten Hölder over the \(s\) marked factors, followed by Hölder in \(b\), bounds the sum of absolute contributions by \(\sum_{u,v}|T_{u,v}|^s\). Each \(D_b\) is monomial in the Weyl basis, so its \(s\)-power Schatten sum is exactly the sum of the corresponding entry powers. The column identity \(\sum_u|T_{u,v}|^2=1\) and the all-deck bound show
\[
  \sum_{u,v}|T_{u,v}|^s
     \le C_{\tau,s}\sum_v (1+d(v))^{-(s-2)/21}.
\]
In particular this is \(O_\tau(N^{20/21})\) when \(s=24\), \(O_\tau(\log N)\) at \(s=44\), and bounded for \(s=45\). For all \(s\ge45\) one can separate off the scalar pair: all nonzero-\(b\) terms and the traceless \(b=0\) term are together \(O_\tau(q_\tau^{s-45})\) by this fixed-power estimate and the nontrivial gap. These bounds are uniform over placements. In particular a deterministically chosen set of \(s_N\to\infty\) marked positions with a shared offset, represented by translations with exactly zero additive sum over those positions, already gives auxiliary intensity tending to one even if \(s_N\) grows arbitrarily slowly. This deterministic choice of positions avoids the probability of too few positions in a Bernoulli ensemble; the translations are still auxiliary and correlated.

For the star let \(n=m-1\) and let \(A_{j+1}\) be the actual mean squared trace after forcing a uniformly chosen set of \(j\) leaves to equal the central offset. Thus \(A_1=|\operatorname{Tr}U^m|^2\), and the star selection at probability \(p\) is the binomial mean of these \(A_{j+1}\). With \(p=c/(n+c)\) define
\[
 H(c)=(1+c/n)^n\bigl[Z_{\rm star}(1-p)-1\bigr]
      =\sum_{j=0}^n\binom nj(c/n)^j(A_{j+1}-1).
\]
Its degree-22 polynomial truncation has constant coefficient \(A_1-1\). Choose 23 distinct fixed constants \(0<d_i<1/q_\tau\), and set \(c_i=d_i\log N\). For \(23\le j\le43\), \(j+1\ge24\) and Schatten Hölder with unmarked size-one gaps at all remaining clocks gives the above \(O(N^{20/21})\) cap, since any \(j+1\) forced slots include 24 marked slots and all extra marked factors can be bounded in norm at most one before the Hölder bound in the common offset. For \(j\ge44\) use the decaying \(A_{j+1}-1\) estimate. The tail at each node is accordingly
\[
 O_\tau\bigl(N^{20/21}(1+\log N)^{43}+N^{q_\tau\max_i d_i}\bigr)=o(N).
\]
If \(\ell_i\) are the degree-22 Lagrange basis polynomials for the nodes \(d_i\), the weights \(\ell_i(0)\) are independent of \(N\). Evaluating the polynomial at zero proves
\[
 |\operatorname{Tr}U^m|^2-1
     =\sum_{i=1}^{23}\ell_i(0)(1+c_i/n)^n
                    \bigl[Z_{\rm star}(1-p_i)-1\bigr]+o(N).
\]
This is an exact-resolution reduction up to \(o(N)\) to a finite set of correlated auxiliary ensembles with growing mean numbers of translations. It does not evaluate those ensembles at the amplified precision needed on the right, and does not prove a pair law. In particular multiplying by \((1+c_i/n)^n\) amplifies any additive measurement error in \(Z_{\rm star}\).
