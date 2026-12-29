# Sparse exact retuning of the whole signed primitive Euler determinant and its sharp spectral atom cost

Fix the literal odd tower \(N=41^n\), \(\tau=10^{-80}\), the original \(U=U_N\), and its exact W6 primitive trace-class monodromies \(T_\gamma=T_{\gamma,N}\), including the scalar action in the trace convention. Set \(d=d_\gamma\), \(z_\gamma=d\,\operatorname{Tr}T_\gamma\), \(b_\gamma=|z_\gamma|\), \(W_d=\sum_{d_\gamma=d}b_\gamma\). The complete native trace is \(p_m=\sum_{d\mid m}\sum_{d_\gamma=d}d\,\operatorname{Tr}T_\gamma^{m/d}\). Throughout, assigning \(\eta_\gamma\in\mathbb S^1\) means replacing the entire monodromy by \(\eta_\gamma T_\gamma\), so its repeats carry the actual powers \(\eta_\gamma^{m/d}\). This is a **comparison of primitive actions** at one level, not a perturbation produced by the native Hamiltonian. No action independence of the actual map is assumed.

Let \(V\) be *any* \(N\)-dimensional unitary with a feasible finite prefix: for the fixed native constant \(C_0\) below, there is some assignment reproducing \(\operatorname{Tr}V^m\) at \(1\le m<D_N=\lceil C_0\log N\rceil\). In particular this holds for every already feasible full unitary determinant. Put
\[
 \Delta_m=\operatorname{Tr}V^m-\operatorname{Tr}U^m,\quad
 E_d=\sum_{d_\gamma=d} b_\gamma|\eta_\gamma-1|,\quad
 S_d=\sum_{\substack{d_\gamma=d\\\eta_\gamma\ne1}} b_\gamma .             \tag{1}
\]
The two costs differ: \(E_d\) charges chord lengths; \(S_d\) charges the entire native mass of each label whose phase changes, however slightly. Both are in **unnormalized coherent** units.

**Theorem.** For all sufficiently large \(N\) one can copy the chosen prefix assignment exactly and choose the remaining phases so that the Euler determinant germ is **exactly** \(\det(I-sV)\), at every clock, with no residual zero-free factor. For constants \(c,C,A>0\) independent of dimension, target, period and feasible prefix, simultaneously at every \(m\ge D_N\),
\[
 \begin{split}
 \big|E_m-|\Delta_m|\big|&\le C N^A e^{-cm},\\
 \tfrac12|\Delta_m|-C N^A e^{-cm}
 \ \le S_m&\le (\tfrac12+C/N^2)|\Delta_m|+C N^A e^{-cm}.                \end{split}\tag{2}
\]
In fact \(E_m\le CN\) there. Thus on every fixed positive proportional clock band the fraction of native primitive half-density mass on which the phase was changed at all is \(S_m/W_m\le C N e^{-Pm}\), \(P=P_F(-\log J^uF/2)>0\). The exponentially predominant complement is **literally untouched**, not just close in phase. Matching includes every repeated monodromy and all signed unmatched interactions as read by this finite comparison polynomial. It does not impose the original action relations between different primitive labels.

There is also a sharp, fixed-dimension boundary rigidity statement. Write \(\nu_a=\operatorname{mult}_V(a)-\operatorname{mult}_U(a)\) on the finite union of the two spectra. Over *all* phase assignments having exactly this target unitary polynomial (or also requiring the chosen feasible prefix phases), one has
\[
 \inf_\eta\,\liminf_{H\to\infty}\frac1H\sum_{d\le H}E_d^2
 =\inf_\eta\,\limsup_{H\to\infty}\frac1H\sum_{d\le H}E_d^2
 =\sum_a|\nu_a|^2.                                                       \tag{3}
\]
Let \(M_1=\lim_{H\to\infty}H^{-1}\sum_{m\le H}|\Delta_m|\). The same infima of the mean of \(E_d\), or of the logarithmic mean \((\log H)^{-1}\sum_{d\le H} E_d/d\), equal \(M_1\). These minima are achieved simultaneously by the assignment in (2). In particular a genuinely changed exact unitary spectrum has \(M_1\ge\max_a|\nu_a|\ge1\) and (3) at least two; for two distinct spectra of equal determinant the latter is at least four. Thus absolute summability of the *unexponentially weighted* chord tail \(\sum_\gamma|\operatorname{Tr}T_\gamma||\eta_\gamma-1|\) already forces the exact same spectrum. More strongly, if its sum through period \(H\) divided by \(\log H\) has liminf less than one, the spectrum is unchanged. No simplicity, minimum gap, rate of late-time torus equidistribution, or order exchange between the \(H\) and \(N\) limits occurs in (3).

