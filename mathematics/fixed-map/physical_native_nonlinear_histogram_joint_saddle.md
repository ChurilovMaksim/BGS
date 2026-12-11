# A joint variable-incidence saddle suppresses nonlinear-rich native charges at polynomial time

**BGS-TRACE-475 (scoped).**

Retain S_m(n), q=n₁+n₋₁ and L=Σ_(|d|≥2)(|d|−1)n_d from the [histogram collapse](physical_native_charge_histogram_collapse.md), for the same unaltered odd-dimensional kicked cat at τ=10⁻⁸⁰. For a fixed C, if m≥2 and (Cm)^12/N≤1/2 then
~~~
          Σ_(L≥2q/3+1) |S_m(n)| ≤ C m(Cm)^(9/2)/√N.                        (1)
~~~
In particular this whole nonlinear-rich cone is absolutely o(1) throughout m→∞, m=o(N^(1/12)), even when the number of sites with a unit discrepancy grows unrestrictedly. All nonzero zero-unit histograms are included. The cone contains every individual gain size and transfer order compatible with its inequality. The sum is of absolute *histogram* subtotals, not individual site-resolved coefficients. The many-unit remainder and the full form factor remain open.

For any fixed integer q₀≥0, throughout m→∞ and m=o(N^(1/max(2q₀+11,q₀+13))),
~~~
      Σ_(q≤q₀) |S_m(n)−1_(n=0)m| →0.                                     (2)
~~~
These conclusions also hold with the joint gain-specific dipole resolution (ℓ² inside the histogram ℓ¹) of the preceding theorem. The exponent in (1) need not be weakened to (2) to discard the unequal zero-unit sectors; the zero histogram itself is not in (1).

## Joint saddle with pure blocks of arbitrary size, including singleton holes

Use the preceding theorem's cumulant expansion. Let k be the number of ordinary one-plus/one-minus pairs, f the total number of free pure singleton slots, D≤3E the total exceptional slots; 2m=2k+D+f. Each pure block (including a singleton) is free for stationary integration. Its number n_i of original signed edge-end incidences is twice its number of same-color slots and can grow with m; an original self-loop counts twice. Keep all exceptional mixed blocks fixed. In the color with fewer *exceptional slots* exclude compressed exclusive edges whose intervening arc contains an exceptional argument; there are at most D/2 such gaps. Of the remaining eligible exclusive edges let b be the number whose gap contains a free singleton. For k≥14 the [twelve-color packing](physical_native_balanced_trace_moments.md) supplies ν disjoint and mutually nonadjacent surviving exclusive edges with
~~~
                 d−b≤D/2+12ν .                                           (3)
~~~
Each selected edge is now **one true original step**, not an arbitrary virtual power. Reintroducing forgotten slots cannot add a second direct edge between those endpoints or direct edges between different pairs. The negative color can be chosen instead of the positive by conjugating the calculation.

Integrate all p pure variables jointly with the 2ν selected ordinary endpoints. The bare mixed block is the direct sum of ±1/4 swaps, with zero signed diagonal. On each sign of pure variables the absolute bare block is P=(3D₀−A)/4, D₀=diag(n_i), where the nonnegative adjacency A counts original pure-to-pure incidences, loops twice. P is invertible with P⁻¹≥0, by the substochastic Neumann series for D₀⁻¹A/3. Its normalized matrix D₀⁻¹ᐟ² P D₀⁻¹ᐟ² has spectrum in [1/2,1], since |xᵀAx|≤xᵀD₀x. Let B be its unsigned pure-to-selected couplings A_ps/4 in *original* coordinates. If a_i,b_i are the two incidence row counts, a_i+b_i≤n_i gives
~~~
            (P(1/3)1)_i=n_i/4−a_i/12≥ b_i/4,  so P⁻¹B1≤(1/3)1 .
~~~
The positive original block contributes a PSD Schur correction BᵀP⁻¹B of norm ≤1/12, as a selected endpoint has only one remaining incidence of the selected sign; the opposite one has norm ≤1/6 by two available incidences. With the signs opposite, their difference has norm ≤1/6 as in the [radial pure-pair theorem](physical_native_radial_parity_hessian.md). The Schur complement has smallest singular value ≥1/12, regardless of high pure degrees and any pure-adjacent selected endpoints.

