# True Hilbert–Schmidt half-clock survival bound and controlled signed insertion of the actual mixed holonomy walk

**Native scope.** Use the exact literal static broad aperture, scalar/traceless flags removed, N=41^n, Q=Ad U, U₂=Q⊗Q, K=P U₂P, and the actual tape swap S. The static center is genuinely zero by TRACE1974. Let E_l=Ad H_l⊗Ad H_{−l} be the true scalar-free mixed holonomies, and A their uniform mean over the nearcritical polynomial box of `native_static_half_clock_spectral_minimum_and_rank_bound.md` (SHA551c8cf6). Let ||·||_F denote the ordinary unnormalized Frobenius norm on the two-tape Hilbert space, and (B=(I+\Re A)/2), with Re A=(A+A*)/2. Then B is a positive contraction. Both K and B commute with S, by the symmetry of the label box. The scalar ladders already prove || A||_F²≤C N^{2−c_*} for a fixed tiny c_*>0. For every fixed positive compact band of half-clocks h/N we now prove

\[
 \boxed{\|K^h\|_F^2+\|(K^*)^h\|_F^2\le C N^{2-c_*},}\tag{1}
\]

reducing c_* if necessary to <1/2, and the uniform exact signed-trace insertion estimate

\[
 \boxed{\big|\operatorname{Tr}(S K^h)-\operatorname{Tr}(S B^m K^h)\big|
      \le C m N^{1-c_*}(1+\log N)^C,\quad m\in\mathbb N.}\tag{2}
\]

In particular arbitrary m≤N^{c_*/2} insertions of a true lazy reversible holonomy walk have o(N) error per clock. They therefore have o(1) total error at the original canonical N^-2 clock normalization, for every bounded compact weight including the literal tent-square. This uses all original aperture factors: no Schur spectral cutoff, pseudospectral bound, positive proxy or spectral ensemble substitution. Estimate (1) is a true singular-value survival bound, stronger than merely counting radial eigenvalues. We do not yet bound the signed inserted trace itself by o(N).

## 1. Squared true-trajectory defect in the full winding box

Write X_t=K^t X_0, with X_0 in ran P. For t≥0, g_t=U₂ X_t−X_{t+1} is the orthogonal loss (I−P)U₂X_t, hence

\[
 \sum_{t=0}^{H-1}\|g_t\|^2=\|X_0\|^2-\|X_H\|^2=:D. \tag{3}
\]

Take H comparable to N with any fixed positive lower and upper proportions. The frozen exact-log recurrence source `native_exact_noncommutative_log_hyperbolic_survival.md` equation (2), after scaling arbitrary X_0 to unit norm, gives the squared summed defect at both fixed axes ≤C[D+H(λ^{-2J}+ε_N²+N^{-2b})\|X_0\|²], on dates J≤t≤H−J. Choose J=C_0 log N sufficiently large; ε_N=O(log²N N^{-b_*}), b_*,b>.99, so the second bracket is o(1). The finite alphabet of bounded digits is obtained by the fixed-word fast multiplication, all scalar phases one at this center. It increases the same estimate by a fixed constant and a harmless H ε_N²\|X_0\|². The fixed negative inverse/true negative comparison costs the same.

The moving-trajectory version (11) of `native_one_sided_boosted_digit_library_access.md` SHA74d30afc then applies without any Floquet hypothesis. For the actual polynomial label box, M,J'≤C log N are the maximum digit height and common initial boost. Indeed compare X_t and U₂^jX_{t-j} by the residual telescope with squared bound |j|Σ_{s between t,t-j}\|g_s\|², use the fixed digit at t-j and the true E_{L^jd} comparison, and sum over j and over central t. At each j each loss appears at most |j| times; product telescoping on one fixed input costs at most M+1 in the squared Cauchy sum. Undo the common boost by the same residual comparison, allowing further O(log N) endpoint removal. Thus there is an interval I contained in [0,H], excluding at most C log N endpoints, such that uniformly every l in the full box

\[
 \sum_{t\in I}\|(E_l-I)X_t\|^2\le C(1+\log N)^C[D+o(1)\|X_0\|^2]. \tag{4}
\]

The small term is uniform in the trajectory (it is H times the squared finite algebra and cutoff discrepancies), as are the polynomial log powers. One can shrink I by any fixed proportional margins without changing the estimate. The same proof holds for the reverse trajectory X_t=(K*)^t X_0, since K*=P U₂*P. Its exact loss is (I−P)U₂*X_t, the fixed-axis separation is unchanged on ran P, and the hyperbolic recurrence over a reversed clock is the same Green estimate with stable and unstable exchanged. In applying the one-sided word decomposition to this reverse trajectory, use both signed time telescopes to access U₂^j and U₂^{−j}; each past or future index lies in the enlarged interior. No reversal of the order of the actual negative digit factors is made.

## 2. Frobenius survival iteration, using a long block rather than spectral conditioning

Put C_B=I−B≥0. For each x,

