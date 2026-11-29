# Level-rooted crowding from capped window counts and return moments

In the original even midpoint model at \(\tau=10^{-80}\) and
\(N=2u_{203}\), more than \(10.1\%\) of indexed levels have ten
successors within one mean spacing. In finite Haar CUE at the same
dimension, the probability for a uniformly indexed level is below
\(10^{-73}\). Twenty successors within two mean spacings give the
same \(10.1\%\) lower bound against Haar below \(10^{-242}\).
These are finite-level results, not a fixed-coupling limiting law.

## A general cap inequality

Let \(C_b\) count levels in a uniformly placed forward window of
unfolded length \(0<b<N\). Keep multiplicity and fix a cyclic index
ordering, so that \(G_k\) is the unfolded forward gap to the \(k\)-th
successor of a uniformly indexed level, for \(1\le k<N\).
Put \(A_k(b)=\mathbb E(1-G_k/b)_+\), a bounded continuous
function of the gap. Inside any window, the number of pairs of
indices \(k\) apart with both ends in the window in forward order
is \((C_b-k)_+\). Each such consecutive cyclic block is admitted for
a set of window origins of length \((b-G_k)_+\). Summing over the
\(N\) roots and dividing by the unfolded circumference \(N\) gives
\(\mathbb E(C_b-k)_+=b A_k(b)\). This also treats repeated phases
and blocks through the circle seam. Since \(\mathbb E C_b=b\), the
function \(f=\min(C_b,k)/k\) has mean \(p=(b/k)(1-A_k(b))\).

Let \(V=\rho^{-1}U^T\) for any unit scalar \(\rho\) and integer
\(T\ge1\). At the window midpoint use the folded angle
\(\phi=2\pi T(x+b/2)/N-\arg \rho\). Write \(z=\pi bT/N\).
For any positive integer \(m\), let \(w_m(x)=|1-e^{ix}|^{2m}\) and
\(F_{2m}(p)=\pi^{-1}\int_0^{\pi p}w_m(x)\,dx\). Then
\[
 F_{2m}(p)\le
 \frac bk\left(\|V-I\|_{2m,N}^{2m}+
                  \frac{m4^{m-1}}{3}\,z^2\right).
\]
Here \(\|X\|_{2m,N}^{2m}=N^{-1}\operatorname{Tr}(|X|^{2m})\).
Indeed \(0\le f\le1\); comparing it to the indicator of the
lowest-cost arc of equal mass minimizes its integral against \(w_m\),
as \(w_m\) increases with \(|\phi|\) on \([-\pi,\pi]\). Also \(f\le C_b/k\).
The Fourier coefficients of \(w_m\) are
\((-1)^j{2m\choose m+j}\), \(-m\le j\le m\).
Each noncentral harmonic of the window integral carries
\(\operatorname{sinc}(jz)\) by direct integration, and differs
from its unsmoothed counterpart by at most \(j^2z^2/6\).
The binomial second moment gives
\(\sum_{j>0} j^2{2m\choose m+j}=m4^{m-1}\).
Here we have used only \(|\operatorname{tr}_N V^j|\le1\).
For \(k=1\), \(f=\mathbf1_{C_b>0}\), so the same proof bounds voids.
At \(m=2\), \(F_4(p)=6p-8\sin(\pi p)/\pi+\sin(2\pi p)/\pi\).

## Sharpness with unrestricted spectra

