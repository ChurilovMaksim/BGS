# Exact complex composite-support fugacity and actual rare-mask norm obstruction (working note)

This records a direct attempted route to the large synchronous support remainder of the physical pair. It does NOT supply a new signed support deletion, and is not a criterion for the BGS limit. Use Q=U_N tensor conjugate U_N on the actual composite position alphabet of dimension L=N². Let P_{m,k} denote the literal signed synchronous support-k subtotal defined in source af044057… (natural alignment). Its fugacity polynomial is F_m(t)=sum_k t^k P_{m,k}, with F_m(1)=|p_m|².

## Exact full complex fugacity circle without a partition modulus

For |t|=q in (0,1], choose R>=3 fixed, and on the unit circle use the genuine probability density

f(θ)=(2π)^(-1)[1+2 Re sum_{n>=1} (t/q)R^(-n)e^(-inθ)].

Its integral is one and it is nonnegative because the absolute series is <=1/(R−1). Its nth positive Fourier moment is t/(q R^n). At each composite label a independently let W_a=0 with probability 1−q, and otherwise W_a=R exp(iθ_a) with this density. Then E W_a^n=t for every integer n>=1, E W_a^0=1. These are auxiliary integration variables giving an EXACT polynomial identity, not additional physical randomness or a claim about a new ensemble. Expanding the rooted trace yields

\[
 F_m(t)=\mathbb E\operatorname{Tr}[(D_W Q)^m].\tag{F}
\]

Indeed the weight at each visited label is W_a to its chronological multiplicity, whose moment is t regardless of the positive multiplicity. A path with k distinct labels has weight t^k. Independence here is only in the auxiliary integration of the exact polynomial. Consequently on the entire complex circle |t|=q, if S={a:W_a≠0},

|F_m(t)| <= L R^m E ||Q_S||^m.

The nonzero trace eigenvalues of D_W Q coincide for this trace power with the masked block D_W[S] Q_S, so the bound is just finite trace and norm. Had the high moment of the random principal-compression norm been of order sqrt(q) times powers of log N for q=N^(−gamma), m~N, Cauchy extraction would have given exponential or superpolynomial suppression for every original synchronous support k<(1/2−epsilon)m. The following **actual obstruction** invalidates that norm input, even with exact physical U and regardless of its phase mixing.

## Actual coherent diagonal rare masks

The exact restriction of Q to the N composite diagonal labels (i,i) is P=|U|², doubly stochastic. For any s between 2 and N, uniform averaging over all physical subsets J of size s gives

E_J sum_{i,j∈J} P_ij = [s(s−1)/(N(N−1))](N−Tr P)+(s/N) Tr P >= s(s−1)/(N−1).

Hence some deterministic J has ||P[J,J]|| >= (s−1)/(N−1), by its quadratic form on the normalized all-ones vector (norm bound, no positivity of eigenvalues needed). The auxiliary Bernoulli composite mask S contains all those diagonal labels with probability q^s. Compression norm is monotone under enlarging a principal index set, so exactly

\[
 (\mathbb E||Q_S||^m)^{1/m}\ge q^{s/m}(s−1)/(N−1).\tag{N}
\]

For fixed gamma>0, q=N^(−gamma), m between aN,bN (a>0), choose s=floor(m/log(1/q)), eventually between 2 and N. Then q^{s/m}>=exp(−1) and the last bound is >=c/(log N). Thus no polynomial inverse-N high-moment principal norm bound can hold; in particular the desired sqrt(q) polylog estimate is false for the actual Q. This does not refute trace-specific estimates of (F), where the complex phases are still summed.

## Off-diagonal version by actual fixed even translation

The same obstruction persists on the stripe of composite labels (i,i+2), disjoint from the literal diagonal. Here is the elementary exact physical input needed. The bare M in the FM021 plane kernel convention is, up to common scalar, the finite chirp N^(-1/2) e_N(−8^(-1)(3i²−2ij+3j²)), with inverse 8 modulo odd N. Simultaneously translating both indices by d=2 changes the quadratic numerator by 4d(i+j+d), so its phase quotient is a product of two diagonal modulations at fixed integer frequency −d/2=−1, up to scalar. Let S_d be the simultaneous coordinate shift unitary in the appropriate sign convention; exact S_d M S_d* =D_1 M D_2 with these diagonal phases. For the actual K=e^(iN tau A_N), U=KM, the same covariance gives

S_d U S_d* = D_1 U D_2 +E_N, ||E_N||<= C tau,

because D_1* S_d is a Weyl translation with fixed integer displacement. Conjugating the finite Fourier-weyl generator by this fixed translation changes its coefficient of each mark only by the mod-N Weyl character exp(2π i omega/N), where the integer omega is fixed. Therefore ||A'_N−A_N||<= (2π/N) sum_marks |a_mark| |omega_mark|. Unitary Duhamel gives the bound C tau for the exponentiated kick. The actual finite mark list gives a fixed elementary C much less than 10^80, so one may use C tau<1/4; no small N tau approximation is asserted. If needed, take the simultaneous shift orientation which yields entries U_{i+d,j+d}; both signs are fixed integer marks and have the same bound.

On the stripe a_i=(i,i+d), its compression R has entries U_{ij} conjugate(U_{i+d,j+d}). Multiply its rows and columns by the phases D_1,D_2 to obtain R' with unitary diagonal twists of R. The total entrywise l¹ distance from P is bounded by ||U||_F ||E_N||_F<=C tau N. Consequently Re sum R'_ij>= (1−C tau) N; the absolute diagonal sum is O(1) from actual one-step entrywise flatness FM021, since |R'_ii|<=L_0²/N. The same uniform s-subset averaging yields

E_J Re sum_{i,j∈J}R'_ij >= (1−C tau)s(s−1)/(N−1)−O(s/N).

With s asymptotic to N/log N this supplies a deterministic J of norm ||R[J,J]||=||R'[J,J]||>=c s/N. The event that the random exterior mask contains this stripe subset has probability q^s and gives the same lower bound as (N). Thus deleting the literal composite diagonal cannot fix this norm approach. This is a singular-norm statement, not an eigenvalue or trace assertion; diagonal twists preserve the norm but NOT the trace or spectral radius. The missing signed information is precisely there.

## Exact cancellation that a successful trace estimate must preserve

For a uniform fixed-cardinality mask S of size j, define T_j=E Tr Q_S^m. Then

T_j=sum_{k<=j} [binom(j,k)/binom(L,k)] P_{m,k},
P_{m,k}=binom(L,k) sum_{j=0}^k (−1)^(k−j) binom(k,j) T_j.

The first identity is the exact probability to contain a prescribed k-set, and the second is binomial inversion. Thus every path supported on fewer than k labels cancels exactly in the kth difference, even if its compressed norm is large. The obstruction (N) shows why taking individual norms before this inversion loses the needed cancellation. Estimating the signed trace-dependent high finite differences of the actual mask expectation, or deriving cancellation of the stationary alias correlations on large support directly, remains open. This note offers no estimate of the giant subtotal or J2.
