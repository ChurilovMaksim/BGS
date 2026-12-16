# Higher-period centre transfers: exact phase-resolved short-loop signed aggregate

Literal fixed \(\tau=10^{-80}\), zero character on odd \(N\), physical \(F=C_\tau L\), canonical \(m\in[5N/4,7N/4]\), \(w(t)=16(1-4|t-3/2|)_+^2\), normalized by \(N^{-2}\). This is an actual once-counted different-primitive **narrow** sector outside both previously completed broad envelopes (three-port AP and fixed-point short residence). It is not the whole remaining scalar and not the net contribution of this topology after arbitrary enlargements. The proof does not estimate unshadowed pairs or interactions of many transfers.

## P1. The selected family and its limit

Set \(R^2=3/5\), \(\delta=R/\sqrt N\), \(D_N=\lfloor10^{-5}\log N\rfloor\), and \(L_N=C_L\log N\) a sufficiently large logarithmic margin. Choose the exact normalized local area/product chart of TRACE-599 §2(4), TRACE-772 §2(3), with a consistent oriented adapted symplectic frame (positive first unstable coefficient normalized to one in the bare Darboux eigenbasis). Write \(\lambda_z\) for the instantaneous unstable multiplier, \(5<\lambda_z<6\), and let
\[
  B_{z,N}=\{\Psi_z(u,s):\delta/\lambda_z<|u|\le\delta,\ |s|\le\delta\}.
\]
The two-axis density \(q_z\) equals one on both axes. Axis covariance is \(\Psi_{Fz}^{-1}F\Psi_z(u,s)=(\lambda_z u,\lambda_z^{-1}s)\) on the chart overlaps. Goodness excludes self-tracking at unequal cyclic offsets over \(J=\lceil C_J\log N\rceil\) consecutive dates at the fixed small cone tolerance; require both shores good. The constants are chosen so the already proved bad-root \(\rho_m\)-mass is \(O(N^{-20})\), \(\rho_m=e^{-S_m\phi}\), and \(L_N\gg J+D_N\) and coding radii.

Choose \(2\le d\le D_N\), actual \(p\in\mathrm{Fix}F^d\setminus\mathrm{Fix}F\), and **any phase** \(q\) on the same least-period orbit \(\mathcal O(p)\), of period \(r\mid d\). Define the unique \(\chi\in\{0,\ldots,r-1\}\) with \(q=F^\chi p\). For a rooted period-\(m\) orbit \(x\), choose dates \(A,D\) with \(h=A-D\bmod m\) in
\[
 L_N\le h\le\lfloor m/2-L_N\rfloor.
\]
Use the source chronology S,X,Z: S=[A,A+d), long X=[A+d,D), shorter long Z=[D,A), where the positive cyclic lengths are \(d,g=m-d-h,h\). Require \(x_A\in B_{p,N}, x_D\in B_{q,N}\). Split S into \(S_1=[A,A+\chi)\), \(S_2=[A+\chi,A+d)\). The target pseudoword, cyclically, is \(S_2 S_1 Z X\), omitting the zero length \(S_1\) if \(\chi=0\). Select its true periodic shadow \(y\) with an arbitrary rooted clock; record \(t\), the target start of the inserted d-block. Equivalently delete S from before X and insert the same d-block rotated to phase q before Z. The four (or three) defects are uniformly small in the actual adapted metric: along the short block source points track the true \(p\)-orbit with radius \(O(6^d\delta)\), and at its endpoints \(F^d p=p\), \(F^\chi p=q\). The cyclic inverse as in TRACE-594 §5 supplies the actual shadow. Require primitive good shores.

Let \(\mathcal P_m\) be the actual set of these rooted ordered pairs and use \(\mathcal P_m\sqcup\mathcal P_m^\top\). The canonical signed limit is
\[
 C_{\rm per}=\frac{363}{40}
    \sum_{d=2}^{\infty}
    \sum_{p\in\mathrm{Fix}F^d\setminus\mathrm{Fix}F}
    \sum_{q\in\mathcal O(p)}
       J_{\lambda_p}(\Lambda_{p,d}-1)\,
       J_{\lambda_q}(1-\Lambda_{p,d}^{-1}),
\tag{P1}
\]
where \(\Lambda_{p,d}=\prod_{j=0}^{d-1}\lambda_{F^j p}=\Lambda_{q,d}\) and
\[
 J_\lambda(a)=\frac{2}{\pi a}
     [\mathrm{Si}(2\pi aR^2)-\mathrm{Si}(2\pi aR^2/\lambda)] .
\]
This covers all indicated d, all least-period>1 true centers and all ordered phase pairs on their orbit (not just q=p). The exact interval replay bounds the value by
\[
 C_{\rm per}\in(-0.320611015770,-0.320611015694).
\]
In particular this is a genuinely order-one negative subtotal with **bounded topology** in the exterior of the two earlier fully canceled families. It does not show the actual full exterior has that value or even that sign.

