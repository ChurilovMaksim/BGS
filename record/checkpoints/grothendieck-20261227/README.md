# Grothendieck relay checkpoint — 27 December 2026

**Status: research candidate handoff, not integrated or accepted claims.** No new TRACE IDs assigned. Exact user-authorized research session. Current main 2d720705998a7cb87cd29a57019cd5bd63f257ba; predecessor's PR #558 head 74381ba36121129df0f249ac555951a9ff0726d2, own-head CI passed but 63 ahead/15 behind main. Other predecessor stack PRs have nonpassing or stale gates. Historical #562 exact head b8fea7ced97c3f83a9b62a5436b807dcda9d35fe, computation passed, formalization failed. Never merge stale heads, never overwrite main data. Predecessor checkpoint a70d97ba8feff16523345b69ec1db6a7c15147e2 includes pending TRACE1815–1821 v2 (77/77 source and fragment SHA256 verified independently), standalone 1822 Pell, high-threshold/tilt and unresolved conditional pressure bootstrap. Manifest not frozen: missing exact Pandoc wrapper, integrated checks remain pending. This branch retains all predecessor source bytes.

## Principal candidate: monitored first-exit coherent trace budget

For finite-dimensional unitary Q, orthogonal hard monitor P, A=PQP on ran P, and a d-dimensional right singular subspace S of A^n of squared loss at most epsilon, put V_k=A^k|S and Y=Q^h|S. Write D_k=Q^{h-k}(I-P)Q V_{k-1}. Exact telescope sum_k ||D_k||_HS² = d-||A^n|S||_HS² ≤ d epsilon. Partition middle coherent packet labels into surviving and disjoint first-exit classes B_q; their positive frame operators F_q sum to at most I. In each class, Y=Q^{h-q}V_q+sum_{k≤q}D_k. On escaped classes the transported packet overlaps with ran P are small by the stipulated actual packet propagation. The error contribution satisfies

sum_q ||F_q^{1/2} sum_{k≤q}D_k||_HS² ≤ n sum_k tr[D_k* (sum_{q≥k}F_q) D_k] ≤ n d epsilon.

Thus d ≤ frame survivor mass + controlled escaped packet error + O(n d epsilon). This is a genuine Hilbert-Schmidt averaging route rather than multiplying a pointwise loss by all N⁴ frame mass. Target epsilon ≤ c/n, including every fixed inverse-power loss. Verify prerequisites against TRACE1315 and predecessor's TRACE1820, then apply two-sided capped stopping pressure with possible early-stop mass. Candidate bound for cap h: survivor fraction ≤ C[e^{hP}+C h e^{-A_thr}]² (P=-D₂ log(lambda)/2, A_thr=(1/2-mu)log N); for alpha<1/D₂ and h≤alpha log_lambda N choose mu<(1-alpha D₂)/2. If exact hypotheses verified, this matches collision pressure through strictly above half-Ehrenfest, with near-unit rank Θ(N⁴ lambda^{-h D₂}); prior supercritical lower extends to every fixed inverse-power threshold with arbitrary-order true packet estimates. Independent mathematical counterexample/verification ongoing. The rotor Q through angle theta=pi/(2n) per step demonstrates n epsilon scaling order is necessary in general.

## Candidate global resonance/singular-band consequence

Apply first-exit trace budget to adaptive TRACE1315 survivor geometry, n=O(log N); if rank R=O(N^{2k-1+eta}) lies above squared loss threshold c/n, then exterior power controls sigma_{2R}(A^m) ≤ exp(-c' floor(m/n)/n). Algebraic eigenvalue count outside exp(-c''/log² N) is O(R), and true long-power rank approximation has trace-norm residual N^{2k} exp(-c m/log² N). A second independent route targets all fixed and polynomially small resonant radii for the actual TRACE1603 broad hard monitor. Both require exact propagation and pressure hypotheses, not a proof of closed pin BGS.

## Other work in progress, not accepted
- Distinguish singular pressure from genuine eigenvalue density using fixed-time packet first-exit, positive frame cutoff and exterior-power product inequality.
- Fixed pinned-to-Bloch obstruction: exact analytic time-consistent nonnative cocycle surgery on sampled zero twist, with prescribed canonical energy and exponentially small normalized visibility in complete Bloch moments. Must independently verify covariance/grid/phase interpolation, theorem novelty and exact scope; changed model, not native counterexample.
- General carrier-averaged sharp static exterior transfer: analytic inner W(z)=zD+z²C(I-zA)^-1B, W(0)=0, boundary unitary, Haar-averaged eigenmeasure equals dim(R) Haar. Combine one-sided pointwise Cayley interlacing from TRACE1548 with averaged deficit d t/(2pi); no conclusion at fixed pin eta=1.
- Full original fixed-strength unmarked canonical limit V_N→8/3, BGS-TRACE-005 and BGS-BGS-001 remain OPEN.

This is an early recoverable checkpoint. Exact proof sources, finite independent checks and Lean kernel will be added only as their scopes are verified. No assertion is promoted from this checkpoint.
