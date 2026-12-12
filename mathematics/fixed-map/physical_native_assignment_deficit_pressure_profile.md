# Pressure-typical orbit pairs. V: the transport transition for partial matching

12 December 2026. **BGS-TRACE-619**, building on [Part I](physical_native_orbit_assignment_entropy.md), III, IV and [the fixed threshold constants](physical_native_assignment_bottleneck_fixed_constants.md). Related exact \(\alpha=1/2\) pressure and selective-parent argument: assignment reviewer's [the pressure deficit](physical_native_quantum_radius_pressure_deficit.md) and [the quantum-radius matching theorem](physical_native_quantum_radius_exact_injective_deficit.md). This note treats the full interval of polynomial exponents. All weights are normalized positive absolute masses of actual root pairs. There is no signed phase or BGS conclusion in this result.

## 1. Statement

Use \(p(t)=P_F(-t\phi)\), \(\chi_t=-p'(t)\), \(h_t=p(t)+t\chi_t\), \(\mu_t\) the equilibrium, \(P=p(1/2)\), \(\mu=\mu_{1/2}\). Define
\[
 q_t=p(t)/P,\quad b_t=2t-q_t,\quad
 D_t=1+2P/\chi_t,\quad f_t=2h_t/\chi_t,\quad
 G_\alpha(t)=q_t+\alpha b_t .
\]
Then \(f_t=q_t D_t+b_t\). In IV notation \(D_{1/2}=D<2<d_+=1+2P/\underline\chi\) and \(\alpha_*=1/d_+\). For the literal map there is a unique finite \(t_c>1\) such that
\[
 p(t_c)+t_c\underline\chi=\underline\chi\, d_+/4,
 \quad\text{equivalently}\quad b_{t_c}=d_+(1/2-q_{t_c}).
 \tag{41}
\]
Put \(\alpha_c=1/D_{t_c}\), so \(\alpha_*<\alpha_c<1/2\). For any \(\alpha\in(\alpha_*,1/D)\) denote by \(t_\alpha>1/2\) the unique solution of \(D_{t_\alpha}=1/\alpha\).

Take \(\delta=m^{-\alpha+o(1)}\). On two independent rooted orbits \(x,y\) with weights \(w\) from I, let \(U_\delta(x;y)\) count dates of \(x\) with **no** date of \(y\) within \(\delta\). Let \(J_\delta\) be the minimum number of dates on either side left unmatched by an injective partial matching within \(\delta\), without chronological constraints. Then for fixed \(\alpha\in(\alpha_*,1/D)\), with convergence in probability,
\[
 \boxed{
 \frac{\log U_\delta(x;y)}{\log m},\
 \frac{\log U_\delta(y;x)}{\log m}\ \longrightarrow\
     G_\alpha(t_\alpha)=\alpha f_{t_\alpha},
 \qquad
 \frac{\log J_\delta}{\log m}\ \longrightarrow\
     G_\alpha(\min(t_\alpha,t_c)).
 }
 \tag{42}
\]
All three counts are positive with probability tending to one. The two exponents are **strictly different** for \(\alpha_*<\alpha<\alpha_c\); there, the injective deficit has the affine exponent
\[
 G_\alpha(t_c)=\tfrac12+(\alpha-\alpha_*)b_{t_c}>\tfrac12.
 \tag{43}
\]
In particular unresolved one-to-one congestion dominates mere lack of a neighbor on an actual nonempty interval. For \(\alpha_c\le\alpha<1/D\) both exponents coincide, including the physical quantum-radius exponent \(\alpha=1/2\). For \(\alpha\ge1/D\) all three logarithmic exponents are 1. For \(\alpha<\alpha_*\) they vanish as **counts** with probability tending to one by IV under its admitted tolerances. The exact fixed-multiple critical case at \(\alpha_*\) is not decided here. As before, conditioning on distinct primitive orbits changes these probability claims only exponentially little.

## 2. Why (41) exists for the actual Hamiltonian

The pressure is analytic at every real \(t\) by the mixing finite-state Hölder code, convex and not affine since \(p''(1)>0\) at the literal kick by IV §1. It is therefore strictly convex: an affine interval would force a global affine function. So \(\chi_t\) is strictly decreasing with limit \(\underline\chi\) at \(+\infty\), by the variational bound \(0\le\chi_t-\underline\chi\le H/t\) for \(t>0\). Its value exceeds \(\underline\chi\) at every finite \(t\); \(D_t\) is strictly increasing with limit \(d_+\). Each \(h_t>0\): the symbolic Gibbs law on this primitive positive-entropy shift has a uniformly positive probability of two distinct bounded-length continuations after any given prefix by the Gibbs lower bound and distortion. Consequently maximal cylinder masses decay exponentially, giving positive entropy; the full-support projection is an almost-everywhere isomorphism as in I. The function \(p(t)+t\underline\chi\) is strictly decreasing. At \(t=1\) it equals \(\underline\chi>\underline\chi d_+/4\). We show it falls below the latter bound at a finite \(t\) by an explicit low-entropy certificate. No assumption on which orbit attains the minimum is necessary.

For definiteness take \(t=100/\tau\). Its equilibrium has
\(\chi_t\le\underline\chi+H/t\le \log\lambda_u(DF(1/2,1/2))+H/t\).
Pull this measure back to the bare forward cat \(S\) using the same conjugacy and the inverse/forward equality of mean log multipliers from the fixed-point note. With \(T=(g_{qq}-g_{pp}/2)/\pi^2\), (39)–(40) there imply
\[
 \int T\,d\zeta
 \ge 24894/125-\frac{2\sqrt2}{\pi}
          \left(H/100+3\cdot10^{10}\tau/(10^{-19}-\tau)\right)>199.13 .
 \tag{44}
\]
Here \(\zeta\) is the pulled-back invariant measure. For each bare date write \(x_i=(Q_i,P_i)\) in \([0,1)^2\) and let \(e_i=\{7Q_i\}-1/2\). The Fourier certificate in that note, retaining the leading cosine exactly, gives
\[
 T(x_i)\le202.002-176.4(1-\cos(2\pi e_i))
              \le202.002-1411.2 e_i^2 .
\]
The second inequality uses \(|\sin(\pi e_i)|\ge 2|e_i|\) on this interval. The cat satisfies \(Q_{i+1}+Q_{i-1}-6Q_i=0\bmod1\); hence
\[
 k_i=e_{i+1}+e_{i-1}-6e_i\in\{-4,-3,\ldots,4\},
 \qquad
 \Pr_\zeta(k_i\ne0)\le \mathbb E k_i^2
       \le 64\,\mathbb E e_i^2
       \le 64(202.002-199.13)/1411.2<.131.
\]
The integer sequence \(k\) determines the bounded real sequence \(e\) uniquely: the homogeneous recurrence has roots \(3\pm2\sqrt2\), and its only bounded bi-infinite solution is zero. Existence and measurability on the process follow also by iterating the contraction \(e_i\mapsto(e_{i+1}+e_{i-1}-k_i)/6\) in the sup norm. Given all \(k\) and the finite symbol \(R_0=(\lfloor7Q_0\rfloor,\lfloor7Q_1\rfloor,\lfloor4P_0\rfloor)\), recover \(Q_0,Q_1\), then \(P_0\) using \(4P_0=Q_1-3Q_0\bmod1\). This proves the process \((k_i,R_i)\) is generating and \(R_1\) is determined by \(R_0,k_{\mathbb Z}\). Explicitly the entropy of \((k,R)\) over \(n\) dates is at most
\[
 (n+2M)H(k_0)+H(R_0)+(n-1) H(R_1\mid R_0,k_{[-M,M]}).
\]
Use the entropy chain rule after adjoining the padded \(k\)-block. Divide by \(n\), then let \(n\to\infty\), \(M\to\infty\); the last conditional entropy tends to zero by the finite alphabet and the stated determination. Consequently
\[
 p(t)+t\underline\chi\le h_t=h_\zeta(S)
 \le H(k_0)\le H_{\rm bin}(.131)+.131\log8<.67
 <(\underline\chi+2P)/4,
\]
where the last inequality uses (38)–(40) of the fixed-point note. This proves (41) with \(1<t_c<100/\tau\). In particular \(\chi_{t_c}<\chi_1<2P\), so \(\alpha_*<\alpha_c<1/2\). Since \(G_\alpha\) is strictly convex, its unconstrained minimum solves \(\chi_t=2\alpha P/(1-\alpha)\), i.e. \(t=t_\alpha\). For \(\alpha<\alpha_c\) this exceeds \(t_c\); (41) then gives the strict gap and (43).

## 3. Ball tilts for arbitrary real moments and the unsupported-date exponent

The proof of IV (25)–(26) gives for **every fixed finite real** \(t\), at the same two stopping times \(T_\pm(z,v)\),
\[
 \mu_t(B_d(z,v))\asymp_t v^{2t}
       \exp[-p(t)(T_+(z,v)+T_-(z,v))].
 \tag{45}
\]
Indeed use the stationary Bowen upper for \(-t\phi-p(t)\), as in I (4), and the same Gibbs lower on a realized word. Changing either stopping time by \(O(1)\) costs a fixed factor also when \(p(t)<0\). Thus every \(\mu_t\) is doubling, and for **any sign** of \(q_t\), a translated grid of standard squares \(A\) of side \(v\) has
\[
 \mu(A)^{q_t}\asymp_t v^{-b_t}\mu_t(A),\qquad
 \sum_{A:\ {\rm side}\ v} \mu(A)^{q_t}\asymp_t v^{-b_t}.
 \tag{46}
\]
Use inscribed and circumscribed comparable balls centered at the square center and cancellation of the stopping-time factors. This two-sided estimate matters for \(t>1\), where \(q_t<0\).

For every fixed \(t\), a set of \(\mu_t\)-measure tending to one has
\[
 \mu(B_d(z,Cv))=v^{D_t+o(1)},\qquad
 \mu_t(B_d(z,Cv))=v^{f_t+o(1)}
 \tag{47}
\]
uniformly on it for any finite list of fixed positive \(C\). Indeed \(T_\pm(z,v)/\log(1/v)\to1/\chi_t\) by the ergodic theorem, and one can choose a deterministic tolerance tending to zero slowly enough for the asserted large-measure set. At any scale \(v=m^{-\beta}\), \(\beta>0\) fixed, a maximal \(C_0v\)-separated subset of these centers has cardinality \(v^{-f_t+o(1)}\): compare its covering and disjoint smaller balls. Such subsets can be fixed before observing the two roots.

For the unsupported upper, take a fixed grid of side \(s\asymp\delta\) with diameter \(<\delta\) and set \(z_A=m\mu(A)\). The probability under \(w\) at a given date to lie in \(A\) is \(\le C\mu(A)\) by IV (25), and the probability that a second orbit misses \(A\) at every date is \(\le C\exp(-c z_A/\log m)+O(e^{-cm})\). For this last claim use an inner union of words of symmetric radius \(O(\log m)\) with projections wholly in \(A\); it contains all lifts over a concentric small ball of radius comparable to \(s\) and therefore has stationary probability \(\gtrsim\mu(A)\) by doubling. Decimate to \(\asymp m/\log m\) dates and use I §4. Hence for any \(t\ge1/2\),
\[
 \mathbb E U_\delta(x;y)\le
 C_t\sum_A z_A\exp(-c z_A/\log m)+O(me^{-cm})
 \le C_t(\log m)^{1-q_t}m^{q_t}s^{-b_t}+O(me^{-cm}).
\]
Use \(z e^{-cz/L}\le C_q L^{1-q} z^q\) for \(q\le1,\ z>0\), then (46). Choose \(t=t_\alpha\) and apply Markov's inequality.

For the lower bound choose \(t>t_\alpha\) arbitrarily close. At \(v=\delta\), the separated centers of (47) give disjoint small balls of total \(\mu\)-mass \(v^{D_t-f_t+o(1)}\), where every point's radius-\(\delta\) ball has \(\mu\)-mass at most \(v^{D_t+o(1)}\). By arbitrary fixed-factor enlargement and (25), each such point is touched by at least one target date with probability \(\le m^{1-\alpha D_t+o(1)}=o(1)\). A single inner word union, still containing smaller concentric balls, has stationary probability \(v^{D_t-f_t+o(1)}\). By I (7) the source visits at least \(m^{1-\alpha(D_t-f_t)+o(1)}\) such dates with probability tending to one because the exponent tends to \(\alpha f_{t_\alpha}>0\) as \(t\downarrow t_\alpha\). Conditional on this source, Markov bounds the fraction of these dates touched by the target by \(o(1)\) in probability. Reverse roles and take \(t\) sufficiently close for any prescribed error to prove the first two limits of (42). This argument extends to \(\alpha\ge1/D\) by taking \(t>1/2\) arbitrarily close to \(1/2\); the limiting lower exponent is 1, and all counts are \(\le m\).

## 4. A selective relay upper for the injective deficit

Fix \(\alpha_*\!<\alpha<1/D\). Use a dyadic grid of side \(s\asymp\delta\) as in IV, with fixed-factor fine enough diameter for side-neighbor matching. Let \(X(A),Y(A)\) count all source and target dates in each cell \(A\) or any dyadic ancestor; put \(z_A=m\mu(A)\), \(d(A)=X(A)-Y(A)\), and \(L=\log m\). The same word-enclosure proof as IV §5, using the \(m^{\pm.001}\) comparison to area for centered words of radius \(10\log m\), gives simultaneously, except with superpolynomially small probability,
\[
 |X(A)-z_A|,\ |Y(A)-z_A|\le C L^4(\sqrt{z_A}+1).
 \tag{48}
\]
Here the gap of the enclosing word probabilities is \(O(m^{-11})\) and the grid has only \(m^{2\alpha+o(1)}\) cells over all levels, with \(\alpha<1/D<.51\). In I (7) the smaller exponent before dividing by \(\log^2m\) is at least \(c L^4\). In expectation,
\[
 \mathbb E|d(A)|\le C L^4\min(z_A,\sqrt{z_A})+O(m^{-10})
 \tag{49}
\]
by (48) when \(z_A\ge1\), and by \(\mathbb E(X+Y)\le C z_A\) using IV (25) when \(z_A<1\). No count floor is charged on very light cells.

In the telescoping field (34) of IV retain a parent \(A\) of side \(v\) **only** when
\[
 z_A\ge L^{16}(v/s)^{d_+}.
 \tag{50}
\]
For \(\alpha>\alpha_*\) no parent of fixed macroscopic side is retained for large \(m\), so every retained parent lies in the local-plaque range. At each retained parent \(|d(A')|\le C L^4\sqrt{z_A}\) for its children by (48). By IV (35) the absolute contribution of each child's field to an edge at a finest square \(Q\) is bounded by
\[
 C L^4\,(v/s)^{d_+/2}\,z_Q/\sqrt{z_A}
 \le C L^{-4} z_Q.
 \tag{51}
\]
All such \(Q\) lie within \(O(v)\) of the parent, so \(z_Q\gtrsim z_A(s/v)^{d_+}\gtrsim L^{16}\) by (28), hence both its counts exceed \(z_Q/2\) by (48). Only \(O(1)\) parents per level can affect a given edge. Summing the retained net flows thus spends \(o(z_Q)\) at each incident cell in either direction. Orient the flow and match across neighboring cells, then match the smaller remaining count within each cell.

The fractional deficit on either side is half the \(\ell^1\) norm of the remaining divergence error, bounded by \(\sum_{A\ {\rm dropped}}\sum_{A'\ {\rm child}}|d(A')|\), using (34) and the unit masses of the two vectors in each term. Distribute cell-pair matches uniformly among individual pairs in the corresponding cells. The resulting matrix has row and column sums at most one, total \(m-J_0\) for fractional deficit \(J_0\). Each subset of rows has at least its cardinality minus \(\lfloor J_0\rfloor\) neighboring columns, by summing entries and integrality. Add that many universal dummy columns and apply Hall to get an actual injective partial matching of deficit \(\le J_0\).

Using (49), monotonicity of \(\min(z,\sqrt z)\), and the negligible exception times \(m\),
\[
 \mathbb E J_\delta
 \le C L^4 \sum_{A\ {\rm dropped}}\min(z_A,\sqrt{z_A})+o(1).
\]
For any fixed \(t\ge1/2\) put \(e_t=(1/2-q_t)_+\). Even if \(q_t<0\), \(\min(z,\sqrt z)\le z^{q_t}T^{e_t}\) for \(0<z\le T,\ T\ge1\). Apply (50) and (46). The bound becomes
\[
 \mathbb E J_\delta\le C_t L^{4+16e_t}m^{q_t}s^{-b_t}
             \sum_{v\ {\rm dyadic},\,2s\le v\le1}(v/s)^{d_+ e_t-b_t}+o(1).
 \tag{52}
\]
For \(t\in[1/2,t_c]\), \(b_t\ge d_+ e_t\). Indeed when \(q_t\ge1/2\), \(b_t\ge0\), and otherwise the inequality is precisely \(p(t)+t\underline\chi\ge \underline\chi d_+/4\). Thus the sum costs at most \(O(\log m)\), including **at equality**. With \(t=\min(t_\alpha,t_c)\) this proves the required upper by Markov. When \(t_\alpha\le t_c\), the unsupported lower already matches this bound.

## 5. Shielding an arbitrary small square by four genuine local leaves

We give a deterministic geometric lemma at two nested scales \(0<s\ll v\ll1\). There are fixed \(c_1,C_1>0\) such that at **every** center \(z\) there is a topological rectangle \(R_z\) bounded by two local stable and two local unstable arcs satisfying
\[
 B_d(z,c_1 v)\subset R_z\subset B_d(z,C_1 v),\qquad
 \mu\{w:d(w,\partial R_z)\le s\}\le C\mu(B_d(z,v))(s/v)^{d_+/2}.
 \tag{53}
\]
The bound holds also for any fixed multiple of \(s\), changing \(C\). In contrast to ordinary product rectangles, these are chosen deliberately to minimize their transverse shell mass.

First choose a single bi-infinite orbit \(z_*\) with
\[
 \left|S_j^+\phi(F^i z_*)-j\underline\chi\right|\le 2C_0
 \qquad(i\in\mathbb Z,\ j\ge1)
\]
for a fixed constant \(C_0\). As in IV §2, take a center with sum at most \(2M\underline\chi\) on \([-M,M)\), then every subinterval has the required estimate by the uniform lower bound (27) on its complement. Pass to a compact subsequential limit as \(M\to\infty\), using continuity at each fixed pair of indices. Choose any full coding of \(z_*\).

In a short lift at \(z\) use the eigenbasis coordinates (stable axis first). Start with anchor locations \(z'\) at \((0,\pm v)\) for stable sides and \((\pm v,0)\) for unstable sides relative to \(z\). For a stable side, take any code of \(z'\). Retain its word on
\[
 [-T_-(z',v)-C_2,\ T_+(z',v)+C_2]
\]
and its entire past, where the endpoint enlargement \(C_2\) is a sufficiently large fixed integer. After this word attach, using a bounded primitive bridge, the whole nonnegative tail of the chosen coding of \(z_*\). The resulting true orbit has central point \(y\) within \(v/100\) of \(z'\) by III (17) on the unequal half-lengths with their enlarged endpoints. No transition condition is imposed on the old future. For an unstable side do the same, switching past and future and attaching the entire nonpositive tail backwards.

We record the exact stopping-time effect of this prescription. If \(d(z_1,z_2)\le C_3 v\), then \(T_\pm(z_1,v)-T_\pm(z_2,v)=O(1)\). Indeed first exit keeps the segments close until \(T_\pm(z_1,v)-C_4\), where the sums at the two points differ by \(O(1)\) by cone distortion. Both sums there are \(\log(1/v)+O(1)\), and \(\phi\ge\log5\). For the stable-side point \(y\), the attached minimizing tail thus begins at \(T_+(y,v)+O(1)\). Since every length of that tail has sum within \(O(1)\) of the corresponding sum on \(z_*\) by common-word distortion, for every \(j\ge0\),
\[
 S_{T_+(y,v)+j}^+\phi(y)
       =\log(1/v)+j\underline\chi+O(1).
 \tag{54}
\]
The bounded bridge, any endpoint offset and the stopping overshoot cost a uniform constant, independent of \(j,z,v\). In particular
\(T_+(y,s)=T_+(y,v)+\log(v/s)/\underline\chi+O(1)\).
The corresponding equality holds with minus signs for the unstable-side base point.

Take local stable and unstable plaques through the four chosen points. Their lengths are taken sufficiently large compared with \(v\), within a fixed uniform local chart. They are graphs with slopes \(<1/10\) over their own axes. In coordinates relative to \(z\), over the respective intervals \([-2v,2v]\) the two stable graphs have transverse coordinates between \(.78v\) and \(1.22v\) in absolute value with opposite signs, as do the unstable graphs after exchanging axes. Thus each stable-unstable pair meets in a unique corner by contraction of the two graph functions, and the central region between the four graphs contains \(B_d(z,v/2)\) and lies in \(B_d(z,2v)\). Its boundary consists of arcs of length \(O(v)\), each within the prescribed local plaque of its side's point \(y\), with points joined to \(y\) by intrinsic lengths \(O(v)\).

For a stable side consider any \(w\) within \(s\) of some point \(x\) on its arc. In forward time \(x\) tracks \(y\) within \(O(v)5^{-j}\), so all corresponding forward sums differ by \(O(1)\), and \(T_+(x,s)=T_+(y,s)+O(1)\). First exit from the \(s\)-ball at \(x\), then forward contraction of the plaque, keeps \(w\) within coarse tolerance \(\rho\) of \(y\) through \(T_+(y,s)-C_5\) forward dates. Backwards, \(d(w,y)=O(v)\), so the analogous coarse tracking reaches \(T_-(y,v)-C_5\). The asymmetric Bowen upper (26), (25) at \(y,v\) and (54) give
\[
 \mu\{\text{this side's }s\text{-neighborhood}\}
  \le C\mu(B_d(y,v))(s/v)^{1/2}
              e^{-P(T_+(y,s)-T_+(y,v))}
  \le C'\mu(B_d(z,v))(s/v)^{d_+/2}.
\]
Use doubling for the last center change. The unstable sides reverse the halves. This proves (53) without rectifying the singular Gibbs measure, without assuming the minimizing orbit is periodic, and without assuming a global grid of minimizing leaves.

## 6. The lower branch from aggregate empirical imbalance

Use [the histogram anti-concentration lemma](physical_native_orbit_histogram_anticancellation.md) §§1–5. Its independent proof gives the following concentration input: for deterministic disjoint symbolic events on \(O(\log m)\) centered letters, in number \(K=m^{y+o(1)}\) and with stationary probabilities \(m^{-x+o(1)}\) uniformly, \(0<x<1\), if \(\sigma=y+(1-x)/2>1/2\), the sum of absolute two-root count differences is \(m^{\sigma+o(1)}\) in probability with stretched-exponential tails for any fixed power slack. Briefly, under the stationary symbolic measure the variance of a count is \(\gtrsim m p\) since near lags cost at most \(O(m\log(m)p^2)\) in negative covariance and later lags have a relative exponential gap. Its centered fourth moment is \(O((mp)^2\log^2m)\) by logarithmic decimation and the relative product upper bound. This gives aggregate expectation \(m^{\sigma+o(1)}\) by interpolation. The normalized transfer gives a prefix-uniform relative bound on all events in the future after a logarithmic gap. Upon revealing one symbol the conditional tails can thus agree after that gap except with probability \(m^{-3}\). Disjoint finite-window labels make each Doob increment of the aggregate \(O(\log m)\), giving an Azuma tail. The periodic failure probability is dominated by a constant times the stationary one, by the length-\(m\) Gibbs lower bound on each off-boundary periodic cylinder and at most one periodic word per cylinder. The omitted endpoint dates cost \(O(\log m)\). No lower comparison of stationary versus periodic events or central limit theorem for changing observables is used.

Suppose now \(\alpha_*<\alpha<\alpha_c\). Abbreviate \(t=t_c,\ D_0=D_t,\ f_0=f_t,\ q=q_t,\ b=b_t\); here \(D_0\) is the local dimension at the chosen tilt, not the coarse constant in II. Then
\[
 \beta_0=\frac{\alpha d_+-1}{d_+-D_0}
 \quad\text{satisfies}\quad
 0<\beta_0<\alpha,\qquad \beta_0 D_0<1.
\]
Indeed \(\alpha D_0<1\). Choose any fixed \(0<\beta<\beta_0\) close to \(\beta_0\), and set \(v=m^{-\beta}\). The separated typical centers of (47), with fixed separation exceeding \(2C_1 v\), give \(K=m^{\beta f_0+o(1)}\) disjoint rectangles \(R_i\) from (53), each of \(\mu\)-mass \(m^{-\beta D_0+o(1)}\). For each take the union of centered words of radius \(C_6\log m\) projecting wholly into its interior, with \(C_6\) large so the projection diameter is \(o(\delta)\). These disjoint labels have the same probability exponent, by the inscribed smaller balls in (53) and (47). Any missed interior visits are in the \(O(\delta)\)-neighborhood of the boundary. All such boundary neighborhoods enlarged by a further word diameter are covered by one outer symbolic word event whose stationary probability, by (53), is at most
\[
 m^{\beta f_0-\beta D_0-(\alpha-\beta)d_+/2+o(1)}.
\]

For the histogram estimate take \(x=\beta D_0,\ y=\beta f_0\), and
\[
 \sigma=\tfrac12+\beta(f_0-D_0/2).
\]
Since \(q<0\) and \(b=d_+(1/2-q)\) by (41),
\[
 f_0-D_0/2=(1/2-q)(d_+-D_0)>0.
\]
Hence \(\sigma>1/2\), as required. The expected number of visits to the enlarged boundary/error event on each root has exponent at most
\[
 1+\beta f_0-\beta D_0-(\alpha-\beta)d_+/2
 =\sigma-\tfrac12[(\alpha-\beta)d_+-(1-\beta D_0)]<\sigma
\]
because \(\beta<\beta_0\). The count bound I (7) for this single deterministic event therefore makes both boundary totals smaller than \(m^{\sigma-\gamma}\), for some \(\gamma>0\), except with stretched-exponentially small probability. No summation of a constant error per box occurs.

For **every** injective partial matching, within each \(R_i\) the count difference is caused by unmatched dates inside it or by matches crossing its boundary. Each crossing has an endpoint within \(\delta\) of that boundary by a short joining geodesic. Because the rectangles are disjoint, the sum of absolute differences is at most twice the deficit plus twice the total boundary/error count on both lists, also for the inner labels. The histogram lower and the strict boundary margin prove \(J_\delta\ge m^{\sigma-\epsilon}\) with probability tending to one for any fixed small \(\epsilon>0\). Finally
\[
 \lim_{\beta\uparrow\beta_0}\sigma
   =\tfrac12+(\alpha d_+-1)(1/2-q)
   =q+\alpha b.
\]
Choose \(\beta\) first for each desired slack. This proves the matching lower in (42), including the strict divergence from unsupported counts on the stated interval.

## 7. Scope and dependencies

The affine branch is a transport obstruction: many disjoint boxes can have substantial total empirical imbalance while their thin boundaries cannot carry that much across at the admitted radius. This mechanism is distinct from a point with no admissible neighbor. The upper uses the **same worst transverse exponent** in the opposite direction by the selective leafwise relay. The full proof needs the stationary pressure and periodic-cylinder inputs of I, the secant distortion of III, the relative ball and one-leaf saturation estimates of IV, the verified finite Fourier bracket for the literal fixed point, and the separate histogram concentration argument cited above. This does not evaluate phases of any reached or unreached dates, and does not imply a signed form-factor estimate.