For clarity the replacement of the earlier bounded-incidence contour is not cosmetic. Rescale *only pure coordinates*: W=diag(√n_i) there and W=I on selected endpoints. The normalized pure-to-selected norm ||D₀⁻¹ᐟ²B|| is bounded uniformly by incidence Cauchy–Schwarz: the pure sum is weighted by n_i, and each selected column has bounded degree. The Schur complement is unchanged under this normalization, giving uniform norms of W⁻¹H₀W⁻¹ and its inverse. Each two-coordinate true perturbing Hessian on the common complex strip has norm ≤ε for the literal model. Each free coordinate participates n_i times if pure (at most four if selected); by weighted Cauchy–Schwarz the full normalized perturbation W⁻¹D²gW⁻¹ has norm ≤4ε. This argument also applies to complex bilinear Hessians using absolute values of their two test vectors. All that matters is the established uniform small ε, not the size of a long iterated classical derivative.

Keep the exact native grid lift and Poisson summation in the original coordinates. For a modulation with real critical center u, whose existence/uniqueness follows from the contraction in variables Wq, take q=u+W⁻¹(t+i y(t)) in the radial contour proof, using the normalized Hessian for y. Since W⁻¹ is a coordinate contraction, the imaginary shift stays in every native strip, and the original Gaussian lattice windows give C^n exp(−a||u||₁+a√n ||t||₂). The change-of-variables determinant det W⁻¹≤1 incurs no loss. The normalized Hessian proof therefore gives each Poisson integral ≤C^(n+s) N^(−n/2)exp(−a||u||₁), where n=p+2ν≤2m≤N and s counts affected genuine factors. The grid Poisson prefactor is still N^n. To sum the centers use their **original** unit cubes. The row gradients there vary by ≤C n_i on pure labels and a fixed constant on selected endpoints, so the number of integer modulations per cube is ≤∏(2+C n_i) times C^(2ν) ≤C^O(f+D+ν), because the total *free pure* degree is O(f+D). Thus scaling does not create a dimension-dependent constant, or assert artificial analyticity of the torus image branches. The Fourier modulation from exceptional pure cumulants is allowed after their ℓ¹ Fourier expansion exactly as in the preceding theorem.

Restore the ordinary common path contractions on the remaining k−2ν paired variables, retaining all but O(D+f+d+ν) signed factors as genuine common edges. The joint rank is now additive: the net N exponent is
~~~
             (p+2ν)/2−m+(k−2ν)+b_mix = −E/2−ν ,
~~~
with b_mix the number of exceptional mixed blocks. This counts the union of affected original steps once. Common intact cycles and paths keep the substochastic bounds already proved, no factor per long common edge. The prefactor is C^O(1+E+f+d), aside from the explicit scalar singleton and mixed-pair tags and factorial cumulant weights. For k≤13 use the pure saddle alone for E>0, with at most 13! orderings; for E=0 broken use the elementary true-power exclusive-edge estimate at least once.

## Prepay the holes on the exclusive gaps they actually interrupt

Put |v_±1|≤c₀/m for a sufficiently small fixed c₀, keeping independent high tags on |v_d|=2^|d|. Merely choosing the f singleton slots before the two orders wastes half a power of m per singleton. Instead, if k≥1 root the two cyclic words at a distinguished matched ordinary pair. In the original labelled clock there are m² choices of its times, and exactly k rootings of each labelled match, hence m²/k. Delete all singletons first. In the shortened cycles choose the exceptional slots and their weighted partition at cost ≤(Cm)^D (times the ordinary exponential base), using binom(2m,D)D! jointly. The remaining cyclic-order arrangement with its root already fixed costs ≤2(Cm)^d, without another factor k. The root cost m²/k≤C^(1+D+f)m since m/k=1+(D+f)/(2k). The finitely many colored slot counts at a fixed f,D are absorbed in C^(1+D+f).

