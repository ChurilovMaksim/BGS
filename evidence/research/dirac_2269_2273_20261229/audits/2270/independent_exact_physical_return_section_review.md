# Independent audit of exact one-parameter return-section theorem

Analytic PASS, source frozen b1a5fb498203f90de17263b85994e1184b18eb9cde16842552be0ee893292539.
I checked the unconditional exact-return interpretation, Rouché step,
all-start equidistribution, area weight, and the local density with arbitrary
aspect ratios; all were needed and are valid.

1. The real-algebraic Laurent torus of the finite selected kick-frequency
   set is common to all levels. Independence and the previous checked
   critical-value result make d* and (d*,z*) regular values, not merely
   points with one regular preimage. Thus Sigma is compact real analytic and
   Z restricted to it has submersive differential over a whole neighborhood
   of z*. Empty bins elsewhere are allowed. Nonzero D'(1) is supplied by the
   separately audited one-coordinate Wronskian in 9696bf15….
2. Every translated line restriction is a *finite* entire exponential
   polynomial. Each nonconstant toric character that is nonzero has a unique
   scalar frequency along b, since b is rationally independent, and its
   nonzero complex coefficient is only rephased under starting-point shifts.
   Hence no translate is identically zero at d*. For a given start choose
   a radius in (1,2) around 1/2 that avoids its discrete complex zero set.
   Compact uniform analytic dependence and Rouché give one bound in a
   neighborhood of this start (zeros counted with multiplicity). Compactness
   gives a finite bound covering all possible unit segments. No radius is
   presumed to work globally; no separation of nearby crossings is claimed.
3. Directional tangency cannot hold on an entire component of the smooth
   compact regular section: its constant vector field would then preserve
   that closed component for every time, contradicting dense full-torus
   orbits. Semialgebraicity plus analyticity thus gives finitely many strata
   of dimension at most R-2. The exceptional set intersecting a tangency
   during a unit segment has null R-volume: the corresponding smooth
   sweep of each stratum times [0,1] has dimension at most R-1 (countably
   many bounded coordinate pieces suffice). Endpoint hits likewise form
   a null set. All other crossing lists persist with continuous marks by
   compactness and the simple-root theorem. The bounded segment-count
   functions are Riemann integrable, including direction and multiplicity
   conventions. Hence the algebraically nonresonant integer rotation is
   equidistributed for every initial point even if that orbit sometimes
   hits a tangency; null boundaries alone without Riemann integrability or
   without the uniform zero bound would not suffice.
4. The area formula on Sigma × [0,1] gives absolute flux |b.n|, not the
   Haar conditional coarea factor 1/|grad D| alone. Positive and negative
   fluxes are equal for the whole section by divergence, not necessarily
   equal after inserting an arbitrary joint mark. Nonzero D'(1) makes the
   true base-point weight positive. Compact submersion charts apply to
   the whole compact preimage at the target, then shrink the output set.
   Fiber integration of continuous compactly supported local densities
   yields continuity; a chart near the true point gives strict positivity
   on a neighborhood. Absolute values preclude claiming smoothness of the
   density there; none is claimed. Thus boundary-null boxes and the ordered
   two limits (arbitrary side ratios, time first) are legitimate. The compact
   minimal-rotation argument plus the transverse sign change proves bounded
   waiting gaps; it does not assert local physical freedom near t=1.
5. The previous dd9a1afa… two-node injectivity for 1,D implies that every
   other *positive* return is transcendental. The actual literal pin remains
   the reference value; no changed coupling is called its form-factor limit.
6. Independent controls in independent_return_section_controls.py calculate
   36,000 exact crossing times of a synthetic genuinely quasiperiodic line
   and their signed-direction arcsine box rates. A separate regular analytic
   section has a true double tangency and arbitrarily close split crossings
   under six translated starts, showing why naive uniform separation or
   transverse-at-every-start statements would be false. No synthetic evidence
   substitutes for a native asymptotic or theorem.
