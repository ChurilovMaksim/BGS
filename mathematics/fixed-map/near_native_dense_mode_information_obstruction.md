# Sharp near-native information obstruction on the dense carry complement

**Registry:** BGS-TRACE-1887. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


This is a rigorously defined **nonnative scalar-array comparison**, starting from the actual physical sector amplitudes themselves. It does not modify or reproduce the physical kick or construct a replacement quantum dynamics. It is an obstruction to deriving the pinned form factor from all-twist statistical control, positive pressure weights and the existing sub-full-entropy signed carry deletions alone. The examples below preserve far more literal data than a synthetic positive Fourier spike, and the instability occurs on precisely the generic dense complement. They do not prove any lower or upper bound for the actual unmarked residual beyond the existing native theorems.

## 1. Exact native interface and the sub-full-entropy condition

At \(N=41^n,\tau=10^{-80}\), use the original \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(G=G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), \(D=|G|\asymp e^{Hm}\), \(H=\log(3+2\sqrt2)\), on a fixed macroscopic band \(a_0N\le m\le5N\). Write \(\beta(x)=\beta_{N,m}(x)\) for the actual rooted amplitude (consistent with the ordinary full invariant-character convention). Put
\[
  p(\chi)=\sum_{x\in G}\beta(x)\overline{\chi(x)},\quad
  F(\chi)=|p(\chi)|^2,\quad
  C(a)=\sum_{x\in G}\beta(x+a)\overline{\beta(x)},\quad
  W(a)=\sum_x|\beta(x+a)\beta(x)|.
\]
The exact native facts used are: \(|p|\le N\) on the **full** \(\widehat G\), \(p(1)=\operatorname{Tr}U_N^m\) up to its harmless common scalar, \(\sum|\beta|^2=1+O(e^{-c m})\), cyclic equality under \(L\) in the true rooted convention, and two-sided pressure estimates
\[
 c e^{-(H+\kappa)m/2}\le |\beta(x)|\le C e^{-(H-\kappa)m/2},
        \qquad \kappa=3\cdot10^{10}\tau.                              \tag{1}
\]
The W6 ground amplitudes satisfy the same modulus bounds, with the established exponentially small relative remainder. These are TRACE1208/1249/1312 and the native topological entropy/pressure refinement; the proof uses the actual nonzero pressure modulus, not replacement by constant modulus.

For \(S\subset G\), denote its coverage \(\theta(S)=|S|/D\). We use **sub-full-entropy** to mean \(\theta(S)\) decays faster than any power of \(N^{-1}\), whenever that stronger decay is required. There is no assumption on the actual signs in \(S\). The previous native clustered masks with every fixed active fraction \(e<1\) and either \(q=m/O(\log N\log\log N)\) or \(q=m/O(\log N)\) have \(\theta(S)\le e^{-H(1-e)m+o(m)}\), by exact centered language entropy and the certificate count. The complete long-run patterns in TRACE1881 and its weighted local Gibbs companion also have a small coverage independent of the quantum amplitudes: fix \(L_N=\lceil C_0\log(2N)\rceil\), let \(B(a)\) be the total recorded length of maximal cyclic zero runs of length \(\ge L_N\), and set \(S_T=\{a\ne0:B(a)\ge T\}\). Then for sufficiently large fixed \(C_0\),
\[
                  \theta(S_T)\le C e^{-HT/2}.                         \tag{2}
\]
Indeed a nonzero offset has a nonzero digit somewhere, and the recorded exact maximal runs are disjoint. A certificate with \(q\ge1\) runs and total length \(B\) leaves \(m-B\) unrestricted active edges in at most \(q\) complementary intervals. The true sharp native language bound including seam words is \(C^q e^{H(m-B)}\) here. There are no more than \(m^{2q}\) choices of the starts and lengths, and \(B\ge\max(T,qL_N)\). Dividing by \(D\) and splitting \(e^{-HB}\le e^{-HT/2}e^{-HqL_N/2}\) proves (2) by a geometric series after choosing \(C_0\) large. This is a positive label count; no signed union inference. In particular \(T=\log^2 N\) gives superpolynomial small coverage, and the entire union of directions with **any** \(L_N\)-blank has vanishing coverage (take \(T=L_N\)). Arithmetic low-conductor/sparse-polynomial libraries with a proven sub-full-entropy count also fall in this class; no claim of covering a previously evaluated high-density signed mask is made.

## 2. Optimal and exact one-frequency surgery

