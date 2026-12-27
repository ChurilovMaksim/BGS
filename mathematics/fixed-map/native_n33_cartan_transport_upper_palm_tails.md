# Actual Cartan transport, coverage and upper length-biased Palm gap tails at N=41^33

**Registry:** BGS-TRACE-1600.


**Status.** The conclusions below concern the actual, unchanged zero-character \(U=e^{iN10^{-80}A_N}M_N\) at the literal dimension \(N=41^{33}\). They are upper rather than lower bounds for the native long-gap tail, at every radius simultaneously, and do not infer an infinite fixed-coupling subsequence. In particular they neither prove asymptotic (V), nor suppress the known abundant short gaps at this same dimension. The arithmetic hard-band and two-gauge input is the repository's previously registered TRACE-813/825, not a new long-clock evaluation. A lone recurrence of \(U^T\) does **not** give these bounds: it can place every label on just one tooth of the comb.

## 1. Recover the one-step, digit-sensitive transport from the two-gauge proof

Let \(T=5N/41\), \(D=N/T=41/5\); let \(\mu\) be the actual normalized eigenphase measure in unfolded units on the circle of length \(N\), and \(\mu_0\) that of the native bare \(M_N\), with all multiplicities retained and the **same angular origin**. Use arc distance in unfolded units for \(W_1\). Then

\[
                           W_1(\mu,\mu_0)<0.355.                 \tag{1}
\]

This statement is about the full angle law, not its folded / demodulated return law. Here are the precise inputs at the reference revision `7ce945e5` in `ChurilovMaksim/BGS`:

