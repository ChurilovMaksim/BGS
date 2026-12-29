# Actual multiple fixed-point insertion cancellation already occurs between bins on each common source family

Keep the original literal zero-character native map \(F=C_\tau L,\ \tau=10^{-80}\), \(N=41^n\), unchanged canonical squared tent \(w\), and exact full W6 primitive traces. Inherit all geometric definitions of the fixed-\(k\) multiple-insertion theorem `native_multiple_fixed_point_insertions_polynomial_signed_compensation.md`: fixed true fixed point \(p\), fixed positive \(k\), critical insertion length \(r=\lceil\log N/\log\lambda_p\rceil+b\), two-sided aperture \(B\), sources \(\mathcal H_d\) of period \(d=m-kr\), unordered well-separated site sets \(\mathcal L_\eta\), exact target primitives \(\gamma(\eta,S)\), and eight bins \(\mathcal L_{\eta,a}\) of the explicit local ribbon sum. Use its same \(r,b\) and fixed macroscopic site separation \(\ell=\lfloor\kappa_k d\rfloor\). No additional exclusion of source or target orbits is imposed. Write \(\mathcal S_{k,N}\) for its positive same-bin selected signed subtotal, which is \(\Theta_k(N^k)\).

**Theorem.** The actual full ordered distinct-target first-lap same-source subtotal, without any phase bin selection, is
\[
 \mathcal Q_{k,N}
   ={1\over N^2}\sum_{m\in I_N} w(m/N)m^2
       \sum_{\eta\in\mathcal H_d}
         \sum_{\substack{S,T\in\mathcal L_\eta\\S\ne T}}
                    \beta_{\gamma(\eta,S)}\overline{\beta_{\gamma(\eta,T)}}
           =o(N^k).
 \tag{1}
\]
Hence the complementary pairs from **different bins but the same source family**, with no pairs from different sources or other geometric sectors, already satisfy
\[
          \mathcal Q_{k,N}-\mathcal S_{k,N}
                  =-\mathcal S_{k,N}(1+o(1)).
 \tag{2}
\]
This is a physical internal cancellation mechanism at every fixed polynomial order: actual same-source cross-bin pairs cancel their own coherent same-bin sector at leading order. It does not rely on an upper bound for the complete canonical form factor or on cancellation against unrelated source families. It does not assert a cancellation for each individual source, a growing-\(k\) limit, or the remaining order-one canonical value.

## 1. Uniform physical local amplitude factorization

Retain the true product chart \(\Psi_p(u,s)\) and area density \(q_p\), and the actual isolated insertion \(y_r(x)=\Psi_p(u/\lambda_p^r,s)\) for \(x=\Psi_p(u,s)\in B\). The end of the splice is \(F^r y_r(x)=\Psi_p(u,s/\lambda_p^r)\). Let \(\phi=\log J^u F\), the actual Hölder unstable roof used in the pressure-zero partition. Define the real local relative log multiplier
\[
 \begin{split}
 D_r(x)={}&\sum_{j<0}[\phi(F^j y_r(x))-\phi(F^j x)]\\
 &+\sum_{j=0}^{r-1}[\phi(F^j y_r(x))-\phi(p)]\\
 &+\sum_{j\ge r}[\phi(F^j y_r(x))-\phi(F^{j-r}x)] .
 \end{split}
 \tag{3}
\]
The two tails track along respectively the unstable and stable physical leaves, with exponentially decaying errors. The middle chart trajectory has unstable label \(u\lambda_p^{j-r}\), stable label \(s\lambda_p^{-j}\); its distance to \(p\) decays geometrically from the two ends. Consequently the three sums in (3) have uniformly bounded total absolute value after taking the fixed positive Hölder power of \(\phi\). In particular \(\sup_{x\in B}|D_r(x)|\le C\) independently of \(r\).