## P2. True nonlinear paired action and normalization

Put \(\Lambda=\Lambda_{p,d}\), \(\mu=\prod_{j<\chi}\lambda_{F^j p}\). Use \(u_A,s_A\) in the \(p\) chart, \(u_D,s_D\) in the \(q\) chart. For \(B=A+\chi\), \(C=A+d\) the source labels are \((\mu u_A,\mu^{-1}s_A)\) in the \(q\) chart and \((\Lambda u_A,\Lambda^{-1}s_A)\) in the \(p\) chart, exactly by successive chart covariance along the d-periodic center; this does not assume \(F^d\) has trivial winding outside that chart. Let \(j_z(u,s)=\int_0^u\int_0^s q_z(v,r)\,dr\,dv\). Exact area covariance gives \(j_{Fz}(\lambda_z u,\lambda_z^{-1}s)=j_z(u,s)\) when the scaled rectangle remains in the next chart; it applies throughout these short arcs since every relevant coordinate is \(O(6^d\delta)\).

For \(\chi>0\), the source \(S_1,S_2,X,Z\) becomes \(S_1,Z,X,S_2\), with incoming-port transpositions \((AC)(BD)\). In the actual target each long arc pins outgoing unstable and incoming stable labels with error \(O(6^d\delta5^{-\min(g,h)})\) by the exact normalized chart along the source. Include the incoming true image at the end of each arc. The short arcs are then propagated in the true local charts along the p-cycle. With \(A,C\) indexed in the \(p\) chart, \(B,D\) in the \(q\) chart, the actual target incoming-index unstable labels are
\[
   (\hat u_A,\hat u_B,\hat u_C,\hat u_D)
 = (\Lambda u_A,u_D,\mu^{-1}u_D,\Lambda^{-1}u_D)
    + O(6^{2d}\delta\,5^{-\min(g,h)}).
\]
Indeed long X starts after jump \(A\to C\) at source \(C\), long Z starts after jump \(B\to D\) at source \(D\); the \(\chi\)-short arc from jump \(C\to A\) reaches the latter start and the \((d-\chi)\)-short arc from \(D\to B\) reaches the former C-indexed short start. In particular \(\hat u_D\) is **\(\Lambda^{-1}u_D\)**, not \(\mu \Lambda^{-1}u_D\), after propagating the latter constraint.

Apply TRACE-780 §1(1) with its actual deck-corrected connection invariant. Each whole two-port swap and its connectors are in one lift of the chart of its own centre; the two charts need not coincide. The p-chart row sum is
\[
 j_p(\Lambda u_A,s_A)-j_p(\mu^{-1}u_D,s_A)
 +j_p(\mu^{-1}u_D,\Lambda^{-1}s_A)-j_p(\Lambda u_A,\Lambda^{-1}s_A)
\]
and the q-chart row sum is
\[
 j_q(u_D,\mu^{-1}s_A)-j_q(\Lambda^{-1}u_D,\mu^{-1}s_A)
 +j_q(\Lambda^{-1}u_D,s_D)-j_q(u_D,s_D)
\]
up to the exponentially localized long errors. Exact \(\chi\)-step transport of the two mixed q rows to the p chart cancels the middle p rows: the first q row becomes \(j_p(\mu^{-1}u_D,s_A)\), the second becomes \(-j_p(\mu^{-1}\Lambda^{-1}u_D,s_A)=-j_p(\mu^{-1}u_D,\Lambda^{-1}s_A)\). Also \(j_p(\Lambda u_A,\Lambda^{-1}s_A)=j_p(u_A,s_A)\). Thus the action difference is exactly, modulo the tiny long-arm error,
\[
 [j_p(\Lambda u_A,s_A)-j_p(u_A,s_A)]
 +[j_q(\Lambda^{-1}u_D,s_D)-j_q(u_D,s_D)].
\tag{P2}
\]
For \(\chi=0\), use the exact three-port \((A,C,D)\) cycle \(A\to C\to D\to A\). Its hats are \(\Lambda u_A,u_D,\Lambda^{-1}u_D\); summing its three \(j_p\) rows gives the same formula by the same transport identity, with q=p. This is not a doubling of a two-cut encounter or a separate artificial period action. No action accumulated along an extensive arc is discarded. Cyclically rotating the actual d-block by a multiple of \(r\) merely gives another reference for the same rooted shadow; see P3.

