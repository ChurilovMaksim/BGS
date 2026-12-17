# Signed compensation of growing Weyl-fold sectors

**BGS-TRACE-835.**
For the original fixed-strength quantum map, a positive signed contribution and a nearby negative contribution each diverge with dimension, but their exact sum tends to zero. This statement concerns two explicitly defined classes in the same canonical form factor. It does not assert a bound on the complementary signed sum.

## The original observable and the selected classes

Use the [fixed map](fixed_map_path_model.md) at \(\tau=10^{-80}\), with zero character and odd dimension \(N\). Write
\[
U_N=K_NM_N,\qquad K_N=\sum_v\kappa_v W_v,\qquad
V_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U_N^m|^2,
\quad w(t)=16(1-4|t-3/2|)_+^2.
\]
A grade at an original date means a literal Weyl index \(v\) from the exact kick expansion, not a generator Taylor mark. Expand both traces in \(|\operatorname{Tr}U_N^m|^2\) in these grades and retain their actual complex weight. A class of pairs contributes the sum of those weights over the class.

Set \(r=6\lfloor\sqrt{\log N/\log\log N}/600\rfloor\) for sufficiently large \(N\), and consider clocks \(m=rg\) in the canonical band. For a relative shift modulo \(g\), compare the upper and lower \(r\)-tuples at each folded clock \(j\), using original dates \(j,j+g,\ldots,j+(r-1)g\) and the corresponding shifted dates in the lower word. Let \(\gamma\) be the cyclic \(r\)-layer shift. Fix \(\delta_0=1/60\) and retain only permutations \(\sigma\) with
\[
 \#\{i:\sigma(i)-i\not\equiv b\pmod{r/s}\}>\delta_0r
 \quad\text{for all }s\in\{1,2,3\},\ b\pmod{r/s}.
\]
Call this set \(\mathcal H_r\). A folded clock is good when the upper grades are all distinct and the lower grades are their matching reorder with permutation in \(\mathcal H_r\). All other clocks are defective, including ties and matchings with excluded permutations. Require each word to have no run of five scalar grades at the original cyclic dates. Count each pair at its unique qualifying fold shift; discard pairs with more than one such shift. Exclude the previously certified [near-dihedral class](physical_weyl_dihedral_ramp_20261208.md) and the stated twofold and threefold classes, including their controlled logarithmic defect windows.

For the fixed folds \(s=2,3\), set \(m=sg\) and compare the two \(s\)-tuples at each folded clock with the same relative-shift convention modulo \(g\). In those cases every distinct-grade matching is good, and the defect is its exact complement. Mark an exchange at a good twofold clock and an odd permutation at a good threefold clock. In both fixed-fold selected classes the marked count divided by **all** \(g\) lies in \([1/4,3/4]\), and the number of defects is either zero or between one and the specified sufficiently small logarithmic cutoff. Use the same no-five-idle and unique-relative-shift requirements. The fixed folds exclude the old dihedral class, and the threefold case also excludes the entire twofold family at shared eligible clocks.

## Exact compensation theorem

Let \(\mathcal A_{\mathcal H_r}\) be adjacency by transpositions on the induced permutation graph and let \(\Gamma\) act by conjugation by \(\gamma\). Define the exact deterministic heat sum
\[
 W_{N,r}=\frac1{N^2}\sum_{r\mid m} w(m/N)\,g\,
       \operatorname{Tr}\!\left(\Gamma e^{(g/N)\mathcal A_{\mathcal H_r}}\right).
\]
Then the canonical subtotal of the zero-defect family is \(W_{N,r}+o(1)\). There is a fixed \(c_*>0\), depending on the fixed map, such that the subtotal over the disjoint nearby family with \(1\le d\le\lfloor c_*\log N\rfloor\) defective clocks is \(-W_{N,r}+o(1)\). Both errors are absolute. Separately,
\[
 W_{N,r}\sim \frac{3584}{\sinh(7/8)}\frac{e^{7r/8}}{r^5}\to+\infty.
\]
The relative asymptotic does not replace the exact \(W_{N,r}\) inside the absolute-error statement. The twofold and threefold hard-interior families obey the same kind of actual signed defect compensation. Their respective zero-defect limiting contributions are enclosed by
\[
 (0.30264666925129,\,0.30264666925132),\qquad
 (0.64902831591339,\,0.64902831591343).
\]
The threefold contribution has equal limiting parts on odd and even eligible clocks. The three compensated classes are disjoint after the absolute overlap estimates. The separate near-dihedral subtotal tends to \(4\). Thus a full limit \(8/3\), if true, requires the as-yet uncontrolled complement after these cancellations to tend to \(-4/3\).

## Why the cancellation is not a subtraction by hand

At one folded clock, write \(C\) for the exact sum of good-clock operators and \(\mathcal V=\mathrm{Ad}(U_N^{\otimes r})\). The exact polynomial
\[
 T(z)=C+z(\mathcal V-C)
\]
marks defective clocks in the original expansion. Taylor coefficients of the cyclically sewn trace count actual signed word pairs, including the original complex weights at defective clocks. The operator certificate reduces this trace, uniformly on a fixed disc around \(0\), to the heat trace with generator \((1-z)(g/N)\mathcal A_{\mathcal H_r}\), with absolute error. In the exact heat expression at \(z=1\), no hard permutation is fixed by the seam: a permutation commuting with the full cyclic layer shift is a power of that shift and is excluded. Its trace is therefore zero. Cauchy coefficient bounds transfer this cancellation to the first logarithmically many coefficients of the original polynomial. They do not transfer the approximation to the unrestricted original trace at \(z=1\).

The [operator certificate](physical_native_signed_weyl_fold_operator_certificate.md) covers the one-kick purity and gap, exact transfer, Gram bounds and fixed/growing heat compression. The [heat and overlap certificate](physical_native_signed_weyl_fold_heat_and_overlap_certificate.md) gives the hard graph estimate, phase-fraction limits, forced-idle restrictions, absolute overlaps, and final normalization. The [replay guide](../../evidence/research/native_signed_weyl_fold_compensation/README.md) records independent finite algebra and rational checks; it does not contain a native-matrix simulation.
