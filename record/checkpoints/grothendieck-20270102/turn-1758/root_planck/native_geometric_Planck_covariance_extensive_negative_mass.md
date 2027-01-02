# Complete geometric Planck covariance: extensive negative mass, with the canonical scalar as one entry

**Candidate companion** to actual ordinary Planck Gram e6254c3e, exact two-root overlap 9f53eb51 and new same-geometric orbit baseline 9c91098d. The latter is a prerequisite requiring independent admission. Use actual literal/corrected rooted amplitudes β in the same authenticated terminal convention, m proportional to N, and the complete coherent Gaussian Fourier-weighted Weyl frame
    χ_k(x)=G_{N,k} F_{m,k}(x),    G_{N,0}=1,
where G_{N,k}=exp(−π|k|²/(2N)) up to the exact finite coherent alias phases/errors of c089dbcc and k runs over principal finite Weyl labels. Unit coherent phase gauge does not change any norm. Let l_k=Σ_x β_x χ_k(x). Define positive ordinary-root and same-geometric comparator matrices
    D_o = Σ_x |β_x|² χ(x)χ(x)*,
    D_g = Σ_{geometric orbit O} b_O b_O*,    b_O=Σ_{x∈O} β_x χ(x).
Here χ(x) is the entire weighted frame vector; β is invariant on a geometric cyclic orbit, but terminal χ is not. Full signed geometric-distinct covariance is R_g=l l*−D_g. Then
    ||D_o||op≤1+o(1),    Tr D_g=N+m+o(N),   D_g≤m D_o,
and hence
    Tr (R_g)_- ≥ N+o(N).                                (1)
At most one eigenvalue can be strictly positive. This is an extensive negative spectral mass bound for the actual **same-geometric-subtracted** signed covariance, not the ordinary diagonal. On the N=41^n tower it survives the native arithmetic radical removal in trace norm. The canonical unmarked target is exactly the k=0 entry of this covariance. Equation (1) does NOT fix that entry, its signed projection average, or the value of J₂.

## 1. Gaussian full Planck weighted ordinary Gram operator cap
Extend the proof of e6254c3e from bounded ξ=ε k (ε=N^-1/2) to the Gaussian on all ξ∈R²:
    a(x,ξ)=exp(−π|ξ|²/2) exp(−iπ ξ^T Q(x)ξ),
    A_ε e_k=a(x,ε k)e_k.
Q=sym(P_s J) is the true bounded C¹ stable tensor. The symbol is Schwartz in ξ with every fixed ξ derivative bounded in C¹(x) by a Gaussian times fixed polynomial: the nonlinear quadratic phase has unit real-slice modulus and Q and ∂_x Q are bounded. Fourier transform in ξ satisfies
    ∫_(R²) (1+|ℓ|) ||â(·,ℓ)||_{C¹}dℓ<∞
by fixed integration-by-parts estimates. Thus
    A_ε=∫ M_{â(·,ℓ)} T_{εℓ}dℓ
as a convergent operator-norm integral on periodic L². Exactly as in e6254c3e, commuting one translation through the product multiplier in A_ε*A_ε costs total O(ε) (the double weighted Fourier integral is finite). The zeroth product symbol is |a|²=e^-π|ξ|² independent of x, so its ordinary Fourier multiplier has norm one:
    A_ε*A_ε=exp(−π|ε D|²)+O_op(ε),   ||A_ε||²≤1+O(ε).
The same argument bounds every fixed Gaussian-polynomial synthesis a(x,ξ)ξ^ν uniformly. Only C¹ of Q in x is needed; no full smooth stable-foliation assertion.

Truncate the true finite coherent labels at |k|≤C sqrt(N log N), for a sufficiently large fixed C. The exact coherent Gaussian tails in c089dbcc and uniform bounded actual terminal ratio for all principal |k|=O(N) (TRACE1524 full macro terminal mark) give negligible tail synthesis by HS (weighted square sum ≤C N exp(−cC² log N)); choose C large enough. This tail estimate is on the POSITIVE ordinary-root Gram, not on the raw full signed two-root family. On retained labels the actual Planck differential correction expansion c089dbcc is valid uniformly (including growing √log N cut); its finitely many ε^j b_{jν,m}(X) ξ^ν synthesis terms are O(ε) in op by multiplying bounded root coefficients with the uniformly bounded Gaussian-polynomial synthesizers. The Gaussian absorbs the finite log-degree factors of the Taylor residual; the residue synthesis HS is o(1) from the proved Planck expansion error with tiny nonlinear chirp coefficient. Exact finite coherent Fourier alias corrections are exponentially small on this cutoff.

For the leading and each Gaussian-polynomial synthesis positive Gram, compare stability-weighted finite periodic measure to normalized area entrywise as in e6254c3e: fixed Hölder norms of retained marks at most poly(N), number O(N log N), and actual positive periodic equidistribution exponential in proportional m, so op error is o(1). Uniform relative squared-amplitude correction to literal coefficients is handled by Loewner multiplication (no dimension penalty). Multiplication by the bounded orbit-history correction coefficients is legitimate directly in the finite positive root L² measure, without assuming these coefficients form smooth physical symbols. Consequently the entire true D_o obeys the first cap.

## 2. Exact same-geometric covariance trace and positive comparison
Each actual orbit O has d(O)≤m labels. For any vector v in the mark space,
    |v*b_O|² ≤ d(O) Σ_{x∈O} |β_x|² |v*χ(x)|²
by ordinary Cauchy–Schwarz, so D_g≤m D_o as a positive operator. This holds for repeated primitive periods without approximating d(O) by m.

The same-geometric coherent-center energy computed in 9c91098d, prior to centering, is exactly Tr D_g/N² by finite center Fourier orthogonality (or the certified cutoff continuous-center equivalent). The new same-geometric baseline there gives
    Tr D_g/N² = 1/N+(m−1)/N²+o(1/N),
including all actual proper-period weights, hence Tr D_g=N+m+o(N). The first term is the true ordinary diagonal; the additional m term is the genuine same-orbit different-date Gaussian recurrence mass. The latter is essential and cannot be dropped as a primitive-repeat artifact.

Now rank-one positive addition of l l* to −D_g can remove at most the largest eigenvalue of D_g from negative mass. Thus
    Tr(R_g)_− ≥ Tr D_g−||D_g||op
                ≥ (N+m+o(N))−m(1+o(1)) = N+o(N),
since m=O(N). This proves (1).

## 3. Native radical and the exact still-unknown canonical direction
At k=0, χ_0=1 exactly. Cyclic amplitude invariance gives D_g(0,0)=Σ_x d(x)|β_x|²=m+o(m) by the maintained positive geometric diagonal. Thus R_g(0,0)=|p_m|²−m+o(m) in the true canonical convention. On N=41^n, remove the actual nonzero-geometry bare arithmetic radical of bd9a9561 before any rerooting: every excluded pair contributes a rank-one χ(y)χ(z)*, trace norm≤||χ(y)||·||χ(z)||≤CN, and the absolute radical pair bound is superpolynomially small for proportional m. Hence this entire geometric covariance changes by o(N^-A) in trace norm for each fixed A. Both negative mass lower and the unmarked canonical entry survive.

This is forced actual negative interference of order N in the *complete geometric* Planck frame. It is not a bound for one desired direction: the unique possible positive mode l can still dominate e_0 or any other projection. The preceding same-geometric trace and universal op cap do not establish its magnitude/alignment. Achieving the scalar J2 normalization still requires the actual global action correlations of distinct orbits, not just local chirp cancellation or a new PSD reduction.
