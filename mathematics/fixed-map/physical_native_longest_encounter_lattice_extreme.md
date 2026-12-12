# Pressure-typical orbit pairs. XI: bounded-scale endpoint renewals for arbitrarily long encounters and a lattice extreme law

12 December 2026. **BGS-TRACE-627**, independently reviewed, after I, IV, IX, X, [physical_native_transverse_pair_zoom_weibull.md](physical_native_transverse_pair_zoom_weibull.md) (T) and [physical_native_asynchronous_poisson_clusters.md](physical_native_asynchronous_poisson_clusters.md) (P). Keep the same fixed map and metric. Only the final probability statements concern actual finite-period absolute root weights; the intermediate \(\Gamma_k\)'s use the stationary half-tilt law. Not a signed interference estimate or a spectral law.

## 1. Statements

Put \(Q=e^{-2P},\ \kappa=1-t_\sharp,\ d_2=2\kappa\). The uniform refinement of (T2) is
\[
 \boxed{
 \sup_{n\ge0}\left|
 \frac{\Gamma_{n+1}(\delta)}{\delta^{d_2} Q^n}
             -\frac{c_{n+1}}{Q^n}\right|\longrightarrow0
 \qquad(\delta\downarrow0).
 }
 \tag{XI1}
\]
In particular, jointly for \(\delta\downarrow0,\ n\to\infty\) without any relation between them, the left normalized encounter probability tends to \(C_\infty\) of (X4). The same uniform approximation applies to the first and second fixed differences with **the same denominator**. Thus \(\Gamma_{n+1}-\Gamma_{n+2}\) and \(\Pi_{n+1}\) are respectively asymptotic to \(C_\infty(1-Q)\delta^{d_2}Q^n\) and \(C_\infty(1-Q)^2\delta^{d_2}Q^n\) in that joint limit. The limit (T1) at a single date used directly on thinner and thinner sets would not justify these claims. The proof uses one full-scale zoom at **each end**, with a tilt across the common middle word.

For the actual independent roots under \(w\otimes w\) of I, let \(L_m\) be the longest consecutive string of close pairs along any cyclic diagonal of the full \(m\times m\) comparison grid: a string at \((i,j)\) of length \(k\) requires \(d(F^{i+a}x,F^{j+a}y)\le\delta\) for \(0\le a<k\). Use \(L_m=0\) for no hits and \(L_m=m\) for a fully occupied diagonal. Assume
\[
 m^{-1.005}\le\delta=\delta_m\le m^{-.995},\qquad
 \Lambda_m=m^2\delta_m^{d_2}\longrightarrow\infty.
\]
Then the following lattice extreme law holds uniformly in all integer levels \(n\ge0\):
\[
 \boxed{
 \sup_{n\ge0}\left|
 \Pr\{L_m\le n\}-\exp[-C_\infty(1-Q)\Lambda_m Q^n]\right|
 \longrightarrow0 .
 }
 \tag{XI2}
\]
In particular for \(\delta=C/m\), constant \(C>0\),
\[
 L_m=\frac{t_\sharp}{P}\log m+O_{\Pr}(1).
 \tag{XI3}
\]
The same leading coefficient holds for \(\delta\asymp N^{-1}\), \(m\asymp N\). It is positive at the nonzero pinned coupling, but extremely small; no practical onset is asserted. The limit after integer centering is subsequential and described in §5. No effective convergence rate for the nonlattice renewals is needed. The statements survive conditioning on distinct primitive orbits.

## 2. Boundary control, elementary and uniform versions