## 1. Native inputs and a uniform cone at every sufficiently long clock

TRACE1223 §§1,5, TRACE625 (W1), (W4)--(W6), and the all-character unitary bound give, with \(\lambda=3+2\sqrt2\), \(a_*=\lambda^{-1/2}(1+.0002)<.415\),
\[
 \begin{gathered}
 c e^{(P-C/N^2)d}\le W_d\le C e^{(P+C/N^2)d},\qquad
 b_*:=\max_{d_\gamma=d} b_\gamma\le C d\, a_*^d,\\
 |\operatorname{Tr}T_\gamma^r|\le C|\operatorname{Tr}T_\gamma|\,a_*^{(r-1)d}
      \quad(r\ge1),\qquad
 \sum_{\substack{e\mid d\\ e<d}}\sum_{d_\gamma=e}e|\operatorname{Tr}T_\gamma^{d/e}|
 \le C e^{Cd/N^2}.                                                       \end{gathered}\tag{4}
\]
The lower mass bound is used only for large \(d\). For the repeat ratio the dominating eigenvalue has modulus at most \(a_*^d\), while the complementary trace at a single lap and at \(r\) laps relative to the respective ground powers has modulus at most \(.22^d\) and \(.22^{rd}\) by (W4)--(W6). This also disposes of a possible small-period zero in taking the ratio. The last bound is the phase-independent proper-divisor estimate from TRACE1223, not a signed estimate for arbitrary new phases.

For \(1\le j\le \kappa N\), take \(\kappa>0\) small and fixed. W1 comparing the true full harmonic to the unitary return at \(jN\) bounds its absolute unnormalized sum, including all rooted points, by \(jN\exp[Cj(d/N+.22^d)]\). An immaterial clockwise common unit scalar does not change this bound. Removing imprimitive roots costs at most the last term of (4). Hence the Fourier coefficients of the primitive \(b_\gamma/W_d\)-weighted angle law obey
\[
 |\widehat\mu_d(j)|\le C N^2 e^{-c d},\qquad d\ge D_N,\quad 0<|j|\le\kappa N. \tag{5}
\]
Indeed \(C\kappa<P/4\); after \(C_0\) is taken large, \(N .22^d\le1\). Shrink \(c\) once to absorb all other exponent losses. This is a use of the known transport, not a new marginal phase theorem.

