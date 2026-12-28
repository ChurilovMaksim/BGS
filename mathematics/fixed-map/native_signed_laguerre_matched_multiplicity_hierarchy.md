# Actual signed all-multiplicity orbit strata have a universal Laguerre normal form

Keep the literal W6 root amplitudes, all odd N, N<m<2N, and exact original physical U_N of 1543a088100cb922b16d08f14e0c2128ebdac0f1dcfd41c7fa14d54204556cec. For a genuine orbit γ of least period d_γ let z_γ=d_γ β_γ be its complex orbit amplitude, so
\[
 S=\sum_\gamma z_\gamma=\operatorname{Tr}U_N^m
\quad\text{up to a common scalar},\qquad
 A=\sum_\gamma |z_\gamma|^2=m(1+O(e^{-c m})),\quad
 \max_\gamma |z_\gamma|\le C m5^{-m/2}.
\]
The literal common scalar cancels from every balanced term. Define x=|S|²/A. For an ordered r-positive and r-negative tuple of actual roots, let n^+_γ,n^-_γ be the multiplicities of its genuine orbit label on the two shores. Write
\[
 j=\sum_\gamma \min(n^+_\gamma,n^-_\gamma)\in\{0,\ldots,r\}.
\]
Let C_{r,j} denote the complete signed subtotal with this exact value of j, including proper repeats. No witness labeling or independent-phase approximation occurs. The subsets are disjoint, j=r is exactly the hard matched multiset, and j=0 means no genuine orbit label is shared between the shores.

**Theorem.** Uniformly for every j=0,...,r, and every r=o(m), there is an absolute c_0>0 (after a sufficiently large index along any such r sequence) such that
\[
 \left|\frac{C_{r,j}}{r!A^r}
       -{r\choose j}(-1)^{r-j}L_{r-j}(x)\right|
       \le e^{-c_0m},                                                     \tag{1}
\]
where L_q(x)=\sum_{k=0}^q {q\choose k}(-x)^k/k! is the ordinary Laguerre polynomial. More strongly the entire matched-multiplicity polynomial satisfies
\[
 \sup_{|t|\le 1}\left|
 \frac{\sum_{j=0}^r t^j C_{r,j}}{r!A^r}
  -\sum_{j=0}^r t^j{r\choose j}(-1)^{r-j}L_{r-j}(x)
 \right|\le e^{-c_0m}.                                                    \tag{2}
\]
An explicit error before taking r=o(m) is
\[
 C\,(1+r)^2 \frac{\max_\gamma|z_\gamma|}{\sqrt A}
 \exp\big(2|S|\sqrt{r/A}+2r\big)                                         \tag{3}
\]
whenever the numerator smallness condition
C r^{3/2}\max_\gamma|z_\gamma|/\sqrt A \le1
holds. Thus (1)–(2) also cover a fixed sufficiently small positive linear fraction r≤c_1m, by |S|≤N<m and A~m. The bound is absolute at the natural entire Wick scale, not relative near a zero of a Laguerre polynomial.

**Proof.** Every root choice on an orbit supplies its complex amplitude and exactly d_γ choices; summing these labels first gives z_γ. Define the finite product of entire functions in complex u,v, with t as a bounded complex parameter,
\[
 F(u,v,t)=\prod_\gamma f_\gamma(u,v,t),\qquad
 f_\gamma=\sum_{a,b\ge0}
       \frac{(z_\gamma u)^a(\bar z_\gamma v)^b}{a!b!}t^{\min(a,b)} .
\]
For |t|≤1 the double series is absolutely convergent at every u,v. The coefficient identity
\[
 (r!)^2[u^rv^r]F=\sum_{j=0}^r t^j C_{r,j}                               \tag{4}
\]
is exact, including the factorial factors from ordered tuples at each shore. No independence of the phases is invoked; x depends on the one actual trace.

Put R=√(r/A) for r≥1 and |u|,|v|≤R. If δ_γ=R|z_γ|≤1/16, the degree ≥3 total of f_γ is bounded in absolute value by Cδ_γ³ uniformly in |t|≤1, by the exponential product series. In particular |f_γ−1|≤3δ_γ<1/2. Its analytic logarithm through 1 is unambiguously defined by the convergent Taylor series; expansion through order two gives
\[
 \log f_\gamma = z_\gamma u+\bar z_\gamma v+
                     (t-1)|z_\gamma|^2uv+O(\delta_\gamma^3).
\]
The terms (z_γ u)^2/2 and (bar z_γ v)^2/2 cancel in the logarithm; the mixed term changes from t to t−1. Sum over the actual finite set of orbits and exponentiate:
\[
 F=\exp(Su+\bar S v+(t-1)Auv+E),\qquad
 |E|\le C R^3 A\max|z_\gamma|.
\]
Under the smallness condition this gives
\[
 |F-\exp(Su+\bar S v+(t-1)Auv)|
 \le C r^{3/2}\frac{\max |z_\gamma|}{\sqrt A}
     \exp(2|S|R+2r).
\]
Double Cauchy coefficient extraction and (4), divided by r!A^r, multiply the right side by r!/r^r≤1. This proves an error at most (3) (even the prefactor (1+r)^2 can be slightly sharpened). The exponential from R is exp(O(√(rm)+r)), which is exp(o(m)) for r=o(m) by physical cap |S|≤N. The exponentially small maximal orbit amplitude beats it, giving (2) with a fixed c_0>0. For sufficiently small fixed r/m the same exponent is bounded by an arbitrarily small fixed multiple of m, proving the claimed additional range. Fourier coefficient extraction at |t|=1 gives (1) with the same absolute error.

Finally expand the explicit exponential as exp(Su+bar S v−Auv)exp(t Auv). The coefficient of t^j u^r v^r, multiplied by (r!)²/(r!A^r), is exactly
\[
 \frac{r!}{j!}\sum_{\ell=0}^{r-j}
   \frac{(-1)^\ell x^{r-j-\ell}}{\ell!(r-j-\ell)!^2}
   ={r\choose j}(-1)^{r-j}L_{r-j}(x).
\]
This is (1)–(2). The r=0 empty word is exact. The sum over j is x^r/r!, as required by the original unmarked moment, not a random-phase law.

**Consequences and boundary.** The genuine signed layer with exactly one unmatched copy on each shore has normalized mass r(x−1)+O(e^{-c_0m}), and the fully orbit-disjoint signed layer has normalized mass (−1)^r L_r(x)+O(e^{-c_0m}). In particular if a true clock subsequence has x≤1−ε then the first layer itself, not just their full union, is uniformly negative; conversely x≥1+ε makes it positive. Higher layers calibrate to explicit signed polynomials of x, not to independent positive Wick terms. This supplies a precise all-multiplicity signed reduction and shows why discarding every positive absolute unmatched orbit configuration cannot determine the physical pair statistic: the remaining signed layers are fixed by the same unknown |Tr U_N^m|²/A. It does NOT prove that x approaches a prescribed value at any Heisenberg clock; no clock expectation, Sine₂, random phase, or original −4/3 value is asserted. It is separate from 1543a088's unconditional saturation at r≥(e+δ)N²/m, outside the small-linear-order range of this particular coefficient method.