Use the fine finite Markov rectangles of T §2, chosen with diameter smaller than a fixed sufficiently small Bowen tolerance from I §1 and IV §2. Their boundaries form a finite union \(\mathcal E\) of compact \(C^1\) arcs. The two independent stationary half-tilt centers \(x,y\) are coded uniquely off a null set. If a length-\((n+1)\) encounter occurs and the two itineraries differ at some date \(0\le j\le n\), then by I §1
\[
 d(F^j x,\mathcal E)\le r_j,\qquad
 r_j=\delta\,5^{-\min(j,n-j)} .
 \tag{XI4}
\]
In particular **for the extreme-value application alone** one can restrict to \(n\le .05\log(1/\delta)\). By stationarity and IV (28), the union of such mismatches with the encounter has mass at most \(C(n+1)\delta^{2d_- -1}\): cover the arcs by \(O(1/\delta)\) balls and both centers at the offending date are in fixed enlargements. Since \(d_->1.999,\ d_2\le2,\ 2P<1.77\), this is \(o(\delta^{d_2}Q^n)\) uniformly in that range. Every bounded-offset level in (XI2) lies in it, since \(2-.995d_2<.012\), \(2P>1.76\), and \(\log(1/\delta)\ge.995\log m\). Monotonicity then supplies the remaining levels. The stronger proof next treats **every** \(n\).

Let \(\nu_t\) denote the two-sided stationary symbolic law at tilt \(t\), and \(\nu=\nu_{1/2}\). Partition the first full code into cylinders \(C\) consisting of

* the central word \(W\) on \([0,n]\);
* a reversed-past word \(U\) ending at date 0, stopped when its stable quotient interval first has length \(\le\delta\);
* a future word \(V\) starting at date \(n\), stopped when its unstable quotient interval first has length \(\le\delta\).

Both stopping rules include their initial states. When used in the original code, \(U\) is read in its chronological order. By (T5) and the bounded parent/child ratios, the outside lengths \(l_-,l_+\) in **transitions** obey
\[
 S_{l_-}^-\phi(x)=\log(1/\delta)+O(1),\qquad
 S_{l_+}^+\phi(F^n x)=\log(1/\delta)+O(1)
\]
for any point projected from \(C\), by the two roof cohomologies. They therefore differ from the corresponding \(T_-,T_+\) of IV by \(O(1)\). Conditional on this first point \(x\), the \(\mu\)-mass of second points shadowing it within \(\delta\) through dates \(0,\ldots,n\) is \(\le C_0 \nu(C)\). In fact IV §2 first exit extends the coarse shadow through dates \(-l_-+O(1)\) to \(n+l_+-O(1)\); the Bowen upper bound (26) with the Gibbs cylinder lower bound gives this inequality, with constant independent of all lengths. We use \(\delta\) small enough that both shortened lengths are nonnegative.

Squaring the Gibbs weights of \(C\) and splitting its three pieces gives
\[
 \nu(C)^2\asymp \delta^{d_2} Q^n\,
       \nu_{t_\sharp}[U]\,\nu_{1}[W]\,\nu_{t_\sharp}[V].
 \tag{XI5}
\]
Indeed on each exterior piece the ratio to its \(t_\sharp\) weight is \(e^{-\kappa S_{l_\pm}\phi}\asymp\delta^\kappa\), since \(p(t_\sharp)=2P\). The middle ratio is exactly \(Q^n\) up to Gibbs constants because \(p(1)=0\). The common end symbols and the difference between cylinder length and transition count cost only constant factors. All code cylinders here can be evaluated at the same realizing point, so no regularity of physical densities is being imposed.

At date \(j\) the diameter of the projection of \(C\) is at most \(C_1r_j\). Indeed the initial stable and final unstable interval widths are at most \(\delta\); their images to this date along the common word contract by at least \(5^j\) and \(5^{n-j}\) in the two coordinates, respectively, and the charts are uniformly Lipschitz. Thus if **any** realization of \(C\) lies in (XI4), **every** realization lies within \(C_2 r_j\) of the boundary.

