# Optional strengthening of the explicit growing Schmidt corridor by norm drift on periodic moduli

**Separate prospective refinement only**; retain reviewed 1814 companion `native-quadratic-shadowed-schmidt-delocalization.md` SHA256 `93abb4099f7fde9fda4f6958b3a11186a1a8a052faac0dec49c2f1d85e11566b` unchanged. The actual scalar/one-copy gap, normalized primitive trace bounds, exact model cycles, and error constants of that proof are inherited in precisely its stated scope. We sharpen the exponential factor from λ^-3K to λ^-2K, without a √K prefactor loss, using the fixed expanding torus map and elementary temporal norm drift of the two (traceless) moduli. No source/registry adoption without independent audit.

## Statement

With the companion's notation and hypotheses (literal N=41^n, actual fixed τ=10^-80, K≥1 bound on dimension of a nonzero traceless subspace, η actual forward joint leakage), there exist absolute fixed c,κ>0 such that uniformly all K,N large,

  η + N^-κ/2 ≥ c K^-3 λ^-2K / log N.                            (1)

In particular η≥c' K^-3 λ^-2K/log N uniformly K≤κ log N/(8 logλ), after decreasing c and for all large N. For an arbitrary spectator tested vector with exact extracted effective rank K=ceil(4/||sqrtρ||_op²), the same proof yields

  K^{3/2}D+N^-κ/2 ≥ c K^-3 λ^-2K/log N.                         (2)

The earlier consequence at fixed positive traceless weight remains (maximal reduced eigenvalue→0 when D=o(log N^-1); O(1/log N) when inverse-power D). The explicit stronger growth corridor and lower bound do not establish any arbitrary-rank joint gap or eliminate diffuse pure near-modes.

## Proof

Only the final modulus test in §§4–5 of the exact preceding source is modified. Its stabilization yields, on a chosen nonempty model character block and true period p≤K, unit traceless physical F_j, `F_{j+p}=ξF_j` with unit ξ; `||Q F_j-F_{j+1}||≤δ`, both primitive anchors phased at actual periodic character y_j=L^j y, and all required fixed original anchors similarly phased with O(δ). The bound is

  δ = C K³ λ^{2K}(η+N^-κ/2),

and if any prior stabilization/smallness condition fails, δ exceeds a fixed constant (increase C), which is already stronger than the lower bound asserted below. Thus assume stabilization succeeded. Zero character gives δ≥c/log N by ordinary one-copy phase-uniform gap, stronger than needed. Otherwise every y_j is nonzero and the orbit is exact cyclic for all signed j.

**Informative definite phase somewhere in the cycle.** Fix radius r*=1/20 in physical torus sup norm with ||L||∞=7 and (1+||L||∞)r*<1. If all exact y_j for j∈Z satisfy ||y_j||_{T,∞}≤r*, take centered real lifts w_j inside that ball. Then w_{j+1}−Lw_j∈Z² has sup norm ≤8r*<1, hence is zero. A two-sided bounded orbit of real hyperbolic L must be zero (in stable/unstable eigencoordinates forward and backward respectively). Thus a nonzero periodic orbit has a date j* with ||y_j*||_{T,∞}>r*, so one of the two primitive coordinate phases α=e(e_i·y_j*) satisfies |1−α|≥2 sin(πr*)>0, uniformly p,K. No periodic denominator cost at that date.

**No √p penalty at the informative date.** Set Y_j=(I−P_sc)|F_j|, Y'_j=(I−P_sc)|F_j*|. Both periodic, and the actual HS modulus Lipschitz bound gives `||QY_j−Y_{j+1}||+||QY'_j−Y'_{j+1}||≤Cδ` after removing scalar temporal phases. Their original unphased anchor residuals are ≤Cδ as in the preceding source. Cyclic DFT and the fixed actual phase-uniform one-copy joint gap give its exact inequality (6):

  (1/p) Σ_j (||Y_j||²+||Y'_j||²) ≤ C (log N)²δ².

Choose a date j0 with the sum of squares no greater than the average. Since Q is unitary, each successive norm difference is at most its temporal residual, i.e. `| ||Y_{j+1}||−||Y_j|| |≤Cδ`, likewise prime. Telescope along at most p≤K forward cycle steps from j0 to j*. Hence

  ||Y_j*||+||Y'_j*|| ≤ C(log N+K)δ.

This controls the **specific informative** date, though it need not minimize the modulus defect. Both positive moduli have HS norm one. Put G=F_{j_*}, the physical matrix evaluated at the informative date. Positive Pythagoras and Schatten Hölder as in the exact preceding proof imply

  ||G*G−I/N||_1 + ||GG*−I/N||_1 ≤ C(log N+K)δ,

where * denotes the matrix adjoint. For actual W corresponding to that primitive phase, exact cyclic trace identity yields

  |1−α| |tr_N W| ≤ C(log N+K)δ,

because true phased anchor defect on G≤δ and actual normalized primitive trace has fixed nonzero lower bound. Thus δ≥c/(log N+K), with c independent of K. This also follows in the zero-character and failed-smallness branches.

Substitute upper δ to get `η+N^-κ/2≥c K^-3 λ^-2K/(log N+K)`. When K≤κ log N/(4 logλ), denominator ≤C log N, giving (1) with smaller c. Otherwise λ^-2K≤N^-κ/2, so the displayed (1) is automatic from its inverse-power term (take c≤1 and log N≥1). To absorb that inverse-power term when K≤κ log N/(8 logλ), use RHS≥c K^-3 N^-κ/4/log N≫N^-κ/2. This proves first statement. The preceding source's exact arbitrary-spectator extraction uses leakage≤C K^{3/2}D, so gives (2) with the same changed constants. Fixed exact rank and traceless weight restrictions transfer identically. No change to word bounds, actual holonomy comparison, physical stabilizer or other proof section.

This sharpened numerical K dependence comes from discrete **norm drift** and one fixed-phase-separated visit of a nonzero periodic orbit (no lower bound on fraction of visits or uniform spacing over an orbit). It avoids choosing a date with both small moduli and primitive denominator-separated phase: the small-modulus date may differ from the informative one, and temporal transport costs O(Kδ), which is O(log N δ) in the nontrivial dimension regime. A diffuse all-rank spectrum remains uncovered. No new external mathematical theorem required.