For a common fixed positive exponent \(\sigma\), these sums have \(\|D_r\|_{C^\sigma(B)}\le C(1+r)\). Here the chart maps \(x\mapsto y_r(x)\) and \(x\mapsto F^r y_r(x)\) are uniformly Lipschitz, since the rescalings are contractions and the chart/inverse are \(C^1\) on the fixed small rectangle. The same is true of each middle map \(x\mapsto\Psi_p(u\lambda_p^{j-r},s\lambda_p^{-j})\). Each middle summand thus has a common Hölder norm and summing \(r\) of them costs \(O(r)\). For either tail at distance \(a\ge0\), its value is bounded by \(Ce^{-ca}\) by hyperbolic tracking and its Hölder seminorm by \(Ce^{C'a}\) by the uniform Lipschitz bounds on finite iterates of the fixed smooth map. For two inputs at distance \(\delta\), bound the termwise difference by \(C\min(e^{-ca},e^{C'a}\delta^\alpha)\) where \(\alpha>0\) is a Hölder exponent of \(\phi\). Splitting at a sufficiently small fixed multiple of \(\log(1/\delta)\) and summing gives a common reduced positive Hölder exponent for the whole tail. This proves the claimed regularity with no differentiability of transverse stable holonomies.

For the actual finite target with the \(k\) disjoint insertion collars separated by \(\ell\asymp_k d\), the same isolated-vs-finite comparison as in the multi-insertion proof gives
\[
 \log\Lambda_{\gamma(\eta,S)}
       =\log\Lambda_\eta+kr\log\lambda_p+\sum_{x\in S}D_r(x)
                          +O_k(m e^{-c_kd}).
 \tag{4}
\]
Indeed on each inserted segment and adjacent inner collars the finite and corresponding isolated shadow differ exponentially by the two-ended cone estimate, with proportional source-collar buffers. Outside all those collars the tracking error to the uninterrupted reference is already exponential. Summation of the Hölder roof differences therefore gives the sum of (3) with only an exponentially small finite-shadow and missing-tail error. In (4) the unperturbed reference sums count the source once and \(kr\) fixed-point dates, not \(k\) copies of the source. Lower the exponential constant to absorb the fixed Hölder power.

Put \(a_r(x)=\exp(-D_r(x)/2)\). It is bounded above and below by positive fixed constants and has fixed Hölder norm \(O(1+r)\). The exact W6 ground modulus comparison of TRACE1221 gives the actual target modulus relative to \(\Lambda_\gamma^{-1/2}\) with multiplicative \(\exp(O(m/N^2))=1+O(1/N)\); the actual full primitive trace differs from the nonzero ground scalar by relative \(O(.175)^m\). Use also the already established actual multi-insertion action formula and exact W6 angular correction:
\[
 A_\gamma=A_\eta+kr A_p+\sum_{x\in S}\Delta_r(x)+O_k(m e^{-c_kd}),
 \qquad
 \Delta_r(x)=\pm\int_{u/\lambda_p^r}^{u}\int_0^s q_p(v,t)\,dt\,dv .
\]
The physical smooth angular representative \(I_h\) of TRACE629 has Hölder norm \(O(h)\), \(h=(2\pi N)^{-1}\), so its shadow sum differs from the common source and \(kr\) fixed-point sum by \(O_k(h)\). The true scalar W6 calibration and source phase factor are common to all targets of this source. Combining these inputs with (4), for some actual common unit phase \(\Omega_{\eta,N}\) we have the **relative complex** approximation
\[
 \beta_{\gamma(\eta,S)}
       =\Omega_{\eta,N}\rho_\eta^{1/2}\lambda_p^{-kr/2}
          \prod_{x\in S}\big[a_r(x)e^{2\pi iN\Delta_r(x)}\big]
           (1+O_k(N^{-1}))
 \tag{5}
\]
uniformly over all plateau clocks, eligible source site sets, and original dimensions. The action error multiplied by \(N\) remains exponentially small, and all nonzero local magnitudes are bounded away from zero relative to the displayed factor. This is a true physical amplitude factorization only for these separated insertions; no general factorization of the unmarked trace is assumed.

