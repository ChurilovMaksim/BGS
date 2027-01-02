# Hard-to-soft product contraction without a block-length loss

**General exact operator theorem.** Let H be a Hilbert space, and let $V_1,\ldots,V_J$ be unitaries and $C_1,\ldots,C_J$ positive contractions. Suppose the hard chronological product $T=C_JV_J\cdots C_1V_1$ has norm at most $\rho<1$. The same statement holds on a common invariant reducing subspace. For any $0<p\le1$ and any $\theta\in\mathbb R$ put
$$D_i=(1-p)I+p e^{i\theta}C_i,\qquad S=D_J V_J\cdots D_1 V_1.$$
Then
$$\|S\|\le 1-c_\rho p,\qquad c_\rho>0\ \text{depends only on }\rho,\tag{1}$$
with no extra factor of J in the block loss. All D are contractions, but need not be Hermitian. More precisely, for any unit v, writing $s=\|Sv\|$,
$$ s\le \rho+(1-p)\sqrt{(1-s^2)/p}.\tag{2}$$
This is a soft-loss comparison, not a perturbation telescope with absolute summation across dates.

## Proof

Put $a=(1-p)+p e^{i\theta}$, so $|a|\le1$. The exact scalar affine relation is
$$D_i-a C_i=(1-p)(I-C_i).\tag{3}$$
Use the exact hybrid expansion of S minus $a^J T$ with the soft prefix to the right of each difference, and the hard comparator suffix (letters $a C_jV_j$) to its left. For unit v,w define forward soft pre-damping vectors $u_i=V_iD_{i-1}V_{i-1}\cdots D_1V_1v$ and backward hard pre-damping-adjoint vectors $w_i=(a C_{i+1}V_{i+1}\cdots)$ in the correct reverse adjoint order, explicitly $w_i=(a C_JV_J\cdots a C_{i+1}V_{i+1})^*w$. Empty suffix is identity. Then
$$\langle w,(S-a^J T)v\rangle=(1-p)\sum_{i=1}^J\langle w_i,(I-C_i)u_i\rangle.$$
Since $0\le C_i\le I$ and $|a|\le1$, we have $I-|a|^2 C_i^2\ge I-C_i$. The backward recursion $w_{i-1}=V_i^*\bar a C_i w_i$ therefore gives exactly
$$\sum_i\|(I-C_i)^{1/2}w_i\|^2\le\sum_i(\|w_i\|^2-\|w_{i-1}\|^2)\le1.$$
On the soft forward recursion, for each scalar $c\in[0,1]$,
$$1-|1-p+p e^{i\theta}c|^2\ge1-(1-p(1-c))^2\ge p(1-c).$$
By spectral calculus $I-D_i^*D_i\ge p(I-C_i)$. Thus the corresponding exact energy telescope is
$$\sum_i\|(I-C_i)^{1/2}u_i\|^2\le\frac{1-\|Sv\|^2}{p}.$$
Apply Cauchy–Schwarz in the positive quadratic form of $I-C_i$ and then over i. This proves
$$|\langle w,(S-a^J T)v\rangle|\le(1-p)\sqrt{(1-\|Sv\|^2)/p}.$$
Take w=Sv/s when s>0; the case s=0 is trivial. Since $\|a^J T\|\le\rho$, (2) follows. If $s\le(1+\rho)/2$, then $1-s\ge(1-\rho)/2\ge p(1-\rho)/2$. Otherwise (2) yields $1-s^2\ge p(1-\rho)^2/[4(1-p)^2]\ge p(1-\rho)^2/4$ for p<1 and thus $1-s\ge p(1-\rho)^2/8$. The case p=1 is immediate ($S$ is a scalar phase times the hard product). Therefore (1) holds with $c_\rho=(1-\rho)^2/8$.

The proof also permits varying $p_i\in[p_*,1]$ and $\theta_i$: compare each $D_i$ with $a_i C_i$, and use $1-p_i\le1$ and $I-D_i^*D_i\ge p_*(I-C_i)$. The same argument gives $\|S\|\le1-c_\rho p_*$. This variable-strength statement does not need all soft factors to share the same complex angle. The result requires actual hard norm contraction on the stated space; it does not apply just from a trace bound, absolute orbit estimates, or an arbitrary asynchronous reordering.

## Native applications (scoped)

1. In `native_random_sparse_frame_contact_synchronous_coefficient.md` §1 (d4db2076), the actual tracefree frame hard product of $C_BQ$ over $J=C\log N$ has norm $\le1/4$. The lemma gives $\|(DQ)^J\vert_{P_0^\perp}\|\le1-cp$ uniformly on the full Cauchy phase circle, improving its §§2–3. For every $1\le k\le m/2$, using $p=k/m$ and the same binomial mass bound, the exact synchronous averaged fixed-size coefficient obeys
$$\left|\binom mk^{-1}\sum_{|I|=k}D(I)-c_0^k\right|\le C N^2\sqrt{k}\exp(-c k/J).\tag{4}$$
The same improvement holds for the independent asynchronous matching Gram cap via the exact feature Cauchy argument there. The coefficient error is superpolynomial for $k\gg(\log N)^2$, rather than the earlier log³ threshold. This remains an actual frame sparse intersection result, not a W6 root mark identity or a whole alternating union evaluation.

2. For the actual one-body moving-hole guide of f0f0c22a §4, the direct damped FUP produces the hard positive anti-Wick block contraction on the ordinary guide stage (the corresponding Weyl-to-AW error is O(h polylog) per date and can be absorbed at the hard block gap). Given a real heat-majority hole bump g with $g=1-O(E_N)$ on its observing core and $0\le g\le1$, set $p=1-e^{-u}$, $0<u\le1$, and $f_u=(e^{-ug}-e^{-u})/(1-e^{-u})$. Then $0\le f_u\le1$, deep core value $O(E_N)$ uniformly in u, and its fixed analytic strip derivatives are polylog uniformly: use the nonsingular representation $f_u=\int_{g}^{1} e^{-uv}dv/\int_0^1e^{-uv}dv$ (valid also complex g via an entire primitive). Ordinary AW is linear, so $AW(e^{-ug})=(1-p)I+p AW(f_u)$. Apply (1) with the direct hard FUP block of $AW(f_u)$ and the unchanged actual guide unitaries. This gives the uniform guide block loss $\gtrsim p$ for all u in this range, not only $u\ll1/J$. To transfer to literal marked W6 traces still retain the actual O(h polylog) vacuum block and excursion errors; the existing microscopic cutoff $u\gtrsim h\log^K N$ absorbs them as in a5a971a8 §6. No conclusion in the remaining microscopic weak-field boundary or on full J2 is claimed.
