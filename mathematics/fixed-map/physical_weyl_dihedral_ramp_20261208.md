# Orientation and the cyclic ramp in the physical Weyl expansion

**Status.** Analytic project proof (8 December 2026), for the original odd-dimensional map at the fixed nonzero coupling \(\tau=10^{-80}\). The theorem evaluates a once-counted part of the unnormalized \(|\operatorname{Tr}U^m|^2\), not the full form factor. In particular it **does not** prove the post-Heisenberg plateau, the full pair law, or \(\mathrm{Sine}_2\).

Let \(U=KM\) be the [unchanged model](fixed_model_symmetry_theorem.md), and expand the **entire physical kick** as \(K=\sum_{w\in G_N}\alpha_w W_w\), \(G_N=(\mathbb Z/N)^2\), in an orthonormal Weyl basis for the normalized Hilbert–Schmidt inner product. Write \(F_w=W_wM\). In the exact double sum for \(|\operatorname{Tr}U^m|^2\), each term is indexed by two cyclically ordered *rooted* words \(x,y\in G_N^m\) and has weight
\[
 A(x)\overline{A(y)},\qquad A(x)=\left(\prod_t\alpha_{x_t}\right)
                 \operatorname{Tr}\!\left(\prod_t F_{x_t}\right).
\tag{1}
\]
Use the same chronological order for both products. Word letters are displacements in the Weyl expansion of a kick. They are **not** position labels, bare cat periodic points, or primitive classical orbits.

## 1. The orientation-selective theorem

For \(j\in\mathbb Z/m\), call a pair forward-aligned at clock \(t\) if \(x_t=y_{t+j}\), and reverse-aligned if \(x_t=y_{j-t}\). There exists a constant \(\delta_\tau>0\) such that, uniformly for large odd \(N\) and \(N<m<2N\), the following hold.

1. For a prescribed forward \(j\), the signed sum (1) with at most \(\delta_\tau m\) mismatches is \(1+O_\tau(e^{-a_\tau m})\).
2. For a prescribed reverse \(j\), the signed sum with at least \(\epsilon m\) matches is \(O_{\epsilon,\tau}(\exp(-a_{\epsilon,\tau} m\log N))\) for **every** fixed \(\epsilon>0\). The same estimate in absolute value bounds the signed sum against any bounded function of the exact match pattern supported on this event, times the sup norm of that function.
3. Count once every pair that has at most \(\delta_\tau m\) mismatches in at least one of the \(2m\) forward **or** reverse alignments. Its signed mass equals
\[
                  m+O_\tau(e^{-a_\tau m}).
\tag{2}
\]
All positions of the holes are allowed. The positive fraction \(\delta_\tau\) is not claimed to be numerically large. No estimate is made for the unrestricted complement: above the Heisenberg break it would have to provide the difference between this ramp and the CUE plateau in a full smoothed law.

The input, proved on the finite physical torus in [The complete one-kick Weyl matrix](physical_full_deck_weyl_matrix_20261208.md), is
\[
 p_w=|\alpha_w|^2,\quad \sum p_w=1,\quad \max p_w\le C_\tau N^{-c},
 \quad |s_v|=\left|\sum_w p_w e_N(\sigma(w,v))\right|
          \le C_\tau(1+d(v))^{-c},\quad
 \sup_{v\ne0}|s_v|\le q_\tau<1,\quad c=1/21.
\tag{3}
\]
Here \(d(v)\) is centered deck distance and \(\sigma\) the Weyl alternating form. The strict gap includes bounded nonzero labels, not just diverging ones.

## 2. Forward rooting and exact Hamming patterns

Cyclically recut the lower trace to set the chosen forward \(j\) to zero. At an equality slot in (1), the superoperator on matrices is \(P\operatorname{Ad}M\), with
\[
 P(B)=\sum_w p_w W_w B W_w^*,\qquad P(W_v)=s_v W_v
\]
up to the fixed Fourier sign. At an inequality slot it is \(Q\operatorname{Ad}M\), \(Q=\operatorname{Ad}K-P\). At an unrestricted slot it is \(\operatorname{Ad}U\). The superoperator trace of the product is the exact constrained signed sum: in each summand \(\operatorname{Tr}_{\rm super}(B\mapsto V B W^*)=\operatorname{Tr}V\,\overline{\operatorname{Tr}W}\). These maps preserve the scalar and traceless subspaces, \(P(I)=I,\ Q(I)=0\), and on the traceless subspace \(\|P\|\le q_\tau,\ \|Q\|\le1+q_\tau\).

