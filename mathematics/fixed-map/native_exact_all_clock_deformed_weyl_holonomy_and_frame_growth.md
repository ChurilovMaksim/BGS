# Exact all-clock deformed Weyl routing from center holonomies, and native frame growth

**Native scope.** The original fixed-symbol odd-n map U_n=e^(i n tau A_n) M_n at its literal tau=10^-80 admits an exact family of unitary deformed Weyl operators H_n(z), z∈Z², obeying H_n(Lz)=U_n H_n(z) U_n* at all integer clocks, with the ordinary physical half-phase and no arbitrary scalar in this covariance. For fixed lattice winding they are norm-close to ordinary Weyl by O(tau |z|) uniformly in n. Their principal scalar symbols form the characters of a continuous classical conjugacy, proved here by a convergent relative kick construction. Their normalized Hilbert--Schmidt character Gram cannot be a uniformly bounded replacement for Weyl Parseval: already on a sufficiently slowly polynomially growing lattice box |z|∞≤n^delta its operator norm grows at least a positive power, arising from an explicit actual hyperbolic fixed point with smaller multiplier than the bare cat. This is a true physical obstruction to directly using this routed family as an orthonormal frame. It is not a statement of unmarked Heisenberg-clock trace size or Sine₂/J₂.

## 1. Scalar-free lift and exact deck covariance