## 2. A uniformly oscillatory physical aperture observable

Define on the actual physical manifold the observable
\[
                 g_N(x)={\bf1}_B(x)a_r(x)e^{2\pi iN\Delta_r(x)} .
 \tag{6}
\]
We prove its mean under the classical pressure-zero invariant law \(\mu=dx\) tends to zero, with uniformly bounded sup norm. On each signed rectangle of the two-sided aperture the local coordinates obey \(|u|\ge a_u\delta_u>0\). The derivative in the stable variable of the ribbon area is
\[
       \partial_s\Delta_r(u,s)
                  =\pm\int_{u/\lambda_p^r}^u q_p(v,s)\,dv .
\]
The positive continuous density \(q_p\) has uniform upper and positive lower bounds and fixed Hölder norm on the compact chart. For all \(r\ge1\) this derivative has constant sign on each signed rectangle, is bounded away from zero by a fixed constant, and is uniformly Hölder in \(s\). For each fixed \(u\) change variable \(t=\Delta_r(u,s)\) on the fixed stable interval (split positive and negative stable intervals). Its inverse is uniformly Lipschitz, and the transformed density
\[
       \frac{a_r(u,s(t))q_p(u,s(t))}
            {|\partial_s\Delta_r(u,s(t))|}
\]
has uniformly bounded sup norm and \(C^\sigma\) norm \(O(1+r)\) for some \(\sigma>0\), after reducing the exponent if necessary. Extend it by zero outside its finite interval. Translation by \(h_0=1/(2N)\) changes its \(L^1\) norm by at most \(C(1+r)h_0^\sigma+Ch_0\): in the overlapping interior use Hölder regularity, and the two boundary strips have total length \(O(h_0)\) and bounded height. Since \(e^{2\pi iNh_0}=-1\), the absolute Fourier integral at frequency \(N\) is at most half this translation difference. Integrate over the fixed allowed \(u\)-intervals to obtain
\[
                    |\mu g_N|\le C(1+r)N^{-\sigma}=o(1).
 \tag{7}
\]
This is actual geometric nonstationary phase, not a random phase approximation. It holds at the critical length \(r=O(\log N)\), even though \(N(\Delta_r-\Delta_\infty)\) need not tend to zero in that regime.

## 3. Vanishing normalized periodic block sums for the actual pressure-zero law

Let \(\nu_d\) be the normalized positive stability-weighted law on all actual rooted \(F^d\)-fixed points, with weights \(\rho_d\); its total before normalization tends to one. The native periodic equidistribution theorem and area Hölder mixing used in the critical homoclinic W6 theorem give, for a common fixed lower Hölder exponent, exponential periodic comparison and exponential area covariance for Hölder observables. We use both only after controlling the \(N\)-dependent cutoff.

Smooth the sharp aperture in (6) by a Lipschitz cutoff \(\chi_N\) inside \(B\) differing from \({\bf1}_B\) only in a boundary layer of width \(N^{-10}\) in chart coordinates. A positive smooth majorant of that layer has area \(O(N^{-10})\) and fixed Hölder norm polynomial in \(N\). Extend the resulting \(\widetilde g_N=\chi_N a_r e^{2\pi iN\Delta_r}\) by zero; within the aperture all factors have a polynomial fixed Hölder norm (the local phase is uniformly Lipschitz before multiplication by \(N\)), and the cutoff vanishes at the boundary, so this extension has polynomial Hölder norm as well. It is uniformly bounded. Actual periodic equidistribution gives
\(\int |g_N-\widetilde g_N|^2\,d\nu_d=O(N^{-10})+e^{-cd}\operatorname{poly}(N)\), uniformly on \(d\asymp N\). The same holds for \(\mu\). Thus (7) holds also for \(\widetilde g_N\).

