# Exact pressure exponent for the optimal injective deficit at the quantum radius

12 December 2026. **BGS-TRACE-616.** Companion to the [pressure-deficit theorem](physical_native_quantum_radius_pressure_deficit.md) (PD), the [fixed-radius assignment result](physical_native_orbit_assignment_entropy.md) (I), and the [polynomial-radius result](physical_native_orbit_assignment_polynomial.md) (III). This sharpens the upper bound in PD (2), not the status of the signed BGS problem.

In the notation of PD, \(\delta=m^{-1/2+o(1)}\), let \(t_*\) solve \(-p'(t_*)=2P\), write \(q=p(t_*)/P\), \(b=2t_*-q\), and \(d_L=1-t_*-q/2\). The actual rooted positive-law optimal injection deficit satisfies for each fixed \(\epsilon>0\)
\[
 \Pr\bigl\{m^{1-d_L-\epsilon}\le J_\delta\le m^{1-d_L+\epsilon}\bigr\}
      \ge1-O_\epsilon(m^{-c_\epsilon}).
 \tag{1}
\]
Thus the logarithms divided by \(\log m\) of the optimal deficit and either unsupported-date count have the **same limit in probability**. No assertion about their ratio or leading constants is made. The lower is already PD. For the upper we adapt the dyadic flow of III to charge the imbalance, **not all the mass**, of parents whose descendants have insufficient guaranteed capacity. All probabilities use only \(w\otimes w\); afterwards one may restrict to distinct primitive orbits.

## 1. Two uniform metric bounds

Let \(\mu=\mu_{1/2}\). For every center \(z\) and \(0<s\le v\) bounded above by a fixed positive constant, one has
\[
  \mu(B_s(z))\ \ge\ c(s/v)^3\,\mu(B_v(z)).
 \tag{2}
\]
Closed and open balls can be interchanged by changing constants. Here is a direct proof. At sufficiently small \(v\), put \(n_\pm(v)\) equal to the first nonnegative length with \(S_{n_\pm}^\pm\phi(z)\ge\log(c_0/v)\), \(c_0>0\) a fixed small constant. Any point at distance at most \(v\) shadows this center at a fixed coarse tolerance through the two stopping lengths. Indeed at a first exit the image length of the initial joining segment is at most \(C v\exp(\log(c_0/v)+\sup\phi)\) by the same derivative product and endpoint distortion argument as the rare-center proof, and one chooses \(c_0\) small. Thus the stationary version of I (4) gives
\[
  \mu(B_v(z))\le C v\exp[-P(n_+(v)+n_-(v))].
\]
For the lower choose one coding of \(z\) and use first lengths \(n'_\pm(s)\) with threshold \(\log(C_0/s)\), for a sufficiently large fixed \(C_0\). The word from \(-n'_-(s)\) through \(n'_+(s)-1\) projects wholly inside \(B_s(z)\) by the projective cone argument PD §4 applied with \(z\) as representative (allow the missing final term). Its Gibbs mass is at least \(c s\exp[-P(n'_+(s)+n'_-(s))]\) by bounded overshoots. As
\[
  n'_\pm(s)-n_\pm(v)\le (\log(v/s)+\log(C_0/c_0))/\inf\phi+1,
\]
this proves (2) with the stronger exponent \(1+2P/\inf\phi<3\). For larger \(v\) use the same lower at small \(s\) and the trivial upper 1, and for \(s\) bounded away from zero use full support and compactness. By fixed norm equivalence, if \(Q\) is a square of side \(v\) and \(D\) a descendant of side \(s\),
\[
 \mu(D)\ge c(s/v)^3\mu(Q).
 \tag{3}
\]
Use an inscribed small ball of \(D\) and a containing ball about its center for \(Q\). No smooth density is assumed.

For any translated square grid of side \(v\le1\) with reciprocal integer, we also have
\[
 \sum_{Q:\,\text{side }v}\mu(Q)^q\le C v^{-b}.
 \tag{4}
\]
Indeed use the balanced stopping partition of PD §4 at \(R=\log(C_1/v)\), so each symbolic atom projects to diameter at most \(v\). Every such projection intersects at most a fixed number of squares, by norm equivalence, including wrapped projections. By \(0<q<1\), subadditivity of the \(q\)-th power and the full partition (not an assumption about Markov multiplicities),
\[
 \sum_Q\mu(Q)^q\le C\sum_A\nu_{1/2}[A]^q
             \le C e^{(2t_*-q)R}\sum_A\nu_{t_*}[A]
             \le C' v^{-b}.
\]
The exact cancellation of the variable word lengths is \(qP=p(t_*)\).

## 2. Simultaneous count bounds and small-count moments

Fix \(L=\log m\). Take a translated dyadic grid with finest side \(s\asymp\delta\), small enough that two points in one or two side-adjacent finest squares are within \(\delta\). Ancestors use the same origin. For a square \(Q\) at any level let \(A_Q=m\mu(Q)\), and let \(X(Q),Y(Q)\) be the actual two lists' full date counts in it. Choose the grid translation **before** drawing the roots so that \(\mu\) within a distance \(m^{-20}\) of the union of finest seams is at most \(m^{-15}\). This follows by averaging over a finest square as \(s=m^{-1/2+o(1)}\); all ancestor seams are a subset. Take a centered code length \(C_2 L\) sufficiently large that its projection has standard-coordinate diameter less than \(m^{-20}/4\). For each \(Q\) the inner and outer cylinder unions enclose it with stationary error at most \(m^{-15}\), including arbitrary boundary coincidences.

For both roots simultaneously, outside an event of probability \(O_B(m^{-B})\) for every fixed \(B\), one has on all squares
\[
  |X(Q)-A_Q|,\ |Y(Q)-A_Q|\le C L^4(\sqrt{A_Q}+1).
 \tag{5}
\]
Indeed for either approximation apply I (7) with threshold a constant times \(L^4(\sqrt{A_Q}+1)\). The mean error is \(\le m^{-14}\), and the smaller Bernstein exponent before the logarithmic denominator is at least \(cL^4\). The grid has \(m^{1+o(1)}\) cells over all levels, so the union bound still costs \(O_B(m^{-B})\). Also
\[
 \mathbb E |X(Q)-Y(Q)|\le C L^4\min(A_Q,\sqrt{A_Q})+O(m^{-10})
 \tag{6}
\]
uniformly. For \(A_Q\ge1\) use (5) with the trivial \(m\) bound on its exception. For \(A_Q<1\) use \(|X-Y|\le X+Y\) and the one-observation relative comparison for the outer approximation at each date, plus the single exponentially small boundary error. Thus no additive constant per low-count cell is paid.

## 3. Selective dyadic transport

Let \(d(Q)=X(Q)-Y(Q)\). Its sum is zero at the root square. As in III §5, telescope the finest discrepancies by taking, at each parent \(Q\) of side \(v\ge2s\), the field equal to
\[
 f_Q(D)=\frac{d(Q')}{(v/(2s))^2}-\frac{d(Q)}{(v/s)^2}
\]
at a finest descendant \(D\) in the child \(Q'\), and zero outside \(Q\). Thus \(\sum_Q f_Q(D)=d(D)\). Each parent field has zero sum and
\[
 \sum_D |f_Q(D)|\le |d(Q)|+\sum_{Q'\text{ child}}|d(Q')|.
 \tag{7}
\]

Call a parent **good** when \(A_Q\ge L^{16}(v/s)^4\). For such a parent (5) bounds every child discrepancy and its own by \(C L^4\sqrt{A_Q}\); thus \(\|f_Q\|_\infty\le C L^4\sqrt{A_Q}(s/v)^2\). Route this zero-sum field by the row-then-column cumulative construction of III: center each row and route the centered values horizontally, then route the row means vertically, with zero flux across the parent boundary. This realizes its exact divergence with per-edge load at most \(C L^4\sqrt{A_Q}\,s/v\). Conversely, by (3), every finest descendant \(D\subset Q\) satisfies \(A_D\ge cA_Q(s/v)^3\ge c L^{16}(v/s)\), so \(X(D),Y(D)\ge A_D/2\) by (5) for sufficiently large \(m\). The ratio of any edge demand from this parent at \(D\) to its available minimum count is at most
\[
 C L^4\,(v/s)^2/\sqrt{A_Q}\le C L^{-4}.
 \tag{8}
\]
At a given finest cell there is at most one such parent per level and \(O(L)\) levels. There are four incident edges. Summing **only good** fields thus uses at most a vanishing fraction of both available counts in every affected cell.

Orient the net edge flows positively; their total outgoing and incoming counts in a cell are each at most its source and target capacities. Match these fractions across neighboring cells, and within each cell match the smaller remaining count. The total fractional deficit on either side is
\[
 \frac12\sum_D\left|d(D)-\sum_{Q\ {\rm good}}f_Q(D)\right|
 \le\frac12\sum_{Q\ {\rm bad}}\sum_D|f_Q(D)|.
 \tag{9}
\]
To round, distribute the cell-pair flow uniformly among the corresponding individual date pairs. The nonnegative matrix has row and column sums at most one and total mass \(m-D_0\), where \(D_0\) is its fractional deficit. Every subset of rows has at least its cardinality minus \(D_0\) neighboring columns, hence at least its cardinality minus \(\lfloor D_0\rfloor\) by integrality. Adding \(\lfloor D_0\rfloor\) universal dummy columns and applying Hall yields an actual partial matching of deficit at most \(D_0\). All allowed edges have length \(\le\delta\). No hierarchy of new assignment constraints is imposed.

## 4. Paying for bad parents

Class membership is deterministic, depending on \(m,\mu\) and the preselected translation, not on the roots. Equations (6)–(9), the monotonicity of \(\min(z,\sqrt z)\) and the trivial bound for the exception to (5) give
\[
 \mathbb E J_\delta\le C L^4\sum_{Q\ {\rm bad}}\min(A_Q,\sqrt{A_Q})+o(1).
\]
Put \(e=(1/2-q)_+\). For \(0\le A\le T,\ T\ge1\), \(\min(A,\sqrt A)\le A^q T^e\). At each level \(v\), using (4) and the definition of a bad parent,
\[
 \sum_{Q\ {\rm bad,\ side}\ v}\min(A_Q,\sqrt{A_Q})
 \le C L^{16e}(v/s)^{4e}m^q v^{-b}
 = C L^{16e}m^q s^{-b}(v/s)^{4e-b}.
\]
Crucially \(b>4e\): the quantitative disk in PD §2 implies \(0.74<t_*<0.76\) and \(0.47<q<0.53\), so \(b>0.95\) and \(4e<0.12\). The dyadic level sum converges uniformly. Since \(s=m^{-1/2+o(1)}\), we have
\[
 \mathbb E J_\delta\le C L^{4+16e} m^q s^{-b}+o(1)
                  \le m^{q+b/2+o(1)}=m^{1-d_L+o(1)} .
\]
This proves (1) by Markov's inequality and PD's simultaneous lower bound. Unlike the same-label construction, this argument obtains the exact pressure exponent for **injective** matching without assuming \(q\ge1/2\). It does not evaluate the signed contribution of the covered or uncovered configurations.

### 5.5. Stretched-exponential tail sharpening

12 December 2026. Use the pressure-deficit note (PD) and the notation of this theorem (EI). The multiplicity truncation in §1 was suggested by the independent global-assignment reviewer. Keep the hypotheses, support and names of PD and EI. All conclusions refer to the **normalized absolute product law**; no signed estimate.

For \(\delta=m^{-1/2+o(1)}\), every fixed \(\epsilon>0\), some \(c,\zeta>0\), one has
\[
 \Pr\bigl\{m^{1-d_L-\epsilon}\le\min(U_\delta(x;y),U_\delta(y;x))
      \le\max(U_\delta(x;y),U_\delta(y;x))\le J_\delta\le m^{1-d_L+\epsilon}\bigr\}
 \ge 1-C\exp(-c m^\zeta).
\]
Here \(d_L=1-t_*-p(t_*)/(2P)\) precisely as in PD. Constants may depend on \(\epsilon\). Decrease \(\epsilon\) first if needed.

### 5.1. Simultaneous lower with multiplicities

Use PD §3 with the fixed \(t>t_*\) and losses selected as there, so \(B_+<d_L+\epsilon/3<1\), \(B_->1\). There are at least \(T=\lceil m^{1-d_L-\epsilon/2}\rceil\) good source dates off a stretched-exponentially small event by cyclic decimation. For **every** fixed \(C_0>0\) the stationary \(\mu\)-mass of \(B(z,C_0\delta)\) about a good point is \(O_{C_0}(m^{-B_-})\), by the same strict first-exit computation as for the periodic mass and the stationary version of I (4).

Take \(0<\xi<\min(B_--1,1-d_L-\epsilon/2)\). With stretched-exponentially high probability every good source center has at most \(m^\xi\) source dates inside \(B(z,2\delta)\). Indeed use a fixed grid of \(m^{1+o(1)}\) squares of side comparable to \(\delta\). Consider only deterministic squares containing at least one such possible center, fixing a representative of that type in each square. Enclose the \(2\delta\)-neighborhood of the square by one outer centered \(O(\log m)\)-word event with diameter \(<\delta\) per atom. It lies over \(B(z',C_0\delta)\) for its fixed representative \(z'\) and a fixed \(C_0\). Its stationary mass is \(O(m^{-B_-})\). Apply I (7) to the source with threshold \(m^\xi/2\) and take a polynomial union bound. This is a deterministic collection of tests and covers all random good source centers.

Given a source meeting these conditions, fix its first \(T\) selected good dates. The union of the outer word events for their \(\delta\)-balls has stationary probability \(O(Tm^{-B_-})\). This is one test once the source is fixed. Conditional on it, the independent target visits this event at most \(T/(2m^\xi)\) times except with stretched-exponentially small probability, by I (7) with threshold \(T/(4m^\xi)\) since \(Tm^{1-B_-}=o(Tm^{-\xi})\). Each such target date can touch at most \(m^\xi\) selected source dates by the preceding multiplicity bound and the triangle inequality. Hence \(T/2\) dates are unsupported. Swap the two lists and use the union bound. Counting target dates alone without controlling the source multiplicity would prove only a deficit lower bound, not an unsupported-date lower bound.

### 5.2. Simultaneous upper by selective relay

Use the deterministic grid and notation of EI. Take \(\xi>0\) small so \(\xi+4\xi e<\epsilon/3\), where \(e=(1/2-q)_+\) as there. In EI (5) replace \(L^4\) by \(m^\xi\); then the same proof with I (7) gives failure \(O(e^{-c m^\xi/\log^2m})\) at all squares simultaneously. In EI §3 use as good-parent criterion \(A_Q\ge m^{4\xi}(v/s)^4\). The per-parent ratio in EI (8) becomes \(O(m^{-\xi})\), so all flows remain within capacity. The bound EI (9) holds unchanged.

For bad parents with \(A_Q\ge1\), the displayed concentration bound controls the total per-parent charge in EI (7) by \(C m^\xi\sqrt{A_Q}\), including the four children, whether or not each has \(A_{Q'}\ge1\). EI §4 and \(b>4e\) give
\[
 \sum_{\substack{\mathrm{bad}\ Q\\A_Q\ge1}}\sum_D|f_Q(D)|
   \le C m^{\xi+4\xi e}m^q s^{-b}
   \le m^{1-d_L+\epsilon/2}
\]
for large \(m\).

It would be wrong to use this concentration estimate individually on arbitrarily small \(A_Q\) and pay an additive constant per low-count square. Instead at each level \(v\) take the **single deterministic union** \(E_v\) of all parents with \(A_Q<1\). The total charge (7) there is at most \(2(X(E_v)+Y(E_v))\) by positivity of counts and the child partition. Equation EI (4) gives
\[
 m\mu(E_v)=\sum_{A_Q<1} A_Q \le \sum_{Q\ {\rm at\ level}\ v} A_Q^q
                  \le C m^q v^{-b}\le C m^q s^{-b}=m^{1-d_L+o(1)}
\]
as an upper bound. The union is approximated by one centered word event with the same seam error \(m^{-15}\), since every seam is a finest seam. Thus I (7) gives \(X(E_v),Y(E_v)\le m^{1-d_L+\epsilon/2}\) with stretched-exponentially high probability, simultaneously over the \(O(\log m)\) levels. If that threshold exceeds \(m\), this part is trivial. Summation over levels and EI (9) prove the claimed upper with room for constants. The deterministic choice of bad parents is essential.

The resulting normalized exceptional probability still cannot be multiplied by the entire absolute product mass to give an \(o(N)\) error. No phase cancellation is asserted here.
