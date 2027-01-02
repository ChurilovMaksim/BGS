# The physical exact half through a fixed negative Lyapunov strip

Let \(H=\log(3+2\sqrt2)\), \(L=(\log N)/H,\ N=41^n,\tau=10^{-80}\). There exists a fixed \(\delta>0\) for the actual map such that both statements below hold for the same integer \(B_N=\lfloor\delta L\rfloor\) and \(R=\lfloor bN\rfloor\) on the literal macroscopic register. Put
\[
 V_{d,m}^{B}(j)=m^2\sum_{-B_N\le r,s\le R}(r+s-d-j+1)_+\,
                               a_{N,d}(r)\overline{a_{N,d}(s)}.
\]
Use the true single profile with all odd-deck signs and precisely the two hard maximal flags of 65ef97c7 (2); negating \(V\) gives the sign of the physical union. Uniformly for \(|j|\le .01L\), including both genuine half thresholds,
\[
 \sup_{5N/4\le m\le7N/4}\sum_{d\le .97L}|V_{d,m}^{B}(j)|=O(N^{-.007}).
                                                                            \tag{1}
\]
Moreover in the original **canonical clock normalization** one can go further:
\[
 N^{-2}\sum_{5N/4\le m\le7N/4}
       \sum_{d\le1.48L}|V_{d,m}^{B}(j_m)|=O(N^{-.012})                     \tag{2}
\]
for every admissible choice \(|j_m|\le.01L\), including \(j_m=2\lceil m/2\rceil-m\). No positive-side cutoff was introduced, and dates as negative as a fixed multiple of \(-\log N\) are included. The remaining larger negative overhangs and the further slips are not adjudicated here. A canonical product bound for a single short family does not compute the cold BGS selection.

## Global normalized *finite-radius* estimates, with no exponential cost in the slip

Write \(a=(H+\eta)/2,\eta=10^{-5}\). We show for \(0\le k\le C_0\log(3N),\ d\le C_0\log(3N)\),
\[
 N |a_{N,d}(-k)|\le C_{C_0} e^{ad}(1+d+\log N)^C e^{A k} N^{-.98}
                    +O_{C_0,M}(N^{-M}).                                    \tag{3}
\]
The geometry exponent \(A\) is fixed, independent of \(C_0,d,k,N\). Equation (3) is useful only for an adequately small coefficient of \(\log N\); in particular it asserts neither smallness for arbitrary logarithmic coefficients nor a uniform estimate on unrestricted long holonomies. It is an estimate on the **original single tilted profile itself**, not an extrapolation of an above-half pair formula to ineligible lengths.

At a fixed true short root \(X=H_{\rm conj}\xi\), initialize global product labels on its two complete axes as in 82698a05 §§1–2. The equivariant conjugacy takes a bare product rectangle to the region between the corresponding true leaves; monotonicity and the invariant cones bound the arclength of each crossing plaque by a constant times one plus its plane diameter. At the positive \(d\) switch and \(t=-k\), the bare unstable size of the **output**, and of the crossing, is \(O(\lambda^k)\), bounded stable size of input and crossing is \(O(1)\), and the input unstable size is at most \(C\lambda^{k-d}\). For every intervening \(0\le j\le d\), the moving unstable size is \(O(\lambda^{k+j-d})\), the stable size is \(O(1)\). These statements stay true on the whole rectangle to both axes and are independent of \(d\) in the upper bound. Set \(D=2+\lambda^k\). The lifts on all these boxes stay within \(CD\) in *physical* distance of their corresponding moving true axes and center, by the bounded displacement of the equivariant conjugacy. Thus one may use the following controlled version of a large normalized chart.