By the established area mixing bound, the absolute complex covariance of the centered \(\widetilde g_N\) at lag \(j\) is bounded by \(C\min(1,N^C e^{-cj})\). Its sum over lags is \(O(\log N)\). For \(b_d=\lfloor\sqrt d\rfloor\), area mean-square of its centered block average of length \(b_d\) is therefore \(O(\log N/b_d)\). The nonnegative test given by its squared modulus is Hölder with norm at most \(\operatorname{poly}(N)e^{C b_d}\), by the fixed map's Lipschitz iterate bound. Actual exponential stability-weighted periodic equidistribution transfers this block mean-square bound to \(\nu_d\), with negligible error as \(d\asymp N\). This avoids applying an uncontrolled test of length comparable to the full period. By invariance the same block bound holds at every block start. Returning from \(\widetilde g_N\) to \(g_N\) in block averages costs \(O(N^{-5})+o(1)\) in \(L^2(\nu_d)\) by the triangle inequality and the cutoff estimate.

Every consecutive block \(I\) of dates in \(\{0,\ldots,d-1\}\) can be divided into complete \(b_d\)-blocks and one residual of at most \(b_d\) bounded terms. It follows by the \(L^2\) triangle inequality and (7) that uniformly over the start and length,
\[
 \left\|d^{-1}\sum_{j\in I} g_N(F^j x)\right\|_{L^2(\nu_d)}=o(1).
 \tag{8}
\]
The estimate is also uniform for all canonical clocks, since \(d\asymp N\) throughout. The uniform sup norm of every such normalized block sum is bounded by a fixed constant.

## 4. The exact macroscopic separation mask

For any rooted \(F^d\)-fixed base \(x\), define
\[
 E_{d,k}(x)=d^{-k}\sum_{\substack{S\subset\{0,\ldots,d-1\}\\
                      |S|=k,\ {\rm cyclic\ pair\ distances}\ge\ell}}
                  \prod_{j\in S}g_N(F^j x) .
 \tag{9}
\]
The aperture factors in \(g_N\) make the surviving terms exactly the site sets of the original construction when \(x\) belongs to an eligible source. This quantity is unchanged by cyclic re-rooting. We claim uniformly in \(d\asymp N\),
\[
                         \|E_{d,k}\|_{L^2(\nu_d)}=o(1).
 \tag{10}
\]
A direct bounded-dimensional grid argument keeps the macroscopic separation condition, rather than replacing it by all site sets. For \(k=1\) this is (8). For fixed \(k\ge2\) write the unordered sum as \(1/k!\) of the ordered distinct-site sum, and view the mask as a function of the normalized cyclic dates \(j_i/d\in\mathbb R/\mathbb Z\). Partition the date circle into \(Q\) equal half-open intervals for any fixed \(Q\). Mark a product grid cell as ambiguous when it contains both allowed and forbidden tuples for the separation threshold \(\ell/d\). Such a cell must intersect one of the finitely many hypersurfaces where the cyclic distance of a pair of dates is \(\ell/d\), or its \(O(1/Q)\) neighborhood; the threshold tends to \(\kappa_k>0\). For each pair, after choosing one date's grid interval and all other coordinates except its partner, that partner lies in only \(O(1)\) intervals within distance \(O(1/Q)\) of the two relevant boundary positions. Thus the number of ambiguous cells is \(O_k(Q^{k-1})\), uniformly in \(d\); if desired take \(Q\) large enough that \(1/Q\ll\kappa_k\). The diagonal exclusion is already forbidden by positive separation. Each cell has at most \((d/Q+1)^k\) integer tuples, giving a sup-norm contribution from all ambiguous cells \(O_k(Q^{-1})+o_{k,Q}(1)\) after normalization by \(d^k\).

