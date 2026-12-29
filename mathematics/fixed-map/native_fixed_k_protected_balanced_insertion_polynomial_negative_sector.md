# Explicit negative physical same-clock sectors of every fixed polynomial order from protected insertion families

**Research candidate for independent review.** Retain the unchanged literal zero-character native map \(F=C_\tau L,\ \tau=10^{-80}\), \(N=41^n\), full actual W6 primitive traces \(\beta_\gamma=\operatorname{Tr}T_{\gamma,N}\), and canonical squared tent \(w\). Fix any integer \(k\ge2\) independent of \(N\). Take the protected fixed points \(p=(0,0)\), \(q=(0,1/2)\) with true unstable multipliers \(\lambda_p,\lambda_q>5\). Their exact calibrated leading action phases differ by \(\pi\) at every odd \(N\), by the common kick action \(9\tau N/10\) and bare residues \(0,1/2\) in TRACE1784 §2 and the cited protected action table. No phase is reassigned.

For a sufficiently large fixed \(b=b_k\), put
\[
 r=\lceil\log N/\log\lambda_p\rceil+b,\qquad
 s=\lceil\log N/\log\lambda_q\rceil+b,\qquad
 d=m-r-(k-1)s-1.
\]
At actual canonical clock \(m\in[5N/4,7N/4]\cap\mathbb Z\), take a primitive source of period \(d\), one actual insertion visit near \(p\) and \(k-1\) well-separated visits near \(q\). In family A insert \(r+1\) dates of \(p\) and \(s\) dates of \(q\) at every respective visit; in family B insert \(r\) dates of \(p\), \(s+1\) dates of \(q\) at the first chosen \(q\)-visit after the \(p\)-visit, and \(s\) dates at the other \(q\)-visits. All targets have clock \(m\).

