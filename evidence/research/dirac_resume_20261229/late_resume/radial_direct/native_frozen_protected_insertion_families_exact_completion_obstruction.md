# Exact determinant completion obstruction even with all chosen protected insertion families frozen

**Research candidate for independent review. This is explicitly NONNATIVE, not a counterexample to the literal map.** Retain the true native W6 monodromy library on \(N=41^n\), \(\tau=10^{-80}\), the original exact positive half-density pressure, actual primitive/same-geometric modulus arrays, and the prescribed pressure prefix used in TRACE1223/1883. Fix any finite list of the verified protected balanced-insertion families from the fixed-\(k\) negative-sector theorem (each \(k\ge2\) fixed, each construction parameter \(b_k\) chosen sufficiently large), including both allocation families, all their visit sets, all bins, and all their actual primitive targets in the canonical clock band. The construction below preserves the **original complete monodromies and phases of every one of these targets exactly**. In particular every internal selected positive/negative, complete-bin residual, and complete same-source all-bin subtotal of these frozen families is exactly the same numerical signed quantity as in the actual native map.

There exist phase multipliers of the remaining primitive monodromies, chosen separately at each dimension, with exact finite degree-\(N\) unitary characteristic polynomial closure and with the true determinant and exact pressure prefix, attaining both previously established canonical comparison scales
\[
 V_N^{\rm small}\longrightarrow0,\qquad
 V_N^{\rm big}\asymp N/\log N .
\]
They retain all same-primitive matched determinants termwise, all real stability/pressure and diagonal modulus weights, and the numeric all-order marked-repeat cap of TRACE1223. The latter is not the actual auxiliary-dimension winding identity. Other cross-orbit phases are reassigned, so these constructions are not quantizations of the literal torus map. The conclusion is an information obstruction: the full chosen insertion-family signed data, exact unitary polynomial closure, pressure weights and numerical same-orbit caps together cannot force the unmarked canonical value. They do not prove anything about its true limit.

## 1. Reserve domination from the true half-density Gibbs law

We show that the geometric primitive targets of the fixed finite frozen list occupy at most a fixed small fraction \(\epsilon_0<1/10\) of the actual positive half-density mass at every canonical clock \(m\), for large \(N\). This uses the genuine intrinsic run marker, not counts of independent auxiliary phases.

Set \(\phi=\log J^u F\), \(\psi=-\phi/2\) and \(P=P(\psi)>0\). Let \(\mu_\psi\) be the actual equilibrium Gibbs probability. In the fixed chart of the distinguished protected point \(p=(0,0)\), write \(\lambda_p=e^{\phi(p)}>5\), and set \(\theta=P+\phi(p)/2\). For any fixed sufficiently small Bowen radius \(\epsilon\), the actual Gibbs property gives
\[
 \mu_\psi(B_l(p,\epsilon))\asymp_\epsilon
                e^{S_l\psi(p)-lP}=e^{-\theta l},             \tag{1}
\]
where \(B_l(p,\epsilon)\) is the set remaining within that radius of \(p\) for dates \(0,\ldots,l-1\). This is the ordinary equilibrium Gibbs property already used for the native half-density partition in TRACE1488. The constants can depend on the fixed map and chart.

We need this comparison in the actual period-\(m\) positive rooted law \(\nu_m\) proportional to \(\Lambda_{m,z}^{-1/2}\) on geometric primitive roots. The actual W6 half-density law has relative \(1+O(1/N)\) difference from \(\nu_m\) on this band by TRACE1221 equations (2)–(3), since \(m\asymp N\); any uniform small probability bounds below transfer directly. The half-pressure normalization is \(e^{Pm}(1+O(e^{-cm}))\), as in TRACE802.

Here is the periodic comparison used for rare events. Pull back \(\psi\) to the fixed finite mixing Markov shift, normalize its bounded Hölder future cohomologous potential by its pressure and Perron function so \(\mathcal L1=1\). Its invariant probability projects to \(\mu_\psi\), with fixed exponential Hölder spectral gap. Finite-to-one geometric/code-boundary discrepancies have exponentially small relative weight: on a bare finite rectangular partition only finitely many periodic rational points lie on boundary stable and unstable leaves (two distinct rational points cannot lie on the same irrational eigendirection); the actual conjugacy handles their images. Their weighted contribution is negligible. Proper-repeat geometric roots have total half-weight \(O(1)\) before \(e^{-Pm}\) normalization (TRACE802). Thus period-\(m\) estimates for normalized symbolic periodic words pass to \(\nu_m\) at exponentially small error.

