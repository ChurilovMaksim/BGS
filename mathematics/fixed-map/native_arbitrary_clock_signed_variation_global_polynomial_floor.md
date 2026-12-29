# Remove the remaining degree-profile restriction from the arbitrary-clock signed variation law

Use 1306edefc74ed8b18f13a01df16edcfa9967654074795e8b23857833f666d045 with its exact true multiclock generating function and cone-adapted coefficient estimate (3), and the all-x frozen floor in b981a3dd3b243cedc47371205e21d3dfdaead5195298dfed0f7c7e90fc946004, eq. (5). For any k distinct true clocks m_i in the native all-odd band N<m_i<2N and every r_i≥1, R=Σ r_i, the full signed-sector variation, sign-tag and product law in 1306 holds under the **sole** degree-growth condition
\[
                           k\log(2+R)=o(N).
\]
No short block, total actual Gram bound, sum of square-root orders, or density assumption remains. The per-binomial coefficient error (3) and the exponentially small relative variation error (2) in that theorem keep their same form. In particular any O(N/log² N) distinct actual clocks and any uniformly polynomial orders are admissible, even if scattered throughout the full band.

**Proof.** The previous moving-arc proof of (4) can be replaced by an exact uniform **weighted Christoffel–Darboux floor**. For 4≤x≤4n take a=floor(x/4)≤n, a≥1. The frozen floor from the independently checked radical-free theorem is
\[
            V_a(x)\ge e^{B(a,x)}/(e^2x)\ge e^{x/2-4}/x .
\]
Here B(a,x)=a(1+ρ−logρ)≥2a for 0<ρ≤1 and 2a≥x/2−2. This lower uses an earlier polynomial from the finite CD sum, not a pointwise asymptotic or a zero-avoidance claim. The exact diagonal CD identity of ce000c73, eq. (4), therefore yields
\[
 \max(|L_n(x)|,|L_{n+1}(x)|)
    \ge \frac{e^{x/2-4}}{x\sqrt{4(n+1)^2/x+(n+1)}}
    \ge c\frac{e^{x/2}}{(1+n)^2}
\]
because x≤4n and x≥4. For 0≤x<4 the same bound follows from the unweighted uniform polynomial floor in ce000c73 since e^{x/2}≤e². Therefore this weighted adjacent floor holds for all 0≤x≤4n, including the full turning region.

For any r≥2 and x≤2r, choose n=ceil(r/2), n+1≤r. The binomials at n and n+1 are each at least c2^r/(1+r), with an absolute c>0 (adjacent ratio to the upper middle mode is at least 1/3 for r≥3 and the r=2 case direct). Thus
\[
            H_r(x)\ge c2^r e^{x/2}/(1+r)^3.
\]
For r=1 and x≤2 use H_r≥1 and change c. As in 1306, E_r(x)≤(r+1)2^r e^{x/2} for x≤2r. For x≥2r use exact residual H_r≥x^r/r! and elementary envelope maximization E_r≤(r+1)e^r(x/r)^r; Stirling gives polynomial loss there too. Hence
\[
                       E_r(x)/H_r(x)\le C(1+r)^4
                       \quad\text{for all }r≥1,\ x≥0.
\]
Apply the 1306 per-coefficient estimate and sum over all q,h: (R+1)e^{-c_0N}∏ E_{r_i}(x_i). Divide by the ideal variation ∏ H_{r_i}(x_i); the loss exp[O(k log(2+R))] is exp(o(N)). This proves exponential relative error. Sign-tag and normalization use the identical l1 argument in d7573030. No new analytic approximation is involved in this strengthening, only the previously verified finite-polynomial recurrence and CD lower.

The strengthening has no inference about the original order-one trace statistic, −4/3 or Sine₂. The factorization is of *complete signed-sector variation* with actual x_i as deterministic parameters; independence of the physical eigenvalue processes or these trace magnitudes is not implied.
