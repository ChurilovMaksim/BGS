# Independent analytic and exact arithmetic audit of the native two-moment cubic inverse

**Audited SHA:** 851132c4b09e02c4694f9bc49e628a70c9a0bb67176dede70dd09cc80b886555, native-two-moment-cubic-inverse.md. **Verdict: PASS.** This is a genuine sharpening for the specified actual native reference: only the two complete compatible one-step tensor moments are needed for exact inversion at any algebraic nonzero dimensionless coupling and for the uniform, linear metric calibrated inverse at small physical coupling. The new cubic sign witness, including \(N=41\), is valid by independent arithmetic and analytic checks. The final full-adjoint estimate correctly uses the earlier selector proof with the now stronger two-moment coefficient bound. It does not derive these complete one-step comparisons from long-time data.

## 1. Independently reconstructed carrier and alias check

I reconstructed the raw native Fourier table independently in exact Gaussian rational arithmetic by convolution of the actual symbol from TRACE-826 §1, rather than importing the author's coefficient list. There are exactly 32 nonzero carriers. With \(v=(k,\ell)\) denoting position frequency and hop and \(W_v=T_N(\ell,k)\), the three cross-parity carriers have raw coefficients
\[
 g_{(9,0)}=i/800,\quad
 g_{(8,1)}=(3+4i)/4000,\quad
 g_{(7,1)}=(3+4i)/2000.
\]
Their parity classes are respectively (1,0),(0,1),(1,1); their magnitudes are 1/800,1/800,1/400. The ordinary/raw conventions differ by known unit phases; the witness calculation is in raw conventions and the coefficient norms/parities used in the inverse are unchanged.

For the high output from input \(w=(0,4)\), the required summed increment is \((24,2)\). The zeroth and first order cannot give hop sum +2. At order two both hops must be +1 (for all N≥41), and then the first-coordinate sum is at most 16 in absolute value, so neither literal target 24 nor the \(N=41\) alias −17 is possible. At larger 41-power dimensions there is no alias generally in this range. Thus all terms below cubic vanish identically for any candidate on the preassigned native support, not just for the reference.

At cubic order the half-character average retains precisely even total input parity, whether or not its integer output wraps modulo N. Among retained parity combinations, independent nontrivial signs of product −1 change only words with one carrier of each of the three nontrivial parities; all-even and one-even two-equal-parity words remain unchanged. The maximal first coordinates in these three classes are 9,8,7. At all larger tower dimensions (N≥1681) the output 24 is unaliased and forces simultaneous equality of these maxima; the hop increment 2 forces the two hopping signs +1. There are exactly the six orderings of the displayed triple. I separately enumerated all parity-cross triples in the raw support at N=41,1681,68921; each congruent output list is exactly those six orderings. In particular there are no extra N41 parity-cross aliases. No claim is made that other retained parity types have no cubic aliases; they cancel in the sign-difference expression, which is all that is needed.

## 2. Scaled sine coefficient, phase orientation and smallest-level interval check

For raw \(W_v=T_N(\ell,k)\), the commutator scalar is the difference of the two modular-half phases, of magnitude \(2|\sin(\pi \sigma(v,u)/N)|\). Depending on determinant orientation there can be a common minus sign (raw \(\det((\ell,k),(\ell',k'))\) is opposite \(\det((k,\ell),(k',\ell'))\)). This does not matter to the absolute cubic witness since there are precisely three commutators and all orders receive the same orientation sign. The modular half similarly gives \((-1)^{\sigma(v,u)}\) times the ordinary sine. The product of these signs is independent of order: modulo two the determinant sum is the sum of input-to-initial determinants plus one determinant for each unordered pair of added labels. Reversing the orientation of a pair changes its sign but not its parity. Thus every order uses the same raw coefficient product and common phases outside its sine product.