There are at most 2^d ways to specify which b eligible gaps in the chosen color really contain a singleton. Assign one compulsory singleton to each. In the two shortened rooted cycles there remain at most 2m−f gaps for freely distributing the remaining f−b singletons (stars and bars); the count is ≤binom(2m,f−b)≤(2m)^(f−b)/(f−b)!. This overcounts by allowing additional preloads on other eligible gaps; it is an upper bound on the number in the specified **exact** b group, not a change to that group's saddle estimate. Reading off original cyclic times from the chosen root and gap lengths restores the labelled partition. Thus the clock powers, including the scalar singleton weights, are bounded by C^(1+D+f+d) c₀^f m^(D+d−b) before the ranks. The surplus 2^d is harmless since d≤D/2+b+12ν with b≤f; choosing c₀ small makes the f-sum and its finite counting factors uniform. Ordinary mixed cumulants cost (1+c₀²/m²)^k=O(1). If k=0 choose the exceptional slots of the two rooted original clocks directly at cost (Cm)^D and keep the remaining prescription as singletons; no order count is required.

For E≥1, (3) bounds D+d−b≤(3/2)D+12ν≤(9/2)E+12ν. For k≤13 instead the d count is a fixed constant, so the same upper bound without ν suffices. Summing all diagrams with E≥L₀≥1 on that tagged polydisk consequently costs at most
~~~
          C m r^L₀,        r=(Cm)^(9/2)/√N ,                              (4)
~~~
where the ν-geometric denominator (Cm)^12/N and the E-geometric denominator r are both ≤1/2 after a fixed adjustment of the constants in the hypothesis. For k=0 this same E bound follows directly. Bounds on all four otherwise uncharged integers E,D,f,ν can be absorbed in exponential bases per rank and in the small c₀^f.

For (2) also include E=0 broken diagrams. If k≥14,ν≥1 the estimate from the genuine saddle costs Cm(Cm)^12/N. If ν=0, (3) gives d≤b. As a *second*, alternative contraction sum all internal singleton arcs to their true powers. A broken order has at least one exclusive gap of a genuine unitary power, and the unchanged six-outer-factor proof gains N^(-1/2). Its order/preload clock factor m^(d−b)≤1, giving Cm/√N. For k≤13 the count is bounded and the same one-edge bound works whenever broken. Thus, besides (4), the total E=0 nonbase error is ≤Cm[(Cm)^12/N+1/√N]. The whole dihedral base on this small disk has the preceding theorem's bound C m²ρ^m+C m²/N relative to m. Only in this last step are the true P and reverse gaps used.

## Recover the histogram, not a phase-averaged trace

Each histogram with nonlinear excess L≥1 has **zero coefficient** on every E<L diagram. By (4) and multivariable Cauchy its absolute subtotal is ≤C m(C'm)^q r^L · 2^(−Σ_(|d|≥2)|d|n_d), uniformly in the gain-specific dipole frequencies. The Euler product over the high tags is finite. To sum (1), group by L and by the two unit counts. In its region q≤3(L−1)/2, so m^q r^L≤m^(−3/2)(m^(3/2)r)^L. The O((L+1)²) unit choices and the fixed bases C'^q are bounded by an absolute exponential in L. Enlarge the constant in (Cm)^12/N≤1/2 so that the resulting L-series is geometric. Starting it at L=1 gives C m·m^(−3/2)·m^(3/2)r=C m r, as claimed. In particular at m=o(N^(1/12)) it is o(1) (indeed m^(11/2)/√N→0). Bounds on dipole-resolved subtotals follow from the same uniform Cauchy estimates and finite Parseval.

At fixed q≤q₀ the Cauchy cost is at most (C'm)^q₀ times the Euler constant. Inserting (4), the E=0 broken-order and base bounds gives O_(q₀)(m^(q₀+11/2)/√N + m^(q₀+13)/N + m^(q₀+2)ρ^m); for the term m²/N this is a harmless weaker upper bound. This proves (2). The proof resolves neither the genuinely unconstrained signed many-unit fluctuations nor their extension to Heisenberg times.