For clarity, sum the last three factors in (XI5) by taking three independent full codes with laws \(\nu_{t_\sharp},\nu_1,\nu_{t_\sharp}\). Keep samples with matching states at the two joins, and glue their past on \((-\infty,0]\), middle on \([0,n]\), and future on \([n,\infty)\), with no normalization. This is a subprobability law on full codes. Its mass on a specified stopped cylinder is exactly the product in (XI5), since the stopping decisions depend only on the indicated outer words and the joins are specified. The argument includes \(n=0\), when all three central symbols must agree.

For this glued law the probability to be in **any** radius-\(r\) ball at any date is at most
\[
 C r^{2c_0/\log B},\qquad
 c_0=\min\{2P+t_\sharp\inf\phi,\inf\phi\}>1.76,\quad B=5.829.
 \tag{XI6}
\]
Indeed, if the glued path is in such a ball, it tracks the center at fixed small coarse tolerance throughout a two-sided interval of radius \(h=\lfloor(\log(1/r)-C_3)/\log B\rfloor\) by Lipschitz continuity of \(F^{\pm1}\), for sufficiently large fixed \(C_3\) and small \(r\). Split this interval into at most three consecutive pieces according to the joins, assigning each joined date to just one piece. On each piece the corresponding original independent sample lies in the same rectangles as the glued sample, hence tracks the same centers at a slightly enlarged coarse tolerance, still within the validity of the Bowen bound. The coarse bound I (4) applies also at either fixed tilt by the identical real Gibbs estimate, with exponent \(p(t)+t\inf\phi\) per date. This last assertion also follows by the stationary Gibbs upper bound for Bowen balls on the mixing Anosov map, with bounded distortion as in IV (26). Multiplying over independent samples and dropping the join restrictions gives \(C e^{-c_0(2h+1)}\), proving (XI6).

Covering the boundary by \(O(1/r_j)\) balls, the glued mass of offending cylinders at date \(j\) is at most \(C r_j^\gamma\) for \(\gamma=2c_0/\log B-1>.99\). By the conditional bound before (XI5), summing over \(j\) shows that the original mass of encounters with a mismatch is
\[
 O\!\left(\delta^{d_2}Q^n\sum_{j=0}^n r_j^\gamma\right)
       =O(\delta^{d_2+\gamma} Q^n)
 \tag{XI7}
\]
uniformly for **all** \(n\ge0\). This estimate uses no independence assumption on the actual pieces of one trajectory; the three independent samples only sum the product upper bound.

## 3. Exact two-end disintegration on a common word

For \(W=(i_0,\ldots,i_n)\), let \(s\) be the reversed past at 0 and \(u\) the future at \(n\), with \(s_0=i_0,\ u_0=i_n\). Write \(Wu\) for prepending \(i_0,\ldots,i_{n-1}\) to \(u\), and \(W^-s\) for prepending \(i_n,\ldots,i_1\) to \(s\). Denote the two exterior interval coordinates by \(S=S(s),\ U=U(u)\). In this section \(S,U\) are scalars, not the words used in §2. Let
\[
 G_W^+:I^+_{i_n}\to I^+_{i_0},\qquad
 G_W^-:I^-_{i_0}\to I^-_{i_n}
\]
be the inverse interval branches along the word in the respective orientations. They have derivatives at most \(5^{-n}\), log derivatives with uniformly bounded \(1/2\)-Hölder norms **after subtracting a constant**, by summing the geometric series of variations along contracted tails. In particular their \(C^{1,1/2}\) norms are bounded independently of \(n\). The physical endpoints are exactly
\[
 H_{i_0}(S,G_W^+(U)),\qquad H_{i_n}(G_W^-(S),U).
 \tag{XI8}
\]
The stationary mass on this fixed word and these two exterior coordinates is, by (T10) at date 0 and the forward conformal insertion rule,
\[
 H_{i_0}^0(s,Wu)\,
       e^{-nP-S_n\ell^+(Wu)/2}\,dm_0^-(s)\,dm_0^+(u).
 \tag{XI9}
\]
No further compatibility constraint is present: the common states and \(W\) specify the entire core. For \(n=0\), branches are identities and insertion is empty.