For an exact mismatch set \(J\), \(h=|J|\), the difference from \({\bf1}_{h=0}\) is at most \((N^2-1)q_\tau^{m-h}(1+q_\tau)^h\). For completeness the dimension prefactor can be removed whenever \(k=m-h\ge k_0\), with fixed integer \(k_0>2/c\). By (3),
\[
 \sum_{v\ne0}|s_v|^{k_0}\le C_\tau,\qquad
 \|(P|_0)\|_{\mathfrak S_k}^{k}
       =\sum_{v\ne0}|s_v|^k\le C_\tau q_\tau^{k-k_0}.
\]
Subscript \(0\) here means the traceless subspace. Apply Schatten Hölder around the product trace with exponent \(k\) for each \(P\) and \(\infty\) for all other factors. This bounds the difference by \(C_\tau q_\tau^{m-h-k_0}(1+q_\tau)^h\). Choose \(q_\tau\) strictly between the gap supremum and one if necessary to ensure \(0<q_\tau<1\). Choose \(0<\delta_\tau<1/88\) small enough that
\[
 H(\delta_\tau)+(1-\delta_\tau)\log q_\tau+\delta_\tau\log(1+q_\tau)<0,
 \qquad H(x)=-x\log x-(1-x)\log(1-x).
\]
Summing over \(h\le\lfloor\delta_\tau m\rfloor\) proves assertion 1, also for bounded functions of the mismatch pattern if the scalar term is replaced by the value at the empty set.

## 3. Opposite orientation and the noncommuting Weyl multiplier

For a fixed reverse \(j\), cyclically recut the conjugate trace and then write its conjugate as the trace of the adjoint. The order reversal from the adjoint aligns the clocks. The matched transfer now acts on the **tensor product**, not by conjugation on matrices:
\[
 B=\sum_w p_w F_w\otimes F_w^*
  =(I\otimes M^*)\left(\sum_w p_w V_w\right)(M\otimes I),
 \qquad V_w=W_w\otimes W_{-w},
\tag{4}
\]
where one may use the raw modular Weyl convention \(W_{-w}=W_w^*\); changing to such a convention only rephases \(\alpha_w\) and leaves (1) invariant. The unrestricted transfer \(U\otimes U^*\) is unitary, and an exact inequality uses \(U\otimes U^*-B\).

The two Weyl factors in \(V_w\) have the **same**, not the opposite, commutator multiplier: \(\sigma(-w,-v)=\sigma(w,v)\). Thus \(V_w,V_v\) commute up to \(e_N(\pm2\sigma(w,v))\). Since \(N\) is odd, 2 is invertible. This representation splits into \(N\)-dimensional blocks on each of which the \(N^2\) matrices \(V_v\) give an orthogonal Weyl basis. To check this also at composite \(N\), diagonalize one generator and follow each eigenvector under the other generator around a cycle of length \(N\), choosing eigenvectors for the central \(N\)th power as well. A nonidentity \(V_v\) has zero trace on a block because conjugation by some generator multiplies it by a nontrivial scalar. Each \(V_v\) has squared Hilbert–Schmidt norm \(N\) there.

For unit vectors \(f,g\) in one block,
\[
 |\langle g,\textstyle\sum p_w V_w f\rangle|^2
       \le\sum_w p_w|\langle g,V_w f\rangle|^2
       \le N^{-1}\sum_{v\in G_N}|s_{2v}|\,|a_v b_v|,
\tag{5}
\]
where \(a_v,b_v\) are the *unnormalized* Weyl traces of the two rank-one projectors. For the second inequality, expand the rank-one matrices in this orthogonal basis and conjugate by \(V_w\). The multiplier is precisely the character at \(\pm2v\). By rank one, \(|a_v|,|b_v|\le1\); by Parseval, \(\sum |a_v|^2=\sum|b_v|^2=N\). Hence the last quantity is at most \(N^{-1}\) times the sum of the \(N\) largest \(|s_u|\). Indeed \(v\mapsto2v\) is a permutation and \(|a_v b_v|\le1,\ \sum|a_v b_v|\le N\). A deck ball of radius \(r\) contains \(O((1+r)^2)\) lattice points, so (3) bounds this sum by \(C_\tau N^{1-c/2}\). Consequently
\[
                   \|B\|\le C_\tau N^{-c/4},\qquad c/4=1/84.
\tag{6}
\]
This loss holds at each reverse match, independently of the placement of the other slots.