\[
 \langle C_Bx,x\rangle={1\over4}\mathbb E_l\|(E_l-I)x\|^2 . \tag{5}
\]

Also ||(I−A)x||²≤E_l||(E_l-I)x||² by Jensen. For any start time a≥0, apply (4) to the trajectories started at X_0=K^a e_i for an orthonormal basis e_i of ran P, and sum. From (3) and contraction, the sum of their D's is at most || K^a||_F². This gives on every proportional N-length block

\[
 \sum_{t\in I}\|(I-A)K^{a+t}\|_F^2+\sum_{t\in I}\|C_B^{1/2}K^{a+t}\|_F^2
 \le C(1+\log N)^C \|K^a\|_F^2. \tag{6}
\]

The same with K* in place of K holds by the last part of §1. We regard the operators on the full all-traceless Hilbert space, extended as zero off ran P when taking K^a (a=0 means the identity on ran P). The holonomy A need not preserve ran P; (6) is in the full physical Hilbert space, and || A K^{a+t}||_F≤|| A||_F since K is a contraction. This last estimate uses neither A preserving P nor normality of K.

For b=a+H and every t∈I, contraction gives || K^b||_F²≤|| K^{a+t}||_F²≤2|| A K^{a+t}||_F²+2||(I−A)K^{a+t}||_F². Average over |I|≥cN and use (6):

\[
 \|K^b\|_F^2\le 2\|A\|_F^2+C N^{-1}(1+\log N)^C \|K^a\|_F^2. \tag{7}
\]

Partition any h in the given positive band into three consecutive blocks of comparable lengths ≥cN (integer roundings harmless), starting from || K^0||_F²≤N^4. Iterate (7) three times, using the actual high-moment bound || A||_F²≤C N^{2−c_*} from (7),(8) of SHA551c8cf6. The remainder is O(N (1+log N)^C), which is dominated by N^{2−c_*} for c_*<1/2. This proves (1), including the analogous reverse estimate. In particular it bounds the number of singular values of K^h exceeding a fixed positive threshold by O(N^{2−c_*}); there is no implication of a uniformly small largest singular value.

## 3. Exact signed insertion with quadratic rather than linear defect

For h in the stated band choose a central interval I_h with h/3≤t≤2h/3, and a starting a≈h/8. Every t and h−t in I_h lie inside a proportional block after a, with O(log N) endpoint losses avoided. Equations (6),(1), in the forward and reverse directions, give

\[
 {1\over |I_h|}\sum_{t\in I_h}\big(\|C_B^{1/2}K^t\|_F^2+
      \|(K^{h-t}) C_B^{1/2}\|_F^2\big)\le C N^{1-c_*}(1+\log N)^C. \tag{8}
\]

For the second term take adjoints and apply (6) to K*. Choose a t with the sum at most its average. Cyclicity of the finite trace and S K=K S give

\[
 |\operatorname{Tr}(S K^h)-\operatorname{Tr}(S B K^h)|
 =|\operatorname{Tr}(S K^{h-t} C_B K^t)|
 \le\|K^{h-t}C_B^{1/2}\|_F\|C_B^{1/2}K^t\|_F. \tag{9}
\]

The last step is Hilbert–Schmidt Cauchy–Schwarz and S unitary. By (8) this is O(N^{1−c_*}polylog), not the crude linear defect of a Schur diagonal approximation. Since B is a positive contraction, the spectral inequality 0≤I−B^m≤m(I−B) holds for every positive integer m. Replace C_B by I−B^m in (9), bounding each squared Frobenius product from (8) by m times its old value. This proves (2). In the primitive signed half-clock observable the previously established exponentially small improper/same-geometric subtraction is untouched; the estimate concerns the actual signed trace exactly as in TRACE1974. Summing over O(N) h gives the stated canonical signed insertion with arbitrary bounded compact clock weight. The exponent c_* may be minuscule but is fixed before N→∞, so N^{-c_*/2} dominates each fixed log power.

## 4. Remaining phase-sensitive evaluation

The inserted B^m is exactly the law of a lazy product of the true holonomy pair actions and their inverses: at each step take identity with probability 1/2 and E_l or E_l* with probability 1/4 each, l uniform. Thus (2) permits long native mixed holonomy averaging inside the complete signed clock trace at no asymptotic cost, not just insertion on an approximate eigenvector. The existing scalar moment lemma, however, only bounds linear terminal marks on a **single** H_l, and || A||_F² still has exponent above one. The two signs are correlated, and a true swap trace of a word in E_l contains the corresponding paired physical product, not independent traces. No signed trace bound o(N) follows from (1),(2) by triangle inequality. Likewise expanding the sharp difference aperture P in its Fourier characters introduces large signed ℓ¹ weights at each physical date; no probability normalization for that expansion has been proved. A new actual estimate of the signed inserted trace, or an equivalent simultaneous parity cancellation, is still needed. This is a genuine true trajectory and physical trace insertion theorem with explicit scope, not full BGS or J₂.
