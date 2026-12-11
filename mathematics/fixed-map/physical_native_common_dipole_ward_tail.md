# Exponentially small remote dipole bins of the genuine unit-charge coherent subtotal

**BGS-TRACE-470 (scoped).**

Let \(U(\alpha)=e^{i\alpha A_N}M_N\) be exactly the [actual native map](fixed_map_path_model.md), odd \(N\), physical \(\alpha=N10^{-80}\). Use rooted length-\(m\) words \(a(x)=\prod U_{x_i,x_{i+1}}\). Put \(e=n(x)-n(y)\), \(d=2\sum_z z e_z\bmod N\), and let \(|d|_N\) mean least absolute residue. The factor 2 gives the ordinary small frequencies of the actual modular midpoint, not a change of map. Write \(F_{h,d}\) for the **unnormalized coherent** sum of \(a(x)\overline{a(y)}\) with \(h\) entries \(+1\), \(h\) entries \(-1\), all remaining entries zero, and this value of \(d\). Repetitions and arbitrary common visits are included. For \(h=m\) it is precisely the two-simple-disjoint maximal sector. For \(h=0\) only \(d=0\) occurs.

For \(0<D\le N/2,\ L=\lceil D/18\rceil\), and \(W=79/50<2\),
\[
 \sum_{h=0}^m\ \sum_{|d|_N\ge D}|F_{h,d}(\alpha)|
   \ \le\ 3N^3 25^m\sum_{j\ge L}\frac{(2mW|\alpha|)^j}{j!}.                   \tag{1}
\]
All absolute values are on **already summed coherent bins**, not on the individual paths. In particular, at the exact physical coupling and with \(D=N/4\), (1) is at most

* \(e^{-N/5}\) for all odd \(10^4\le N\le10^{60}\) and all \(1\le m\le N/10\);
* \(e^{-N/6}\) for all odd \(10^4\le N\le10^{20}\) and all \(1\le m\le N/2\).

These concrete large **finite** bands include \(N/12\le m\le N/10\), and in the second case near-half-filling clocks. The selected distant dipoles occupy approximately half the residue classes. The estimate does not say that they carry half the path weight, nor does it bound the remaining dipoles at the origin. For each fixed \(m\le10^{76}\) the discarded sum also decays exponentially in \(N\) as \(N\to\infty\): \(e(2mNW10^{-80})/L<0.08\) at \(D=N/4\). This last assertion is not a double limit in which \(m\) grows past \(10^{76}\). At the literal **asymptotic** Heisenberg scale \(m\asymp N\to\infty\), the unrestricted bound (1) ceases to be informative. At the bare point all nonzero dipoles are exactly zero in any invariant family.

## Exact degree filter, orbit by orbit

For a simultaneous translation of all word labels by \(2u\), the paired native bare action changes by \(-2u(\sum_i x_i-\sum_i y_i)=-ud\). In one positive edge the product of any list of Weyl factors in \(A_N^j\) is, up to a unit scalar, the Weyl factor with total label \((l,k)\). Its left action on \(M\) produces the multiplier
\[
 e_N(kx+\text{constant})\,M_{x+l,y}/M_{xy}
 =e_N\bigl((k-3\bar4 l)x+\bar4 l\,y+\text{constant}\bigr).
\]
The exact native ratio is valid with the modular inverses and includes all half-shift constants; these constants do not affect a spatial translation. Hence under \(2u\) a single inserted symbol frequency adds \((2k-l)u\). The conjugate edge adds its negative. Pure harmonics of the specified generator have \(|k|\le9, l=0\); mixed ones have \(|k|\le8,|l|=1\). Thus \(|2k-l|\le18\) on native integer lifts, even when some finite-grid modes alias. By the explicit symbol \(g\), its coefficient Wiener norm is bounded by \(1+4/10+4/100+4/100+1/10=79/50\) because \(\|r\|_W\le4\). In particular \(\|A_N\|\le W\) uniformly.