For fixed integers \(k,m\ge1\), fixed \(b>0\), and any
\(0<p<\min(1,b/k)\), the cap inequality is sharp as
\(T/N	o0\) up to an error tending to zero. In each of \(T\)
equal return cells of length \(N/T\) in unfolded units, put an
odd number \(h\) of groups of \(k\) coincident levels at spacing
\(b\), symmetrically about the cell center; choose \(h\) such
that \(p_N=hbT/N	o p\). Their window-midpoint arcs tile the
central part of each folded cell. The remaining \(N-khT\)
levels can be placed at a cell center without changing the cap.
The capped density is exactly the indicator of the centered arc of
mass \(p_N\). The leftover levels contribute only in an arc of
folded radius \(\pi bT/N\), so their extra weighted cost is
\(O_b((bT/N)^{2m})\). Therefore the gap in the unsmoothed
moment inequality tends to zero, since the smoothing difference
is \(O((bT/N)^2)\). This also gives asymptotic saturation by
simple spectra if the coincident levels are separated by
sufficiently small distinct perturbations. It is a statement
about unrestricted unitary spectra, not about existence in the
literal kicked family.

## Finite Haar reference

In unfolded units the finite Haar \(U(N)\) factorial kernel is the
Gram kernel of \(v(x)=N^{-1/2}(e^{2\pi it_j x})_{j=0}^{N-1}\) with
\(t_j=(j+1/2)/N-1/2\).
[Bornemann, Forrester and Mays, eqs. (1.8), (3.6)](https://arxiv.org/pdf/1608.04638)
By stationarity, the expected number of unordered \(k\)-tuples of
successors in a forward span \(b\) at a uniformly indexed level
is \(1/k!\) times the integral of
\(\rho_{k+1}(0,x_1,\ldots,x_k)\) over \([0,b]^k\). This follows
by first integrating the root over \([0,N]\) and dividing by \(N\).
The expected number bounds the probability of \(G_k<b\).

Newton divided differences of \(v\) at \(0,x_1,\ldots,x_k\) extract
the squared Vandermonde from the Gram determinant. The norm of
the \(j\)-th divided difference is at most
\(\sup_x\|v^{(j)}(x)\|/j!\) by the simplex integral
[de Boor, eq. (52)](https://arxiv.org/pdf/math/0502036).
For vector-valued data this formula holds componentwise.
Convex midpoint quadrature on \([-1/2,1/2]\) bounds
\(\|v^{(j)}(x)\|^2\le\pi^{2j}/(2j+1)\).
Gram–Hadamard therefore gives an upper bound by the squared
Vandermonde times these factors. The integrated Vandermonde with
root zero is
\(k!b^{k(k+2)}\det[1/(i+j+3)]_{i,j=0}^{k-1}\);
expand both Vandermonde determinants and integrate the monomials.
The \(k!\) cancels the tuple conversion. The Cauchy determinant
formula now yields the particularly simple bound
\[
 \Pr_{\rm Haar}(G_k<b)\le
 \frac{b^{k(k+2)}\pi^{k(k+1)}}
 {(k!)^2\prod_{j=1}^k(2j+1)\prod_{0\le i,j<k}(i+j+3)}.
\]
Specifically, its squared Vandermonde numerator is
\(\prod_{j=1}^{k-1}(j!)^2\), cancelling all but the last factorial
from the derivative bound. The same inequality bounds \(A_k(b)\).

The same bound holds for Sine₂ at a typical level (under its Palm
law): replace \(v(x)\) by the vector \(t\mapsto e^{2\pi itx}\) in
\(L^2([-1/2,1/2])\), whose derivative bound is exact. The expectation
of capped uniform-origin counts gives the same \(A_k(b)\). One way
to see this in a stationary unit-intensity process is to count
ordered successor spans on the line, then integrate the allowed
origins per span. Campbell averaging converts the result per
unit length into the typical-level expectation. In particular,
\(A_k(b)=1-\mathbb E\min(C_b,k)/b\) is continuous along a weak
one-origin limit to Sine₂: the capped count is bounded and the
limiting process has almost surely no endpoint atoms. If a strict
separation from the displayed bound persisted along an unbounded
dimension sequence, it would obstruct that ordinary weak limit.
The finite certificates below do not establish such persistence.

## Numerical inputs and strict finite comparisons

The [Schatten-4 replay](../../computations/verification/fourth_return_replay.cjs)
and the proof below give normalized fourth chord bounds
\(d_4=0.18329,0.48099\) at \(2u_{203},8u_{201}\), respectively.
For \(b\le2\) the smoothing allowance is below \(10^{-12}\).
The first return at \(8u_{203}\) has angle below \(0.377622\) by
the [eightfold analysis](even_pell_eightfold_20261129.md).
The [literal grouped \(2u_{205}\) proof](even_pell_r205_grouped_return_20261129.md)
bounds its angle by \(0.56314\): the first-order path angle is below
\(0.02945\cdot18.4\), and the chord of the Duhamel error is below
\(0.02945^2\cdot49/2\), giving remaining angle below \(0.02126\)
by the cubic lower bound for sine. The first-harmonic smoothing
allowance is less than \(10^{-8}\).
The [rational replay](../../computations/verification/successor_crowding_rounding.py)
checks the literal caps and Haar upper bounds. It uses Machin's
\(\pi\) enclosure and the alternating polynomial for \(F_4\)
through degree eleven; for \(p\le1/3\) its terms decrease in
magnitude after the first nonzero term. The
[Lean arithmetic](../../formalization/Bgs/SuccessorCrowdingRounding.lean)
certifies selected terminal comparisons, not the spectral or
determinantal arguments.

| Literal dimension | Successors \(k\) | Span \(b\) | \(A_k(b)\) strictly above | Finite Haar \(\Pr(G_k<b)\) strictly below |
|---|---:|---:|---:|---:|
| \(2u_{203}\) | 6 | 1 | 0.402 | \(10^{-21}\) |
| \(2u_{203}\) | 8 | 1 | 0.248 | \(10^{-43}\) |
| \(2u_{203}\) | 10 | 1 | 0.101 | \(10^{-73}\) |
| \(2u_{203}\) | 11 | 1 | 0.030 | \(10^{-92}\) |
| \(2u_{203}\) | 20 | 2 | 0.101 | \(10^{-242}\) |
| \(8u_{201}\) | 3 | 1 | 0.248 | \(10^{-3}\) |
| \(8u_{201}\) | 4 | 1 | 0.055 | \(10^{-7}\) |
| \(8u_{201}\) | 8 | 2 | 0.055 | \(10^{-19}\) |
| \(8u_{203}\) | 8 | 2 | 0.11115 | \(6.74\cdot10^{-20}\) |
| \(2u_{205}\) | 6 | 2 | 0.03851 | \(6.06\cdot10^{-8}\) |

The literal lower bounds also hold for \(\Pr(G_k<b)\), as
\(0\le(1-G_k/b)_+\le\mathbf1_{\{G_k<b\}}\).
A uniformly indexed level is not a uniformly placed window;
clusters receive weight proportional to their population.
Separately, the fourth moment with \(k=1,b=1\) strengthens the
literal voids to \(>0.8572\) at \(2u_{203}\) and \(>0.68529\)
at \(8u_{201}\). None of these arguments identifies the limiting
process at the original fixed coupling.

## Computing the fourth return moment

The time-ordered return is the product of \(e^{itA_j}\) over \(0\le j<T\), where \(A_j=M^j A M^{-j}\). Use one block of length 10 and four of 99 at \(2u_{203}\), where \(T=406\), and one block of 24 and sixteen of 99 at \(8u_{201}\), where \(T=1608\). For one block of length \(L\), set \(X=\sum_{j<L}A_j\). Unitary Duhamel and telescoping in Schatten-4 bound the block chord by
\[
|t|\|X\|_{4,N}+\tfrac12 t^2\sum_{d=1}^{L-1}(L-d)\|[A_0,A_d]\|_{4,N}.
\]
The same bound applies to any contiguous block of length \(L\) by Egorov. Sum the block bounds by unitary telescoping to obtain the chord of \(V\).

Let \(c_w=a_w/4000\) be the 32 literal midpoint coefficients, with Gaussian integers \(a_w\), and put \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\). Use the ordinary integer midpoint multiplication law for Weyl elements, with phase \(e^{\pm\pi i\det(v,w)/N}\). Let \(Q_L\) be the formal convolution square of the block symbol interpreted as a Weyl sum, i.e. the expansion of \(X^2\) with every multiplication phase set to one. Center the times so \(|j|\le49\) in \(Q_L\) before interpreting it as a Weyl sum. This is a common conjugation by a power of \(M\). Two distinct integer output labels then differ by norm \(<80\cdot6^{49}<N\), using support radius \(<10\) and \(\|S^j\|\le\sqrt2(3+2\sqrt2)^{|j|}\). Thus distinct integer outputs give distinct labels modulo \(N\) and are normalized Hilbert–Schmidt orthogonal. The exact numerator \(E_L=4000^4\|Q_L\|_{2,N}^2\) is
\[
E_{10}=12513451637588968,\quad E_{24}=74013448213042992,\quad
E_{99}=1276609603142510292.
\]
To accumulate it, for each lag \(d\), each pair \(w,z\), and \(0\le i<L-d\), add \((2-\mathbf1_{d=0})a_w a_z\) at the integer output \(S^i(w+S^d z)\), then sum the squared moduli. Sharding by \(x^2-2y^2\) gives the replay below. An independent in-memory replay grouped the nonzero outputs by their exact \(\lambda^\mathbb Z\) orbit for \(\lambda=3+2\sqrt2\), represented by points with expanding embedding of absolute value in \([1,\lambda)\); range accumulation of the powers of \(\lambda\) reproduced all three energies.

For each \(w,z,d\), use the determinant \(D=\det(w,S^d z)\). With \(D_1=\operatorname{dist}(D,N\mathbb Z)\) and \(D_2=\operatorname{dist}(D,2N\mathbb Z)\), the scalar commutator magnitude is at most \(\min(2,44D_1/(7N))\). Symmetrizing \(X^2\)'s terms gives the phase error factor \(2|\cos(\pi D/N)-1|\le\min(4,10D_2^2/N^2)\). The ordinary commutator budget \(J_L\) sums the first factor times \(|c_wc_z|\,(L-d)\) over \(d\ge1\). The phase error budget \(H_L\) sums the second with the same weights and also \(d=0\) with weight \(L\), which safely overbounds the same-time terms. Then
\[
\|X\|_{4,N}^2=\|X^2\|_{2,N}\le \sqrt{E_L}/4000^2+H_L.
\]
Round each scalar factor up on the \(10^{-9}\) grid and each \(|a_w|\) up to an integer. In units of \(1/(10^9 4000^2)\), the rational upper budgets are

| Dimension | Length | \(J_L\) numerator | \(H_L\) numerator |
| --- | ---: | ---: | ---: |
| \(2u_{203}\) | 10 | 954682020 | 969129220 |
| \(2u_{203}\) | 99 | 11582673600412080 | 950094909590284 |
| \(8u_{201}\) | 24 | 5855395936 | 5890069216 |
| \(8u_{201}\) | 99 | 16877145439722144 | 2017088124926540 |

The resulting exact upper chord enclosures, rounded upward, are \(0.183282567410\) and \(0.480987379095\). The final comparisons use the more generous \(0.18329\) and \(0.48099\).

## Structural refinements of the cap

Use the same normalized uniform-origin measure, folded midpoint angle
\(\phi\), window count \(C=C_b\), and increasing folded-angle weight
\(w(\phi)=|1-e^{i\phi}|^{2m}\) as in the capped-return argument. Write
\(F(p)=\pi^{-1}\int_0^{\pi p}w(\theta)\,d\theta\).
Let \(p=\mathbb E\min(C,k)/k=(b/k)(1-A_k(b))\) and let \(I\)
be the indicator of the centered folded sublevel arc of mass \(p\).
All comparisons below concern the **exact smoothed** spectral weighted
count \(\mathcal W=(1/k)\mathbb E(Cw)\), rather than its upper envelope
obtained from the return moment. The earlier smoothing bound still
applies to that envelope.

### Exact deficit and stability

Set \(f=\min(C,k)/k\) and \(c=w(\pi p)\).
Because \(\mathbb E(f-I)=0\), and because \(f-I\) has the same sign as
\(w-c\) on each side of the threshold,
\[
 \mathcal W-F(p)
   =\mathbb E\bigl(|f-I|\,|w-c|\bigr)
       +\frac1k\mathbb E\bigl((C-k)_+w\bigr).
\]
Thus if \(\Delta=\mathcal W-F(p)\), then for all \(\eta>0\),
\[
 \mathbb E|f-I|\le \Pr(|w-c|\le\eta)+\Delta/\eta.
\]
For \(0<p<1\), sufficiently small \(\eta\) gives
\(\Pr(|w-c|\le\eta)\le4\eta/(\pi w'(\pi p))\), by the inverse-function
bound on the two symmetric arcs. Optimizing \(\eta\) proves
\(\mathbb E|f-I|\le4\sqrt{\Delta/(\pi w'(\pi p))}\) for sufficiently
small \(\Delta\), uniformly when \(p\) lies in a fixed compact subset
of \((0,1)\). Further, for \(0<a\le\pi\),
\[
 \mathbb E((C-k)_+\mathbf1_{\{|\phi|\ge a\}})
   \le k\Delta/w(a).
\]
This explains the structure required for near saturation: within the
folded arc the cap is almost full, and excess population is restricted
near the folded center. It does not say the actual kicked spectrum
saturates the estimate.

### The finite overflow term

Assume a deterministic cap \(C\le K\) with \(K>k\), using \(K=N\)
if no stronger information is available. The overflow density
\(h=(C-k)_+/(K-k)\) is in \([0,1]\), with mean
\(q=(b-kp)/(K-k)\). Apply the same sublevel comparison to \(h\):
\[
 F(p)+\frac{K-k}{k}F(q)\le\mathcal W.
\]
Because \(F(q)>0\) for \(q>0\), the original one-cap inequality is
strict at any finite \(K\) whenever \(b>kp\). If \(b=kp\),
equality requires \(C=k I\) almost everywhere (for \(0<p<1\)).
More generally, \(\mathbb E(Cw)\ge\sum_{j=1}^K F(\Pr(C\ge j))\)
by applying the same comparison to each of the finitely many layers
\(\mathbf1_{\{C\ge j\}}\). This last statement is a majorization
constraint on the entire count distribution. The cap inequality
and its analytic stability are independent of any map-specific
return estimates; they are not a fixed-coupling universality result.

The [formal module](../../formalization/Bgs/CapSublevelPrinciple.lean) proves the weighted-sublevel comparison for an
arbitrary positive linear functional on a prescribed subspace of
real functions, assuming the relevant products belong to that
subspace. It intentionally leaves the folded-angle identity,
integrability on the circle and the inverse-function estimate to
the analytic proof. The [exact synthetic replay](../../computations/verification/capped_return_refinements_replay.py)
checks the identity and inequalities on finite weighted samples.

The finite-cap refinement can be used even without a hard bound.
Replace \(C\) by \(\min(C,K)\) only in the overflow term and put
\(r_K=\mathbb E(C-K)_+\). The same proof gives
\[
 F(p)+\frac{K-k}{k}
       F\!\left(\frac{b-kp-r_K}{K-k}\right)
 \le\mathcal W.
\]
A known upper bound on \(r_K\) can replace it, taking the nonnegative
part of the resulting argument because \(F\) is increasing. For
example \(r_K\le\mathbb E C^2/(4K)\) follows from
\((C-2K)^2\ge0\) on \(C>K\). This version makes clear exactly what
extra information on local counts improves the return comparison.