Use ordinary W_n(u,l) acting on vectors v(j) by e(u(j+l/2)/n) v(j+l mod n), e(t)=exp(2π i t). For integer label pairs k=(u,l), k'=(v,m), direct multiplication gives W_n(k)W_n(k')=e((v l-u m)/(2n)) W_n(k+k'), W_n(k)*=W_n(-k).

Let L=[[3,-4],[-2,3]], lambda=3+2 sqrt(2), and S=[[3,2],[4,3]]. The original bare ordinary covariance is M_n W_n(k) M_n*=W_n(Sk); this exact ordinary convention follows from the original odd comb or the even chirp/positive Fourier word in the cited fixed-difference echo source §3. Its scalar choice is immaterial in this conjugation, and no raw modular half phase is substituted. For an integer deck vector z=(a,b), put G_n(z)=W_n(-b,a). Then S(-b,a)=(-(Lz)_2,(Lz)_1), hence M_n G_n(z) M_n*=G_n(Lz) exactly.

For REAL x=(a,b) define the Hermitian matrix
A_n(x)=sum_(u,l) g_(u,l) e((u a+l b)/n) W_n(u,l)
and choose
U_n(x)=exp(i n tau A_n(Lx)) M_n.
Thus U_n(0) is precisely the physical U_n, not a phase-averaged or altered map. This is the scalar-free lift of the common center cocycle in the parallel fractional gauge of the exact joint-center factorization companion. For the proof no infinite quotient is needed: ordinary Weyl conjugation directly gives
G_n(z) A_n(x) G_n(z)*=A_n(x+z).
Indeed its character is exactly e((u a+l b)/n) for z=(a,b). The bare covariance then gives the exact DECK identity
U_n(x+z)=G_n(Lz) U_n(x) G_n(z)*.                         (1)
It has no omitted scalar: this follows from the displayed physical formula, not merely from projective bundle transition. All matrices here act on the same physical n-dimensional Hilbert space.

The finite original symbol has g_(-u,-l)=conj(g_(u,l)). The estimate |e(t)-1|≤2π|t| gives n||A_n(x)-A_n(0)||≤C |x|, uniformly every n and every real x (C depends only on the finite symbol). Duhamel between the two genuine unitary matrix exponentials gives
||U_n(x)-U_n(0)||≤C tau |x|.                            (2)
This is a norm bound independent of n; it does not assert ||U_n(0)-M_n||=O(tau), which would generally be false at large n.

## 2. Exact stable/unstable holonomies and all-clock routing

Write x=x_s+x'_u for the real hyperbolic stable/unstable decomposition under L. For s∈E^s and u∈E^u set
P_m(s)=U_n(L^(m-1)s)...U_n(s),
Q_m(u)=U_n(L^(-m)u)* ... U_n(L^(-1)u)*,
S_n(s)=lim_(m→∞) U_n(0)^(-m) P_m(s),
T_n(u)=lim_(m→∞) U_n(0)^m Q_m(u).
These limits converge in matrix operator norm, uniformly on bounded stable and unstable segments, and are unitary. In the first successive difference use P_(m+1)=U_n(L^m s)P_m; in the second use Q_(m+1)=U_n(L^(-m-1)u)*Q_m. Unitarity and (2) bound the increments by C tau lambda^-m |s| and C tau lambda^-m |u| respectively, allowing the harmless fixed eigenvector norm equivalence constants. Thus both convergence errors after m steps are at most C tau lambda^-m times the respective segment length, and ||S_n(s)-I||≤C tau |s|, ||T_n(u)-I||≤C tau |u|. Direct reindexing of the limits gives
S_n(Ls) U_n(s)=U_n(0) S_n(s),
T_n(Lu) U_n(u)=U_n(0) T_n(u).                           (3)
For the second identity, Q_m(Lu) U_n(u)=Q_(m-1)(u), including m=1, so multiplying by U_n(0)^m proves the formula.

Given any z∈Z² uniquely write z=s-u with s∈E^s, u∈E^u (minus sign on the unstable projection). The two real lifts differ by an integer deck. Define
H_n(z)=S_n(s) G_n(z) T_n(u)*.
Then H_n(z) is exactly unitary and
||H_n(z)-G_n(z)||≤C tau |z|.                            (4)
Equations (1) and (3) cancel the deck at the next date:
H_n(Lz)=U_n(0) S_n(s) U_n(s)* G_n(Lz) U_n(u) T_n(u)* U_n(0)*
        =U_n(0) H_n(z) U_n(0)*.                        (5)
The last equality uses U_n(s)=G_n(Lz)U_n(u)G_n(z)*. Since L is an integral automorphism, (5) holds at every positive or negative integer date by iteration. There is no linear-time Egorov approximation in (5), and no assumed commutation/product law among independent H_n(z).

## 3. Quantitative principal-character consistency

We provide details to distinguish this from a formal smooth-conjugacy assumption. In reflected phase coordinates y=(q,p) write g_*(y)=sum g_(u,l)e(uq-lp). Define Op_n(a) on smooth scalar torus functions by their ordinary Fourier coefficients in this reflected convention, replacing characters by W_n(u,l). Fourier sums converge in operator norm for sufficiently many derivatives. The product identity in §1 gives, for fixed sufficiently large r,
||Op_n(a)Op_n(b)-Op_n(ab)||≤C_r n^-1 ||a||_(C^r)||b||_(C^r).                 (6)
Indeed the phase difference is ≤C |k||k'|/n and the weighted Fourier l¹ sums are bounded by C^r in dimension two. The same calculation with the commutator and |sin t-t|≤C|t|³ gives
||i n[Op_n(g_*),Op_n(a)]-Op_n(Xa)||≤C_r n^-2 ||a||_(C^r),
where X=(-∂_p g_*,∂_q g_*)/(2π), the physical reflected smooth flow vector from the cited echo §2. Directly, the sign uses the reflected character e(uq-lp), yielding X on each Fourier pair. Integrating a time-dependent differentiable symbol a∘h_t along the actual unitary conjugation by e^(i n t A_n(0)) gives by Duhamel the fixed-time Egorov norm remainder O(n^-2 ||a||_(C^r)), allowing finitely more derivatives, uniformly |t|≤tau. The exact bare conjugation pulls back by L in these reflected coordinates. Consequently Ad(U_n(0)) has principal symbol pullback h=L∘h_tau. Iterating either direction with derivative growth bounded by C_r exp(C_r |j|) under this fixed smooth diffeomorphism gives the elementary uniform estimate
||Ad(U_n(0)^j) Op_n(a)-Op_n(a∘h^j)||≤C_r n^-1 exp(C_r |j|)||a||_(C^r).   (7)
We relaxed n^-2 to n^-1 and adjusted constants. This follows by telescoping the one-step norm estimates and using the chain rule for fixed derivative orders; inverse factors follow by applying the forward estimate to the inverse pulled-back symbol. No linear-clock use of (7) is made.

For real lifted center v=(v1,v2) let a_v(y)=v1∂_q g_*(y)-v2∂_p g_*(y). Finite Fourier Taylor gives
||n(A_n(v)-A_n(0))-Op_n(a_v)||≤C |v|²/n.
Define the exact relative kick K_n(v)=e^(i n tau A_n(v)) e^(-i n tau A_n(0)). Its principal unit phase is exp(i kappa(v;y)), where
kappa(v;y)=∫_0^tau a_v(h_t y) dt,
linear in v and smooth in y. For a uniform quantitative justification first set Z(t)=e^(-i n t A_n(0)) e^(i n t A_n(v)). Its derivative is i times the conjugate of n(A_n(v)-A_n(0)) by e^(-i n t A_n(0)), applied on the left of Z(t). By the expansion and fixed-time Egorov this coefficient differs from Op_n(a_v∘h_-t) by O(n^-1(1+|v|)^2). Compare Z(t) with Op_n(exp(i∫_0^t a_v∘h_-r dr)); the difference of derivatives after the exact generator is controlled by (6) and symbol derivative norms polynomial in 1+|v| of a fixed degree. Unitarity of the exact evolution integrates the residual. Conjugate the result by e^(i n tau A_n(0)) to obtain the asserted K_n symbol and
||K_n(v)-Op_n(exp(i kappa(v;·)))||≤C n^-1(1+|v|)^P                      (8)
for some fixed P,C and all real v. Here all derivative norms of unit phases are polynomial in |v| because the scalar exponent is real and linear in v, not exponential in v. This is an essential bound for growing center labels.

Since U_n(x)=K_n(Lx) U_n(0), expanding the finite holonomies in §2 gives their principal symbols
s_m(s;y)=exp(i sum_(j=1)^m kappa(L^j s;h^(-j)y)),
t_m(u;y)=exp(-i sum_(j=0)^(m-1) kappa(L^(-j)u;h^j y)).
For example S_(m+1) finite equals Ad(U_n(0)^(-m-1)) K_n(L^(m+1)s) times S_m finite. The backward finite T_(m+1) equals Ad(U_n(0)^m) K_n(L^-m u)* times T_m finite. These are exact product recurrences. The displayed sum phases follow from (6)–(8). For clarity the quantitative error is of the form
||S_(n,m)(s)-Op_n(s_m(s;·))|| + ||T_(n,m)(u)-Op_n(t_m(u;·))||
 ≤ C n^-1 (1+|s|+|u|)^P exp(Cm),                        (9)
with increased fixed P,C. To prove this bound, each phase summand has C^r norm ≤C_r(|s|+|u|) exp(C_r m) by stable/unstable contraction in the parameter and fixed-order chain rule under h^±j. The exponent sums have same bound; each unit phase, including every partial product, has C^r norm ≤C_r(1+|s|+|u|)^r exp(C_r m). At one induction step replace the exact left factor by its (7),(8) symbol; bound Op of the previous partial symbol by its l¹ Fourier norm; apply (6) to the product. The previously accumulated error is multiplied by a unitary, not by a growing product of symbol norms. Summing the m resulting errors is absorbed into exp(Cm) by increasing C. This proves (9) with fixed r,P and no unstated uniform-in-m symbolic calculus.

Both phase sums converge uniformly in y for any fixed s,u by the geometric contraction of L on its lines and the uniform bound |kappa(v;y)|≤C tau |v|. Their limits are continuous and linear in s,u before exponentiation, with tail ≤C tau lambda^-m (|s|+|u|). The ordinary deck W_n(-z2,z1) has scalar symbol e(-z2 q-z1 p)=e(z·F0(y)), F0(q,p)=(-p,-q). Let f_(z,m)(y)=s_m(s;y)e(z·F0(y)) conj(t_m(u;y)). Its limit has the form
f_z(y)=e(z·F(y)), F=F0+ continuous periodic real vector field of norm ≤C tau.  (10)
Indeed the two summed exponents are real and linear in s,u, the latter real linear projections of z. Combining (6),(9) with the actual uniform holonomy tail gives, for all |z|∞≤R and m≥1,
||H_n(z)-Op_n(f_(z,m))||≤C [R lambda^-m + n^-1 (1+R)^P exp(Cm)].      (11)
Use R≥1 and increase fixed constants. The C^r norms of the finite symbols and their pairwise products obey the same polynomial-exponential bounds as in (9). Because W_n(k) has normalized trace zero unless k∈nZ², and unit modulus scalar there, Fourier tails of C^r smooth symbols give |tr_n Op_n(a)-∫ a|≤C n^-1||a||_(C^r) with r fixed sufficiently large. Thus (6),(11), unitary H_n and |f_z|=1 give the **uniform Gram comparison**
max_(|z|∞,|w|∞≤R) |tr_n(H_n(z)*H_n(w))−∫ conj(f_z)f_w dy|
 ≤ C [R lambda^-m + n^-1 (1+R)^P exp(Cm)].              (12)
In this step, if multiplying the two approximate finite symbols, control their C^r norms by the previous polynomial-exponential bound; more simply first compare the exact H_n overlap with the finite symbols using normalized HS norms and their difference, then product trace via (6). The uniform tail in (10) replaces finite integrals by infinite ones. Increasing the fixed P,C covers both operations. No smallness beyond the RHS is assumed.

For fixed z, (5), (7) at one clock and (11) also prove f_(Lz)(y)=f_z(h(y)) pointwise. One may first approximate both limits by finite smooth f_(z,m) and f_(Lz,m), keeping m fixed as n→∞, use normalized HS comparison as above to bound the continuous L² difference, then send m→∞ using uniform tails; both limits are continuous. Taking the two basis labels yields F(h(y))=L^T F(y) modulo Z². The continuous map F is thus a semiconjugacy, uniformly close to F0. It is indeed a conjugacy: F0 is an integral torus isomorphism with F0 L=L^T F0; if F(y)=F(y') then every pair h^j y,h^j y' is close by O(tau) uniformly j, which implies equality by expansivity of the actual small hyperbolic perturbation. For an elementary expansivity verification choose the common radius smaller than 1/(4(1+||L||)) in a fixed adapted norm, so differences of close lifted orbits obey d_(j+1)=L d_j+v(h^j y)-v(h^j y') with v the small Lipschitz periodic correction, no lattice jump. The bounded two-sided Green inverse of d_(j+1)-L d_j has fixed norm (sum geometric stable/unstable series); its product with Lip(v) is <1 at literal tau, so d=0. The correction C tau in (10) is within this radius: it is bounded by the fixed symbol first derivative times the sum 2/(1−lambda^-1), with the fixed projection/coordinate norms, all plainly <10^6 for the displayed symbol and L. Surjectivity follows since F is homotopic to the invertible torus linear map F0 (nonzero degree). Only the semiconjugacy property is needed for the frame result below, so that conclusion does not depend on the homeomorphism step.

## 4. Explicit native fixed point and quantitative failure of a uniform Bessel frame

Let y*=(q,p)=(1/2,0) in the reflected phase coordinates. At this point both r(q) and r(q+1/2) vanish with first derivative zero. The cos(14πq) gradient vanishes too. Thus h_tau fixes y*, and L fixes it modulo Z². The mixed and pp second derivatives vanish at y*. Direct differentiation of the exact corrected original symbol, using cos alpha=-3/5 and the mandatory +1/2 shifted r, gives
∂_qq g_*(y*) = π² [196+8/10-(392)(3/5)/100] = 194.448 π² >0.
Here r''(1/2)=8π², r''(1)=392π², and the term r(q) sin(2πq)/100 has second derivative zero as both r and r' vanish and sin(π)=0. The reflected sign changes none of these q derivatives. The derivative of h_tau at y* is exactly the shear [[1,0],[a,1]], a=tau ∂_qq g_*(y*)/(2π)>0, since the linearized X has only that lower-left entry, is nilpotent, and the point is fixed along the flow. Therefore Dh(y*)=L [[1,0],[a,1]] has trace 6−4a strictly between 2 and 6, determinant one. Its unstable eigenvalue lambda_* satisfies 1<lambda_*<lambda. This is strict at the literal positive tau, not a floating numerical separation claim.

Write mu=F_*dy, a probability on the character torus. Choose any lambda_*<lambda'<lambda. Use an adapted fixed real norm diagonalizing Dh(y*) so both it and its inverse have norm lambda_*. Smoothness then gives a small neighborhood with Lipschitz bounds at most lambda' for h,h^-1 on sufficiently small balls. Every y within radius c(lambda')^-m of y* stays in a chosen small neighborhood for all |j|≤m by induction on these two Lipschitz bounds. Its Lebesgue area is ≥c (lambda')^-2m. By continuity of F and semiconjugacy, the images under all |j|≤m of L^T lie within a fixed small-radius ball of F(y*), fixed by L^T. Choose that radius less than 1/[4(1+||L^T||)] in a fixed norm, so the sequence of lifted differences has no lattice jump; the two-sided linear Bowen ball is contained in radius C lambda^-m by the stable/unstable decomposition (use +m for unstable, −m for stable). Consequently for all sufficiently large real R, choosing m with C lambda^-m≤c0/R and at most one extra clock, we obtain
mu(B(F(y*),c0/R))≥c R^-beta, beta=2log(lambda')/log(lambda)<2,          (13)
for any fixed small c0>0, adjusting c. This is an elementary native singular-mass lower bound from a single known fixed point. It does not rely on an entropy theorem or a conjectured random measure.

For integer R let B_R={z∈Z²: |z|∞≤R}. The normalized Hilbert--Schmidt Gram matrix of the exact physical unitaries H_n(z) is P_n(R)=[tr_n(H_n(z)* H_n(w))]_(z,w∈B_R). It is PSD. The limiting character Gram is P_mu(R)=[∫ e((w-z)·x)dmu(x)] with Fourier convention as in (10). Test it by the coefficient vector c_z= e(-z·F(y*))/(2R+1), whose squared Euclidean norm equals one. The resulting normalized two-dimensional Dirichlet polynomial has absolute value ≥c R on B(F(y*),c0/R) for sufficiently small absolute c0, by direct phase alignment (each cosine real part bounded below). Equation (13) therefore gives
||P_mu(R)||≥c R^(2-beta).                                (14)

Finally choose m=floor(eta log n), eta>0 sufficiently small that C eta<1/4 for the constants in (12), then delta>0 sufficiently small that P delta<1/4 and 3delta<eta log(lambda)/2, 2delta<1/4. Put R=floor(n^delta). The maximum Gram entry error in (12), multiplied by |B_R|=O(R²), tends to zero: the first term is at most C n^(3delta-eta log lambda), the second C n^(-1+(P+2)delta+C eta). The same bound controls operator norm by the row sum. Thus the actual quantum physical Gram obeys
||P_n(floor(n^delta))|| ≥ c n^(delta(2-beta))                (15)
for all sufficiently large odd n, reducing c to account for the floor and vanishing norm error. The exponent is strictly positive, albeit extremely small because tau is literal tiny. This proves that exact deformed Weyl observables cannot have a uniformly bounded Hilbert--Schmidt Bessel constant over even this small polynomial window. The obstruction is directly physical, not a free comparator. Equation (5) transports the entire Gram exactly along any common L^j image, positive or negative, without clock loss. None of (12)–(15) bounds arbitrary independent large-label multiplication defects or determines the original unmarked signed Heisenberg pair residual.

**Dependencies.** Original ordinary physical symbol and hyperbolicity/conventions: `physical_native_corrected_prequantum_bridge.md` SHA04603021ce98b993302c9eefa7ae7907b41869e7eaf74c185ab8796190892bd1 and fixed-degree sampled echo SHA fcd09f39ff2a940509e89522c44faee4212ac285e9f2ddf8e7cea599b7824644, §§2–3; original ordinary bare word/covariance SHAec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f. Exact common center cocycle is the related SHA20323a3cb99c9d06b088e06e629348322bf84c4cd3a84cc35cd4b493024551e5 and explicit twisted matrix companion SHA77d4e7e06a9eeb3a496e4c1d3477baac148c8d32f221356b1a792a671477f7e3; the proof of (1)–(5) here derives directly from the ordinary one-level matrices instead of assuming bundle regularity. Stable/unstable holonomies and Egorov calculus are classical techniques; the assertions here concern the exact native scalar-free deck lift, its true all-clock routed unitary family and explicit native frame growth. No new external analytical result is invoked.