For the narrow \(\delta\) all chart variables in (P2) are \(O(6^d\delta)\), so replacing \(j_z\) by \(us\) there costs \(O((6^d\delta)^{5/2})\) in the action. The true band phase is \(e(N\Delta A)\), \(e(T)=e^{2\pi iT}\). After multiplication by \(N\) the error is a uniform negative power for \(d\le10^{-5}\log N\). The leading exponents are
\[
  (\Lambda-1)u_As_A+(\Lambda^{-1}-1)u_Ds_D.
\]
Both cell stable bounds are symmetric, so the two signed integrals are even in their area coefficients. The local density is \(1+O(\delta^{1/2})\) on the sampled cells. The actual scalar amplitudes use TRACE-113, fixed_kick_uniform_trace_bound.md §2 equation (4), and physical_primitive_diagonal_phase_modulus_joint_20261208.md §1(3)–(4) for relative implicit physical amplitudes on this clock; no conjectural all-time trace formula. The original source permutation visits each source index exactly once, and the sum of any fixed Hölder power of the true tracking errors is \(O((6^d\delta)^\gamma)\) from long tails and the short arcs (one can even charge \(d\) for every small short error). Using TRACE-599 §4(12) gives \(\rho_m(y)/\rho_m(x)=1+O(N^{-\eta})\) and a difference \(O(N^{-\eta})\) of the physical scalar angles for some absolute \(\eta>0\). Both this error and the \(2\pi N\)-action error are uniform; for the maintained half-Hölder bounds take for example a small \(\eta<1/10\). Hence the exact product on one schedule equals \(\rho_m(x)\) times the two flat exponents up to relative-scale additive \(O(N^{-\eta})\). Neither \(\Lambda\) nor the phase centers are replaced by the bare map.

## P3. Exact phase and temporal counting; the exterior claim

The target shorter long arc Z starts at \(t+d\), predicts source at offset \(d_Z=D-t-d\), and ends at \(T=t+d+h\). The target longer long arc X starts at \(T\), predicts offset \(d_X=A+d-T=D-t\), and ends at \(t\). Thus \(d_X-d_Z=+d\bmod m\). These identities are independent of \(\chi\), including \(\chi=0\). A rotation of the good source as target is impossible by these two distinct macroscopic offsets.

Compare two descriptions of a fixed rooted ordered pair. Each long interval has an overlap of \(J\) dates with one long interval in the other schedule, since the total unavailable short lengths are \(O(D_N)\) and the shorter long interval is \(\gg J+D_N\). Distinct offset predictions on that overlap violate goodness. The two matches are distinct and the longer intervals are the matched pair as their lengths exceed \(m/2+L_N-O(D_N)\). Their offset difference gives the same d. Any opposite-offset intersection has fewer than \(J\) dates in each consecutive component and at most two such components. Thus respectively matched ends differ by \(O(J+D_N)\) (cut outside the union of the two shorter long arcs). In particular \(\Delta_T=T'-T=A'-A\) and \(\Delta_t=t'-t=D'-D\) on consistent lifts.

