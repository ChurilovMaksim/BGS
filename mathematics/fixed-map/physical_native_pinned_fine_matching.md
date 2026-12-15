# Coherent fine-bin matching and a negative one-match sector for the pinned map

**BGS-TRACE-757.** 15 December 2026. A hard-equality transfer at the literal kick and exact once-counting laws for actual physical coordinate histories. Throughout, the map is \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), with zero character and odd \(N\). The central result is the strengthened (F4) in F6: the weighted contribution where exactly one of two adjacent named words appears on the other history has limit superior at most \(-14/5\). This is an upper bound on a genuine signed sector, not a value or comparison for the unrestricted form factor.

## D1. Statement

Use ordinary HS space via \(e_x\otimes\bar e_y\leftrightarrow |x\rangle\langle y|\). Put
\[
  \mathcal V=U\otimes\overline U,\qquad
  \Pi X= N^{-1}\operatorname{Tr}(X)I,\qquad
  E_j=\sum_a Q_{ja}\otimes\overline{Q_{ja}}.
\]
At each j independently, \(Q_{ja}\) partition the coordinate sites into bins, each contained in a cyclic interval of at most d sites, \(1\le d\le N^{1/6-\eta}\), \(0<\eta<1/6\). Then
\[
 \left\|E_r\mathcal V\cdots E_1\mathcal V-\Pi\right\|
     \le 2\exp[-c r/(\log N)^2]\qquad (r\ge1).                      \tag{D1}
\]
In particular a prescribed word comparison of length \(r=\lceil C_A(\log N)^3\rceil\) has error at most \(N^{-A}\) for any desired fixed A, taking \(C_A\) large enough. The comparison sums coherently over unknown common labels, not absolute values. All operators in (D1) fix \(I\) and preserve its orthogonal complement.

## D2. Exact one-step inputs

Use fixed_power_plane_comb_flatness.md §§1,3, fixed_kick_uniform_trace_bound.md §2 (TRACE-113), and mathematics/spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md §§1–8. With \(h=(2\pi N)^{-1}\), \(t_*=\tau/(2\pi)\), on arbitrary lifts of grid coordinates \(Q=x/N,q=y/N\),
\[
 U_{xy}=\frac{\zeta_N}{N}\sum_{\ell=0}^3 K_1(Q,q+\ell),\quad
 K_1(Q,q)=C_h e^{iF(Q,q)/h} B_h(Q,q),\quad
 F=F_0+G,\quad F_0=-\frac{3Q^2-2Qq+3q^2}{8}.
\]
Here \(|\zeta_N|=1,\ |C_h|=(8\pi h)^{-1/2}\), and
\[
 K_1(Q,q+4)=e^{i(Q-3q-6)/h}K_1(Q,q).
\]
The complete four-image sum respects the grid lifts by exact periodization. The constituent images need not. The amplitude is bounded by 1.001 on the strip .001 in each variable (Dyson bound in TRACE-113); \(F\) is real on the real slice, \(\|G(t)\|_{.003}\le10|t|\). In particular \(\max |U_{xy}|\le 3/\sqrt N\).

Write the ordinary-half symbol as in physical_native_weyl_column_morse.md, before (Q3):
\[
 g(Q,p)=v(Q)+R(\theta)\cos(2\pi p-\alpha)/100,\quad
 \theta=2\pi Q,\qquad R=(1+\cos7\theta)(1-\cos\theta).
\]
The shift by \(1/2\) in the source is essential. The Hamilton–Jacobi equation \(\partial_t F=g(Q,\partial_Q F)\) gives
\[
 \left\|G(t_*)/t_* - g(Q,(-3Q+q)/4)\right\|_{.002}
       \le 10^7\tau.                                                 \tag{D2}
\]
Indeed \(|G_Q(t)|\le10^4|t|\) by Cauchy, and \(|g_p|\le300\) there including the short interpolation in \(G_Q\), directly from the stated trigonometric formula. Shrinking to strip .001 costs at most \(4!\,10^{12}\) for each partial derivative of total order at most four. Each corresponding error in (D2) is thus below \(3\cdot10^{-60}\).

## D3. The needed high-input bound

