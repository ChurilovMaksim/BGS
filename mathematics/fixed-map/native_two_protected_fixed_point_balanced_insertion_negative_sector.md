# A genuinely negative order-one same-clock primitive sector by balanced critical insertions at two protected fixed points

**Research candidate for independent review.** Retain the literal fixed native zero-character map \(F=C_\tau L,\ \tau=10^{-80}\), \(N=41^n\), full actual W6 primitive monodromies \(T_{\gamma,N}\), and canonical squared tent \(w\). Let \(p=(0,0)\), \(q=(0,1/2)\). These are actual distinct protected fixed points with unstable multipliers \(\lambda_p,\lambda_q>5\), and their calibrated action phases have ratio \(-1\) at every odd \(N\) (TRACE1784 §2, protected actions and bare residues \(0,1/2\) on their common \(q\)-coordinate line). No phase is reassigned. The common per-step metaplectic scalar cancels in equal-clock products.

There exists a fixed integer \(b>0\) such that, setting
\[
 r=\lceil\log N/\log\lambda_p\rceil+b,\qquad
 s=\lceil\log N/\log\lambda_q\rceil+b,
\]
at every integer \(m\in[5N/4,7N/4]\), for all sufficiently large \(N\), the actual distinct primitive period-\(m\) orbit pairs contain an explicitly specified geometric subset \(\mathcal S_{N,m}\), invariant under exchange of shores, for which
\[
 -C\ \le\ 
 N^{-2}\sum_m w(m/N)m^2
  \sum_{(\gamma,\gamma')\in\mathcal S_{N,m}}
       \beta_\gamma\overline{\beta_{\gamma'}}
 \ \le\ -c<0,\qquad \beta_\gamma=\operatorname{Tr}T_{\gamma,N},
\]
with fixed \(0<c<C\). The sum includes all roots of both primitive shores, and counts each ordered geometric pair once. The entire selected sector is genuinely negative without rotation of its complex phase. This is not a sign assertion for any omitted pairs or for the canonical statistic as a whole.

## 1. Positive source-visit library

Choose disjoint small axis-normalized product charts at \(p,q\) as in TRACE599/772 and TRACE1137 §1, with exact local covariance \((u,v)\mapsto(\lambda_\alpha u,\lambda_\alpha^{-1}v)\) at each fixed point \(\alpha\in\{p,q\}\). Use fixed small last-unstable apertures
\[
 B_\alpha=\{\delta_0/\lambda_\alpha<|u|\le\delta_0,\quad |v|\le\zeta|u|\}.
\]
Their areas are positive, with boundaries of zero area. Take fixed small product-chart boxes \(U_\alpha\) around each \(\alpha\), disjoint with generous separation, containing all points within twice the uniform periodic shadowing error of an inserted \(\alpha\)-date. These choices are possible by taking \(\delta_0\) sufficiently small; all boxes and the associated errors are within the usual local covariance and expansivity radius. In particular any two points in the same \(U_\alpha\) are closer than an expansivity threshold chosen below.

Define \(d=m-r-s-1\asymp N\). For a period-\(d\) rooted source \(x\) let \(\rho_d(x)=\Lambda_{d,x}^{-1}\) be the actual stability pressure-zero weight. Eligible sources belong to \(B_p\), meet the maintained goodness condition (no two distinct cyclic offsets self-track within a fixed tolerance for \(J=\lceil C_J\log N\rceil\) consecutive dates anywhere on the orbit, TRACE599/768), and have no run of \(r\) consecutive source dates in \(U_p\), nor of \(s\) consecutive dates in \(U_q\). Goodness implies primitive source period \(d\). For \(C_J\) large its weighted complement among all period-\(d\) roots is \(O(N^{-20})\).

For each \(\alpha=p,q\), a specified run of length \(l_\alpha=r,s\), respectively, inside \(U_\alpha\) has starting unstable coordinate bounded by \(C\lambda_\alpha^{-l_\alpha+1}\) and stable coordinate bounded by a fixed constant. Its set is contained in a chart rectangle of area \(O(\lambda_\alpha^{-l_\alpha})\); majorize the rectangle by a fixed-shape smooth dilated bump with area of that order and polynomial-in-\(N\) Hölder norm. Actual stability-weighted periodic equidistribution for polynomial-norm tests gives an upper bound \(C\lambda_\alpha^{-l_\alpha}+o(N^{-2})\) for its weighted periodic mass, uniformly \(d\asymp N\). By invariant cyclic re-rooting and a union bound the total removed weight is
\[
 C d(\lambda_p^{-r}+\lambda_q^{-s})+o(1).
\]
Choose \(b\) sufficiently large that this is less than a fixed small fraction of \(|B_p|\). The periodic weighted mass of \(B_p\) itself is \(|B_p|+o(1)\).

A source needs many eligible second visits. Fix a nonzero nonnegative smooth test \(\psi\le1_{B_q}\) of mean \(\mu>0\), with compact support in the chart interior. Uniformly under the actual pressure-zero rooted periodic law the weight of sources with \(d^{-1}\sum_{j<d}\psi(F^j x)<\mu/2\) is \(O(e^{-c_\psi d})\). This follows by the ordinary positive periodic pressure tilt \(-\log J^u F+z(\psi-\mu)\) and its uniform real pressure expansion, the same Chernoff argument as TRACE1137 §2 for its centered Hölder observable. The geometric/code boundary terms in that input are exponentially small. Choose a fixed \(\epsilon>0\) with \(2\epsilon<\mu/4\). Then every remaining eligible \(x\) has at least \(c_qd\) and at most \(d\) dates \(t\in[\epsilon d,(1-\epsilon)d]\cap\mathbb Z\) with \(F^t x\in B_q\). Denote this weighted source-visit library by \(Y_d\). For all sufficiently large \(N\) and uniformly in the chosen band,
\[
 c_0d\le \sum_{(x,t)\in Y_d}\rho_d(x)\le C_0d.                 \tag{1}
\]
The lower bound uses the preceding exceptional absolute masses and excludes the additional atypical empirical-visitation set. Both source intervals between the insertions are of length at least \(\epsilon d\).

## 2. Two equal-clock targets and exact geometric multiplicity

For each \((x,t)\in Y_d\) form two cyclic reference words. In each, index source dates \(x,Fx,\ldots,F^{d-1}x\) in order, inserting a \(q\)-block immediately before source date \(t\) and a \(p\)-block immediately after source date \(d-1\). In family A the block lengths \((l_p,l_q)\) are \((r+1,s)\); in family B they are \((r,s+1)\). Both lengths sum to \(m=d+r+s+1\). Each reference has four small seams, at the two independent insertion locations. The uniform native hyperbolic cyclic inverse/shadow construction of TRACE594/599 yields unique cyclic actual orbits in each family, rooted at commencement of source. Its two-ended tracking estimate gives exponential error decay from the nearest seam on each uninterrupted source or fixed-point segment. Their sup error is at most \(C\delta_0\) independent of lengths.

**Primitive targets.** If the actual shadow had a proper period \(e\mid m\), \(e\le m/2\), compare reference dates \(j,j+e\bmod m\) in their source parts. If \(e\le l_p+l_q\), choose a consecutive interval of at least \(\epsilon d-O(l_p+l_q)\) comparisons within the same long uninterrupted source segment; both forecasts are then source shifts differing by \(e\in(0,d)\). If \(e>l_p+l_q\), delete dates whose date or shifted date is an insertion date, split remaining arcs at every seam and circular wrap, and retain a piece of length \(\gg d\). There the forward source-index difference modulo \(d\) equals \(e\) minus the total insertion dates skipped by the corresponding oriented target arc, so it lies strictly between 0 and \(d\). In either case two distinct source offsets self-track within \(2C\delta_0\) for \(\gg J\) consecutive dates, forbidden by goodness. Thus the targets have least period \(m\).

**Geometric injectivity in each family separately.** Suppose two descriptions of the same target, using the same ordered lengths \((l_p,l_q)\), are aligned on its cyclic dates. The two prescribed \(p\)-intervals must overlap. Otherwise the second \(p\)-interval, which cannot intersect the first \(q\)-interval because \(p,q\) neighborhoods are separated by much more than shadowing errors, lies wholly in the first source track, forcing a source \(U_p\)-run of \(l_p\ge r\) dates. Likewise the two \(q\)-intervals overlap. Let \(v\) be the signed shift between source starts (equivalently the shift of \(p\)-interval ends), chosen \(|v|<l_p\). Let \(w\) be the signed shift of \(q\)-interval starts, \(|w|<l_q\). Both are \(O(\log N)\), while the intervals' distance from each other is \(\gg d\).

Here are the source-index comparisons, including mismatched portions. Use the first target's source start as date 0 and a local lift around each insertion; first \(q\)-interval starts at date \(t\), and second at date \(t+w\). Second source start is date \(v\). On common source dates in the long arc before both \(q\)-intervals their source indices differ by \(v\), and after both \(q\)-intervals the same index difference holds because the two inserted durations at \(q\) equal \(l_q\). The corresponding cyclic assertion across the \(p\)-seam follows since both \(p\)-durations equal \(l_p\). For the strip between old and new \(q\)-starts, consider \(0<w<l_q\): at an old target date \(t\le j<t+w\) the second source forecast of index \(j-v\) is close to \(q\); its paired first-source forecast of index \(j\) appears at target date \(j+l_q\) in the second \(q\)-interval and is also close to \(q\). These comparisons cover the missing source indices before the second \(q\)-cut. The case \(w<0\) is the exchange of descriptions. The analogous argument across the \(p\)-seam with periodic source indices uses the strip between the two \(p\)-starts, or equivalently their shifted ends; because the full inserted lengths agree, the same index difference modulo \(d\) is \(v\). Its missing pairs both belong to \(U_p\), not to \(U_q\). Thus every point of the complete period-\(d\) track \(x'\) is within the fixed expansivity threshold of the corresponding \(F^v x\) date, either by simultaneous tracking or by the small diameter of the same \(U_\alpha\). Expansivity gives \(x'=F^v x\).

If \(v>0\), the first \(v\) old source dates lie in \(U_p\), since the second prescribed \(p\)-interval covers them. The endpoints \(x,F^v x=x'\) both belong to \(B_p\). Exact chart covariance along these dates implies \(|u(F^v x)|=\lambda_p^v|u(x)|>\delta_0\), a contradiction. Exchange descriptions for \(v<0\). Therefore \(v=0\) and \(x'=x\). Now the shift of \(q\)-starts is \(w=t'-t\). If positive, the first \(w\) source dates after the earlier \(q\)-cut are in \(U_q\), as seen by their old target occurrence in the second prescribed \(q\)-interval. The two cut points \(F^t x,F^{t'}x\) both belong to \(B_q\); covariance there gives the same contradiction. Exchange for \(w<0\). It follows \(w=0\) and \(t'=t\). This proves injection of each geometric target family with its given ordered lengths.

**The two targets of one source-visit pair are distinct.** If family A and B targets of the *same* \((x,t)\) were one geometric orbit, their respective \(p\)-intervals must overlap by the same no-run argument (both have length at least \(r\)), and likewise \(q\)-intervals (both at least \(s\)). Their source start shift \(v\) and \(q\)-cut shift are \(O(\log N)\). On the common long source arc before both \(q\)-insertions the two source forecasts differ by a fixed index shift \(v\bmod d\). Since the source is the same \(x\), goodness forces that shift zero, hence \(v=0\). On the common long arc after both \(q\)-insertions, their source index shift is now \(+1\) or \(-1\) because \(q\)-durations differ by one. This violates goodness again. Thus these are different least-period-\(m\) orbits. Each ordered A,B pair occurs once by the injection of family A. Define \(\mathcal S_{N,m}\) as the union of such ordered pairs and their reversed pairs, removing any duplicate ordered pairs. Its mass is bounded between one and twice the mass of the A,B pairs whenever each real product has the uniform negative sign below. No assumption of disjointness between the entire target families is needed.

## 3. Exact winding comparison and the unrotated sign

Use the calibrated native prequantum connection of TRACE765/768, with winding-corrected action in turns \(A_x\) for the primitive source and \(A_\alpha\) for each fixed point. The reference product retains the source holonomy and \(l_p,l_q\) fixed-point holonomies; its two inverse seam-connector pairs cancel separately. The actual isolated splice at cut point \(x_\alpha=\Psi_\alpha(u_\alpha,v_\alpha)\) of length \(l_\alpha\) begins at \(\Psi_\alpha(u_\alpha/\lambda_\alpha^{l_\alpha},v_\alpha)\) and ends at \(\Psi_\alpha(u_\alpha,v_\alpha/\lambda_\alpha^{l_\alpha})\). Exact local covariance keeps the isolated insertion inside the chart; before and after it the corresponding unstable/stable leaf tracks converge exponentially to the source forecast. Its ribbon contribution is the actual rectangle area
\[
 \Delta_{\alpha,l_\alpha}(x_\alpha)
 =\pm\int_{u_\alpha/\lambda_\alpha^{l_\alpha}}^{u_\alpha}
                 \int_0^{v_\alpha}q_\alpha(z,z')\,dz'\,dz ,
\]
where \(q_\alpha\) is the bounded area density in the physical chart. This is the one-copy ribbon calculation of TRACE1137, TRACE1141 and the critical adjacent insertion companion.

For clarity the two-splice use here is additive with **exponential** error, rather than a new approximation of the individual orbit action. Choose disjoint comparison collars of length \(\lfloor\epsilon d/4\rfloor\) on each side of the two inserted segments; \(\min(t,d-t)\ge\epsilon d\). Actual finite shadow and corresponding isolated splice follow the same uninterrupted reference over each larger collar, with the same uniform small sup tracking; the two-ended cone estimate makes their difference exponentially small on each inserted segment and the inner half of both collars. Outside the inner collars the finite and isolated tracking errors against their common source forecast are already exponentially small. The ribbon one-step areas (using short connectors) are uniformly Lipschitz in the local endpoint data and vanish at zero tracking displacement. Their sums therefore differ from the sum of the two isolated ribbon contributions by \(O(m e^{-c_1d})\); the transferred isolated tails have the same bound. As in the original ribbon proof, choose stable/unstable leaf connectors on each isolated tail: the connector changes telescope because the true lift preserves its connection, and the infinite end contributions vanish. Through each insertion use the connector carried by the actual successive fixed-point steps. The remaining two local ribbons produce the displayed rectangle. Thus no extra winding phase or seam choice is assigned to the combined orbit.

For each family with lengths \((l_p,l_q)\) this gives the true action
\[
 A_\gamma=A_x+l_pA_p+l_qA_q+
      \Delta_{p,l_p}(x)+\Delta_{q,l_q}(F^t x)
      +O(m e^{-c_1d})\pmod1.
\]
The source action cancels from the difference between families. At each fixed point the difference of adjacent area integrals is bounded by \(C_\alpha\lambda_\alpha^{-l_\alpha}\). Accordingly the residual classical unit phase after the fixed-point action difference has argument bounded by
\[
 C N(\lambda_p^{-r}+\lambda_q^{-s})+O(Nm e^{-c_1d}).
\]
For the exact W6 ground correction, TRACE1221 equations (2)–(3) give \(\beta_\gamma=\alpha_{\gamma,N}(1+O((.175)^m))\), \(|\alpha_{\gamma,N}|=\Lambda_\gamma^{-1/2}\exp(O(m/N^2))\). The actual angular correction has a smooth periodic-sum representative \(I_h\) with fixed positive Hölder norm \(O(h)\), \(h=(2\pi N)^{-1}\) (TRACE629 and native_true_w6_all_polynomial_intensity_measurements.md §1). The difference of its cyclic sum on each true shadow from that of the corresponding reference is \(O(h)\): there are four seam tails, geometrically summable after its fixed Hölder power, uniformly in the two growing inserted lengths and both long source lengths. Reference sums differ by \(I_h(p)-I_h(q)=O(h)\). Common scalar phases cancel because clocks equal.

TRACE1784 §2 evaluates the protected principal phases at \(p,q\) with identical kick action \(9\tau N/10\) and bare action residues \(0,1/2\) in the original odd-comb sign convention. Their unit ratio is exactly \(-1\) since \(N\) is odd. Together with the true \(O(h)\) angular correction it gives the same relative W6 ground phase up to \(O(h)\). Consequently
\[
 \arg(-\beta_{\gamma_A}\overline{\beta_{\gamma_B}})
  =O\big(N\lambda_p^{-r}+N\lambda_q^{-s}+h+Nm e^{-c_1d}\big)
  \pmod{2\pi}.
\]
Increase the fixed integer \(b\) if necessary, so the first two terms including their fixed constants are at most \(1/10\), with all previous positive library bounds still holding. Eventually every real product therefore satisfies
\[
 \operatorname{Re}(\beta_{\gamma_A}\overline{\beta_{\gamma_B}})
   \le -c_2|\beta_{\gamma_A}\beta_{\gamma_B}|.
                                                            \tag{2}
\]
This sign is the physical unrotated negative sign on the same Heisenberg clock.

## 4. Exact order of the negative weight

The true unstable logarithm is Hölder. Its cyclic sum differs from the reference sum by \(O(1)\) uniformly, by the same four summable seam tracking tails. Thus for either family
\[
 \Lambda_\gamma=\Lambda_{d,x}\lambda_p^{l_p}\lambda_q^{l_q}\exp(O(1)).
\]
The full W6 estimates stated above imply
\[
 |\beta_{\gamma_A}\beta_{\gamma_B}|
 \asymp \rho_d(x)\lambda_p^{-r-1/2}\lambda_q^{-s-1/2}.
\]
Since both \(\lambda_p^{-r}\) and \(\lambda_q^{-s}\) are between fixed positive multiples of \(N^{-1}\), (1) shows that the sum of these absolute products over \((x,t)\in Y_d\) is comparable to \(N^{-1}\), uniformly in \(m\) on the canonical band. By (2) and geometric injectivity, the sum over \(\mathcal S_{N,m}\) is real and lies between \(-C/N\) and \(-c/N\). Multiplying by the exact \(m^2\) root choices, the positive weight \(w(m/N)\), summing and dividing by \(N^2\) gives the displayed theorem: \(m^2\asymp N^2\) on this band and \(\sum_m w(m/N)\asymp N\).

Unlike the one-insertion adjacent-clock subtotal, the common source has two well-separated physical visit dates and the transfer of one fixed-point date keeps the *same* clock. The exponentially small phase difference between local area tails at critical duration and the exact protected half-circle relation of the two distinct fixed points together produce a true negative unrotated same-clock sector. One may not infer the total negative canonical correction from this order-one sector: all unselected pairs and their coherent cancellations are retained in the actual trace and remain unknown.