For any desired complex \(q_m\) with \(|q_m|\le N\), define comparison amplitudes
\[
 \beta^{\rm add}(x)=\beta(x)+z/D,\qquad z=q_m-p(1).
\]
This construction is unique if all Fourier amplitudes except the trivial one must stay exactly fixed. Finite character orthogonality gives
\[
 p^{\rm add}(\chi)=p(\chi)+z1_{\chi=1},
 \qquad C^{\rm add}(a)-C(a)=\frac{\Delta}{D}
 \quad\text{for every }a\in G,\quad
 \Delta=|q_m|^2-|p(1)|^2.                                             \tag{3}
\]
Thus all nonpin traces (including their complex phases in the same character convention) and the precise cap \(|p^{\rm add}|\le N\) are preserved **exactly**. Positivity on the dual group and the full exact finite Fourier identity still hold. Cyclic root equality remains exact, with the unchanged native torus \(G,L\). Formula (1) shows uniformly
\[
 \left|\frac{\beta^{\rm add}(x)}{\beta(x)}-1\right|
   \le \epsilon_m:=C N e^{-(H-\kappa)m/2}.
\]
In particular every \(W(a)\) and every individual absolute pair modulus changes by relative error at most \(2\epsilon_m+\epsilon_m^2\); the native diagonal changes by the exact value \(\Delta/D\), and multiplicative Hellinger upper/lower bounds persist with a factor \(1+O(\epsilon_m)\) (with unchanged constants only if the original estimate provides sufficient slack). This does **not** preserve the exact prescribed quantum phase, orbit action, or sharper exact amplitude formula whose relative accuracy might exceed this error.

For every set \(S\) and every unit-bounded complex mask supported on it (including arbitrary mark choices by displacement), the change of its subtotal in (3) is at most \(|\Delta|\theta(S)\le N^2\theta(S)\). The same bound is exactly the change measured in after-root \(\ell^1(S)\); the global \(\ell^2\) change is \(|\Delta|/\sqrt D\). This preserves all previously established clustered \(\ell^1\) bounds with a strictly positive entropy gap (possibly decrease their exponential constants), the selected squared-energy estimates up to the displayed exponentially small additive error, and all length-triggered pattern bounds up to \(CN^2 e^{-HT/2}\) for \(T>0\). In particular all these pattern tails remain superpolynomial at \(T=\log^2 N\), and exponentially small at every fixed extensive \(T=\theta m>0\). A fixed polynomial mask budget is harmless. Uniform pointwise signed bounds for the original correlations also persist to exponentially close accuracy. A unit-bounded test supported on a positive fraction of the full group need not be stable, and the generic complement of the deleted masks is just such a test.

On any dual subset \(E\) the change of the normalized \(k\)-th nonnegative intensity moment, \(k\ge1\) fixed, is zero if \(1\notin E\) and otherwise at most \(N^{2k}/|E|\) (here normalized means average over the subset). Every full dual moment of fixed degree and every conditional moment over exponentially many twists therefore remains exponentially close, independently of conditional coset or position. The exact action at every **nontrivial** twist is unaltered here. This is stronger at the scalar-data level than merely preserving weak averages. Nevertheless scalar arrays are not a band-holonomy cocycle, so this is not a comparison of the actual operators.

The perturbation scale is **optimal** for any root array changing the pin by \(z\): Cauchy gives \(\left|\sum_x u(x)\right|\le\sqrt D\|u\|_2\), so \(\|u\|_2\ge |z|/\sqrt D\); equality holds for the constant perturbation above. Likewise any intensity Fourier array changing the pin value by \(\Delta\) must have coefficient difference of \(\ell^2\) norm at least \(|\Delta|/\sqrt D\), with equality in (3). No better global \(\ell^2\) precision than these exponentially tiny scales can distinguish such modifications merely by accuracy bounds.

## 3. Keeping the genuine imprimitive amplitudes fixed as well

Let \(P\subset G\) be the roots of least period \(m\), \(I=G\setminus P\), \(D_p=|P|\gg D,\ i=|I|\le C m e^{Hm/2}=O(m\sqrt D)\). Set \(u=z\,1_P/D_p\) instead of \(z/D\); it changes the pin to the same \(q_m\) but now keeps every actual imprimitive amplitude unchanged. Both modifications are cyclically invariant, and the primitive amplitudes still have the same relative-error bound as above. For \(\chi\ne1\),
\[
 |\widehat u(\chi)|\le |z| i/D_p,
\]
because \(1_P=1-1_I\) and the full character sum is zero. This change is exponentially small, not zero. The literal cap becomes \(N+O(Nm/\sqrt D)=N+o(1)\). Exact cap N can, alternatively, be enforced by an overall exponential rescaling (then imprimitive amplitudes are no longer literally unchanged). The comparison of all-root and distinct-primitive-correlations below uses instead the unchanged-imprimitive variant.