If \(\Delta_T>0\), between the two T dates old X and new Z compare \(x_{A+i+d}\) to \(x_{A+i}\) at distance \(O(6^d\delta)\) for \(0\le i<\Delta_T\). For \(\Delta_t>0\), after the earlier inserted short block and before \(t'\), the old shorter long arc and new longer long arc compare \(x_{D+i-d}\) to \(x_{D+i}\) at this distance for \(d\le i<\Delta_t\). Up to the first \(d\) dates the true x path directly follows the old periodic center with \(O(6^d\delta)\) error. Similar for slides of fewer than d dates. Apply the same uniform cyclic inverse to a d-cycle with a single closure defect to get a true d-periodic point within \(O(6^d\delta)\) of the corresponding source point in the overlap, for forward or reverse d-displacement as appropriate. Distinct d-periodic points are separated by \(c6^{-d}\) since a closer pair would remain within the expansivity threshold for all d dates. Thus the nearby periodic point is unique and, by continuity and Lipschitz forward evolution, is successively \(F^i p\) or \(F^i q\). Indeed the sum of the two consecutive errors is \(O(6^d\delta)=o(6^{-d})\); this also identifies the later endpoint's associated periodic point with the continued old one, using one extra exact source image as needed. This comparison covers all normalized charts of **distinct phases on the same d-cycle**, without treating their coordinates as being in the same fixed p chart.

By the true axis rule at each step, the relative unstable displacement starts with magnitude \(>\delta/\lambda_p\) or \(>\delta/\lambda_q\), exceeds \(\delta\) after one step, and strictly grows during the slide. It cannot end in the last-exit annulus about the just-identified later center. Interchange the two schedules to exclude negative slides. Hence \(\Delta_T=\Delta_t=0\), the dates and d agree, and the mutually separated d-periodic centers at these two dates are the same. Finally \(\chi\in[0,r-1]\) is uniquely specified by that phase pair. Other ways of splitting the same S at \(\chi+jr\) in \([0,d)\) give exactly the same shadow, since their length-d rotated blocks all track the same q-centered periodic arc and all else in the reference is unchanged. This is a true division by no artificial multiplicity: the canonical construction uses just one split. Conversely any such rotation with start in the prescribed q-chart has its rotate position congruent to \(\chi\bmod r\) once \(6^d\delta=o(6^{-d})\).

For transpose comparisons the inverse tracking offsets on the original longer/shorter intervals are \(-d_X,-d_Z\) respectively. The longer intervals in two candidate orientations both exceed \(m/2+L_N-O(D_N)\), so they overlap on \(J\) dates. Their inverse order difference is \(-d\), inconsistent with a positive \(d'=O(\log N)\) on the swapped candidate. This gives literal disjointness with all the transposes, even at differing d.

**Cross-topology disjointness.** Three macro AP offsets cannot all match the two long offsets of this family: each has a \(J\)-long overlap, and common source goodness forces equality. This applies to either orientation and to the entire broad AP envelope. For a common pair with the earlier opposite-short fixed-p family (including all-residence and wide radii), compare the two longer interval ends on the target clock. On our side the longer X ends at \(t\) and predicts \(x_D\) at a center q with least period >1; on the earlier side the longer Z ends at the W' start \(T_{\rm old}\) and predicts \(x_{A_{\rm old}}\) at a fixed point. The longer offsets agree, and so do the shorter offsets, or else goodness is violated. Consequently their positive imbalance d is identical, not merely a divisor; if exactly one side was transposed the difference would be \(-d\), impossible. From the earlier of these two ends to the later, after its first short gap of length at most \(d+1\), the earlier shorter and later longer intervals compare source points d apart consecutively. Start from the earlier center, directly propagating for the first at most \(d+1\) dates along its own true orbit; then use the same uniform d-periodic closing/nearest-centre argument with radius \(O(6^{d+1}\widetilde\delta)\), where \(\widetilde\delta\) is the larger of the two widths. Even for the previous broad width \(N^{-10/21}\), since d is forced equal to our \(d\le10^{-5}\log N\), that radius is \(o(6^{-d})\). The later center is thus precisely an iterate of the earlier center. This contradicts fixed vs least-period>1. The comparison also covers slides shorter than one short gap by direct propagation. Hence the selected sector is genuinely in the remaining exterior, not another subcell of an already canceled broad envelope.

## P4. Uniform Gibbs, count, and signed series

At a fixed \(d,A,D,t,p,q\) there are two sampled original positions (A,D), with macroscopic or sufficiently long logarithmic gaps, nothing is mixed as four independent cut positions. Apply TRACE-594 §3(9) to logarithmically padded words at A,D, with \(C_L\) large relative to these radii. Independent area is the stationary marginal for the true pressure-zero potential \(-\phi\). Boundary weight is exponentially small, and a hard cell wall halo of arbitrarily small polynomial width has uniformly small area in the normalized charts. The phase functions have only polynomially growing norm since \(6^d\le N^{10^{-5}\log 6}\). Per-center positive support mass is \(O(N^{-2})\); product errors from P2 are relative to that mass. Thus after scaling both chart pairs by \(\sqrt N\), the signed sum per fixed center and time/root schedule is
\[
 N^{-2}J_{\lambda_p}(\Lambda_{p,d}-1)J_{\lambda_q}(1-\Lambda_{p,d}^{-1})
       +O(N^{-2-\eta}).
\]
The original root \(x\) is already in this pressure sum. For fixed p,q,d and schedule the target map is injective by undoing the same permutation and expansivity; the same bulk tracking and actual modulus comparison give negligible bad target weight as for the source. A source satisfying both cell tests cannot be counted at another p,q for the same d since true d-periodic points are separated. The number of ordered phase pairs is at most \(d6^d\) (by actual structural conjugacy and the cat fixed-root count). The total normalized band error is \(O(N^{-\eta}\sum_{d\le D_N} d6^d)=o(1)\), because \(10^{-5}\log6\ll\eta\).

For each fixed d and each allowed phase pair the schedule count is \(m^2(m/2+O(\log N))\): \(m\) choices for each absolute anchor/root clock and the indicated interval for h. The pair is once counted by P3 so the directed schedule sum is exactly the actual directed subtotal; adding the conjugates from the disjoint transposes and then the normalized canonical clock sum converts \(2\cdot(1/2)\int t^3 w(t)\,dt=363/40\). Each \(J_{\lambda_q}(1-\Lambda^{-1})\) is at most 2 in absolute value by the real cell area. The other factor is at most \(70/[27(\Lambda-1)^2]\) from the elementary Si tail and \(5<\lambda_p<6,\ \pi>3,\ R^2=3/5\). Using \(\Lambda\ge(23/4)^d\), the aggregate tail in d is controlled by a constant times \(\sum d(96/529)^d\). In particular it survives limit exchange without an assumption about absolute orbit-pair weights, and the \(D_N\) truncation disappears in the **signed phase factor** limit (P1).

The reason for the count of center pairs is exact: \(n_d=\#\mathrm{Fix}F^d=\lambda_0^d+\lambda_0^{-d}-2\), primitive counts in centers satisfy \(a_r=n_r-\sum_{j\mid r,\ j<r}a_j\), and \(\sum_{r\mid d,\ r\ge2}r a_r\) counts the ordered center pairs. In particular 56, 576, 4536 for d=2,3,4. The phase of q is not a spurious r-fold duplicate; P3 already proved exact identification of both visits. The actual multipliers are enclosed within \(10^{-20}\) of \(\lambda_0=3+\sqrt8\) by the uniform small-kick derivative bound in the adapted frame (first unstable coefficient one; the off-diagonal factor itself is tiny). The certified outward replay bgs_20261216_periodic_centre_short_transfer_interval_replay.js evaluates the d=2,...,20 intervals using \(n_d,a_r\), product enclosure for \(\Lambda\), actual one-step phase enclosures for \(\lambda_p,\lambda_q\), and alternating Si series or integration-by-parts tail with certified trigonometry. It bounds all \(d\ge21\) by \(3.534\cdot10^{-13}\). The d=2 part alone lies in \((-0.285443530468,-0.285443530393)\); the higher-period aggregate is not an unquantified conjectural sign. The all-physical analytic result is (P1); the replay certifies only elementary arithmetic, interval and coefficient bounds, not the dynamical comparisons.

## P5. Scope and the unbounded-combinatorics issue

These are still near-periodic two-long-track transfers: a pairwise local move of a single d-block, split at a canonical periodic phase, no arbitrary number of long arcs. They lie outside the previously zero-total broad AP and fixed-p short families and contribute a genuine nonzero value in this hard aperture. Excluding them as well from the residual gives \(V_N-4-C_{\rm per}+o(1)\). A finite-topology signed subtotal is not a statement that the full topology has nonzero mass after an aperture completion, and neither its existence nor the prior cancellations establish that all of the \(-4/3\) correction comes from unbounded combinatorics. In particular the theory here omits short insertions at inequivalent periodic center cycles, connected nonlocal windings, and pairs with no such long-offset decomposition. No proof assigns those a negligible signed contribution.
