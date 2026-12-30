# Simultaneous signed deletion of every cyclic long run: exact Bernoulli smoothing and full exclusion of inner-box runs

Inherit the original TRACE-765 explicit corrected native periodic weight
\[
 \beta_{m,x}(N)=\frac{a_{m,x}(N)e^{B_{m,x}/N}}{\sqrt{|\det(I-DF^m(x))|}}
\]
and the actual fixed compact Gevrey local aperture \(0\le\chi\le1\) of the audited uncorrected multiplicative logarithmic-run deletion theorem. In particular \(\chi=1\) on a fixed inner neighborhood \(U_{\rm in}\) and \(\operatorname{supp}\chi\subset U_{\rm out}\), a sufficiently small fixed neighborhood of an actual fixed point. No measure on quantum maps or spectra is introduced.

For fixed rooted periodic \(F^m x=x\), define independent Bernoulli labels on its cyclic dates \(j\in\mathbb Z/m\mathbb Z\), with success parameters \(p_j=\chi(F^j x)\). Let
\[
 R_{m,r}(x)=\mathbb P_{p_0,\ldots,p_{m-1}}
     (\text{some cyclic run of at least }r\text{ consecutive successes}),
       \qquad 1\le r\le m.                                \tag{1}
\]
This is just a finite polynomial in the fixed smooth physical values, not an added randomization of the periodic weight or of the deterministic quantum map. In particular it is cyclically invariant, \(0\le R_{m,r}\le1\); it equals 1 if the orbit contains an inner-neighborhood run of length \(r\), and is zero if no length-\(r\) run lies in \(U_{\rm out}\).

**Theorem.** For every fixed \(A_*>0\) there is a fixed \(C_{A_*}\) such that at all integer \(5N/4\le m\le7N/4\) and \(C_{A_*}\log N\le r\le m\),
\[
       \sum_{F^m x=x}\beta_{m,x}(N)R_{m,r}(x)=O(N^{-A_*}).   \tag{2}
\]
Consequently the full corrected trace can be replaced to arbitrary inverse polynomial error by the sum with weight \(1-R_{m,r}\). This replacement **completely excludes all rooted periodic orbits containing any length-\(r\) visit inside \(U_{\rm in}\)**, retains unchanged those with no such visit inside \(U_{\rm out}\), and retains the specified nonnegative smooth weights on the intervening orbits. It removes all cyclic starts simultaneously, rather than only a fixed number of anchored windows; no factor of the primitive period and no division by the number of roots is necessary. It is not an estimate of the separate sharp indicator sum, since transition-region weights are part of the deletion.

## 1. Exact polynomial union without overlapping starts

For Bernoulli labels \(Y_j\) define start event \(G_j=\{Y_{j-1}=0,Y_j=\cdots=Y_{j+r-1}=1\}\) at each cyclic date. When \(r<m\), any binary word with a success run of length \(r\) either has at least one such start or is the all-success word. The latter is disjoint from every start. Two distinct starts at cyclic forward distance between 1 and \(r\) are incompatible: the predecessor of the later start is one of the successes of the earlier start. Thus a nonempty simultaneous start set \(J\) must have every cyclic consecutive separation at least \(r+1\). Call such a set compatible. For compatible \(J\), the marked date sets (one failure followed by \(r\) successes per start) are pairwise disjoint, so its intersection probability is exactly
\[
 W_J(p)=\prod_{j\in J}(1-p_{j-1})\prod_{\ell=0}^{r-1}p_{j+\ell}.
\]
The exact polynomial identity is therefore
\[
       R(p)=\prod_{j=0}^{m-1}p_j+
       \sum_{\substack{\varnothing\ne J\subset\mathbb Z/m\mathbb Z\\
                         J\ {\rm compatible}}}
                         (-1)^{|J|+1} W_J(p).              \tag{3}
\]
The omitted incompatible intersections are identically zero, not assigned an analytic approximation. When \(r=m\), there are no start events since a required failure overlaps success; (3) consists of the all-success term alone. The identity follows for real \(p_j\in[0,1]\) by finite inclusion-exclusion and is a polynomial identity there, so also for arbitrary complex inputs. This permits later use of the truncated Fourier aperture without any false assumption that it remains positive.

## 2. Bound all compatible trace words, including unbounded count of windows

As in the uncorrected multiplicative theorem, let \(E_N\) be the original actual corrected transfer, \(\chi_N\) the intermediate Fourier cutoff at \(|d|_\infty\le N^2\), \(\mathcal M_N\) the exact base multiplication by \(\chi_N\), and put
\[
        T_N=\mathcal M_N E_N,\qquad
        V_N^{\rm fail}=(I-\mathcal M_N)E_N.
\]
Use the adapted packet norm of that theorem. From its equations (5), (15), (16), and the unchanged original TRACE-765 spectral band estimates,
\[
 \sup_{0\le g\le2N}\|E_N^g\|_*\le C,\quad
 \|V_N^{\rm fail}\|_*\le C,\quad
 \|V_N^{\rm fail}\|_1+\|T_N\|_1\le CN,
\]
\[
 \sup_{r\ge C_D\log N}\|T_N^r\|_*\le C_D' N^{-D}          \tag{4}
\]
for every prescribed fixed \(D>0\). The norm equivalence constants between adapted and original spaces are fixed, so the trace/nuclear bounds also hold with fixed constants. The failure mark is simply a bounded multiplier followed by the same nuclear step; no separate open-gap theorem for failure is assumed.