Partition the visit sets of each source into eight **fixed geometric bins** of the sum of their explicit base ribbon angular phases at lengths \(r,s\), defined below before reading any target's quantum trace. Retain every cross-family pair A(S), B(T) from the same source and common bin and its reverse, including \(S=T\). Then the exact normalized selected canonical subtotal is real and obeys
\[
 -C_k N^k\ \le\
 N^{-2}\sum_m w(m/N)m^2
       \sum_{(\gamma,\gamma')\in\mathcal S^-_{k,N,m}}
                  \beta_\gamma\overline{\beta_{\gamma'}}
 \ \le\ -c_k N^k<0                                             \tag{1}
\]
eventually, with fixed \(0<c_k<C_k\). Every individual real term in this sector is negative before any overall complex-phase rotation. Every pair consists of genuinely distinct least-period-\(m\) orbits and is counted once as an ordered geometric pair. All \(m^2\) root choices are included.

There are also two disjoint genuine positive sectors, formed by all ordered different visit sets within a common source and bin separately in family A and family B. Each has normalized subtotal between \(c_k'N^k\) and \(C_k'N^k\) eventually. Thus (1) is a direct constructive polynomial-order **negative** mechanism, complementary to the independently forced negative remainder of the all-\(p\) positive selection theorem and not inferred by subtracting an assumed full answer.

No assertion is made for growing \(k\), for the sign of the union of positive and negative sectors, for any omitted pairs, or for the limiting total \(J_2\) or \(V_N\).

## 1. Large libraries with one distinguished p-visit

Use the true local axis-normalized charts at \(p,q\) of TRACE599/772 and TRACE1137/1141, with exact product covariance \((u,v)\mapsto(\lambda_\alpha u,\lambda_\alpha^{-1}v)\) at each fixed point \(\alpha\in\{p,q\}\). Choose disjoint small product boxes \(U^0_\alpha=\{|u|<\delta_{u,\alpha},|v|<\delta_{v,\alpha}\}\) with one-step margins inside their charts and the fixed expansivity tolerance. Let fixed two-sided apertures be
\[
 B_\alpha=\{a_{u,\alpha}\delta_{u,\alpha}\le|u|\le b_{u,\alpha}\delta_{u,\alpha},
 \quad a_{v,\alpha}\delta_{v,\alpha}\le|v|\le b_{v,\alpha}\delta_{v,\alpha}\},
\]
where \(\lambda_\alpha^{-1}<a_{u,\alpha}<b_{u,\alpha}<1\) and \(\lambda_\alpha^{-1}<a_{v,\alpha}<b_{v,\alpha}<1\). These have positive areas. Their unstable successor and stable predecessor leave the respective box by strict fixed margins. Take fixed somewhat larger small disjoint boxes \(U_\alpha\) which contain the sup tracking-error neighborhoods of \(U^0_\alpha\), by choosing the initial widths sufficiently small. The intrinsic long-run construction below uses these two-sided margins, as in the actual all-\(p\) fixed-\(k\) insertion theorem.

For each geometric primitive source \(\eta\) of period \(d\), set \(\rho_\eta=\Lambda_\eta^{-1}\). The actual primitive geometric source law proportional to \(d\rho_\eta\) has total unnormalized mass \(1+o(1)\). Choose fixed smooth minorants \(0\le\psi_\alpha\le1_{B_\alpha}\) with positive area means \(\mu_\alpha\). For all but exponentially small weight of sources under this law, the empirical mean of each \(\psi_\alpha\) is at least \(\mu_\alpha/2\). This follows by the actual positive stability-periodic pressure bound for the fixed Hölder tilt \(-\log J^u F+z(\psi_\alpha-\mu_\alpha)\), its analytic real pressure expansion and Chernoff, exactly as TRACE1137 §2 applies to its centered Hölder observable. The geometric/code boundary terms are exponentially small. Here \(d\asymp N\) uniformly in the chosen band for fixed \(k\).

Remove every source with any \(r\)-date run in \(U_p\) or \(s\)-date run in \(U_q\). For a specific run start and duration \(l=r,s\), the actual chart covariance bounds its initial unstable coordinate by \(C_\alpha\lambda_\alpha^{-l+1}\) and stable coordinate by a fixed constant. A positive smooth cutoff of polynomial-in-\(N\) fixed Hölder norm and area \(O(\lambda_\alpha^{-l})\) majorizes the thin chart rectangle. The actual weighted periodic equidistribution estimate gives this run weight at most \(C\lambda_\alpha^{-l}+o(N^{-2})\); invariance over all possible source dates and the union bound remove \(O(d(\lambda_p^{-r}+\lambda_q^{-s}))+o(1)\). Choose \(b_k\) so large that this is eventually \(<1/4\). Proper-period roots have exponentially small weight and are already discarded by the primitive law.

Consequently there is a geometric source family \(\mathcal H_d\), each primitive, with both aperture visit counts at least \(c_0 d\) for a fixed \(c_0>0\), no forbidden runs in either larger box, and
\[
                       c_1/d\le\sum_{\eta\in\mathcal H_d}\rho_\eta\le C_1/d .
                                                               \tag{2}
\]
Choose a fixed \(0<\kappa<c_0/(8k)\). For every \(\eta\in\mathcal H_d\) form \(\mathcal L_\eta\) by choosing one distinguished date in \(B_p\) and an unordered \((k-1)\)-subset of dates in \(B_q\), with all distinct chosen dates separated by cyclic source distance at least \(\ell=\lfloor\kappa d\rfloor\). Choose the distinguished \(p\)-date first and then the \(q\)-dates greedily: at most \(k(2\ell+1)\) excluded dates at any stage, hence at least \(c_0d/2\) options eventually. Divide the ordered \(q\)-tuple count by \((k-1)!\). This proves, uniformly for the sources,
\[
                 c'_k d^k\le M_\eta:=|\mathcal L_\eta|\le d^k .    \tag{3}
\]
Viewing the library on geometric sources, the distinguished \(p\)-date gives an unambiguous cyclic ordering of the chosen \(q\)-dates. There is no factor \(d\) from artificial source rooting.

## 2. Intrinsic long-run marker and injectivity across both families

For each visit set \(S\in\mathcal L_\eta\), construct reference A and B by inserting the indicated fixed-point blocks immediately before their corresponding source dates, keeping all other source dates and their order unchanged. There are \(2k\) small seams. Uniform native hyperbolic periodic shadowing gives unique actual \(F^m\)-fixed shadows in both families, with small sup tracking error and two-ended geometric decay on the uninterrupted segments. Each insertion is separated from its neighbors by at least \(\ell\asymp_k d\) source dates.

For a chosen cut point \(x=\Psi_\alpha(u,v)\) and block length \(l_\alpha\), its isolated true splice begins at \(y=\Psi_\alpha(u/\lambda_\alpha^{l_\alpha},v)\) and ends at \(F^{l_\alpha}y=\Psi_\alpha(u,v/\lambda_\alpha^{l_\alpha})\). By the two-sided margins and exact local covariance all \(l_\alpha+1\) dates \(y,\ldots,F^{l_\alpha}y\) lie strictly in \(U_\alpha^0\); the immediately preceding and following dates are respectively outside \(U_\alpha^0\) by their stable and unstable expansion margins. The finite shadow is exponentially close to this splice on the segment and its adjacent dates: take separated source collars of length a fixed fraction of \(\ell\) and use the two-ended cone estimate on their interiors. This is precisely the intrinsic long-run construction of the independently developed all-\(p\) insertion theorem, applied in the two disjoint protected charts here.

Thus the true target has a maximal \(U_\alpha^0\)-run of exactly \(l_\alpha+1\) dates at this insertion. Its first \(l_\alpha\) dates are the inserted reference block and its last date the subsequent source date. There are no other \(U_p^0\)-runs of length at least \(r\), nor \(U_q^0\)-runs of length at least \(s\): such a run could not extend or intersect one of the identified maximal runs of its own type, and cannot meet an inserted block of the other type, whose shadow stays in the disjoint other neighborhood. It would therefore be made entirely of consecutive reference source dates, forcing a forbidden run in the corresponding larger box by tracking. This makes all marked runs, their labels, their integer lengths, and the set of their first \(l_\alpha\) dates intrinsically recoverable from the actual target.

The single marked \(p\)-run must have start fixed by any period symmetry of the target; a nonzero proper cyclic shift cannot fix that one date. Thus every target is primitive with least period \(m\). Its single \(p\)-run also distinguishes A and B: in A its length is \(r+2\), in B \(r+1\). Hence the two entire geometric target families are disjoint, not merely the two targets from one visit set.

Delete the first \(l_\alpha\) dates from each intrinsically recovered run. The remaining \(d\) true target dates, taken in cyclic order, track the complete source. If two descriptions within the same family give the same geometric target, this deletion set is the same. Their cyclic source tracks align at the distinguished retained \(p\)-cut date and are close to the same retained target sequence across a whole period. By expansivity the sources agree geometrically. The first retained dates immediately following the deleted intervals then recover the same unordered \(q\)-set and the distinguished \(p\)-date, so the visit sets agree. This proves global injection of each family. In particular every selected ordered different target pair is genuinely distinct and has exactly \(m^2\) root choices.

## 3. Actual common source action, base phase bins, and sign

For the isolated insertion at \(x\in B_\alpha\) of duration \(l_\alpha\) its local physical ribbon contribution is
\[
 \Delta_{\alpha,l_\alpha}(x)
 =\pm\int_{u/\lambda_\alpha^{l_\alpha}}^u
          \int_0^v q_\alpha(z,z')\,dz'\,dz ,
\]
using the bounded physical area density in the true chart. This is the one-copy ribbon calculation of TRACE1137/1141 and the critical adjacent/same-clock companion. Relative to the base lengths the adjacent difference satisfies
\[
 |\Delta_{\alpha,l_\alpha+1}(x)-\Delta_{\alpha,l_\alpha}(x)|
       \le C_\alpha \lambda_\alpha^{-l_\alpha}.               \tag{4}
\]
The common calibrated source and fixed-point phases are not free choices. Use the actual prequantum connection (TRACE765/768): every direct seam connector pair of the reference is inverse, and the reference holonomy is the single true source holonomy times the indicated powers of the genuine fixed-point holonomies. Add the isolated ribbon areas on disjoint source collars with length a small fixed fraction of \(\ell\); the outer-to-inner proportional buffers give \(O(e^{-c_kd})\) tracking comparison even on the inserted segment. The finite orbit outside those collars differs from reference only by exponentially small tails. Short connector ribbon areas are Lipschitz and zero at identical endpoints; connection invariance telescopes changes of connectors. Thus the actual winding-corrected action equals the reference holonomy plus the sum of the \(k\) displayed local rectangles with \(O_k(m e^{-c_kd})\) error in turns. This is an additive comparison of the actual action, not an independent semiclassical approximation of each target's complex trace.

Define the **base phase** of \(S\), using no target amplitude, by
\[
 \vartheta_\eta(S)
  =2\pi N\left[\Delta_{p,r}(x_p)+
       \sum_{x\in S\text{ at }q}\Delta_{q,s}(x)\right]\pmod {2\pi}.
\]
The eight bins are the fixed half-open arcs \([j\pi/4,(j+1)\pi/4)\) for \(j=0,\ldots,7\). Denote their visit-set counts by \(M_{\eta,j}\). This classification is computed from the identical predetermined base classical rectangles for both target allocations; it does not depend on evaluating or selecting the signs of W6 trace products.

Let \(\omega_{N,\alpha}\) denote the unit phase of the actual fixed-point ground eigenvalue. The full primitive trace differs from its nonzero W6 ground by relative \(O((.175)^m)\), and its squared ground modulus is \(\Lambda_\gamma^{-1}\exp(O(m/N^2))\), TRACE1221 equations (2)–(3). The actual angular correction has a smooth periodic-sum representative \(I_h\) with fixed positive Hölder norm \(O(h)\), \(h=(2\pi N)^{-1}\) (TRACE629 and native_true_w6_all_polynomial_intensity_measurements.md §1). On a shadow its cyclic sum differs from the reference sum by \(O_k(h)\), because the \(2k\) seam tracking tails are uniformly summable after its Hölder power. This leaves an actual common unit phase \(\zeta_{\eta,N}\) from the true source and the baseline \(r,(k-1)s\) insertions, including their angular corrections. The leading calibrated action phases at \(p,q\) have ratio \(-1\) by TRACE1784 §2 (same \(9\tau N/10\) kick, bare residue difference \(1/2\) and odd \(N\)); their true ground angular corrections are each \(O(h)\). Consequently \(\omega_{N,p}\overline{\omega_{N,q}}=-1+O(h)\).

Uniformly over the visit sets, the two full W6 target phases have the form
\[
 \frac{\beta_{\gamma_A(\eta,S)}}{|\beta_{\gamma_A(\eta,S)}|}
     =\zeta_{\eta,N}\omega_{N,p}
          e^{i\vartheta_\eta(S)+i\varepsilon_A(S)},\qquad
 \frac{\beta_{\gamma_B(\eta,S)}}{|\beta_{\gamma_B(\eta,S)}|}
     =\zeta_{\eta,N}\omega_{N,q}
          e^{i\vartheta_\eta(S)+i\varepsilon_B(S)},
\]
where
\[
 |\varepsilon_A|+|\varepsilon_B|
   \le C_k N(\lambda_p^{-r}+\lambda_q^{-s})
           +O_k(h+Nm e^{-c_kd}+(.175)^m).
\]
Here (4) controls the only extra-date ribbon difference in each family, and common per-step factors cancel because final clocks coincide. Choose the fixed \(b_k\) larger if necessary, so the displayed error is eventually less than \(1/10\), preserving the positive source library estimates. If \(S,T\) are in the same fixed bin of the same source, their base phases differ by at most \(\pi/4\) modulo \(2\pi\), so for all large \(N\)
\[
 \operatorname{Re}(\beta_{\gamma_A(\eta,S)}
                 \overline{\beta_{\gamma_B(\eta,T)}})
    \le -c_2 |\beta_{\gamma_A(\eta,S)}\beta_{\gamma_B(\eta,T)}|.    \tag{5}
\]
This sign is the physical unrotated sign, including full repeated-period correction inside the exact W6 primitive traces. For same-family pairs in the bin, the analogous phase difference is centered at zero instead, and their real products are bounded below by \(c_2\) times absolute product. No sign is asserted across different bins.

## 4. Polynomial magnitude and selected complete cross-family sector

The true unstable logarithm is Hölder, with the same \(2k\) summable tracking tails. The target stability multiplier is the source multiplier times the selected fixed-point powers up to a uniform \(\exp(O_k(1))\) factor. Thus for A,
\[
 |\beta_{\gamma_A(\eta,S)}|
 \asymp_k\rho_\eta^{1/2}
      \lambda_p^{-(r+1)/2}\lambda_q^{-(k-1)s/2},
\]
and for B the powers are \(r/2\) and \(((k-1)s+1)/2\). Both \(\lambda_p^{-r}\) and \(\lambda_q^{-s}\) are between fixed positive multiples of \(N^{-1}\), so for any two target choices of the common source (whether cross-family or same family) the absolute product is between fixed positive multiples of \(\rho_\eta N^{-k}\).

Define \(\mathcal S^-_{k,N,m}\) to contain **all** ordered A(S), B(T) pairs in each common source and same base bin, and all their reversals. Since the entire A and B families are disjoint and injected, there is no duplication; in particular \(S=T\) is allowed, and the targets are always different. For each source the number of ordered A-to-B pairs is \(\sum_j M_{\eta,j}^2\), between \(M_\eta^2/8\) and \(M_\eta^2\) by ordinary Cauchy. Including reversals makes the sum real. Equations (2), (3), and (5) now show that the full signed subtotal at one clock, before the \(m^2\) root multiplicity, lies between
\[
              -C_k N^{-k} d^{2k-1}
         \quad\text{and}\quad
              -c_k N^{-k} d^{2k-1}.
\]
Since \(d\asymp N\), this is of negative order \(N^{k-1}\) **at each clock**. Multiply by the exact \(m^2\) root multiplicity, nonnegative \(w(m/N)\), sum over the whole canonical band and normalize by \(N^{-2}\). The factor \(m^2/N^2\asymp1\) there and \(\sum_mw(m/N)\asymp N\), proving (1).

For the same-family positive sectors include all pairs \(S\ne T\) in each source/bin, separately for both families. Their counts are \(\sum_jM_{\eta,j}(M_{\eta,j}-1)=\sum_jM_{\eta,j}^2-M_\eta\asymp_k d^{2k}\) since \(k\) is fixed. Their real products have the positive sign proved in section 3 and the same absolute size. The identical multiplication and normalization prove the asserted positive lower and upper orders. These two sectors are disjoint from one another and from the cross-family negative sector by their intrinsic labels. All selected distinct-primitive subtotals are actual, not bounds on the omitted pairs. The negative sector is not inferred from any estimate of the full canonical energy; the positive and negative mechanisms coexist with the same fixed operator without any additional randomness.