Here is an elementary narrow-cone consequence that is uniform in the direction. On the angle circle in radians let \(F_l\) be the Fejér kernel with Fourier coefficients \((1-|j|/l)_+\), \(J_l=F_l^2/\int F_l^2\), normalized Haar integrals. Take \(l=\lfloor\kappa N/3\rfloor\). Then \(\int F_l^2\ge c l\), \(\|J_l\|_\infty\le C l\), and \(\int(1-\cos t)F_l^2=1/l\) by half the sum of squares of consecutive differences of the triangular coefficient sequence. With a fixed sufficiently large \(L\) and \(\varepsilon=L/l\), the trigonometric polynomial \(G(t)=(\cos t-\cos\varepsilon)J_l(t)\) has mean at least \(c\varepsilon^2\), is nonpositive outside \(|t|<\varepsilon\), and is everywhere at most \(C l\varepsilon^2\). Its coefficients have modulus at most two and its degree is below \(\kappa N\). By (5), after increasing \(C_0\), its integral against any translate of \(\mu_d\) is at least \(c'\varepsilon^2\) for all \(d\ge D_N\), since the entire Fourier error is \(\le C N^3e^{-cd}=o(N^{-2})\). Thus every arc \(|t-u|<\varepsilon\), \(\varepsilon=O(1/N)\), contains native mass at least \(cW_d/N\). Four fixed arcs of half-width \(\pi/12\) centered at the coordinate axes also each contain at least this much. We only need a polynomial fraction, not equidistribution at arbitrary resolution.

## 2. A sparse exact reflection construction at one period

Keep a reserve from each of those four disjoint fixed arcs: add sides until its mass first reaches \(100b_*\), so each reserve mass is in \([100b_*,101b_*]\). All reserves exist by (4)--(5). Write \(B\) for their combined mass and \(v\) for their original complex sum. Then \(400b_*\le B\le404b_*\) and \(|v|<B/2\): replacing all unit directions by the four centers costs at most \(2\sin(\pi/24)B\), and the remaining imbalance of the four individual totals costs at most \(4b_*\). With arbitrary individual phase changes the reserve sums fill the **whole closed disk** of radius \(B\): the largest side is \(\le b_*< B/2\), and polygon closure and the connected interval of attainable radii give exactly this disk (alternatively add one side at a time). In particular any displacement of length at most \(2b_*\) can be supplied exactly by this reserve, at additional chord cost at most \(2B\) and changed mass at most \(B\).

Given a desired signed first-lap change \(w\ne0\) set \(u=w/|w|\). In the remaining arc centered at \(-u\) with half-width \(\varepsilon\), reflect selected complex sides \(z\) in the line perpendicular to \(u\):
\[
             z'=z-2\operatorname{Re}(z\bar u)\,u .
\]
This preserves \(|z|\), and the change is **exactly** in direction \(u\) with size in \([2|z|\cos\varepsilon,2|z|]\). Removing all four reserves costs at most \(404b_*\) of the available mass \(cW_d/N\). Whenever \(|w|\le c_1 W_d/N\) for a sufficiently small fixed \(c_1\), the total available reflected length exceeds \(|w|\). Take sides in any order, stopping just before the first overshoot (or at equality). The residual has norm at most \(2b_*\). Fill it exactly with the reserve, leaving every other phase intact. If \(w=0\) simply change nothing. For the new first-lap change the resulting chord cost \(E\) and charged support \(S\) satisfy
\[
 |w|\le E\le |w|+808b_*,\qquad
 |w|/2\le S\le |w|/(2\cos\varepsilon)+404b_* .                          \tag{6}
\]
The lower bounds are the triangle and diameter inequalities, not heuristic optimizers. The reserve may theoretically use very many minuscule labels: \(S\) is a native **mass**, not an unweighted count.

## 3. Enforcing the full unitary Euler polynomial, not just independent selected clocks

Assign the prescribed feasible phases for \(d<D_N\), then work in increasing integer period. The already changed smaller periods contribute their exact signed repeat difference
\[
 R_m=\sum_{\substack{d\mid m\\d<m}}\sum_{d_\gamma=d}
               d(\eta_\gamma^{m/d}-1)\operatorname{Tr}T_\gamma^{m/d}.
\]
By (4), \(|R_m|\le C e^{Cm/N^2}\) with no induction hypothesis. For \(m\ge D_N\), the required first-lap change is \(w=\Delta_m-R_m\), with \(|w|\le 2N+C e^{Cm/N^2}\le c_1W_m/N\) by (4) and large \(C_0,N\); the bound holds also far beyond \(N^2\). Apply (6) at every such period. The exact trace at each positive integer is now \(\operatorname{Tr}V^m\); future periods cannot affect that trace. The normalized primitive Euler product converges near zero with its unchanged trace-norm majorants and has precisely these logarithm coefficients by the repeat law. Therefore its normalized germ **equals the polynomial** \(\det(I-sV)\). No analytic continuation inferred just from a common set of zeros is needed.

Refine the crude repeat estimate. The prefix satisfies \(E_d\le2W_d\le C N^A\) and (6) gives \(E_d\le C(N+e^{Cd/N^2})\) afterwards. Since \(|\eta^r-1|\le r|\eta-1|\), (4) gives
\[
 |R_m|\le C\sum_{d\mid m,\ d<m}(m/d) E_d a_*^{m-d}
          \le C N^A m^2e^{Cm/(2N^2)}a_*^{m/2}\le C'N^A e^{-c'm}.     \tag{7}
\]
This uses every repeated monodromy, not cancellation between unrelated divisors. Substitution in (6) proves (2). For \(D_N\le m\le N\) the crude bound already gives \(E_m\le CN\); for \(m>N\) use the refined one. For any primitive period \(d\ge D_N\), repetition \(r\ge2\) and arbitrary bounded weights on individual roots, the absolute summed change from that period at the \(rd\) clock is at most \(C rN a_*^{(r-1)d}\) times the supremum of the weights, by the same ratio estimate. No equality of the actual marked sums is asserted. On a fixed Heisenberg band (4) has \(W_m\ge c e^{Pm}\); (2) and \(|\Delta_m|\le2N\) give the support fraction claimed above. In particular either of the already feasible small/large comparison spectra of TRACE1223 and TRACE1883 still admits its **exact** finite polynomial after this sparse reorganization. They have the same native pressure prefix and determinant, with respectively canonical energy tending to zero or of order \(N/\log N\). All original equal-primitive multiplicity matched weights are identical. These statements concern two different libraries of modified phases, not two values attained by the original operator.