Put \(u_0=z/D\) constant and \(v=u-u_0\). Then \(\sum v=0\),
\[
  \|v\|_2^2= |z|^2 i/(D D_p),\qquad \|v\|_1=2|z|i/D.                  \tag{4}
\]
With unnormalized root convolution, \(\|g*\widetilde h\|_2\le\|\mathcal Fh\|_\infty\|g\|_2\), where \(\widetilde h(x)=\overline{h(-x)}\) and the unnormalized root Fourier transform is \(\mathcal Fh\). Cross convolutions with the constant \(u_0\) and zero-sum \(v\) vanish. The difference between the correlations of \(\beta+u\) and \(\beta+u_0\) is therefore the two cross convolutions involving \(v,\beta\) and \(v*\widetilde v\). Cauchy over \(D\) offsets, the true full cap, and (4) yield the **global** bound
\[
 \|(C[\beta+u]-C[\beta])-\Delta/D\|_1
   \le\sqrt D(2N+\|v\|_1)\|v\|_2
   \le {\rm poly}(N,m)e^{-Hm/4}.                                     \tag{5}
\]
Thus it differs by exponentially small \(\ell^1\) from the exact constant-mode edit even across the entire dense complement. This avoids paying the full number of labels for any per-root correction.

The same argument takes primitive base amplitudes \(\beta 1_P\), whose Fourier cap is at most \(N+C\), since the previously proved imprimitive absolute amplitude total is \(O(1)\). It also applies directly to the true ground scalars on primitive roots: the **unrestricted** ground Fourier cap differs from the native cap by only an exponential correction (multiply their relative error by the full-root \(\ell^1\) bound as in TRACE1881 §4), and the restricted primitive cap is \(N+C\) as above. Thus with \(p^p(1)=\sum_P\beta(x)\), the constant in (5) for primitive-only correlations is \(\Delta_p=|p^p(1)+z|^2-|p^p(1)|^2\). For the nonzero displacement C^p of distinct primitive geometric orbits, the excluded same-orbit roots have cyclic product equal to \(|\beta(x)|^2\); after the comparison their total change has absolute mass at most
\[
 (m-1)\sum_{x\in P}\big(2|z||\beta(x)|/D_p+|z|^2/D_p^2\big)
           \le {\rm poly}(N,m)D^{-1/2},
\]
using Cauchy and the bounded root \(\ell^2\) weight. It follows that (5), restricted to \(a\ne0\), holds also for the distinct-primitive-ground correlations, with \(\Delta_p\) in place of \(\Delta\). The scalar on repeated roots of the period \(m\) array remains precisely unchanged. We do not impose cross-period repeat identities on the modified primitive phases, which is an exact additional native dynamical constraint.

## 4. Alternative comparison preserving every true positive modulus EXACTLY

Here we preserve the true moduli and cyclic rerooting, including unmodified imprimitive endpoints, rather than all nontrivial traces exactly. No assumption whatsoever on second-harmonic dephasing is needed. Use the same primitive set \(P\), write \(b(x)=\beta(x)\), set \(D_p=|P|\), and choose \(s\in\mathbb C\). On \(P\) define the real phase
\[
       f_x(s)=\frac{2\Im(s\overline{b(x)})}{D_p|b(x)|^2},
       \qquad b_s(x)=b(x)e^{if_x(s)},
\]
and on \(I\) keep \(b_s=b\). The phases are well-defined since (1) gives a positive modulus floor. Exact pointwise modulus and all positive pair overlap data \(W\) are now identical, not relatively close. Cyclic equality persists, including same-geometric-orbit weights; ordered same-orbit phases still cancel exactly, with no error. The elementary estimate \(|e^{i\theta}-1|\le|\theta|\) gives
\[
 |b_s(x)-b(x)|\le2|s|/D_p,\quad
 \|b_s-b\|_2\le2|s|/\sqrt{D_p},\quad
 \|b_s-b\|_1\le2|s|.                                                  \tag{6}
\]
In particular the unnormalized Fourier amplitude cap is \(N+2|s|\), and the root intensity cap is \((N+2|s|)^2\); for \(s=O(\sqrt N)\) these are asymptotic caps \(1+o(1)\) times the true native bounds, **not an exact cap N**. This distinction from §2 is necessary. For roots already restricted to the primitive sector use \(N+C\) before the perturbation.

