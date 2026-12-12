# Literal Heisenberg bands: independent audit and orbit-grouped fourth-moment improvement

**BGS-TRACE-631**. Independently reviewed analytic source.

12 December 2026. **Verdict: PASS** on the two actual fixed-operator results in raw_clock_literal_bands. The original rational replay ran without modification. This second check reconstructs the symbol by multiplying Laurent polynomials, computes modular rotations from the Pell square, and uses a different fourth-moment bound. It gives the following optional narrower strict intervals for the exact same \(E_R=R N^{-3}\sum_{N<m\le2N}|\operatorname{Tr}U_N^m|^2\):
\[
\begin{array}{c|c|c}
 R &N& E_R\\ \hline
 105&7769927470067109254612252866121474934193 &(0.9966616,\ 0.9966638)\\
 108&19327204043555040941574116445308350591185 &(0.8813410,\ 0.8843841).
\end{array}
\]
At either dimension every nonmultiple clock in this band has normalized trace magnitude below \(4\cdot10^{-17}\); at multiples the lower bounds \(0.997,0.893\) in the original note hold. These are **two finite composite odd dimensions, both multiples of seven**. Odd-sector identities (2.1)–(2.4), (10.1)–(10.2) have no exclusion of these dimensions. No \(7\nmid N\) result is being invoked. This neither asserts an unbounded sequence nor replaces the smooth weighted pair test. Existing pell_microscopic_window treats a different weighted finite test at still larger sizes.

## 1. Signs, moduli and scalar projection

The raw plus-shift convention gives \(T(a,b)u(x)=e_N(b(x+\overline2 a))u(x+a)\). From the explicit kernel \(M_{xy}=N^{-1/2}e_N(-\overline8(3x^2-2xy+3y^2))\), comparison of \(MT(a,b)\) and \(T(c,d)M\) after multiplication of exponents by \(8\) gives the same polynomial modulo \(N\) when \((c,d)=(3a+4b,2a+3b)\). No metaplectic phase survives conjugation. Integer \(N\) need only be odd. In raw coordinates \(4000 c_{(l,k)}\) comes from \(4000 \cos(14\pi q)-400\) plus the product of \(4r(q)\) with \(100+10\sin(2\pi q)+10\cos(2\pi p-\alpha_0)\), \(e^{i\alpha_0}=(-3+4i)/5\). In particular the \(l=+1\) multiplier of \(4r\) is \(-3-4i\); there is **no** plane half-shift factor \((-1)^{kl}\). This checks the raw coefficient signs independently.

Write \((1+\sqrt2)^j=h_j+v_j\sqrt2\). Squaring gives \(a_j=h_j^2+2v_j^2,\ b_j=2h_jv_j\) in \(S^j\). Since \(h_j^2-2v_j^2=(-1)^j\), \(\gcd(a_j-1,b_j)\) equals \(2h_j\) for odd \(j\), \(2v_j\) for even \(j\). In particular \(N=h_{105}\) or \(N=v_{108}/4\). For any odd prime \(\ell\mid a_j-1\), one has \(\ell\nmid a_j+1\), hence \(\operatorname{ord}_\ell(a_j-1)=2\operatorname{ord}_\ell b_j\). Both Smith factors therefore have the same gcd \(g_j=\gcd(N,a_j-1,b_j)\) with \(N\), so there are \(g_j^2\) fixed Weyl labels. The trace of the conjugation operator equals the unnormalized squared trace. For \(M^j\) each fixed label contributes \(1\), whereas for \(T(w)M^j\) each contributes a phase. This gives
\[
 |\operatorname{Tr}M^j|=g_j,\qquad
 |\operatorname{Tr}T(w)M^j|\le g_j .
\]
Since \(S^R=I\bmod N\), a fixed label for \(S^j\) is fixed for \(S^{\gcd(j,R)}\) by Bézout. The strict maximal \(g_j\) for \(0<j<R\) is \(12477253282759\) at \(j=35,70\), respectively \(82663163018885960315\) at \(j=54\). In particular no shorter return is scalar. Conversely, \(M^R\) commutes with the Weyl basis and is exactly scalar. Equivalently the twirl \(B\mapsto R^{-1}\sum_{j=0}^{R-1}M^jBM^{-j}\) is the orthogonal projection onto the **full commutant** of \(M\), not onto scalars alone; its scalar coefficient is the zero Weyl label. That coefficient vanishes for \(B=A\). The replay also verifies \(\operatorname{tr}Q^2=1650797/(4000000R)\), \(\mathrm{tr}=\mathrm{Tr}/N\).

## 2. Block and grid estimates