## 4. Sharp complete signed all-clock cost and the logarithmic boundary

Consider any exact realization of \(V\). Let \(L_m=\sum_{d_\gamma=m}z_\gamma(\eta_\gamma-1)\); then \(\Delta_m=L_m+R_m\), \(|L_m|\le E_m\), and the first inequality of (7) holds without any growth restriction. Fix \(N\), and \(s=1\) or \(2\). If along a subsequence ending at \(H\) the mean of \(E_d^s\) stays bounded, then \(E_d\le C_N H^{1/s}\) for **every** \(d\le H\). For \(A_1\log H\le m\le H\), (7)'s first inequality gives \(|R_m|\le C_N m^2 H^{1/s}a_*^{m/2}=o(1)\) uniformly, choosing \(A_1\) large. Hence \(E_m^s\ge (|\Delta_m|-o(1))_+^s\). The omitted \(O(\log H)\) target terms cost \(o(H)\) since \(|\Delta_m|\le2N\). This proves the lower limit inequality for *any* assignment, including those with very large sparse alterations and no a priori polynomial bound. If no bounded subsequence exists it is automatic.

For \(s=2\), finite expansion \(\Delta_m=\sum_a\nu_a a^m\) and the geometric-series mean at distinct ratios give the ordinary Cesàro mean \(\sum_a|\nu_a|^2\). For \(s=1\), uniformly approximate the square root on \([0,4N^2]\) by ordinary polynomials; each polynomial in \(|\Delta_m|^2\) is a finite linear combination of geometric sequences, each with a Cesàro mean. This gives existence of \(M_1\). Multiplying by \(\bar a^m\) and averaging gives each \(\nu_a\), so \(M_1\ge\max_a|\nu_a|\). Equal dimensions give \(\sum_a\nu_a=0\); an unequal spectrum has at least one positive and one negative integer multiplicity difference. If the determinant is the same, their total positive magnitude cannot be one: that would replace one eigenvalue by a different single one, changing the determinant. Thus its squared cost is at least four. By summation by parts the lower Cesàro bound for \(E_d\) implies \(\liminf(\log H)^{-1}\sum_{d\le H}E_d/d\ge M_1\). For the construction (2) all three lower bounds are equalities, by exponential summability at fixed \(N\). This proves the minima and the boundary rigidity.

An equivalent signed diagnostic: for any realizing assignment with \(E_m=O_N(m^C)\), (7)'s first inequality gives \(R_m=O_N(e^{-c'm})\), hence for **each** \(|x|=1\),
\[
   \lim_{H\to\infty}H^{-1}\sum_{m\le H}\bar x^m
                        \sum_{d_\gamma=m}z_\gamma(\eta_\gamma-1)=\nu_x ,
\]
where \(\nu_x=0\) off the two spectra. These are complex *unfactored* primitive differences, not counts of matching terms.

**Prior work and limitation.** TRACE1223 and TRACE1883 already gave the small/large exact-degree comparison determinants; the constructions there generally reassign a bulk of primitive phases. TRACE1232 §6 already showed finite-degree rigidity under exponentially summable changes \(R^d\) with some \(R>1\), and computed the Cesàro square of the *spectral trace difference* itself. The critical dimension-compatible action construction and its cited earlier one-clock \(\pi/2\) chart already gave small individual angles or the minimax uniform phase size. The additions here are sparse **exactly unchanged** native phasors outside optimally charged support, full all-clock polynomial equality at once, the sharp minimization (3) for primitive chord budgets, and rigidity at the unweighted logarithmic boundary. The support may depend on the target and the dimension. There is no common shift across all \(N\), no claim that these modified phases arise from one smooth classical action, and no assertion that they satisfy the exact auxiliary-twist identities. The numerical size or sign of the original full unmatched contribution to \(V_N(U_N)\) remains open.