Writing \(u=b_s-b\), convolution and Plancherel show for every displacement subset \(S\)
\[
 \|C[b_s]-C[b]\|_2
       \le (2N+2|s|)\|u\|_2,\qquad
 \|(C[b_s]-C[b])|_S\|_1
       \le C(N+|s|)|s|\sqrt{|S|/D}.                                  \tag{7}
\]
For \(S\) not containing zero, the same bound holds for distinct-primitive-ground correlations (replace \(N\) by \(N+C\) for the primitive Fourier cap, and use that the same-orbit weighted products are exactly unchanged). If using ground rather than full native amplitude as \(b\), its exact norm and pressure data are used and its cap is \(N+O(e^{-c m})\). Thus (7) holds in precisely the same asymptotic form.

In particular **every** fixed \(e<1\) in the grouped carry families remains exponentially stable; there is no tiny loss in the allowable entropy fraction from using \(\sup|\beta|\) instead of the uniform estimate (6). Every signed long-run pattern \(B(a)\ge T\) changes by at most \(C(N+|s|)|s|e^{-HT/4}\) using (2). That is again superpolynomial at \(T=\log^2N\) and exponential at extensive \(T>0\). Fixed higher Fourier intensity moments on the full dual group remain exponentially close: \(\|F[b_s]-F[b]\|_{L^2(\widehat G)}=\|C[b_s]-C[b]\|_2\), and for its \(k\)-th powers use \(k\max(|p|,|p_s|)^{2(k-1)}\) times this bound. The same holds for conditional intensity moments on any dual subset of cardinality \(e^{\eta m}\) or more, \(\eta>0\), by Cauchy on that subset relative to the probability normalized full group: its factor \(\sqrt{D/|E|}\) cancels the \(D^{-1/2}\) in (7). No exact equality of those nontrivial Fourier amplitudes is claimed.

**Coherent phase-only steering despite exact moduli.** Define the finite unweighted complex second angular moment
\[
          B_0=D_p^{-1}\sum_{x\in P}\frac{b(x)^2}{|b(x)|^2},\qquad |B_0|\le1.
\]
There is always one unit complex direction \(d\) such that \(B_0\bar d=-|B_0|d\) (choose \(d^2=-B_0/|B_0|\) when \(B_0\ne0\); otherwise arbitrary). For \(s=t d,\ t\in\mathbb R\), the derivative of the pin is amplified in that direction:
\[
    \sum_{x\in P} i b(x) f_x(s)=s-B_0\bar s=t(1+|B_0|)d .
\]
This is an exact algebraic real-linear identity, including the extreme collinear case \(|B_0|=1\). Taylor's bound \(|e^{iu}-1-iu|\le u^2/2\) for real \(u\) gives
\[
 \left|\sum_x b_s(x)-\sum_x b(x)-t(1+|B_0|)d\right|
       \le \frac{2t^2}{D_p^2}\sum_{x\in P}|b(x)|^{-1}
       \le C t^2 e^{-(H-\kappa)m/2}.                                  \tag{8}
\]
Take \(t=\pm\sqrt N\), choosing the sign so the real cross term with the original complex pin is nonnegative. From (8),
\[
           |p_s(1)|^2-|p(1)|^2\ \ge\ N-o(1)                           \tag{9}
\]
uniformly on the macroscopic band. Here the error follows from the native cap and exponentially small Taylor remainder. This is a deterministic construction using no random choice of any physical phase. The construction provides a direction to **increase** pin intensity by this amount (not arbitrary complex steering with exact moduli; full-rank angular covariance would be needed for that stronger claim). It can increase or conflict with the *exact* cap at the pin; it always obeys the asymptotic uniform cap just stated. For phase-modulus-only comparisons where the exact unitary cap is essential, use §2 instead and keep track of its exponentially small amplitude change. Neither variant is asserted to be an actual finite unitary trace family.

## 5. Consequence for the true canonical normalization and its dense complement

