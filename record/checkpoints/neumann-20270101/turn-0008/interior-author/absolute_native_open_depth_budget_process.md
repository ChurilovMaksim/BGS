# The absolute depth budget and its full fluctuations at actual fixed coupling

For the rank-one literal tower, radius 0<r<R_imp and genuine short physical preparation of 837a1616, set
\[
 A_{N,v}(r)=\frac1N\sum_{j=1}^N \min\{-N\log r,-N\log|\lambda_j|\}
                -\tfrac12\log N+\log r.
\]
Here lambda_j are the genuine compression roots with multiplicity plus one compulsory disk-center zero, and exact dark unit roots have depth zero. For any compact interval strictly inside (0,R_imp), as a real continuous process the actual A converges in law to
\[
            A(r)=-\frac1{2\pi}\int_0^{2\pi}\log|\mathcal F(r e^{i\theta})|\,d\theta,
\]
where \(\mathcal F(z)=\sum_{j\ge0} Z_jz^j\) is the disk power series with iid standard circular complex Gaussians. The supremum over each such interval has uniformly integrable moments of every positive fixed order. The same convergence in law and all moments holds almost surely for one frozen basis averaged over its distinct physical rank-one ports. In particular with \(J_{N,v}(y)=N^{-1}\sum_j\min(y,-N\log|\lambda_j|)\), entirely for the **unchanged literal** fixed-strength tower,
\[
  \mathbb E_v J_{N,v}(-N\log r)
    =\tfrac12\log N-\log r+\tfrac12\log(1-r^2)+\tfrac12\gamma_{\rm Euler}+o(1).
                                                                            \tag{1}
\]
The O(1) fluctuations do not self-average for a single prepared port. Their limiting covariance is
\[
 \operatorname{Cov}(A(s),A(r))=\frac1{8\pi}\int_0^{2\pi}
  \operatorname{Li}_2\!\left(\frac{(1-r^2)(1-s^2)}{|1-rs e^{it}|^2}\right)dt .  \tag{2}
\]
There is no claim at r=0 or as r migrates to the unit circle. The weak law for interior zeros alone would not give (1), even abstractly: multiplication of an analytic field by a tiny nonzero random scalar preserves every interior count. The proof bounds precisely this missing absolute normalization for the genuinely prepared field, without requiring that its first coefficient be nonzero on each finite realization.

## 1. Negative logarithmic averages: absolute normalization survives the discrete design

Use \(g(0)=1\), \(F_N(z)=\sqrt N(g(z)-1)/z\) as in TRACE2042 and 837a1616. Since \(S=zF_N/(\sqrt N g)\) and the circle mean of \(\log|g|\) is zero by Jensen (no disk zeros),
\[
             A_{N,v}(r)=-\int\log|F_N(r e^{it})|\,dt/(2\pi).                     \tag{3}
\]
The case of isolated zeros on the circle is included by ordinary log integrability. This is finite: the field is not identically zero for a finite nonempty positive atomic measure. More explicitly write the monic closed characteristic polynomial \(p(t)=\sum_{j=0}^N a_j t^j\); each eigenvalue has unit modulus, so \(|a_0|=1\) and \(\sum|a_j|\le2^N\). Integrating \(p(\lambda)=0\) against the marks and using \(c_0=1\) yields
\[
                       \max_{1\le h\le N}|c_h|\ge 2^{-N}.                         \tag{4}
\]

