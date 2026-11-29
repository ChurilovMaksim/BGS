# Signed block bounds and exact deck phase information

This note distinguishes two statements about a signed finite sum. Both
are deterministic. Neither asserts that a comparison phase is realized
by the [fixed kicked map](fixed_map_path_model.md).

## Stability of inequality-only tests

Let \(F(x)=A_x u_x\) with \(A_x\ge0\), \(|u_x|=1\), and total
\(W=\sum_x A_x\). Fix a target \(T>0\) with \(4T/W\le1/10\).
If \(|\sum_x F(x)|<T\), one can find phases \(\widetilde u_x\) with
\[
 \left|\sum_x A_x\widetilde u_x\right|=T,\qquad
 \sup_x|\widetilde u_x-u_x|\le 8T/W .
\]
The construction preserves every permutation symmetry of the original
phase function and leaves all \(A_x\) unchanged.

Choose a unit \(e\) with \(\sum_x A_x[1-\operatorname{Re}(\bar e u_x)^2]
\ge W/2\), by averaging over \(e\), and choose its sign so the initial
projected sum is nonnegative. Use \(u_x(t)=(u_x+te)/|u_x+te|\).
The derivative of the projected sum is
\[
 \sum_x A_x\frac{1-\operatorname{Re}(\bar e u_x)^2}
                   {|u_x+te|^3}
 \ \ge\ W/(2(1.1)^3)
\]
for \(0\le t\le4T/W\). Its projection exceeds \(T\) at the upper end,
so continuity gives a phase path hitting exactly modulus \(T\).
The pointwise inequality follows from \(|z/|z|-u|\le2|z-u|\)
for \(|u|=1\), with \(z=u+te\). The case where the original sum already
has modulus at least \(T\) needs no alteration to obtain that lower bound.

In particular, each block linear sum changes by at most
\((8T/W)\) times that block's unsigned mass. The analogous matrix
operator-norm change is bounded by \(8T/W\) times its unsigned
Frobenius norm. If \(F\) is first summed over fibers with arbitrary
fixed unimodular factors and \(W_q\) denotes the unsigned fiber masses,
the \(\ell^2\) change is at most \((8T/W)\|W_q\|_2\).
For \(T=N\) the comparison reaches an order-one \(N^{-1}\)-normalized
sum; estimates with uncertainty at these scales alone cannot
exclude it. This argument does not preserve the exact mixed phase
ratios of the physical action.

## Exact mixed ratios on the Pell deck

Let \(J=S^r\) and \(D=J^2-I\), and put
\(X=\mathbb Z^2/D\mathbb Z^2\). This choice is the **integer deck
quotient**, not the half-displacement kernel. Both \(S\) and \(J\)
are automorphisms of \(X\). Suppose \(u,\widetilde u:X\to\mathbb S^1\)
are \(S\)-invariant and have the same ratios
\[
 \frac{u(m+e_i+Je_j)u(m)}{u(m+e_i)u(m+Je_j)}
 \qquad(m\in X,\ i,j\in\{1,2\}).
\]
Here \(e_i\) denote the standard generators. Then
\(\widetilde u/u\) is a scalar times one of the four
parity characters of \(X\). Indeed for \(R=\widetilde u/u\),
the first difference \(R(m+e_i)/R(m)\) is invariant under both
\(Je_j\), which generate \(X\); hence it is constant. The constants
define a character because \(e_i\) generate \(X\) and all the relations
hold for \(R\). Its \(S\)-invariance makes it factor through
\(X/(S-I)X\), isomorphic to \(\mathbb Z^2/(S-I)\mathbb Z^2\):
\(D=(S-I)\sum_{h<2r}S^h\), and
\((S-I)\mathbb Z^2=2\mathbb Z^2\).
Its two coordinate parities and scalar are fixed by the values
at \(0,e_1,e_2\).

The reconstruction statement is exact. Approximate ratios require a
separate, quantitatively stable inversion. Neither equal small-block
norm bounds nor approximate marginal correlations imply equality of
these ratios; neither the comparison nor the rigidity argument bounds
the retained signed sum for the physical action.
