# Independent analytic review: Explicit iterated-logarithmic growing-lag signed recurrence for native affine and vertex families

**Claim:** BGS-TRACE-1473.

Independent analytic audits of effective analytic propagation and approximate cylinder, cohomological jet determinants, common material-coordinate stationary expansion, tuplewise discrete differencing, partition and tower bookkeeping, and growing-memory recurrence costs, including independent adversarial audit requiring pairwise disjoint bin members on full memory. Scope retains fixed family and pattern budgets, not one independently marked family per lag. Root review distinguishes tower majorant from a practically implemented threshold.

For the literal map, a deliberately conservative elementary iterated-exponential majorant controls translated affine high blocks uniformly for lags at most H=floor(log iterated 200 times N), with norm O(exp(-H^3)) and weighted high restrictions O(exp(-c H^3)). At fixed budget of mark families and conjunction relations, varying positive lags up to H (bin members must be disjoint Boolean events on full memory), pure vertex and mixed complete signed recurrence unions at density H^{-eta}, 0<eta<1, equal scalar membership plus O(exp(-c m H^{-eta})); fixed tensor degree also holds. This is explicit but extremely slow and supplies neither near-Ehrenfest uniformity nor the full canonical statistic.

Analytic internal proof checks, not external refereeing, not a proof of BGS.

Formalization supplement: NativeRecurrenceUnionCombinatorics.lean establishes the finite label budgets and signed truncated inclusion–exclusion with explicit hypotheses, not the entire analytical estimate. Exact-head Lean CI must complete before merge.

Exact-head Lean CI for PR #494, commit 4de943fffbb369a12fea85954e0734a41ece07ae, job https://github.com/ChurilovMaksim/BGS/actions/runs/51913727276/job/160504904709, completed successfully. The three modules NativeTowerValuationSeparation, SlidingWeightStability, and NativeRecurrenceUnionCombinatorics built and printed eleven theorem axiom declarations; no sorryAx was reported for these lemmas. They remain partial finite proof kernels, not full formalizations.
