# The exact finite cut scalar for full adaptive microscopic spectral repair

Combine the all-input divergent-rank repair characterization (§6 of f1ddc8ee) and the independently audited convex-cut formula (root c174b032). For arbitrary deterministic N-point spectra, with every r_N->infty, define E_K(r_N) as the exact maximum over cyclic-bin subsets S of n(S)-K|S|-r_N c(S), K integer ≥1, zero for K>=N. Then one actual adaptive rank-≤r_N perturbation with common-origin weak Sine2 and local squared UI exists **if and only if**
\[
  \frac{2}{N}\sum_{K=1}^{N-1} E_K(r_N)\longrightarrow 0.
\]
It then also has canonical V->8/3, and determinant can be preserved with no extra rank budget asymptotically. This is a scalar involving exact finite network cuts and no input weak-law hypothesis. No implication for the unchanged native matrix or equivalence with just the sign-changing canonical scalar is asserted.

## Proof of scalar equivalence
Let y* minimize the feasible continuous circular-buffer square of §2 of f1ddc8ee, so 0≤y*_i≤A_i and mean y*=1. If average (A−1)^2→0, then positive excess of y*−1 tends to zero in L²; its negative excess is bounded by 1 and has the same L¹ mean. Hence y*−1→0 in L².

Turn this into an integer solution close to 1 without paying a possible uncontrolled rounding error: choose a common auxiliary θ uniformly in [0,1), and round the optimal flow d_i to D_i=floor(d_i+θ). For every θ these integers stay in [0,r] because r is an integer; y*_i=n_i+d_{i-1}-d_i≥0 implies Y_i=n_i+D_{i-1}-D_i≥0 by the monotone floor inequality with integer n_i. Each random Y_i is either floor(y*_i) or ceil(y*_i), because floor(a+θ)-floor(b+θ) belongs to {floor(a-b),ceil(a-b)}. Its mean is exactly y*_i, since E floor(d+θ)=d. Its variance is the fractional part of y*_i times one minus that part, hence ≤|y*_i−1| (when y* in [0,2] check the adjacent integer; outside use variance≤1/4). Consequently
\[
  E_\theta\frac1N\sum_i(Y_i-1)^2
    \le \frac1N\sum_i[(y_i^*-1)^2+|y_i^*-1|]\longrightarrow0.
\]
Choose one deterministic θ attaining no larger cost. The rounded flow remains actual rank-realizable via the same monotone within-bin edits and cyclic rank surgery. Conversely, for any feasible integer Y, A−1≤M(Y−1)_+ from the interval bound and uncentered cyclic maximal operator. Thus if its average (Y−1)^2 tends to zero, so does the overload scalar by the dimension-uniform L² maximal estimate. We have proved equivalence with the minimum feasible integer square deviation tending to zero.

For every nonnegative integer vector Y of mean 1, the number of zero entries is exactly Σ_i(Y_i−1)_+, since Σ(Y_i−1)=0. Thus
\[
 \sum_i(Y_i-1)^2=\sum_i(Y_i-1)_+^2+\sum_i(Y_i-1)_+
       =2\sum_{K=1}^{N-1}\sum_i(Y_i-K)_+.
\]
The independently audited convex majorization theorem c174b032 proves these hinge costs attain their minima simultaneously at one actual feasible profile, with exact finite values E_K. Hence the minimum square deviation is exactly 2Σ E_K. Now invoke all-input theorem f1ddc8ee §6 for divergent rank, which establishes the microscopic repair and optional determinant restoration. In contrast to arbitrary rank-bounded surgery, the equivalence concerns weak Sine2 together with square UI, not the bare weak law alone.

## Practical finite consequences
This scalar is nonnegative, computable by N−1 integral cyclic flow problems (or the same decreasingly minimal profile once). Zero occurs exactly when each cyclic interval I obeys n(I)−|I|≤r: such inequalities make every disconnected cut sum ≤0 at K=1 (each component interval costs r), while full-circle sum is zero; all subsequent E_K also vanish. Conversely any violated interval gives positive cut cost. All statements apply to every deterministic N, including atoms at seams and repeated labels.
