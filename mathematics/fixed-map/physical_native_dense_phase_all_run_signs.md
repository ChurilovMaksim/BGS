# All exact minimum-run levels and all thresholds at unit radius

**BGS-TRACE-644**. Independently reviewed analytic source.

12 December 2026. Addendum to [natural run minimum](physical_native_dense_phase_natural_run_minimum.md) (N). The coarse enclosures (R3) follow from V1 in **bgs_20261212_dense_phase_run_kernel.md**, with the integer replay **bgs_20261212_dense_phase_run_kernel_replay.py**. This is not a full-trace asymptotic.

## 1. Coefficient and rule

Keep all of N's definitions and the literal unit radius \(\delta=N^{-1/2}\). Write \(T_{=k}\) for the exact level \(b(E)=k\), and \((m)_k=m(m-1)\cdots(m-k+1)\). For each \(k\ge3\) set \(h\in\{0,1,2,3\}\) by \(h\equiv-k\pmod4\) and \(d=(k-h)/2\). For \(z=2,3,4,5\) let \(P_z(t)=(1-t)^z-(-t)^z\), and use the physical affine polygon constants \(F_z\) of N11 also for 4 and 5. Set
\[
 B_{d,h}=\sum_{\substack{\sum n_z=d\\\sum(z-2)n_z=h}}
       \left(\prod_{z=2}^5\frac{(F_z/z)^{n_z}}{n_z!}\right)
       \int_0^1 \prod_{z=2}^5 P_z(t)^{n_z}\,dt,
 \qquad L_k=m(m)_k N^{-(k-d)}B_{d,h}.
\]
The denominators have the symmetry factors \(z^{n_z}n_z!\) of the full conjugacy classes. Uniformly for \(3\le k\le c_0\log m\), reducing the fixed \(c_0>0\) if needed,
\[
 T_{=k}=(1+o(1))L_k,\qquad
 \operatorname{sgn}(L_k)=
 \begin{cases}
 +1 & k\text{ even or }k=9,\\
 -1 & k\text{ odd and }k\ne9 .
 \end{cases} \tag{R1}
\]
For the Boolean thresholds,
\[
 T_{\le k}=(1+o(1))
 \begin{cases}
 L_k & k\equiv0,3\pmod4,\\
 L_{k-1} & k\equiv1\pmod4,\\
 L_{k-2}+L_k & k\equiv2\pmod4 .
 \end{cases} \tag{R2}
\]
Thus a threshold is negative **exactly** at \(k\equiv3\bmod4\) in this range. At \(k\equiv2\bmod4\) both leading terms are positive: they are of the same order for fixed k, and \(L_{k-2}/L_k=O(k^{-2})\) for increasing k. These statements also hold on distinct primitive orbits. The full sum cap gives the opposite leading terms on the complements of all these thresholds for \(k\ge4\), and of the exact levels for \(k\ge4,\ k\ne5\). Exact 5, like exact 3, is only of order \(m^2\).

## 2. Minimality and error estimates

Use N3 with **exactly** k strings. The largest possible cycle number is d, since \(r\le k/2\) and \(r\equiv k\bmod2\). This maximum occurs and its profiles are precisely the tuples of R1: for \(h=0,1\) they are N's two profiles; for \(h=2\) the nondimer part is \(3^2\) or 4; for \(h=3\) it is \(3^3,\,4\,3\) or 5, omitting negative dimer counts. The connected-class count is strictly positive in each case: by the exterior-character argument of N §2 it equals \(k!\prod_z(z^{n_z}n_z!)^{-1}\int_0^1\prod P_z^{n_z}\); the integrand is nonnegative by parity of the number of even cycles, positive near zero. In fact the integral is bounded below by \(c/(k+1)\) uniformly, by taking \(0\le t\le 1/(100k)\).

One point in N §3 is essential when lower levels have greater or equal order. **A good-source schedule with k gaps of length at least \(100J\) already forces minimality.** At each of its target joins consider the J dates immediately preceding it and J dates following it, beginning with the outgoing date. If another accepted alignment has no join in the interior of this interval then one of its offsets persists for both J-runs and hence agrees with both offsets of the given alignment, by source goodness. These offsets are different. The k intervals are disjoint, so every competing alignment has at least k joins. This uses no lower spacing condition on the competitor. The canonical slide and uniqueness proofs of N §3 now apply without subtracting any lower-level event.