Take \(w(t)=16(1-4|t-3/2|)_+^2\), native band \(I_N=[5N/4,7N/4]\cap\mathbb Z\), \(V_N=N^{-2}\sum w(m/N)|p_m(1)|^2\). Apply either comparison on each macroscopic clock in that band, leaving earlier amplitudes unchanged if desired. In §2 choose \(q_m=0\), or \(q_m=\sqrt{c N}\) for any fixed \(c\ge0\). The new pin energy converges respectively to 0 or \(c\int w=8c/3\), regardless of the initial native value, while the actual-norm/entropy evidence specified in §2 remains valid. It also satisfies the known integrated energy cap (indeed a bounded one). One can restrict \(q_m\) in this band to traces of a prescribed **single** nonnative spectrum if desired: the regular \(N\)-gon gives zero throughout this band, whereas for odd N two coincident copies of the \((N-1)/2\)-gon plus one extra unit eigenvalue give a single canonical spike at \(m=3(N-1)/2\) with energy tending to 16. Outside this chosen range no common time evolution is asserted, and these spectra are illustrations, not actual replacements preserving short operator dynamics.

For §4 choose its sign independently per clock, as allowed for scalar arrays. Equation (9) yields
\[
                    V_N^{\rm phase}-V_N\ge\frac83-o(1).
\]
Every true absolute root-product weight and every imprimitive amplitude at those clocks is exactly retained; all the selected carry/primitive bounds above persist. Note \(\sqrt{V_N^{\rm phase}}\le\sqrt{V_N}+C\) by (6) at the pin and the weighted vector triangle inequality, so this comparison also respects the native integrated \(O(N/\log N)\) energy scale. It respects the exact common rooted structure and all same-orbit products, but not the exact physical phase or exact unitary cap. The additively steered comparison in §2 has the complementary exact cap and exact trace preservation off the pin.

In both cases the signed change is necessarily borne by the **dense unselected complement**. For §2 that is exact: if \(S\) is any union of the specified sub-full-entropy deleted families with \(\theta(S)=o(1)\), the change on \(G\setminus(S\cup\{0\})\) is \(\Delta(1-|S\cup\{0\}|/D)\), equal to \(\Delta(1-\theta(S)-1/D)\) when \(0\notin S\). In particular the set with no clean run of length \(L_N\) carries all but \(o(1)\) of the changed total by (2). For §4 the change summed over the union of such families is bounded by (7); with the native logarithmic threshold and polynomial union sizes chosen so that \(\theta(S)=o(N^{-1})\) (in particular every superpolynomial small-coverage union here), this is \(o(N)\) per canonical clock, and the diagonal is unchanged exactly. The remainder therefore has to account for the order \(N\) or larger change in pin intensity. This directly obstructs extending the existing branch of sub-full-entropy **absolute or signed mask suppression** to infer the unmarked dense residual solely from that information, even if the mask coverage approaches the entire active fraction in the sense of TRACE1881.

The comparison is only a negative information theorem; the actual unchanged physical map may impose much stronger exact phase identities, time consistency, high-degree matrix channels or a new stationary-phase argument controlling that dense remainder. There is no impossibility assertion for those methods. The quantum W6 phase, exact repeat relations, and native operator are not being replaced or estimated here.

## 6. Source and novelty boundary

The synthetic Fourier spike in TRACE1774 §5 (`native-arbitrary-calendar-convex-tube-winding.md`, SHA256 3b3b03558703abc076527f5e6a8392ed0dbe78d2ec87f15862b2374612676377) already showed that positivity and vanishing-coverage tests alone are insufficient. The different nonnative actual-bundle perturbation in `native-nearby-analytic-pinned-surgery.md` (b7b9f374ccb4777e0b50b1d4eaa34efbced997e194205c3071cb84b3471d5d16) preserves specified operator-moment comparisons, not the exact original fixed symbol. Neither elementary spike construction itself nor unitary comparison surgery is claimed new. The additional results here are the **optimal exponentially small local root perturbation started at the actual native amplitudes**, exact off-pin scalar preservation with native pressure closeness and exact cap, its primitive-only variant with exponentially small *global* \(\ell^1\) correction and unchanged imprimitive roots, and particularly phase-only steering preserving **every true positive overlap**, with no second-angular-moment assumption and the optimal pointwise \(O(|s|/D)\) rate that keeps even the \(T=\log^2N\) pattern-tail information. Native pressure/count sources are `native_topological_entropy_clustered_winding_cancellation.md` (c02990dc30bf247b79cf03a99558210c57983818f6ff3e58e4f376724bb5bf04) and `physical_uniform_signed_winding_entropy_20261204.md` (588536e0ba51f8955d9c4e99de49720256aeade24bfebaefd18cd2b3bf2da1e6), plus the exact current TRACE1881 source/addendum. The finite replay/Lean interface separately checks character normalization, optimal scale, exact primitive-mode algebra, phase-only derivative even for degenerate collinear configurations, and the elementary spectral comparison. These controls do not establish native dynamical cancellation or the full BGS result.