Let \(P_d\) project onto site offsets \(|x-y|_N\le d\), and \(P_h\) onto centered Weyl indices \(\rho\in[-N/2,N/2)^2\cap\mathbb Z^2\) with Euclidean length \(>N/40\); the subscript h here denotes high frequency. \(P_d\) commutes with \(P_h\): the Weyl basis on an offset t consists of normalized discrete Fourier characters in the site coordinate, up to unit scalars, with one frequency index \(\pm t\). On \(\operatorname{ran}P_dP_h\) the other (Fourier) index k therefore satisfies \(|k|>N/80\). We will show
\[
 \|P_d\mathcal V P_d P_h\|\le C_\tau N^{-\eta}.                     \tag{D3}
\]
The output offsets \(s\) and input offsets t can each be fixed in \([-d,d]\). Their block is \(U_{xy}\overline{U_{x+s,y+t}}\); take the second coordinates on lifts \(Q+s/N,q+t/N\), even at a wrap. Each of the 16 image pairs contributes
\[
  \frac1{4N} a(Q,q)\exp(2\pi iN\Psi(Q,q)),\qquad
  \Psi=F(Q,q+\ell)-F(Q+s/N,q+t/N+\ell').
\]
Here \(a\) is the corresponding product of amplitudes, reflecting the second analytically by \(B^*(z)=\overline{B(\bar z)}\). Its strip bounds are uniform.

For \(\ell=\ell'\), sum the four terms before taking Fourier coefficients. After extracting \(1/(4N)\), derivatives of order j in q are \(O_j((1+d)^j)\) on the real slice: all phase derivatives of positive order have an offset difference \(O_j(d/N)\). The resulting function is 1-periodic in q because a shift by four in both input lifts contributes \(\exp(2\pi i(-s+3t))=1\) by the displayed kernel identity. Taking M discrete differences in q gives normalized Fourier coefficients at \(|k|>N/80\) bounded by \(C_M((1+d)/N)^M\). Consequently the operator on that input has HS norm at most
\[
 C_M\sqrt N\, ((1+d)/N)^M
\]
on a fixed offset pair: each entry from a normalized Fourier input to a site output costs an extra \(N^{-1/2}\), and there are at most \(N^2\) entries. This part is harmless after multiplying by \(2d+1\), e.g. with M=4.

## D4. Distinct images: uniform finite type

For \(\ell\ne\ell'\) no high-frequency cutoff is needed. Fix two distinct input grid lifts \(q,q'\in[0,1)\), \(\Delta=q-q'\). Subtracting the phases cancels the Q dependence of the quadratic difference, since \(F_{0,Qq}=1/4\) is constant. Thus
\[
 \Psi(Q,q)-\Psi(Q,q')=\text{constant}+t_*\Delta\, p(Q).
\]
By (D2), uniformly through three Q derivatives on the real slice,
\[
 p(Q)=R(2\pi Q)\operatorname{Re}(c_0e^{-3\pi i Q/2})
        +O(10^{-58}+C d/N),\qquad
 c_0=\frac{(i^\ell-i^{\ell'})e^{-i\alpha}}{100}
        \frac{e^{\pi i q/2}-e^{\pi i q'/2}}{q-q'} .                  \tag{D4}
\]
Here and below the explicit \(10^{-58}\) bounds the error with constant one, by taking a q derivative before the divided difference and using (D2). The offset in the second leading symbol contributes \(O(d/N)\) by its bounded derivatives. In particular \(.02\le|c_0|\le .032\) by \(|\Delta|\le1\) and concavity of sine on \([0,\pi/4]\). All fourth derivatives of p are uniformly bounded, using one more Cauchy estimate.

Here are finite-type constants to avoid relying on a merely qualitative perturbation. In angle \(\theta\), put \(f=R(\theta)\cos(3\theta/4+b)\) with arbitrary b. Outside the \(10^{-6}\) neighborhoods of the zeros \(0,(2j+1)\pi/7\) modulo \(2\pi\), \(R>10^{-24}\) by \(1-\cos x\ge2x^2/\pi^2\) on \([-\pi,\pi]\) applied at the two zero sets. If the cosine has modulus below \(10^{-27}\), \(|f'|\ge 10^{-25}\) using \(|R'|\le16\). Otherwise \(|f|\ge10^{-51}\); the factorization \(R=4\cos^2(7\theta/2)\sin^2(\theta/2)\) gives \((\log|f|)''\le-25\), so at least one of \(|f'|,|f''|\) is \(\ge10^{-51}\). Near the zeros, \(R''\ge1,\ |R'|\le 2\cdot10^{-4},\ R\le10^{-10},\ |R'''|\le10^3\): indeed at each zero \(R''\ge2\) and globally \(|R''|\le114\). If the cosine has modulus at least .001, \(|f''|>.0006\); otherwise \(|f'''|>1\) by the \(3(3/4)R''\sin(3\theta/4+b)\) term. Since \(\theta=2\pi Q\), (D4) gives
\[
    \max_{1\le j\le3}|p^{(j)}(Q)|\ge10^{-54}
\]
for all sufficiently large N. This is valid also on the real half-grid endpoint extensions. It depends on the literal kick and does not apply at \(\tau=0\).

## D5. Discrete oscillation and proof of (D3)

For completeness take \(J=[-1/(2N),1-1/(2N)]\). For any f holomorphic near the closed rectangle over J up to fixed small heights \(\pm\delta\), one has
\[
  \frac1N\sum_{x=0}^{N-1} f(x/N)
   =\int_J f(x)\,dx
   +\sum_\pm\int_{\Gamma^\pm}
          \frac{f(z)}{\exp(\mp2\pi iNz)-1}\,dz .
\]
The three-edge paths run from the left to the right endpoint by first going vertically to height \(\pm\delta\). Indeed insert the Poisson comb regularized by \(v^{|n|}\), \(v\uparrow1\), on J, deform positive and negative harmonics separately, and sum their geometric series. The vertical edges have half-grid real parts, so the denominators are bounded away from zero even as \(v\uparrow1\); the horizontal edges enjoy exponential decay.

Apply this to a fixed distinct-image block \(T\) in \(T^*T\), taking the product amplitude times the oscillatory phase difference or its negative. On the common strip the Q derivative of the phase difference is below .6 in modulus, by the quadratic cancellation and the small G derivatives. Hence the two alias integrals are \(O(1/N)\) from the vertical edges and exponentially small horizontal edges. On J the phase is constant plus \(t_*\Delta p\). Its normalized integral is bounded by
\[
 C(1+N|t_*\Delta|)^{-1/3}.
\]
Indeed cover J by boundedly many subintervals, independent of all offsets and N, on each of which one of orders \(j=1,2,3\) has derivative bounded below for p, using (D4) and the bounded higher derivatives. For \(j=1\) integrate by parts directly, using bounded second derivative. For \(j=2,3\) and frequency \(b=2\pi N|t_*\Delta|>1\), discard \(|p'|\le b^{-(j-1)/j}\); its length is \(O(b^{-1/j})\) by the derivative lower bound (for \(j=3\) use the second difference on each component of the band of the strictly convex or concave \(p'\)). On the complement split into boundedly many monotonicity pieces of \(p'\) and integrate by parts, with uniformly bounded amplitude and first derivative. For \(\Delta=0\) the trivial bound suffices.

Restoring the \(1/(4N)\) factors in T yields
\[
 |(T^*T)_{yy'}|
  \le \frac{C_\tau}{N}(1+|y-y'|)^{-1/3},
 \qquad
 \|T\|\le C_\tau N^{-1/6}
\]
by Schur's test, with ordinary distances on the chosen nonwrapped input interval. Sum over the 12 distinct-image pairs, add D3's same-image estimate, and apply block Schur over at most \(2d+1\) input and output offsets. This proves (D3).

## D6. From a high-input loss to the conjugate gap

Use physical_native_raw_synchronized_weyl_escape.md (E2) only for the **unmasked** \(\mathcal V\) between identical fibres. Its Weyl multiplier G (unrelated to the generating-function correction) satisfies \(\|G\|\le 3\log N\), with
\[
 \langle\mathcal Vv,G\mathcal Vv\rangle-\langle v,Gv\rangle
 \ge .02\|(I-\Pi)v\|^2-10^{-68}\|v\|^2
      -10\log N\,\|P_hv\|^2 .
\]
In this fibre the low exceptional frequency is precisely zero. Start from any traceless unit HS vector and put \(v_j=E_j\mathcal Vv_{j-1}\), \(\ell_j=\|v_{j-1}\|^2-\|v_j\|^2\ge0\). All vectors remain traceless. For \(j\ge2\) one has \(v_{j-1}=P_dv_{j-1}\). Since \(E_j\le P_d\), (D3) gives
\[
 \|v_j\|\le
  \sqrt{\|v_{j-1}\|^2-\|P_hv_{j-1}\|^2}+O_\tau(N^{-\eta}),
 \quad
 \|P_hv_{j-1}\|^2\le\ell_j+O_\tau(N^{-\eta}).
\]
Replacing \(\mathcal Vv_{j-1}\) by \(v_j\) in its G energy costs at most \(6\log N\sqrt{\ell_j}\), by the orthogonal projection identity. Put \(R_0=\lceil10^4\log N\rceil\), \(\delta_0=10^{-4}/\log N\). If the total loss through \(R_0\) were at most \(\delta_0\), summing the energy increments from \(j=2\) through \(R_0\) and applying Cauchy would give
\[
 6\log N\ \ge\
 .019(R_0-1)-10\log N\bigl(\delta_0+O_\tau(R_0 N^{-\eta})\bigr)
             -6\log N\sqrt{R_0\delta_0},
\]
impossible for large N. Each such block contracts the squared traceless norm by a factor at most \(1-\delta_0\), uniformly with unrestricted bin choices. Iterating and retaining the exact scalar part proves (D1).

## D7. What the operator estimates

For a fixed bin alphabet common to both shores and
\(Y_w=Q_{w_r}U\cdots Q_{w_1}U\), the actual comparison
\[
  \sum_w Y_w\otimes\overline{Y_w}=(E\mathcal V)^r
\]
is an exact equality on the two copies. On the RHS, \(\Pi\) has matrix elements \(\delta_{ac}\delta_{bd}/N\) from \((b,d)\) to \((a,c)\). Thus one r-block comparison anywhere on each of two cyclic coordinate paths of equal length m contributes
\[
 N^{-2}\operatorname{Tr}\!\left[
 (U^{m-r}\otimes\overline U^{\,m-r})(E\mathcal V)^r\right]
       = N^{-2}+O(N^{-A})
\]
to \(|z_m|^2\), for the length stated in D1 and \(r\le m\). The powers may be aligned by rotating the two labeled cycles independently; the error uses dimension \(N^2\) before the trace normalization. This is a signed sum over all coordinates respecting that comparison. It is not a bound for unrestricted label pairs, an imprimitive subtraction, or a decomposition of a specified primitive-pair family.

## E1. Events and result

Use one common alphabet on both shores: partition the position sites into bins each contained in at most \(d\le N^{1/6-\eta}\) cyclic consecutive sites, fixed \(0<\eta<1/6\). The alphabet may depend on N; it can be the \(N\) singleton sites or refine the native seven slabs. For a history event \(\mathcal E\) let
\[
  \mathscr T_m(\mathcal E)=\frac{1}{N^2}
   \sum_{\substack{x,y\in(\mathbb Z/N)^m\\(x,y)\in\mathcal E}}
    \prod_{j\bmod m} U_{x_j,x_{j-1}}\overline{U_{y_j,y_{j-1}}}.
\]
Thus \(\mathscr T_m({\rm all})=|z_m|^2,\ z_m=N^{-1}\operatorname{Tr}U^m\). The measure is complex, and no subevent is being bounded by a signed superevent. A word means the chronological list of observed bin letters at consecutive dates, wrapping cyclically.

Let \(5N/4\le m\le7N/4\), \(b=\lceil10^6\log N\rceil,\ H=2b^3\). Take
\(r=\lceil C(\log N)^3\rceil\) with C a fixed constant large enough that \(r\ge H\) and D1's comparison error is at most \(N^{-30}\). Pick any three disjoint r-windows on the x circle with starts \(x^{(1)},x^{(2)},x^{(3)}\) in cyclic order \(1,2,3\); superscripts denote starts, not site coordinates. Define the following once-counted events:

* \(A\): the r-word at \(x^{(1)}\) occurs somewhere on y.
* \(G\): the entire length-m letter strings on x and y agree up to a cyclic shift.
* \(R\): each of the three x words has a matching r-window on y, at disjoint y windows in cyclic order \(1,3,2\). The letters **within** each matched window stay in forward order. No individual trajectory is time-reversed.
* \(B=A\setminus(G\cup R)\).

Both G and R imply A. Their possible intersection will be handled signed, not by set monotonicity. Uniformly in the prescribed anchors,
\[
 \begin{split}
 \mathscr T_m(A)&=m/N^2+O(N^{-10}),\\
 \mathscr T_m(G)&=m/N^2+O(N^{-10}),\\
 \mathscr T_m(R)&=N^{-4}m\binom{m-3r+2}{2}+O(N^{-10}),\\
 \mathscr T_m(B)&=-N^{-4}m\binom{m-3r+2}{2}+O(N^{-10}).              \tag{E1}
 \end{split}
\]
In particular B is a genuine negative signed contribution, despite being specified only by testing equality of chronological words. If a shore-symmetric definition is desired, the real part of each sum equals its half-sum with the swapped-shores event. The complex sums themselves have the displayed asymptotics.

## E2. A contraction for arbitrary prescribed triples inside larger equality diagrams

Fix any deterministic equivalence relation \(\pi\) on the dates on the two disjoint circles and require the bin letters to be equal inside every class, with **no** inequalities across classes. Assume the relation contains a family of triple comparisons, each demanding equality of the three letters at every corresponding offset in three length-r windows at distinct starts, allowing overlaps and arbitrary wraps. Let \(T_*\) be the number of dates covered by this family on the two circles. Then
\[
  |\mathscr T_m(\text{equalities of }\pi)|\le N^{-T_*/24}.           \tag{E2}
\]
No summation of the absolute values over individual microscopic histories is asserted. This is C4–C5's controlled-string argument with stronger fine-bin flatness; the proof follows.

Each covered component on either circle has length \(u\ge r\) and a subcover by at most \(4u/r\) of the r-intervals. On a proper component start with the leftmost interval and greedily take the furthest start leaving no hole. Each two advances gain at least r dates since otherwise the later start could have been taken at the earlier choice. On a full circle lift the periodic list and stop after covering the circle; this costs at most \(2u/r+2\) windows. Put \(h_0=\lfloor r/200\rfloor\). At least \(T_*-4h_0 T_*/r\) distinct dates start \(h_0\)-strings lying wholly inside one of the triple windows, so each such string has two other pointwise equivalent copies by the corresponding triple.

Classify all \(h_0\)-starts by pointwise \(\pi\)-equivalence, including any extra comparisons already in \(\pi\). Cut the two circles at their labeled zero dates and order the first shore then the second. Delete the at most \(2h_0\) starts whose strings now wrap. Any formerly size-at-least-three class dropping below three loses at most two other members per deleted start. Thus at least \(T_*-4h_0 T_*/r-6h_0\ge .95 T_*\) starts remain in classes of size at least three. In each such class take every start apart from the first and last, at least a third. Each of its dates is itself strictly middle in its own date class of \(\pi\), with earlier and later occurrences from those other strings since none wraps. Select disjoint such strings greedily in chronological order on each shore, obtaining at least \(T_*/(4h_0)\) disjoint fully middle strings.

At the first date of any nonsingleton class append a register by the isometry \(\sum_a |a\rangle\otimes Y_a\), where \(Y_a=Q_aU\) on the first shore or its conjugate on the second, extended by identities. At each middle date apply \(\sum_a |a\rangle\langle a|\otimes Y_a\), and at the last date erase the register by the coisometry \(\sum_a\langle a|\otimes Y_a\). The isometry and coisometry use \(\sum_a Y_a^*Y_a=\sum_aY_aY_a^*=I\); free singletons sum to unitaries. These operations produce exactly the desired signed equality diagram under normalized trace, regardless of crossings of the classes. During each fully middle string, no register is appended or erased, so the operator is block diagonal over all current register assignments. By D2's entry estimate every block satisfies
\[
  \|Q_{a_{h_0}}U\cdots Q_{a_1}U\|
       \le(3d/\sqrt N)^{h_0-1}\le N^{-h_0/6}
\]
for large N by the HS bound on \(Q_a U Q_{a'}\). This estimate applies to the direct sum, with no alphabet loss. Multiplying and taking the normalized trace proves (E2).

## E3. Once-counting the anchor and reverse-order events

Use Boolean atoms \((i,s)\) requiring that the r-word with x anchor i matches the r-word on y starting at s. For A use only \(i=1\); for R use all three anchors. For each of these events let \(f(S)\) be the indicator that the subset S of atoms contains a witness: for A one atom; for R a triple of disjoint windows at the required starts and in the required order. For the actual set Y of true atoms use the identity
\[
 f(Y)=\sum_{S\subset Y} c(S),\qquad
 c(S)=\sum_{T'\subset S}(-1)^{|S|-|T'|} f(T').
\]
Here \(|c(S)|\le2^{|S|}\), \(c(S)=0\) unless S contains a witness, and \(c(S)=1\) for each minimal witness. Terms with \(S\subset Y\) require only equalities of letters; there are no distinctness conditions on free values.

For any S with a witness but not minimal, some anchor i has at least two distinct y starts in S. For every such repeated anchor, all its windows on x and y belong to triples within the equality diagram. Let \(T_*\) denote the union of those covered dates, and write T for the number of covered y dates for **all** atoms of S. Then \(T_*\ge 2r\) from at least one x and one y window, and \(T\le T_*+2r\le2T_*\) since at most two anchors are unrepeated. By (E2) the signed contribution of the full diagram is bounded by \(N^{-T/48}\).

Each covered y component has at least r dates, so at most \(T/r\) components are needed. The number of possible coverage sets of size T is \(\le m^{O(T/r)}\) by their endpoints, including the full circle. Each atom starts at one of the T covered dates, with at most three anchors to choose; hence there are at most \(2^{3T}\) possibilities and each coefficient costs at most \(2^{3T}\). Therefore the total signed correction to the minimal witnesses is bounded by
\[
 \sum_{r\le T\le m}m^{O(T/r)}\,2^{6T}N^{-T/48}
     =O_D(N^{-D}) \quad\text{for every fixed }D.                   \tag{E3}
\]
This handles overlaps and unions exactly. In particular it does not infer a small signed union from small signed individual intersections.

## E4. Global alignments and their intersection with R

For a fixed relative shift, full matching around the circle gives \(N^{-2}\operatorname{Tr}[(E\mathcal V)^m]=N^{-2}+O_D(N^{-D})\) by D1. Either alone or after intersecting with any bin event, summing over shifts has superpolynomially small overcount. Indeed two distinct matching shifts force x to have a period dividing m of size at most \(m/2\), and y is a rotation of x. There are at most \(m^2 N^{m/2}\) such pairs of label strings, each counted at most m times. For any one label string \(w\), its single normalized trace contribution \(N^{-1}\operatorname{Tr}Y_w\) has modulus at most \((3d/\sqrt N)^{m-1}\) by E2's elementary product bound. At the label level the resulting overcount is at most \(m^3N^{m/2}(3d/\sqrt N)^{2m-2}\), superpolynomially small for \(d\le N^{1/6-\eta}\).

Intersect R with one full matching shift and use E3's same expansion. For a minimal reverse witness, that global shift supplies y copies of all three anchors in the **forward** order. At least one y start must differ from its corresponding reverse-order start; together with the anchor this gives a genuine triple, even if the two y windows overlap. Thus (E2) applies with \(T_*\ge2r\), paying for all \(O(m^3)\) witnesses. For nonminimal witnesses the earlier E3 bound is unchanged: the additional global relation cannot remove any triple. Summing over shifts with the preceding overcount proves
\[
     \mathscr T_m(G\cap R)=O_D(N^{-D}).                              \tag{E4}
\]

## E5. Contraction of one and three minimal witnesses

For one matching atom the answer is \(N^{-2}+O(N^{-30})\) by D7. There are exactly m starts on the y circle. With (E3) this gives the A formula, and E4 already gives the G formula.

For a reverse witness write \(a_i\) for the x gap after block i up to block \(i+1\), and \(b_i'\) for the y gap after its copy up to block \(i-1\), indices cyclic modulo 3. Both gap sums equal \(m-3r\); a gap may be zero. Cut at the three block inputs on each shore. Each pair of corresponding blocks carries the matrix \(K_r=\sum_w Y_w\otimes\bar Y_w=(E\mathcal V)^r\). The complete matrix contraction is the normalized-by-\(N^2\) ordinary trace on the space of six wires of \((K_r)^{\otimes3}\) times a unitary: output wires are propagated by \(U^{a_i},\overline U^{\,b_i'}\), then permuted to the next input on each shore. This assertion follows also by expanding the six input and output indices. Thus replacing all three transfers by \(\Pi\) costs at most \(3 N^4 N^{-30}\), by the dimension \(N^6\), the trace normalization and telescoping contractions.

A \(\Pi\) identifies the input indices of the two copies and their output indices separately, at cost \(1/N\). Call the common input \(u_i\) and output \(o_i\). The remaining trace is exactly
\[
 N^{-5}\sum_{u_1,u_2,u_3;\ o_1,o_2,o_3}
      \prod_{i=1}^3
       (U^{a_i})_{u_{i+1},o_i}
       \overline{(U^{b_i'})_{u_{i-1},o_i}}
 =N^{-5}\sum_{u_1,u_2,u_3}\prod_{i=1}^3
       (U^{a_i-b_i'})_{u_{i+1},u_{i-1}} .
\]
This is one closed wire, hence \(N^{-5}\operatorname{Tr}U^{\sum_i(a_i-b_i')}=N^{-4}\), **without** an estimate of any nonzero physical trace. It is the reverse cyclic order of the three named blocks, not reversal of the chronological letters, that creates this single wire. Starting at the y copy of block 1, there are m choices for that start, then exactly \(\binom{m-3r+2}{2}\) nonnegative gap triples of sum \(m-3r\). There is no cyclic symmetry factor because the anchors are named.

This proves R's formula by E3. Finally the exact Boolean identity
\({\bf1}_B={\bf1}_A-{\bf1}_G-{\bf1}_R+{\bf1}_{G\cap R}\)
and (E4) give (E1).

## E6. Canonical energy and scope

With \(w(t)=16(1-4|t-3/2|)_+^2\), sum (E1) against \(w(m/N)\). The A and G energies are \(4+o(1)\). R contributes
\[
 \tfrac12\int_{5/4}^{7/4} t^3 w(t)\,dt+O(r/N)=\frac{363}{80}+O(r/N),
\]
and B contributes exactly the negative of that limit. For example \(\int w=8/3\), \(\int(t-3/2)^2w=1/60\), with odd centered moments zero. For any predetermined set of accepted reverse placements one can use only those witnesses in E3 and E4; the leading term of R is their number divided by \(N^4\), and B has the opposite term. This is not a reason to identify an arbitrarily tuned subtotal with the whole negative remainder.

The still uncontrolled event is \(A^c\): the designated anchored x word has **no** match on y. In particular
\[
 \sum_m w(m/N)\mathscr T_m(A^c)=V_N-4+o(1).
\]
The two additional constants \(+363/80\) and \(-363/80\) are real coherent sectors inside A and cancel there at leading order. They do not determine \(\mathscr T_m(A^c)\), the full TRACE-696 primitive complement, or the pinned CUE limit.

## F1. Statement

Use the same fine alphabet, \(1\le d\le N^{1/6-\eta}\), common to both shores. Increase the fixed constant in \(r=\lceil C(\log N)^3\rceil\) so D1 gives error at most \(N^{-30}\) for all comparisons of length \(\ge r/2\). As before \(\mathscr T_m(\cdot)\) is the normalized signed coordinate-history sum of E1 for \(5N/4\le m\le7N/4\). Let \(z_n=N^{-1}\operatorname{Tr}U^n\) for every integer n; \(z_0=1,\ z_{-n}=\overline{z_n}\).

On x choose any two disjoint r-windows, at starts 0 and \(\Delta\), \(r\le\Delta\le m-r\). Let \(A_1,A_2\) mean, respectively, that the first or second named x word occurs anywhere on y. The y occurrences need not be disjoint, distinct, or unique. Then
\[
  \mathscr T_m(A_1\cap A_2)
     =\frac{m}{N^2}\sum_{g=r-1}^{m-r+1}|z_{\Delta-g}|^2
       +O\!\left(\frac{m}{N^2}\frac d{\sqrt N}\right).               \tag{F1}
\]
For \(S(L)=\sum_{n=1}^L |z_n|^2\), the sum on the RHS is
\(1+S(\Delta-r+1)+S(m-r+1-\Delta)\).
The off-by-one endpoints here are essential: a one-letter overlap carries the exact **same** leading size as a disjoint witness.

## F2. Counting by witnesses

Use the Boolean expansion of E3 with two types of atoms \((i,s)\) requiring that the named x word i match the r-word at s on y. The Boolean test requires one atom of each type, without disjointness. A minimal witness is exactly a pair of y starts \(s_1,s_2\); there are m choices for \(s_1\) for each \(g=s_2-s_1\bmod m\). Nonminimal terms containing a witness have an anchor matched twice. Every repeated anchor and all its copies belong to genuine triples. Their covered length \(T_*\) on the two shores is at least \(2r\); the whole covered y length T is at most \(T_*+r\). Thus (E2) and the component count of (E3) bound the entire nonminimal correction by \(O_D(N^{-D})\) for every fixed D. This is a signed inclusion-exclusion estimate, not a union bound from a signed measure.

## F3. Disjoint and overlapping windows

If \(r\le g\le m-r\), each match gives one transfer \(K_r\) of D7. Their tensor contraction on four wires with the two pairs of gap powers and a permutation, normalized by \(N^2\), permits replacement by \(\Pi\otimes\Pi\) at cost at most \(2N^2 N^{-30}\). The two output identifications give
\[
  N^{-4}\operatorname{Tr}U^{(\Delta-r)-(g-r)}
           \operatorname{Tr}U^{(m-\Delta-r)-(m-g-r)}
   =N^{-2}|z_{\Delta-g}|^2 .
\]
This differs from E5's three-block reversal because the resulting circuit now has two loops.

Suppose \(0\le g<r\) and write \(\ell=r-g\), the length of overlap. If \(\ell>r/2\), the overlapping segment and its two x copies form a triple. Apply E2 with window length \(\ell\) (its proof applies to any length at least \(r/2\)); the resulting per-witness bound is superpolynomially small. In particular this covers coincident starts and identical x words.

For \(1\le\ell\le r/2\) the matching words must have the form \(PT\) and \(TS\), where \(|P|=|S|=r-\ell\), \(|T|=\ell\). On x the consecutive segments are
\[
 P,\ T,\ U^a,\ T,\ S,\ U^b,\quad a=\Delta-r,\quad b=m-\Delta-r,
\]
where bare powers mean free labels. On y the segments are \(P,T,S,U^c,\ c=m-2r+\ell\). For a label word T use \(Y_T=Q_{T_\ell}U\cdots Q_{T_1}U\). Sum over the common labels P and S to obtain their conjugate transfers of length \(r-\ell\). Their replacement with \(\Pi\) costs at most \(2N^2 N^{-30}\) even though T is common three times. Indeed, between the P and S wires the operator is
\[
 C=\sum_{T} (Y_T U^aY_T)\otimes\overline{Y_T},
\]
of norm at most one by the register construction of E2: a register for the T word is appended at the first x use, controls the second, and is erased at the y use. Equivalently \(\sum Y_T^*Y_T=\sum Y_TY_T^*=I\), by iteration, and each controlled map contracts. The remaining connection is \(U^b\otimes\overline U^{\,c}\), also a contraction. The ordinary trace dimension is actually \(N^2\) in this sequential formulation; the cruder four-wire error suffices.

The replacement value is
\[
 \begin{split}
 N^{-2}\operatorname{Tr}\big[(U^b\otimes\overline U^{\,c})
                    \,\Pi C\Pi\big]
  &=N^{-4}\operatorname{Tr}U^{b-c}
        \sum_{T}\operatorname{Tr}(Y_TU^aY_TY_T^*)\\
  &=N^{-4}\overline{\operatorname{Tr}U^{a+\ell}}\,
           \operatorname{Tr}(U^a W_\ell),\qquad
       W_\ell=\sum_T Y_TY_T^*Y_T.                                  \tag{F2}
 \end{split}
\]
Here \(b-c=-a-\ell\), and \(\Pi\) is projection onto \(I/\sqrt N\) in ordinary HS. For \(\ell=1\), \(Y_T=Q_TU\) is a partial isometry and \(W_1=\sum_T Y_T=U\). Thus (F2) gives exactly \(N^{-2}|z_{\Delta-g}|^2\). For \(\ell\ge2\),
\[
 \|W_\ell\|
   \le \max_T \|Y_T\|\le (3d/\sqrt N)^{\ell-1}.
\]
The first inequality factors \(W_\ell\) as the row \([Y_T]\), the diagonal of \(Y_T^*\), and the column \([Y_T]\), using both completeness identities. Consequently (F2) has absolute value at most \(N^{-2}(3d/\sqrt N)^{\ell-1}\), summable from \(\ell=2\) at cost \(O(N^{-2}d/\sqrt N)\). For \(m-r<g<m\), exchange the anchor names and rotate both circles, replacing \((g,\Delta)\) by \((m-g,m-\Delta)\); the squared modulus is unchanged. Multiplying by m initial y starts and adding F2's nonminimal correction proves (F1).

## F4. A negative sector outside all global alignments

Put \(X=A_1\mathbin{\triangle} A_2\), the event that **exactly one** of the two x words occurs anywhere on y. The individual events satisfy E1. By (F1),
\[
 \mathscr T_m(X)=-\frac{2m}{N^2}
    [S(\Delta-r+1)+S(m-r+1-\Delta)]
       +O\!\left(\frac{m}{N^2}\frac d{\sqrt N}\right).
\]
In particular take adjacent, nonoverlapping x windows (\(\Delta=r\)); then the bracket is \(S(1)+S(m-2r+1)\). For arbitrary unitary eigenangles \(\theta_j\), including multiplicities, Fejér gives
\[
 1+2\sum_{n=1}^{L}\left(1-\frac{n}{L+1}\right)|z_n|^2
  =\frac{1}{N^2}\sum_{j,k}
      \frac{|\sum_{a=0}^L e^{ia(\theta_j-\theta_k)}|^2}{L+1}
  \ge \frac{L+1}N .
\]
Thus \(2S(L)\ge(L+1)/N-1\). With \(L=m-2r+1\) this gives the true fixed-map upper bound
\[
 \operatorname{Re}\mathscr T_m(X)\le
   -\frac{m}{N^2}\left(\frac mN-1\right)
   +O\left(\frac m{N^2}\Big[\frac rN+\frac d{\sqrt N}\Big]\right).    \tag{F3}
\]
The imaginary part is \(O(md/N^{5/2})\). With \(w(t)=16(1-4|t-3/2|)_+^2\),
\[
 \sum_m w(m/N)\operatorname{Re}\mathscr T_m(X)
       \le -\int_{5/4}^{7/4} t(t-1)w(t)\,dt+o(1)
       =-\frac{121}{60}+o(1).                                      \tag{F4}
\]
Indeed \(\int tw=4,\ \int t^2w=6+1/60\). This is an upper bound, **not** an asymptotic equality, and does not exclude larger negative magnitudes. No global aligned match can lie in X, since a global shift supplies both copies. Swapping the two shores conjugates the signed result.

## F5. What fraction of the full residual is constrained

Write G for global shifted bin alignment, C for \((A_1\cap A_2)\setminus G\) and Z for neither word appearing. These are disjoint from one another and from X and partition all histories together with X. With \(H_m=(m/N^2)[S(1)+S(m-2r+1)]\) for adjacent anchors,
\[
 \begin{array}{ll}
 \mathscr T_m(G)=m/N^2+O(N^{-10}),&
 \mathscr T_m(C)=H_m+O(md/N^{5/2}),\\
 \mathscr T_m(X)=-2H_m+O(md/N^{5/2}),&
 \mathscr T_m(Z)=|z_m|^2-m/N^2+H_m+O(md/N^{5/2}).
 \end{array}
\]
In particular the remaining sector after removing both G and X has weighted real part at least \(41/60+o(1)\) **if** \(V_N\to8/3\), since \(8/3-4+121/60=41/60\). The unconditional result is (F4), not a sign assertion for Z. The universal Fejér step alone does not relate any of these sectors to the physical dynamics; the dephasing and overlap estimates are what identify its actual signed contribution. Neither the unmarked value nor a primitive decomposition is asserted.

## F6. One Fejér kernel for the full adjacent-anchor sector

**Scope.** This strengthens (F4) for the same adjacent, disjoint x windows of length \(r=\lceil C(\log N)^3\rceil\). Use F1–F3 without changing their hypotheses, normalizations or treatment of y overlaps. The new statement concerns the weighted real part of a signed coordinate-history sum, not its absolute mass or the entire physical form factor.

**Claim.** With \(w(t)=16(1-4|t-3/2|)_+^2\), \(a_m=(m/N^2)w(m/N)\), \(S(L)=\sum_{1\le n\le L}|z_n|^2\), \(K=\lfloor17N/10\rfloor\), and \(b_N=\min(4,\sum_m a_m)\), one has for every sufficiently large odd N
\[
 \sum_m w(m/N)\Re\mathscr T_m(X)
 \le -b_N(K/N-1)-2S(1)\sum_m a_m+O(d/\sqrt N)
 \le -14/5+O(d/\sqrt N).
\]
Here \(X=A_1\triangle A_2\) and \(\mathscr T_m\) denotes the normalized signed sum of E1. Constants may depend on the fixed physical kick, the alphabet exponent and the fixed comparison-length constant. This is a one-sided upper bound, not a limit or a claim that \(14/5\) is optimal.

**Proof.** The exact discrete majorization needed after summation in m is
\[
 A_N(n):=\sum_{m\ge n+2r-1}a_m\ \ge\ b_N(1-n/K)_+
 \qquad(n=1,2,\ldots).                                      \tag{F6}
\]
For \(n\le N\) the tail is the entire sum once \(2r\le N/4\). For \(n\ge K\) the right side is zero. In between, bounded variation of \(xw(x)\) gives \(A_N(n)=F(n/N)+O(r/N)\) uniformly, with \(F(t)=\int_t^\infty xw(x)\,dx\), by a Riemann sum and deletion of at most \(2r\) terms. The same calculation gives \(b_N=4+O(1/N)\) since \(\int xw(x)\,dx=4\).

For \(1\le t\le3/2\) we have \(F(t)\ge F(3/2)=25/12>2\), whereas \(4(1-10t/17)\le28/17\). For \(3/2\le t\le17/10\) put \(u=7/4-t\in[1/20,1/4]\). Then
\[
 F(t)=256(7/12-u/4)u^3,\qquad
 4(1-10t/17)=(40/17)(u-1/20).
\]
On \(1/20\le u\le1/10\) the cubic coefficient exceeds \(142\), and the ratio \((40/17)(u-1/20)/u^3\) is below \(140\) since it is maximized at \(3/40\). On \(1/10\le u\le1/4\) the coefficient exceeds \(133\), whereas the ratio decreases and is below \(118\). Consequently \(F(t)-4(1-10t/17)\ge1/4000\) on the full compact interval \([1,17/10]\). The error \(O(r/N)\) is eventually smaller than this slack. Since \(K\le17N/10\) and \(b_N\le4\), (F6) follows for all n at once. In particular no per-mode additive error must be summed against an unknown total trace energy.

By interchanging finite sums, (F6) and the nonnegative Fejér kernel give
\[
 2\sum_m a_m S(m-2r+1)
 =2\sum_{n\ge1}|z_n|^2 A_N(n)
 \ge 2b_N\sum_{1\le n<K}(1-n/K)|z_n|^2
 \ge b_N(K/N-1).
\]
Indeed adding 1 inside the final Fejér comparison gives the sum of the kernel over all ordered eigenangle pairs, divided by \(N^2\); the diagonal contributes \(K/N\). F4's adjacent-anchor identity now proves the claim, since \(b_N(K/N-1)=14/5+O(1/N)\) and \(d\ge1\). No independence, simplicity or trace-energy bound enters.

**Consistency with F5.** Under the additional hypothesis \(V_N\to8/3\), the remaining event after deleting G and X has weighted real part at least \(22/15+o(1)\), and the neither-word event Z alone at least \(1/15+o(1)\). These are conditional arithmetic consequences only; omit them if the manuscript is to focus solely on unconditional results. In every case \(A_1^c\) and \(G^c\) each carry \(V_N-4+o(1)\); the signed values of the full residual and of the distinct-primitive geometric complement are not determined.