Write \(r=C_\tau N^{-1/84}<1\) for large \(N\). The signed trace of each exact pattern with \(h\) reverse matches is bounded by \(N^2 r^h(1+r)^{m-h}\). Taking absolute values *after* forming each exact-pattern trace, then summing at most \(2^m\) such bounds for \(h\ge\epsilon m\), proves assertion 2. More precisely, for a threshold \(k\),
\[
 N^2\sum_{h\ge k}\binom mh r^h(1+r)^{m-h}
    \le N^2 e^{-k}(1+(1+e)r)^m
    \le N^2\exp[-k+(1+e)mr].
\]
This can already be useful at sublinear \(k\); it is for a prescribed reverse rooting, not the union of all such rootings at that threshold.

## 4. All relative rootings counted only once

Let \(E\) range over the \(2m\) threshold events in assertion 3. The sums of the individual forward events give \(m+O_\tau(me^{-a_\tau m})\); individual reverse events are negligible by §3. It remains to justify replacing the sum of indicators by their union despite the complex weights in (1):
\[
 \big|{\bf1}_{\cup E}-\sum{\bf1}_E\big|\le
           \sum_{E<E'}{\bf1}_{E\cap E'}.
\]
We estimate each intersection in **absolute** weight. A letter configuration contributes at most \(N^2\prod_t\sqrt{p_{x_t}p_{y_t}}\), since products of \(F_w\) are unitary. On the bipartite graph with the \(m\) upper and \(m\) lower clock positions as vertices, superpose the two full matchings for \(E,E'\). Their relative permutation is either a nontrivial rotation, with at most \(m/2\) cycles, or a reflection, with at most two fixed clocks and hence at most \(m/2+1\) cycles. Keep coincident edges as parallel edges. Thus the original number of graph components is at most \(m/2+1\).

For any choices of at most \(\delta_\tau m\) holes per matching, delete the corresponding at most \(2\delta_\tau m\) edges and discard the inequality requirements at the holes. The remaining graph has \(C\le m/2+1+2\delta_\tau m\) components and \(I\le2\delta_\tau m\) singletons: both incident edges at a singleton had to be removed, and each removed edge has only two endpoints. In a component of size \(s\ge2\) equality leaves a sum of common-letter weights bounded by \(\sum_w p_w^{s/2}\le p_{\max}^{s/2-1}\); a singleton costs at most \(\sum_w\sqrt{p_w}\le N\). The sum of the nontrivial exponents is \(m-C+I/2\ge(1/2-2\delta_\tau)m-1\). Thus a hole configuration costs at most
\[
               N^{2+2\delta_\tau m}p_{\max}^{(1/2-2\delta_\tau)m-1}.
\]
Use \(p_{\max}\le C_\tau N^{-1/21}\) from (3). The coefficient of \(m\log N\) in the upper bound is negative precisely for \(\delta_\tau<1/88\). The at most \(4^m\) hole configurations, \(O(m^2)\) choices of two alignments and polynomial prefactors are absorbed, giving \(\exp(-a'_\tau m\log N)\) on \(N<m<2N\). This proves (2). In fact the same argument with the Schatten bound in §2 proves (2) uniformly for all \(m\ge m_0(\tau)\) and sufficiently large odd \(N\): choose \(m_0\) to absorb the fixed powers of \(N\) both here and in the reverse estimate, and then decrease the exponential constant.

**Interpretation.** Exact equality at a forward rooting preserves the scalar channel; exact equality after reversing the time order has no such channel and costs a negative power of \(N\) per matched kick. This gives a precise orientation distinction in the literal Weyl-word expansion. It does not classify time reversal under arbitrary relabelings, exclude all other arithmetic interference, or evaluate \(|\operatorname{Tr}U^m|^2\) itself.

The [finite integer replay](../../computations/verification/physical_weyl_dihedral_ramp_replay.py) checks the finite Weyl phase and graph identities, not the analytic estimates.