Take two copies of (XI9), with primed variables for the second point, and put
\[
 a=(S(s')-S(s))/\delta,\qquad b=(U(u')-U(u))/\delta .
\]
By the small common rectangles the two trajectories already have coarse closeness throughout the word. Hence the physical encounter is **equivalent** to just the two endpoint inequalities, by I §1. Those inequalities require \(|a|,|b|\le C_4\) by the inverse charts at their respective ends. On such bounded displacements, their joint test equals the sublevel condition
\[
 \begin{split}
 \mathcal N_W(s,u;a,b)
   &=\max\left\{
    \left\|D H_{i_0}(S,G_W^+(U))\binom{a}{(G_W^+)'(U)b}\right\|_\infty,\
    \left\|D H_{i_n}(G_W^-(S),U)\binom{(G_W^-)'(S)a}{b}\right\|_\infty
            \right\}\\
   &\le 1+O(\delta^{1/2}),
 \end{split}
 \tag{XI10}
\]
in the sandwich sense, with uniform constants, by (XI8) and the derivative bounds. Each \(\mathcal N_W\) is homogeneous of degree one and uniformly comparable to \(\max(|a|,|b|)\): use the first inverse derivative for \(|a|\) and the second for \(|b|\). Enlarge \(C_4\) to contain the entire sublevel \( \mathcal N_W\le 2\). The coefficient matrices in (XI10) are an equicontinuous family in \(s,u\) on each fixed pair of terminal states. This argument never tests a shrinking subset of a rescaled endpoint interval.

## 4. Uniform renewal on the two exterior scales