On such lifted boxes the chart in axial arclength first has local \(C^{1,.99}\) norms and inverse norms \(\le C D^C\). Here is why the cost is polynomial rather than \(e^{CD}\). Project each local cell onto its centered-axis transversals by real holonomies along true leaf segments of arclength \(O(D)\). For the stable projection iterate forward \(n=\lceil C'\log D\rceil\) to shrink the segment to local length by the uniform contraction \(1/5\); for the unstable one iterate backwards. Locally the transported holonomy is \(C^{1,.99}\) with uniform bound from bb7a85f5 §1 (the physical cone graph transform allows the stronger exponent .995); the pre- and post-compositions by \(F^{\pm n}\) have \(C^2\) costs \(e^{Cn}\) on their smooth one-dimensional plaques. The propagated input cell may need to be shrunk to radius \(D^{-C}\) for the local transported chart, which costs another polynomial in passing to a unit Hölder seminorm: cover smaller pairs locally and bound the difference of more separated derivatives by twice their uniform supremum divided by that radius to the exponent .99. The identical argument gives inverse bounds and the transversality angle has a fixed positive lower bound. This is precisely the long-holonomy proof in 82698a05, with its improved initial exponent and **radius \(CD\), not \(e^{C(d+k)}\)**. There are only polynomially many cells for a full finite rectangle and no composition of a distortion factor for each successive unit of its axial length.

Normalize the arclength axes by integrating their true positive area densities on each axis, as in bb7a85f5 §1, with the original unit unstable/dual stable tangent normalization. On the finite boxes just proved, densities and their reciprocals and \(C^{.99}\) seminorms cost only \(D^C\); integrating along coordinate intervals of polynomial length and inverting a positive derivative with polynomial lower bound preserves these polynomial \(C^{1,.99}\) budgets. All filled intermediate bare rectangles remain in those boxes, so area invariance on both normalized axes gives their true diagonal transport through \(d\) with \(r_*=R_d(X)\); no product of \(d\) rough chart constants enters. The resulting product density \(\rho_X\) and its inverse are polynomially bounded. The mixed-regularity identity of 806af14a §1 still applies: its proof uses only the \(C^{1,.99}\) chart, the two transverse fields, bounded division by their frame determinant and the length of an interval, all polynomial here. Thus \(\|\rho_X\|_{C^\alpha_u(C^\alpha_s)}\le D^C\), \(\alpha=.99\), on each actual filled rectangle. Raw stable sign intervals at the initial center are bounded and separated from zero uniformly (they are the original fixed-scale \(d\)-normalized stable aperture); the normalized unstable coordinates and their interval lengths are bounded by \(D^C\). Nonzero unstable outer/inner coordinates have inverse lower bounds \(\le D^C\): in bare coordinates they are separated from zero in true outer physical distance by uniform continuity of the inverse conjugacy, then use the polynomial chart bound. These controlled estimates are all that the following integral calculation needs.

## Mixed endpoint waves at the genuine negative dates

Work now in the **unscaled large** output unstable coordinate \(u\), so the phase frequency is \(N\), not \(N/R_{-k}\). Area invariance and half-Jacobian exchange at this true root give the exact phase and amplitude, up to its original inverse action and \(r_*^{-1/2}\),
\[
 \phi(u,s)=\int_0^u\int_{s/r_*}^s\rho_X(w,y)\,dy\,dw,\qquad
 A(u,s)=\sqrt{\rho_X(u/r_*,s)\rho_X(u,s)},\quad
 p=(u/r_*,s),\ q=(u,s/r_*),\ z=(u,s).
\]
This is the actual swept rotor by connection invariance on the complete lifted plaques of bd53b09d, first compared to its value on the stable axis at the true fixing lift, and by integration of the curvature over a **finite** rectangle. The full fixing lift already specifies the common phase; changing cells does not reset any deck term. Its derivatives are precisely (2) of 806af14a with \(l=1\), now with all upper bounds and reciprocal lower bounds \(D^C\). Indeed \(\phi_s/u\) is a positive bounded average of \(\rho_X(w,s)\) thanks to the period identity; \(\phi_u\) stays away from zero by the actual stable maximality test and the polynomial lower density bound. The two original unstable sign intervals need not be filled in the endpoint field \(G(-k)\). Use mixed \(u\)-mollification at scale \(N^{-1}\), integration by parts of the smoothed \(\phi_u\) term, and the true \(s\)-oscillation as in 806af14a §2. The integral of \((1+N|u|)^{-\alpha}\) on an interval of polynomial length is at most \(D^C N^{-\alpha}\) (even if it includes zero); the genuine sign faces have \(|u_*|^{-1}\le D^C\). The result is \(D^C N^{-1.98}\), uniformly in \(d,k\). In particular no pointwise \(C^{1,.99}\) assumption on *infinitely* long holonomies or summation over \(e^{Cd}\) artificial cell counts was used.

The true imaginary insertion is retained. From (5) of 806af14a, \(\|v_h\|_{C^{.985}}\le Ch\). The past unstable lengths of the two points in each defect and their directional Lipschitz constants in \(u\) are now \(\le D^C5^{-i}\) (polynomial chart speeds times genuine backward contraction). For the future differences the stable lengths and their directional Lipschitz constants in \(s\) have the same polynomial-prefactor forward contraction. The finite short word on \(p\) has sup \(\le Cdh\), \(C^{.985}_s\le hD^C(1+d)\) by stable contraction. The total sup of the actual real-valued imaginary-log defect is \(\le h D^C(1+d)\). The elementary **real** remainder bound \(|e^{ix}-1-ix|\le x^2/2\) applies regardless of whether that upper bound is small. With the true half-density and finite polynomial lengths its integrated quadratic cost is \(\le D^C(1+d)^2 h^2\). The directional first-order integrations yield \(\le D^C(1+d)h N^{-.985}\) in these same coordinates. Consequently the whole genuine area integral per fixed root is \(\le D^C(1+d)^2 N^{-1.98}\). The root prefactors sum to \(\le C e^{ad}\).

Finally repeat 806af14a §4 for the negative range. The cylinder comparison and the control of the signed test chart budget in 45f85dec already cover every *fixed logarithmic coefficient of either sign* with arbitrary additive precision. The bound just proved uses only positive root weights at the actual \(d\). Their integrated unsigned half-density majorant is \(\le C e^{ad}D^C\), by the same centered finite rectangle, independent of how many fundamental cells would be needed before regrouping all deck translates of one root. The change of equilibrium and the local real log cost \(O_{C_0}(N^{-2}\log(3N))\) relatively to that majorant, by the true two-tail real bound in bd53b09d (past and future may require \(O(k+\log N)\) steps to enter short neighborhoods). The calibration constants are the same \(L_{-d}(-d),L_d(0)\) already checked there. This proves (3). The constants outside \(D^C\) and pure inverse-power error may depend on the fixed coefficient of the logarithmic schedule, not the preexisting exponent \(A\) in (3).

## Per-clock and canonical summation

Use (3) for the negative indices only. For \(t\ge0\), 806af14a (6)–(7) and the true tail 907d3fe2 (6) give \(\sum_{t=0}^{R}|N a_t|\le C(1+\log N)^C e^{ad}\). With one negative and one positive index the true hinge is at most \(O(1+\log N)\) after cutting the positive index at a sufficiently large fixed \(K\log N\) with arbitrary inverse-power loss, including the hinge and placements. The same holds for two negative indices, whether or not the hinge is active. Thus, for \(d\le1.48L\),
\[
 \left|V^B_{d,m}(j)-V^0_{d,m}(j)\right|
 \le C(1+\log N)^C e^{2ad}\{N^{-.98}e^{A' B_N}
                                    +N^{-1.96}e^{2A' B_N}\}+O(N^{-M}),
\]
indeed this bounds the sum of *absolute values* over these additional signed two-flag terms. Fix \(\delta>0\) sufficiently small that \(A'\delta/H<.0005\). For (1), \(e^{2ad}\le N^{.970006}\); the negative additions and all logarithmic slip counts fit the stated rate together with 806af14a (1). For (2) the same sum is at most \(N^{.501}\) times logarithmic factors per clock on the larger prefix, hence negligible there after the original \(N^{-2}\) average across \(O(N)\) band clocks. No restriction on the \(m\)-dependence of \(j_m\) was used.

On the nonnegative square for this larger prefix use the actual one-sided identity (8) of 806af14a and its proof, **before** its last numerical choice of slip cutoff; (6)–(7) there hold with \(d\) in any fixed logarithmic window. After dividing a per-clock bound by \(N\), the leading anti-diagonal exponent has ceiling
\[
             -1-1.96+[1.48+.98(1.48+.01)](1.000006)<-.0197 .
\]
The true lower-axis term has ceiling \(-1-.98+1.48(1.000006)<-.4999\), and the tilted-profile transfer \(-2+1.48(1.000006)<-.5199\). The logarithmic factors including the slip count fit (2). This second claim is not the stronger per-clock \(N^2\) suppression through \(1.48L\); it is precisely the \(N^{-2}\) sum over physical clocks, with a modulus taken already at each original clock and slip.