On every fully allowed grid cell the sum factors exactly into a product of the \(k\) normalized block sums in (8), one per coordinate's fixed date interval. The separating mask is constant on the cell, so no additional dependency is present. Uniform boundedness of each factor and the \(L^2\)-vanishing of any one gives \(o(1)\) for the product in \(L^2(\nu_d)\). For fixed \(Q\) there are finitely many cells. Thus \(\limsup_N\|E_{d,k}\|_2\le C_k/Q\), uniformly in the band, and letting \(Q\to\infty\) proves (10). No independence of the actual source's dates or high-order mixing theorem has been assumed.

## 5. True same-source sum and internal cancellation

Fix any rooted representative \(x\) of an eligible geometric source \(\eta\). Let \(T_\eta=\sum_{S\in\mathcal L_\eta}\beta_{\gamma(\eta,S)}\), the complete first-lap target trace sum in that family, all eight bins combined. From (5), (9), and the upper count \(M_\eta\le d^k\), with uniformly bounded \(a_r\), we have
\[
    T_\eta=\Omega_{\eta,N}\rho_\eta^{1/2}\lambda_p^{-kr/2}
           d^k\big(E_{d,k}(x)+O_k(N^{-1})\big).
 \tag{11}
\]
Each target in this sum is an actual distinct geometric primitive by the exact run deletion injector of the parent theorem. Since \(E_{d,k}\) is re-root invariant, the normalized full periodic weighted law is related to the sum over retained geometric sources by at most a factor \(C/d\):
\(\sum_{\eta\in\mathcal H_d}\rho_\eta |E_{d,k}(x)|^2\le (C/d)\int |E_{d,k}|^2\,d\nu_d\). This uses nonnegativity and the \(d\) equal root weights per primitive; discarding excluded sources is legitimate here regardless of how their exclusion was selected. Combining (10)–(11) with \(\sum_{\eta:d}\rho_\eta\le C/d\) gives
\[
 \sum_{\eta\in\mathcal H_d}|T_\eta|^2
       =o_k(d^{2k-1}\lambda_p^{-kr})=o(N^{k-1})
 \tag{12}
\]
uniformly in the band. The unfiltered diagonal within these target families is bounded by
\[
       \sum_{\eta\in\mathcal H_d}\sum_{S\in\mathcal L_\eta}
            |\beta_{\gamma(\eta,S)}|^2
          \le C_k d^{k-1}\lambda_p^{-kr}=O_k(N^{-1})
\]
from the same genuine W6 modulus comparison and site count.

For each geometric source, the complete ordered distinct-target sum is exactly \(|T_\eta|^2-\sum_S|\beta_{\gamma(\eta,S)}|^2\), with no phase assumption and no contribution from another source. Thus its absolute value after summing sources is bounded by the sum of (12) and the displayed diagonal bound. Multiply by \(w(m/N)m^2/N^2\) and sum over the \(O(N)\) plateau clocks. This proves (1); the absolute value of the complete same-source distinct subtotal is \(o(N^k)+O(1)=o(N^k)\). Subtract the already established positive same-bin selected subtotal \(\mathcal S_{k,N}=\Theta(N^k)\): the difference contains precisely the ordered pairs in different bins of the **same** geometric source. This proves (2). The proof does not use \(V_N=O(N/\log N)\), an assumption about the omitted geometry, or an inference from cancellation of independent histories.

The independent one-insertion internal compensation companion, `native_same_source_insertion_internal_phase_compensation.md`, proves the first case by a more direct two-mark periodic mixing argument. The present fixed-\(k\) proof uses actual periodic blocks and an exact macroscopic separation mask to handle all higher fixed site counts. The new step after the polynomial compensation theorem is to locate its compensating leading term within the same source families, by physical nonstationary ribbon oscillation and the positive actual periodic source measure, not merely by subtracting a coarse bound on the unmarked full trace. In particular these results still leave the fine order-one contribution after such internal cancellation and all interactions between different geometric source families unknown. The canonical signed complement and BGS remain open.

