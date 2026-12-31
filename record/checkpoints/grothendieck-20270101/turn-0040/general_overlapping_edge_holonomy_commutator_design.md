# General overlapping-edge unitary pulse commutator gap

Abstract finite Hilbert-space theorem for paired (correlated) physical gates on a cycle or graph with degree≥2, independent pulse DATES. No independence of two endpoints required. Application to actual k≥3 needs true cyclotomic pulse factorization and marginal traceful A-library/one-copy expander verified; k=2 graph has no two distinct overlapping edges and is NOT covered.

## 1. One shared vertex isolated by a commutator
Let physical H=C^N, normalized trace tr_N, HS norm on H with arbitrary Hilbert spectator. On k operator tapes R_i(V)=Ad(V) acting on tape i. A gate on edge {i,j} is R_i(A)⊗R_j(A') (possibly correlated). Another gate on distinct edge {i,l} is R_i(B)⊗R_l(B'), l≠j. Their group commutator is EXACTLY R_i([A,B])⊗I elsewhere, because factors on different tapes commute. No assumption on A',B'. Products along one fixed edge remain product of marginal physical products on its two shores.

Take distribution A with |tr_N A|≥a>0 on support and one-copy coercivity
    E_A ||(Ad A−I) X||² ≥ g ||X||²
on traceless HS, tensor-stable by expanding spectator. B independent A, linear one-copy design
    ||E_B Ad B−Π_scalar||_{2→2}≤δ.
For X on tape i and spectators, set D=B A* B*. Physical commutator C=[A,B]=A D. Exact
    A* (Ad C(X)−X) A · D = D X − A* X A D
where multiplication on tape i only; extend linearly with spectators. Taking B expectation, E D=tr_N(A*) I+E_err, ||E_err||op≤√N δ. Unitariy left/right multiplication preserves normalized HS including arbitrary spectator. Thus
    a ||Ad A* X−X|| ≤ (E_B ||Ad C X−X||²)^1/2 + 2√N δ ||X||.
For active traceless tape, integrate A and use scalar inequality (u+v)^2≤2u²+2v²:
    E_{A,B} ||Ad [A,B] X−X||² ≥ (a² g/2−4Nδ²)||X||².
In particular δ²≪a²g/N suffices. This uses only physical first design, not marginal second design.

## 2. Chronological lazy pulse product
At each date i independent random edge gate V_i (unitary on operator tapes), allow probability 1/2 identity; mean M_i=(I+E V_i)/2. Deterministic product backgrounds transported to a common start frame, preserving edges; marginal distributions may be conjugated differently at each date (trace/coercivity/design preserved). For unit X0 in a fixed scalar/traceless flag complement, X_i=M_i X_(i−1). Let loss D=1−||X_n||². At stage loss D_i=||X_(i−1)||²−||M_i X_(i−1)||²≥(1/4)E||V_i X_(i−1)−X_(i−1)||² (expand square and use convexity). Also ||X_i−X_(i−1)||²≤D_i. Hence ||X_(i−1)−X0||²≤nD and E||V_i X0−X0||²≤C n D all stages. For word W of ≤n independent such unitary gates from a SINGLE edge (transported start frame, not necessarily adjacent chronological locations), unitary telescope E||W X0−X0||²≤n Σ E individual ≤C n³ D. For independent A-edge gate and B-word on other edge sharing target vertex i, commutator defect ≤C n³D by four-factor unitary telescope (inverse defect on X0 equal forward). The B-word physical marginal first design error multiplies, because each unitarily conjugated factor fixes scalar and contracts traceless; use either mean nonlazy broad B marginal with gap or lazy version. Marginal independence across B dates suffices, endpoint correlation irrelevant.
If for EACH physical vertex there exist two distinct overlapping edges with traceful A gap on that vertex and sufficiently many broad B dates on the neighboring edge, then every non-scalar flag has an active vertex and
    D≥c a² g/n³
provided B-word δ small. Scalar lines reduce every gate and deterministic background. Iterating superblocks of n dates with same uniform lower bound gives exp(−c number_of_blocks a²g/n³) nonscalar operator contraction. Any fixed seam unitary trace on N^{2k} operator space has error ≤N^{2k} times this contraction. If seam is cyclic tensor swap, all-scalar contribution 1. Does not require graph-wide higher design or anti-root opposite-loop independence. k=2 with only one edge cannot isolate one shore and remains different.

## Actual-application boundary
For genuine cyclotomic root ensembles, use exact periodic Green local surgery with +b and −b jumps in adjacent folded shores. Condition on original background root; independent dates with disjoint O(log^B N) windows, actual transport to common frame preserves edge support. Need one-copy broad actual expander (known) and traceful routed finite holonomy library with polynomial-log gap (verify exact antecedent). Large winding radii exp(O(log³N)) and actual finite relative A-library §35.1 require J≥log⁴N (the stated antecedent window), valid h~N and fixed k. Then n=O(k logN) dates/superblock, physical time O(k log⁵N), g∼log^-9, a fixed, δ≤N^-3, total conditional decay exp(−c h/(k⁴ log^17N)). Simple tail replacement gives superpoly additive error; the multiscale expansion in the companion cyclotomic surgery note is needed for same exponent of actual mean. This would independently recover k≥3 proper-period deletion at canonical scale by a general algebraic mechanism. Existing project already has k≥3 scoped signed deletion via other native arguments; distinguish new proof and general principle from new BGS closure. Half k=2 is untouched.