For each terminal state fix a reference future \(u_0^*\) there, and for each word set
\[
 d_W=\exp[-S_n\ell^+(Wu_0^*)].
\]
The product density of the two samples in (XI9), divided by \(Q^n d_W\), is
\[
 R_W(s,s',u,u')=
 H_{i_0}^0(s,Wu)H_{i_0}^0(s',Wu')\,
 \exp\!\left[
 S_n\ell^+(Wu_0^*)-\tfrac12 S_n\ell^+(Wu)
                         -\tfrac12 S_n\ell^+(Wu')\right].
 \tag{XI11}
\]
It is uniformly bounded and equicontinuous in all four exterior codes at fixed end states. For the exponential this follows from the same bounded distortion for \((G_W^+)'\), since its logarithm is \(-S_n\ell^+\) on the corresponding terminal interval. For the other factors use uniform continuity on the symbolic products in (T10) and the fact that prepending common symbols does not increase symbolic distance. Finally
\[
 \sum_{W:\,|W|=n+1} d_W\le C
 \tag{XI12}
\]
uniformly, since for each terminal state this sum is \(\mathcal L_1^n1\) at its chosen reference future, as \(p(1)=0\).

For each fixed pair of end states, apply the product of the two **one-sided** vague limits from T §5 to \((s,s',a)\) and \((u,u',b)\); the combined normalization is \(\delta^{-d_2}\). On bounded displacement regions these product measures have uniformly bounded mass and converge against compactly supported continuous tests to
\[
 C_- C_+\,dm_\sharp^-(s)\,\delta_s(ds')\,
          dm_\sharp^+(u)\,\delta_u(du')\,
          |ab|^{\kappa-1}\,da\,db
 \tag{XI13}
\]
on the indicated end states. Here \(\delta_s,\delta_u\) denote Dirac measures. The convergence is uniform on every bounded equicontinuous test family with a common compact support, by finite uniform nets. This applies to (XI11) times fixed-width continuous upper and lower cutoffs for \(\mathcal N_W\le1\), by (XI10). With cutoff width \(\epsilon>0\) fixed, take \(\delta\) so small that the endpoint approximation errors are below \(\epsilon\). The limiting mass of the strip \(1-2\epsilon\le \mathcal N_W\le1+2\epsilon\) is \(O(\epsilon)\) uniformly: the inner weighted volume of its unit sublevel is uniformly bounded, and scaling multiplies this volume by the radius to the power \(2\kappa\). First take \(\delta\downarrow0\), then \(\epsilon\downarrow0\). Consequently the normalized integral for each word converges to the integral of \(R_W1_{\{\mathcal N_W\le1\}}\) against (XI13) with error \(o(1)\) **uniform in the word and its length**, after dividing by \(Q^n d_W\delta^{d_2}\).

Summing with (XI12) and using (XI7) now gives \(\Gamma_{n+1}(\delta)/(\delta^{d_2}Q^n)=K_n+o(1)\) uniformly in \(n\), where \(K_n\) is the corresponding weighted sum of limiting integrals with weights \(d_W\), independent of \(\delta\). For each **fixed** \(n\), (T2) or IX identifies this exact number as \(K_n=c_{n+1}/Q^n\). This proves (XI1) without imposing any relation between \(n\) and the speed of either renewal.

## 5. Extremes and the lattice phase

By (P1), the exceptional fully occupied diagonal estimate there, and telescoping,
\[
 \Pr\{L_m\le n\}
   =\exp[-m^2(\Gamma_{n+1}-\Gamma_{n+2})]+O(m^{-.02})
 \tag{XI14}
\]
uniformly in integer \(n\ge0\). The error bound is inherited from P only at the **exact** stationary parameters. For \(n\to\infty\), (XI1) and (X1) show that the exponent has relative error \(o(1)\) against \(C_\infty(1-Q)\Lambda_m Q^n\). Relative convergence of positive exponents gives uniform **absolute** convergence of the exponentials, even for growing exponents. For bounded \(n\) both exponentials tend to zero by the positivity of every \(c_{n+1}-c_{n+2}\), which follows also by telescoping the positive \(\pi_k\) of IX. The subsequence criterion proves (XI2). Alternatively only the elementary boundary estimate of §2 is needed for bounded offsets, then the two monotone tails are squeezed by taking offsets arbitrarily large.

Put \(b_m=\log[C_\infty(1-Q)\Lambda_m]/(2P)\). Along every subsequence on which \(\{b_m\}\to r\in[0,1]\),
\[
 \Pr\{L_m-\lfloor b_m\rfloor\le j\}\longrightarrow
           \exp[-Q^{j-r}]\qquad(j\in\mathbb Z).
 \tag{XI15}
\]
Thus \(L_m=b_m+O_{\Pr}(1)\), giving (XI3) since \(\Lambda_m=C^{d_2} m^{2t_\sharp}\) when \(\delta=C/m\). This is a lattice Gumbel profile, not a continuous Gumbel limit after subtracting a real centering.

More generally, on the same subsequence, for each fixed integer \(j_0\) the vector of counts of exact clumps of lengths \(\lfloor b_m\rfloor+j,\ j\ge j_0\), converges in total variation to independent Poisson variables of means
\[
 (1-Q)Q^{j-1-r}.
 \tag{XI16}
\]
Indeed the exact approximating means in (P1) are \(m^2\Pi_{\lfloor b_m\rfloor+j}\). By (XI1), (X1) and the bounded fractional part, they converge to (XI16) with a geometric summable majorant independent of \(m\) and \(j\ge j_0\). Couple by the sum of absolute differences of the means. Conditional on the counts, the approximating positions at each length are independently uniform over the clock grid. Hence after rescaling the two dates by \(m\), the marked extreme positions converge weakly to the corresponding independent Poisson processes with uniform spatial law on the two-dimensional unit torus. This spatial statement is weak, not total variation from a discrete grid to Lebesgue measure.

No estimate above replaces a diverging mean by its limiting constant at central-limit precision. No dependence on quantum phases was inferred from the geometric clumps.
