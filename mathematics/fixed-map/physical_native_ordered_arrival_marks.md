# Two consecutive ordered arrivals on the high-count shore (BGS-TRACE-731)

Scoped analytic proof; companion to [the physical arrival Gram](physical_native_ordered_arrival_gram.md). Same literal physical
U, with \(U=\sum_k U_k,\ U_k=K_k M\), and \(\mathfrak g_N\) from (R1).
Use the signed-gain notation and two discarded regions of TRACE-469
(3a), TRACE-475 (1), and the triangular cutoff of W10. Below all
raw traces are **unnormalized** until the displayed division.

## M1. Statement and counting rule

For a pair of labelled length-m position cycles \(x,y\), let
\(e_j=n_j(x)-n_j(y)\), \(n_d=\#\{j:e_j=d\}\) for nonzero d,
\(q=n_1+n_{-1}\), \(L=\sum_{|d|\ge2}(|d|-1)n_d\). For \(h\ge1\)
integer write
\[
  w_h(u)=u-\max(0,\min(u,2h-u)),\quad u\ge0,\qquad
  D_h=\sum_j w_h(|e_j|).
\]
Thus \(0\le w_h(u)\le u\) and it vanishes through h.
Allow a complex column-coupling matrix
\(\Lambda_{j,m,a,b,r}=(\Lambda_{j,m,a,b,r}(k,l))_{k,l\bmod N}\)
of operator norm at most \(B_\Lambda\), where \(a>b\) are the
two counts at j and r is the length of the gap between the two
selected arrivals. It may depend on these indices, but not on
the unpinned positions. In the summand of \(D_h\)
belonging to j, when \(|e_j|>h\), the higher-count shore has
\(a\ge h+1\ge2\) arrivals at j. Average uniformly over the a choices
of **one** arrival, together with the cyclically next arrival at j
on that same shore. On the first and second selected incoming edges
use \(U_k\) and \(U_l\), respectively, with scalar weight
\(\Lambda_{j,m,a,b,r}(k,l)\); sum k,l. Leave every other step unchanged.
On the conjugate shore take the conjugate of this whole operation.
The two edges are distinct, even if a=2; there is no imposition of
a minimal period and no second independent marking multiplicity.

Let \(\mathcal A_{m,h}(\Lambda;\mathcal H)\) denote the sum of these
marked amplitudes multiplied by \(w_h(|e_j|)/(2mN^2)\), over j and
all pairs with histogram in \(\mathcal H\). Write all for no
histogram restriction. Then
\[
 |\mathcal A_{m,h}(\Lambda;\mathrm{all})|
 \ \le C(1+m/N)\,B_\Lambda m^2 \mathfrak g_N/\sqrt h.                          \tag{M1}
\]
For \(0<\sigma<\gamma<1/30,\ N^\sigma\le m\le N^\gamma\),
\(h=\lfloor N^\kappa\rfloor,\ 0<\kappa<\gamma\), the same holds
up to \(O_A(B_\Lambda N^{-A})\) for every fixed \(A>0\) for the **mixed** restriction
\[
 \mathcal H=\{1\le L<K_\gamma m/\log N,\quad L<2q/3+1\},             \tag{M2}
\]
for \(B_\Lambda\) at most polynomial in \(N\), using a sufficiently enlarged *fixed* \(K_\gamma\) for both the
ordinary and marked inequalities. Empty marked cases, e.g. \(h\ge m\),
are zero. In particular this is
\(O_\tau(B_\Lambda N^{-1/2+2\gamma-\kappa/2})\) in the stated range.

For example \(\Lambda\) may impose **any** one-to-one pairing
between the two columns, including \(l=k\) or \(l=c_j-k\).
For a union of t such offsets the bound is multiplied by t, still
vanishing for \(t\le N^\eta,\ \eta<1/2-2\gamma+\kappa/2\).
In contrast the all-ones matrix recovers the exact original weighted
sum, since each step \(U=\sum U_k\) and the uniform cyclic choice
then changes nothing. It is the disjoint sum of **N** permutations \(l=c-k\), and has norm
N, not 1. This is a genuine operator obstruction, not just
a count in the proof. If \(A_j v=(e_j^*U_k v)_k\) is the arrival
map, then
\(A_j^*({\bf1}{\bf1}^*)A_j=U^*P_jU\), an exact rank-one projection
of norm one. The Gram estimate alone therefore cannot bound the
unrestricted coherent coupling uniformly on all incoming vectors.
One must use phase information for the actual ordered return vectors.
The signed sum over the remaining offsets is **open**. Nor does
(M1) bound absolute \(D_h\)-bin variation, higher powers of \(D_h\),
the unweighted coherent sector or the plateau.

## M3. Literal first returns through arbitrary intervening times

Fix j, suppress j in the notation, set \(P=P_j,\ Q=I-P,\ F=QU\),
and write
\[
 b^k_r=e_j^* U_k F^{r-1}e_j,\qquad
 r^k_{n,c}=e_j^* U_k [u^{c-1}]((Q+uP)U)^{n-1}e_j
 \quad(1\le c\le n).
\]
The former is a first return of length r, the latter an ordered c-fold
return at n, each with **only the last** arrival projected. They are
defined as zero outside their positive ranges. From (R1),
\[
 \sum_k|b^k_r|^2\le\mathfrak g_N,\qquad
 \sum_{c,k}|r^k_{n,c}|^2\le\mathfrak g_N .                           \tag{M3}
\]
Indeed \(F\) is contractive; in the second inequality vector-valued
Parseval before the last multiplication uses unitarity at \(|u|=1\)
to give sum of squared coefficient-vector norms exactly 1.

Let \(t_a=[u^a]\operatorname{Tr}(((Q+uP)U)^m)\) and
\(t_{a;b}^\Lambda\) be the modified trace coefficient on the
higher-count shore, holding the other count b fixed. Mark the **second** of the consecutive projected arrivals at
the end of the rooted cycle. There are m choices of its labelled
time, and the 1/a is the prescribed average. The final length-r arc is
a first return with column l and the preceding \(a-1\) returns have
only the terminal column k specified. Therefore for \(a\ge2\)
\[
 t_{a;b}^\Lambda=\frac m a\sum_{r=1}^{m-1}
            \sum_{k,l} r^k_{m-r,a-1}\Lambda_{j,m,a,b,r}(k,l)b_r^l .
\]
This is cyclic counting of labelled words, not division by orbit
size; the identity also follows by multiplying scalar return series.
Cauchy in k,l using the matrix norm and Minkowski over r give
\[
 \left(\sum_{a\ge2}|(a/m)t_{a;b}^\Lambda|^2\right)^{1/2}
 \le\sum_{r<m}\left(\sum_{c,k}|r^k_{m-r,c}|^2\right)^{1/2}
                     \left(\sum_l|b_r^l|^2\right)^{1/2}
 \le B_\Lambda m\mathfrak g_N .
\]
Consequently \(\sum_{a>h}|t_{a;b}^\Lambda|\le B_\Lambda m^2\mathfrak g_N/\sqrt h\).

For the other shore, homogeneity and the same one-mark cyclic identity
give \(t_b=(m/b)\sum_k r^k_{m,b}\) for \(b\ge1\).
Vector Parseval followed by the full unit row \(e_j^*U\) gives
\(\sum_b|\sum_k r^k_{m,b}|^2\le1\), hence
\(\sum_{b\ge0}|t_b|\le N+Cm\), including the compressed zero count.
With no histogram cut the local weighted sum at j is
\(2\Re \sum_{a-b>h} w_h(a-b)t_{a;b}^\Lambda\overline{t_b}\).
Summing over j and using \(w_h/(2m)\le1/2\) proves (M1).
This estimate never takes absolute values of intermediate histories.

## M4. Why the mixed restriction is legitimate here

A projected restriction is **not** automatically bounded by the
unmodified discarded-sector errors. We verify the two source proofs
after pinning the selected label. Fix j and counts \(a>b,\ a-b>h\);
put \(s=a+b\). Choose their s time slots, forced to j. Every other
slot must have a label different from j. The selected incoming edges
are determined by the pin slots and one cyclic choice. They are
actual single steps. TRACE-728 Q1f gives \(U_k(x,y)/M(x,y)\) as the
sum of the two-position Fourier terms d with vertical index k.
Expanding the two selected steps, even using just
\(|\Lambda_{j,m,a,b,r}(k,l)|\le1\), has combined Fourier cost
\(B_\Lambda(\sum|d|)^2\le B_\Lambda N^2\). The replaced steps are now **bare** M
times linear modulation. Every such edge is incident to a pin.
Cyclic averaging costs at most one by the triangle inequality.
Work throughout with the unpinned histogram tags only; the fixed
pin contributes \(a-b-1\) to L and zero to q.

Here are the changes to the common combinatorics of the two proofs.
Use k₀ for ordinary mixed pairs, f for free singleton slots, E for
the unpinned defect rank, D for the unpinned exceptional slot count,
\(b_e\) for their blocks and \(p_e\) for the exceptional pure blocks.
Set
\[
 E'=E+s,\quad D'=D+s,\quad 2m=2k_0+f+D',\quad
 D'-2b_e=E'-p_e,\quad D'\le3E'-p_e,\quad L\le E'.
\]
The last inequality is the source rank support on the remaining
slots plus \(a-b-1\le s\). Pins are not free labels: the fixed s
slots earn \(N^{-s/2}\), not a new summed exceptional block.
Indeed in the pure saddle the free pure count is \(f+p_e\) and
mixed unpinned label count is \(k_0+b_e-p_e\), so subtracting m
from half the former plus all of the latter yields \(-E'/2\).
If all singletons are instead compressed into genuine powers, the
pre-contraction exponent is \(b_e-D'/2=-(E'-p_e)/2\).

* On every free or selected label the restriction \(x\ne j\)
  has Fourier norm at most 2 by \(1-\mathbf1_{x=j}\) and is applied
  only once per variable. This is within the existing exponential
  cost per affected slot. Untouched common corridors retain positive
  substochastic majorants, just with labels omitted. The pure and
  joint Hessian estimates are unchanged: fixed endpoints contribute
  diagonal incidences as before, and replacing a genuine step by
  bare M removes its perturbation in the same one-step plane formula.
  The linear modulations have no Hessian. The selected ordinary
  endpoints in TRACE-475 still have zero *bare* signed diagonal:
  each has one slot of either sign and all steps have the same
  bare quadratic part.
* On a compressed arc the internal singleton sums run over labels
  different from j, hence insert \(Q=I-P_j\) into the product.
  These powers are contractions. They retain the \(C^n/\sqrt N\)
  entry bound at length n by the open pure saddle with the same
  Fourier norm-2 restriction at each internal label (also with a
  modulated bare terminal step where needed). No selected virtual
  edge contains a pin, and no selected virtual edge ends at one.
  Thus the contraction at the chosen disjoint exclusive pairs
  in TRACE-469 uses ordinary contractions, with any neighboring
  modulated factors still bounded on their entries. On choosing
  the sign with fewer **exceptional plus pin** slots, at most
  \(D'/2\) compressed gaps are lost in either proof.
* In the source slot count, first choose the \(D'\) marked or
  exceptional slots and specify the pin subset within them. The
  unpinned weighted factorial count costs only \(C^D D!\).
  Thus the joint cost is \(\le(Cm)^{D'}\); in TRACE-475 do this
  after deleting singletons as there. This is the count of **all**
  possible pin locations, not a second factor after a separate
  pin count. The \(m^2/k_0\) rooting and the preloaded-gap count are
  unchanged since membership at the pinned slots is known before
  distributing singleton gaps. For \(k_0=0\) use the original labelled
  clocks without rooting.

For clarity, these modifications give the following bounds per j,a,b.
In TRACE-469 put \(\nu\) equal to the compressed exclusive matching
size and \(I=\max(E',E'-p_e+\nu)\). The same two estimates give
\(N^{-I/2}\); for \(k_0\ge14\),
\(2d\le D'+24\nu\) with d the number of missing edges. Thus
\(2(D'+d)\le30I\) as in that proof. For \(k_0\le13\) use the bounded
ordinary order count and pure contraction alone. The absolute high-L
histogram sum at threshold \(L_0=\lceil K_\gamma m/\log N\rceil\)
is bounded by
\[
     B_\Lambda N^2 C^{2m}\big((Cm)^{15}/\sqrt N\big)^{\max(L_0,s)}.
\]
Indeed on the full tag circles the f and ordinary-pair factors cost
at most \(C^{2m}\), and histogram Cauchy on the unpinned sites has
the same convergent Euler-product cost. With enlarged \(K_\gamma\)
this is \(B_\Lambda N^2 O(e^{-cm})\).

For the TRACE-475 cone, on its small unit tag circle \(c_0/m\),
preloading b₀ occupied eligible gaps gives for \(k_0\ge14\)
\(d-b_0\le D'/2+12\nu\). Thus the clock factor after summing
singletons is at most \(Cm(Cm)^{(3/2)D'+12\nu}\) and the power
gain is \(N^{-E'/2-\nu}\). At bounded \(k_0\) the pure saddle alone
gives the same bound without \(\nu\), since \(E'\ge s>0\).
On extraction \(q\le3(L-1)/2\le3(E+s)/2\); the cost \((C m)^q\)
therefore raises the E,s exponent only to \(6E+3s\), since \(D\le3E\).
Polynomially many count choices at a fixed rank are absorbed in the
bases and the high-tag Euler sum is finite. Thus the absolute cone
histogram sum costs at most
\[
 C B_\Lambda N^2 m \sum_{E,\nu\ge0}
       \big((Cm)^6/\sqrt N\big)^E
       \big((Cm)^3/\sqrt N\big)^s
       \big((Cm)^{12}/N\big)^\nu .
\]
In the stated range this is \(O_A(B_\Lambda N^{-A})\) for every fixed A
since \(s\ge h+1\), and so is the high-L bound since \(m\ge N^\sigma\).
Both survive the polynomial costs of summing j,a,b and the other
orientation. The union of the two cuts is controlled by their absolute
histogram sums, while \(L=0\) is absent at the mark. This proves (M2).
The contour estimates are used **only on these two discarded regions**,
not on the surviving signed bulk.