The normalized analytic supremum \(K=1+\sup_{|z|\le r}|F_N(z)|\) has all fixed moments uniformly on this actual disk by the deterministic pressure and uniform centered moments in TRACE2042 and its improved-radius companion. If A_{N,v}(r)>=m, suppose first that \(\log K\le\eta m\) for a fixed sufficiently small eta>0. For \(|z|\le r/2\), subharmonicity bounds \(\log|F_N(z)|\) above by its boundary logarithm weighted by the disk Poisson kernel, lying between 1/3 and 3. Therefore
\[
     \sup_{|z|\le r/2}\log|F_N(z)|\le -m/3+(3-1/3)\eta m\le -m/6 .
\]
This estimate follows also by first taking a radius off the finite zero set and passing to the boundary. Cauchy's estimate now gives \(\sqrt N |c_h|\le e^{-m/6}(2/r)^{h-1}\), particularly up to \(h=2\lfloor cm\rfloor\) with small fixed c and a positive fixed exponential rate a. As in 837a1616 §3 for (7), split m at a large multiple of log N. Below it the actual short unweighted trace gives the well-conditioned cosine row Gram; above it the marked positive cosine Gram prevents rank deficiency. Thus a deterministic real row projection of rank \(L\asymp m\) certifies \(\|P e\|^2\le L/4\) except on \(K>e^{\eta m}\). There is no gap when m>N: by (4) and the Cauchy bound up to h=N the good event is impossible for \(m>C_r N\); for \(m\le C_r N\) choose c small enough that \(2\lfloor cm\rfloor\le N\) throughout. The separate large-K probability has every exponential-in-m fixed Markov bound from its fixed moments. In particular for every k, uniformly over actual N large,
\[
           \Pr(A_{N,v}(r)\ge m)\le C_{r,k}(1+m)^{-k},\qquad m\ge1.                \tag{5}
\]
The negative part of A is bounded by log K. The proof supplies the same polynomial certificate as 837a1616 (8) with its deterministic projected Gram and bounded-moment quadratic analytic-supremum majorant. For m>C_r N use only the analytic-supremum term. Thus the same two-column normalized-projector covariance and summable tail argument of 837a1616 §4 apply to (5): all powers of |A| are almost surely empirically UI in the single frozen physical basis. For its negative part one can use the almost surely bounded empirical higher moments of the quadratic supremum majorant, obtained by its same two-column Gram comparison applied to higher fixed powers and geometrically summed clocks. Alternatively \(\Pr(\log K>m)\) is directly certified by \(e^{-m}T_i\) as in (8).

## 2. Functional limit, mean and covariance

The analytic field F_N is known from TRACE2042 to converge on all compact subdisks of R_imp to the stated actual complex Gaussian series, both over one physical pulse and weakly among the columns of one frozen basis. On any nonempty compact radius interval [s,r] inside this domain the map of nonidentically-zero analytic functions to their *whole radial circle log mean* is continuous in the uniform interval norm under locally uniform convergence. To verify this choose a larger enclosing disk with zero-free boundary for the limiting field; all interior zeros can be matched with multiplicity, and the remaining nonvanishing analytic factors converge uniformly with their logarithmic moduli on the desired compact disk. Each zero contributes \(\log\max(\rho,|a|)\) at radius rho in [s,r], Lipschitz in the root radius with constant 1/s there. This includes a possible limiting zero at the center and crossings of observation radii. Minus this circle mean is nonincreasing by Jensen, so its absolute supremum on an interval is bounded by the maximum of the two absolute endpoint values. Uniform and empirical UI from (5) now prove the claimed functional convergence and convergence of expectations of any continuous functional with polynomial growth in this supremum norm. The Gaussian field on a fixed radius is pointwise circular complex normal with variance 1/(1-r²). Since the squared modulus of a standard circular complex normal is unit exponential, the circle expectation gives exactly (1).

For completeness derive (2) without treating nearby points as independent. For standard circular complex normal Z let U=|Z|² with unit exponential law and L_k its ordinary orthonormal Laguerre polynomials. The generating series \(\sum_{k\ge0}L_k(u)t^k=(1-t)^{-1}\exp[-ut/(1-t)]\) integrated against the exponential weight and \(\log u\) gives \(-\gamma_{\rm Euler}+\log(1-t)\). Thus \(\log|Z|=-\gamma_{\rm Euler}/2-\tfrac12\sum_{k\ge1}L_k(U)/k\) in L², using standard Laguerre completeness (alternatively check equality of the squared norms via the exponential log variance \(\zeta(2)\) and \(\sum k^{-2}=\zeta(2)\)). For two jointly proper normalized Gaussians with correlation c, the Gaussian two-coordinate Laplace transform \(E e^{-pU-qV}=[(1+p)(1+q)-|c|^2pq]^{-1}\) inserted in both generating series yields \(E L_j(U)L_k(V)=\delta_{jk}|c|^{2k}\), also by continuity when |c|=1. Hence the covariance of the two log moduli is \(\operatorname{Li}_2(|c|^2)/4\). Insert the normalized disk covariance \(|c|^2=(1-r^2)(1-s^2)/|1-rs e^{it}|^2\) and integrate the shared angular difference, proving (2). In particular this covariance is strictly positive even on a single radius, despite the true annealed and basis-averaged statements (1).