In the Taylor series in \(\alpha\) of any translation-invariant pair family, each complete common translation orbit and each fixed choice of insertions vanish unless the total signed frequency is \(d\bmod N\). Thus the first \(L\) orders \(j=0,\ldots,L-1\) cancel **exactly** if \(|d|_N\ge D\), including in each individual \((h,d)\) bin. If arbitrary complex weights of absolute value at most one are constant on the translation orbits, the triangle bound on all higher coefficients gives the stronger orbitwise statement, with a larger global prefactor,
\[
 \sum_{\mathcal O:\,|d|_N\ge D}
       \left|\sum_{(x,y)\in\mathcal O}a(x)\overline{a(y)}\right|
   \le N^m\sum_{j\ge L}(2mW|\alpha|)^j/j! .                                           \tag{2}
\]
There are at most \(N^{2m}\) original pairs, and the magnitude of their product of \(2m\) bare entries is \(N^{-m}\). The series bound follows from the multinomial theorem across the \(2m\) exact kick exponentials. There is no assumption of independence of their phases. For example (2) is at most \(e^{-N/2}\) for \(5\le N\le10^7\), \(m\le N/10\), \(D=N/4\) (the empty clock range needs no interpretation). Indeed \(e\lambda/L<10^{-71}\), \(\lambda=2mNW10^{-80}\), and \(N^m\le10^{(7/10)N}\); use the tail estimate below. This assertion for arbitrary orbit weights is distinct from (1), which preserves much more unitarity over the complete bins.

## Positive interpolation removes the large orbit-count prefactor

Let \(s\in[-1/2,1/2]\). Integrate \(|\operatorname{Tr}[(D U(\alpha))^m]|^2\) with \(D_{zz}=\xi_z e_N(2vz)\), \(v\bmod N\) and independent phases of probability density \(1+2s\cos\theta\) relative to Haar measure. Its one-site moments are 1 at zero, \(s\) at \(\pm1\), and 0 otherwise. Its finite Fourier coefficient in \(v\) at \(d\) is exactly the polynomial
\[
                   P_d(s;\alpha)=\sum_{h=0}^m F_{h,d}(\alpha)s^{2h}.
\]
These phases only select actual coefficients; none is attached to the original experiment. For every \(s,v\) in the indicated ranges, the Taylor coefficient of degree \(j\) of the expectation has absolute value at most \(N^2(2mW)^j/j!\). To see this keep every random diagonal unitary in each fixed word-matrix product, expand the \(2m\) kicks in real \(\alpha\), and use \(|\operatorname{Tr}B|\le N\|B\|\), unitarity of \(M,D\), and \(\|A_N\|\le W\); conjugate factors simply reverse the sign. Averaging costs no variation because the measure is positive. Fourier inversion in \(v\) preserves the bound. The previous exact vanishing of coefficients through degree \(L-1\) now gives
\[
       \sup_{|s|\le1/2}|P_d(s;\alpha)|\le N^2\sum_{j\ge L}(2mW|\alpha|)^j/j!.
\]
To bound all of its monomial coefficients, expand a degree \(2m\) polynomial on this interval in \(T_j(2s)\). Every Chebyshev coefficient has modulus at most twice the supremum by cosine orthogonality; \(\|T_j(2s)\|_{\text{coefficient }\ell^1}\le5^j\) by the recurrence \(T_j(2s)=4sT_{j-1}(2s)-T_{j-2}(2s)\). Thus all monomial coefficients together have \(\ell^1\) norm at most \(3\cdot25^m\) times the supremum. Summing at most \(N\) dipole bins proves (1).

For the explicit bands use \(\sum_{j\ge L}\lambda^j/j!\le2(e\lambda/L)^L\) when \(\lambda/(L+1)\le1/2\). In the first range \(L\ge N/72\), \(e\lambda/L\le79N10^{-80}<10^{-18}\); in the second it is \(\le392N10^{-80}<10^{-57}\). The respective exponents after the \(25^m\) cost are at most \(N(\log(25)/10-18\log(10)/72)\) and \(N(\log(25)/2-57\log(10)/72)\), before the \(6N^3\) prefactor. For \(N\ge10^4\), \(\log(6N^3)/N<0.003\) by monotonicity. These inequalities imply both claimed margins.

A geometric limitation matters if one tries to repeat this proof with separate translations on small time blocks: a translation \(z_j\mapsto z_j+u a_j\) preserves **all** injections of \(2m\) slots into \(N\ge2m\) labels only if its shifts are identical (mod \(N\)). If two shifts differ, choose two distinct old labels with exactly the opposite difference and extend them to an injection; the translated labels collide. This does not exclude other cancellation arguments, but blocks a direct independent-translation argument on the full maximal distinctness event. Independent shifts do preserve displacement bins of the unrestricted original pair sum; those are different events.