For exact k, N4–N8 apply with \(l=k\), \(D_0=d-r,\ H=2D_0+h\). The comparison scale before the exponential factors is now \(m\binom mk P_d^\# m^{-(k-d)}\) where \(P_d^\#=(2d)!/(2^d d!)\) is the unrestricted pairing count. Indeed N4's first bound is unchanged for \(h\le3\), and all leading profile counts are within factors \((k+1)^{\pm C}\) of \(P_d^\#\) by their explicit classes and the preceding integral bound. Use (R3)–(R4) below to compare the **combined** signed coefficient to this scale within \(C^k(k+1)^C\). Hence all layouts of defect \(D_0+D_1\ge1\) are relatively negligible, exactly as in N8. In N9 loss of two cut cycles of length at most 5 costs at most \(C m^8\) rather than \(C m^4\); replace \(m^6\) there by \(m^{10}\), increasing \(A_0\) if needed. The source-to-target uniqueness and imprimitive estimates are unchanged.

The local arguments N11–N13 use only fixed bounded cycle length, consecutive leaves in cycle order and the closed polygon, not a pairing of the sides. They therefore apply with the same error forms for all \(z\le5\), increasing fixed constants. After multiplication by the counts for all separated schedules, the aggregate errors are \(o(|L_k|)\) by the lower bounds on the combined coefficient below and sufficiently small \(c_0\). Removing short-gap layouts excludes a fraction \(O(k^2J/m)\) for every profile separately. The all-root and primitive versions have the same leading terms.

## 3. No accidental leading cancellations

In addition to N2 the following **coarse** strict enclosures suffice:
\[
             -.115<F_4<-.09,\qquad -.16<F_5<-.10. \tag{R3}
\]
Write \(a=F_2/2,\ b=-F_3/3,\ c=-F_4/4,\ e=-F_5/5\), all positive. Direct rational bounds give
\[
 .70<z_0=2ac/b^2<.90,\qquad
 .38<w_0=3a^2e/b^3<.62.
\]
With \(x=1-2t\), the four polynomials become
\[
 x,\qquad (1+3x^2)/4,\qquad x(1+x^2)/2,\qquad
 (1+10x^2+5x^4)/16 .
\]
They obey \(0\le P_2P_4\le P_3^2\), \(0\le P_2^2P_5\le P_3^3\) by the nonnegative differences \((1-x^2)^2/16\) and \((1-x^2)^2(1+7x^2)/64\). Denote a profile integral above by \(I_{\cal C}\) with only the nondimer cycles indicated, adding dimers to reach d.

For \(h=2\), relative to the positive \(3^2\) contribution, the only competing contribution is negative and of relative magnitude
\[
 \frac{z_0}{d-1}\frac{I_4}{I_{33}}\le .90 .
\]
For \(h=3,d=1\) only the negative 5 term occurs. For \(h=3,d\ge3\), divide by the magnitude of the \(3^3\) term. The signed ratio is
\[
       -1+\frac{3z_0}{d-2}\frac{I_{43}}{I_{333}}
         -\frac{2w_0}{(d-1)(d-2)}\frac{I_5}{I_{333}} . \tag{R4}
\]
Both integral ratios lie in \((0,1]\) by the polynomial comparisons. Thus the result is at most \(-.10\) for \(d\ge5\). For \(d=3\) direct integration gives \(I_{333}=29/140,\ I_{43}=41/210,\ I_5=4/21\), so R4 is \( -1+3z_0(82/87)-w_0(80/87)>.40\). This is precisely \(k=9\). The cases \(h=0,1\) were already established in N. In particular there is no need to shrink \(c_0\) as k varies to compensate a near-zero coefficient.

For completeness, in R2 with \(k\equiv1\bmod4\) we have \(|L_k/L_{k-1}|\le C(k+1)^C/m\), since the d's differ by one and the explicit symmetry factors and bounded-cycle integral bounds lose only polynomial factors in k after cancelling the common dimers. When \(k\equiv2\bmod4\) the degrees d at k and \(k-2\) coincide; the ratio is exactly
\[
 \frac{L_k}{L_{k-2}}
 =\frac{(m-k+2)(m-k+1)}{N^2}
   \frac{d(d-1)b^2 I_{33}}{2a^2 I_{\varnothing}}
   \left(1-\frac{z_0 I_4}{(d-1)I_{33}}\right).
\]
Here \(I_{33}/I_{\varnothing}\asymp1\) by \(1/4\le P_3\le1\) and \(I_\varnothing=1/(d+1)\). Combining these comparisons with N1 at \(k-1\) or \(k-2\) proves R2 including uniformity. The complement statement follows as in N §5.