* `mathematics/fixed-map/physical_native_41_n33_full_M_orbit_local_trace.md` (TRACE-813), §§5.1–5.3, 6, 9. The original physical-to-static comparison is a normalized *one-step nuclear* bound up to unitary conjugations, not merely a trace estimate at the first return. The midpoint changes one common unitary gauge. Subsequent static changes are actual Hermitian gauge conjugacies or Hermitian differences estimated in normalized nuclear norm before Duhamel; each incurs a factor \(m/T\) at physical clock \(m\).
* `mathematics/fixed-map/physical_native_41_n33_first_period_hard_band_antecedent.md`, §§B–C, and `physical_native_41_n33_full_first_period_two_energy_gauges.md` (TRACE-825), §§1–3,5. Setting \(m=1\) in the matrix comparisons underlying the total old hard \(J=200\) tolerance, their normalized nuclear one-step cost is at most \((a_{\rm old}+e_{\rm old}(q))/T\) up to conjugacy, with \(a_{\rm old}+\mathbb E_q e_{\rm old}(q)<0.006804\). This uses the antecedent's individual one-step / elapsed-time estimates, **not** the logically invalid inference from a small trace difference at \(m=T\). The Hermitian comparator is the full \(H_q=D_q+V'_q+E'_q\) where \(D_q=2\pi R_q\), \(M_N=\mu_qe^{iD_q/T}\), \(\|E'_q\|_{2,\rm norm}<.0091\). The physical scalar \(\mu_q\) must not be discarded. After the same two Hermitian unitary gauge conjugations, \(H_q\) has the form
  \[
   D_q + S_q + E''_q + R_q^{\rm err},\qquad
   \|S_q\|_{2,\rm norm}^2<2(.021381),\quad
   \|E''_q\|_{2,\rm norm}<.0091,\quad
   \|R_q^{\rm err}\|_{1,\rm norm}<.037449+.007438+e_{\rm new}(q),
  \]
  where \(S_q=V_0+B'_{\le3,q}\) (opening is an HS contraction by orthogonal bare blocks), and \(\mathbb E_q e_{\rm new}(q)<1.15\,10^{-25}\). These are separate pre-exponent matrix estimates, not the subsequent positive real-part bound on the return trace.

For clarity, if unitaries differ by normalized nuclear norm \(\delta\), their angular-measure \(W_1\) in **radians** is at most \((\pi/2)\delta\): use the principal-log path, whose normalized nuclear generator has that bound, and integrate the sum of absolute phase velocities, bounded by the nuclear norm by pinching (multiplicities allowed). For the Hermitian matrices \(D_q+H_t\) on the straight segment \(H_t=t(S_q+E''_q+R_q^{\rm err})\), the real ordered eigenvalues have total normalized variation at most \(\|S_q+E''_q+R_q^{\rm err}\|_{1,\rm norm}\) by the same Hermitian pinching argument. Exponentiating after dividing by \(T\) and multiplying by \(\mu_q\) gives angular \(W_1\) no larger than this latter bound divided by \(T\). No awkward cut or congruence of the ordered eigenvalues is required because a coupling of their exponents suffices. Apply the two estimates at the **same** seam minimizing the positive sum \((\pi/2)e_{\rm old}(q)+e_{\rm new}(q)\). Combining, and passing to unfolded units, gives
\[
 W_1 <\frac{D}{2\pi}\left[\frac\pi2(.006804)+\sqrt{.042762}+.0091+.037449+.007438+1.15\,10^{-25}\right]<.355.
\]
For strict arithmetic guards use \(3.14159<\pi<22/7\) and \(\sqrt{.042762}<.207\); the final inequality remains strict. All estimates are for the unweighted measures; gauge changes do not tilt them.

## 2. A sharp cell inequality for coverage from transport to a lattice component

In the split bare metaplectic representation at \(p=41\), every primitive coordinate cycle has full length \(T\), and there are \(\varphi(41^{33})/T=8\) such cycles. Indeed conjugacy into the split diagonal torus makes \(M_N\) a common scalar times permutation by the Cartan unit; each such cycle therefore supplies all \(T\) roots once. See `physical_native_41_n33_full_four_clock_form_factor.md`, §2 for the complete eigenspace multiplicities including the shorter cycles. In particular \(\mu_0\) dominates **eight copies of the equally spaced teeth** \(t_k=t_0+kD\) with weight \(1/N\) per copy. The other eigenvalues only increase positive tests.

Write \(X=\operatorname{supp}\mu\), let \(g_j\) be its true consecutive labelled positive or zero gaps, and \(h(x)=\operatorname{dist}(x,X)\). This nonnegative 1-Lipschitz function vanishes on the target spectrum; using any coupling or Kantorovich's basic Lipschitz bound gives
\[
 W_1(\mu,\mu_0)\ge\int h\,d\mu_0\ge\frac8N\sum_{k=0}^{T-1}h(t_k).
\]
On a gap of length \(g\), \(h\) is the triangle \((a-|x-c|)_+\) centered at its midpoint, \(a=g/2\). For any phase offset \(c\), with \(r=a\bmod D\) in \([0,D)\), its lattice sum satisfies
\[
 \sum_{k\in\mathbb Z}(a-|c-kD|)_+
   \ \ge\ \frac{a^2-\operatorname{dist}(a,D\mathbb Z)^2}{D}
   \ \ge\ \frac{(g^2-D^2)_+}{4D}.                                \tag{2}
\]
Proof: the triangle is the convolution of two interval indicators of length \(a\). Periodize each on a period of length \(D\): the periodization is \(m+1_E\), where \(a=mD+r\) and \(E\) has length \(r\). The periodic convolution at \(c\) is \(m^2D+2mr+|E\cap(c-E)|\), at least \(m^2D+2mr+(2r-D)_+\), exactly the first right side of (2). The bound is attained for some offsets. One may lift each gap separately: even the unique possible gap of full circumference contributes its periodic triangle correctly, with matching zeros at the seam. Distinct gaps have disjoint triangle interiors. Thus
\[
 \boxed{\quad N^{-1}\sum_j(g_j^2-D^2)_+\le (4D/8)W_1(\mu,\mu_0)<1.4555.\quad}       \tag{3}
\]
In particular the literal Palm second moment is \(<D^2+1.4555=68.6955\). More usefully for *any* \(L\ge D\), by maximizing \((g-L)/(g^2-D^2)\) over \(g>L\),
\[
 \boxed{\Pr_{\rm unif\,origin}\{\xi((0,L))=0\}=N^{-1}\sum_j(g_j-L)_+
   <\frac{1.4555}{2(L+\sqrt{L^2-D^2})}.}                         \tag{4}
\]
At \(L=D\) take the supremum by continuity. In particular the length-8.2 void fraction is \(<0.08875\); at length 16.4 it is \(<0.024\) and at length 100 it is \(<0.00365\). Formula (4) gives an actual upper complementary to previously certified lower void fractions at lengths 2 and 6.5 (TRACE-1131). The upper bound does not indicate Sine statistics; e.g., the exact bare comb itself has (V) but is not Sine.

The general implication behind (2)–(4) needs only a uniformly spaced positive-multiplicity component of a reference weighted spectrum on the same circle and its **unfolded** transport cost to the true pins. It does not survive replacement of (1) by a small mean distance of true labels to the *nearest* tooth, since the latter allows omission of arbitrarily many teeth. Conversely, an upper bound on the mean distance **from the teeth to true labels**, not requiring an injective match, already suffices. For fixed coupling and unbounded \(n\) this oriented distance is not known to be bounded or even tight; TRACE-1064 in particular prevents inferring it from a natural 41-adic lower-level compression. No finite computation substitutes for this missing assertion.

## 3. Stronger true upper tail from the independent regular onsite comparison

The preceding estimates use only the older J200 norm gauges. A sharper *independent* onsite comparison is available in `mathematics/fixed-map/native_n33_independent_geometric_sign.md`, Part I, “Common-seam transport” (same reference revision). It constructs a **single** matching from the bare teeth \(y_i\) to the onsite regular spectrum \(z_i\), then to the true native phases \(x_i\). With unfolded absolute displacements \(a_i\) on the first leg and \(b_i\) on the second, the already guarded bounds are
\[
        N^{-1}\sum a_i^2<(.233)^2,\qquad N^{-1}\sum b_i<.01614.    \tag{5}
\]
They use TRACE-834's actual J100 common-seam matrix comparisons and onsite diagonal norm computations. Thus (1) even holds with \(.24914\); independently of the older two-gauge constants, the gap-square excess in (3) is \(<1.021474\). The two unequal norms in (5) give substantially more tail information than this last bound.

The first RHS of (2) is the explicit polygonal function
\[
 \Phi_D(g)=\max_{m\in\mathbb Z_{\ge0}}(m g-m^2D).
\]
For any \(L\ge D\), put \(k=\lfloor L/D\rfloor\) and \(c_D(L)=((2k+1)D-L)/(k(k+1)D)\). Then \((g-L)_+\le c_D(L)\Phi_D(g)\) with the best constant for this pointwise inequality. On each segment where \(\Phi_D=m(g-mD)>0\), the derivative of \((g-L)/\Phi_D(g)\) has the sign of \(L-mD\); hence the maximum is at \(g=(2k+1)D\), including the adjoining plateau when \(L/D\) is an integer. In particular \(c_D(D)=1\), not 2. Integrating \(h(t_k)\) as in §2 already gives \(H_N(L)<c_D(L)(.24914)/8\), and in particular \(H_N(8.2)<.0311425\).

For \(r>0\), apply precisely the same argument to \((h-r)_+\). On an original gap it is the tent of width \((g-2r)_+\). On every bare label the matching gives \((h(y_i)-r)_+\le b_i+(a_i-r)_+\le b_i+a_i^2/(4r)\). Thus, jointly for all \(0<2r\le L-D\),
\[
 H_N(L)<\frac{c_D(L-2r)}8\left(.01614+\frac{.233^2}{4r}\right). \tag{6}
\]
Using fixed rationals in (6) (no numerical optimization assumption), genuine uniformly translated void fractions are

| unfolded length | test r | upper fraction |
| --: | --: | --: |
| 8.2 | untreated | .031143 |
| 9 | 0.4 | .00626 |
| 10 | 0.9 | .00391 |
| 16.4 | 1.8 | .00215 |
| 100 | 5.6 | .000215 |

Upper bounds are finite statements for \(41^{33}\). Taken with TRACE-1131's native lower bound \(H_N(2)>.57880863\), they locate the actual transition from common short holes to rare long holes. A uniformly valid positive-radius certificate is stronger than a single value; asymptotically (6) would imply (V) if the oriented reference-to-spectrum cost (or a suitable tight transport) were controlled on the remaining tower, a still unproved statement.


## Actual finite Palm second moment

The refined J100 transport bound gives \(N^{-1}\sum(g^2-D^2)_+<1.021474\), where \(D=41/5\). Using \(g^2\le Dg+(g^2-D^2)_+\) and the exact unit Palm mean of gaps gives \(\mathbb E g^2<9.221474\). Conversely TRACE-1131(2) gives \(H(t)\ge (A-t/D)_+\), with \(A=87701/106600\) and strictness on a nonempty interval. The identity \(\mathbb E g^2=2\int_0^\infty H(t)dt\) gives \(\mathbb E g^2>D A^2>5.55019\). Both estimates are solely for literal dimension \(41^{33}\).
