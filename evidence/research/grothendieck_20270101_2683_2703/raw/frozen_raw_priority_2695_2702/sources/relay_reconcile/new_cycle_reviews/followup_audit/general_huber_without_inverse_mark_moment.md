# Growing near-mark lists remove the negative inverse-moment hypothesis from conservative bead uniqueness

**General result; analytic extension of the two reviewed Palm–Huber proofs.** Let a stationary simple bead law have prescribed positive component density, canonical spatial PV, iid strictly positive mean-one weights of finite second moment and arbitrary independent finite real level distribution. Assume Var C_[0,L)≤C(1+L)^v for any fixed 0≤v<2−√2. Then at most one horizontally stationary invariant law in this class exists for the given mark/level distributions and density. No inverse moment of any fixed mark sum is needed. This extends `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md` (316dda73) together with the exact dyadic maximal and row-distance flux improvement `independent_rigid_bead_all_beta_audit_and_variance_exponent_extension.md` (3f275bae). The broader class strictly includes weight laws whose mass near zero is polynomial only in log(1/E), for which no finite sum need admit any negative-power moment. The at-most-one statement does not assert existence for arbitrary weight laws. Combined with automatic rigidity and automatic canonical PV, it gives at-most-one stationary invariant law of each prescribed density for arbitrary marks satisfying the automatic rigidity theorem's finite fourth and squared negative-log assumptions, and exact Sine_beta uniqueness for Gamma weights.

## Proof of only the changed step

All preceding density, Palm, spatial PV, Feller joining, conservative root derivative and column substochasticity arguments are identical. In particular for every fixed 2<p<3−v the established moderate/far Palm tails yield uniform E|x_j−j|^p≤C_p (2+j)^(p+v−2); same for negative indices and differences of arrays. Fixed-spanned upper tail P(x_j>R)≤C j R^(v−3) for R≥4j. The dyadic maximal lemma from horizontal extension gives E[max_{j∈[R,2R]}|d_j−d_0|^p]≤C R (not the crude union bound), and analogous negative blocks.

For each large dyadic R, replace the fixed near mark list by k=k_R=ceil(C_0 log R) adjacent nonnegative labels 0,…,k−1, with k<R/2. Strict positivity guarantees there exist a,b>0 with P(E≥a)≥b. Binomial exponential lower-tail bound therefore gives

    P(Σ_{0≤j<k} E_j < ab k/2)≤exp(−c_b k)≤R^(-A)

for any preselected fixed A by choosing C_0 sufficiently large. This needs only iid fresh marks, no negative moment or assumption about the old arrays. Let G=max(x_k,tilde x_k), and include in the bad event the previous distant-pole failures x_R<R/2 or tilde x_R<R/2, plus G>R/4 and the new near-mark lower-tail event. The Palm estimates are uniform in k and yield

    P(bad) ≤ C R^(v−2) + C k R^(v−3) + R^(-A) = O(R^(v−2))

for large R≥16k, absorbing finitely many smaller blocks. For every fixed 2q<3−v, the same integrated Palm bound (or p-th moment interpolation for p>2q) gives E G^(2q)≤C k^(2q). Thus the growth of the near span is only logarithmic. On the good event, every interpolation root y_0(t) lies between 0 and G and near old poles x_j(t), 0≤j<k, lie in [0,G]. In the exact derivative row denominator their contribution is ≥c k/G². For far labels j∈[R,2R), denominator distances ≥R/4. The mass of a dyadic block of integrated kernel therefore obeys

    B_R≤min(1,(C/R)(G²/k)·(R^-1 Σ_{R≤j<2R} E_j)).

Far weight list is independent of the arrays and disjoint from the near list; no conditioning on its success is needed for the following expectation upper bound. Jensen and finite second mark moment give uniformly bounded qth moment of far average for q≤2. On bad event B_R≤1. Therefore for 1<q<(3−v)/2, also q<2−v, and any fixed t≥q,

    E B_R ≤ C k/R + C R^(v−2),
    E B_R^t ≤ C(k/R)^q + C R^(v−2) ≤ C(log R/R)^q.

Use the same near list for negative far blocks. In the previous horizontal argument take p' = p/(p−1), >q, and get by Hölder

    E Σ_{j∈block} K_ij |d_j−d_i| ≤ C (log R)^(q/p') R^{−η},
    ||B_R||_2 ≤ C(log R/R)^(q/2),
    η=q−(q+1)/p.

Sum over dyadic far blocks using geometric decay (η>0). The complete first absolute weighted displacement row remains integrable. The stronger row-distance average Huber flux from horizontal proof now costs only polylog factors in R. Its old strict region v/2<m<min(η,q/4) remains sufficient. For every 0≤v<2−√2 the previous explicit feasible p,q,m choices have strict margins, and q≤5/4 there can still be used without requiring the inverse-5/4 hypothesis. Thus flux tends to zero, local strict Jensen forces all gap increments identical, and Palm inversion proves uniqueness exactly as before.

In the weaker original v=1/16 proof one can alternatively use the old crude union bound and same polylog adjustments; the sharper dyadic lemma avoids loss of the improved exponent. At v=0 interpreted as bounded count variance, or at logarithmic variance choose arbitrarily small positive v (e.g. 1/16), all margins are immediate. For finite fourth and squared negative log marks, automatic log-variance uses the separate inverse-height dissipation theorem; no inverse mark moments are brought back. End.