With \(t=N\tau,\ \beta=N^2\tau,\ L=593/500\), write \(V=e^{itQ}M\). The ordered product \(U^R M^{-R}\) and \(V^R M^{-R}\) both have derivative \(iRQ\) at 0. Their real second derivatives have norm at most \(R^2L^2\) each for every real \(t\), by the product rule and unitarity. Hence the block error is \(\le R^2 L^2t^2\). Whole blocks and a remainder give
\[
  \max_{m\le2N}\|U^m-V^m\|\le D=2NRL^2t^2+2RLt .
\]
This slightly improves the safe original expression. The off-resonance bound for \(V\) is \(G=(\max g_j/N)e^{2\beta L}\), since \(Q\) commutes with \(M\) and its Weyl coefficient norm is \(\le L\). Here \(2\beta L<9\) and \(e<11/4\). For resonant clocks the scalar \(M^m\) drops out of the absolute trace, leaving \(f(m/N)=|\operatorname{tr}e^{i\beta(m/N)Q}|^2\), with \(\sup|f'|\le2L\beta\). The cumulative grid discrepancy on \((1,x]\) is \(\le R/N\). Integration by parts gives total error
\[
 \left|E_R-\int_1^2f(x)\,dx\right|
   \le 2RD+RG^2+(2L\beta+1)R/N.
\]
Use the original sphere-geodesic lower polynomial and the global cosine upper polynomial. The fourth term in the upper is \((31/120)\beta^4(2\,\operatorname{tr}Q^4+6(\operatorname{tr}Q^2)^2)\). The original separate-antipodal-list upper is valid too.

## 3. Stronger fourth moment by grouping the full convolution

Combining all overlapping labels first produces **30** distinct \(S\)-orbits of length \(R\). Write \(c_v\) for their combined coefficients at representatives \(v\), so \(Q=R^{-1}\sum_v c_v\sum_{j=0}^{R-1}T(S^jv)\). For an output orbit \(O\) of length \(d_O\mid R\), set
\[
     B_O=\sum_{v,w}\sum_{j=0}^{R-1}
         |c_v|\,|c_w|\,{\bf1}_{v+S^jw\in O}.
\]
Each relative-lag triple contributes \(R\) ordered pairs before the \(R^{-2}\) normalization in \(Q^2\). On varying the common rotation, every label of \(O\) occurs \(R/d_O\) times. Ignoring the unit Weyl phases, its coefficient magnitude is at most \(B_O/(R d_O)\). Orthogonality therefore gives
\[
     \operatorname{tr}Q^4=\|Q^2\|_{2,\operatorname{tr}}^2
       \le R^{-2}\sum_O B_O^2/d_O .
\]
This formula includes zero and **all shorter output orbits**. In the replay \(|c_v|\) is rounded upwards on the rational grid of denominator \(4000\cdot10^8\); no trigonometric floating-point arithmetic enters. The resulting bounds are \(0.000046162395646\) and \(0.000043638251679\), respectively.

## 4. Prefix scope

At \(10^{60}+7\), the separate \(q=156\) prefix and C1 arithmetic in the original replay also pass. The pressure inequalities for locating \(q\) are independent analytic inputs. The high- and low-energy spectra in that argument are **comparison** spectra, not evaluations of the actual band there. For the finite high construction, each near-aligned group can be rotated by \(<N^{-4}\), contributing normalized error \(O(N^{-2})<1/N\) when \(|M|\le N^2\) and \(H=N\). The reserve \(n\)-gon changes the normalized trace by at most \(n/N\). For the low construction the angle warp gradient \(<10^{-8}\) preserves spacing \(>6/N\); the translated Fejér row bound and the stated constants are valid.

## 5. Independent exact replay

Standard library. All inequalities are rational or integer; final floating outputs are diagnostics only.

The standalone rational replay is linked in the claim ledger.

Exact check, diagnostic decimal output:

```json
[
  {
    "N": 7769927470067109254612252866121474934193,
    "R": 105,
    "egorov_tests": 800,
    "err": 7.006510867951441e-36,
    "fourth": 4.616239564593853e-05,
    "lower": 0.9966616033597636,
    "off_res_upper": 1.444429238100994e-23,
    "peak": 12477253282759,
    "sum_orbits": 46415,
    "upper": 0.9966637137751764
  },
  {
    "N": 19327204043555040941574116445308350591185,
    "R": 108,
    "egorov_tests": 800,
    "err": 1.599028204610125e-31,
    "fourth": 4.363825167834068e-05,
    "lower": 0.881341076290108,
    "off_res_upper": 3.847133276774676e-17,
    "peak": 82663163018885960315,
    "sum_orbits": 47780,
    "upper": 0.8843840915058667
  }
]
```