For a union of cylinders of length \(L=O(\log N)\), its indicator has sup bound one and polynomial-in-\(N\) fixed symbolic Hölder norm. If the cylinder window is two-sided, shift the mark by its common left offset to make it future-only, preserving the periodic means and every lag. For any fixed \(D>0\), these one-mark probabilities differ from \(\mu_\psi\) by \(O(N^{-D})\) uniformly \(m\asymp N\). Two such marks at cyclic separation between \(C_D\log N\) and \(m-C_D\log N\) have joint probability equal to the product of their \(\mu_\psi\) means up to \(O(N^{-D})\). To verify the bound directly, choose a cylinder depth \(j=C'_D\log N\ge L\), one representative future \(z_w\) for each cylinder \([w]\), and replace each periodic word \(u^\infty\) in that cylinder by its period-\(m\) predecessor word \(u\) followed by \(z_w\). All marks used through time \(m-1\) agree (the first \(m+j\) symbols agree), and the normalized potential error accumulated over \(m\) dates is \(O(\vartheta^j)\) by a geometric variation sum. This yields the two-mark expression
\[
 \sum_w \mathcal L^{m-t}\!\left[G_2\,\mathcal L^t(1_{[w]}G_1)\right](z_w)
           +O(\vartheta^j).
\]
Apply the uniform Hölder gap at both indicated times; the number of cylinders, and each Hölder norm, are polynomial in \(N\). The error is \(O(\vartheta^j+N^C(\rho^t+\rho^{m-t}))\) for fixed \(\rho<1\), hence \(O(N^{-D})\) with the chosen depths and lag threshold. The main term is \(\mu_\psi(G_1)\mu_\psi(G_2)\). The one-mark case uses the whole \(m\)-step gap. Normalization by the unmarked periodic partition is harmless because its value is \(1+O(e^{-cm})\). This is the normalized periodic interpolation of TRACE1221 §1 (and the same two-mark argument in the signed_direct internal phase compensation theorem), here at the half-density real potential and for cylinder unions with growing logarithmic depth.

For a physical \(r\)-date run in the fixed \(U_p^0\) box of the protected insertion theorem, cover it by the union of symbolic cylinders on \([-J,r+J]\) whose images intersect that event. A fixed sufficiently large buffer \(J\) ensures that all iterates through the run of any point in one such cylinder lie in a larger fixed Bowen radius about \(p\), still within the Gibbs scale. This follows by Hölder coding and agreement of the centered \(2J+1\) symbols at each date. The union has \(\mu_\psi\)-mass at most \(C e^{-\theta r}\) by (1), and covers the physical run event. Its \(\nu_m\)-mass has the same upper bound plus \(O(N^{-D})\). Here and below \(r=\lceil\log N/\log\lambda_p\rceil+b\).

There is also a lower cylinder union contained in the exact marker event: the preceding date outside \(U_p^0\), the next \(r+1\) dates inside \(U_p^0\), and the subsequent date outside. Indeed choose fixed \(u,v\) in the strict interior of the two-sided aperture \(B_p\), and \(y=\Psi_p(u/\lambda_p^r,v)\). The chart segment \(y,Fy,\ldots,F^r y\) has all dates in \(U_p^0\) by fixed margins independent of \(r\) (the maximum stable coordinate is its initial one and maximum unstable coordinate the final one). Its predecessor and successor are outside with fixed margins by the two-sided aperture definition. A fixed small Bowen ball centered at \(F^{-1}y\) of length \(r+3\) thus lies inside the marker event, with a larger enclosing radius still inside that event. Its Gibbs mass is \(\gtrsim e^{-\theta r}\): the local segment coordinates decay from its two ends geometrically, so \(\sum_{j=0}^{r+2}\psi(F^j(F^{-1}y))=(r+3)\psi(p)+O(1)\) by Hölder continuity, with the two exterior dates contributing bounded terms. Cover the smaller such Bowen ball by symbolic cylinders on \([-J,r+3+J]\) intersecting it; with a fixed sufficiently large buffer their entire images lie in the larger Bowen ball and hence in the exact marker event. Their union has \(\mu_\psi\)-mass at least \(c e^{-\theta r}\) and is a valid lower test in the actual symbolic periodic law. This avoids any assumption of absolute continuity of the half-density measure or a smooth boundary collar.

If \(\theta\ge\log\lambda_p\), the union bound over the \(m\) possible run starts gives
\[
  \nu_m\{\text{any }r\text{-date }U_p^0\text{ run}\}
     \le Cm e^{-\theta r}+o(1)\le C'\lambda_p^{-b}+o(1).
\]
For each member of the finite frozen list take its fixed \(b\) sufficiently large that the sum of these bounds is below \(\epsilon_0/2\).

If \(\theta<\log\lambda_p\), let \(\delta=1-\theta/\log\lambda_p>0\), a fixed number. Sample the lower exact-marker cylinder event at \(n=\lfloor m/H_N\rfloor\) dates \(jH_N\), where \(H_N=\lceil C_D\log N\rceil\) exceeds the cylinder lag threshold and the run duration. Every pair of sample dates has cyclic separation at least \(H_N\). The event count \(X\) has mean \(\gtrsim n e^{-\theta r}\asymp N^\delta/\log N\to\infty\), and variance bounded by \(C E X+O(n^2 N^{-D})\), from the Bernoulli diagonal and the uniform two-mark estimate just proved (choose fixed \(D\) sufficiently large). Chebyshev implies \(\nu_m(X\le1)=o(1)\), uniformly on the canonical band, even if \(\delta\) is tiny positive.

Each frozen target by the intrinsic marker theorem has **exactly one** long \(p\)-run (of length \(r+1\) or \(r+2\)), and no other \(U_p^0\)-runs of length at least \(r\). Thus it can have at most one hit of the exact lower-marker event, and hence at most one sampled hit. The frozen target probability is \(o(1)\) in this second case for each of the finitely many fixed \(k,b\). Combining both cases and using the relative W6 half-weight comparison proves uniform mass below \(\epsilon_0\) for the frozen union, after increasing the fixed \(b\)'s if needed. These choices do not affect the sign, amplitude-ratio, or internal-bin conclusions of the previously verified insertion families.

## 2. Small phase adjustment of the entire nonfrozen reserve

At a canonical clock \(m\) set \(a_\gamma=m\beta_\gamma\), \(\zeta_\gamma=a_\gamma/|a_\gamma|\), \(B_m=\sum_{\gamma:m}|a_\gamma|\asymp e^{Pm}\). Let \(F_m\) be the frozen target subset (union over the fixed list), \(R_m\) the remaining primitive orbits. All \(a_\gamma\) are nonzero at these clocks by the original full-trace/ground comparison. The reserve mass \(Z_m=\sum_{R_m}|a_\gamma|\ge(1-\epsilon_0)B_m\).

The actual half-density doubled phase cap at \(m\asymp N\) is
\[
 \left|\sum_{\gamma:m}|a_\gamma|\zeta_\gamma^2\right|\le C N .
\]
This is the actual auxiliary-dimension \(2N\) and W6 Wiener comparison of native_unitarity_consistent_phase_completion_obstruction.md section 3 equation (3), translated from rooted to geometric notation. Therefore the analogous reserve sum \(S_{2,R}=\sum_{R_m}|a_\gamma|\zeta_\gamma^2\) obeys \(|S_{2,R}|/Z_m\le\epsilon_0/(1-\epsilon_0)+o(1)<1/4\).

For complex parameter \(u\) of modulus at most \(C_0N\), leave all \(\eta_\gamma=1\) on \(F_m\). On \(R_m\) use the unit phases
\[
 \eta_\gamma(u)=
  \frac{1+2u\overline{\zeta_\gamma}/Z_m}
       {|1+2u\overline{\zeta_\gamma}/Z_m|}.
\]
The real Taylor estimate of the normalized phase near one, as in the same cited equation (4), gives
\[
 \sum_{R_m}a_\gamma(\eta_\gamma(u)-1)
   =u-\overline u\,S_{2,R}/Z_m+\mathcal R_m(u),
 \quad \mathcal R_m(0)=0,\quad
 \operatorname{Lip}\mathcal R_m\le C_{C_0}N/Z_m .
\]
Consequently any prescribed increment of modulus at most \(3N\) is realized exactly, by contraction on a sufficiently large fixed-radius-multiple \(C_0N\) disk. Moreover \(\sup_{R_m}|\eta_\gamma-1|\le C N/Z_m\) is exponentially small in \(m\).

## 3. Exact all-clock determinant completion and repeat caps

Use the low-energy target from TRACE1223 and the high-energy target from TRACE1883, both exact unitary comparison spectra with native determinant, identical pressure-prefix \(p'_m=p_m\) for \(m<q_N=\lfloor\log N/P\rfloor\), transition zeros \(q_N\le m<q_N+K\) and \(|p'_m|\le N\) for all later times. They also have the required two distinct canonical asymptotics. Perform the TRACE1223 period-by-period recursive scalar rephasing: primitive period \(m\) changes the trace at clock \(m\) by the corresponding rooted first sum, and all proper-repeat contributions to this clock have already been assigned. At clocks outside the canonical band there are no frozen targets, and use the exact bulk-plus-reserve realization of TRACE1223 section 5 (which depends only on the already assigned proper-repeat subtotal, not on how it was attained). In the canonical band use the small-angle reserve correction of section 2. The trace increment required from the original first sum is at most \(3N\) eventually: desired and original full unitary trace moduli are at most \(N\), and both the original and the previously reassigned proper-repeat masses in absolute value are \(O(1)\) at \(m\asymp N\). Indeed scalar phases preserve absolute repeat weights and the bound in TRACE1237 section 1 before its signed refinement is \(C e^{Cm/N^2}\sum_{d\le m/2}5^{-(m/2-d)}=O(1)\) on this band. Thus the exact recursive target matching succeeds. Every frozen primitive keeps its actual \(T_{\gamma,N}\) unaltered (not merely preserved relative phases).

Absolute convergence in a small disk and equality of the complete trace sequences imply that the rephased W6 Fredholm product is exactly the finite target unitary characteristic polynomial as normalized analytic germs, as in TRACE1223. The ground moduli, transverse ratios, repeated absolute powers, all geometric diagonal contributions and equal-primitive multiplicity-matched ratio coefficients remain unchanged.

At every changed period \(d\) in the canonical band, the small phase change also retains the numerical repeated-power cap. Write \(\ell_0=(\log\lambda)/2\). The ground bound in TRACE1223 section 5 is \(\max_\gamma|\alpha_\gamma|\le e^{-(\ell_0-.0002)d}\), with \(\sum_{\gamma:d}d|\alpha_\gamma|^2\le C e^{Cd/N^2}\). For each repeated power \(j\ge2\), each bare character \(J\) (modulus one), use \(|\eta_\gamma^j-1|\le j|\eta_\gamma-1|\) and \(|\operatorname{Tr}T_\gamma^j|\le C|\alpha_\gamma|^j\). The change of its complete rooted primitive marked sum has absolute value at most
\[
 C j N e^{-Pd+Cd/N^2}
                       e^{-(\ell_0-.0002)(j-2)d}.
\]
Here \(Z_d\gtrsim e^{Pd-Cd/N^2}\) and the frozen phases are unchanged. The actual half-pressure bound TRACE1488 gives \(P\ge\ell_0-\delta_\tau\), \(\delta_\tau<10^{-6}\). Thus for sufficiently large \(N\) the previous bound is at most
\(CjN e^{-(\ell_0-.001)(j-1)d}\), in the native numerical W17 scope. Add the existing native marked cap on the original primitive sum. Outside the canonical band the TRACE1223 comparison retains the marked primitive caps by its own construction, and the short protected prefix never changes. The same divisor summation as TRACE1223 section 5 restores the full numerical W17 bounds; equivalently the extra change in this band can be summed geometrically over \(d\) dividing the repeated clock, with the stronger exponential margin before replacing \(.001\) by its final cap. Exact geometric/auxiliary-dimension phase identities are not preserved, independently of these numerical inequalities.

The proof works for a fixed finite list of selected protected families on their stated canonical clocks, not for unbounded \(k\) or a universal list of all possible physical phase relations. Source monodromies themselves need not be frozen unless they also belong to a protected target set; an identity relating their absolute phases to a frozen target may therefore change. The common source phase cancels from the internal selected pair products at issue. It shows the full explicitly frozen selected-sector signed data can coexist with radically different exact total canonical traces in nonnative completions. It cannot be used to contradict the literal native map's BGS conjecture; it isolates additional genuine cross-source relations as indispensable.