The source's [11,54] determinant interval is safely valid: at a given step the current first coordinate is ≥7, accumulated second coordinate ≥4, accumulated first coordinate ≤17, and current hop ≤1; upper bound ≤9·6. The actual independently enumerated extrema are [18,54], so the source's lower 11 is conservative. For N≥1681 all determinants give positive sine arguments in \((0,\pi/2)\); by the ordinary sine concavity bound, each scaled commutator magnitude is ≥4·11=44. No cancellation in the six products. Their common coefficient magnitude is \(1/(800^2\cdot400)\); dividing by 3! and multiplying by 2 for the incompatible-sign difference gives \(2\cdot44^3/(800^2\cdot400)>10^{-4}\), as claimed. This is the actual cubic coefficient of the scalar *first moment* of \(e^{tD}\), not a third tensor moment.

At N=41 the sine arguments can exceed \(\pi/2\), so positivity is not used. My independent replay calculates the same full signed sine sum using a tighter Machin arctangent bracket (38 and 16 terms, then degree-47 sine Taylor with rigorous order-48 remainder) and exact rational interval products. After the same scaling \(2(2N)^3/(6\cdot800^2\cdot400)\), its sign-separated lower absolute bound is \(0.00042272009860325427\ldots>10^{-4}\). Separately, a direct integer polynomial reduction by \(\Phi_{164}(z)=\sum_{j=0}^{40}(-1)^j z^{2j}\) (without importing SymPy's cyclotomic routine or the author's table) yields the same nonzero remainder with 32 terms, highest degree 77 and coefficient −210. This independently checks the finite exceptional-level ingredient, not the physical large-degree exponential numerically.

## 3. Exact two-moment inversion at arbitrary algebraic dimensionless coupling

By the already audited exponential-polynomial specialization, equality of first two full operator moments at nonzero algebraic s gives their analytic equality after canceling the common bare. Extracting the lowest nonzero Taylor terms of the averaged \((T-I)^{\otimes j}\), j=1,2, and using the injective centered commutator map, gives equality of ideal parity invariants \(J_1,J_2\). Thus the even block is unchanged and the three nontrivial blocks are independently signed copies of v_χ. Since reference amplitudes nonzero, compatible signs (product +1) are exactly the half shifts. Incompatible signs would leave the exact analytic first moment unchanged but alter its displayed cubic scalar coefficient by at least 10^-4, impossible. Auxiliary physical t instead of dimensionless s simply rescales the derivative by known powers of N; no small beta limit is imposed in the exact identity. This is a legitimate two-moment strengthening specific to the native reference, not a reconstruction from scalar traces only.

## 4. Quantitative sign selection and rigorous absorption

The prior verified scaled probe response \(F(a)=a+E(a)\) has difference error Lipschitz ≤\(e_*\), \(E(0)=0\), uniformly with all integer wraps included. For ideal J1/J2, the audited rank-one sign estimate gives some independent signs \(\sigma\) with \(\|h-g^\sigma\|_2\le C_2\eta\), \(C_2=1+6/\kappa\). The error tensor differences for degrees one and two are Lipschitz ≤\(6e_*M\) by the same ordered tensor telescope, so their absolute deviations from zero-score ideal moments are at most \(6e_*M^2\) per family. The observed response-moment extraction uses r=1,2 of the earlier proof and yields error ≤\(|\tau|^{-2}\varepsilon\), not −3. Therefore
\[
 \eta\le |\tau|^{-2}\varepsilon+12e_*M^2 .
\]
Under the two stipulated thresholds this ensures the chosen signed candidate is within \(\rho_*=c_0/(64 C^3M^2\sqrt s)\).