For a compatible set \(J\) of size \(k\ge1\), its exact base-marked operator word is cyclically a product of \(k\) blocks \(T_N^r\), \(k\) one-date failure steps \(V_N^{\rm fail}\), and \(k\) possibly empty unmarked powers \(E_N^{g_i}\), all with \(g_i\le m\). The precise cyclic ordering follows the polynomial marking dates. Choose one failure factor to estimate in trace norm, all the other factors in operator norm. By (4), for \(r\ge C_D\log N\) the absolute trace of each such word is at most
\[
                              C N(C_D''N^{-D})^k .         \tag{5}
\]
The constants are independent of \(k,m,r,N,J\); per-block constants have already been included to their \(k\)-th power. This holds even when \(k\) grows extensively relative to the logarithmic window: no fixed-count marked expansion is being applied.

There are at most \(\binom{m}{k}\le m^k/k!\) compatible sets of size \(k\). Therefore the entire nonempty-start operator trace sum in (3), including all orders, satisfies
\[
 CN\sum_{k\ge1}\frac{(m C_D''N^{-D})^k}{k!}
   =CN\left(e^{mC_D''N^{-D}}-1\right)=O(N^{2-D})            \tag{6}
\]
for \(D>1\). The all-success term is the actual \(\operatorname{Tr}(T_N^m)\); using one nuclear \(T_N\) and the remaining \(m-1\) factors via (4) makes it smaller than any prescribed inverse power, since \(m\asymp N\). For a desired \(A_*\) choose \(D>A_*+2\). This is an absolute sum of already signed **full orbit traces for each compatible word**, not an exponential union of orbitwise semiclassical errors.

## 3. Exact common graph weight; removing the truncation only after summing the polynomial

For every fixed \(N\), each marked word in (3) uses base multiplication by a trigonometric polynomial or its complement, and no vertical dynamics alteration. The exact horizontal heat graph trace of TRACE-765 applies as in the direct uncorrected theorem. Along each rooted original periodic orbit it gives a common exact unmarked graph amplitude
\[
 G_{m,x}(N)=\frac{a_{m,x}(N)\sqrt{\Lambda_x}e^{B_{m,x}/N}}
                   {|\det(I-DF^m(x))|\det(I-D\mathcal R_x^{(m)})}
\]
times its base product. All cyclic reindexings are bijections of the rooted fixed point set, so apply (3) to the precise times of each word. Sum all these finite trace identities **before dropping any graph factor**, obtaining exactly
\[
             \sum_{F^m x=x}G_{m,x}(N)
                R(\chi_N(x),\ldots,\chi_N(F^{m-1}x)).       \tag{7}
\]
By (6) the modulus of (7) is \(O(N^{-A_*})\) after increasing the fixed duration multiple.

It remains to show that common-factor simplification and cutoff removal do not acquire a combinatorial loss from (3). Use the equivalent elementary product-measure formulation of the polynomial: sum over binary words in the event of (1) their formal weight \(\prod_j p_j^{Y_j}(1-p_j)^{1-Y_j}\). The Fourier cutoff error is \(\delta_N=\|\chi_N-\chi\|_\infty\le C e^{-cN^{9/5}}\). Each formal two-coordinate one-date vector \((1-p_j,p_j)\) with \(p_j=\chi_N(F^j x)\) has \(\ell^1\) norm at most \(1+2\delta_N\), and differs from the true probability vector by \(\ell^1\) norm at most \(2\delta_N\). Tensor-product telescoping gives the exact uniform bound
\[
 |R(\chi_N)-R(\chi)|\le2m\delta_N(1+2\delta_N)^{m-1},
           \qquad |R(\chi_N)|\le(1+2\delta_N)^m.             \tag{8}
\]
These bounds are independent of the number of compatible sets and never rely on positivity of the cutoff polynomial. The original periodic feedback has modulus one on the real slice (TRACE-765 §J). Its graph amplitude simplification costs \(O(.54^m)\) after the absolute orbit sum, multiplied in (7) by at most 2 from (8). Replacing the cutoff by the true compact Gevrey aperture then costs at most \(C(\lambda_{\rm bare}/\sqrt5)^m m e^{-cN^{9/5}}\), superexponentially small at the indicated clocks. This is exactly (2).

## 4. Canonical energy and the remaining sharp distinction

The new corrected trace \(\widetilde P_N(m)=\sum_{F^m x=x}\beta_{m,x}(N)(1-R_{m,r}(x))\) differs from the original by arbitrary inverse power uniformly in the canonical window. Its weighted squared-trace sum therefore has the same limit questions as the original corrected trace, by the native \(O(N/\log N)\) variance cap and Cauchy--Schwarz, and hence by the unchanged TRACE-765 comparison also as the actual pinned variance. Each smooth weight is invariant under cyclic rotation of the rooted date sequence, hence constant on all roots of a given geometric primitive/repeated orbit: the usual unmarked primitive-root multiplier is retained automatically. In contrast with a fixed anchored window, no root normalization ambiguity remains.

The theorem gives a real orbit exclusion reduction: for any specified fixed sufficiently small inner neighborhood on which the constructed aperture is one, no rooted periodic orbit with a long full visit there contributes at all to \(\widetilde P_N\). But the removed weighted family also contains transition-region runs, and no estimate for the isolated signed sharp indicator \(1_{\{\exists\,r\text{ dates in }U_{\rm in}\}}\) follows by monotonicity of complex orbit weights. Nor does this remove all encounters of arbitrary type or all unmarked generic primitive interference. No value of the remaining canonical signed complement, no \(8/3\) plateau, no fixed-pinned BGS theorem follows at present. The comparison uses the explicit TRACE-765 corrected representation, not a claimed pointwise identity of the separate implicit W6 coefficients.