For the special input probe w=(0,4), the scaled Weyl growth estimate is unchanged because its initial length is 4≤L=10; after r−1 additions the label length ≤rL, so each scaled commutator coefficient ≤Cr and the iterated word absolute bound is \(C^r r!M^r\). The ordered r-slot difference telescope gives r times that bound with a single coefficient mass difference replacing M. In the high-output scalar observation all lower terms r<3 vanish for *any* candidate score in the preassigned support, by §1. With \(x=CM|\tau|\le1/2\),
\[
 \sum_{r\ge3} r x^r=x^3(3-2x)/(1-x)^2\le16x^3.
\]
Thus high-output difference Lipschitz constant is at most \(16C^3M^2|\tau|^3\sqrt s\), both before and after the signed-input average. For the selected signed g near h this costs at most \(c_0|\tau|^3/4\). The individual high-order tails in the incompatible signed/reference cubic difference cost at most \(2\sum_{r\ge4}x^r\le4x^4\), also ≤\(c_0|\tau|^3/4\) by condition (1). Triangle inequality yields actual h-vs-g high response difference ≥\(c_0|\tau|^3/2\), contradicting the observed first moment error ≤\(c_0|\tau|^3/4\). So the rough sign choice is truly H-compatible.

Now pair nearest translates in the input coefficient space. Both ideal and true response moment maps are exactly H-invariant tautologically under permuting the four signed **inputs**; there is no assumption of parity equivariance of the nonlinear response, which would fail on wrapped ordinary labels at odd N. Apply the error tensor *difference* bound to these paired inputs with distance D, then
\(D\le C_2|\tau|^{-2}\varepsilon+6C_2 e_*M D\).
The stipulated smallness gives absorption of the last term and exactly the claimed \(2C_2|\tau|^{-2}\varepsilon\). The rough errors used only for the sign branch do not survive into the final linear metric estimate.

The literal constants are correct. Independent rational guards using \(\sqrt{32}<6\) yield conservative \(\rho_*>7.59\cdot10^{-18}\), \(4(CM)^4|\tau|=9.604\cdot10^{-65}\), \(12C_2 e_*M^2\le6.352\cdot10^{-66}\), \(6C_2 e_*M\le3.176\cdot10^{-67}\). All margins hold overwhelmingly; the final small-error threshold is tiny but fixed independent of dimension at the literal coupling. These are exact scalar arithmetic checks.

## 5. Full-adjoint matching and precision

The earlier independently passed three-moment affine-selector argument needs only moments one and two *after* metric coefficient matching. Its row inversion requires \(2e_*M/\kappa<1/2\), which follows directly here from \(6 C_2 e_*M\le1/2\) and \(C_2\ge6/\kappa\): indeed \(2e_*M/\kappa\le1/36\). This verifies that no stronger leftover three-moment absorption condition is needed in this specialization. Inserting the new bound \(D\le2C_2|\tau|^{-2}\varepsilon\) into the selector mixed-tensor comparison gives precisely
\[
 C_{\rm adj}^{(2)}=2+\frac{2\sqrt2}{\kappa|\tau|}
                                  +\frac{16C_2}{\kappa|\tau|^2}.
\]
Full physical adjoint norm (not just projected features) is essential for the resulting direct projective op proximity without N factor. The earlier exact phase cancellation, weighted square-root telescope, unconditional trivial energy cap and HS chord transport arguments then give the claimed -3/2, -2 and -1 precisions. No premise deriving these complete one-step comparisons from long-time deck data is present or justified.

**Verification:** audit-native-two-moment-cubic-replay.py reproduces the independent Gaussian-rational raw Fourier list, coefficient signs, exact absence of lower-order aliased target and six cross triples for N41,1681,68921, determinant extrema [18,54], common parity, independent exact cyclotomic reduction and directed rational sine lower bound at N41, and all numerical sign tolerances. The ideal rank-one and response-extraction algebra had already been independently audited at the three-moment stage. These controls are not measurements of the original Heisenberg statistics and do not claim a fully formalized operator-series theorem.

**Boundary:** this is a particularly useful calibrated inverse theorem of the actual one-step native reference; the well-posedness is from complete degree-one and degree-two operator tensors and a fixed score class. It does not assert two-moment inversion for arbitrary reference supports or moment-to-pin transfer from the long-clock asymptotic results.

