# Actual critical fractional-center rectangle: second-order shifted-kick phase and its antisymmetric area

**Native scope.** The original ordinary odd-n kick admits a controlled Planck-scale fractional center rectangle defect. Center shifts of size sqrt(n) would individually produce phases of order sqrt(n), so the small-shift Lipschitz estimate alone fails. For the specific genuine relative-kick plaquette below these first-order phases cancel in operator norm after a critical Weyl calculation, leaving an explicit smooth order-one mixed phase, including a nonzero antisymmetric area term of the literal symbol. This is a local four-corner calculation on the actual shifted-symbol matrices, not proof that all W6 near-encounter graph weights are this plaquette or that the remaining signed J₂ is evaluated. No auxiliary averaging or random phases are used.

## 1. Exact relative kick and plaquette

Use the ordinary W_n(u,l) vectors and original finite real symbol from deformed holonomy source SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a. In the reflected phase coordinates y=(q,p) write g_*(y)=sum_(u,l)g_(u,l)e(uq-lp) and Op_n for this Weyl quantization. Let epsilon=n^-1/2. For v=(v1,v2) in any fixed compact real set define the ACTUAL shifted symbol matrix
A_n(s)=sum g_(u,l)e((u s1+l s2)/n)W_n(u,l),
E_n(v;t)=exp(i n t A_n(sqrt(n)v)) exp(-i n t A_n(0)), |t|≤tau,
E_n(v)=E_n(v;tau), U_n(x)=exp(i n tau A_n(Lx)) M_n.
Thus the four-corner exact center defect at x=0 is
U_n(sqrt(n)(v+w)) U_n(sqrt(n)w)* U_n(0) U_n(sqrt(n)v)*
= E_n(L(v+w)) E_n(Lw)* E_n(Lv)*.                       (1)
The bare matrices cancel by the displayed factorization, even with their physical scalar. Define for the kick coordinate arguments the plaquette R_n(v,w)=E_n(v+w)E_n(w)*E_n(v)*. We will retain the mixed phase, not approximate it by identity at fixed tau.

## 2. Critical Weyl calculus with an operator-norm bound

For the stated reflected Fourier labels the exact ordinary product is
(a star_n b)(y)=sum_(k,l) a_hat(k)b_hat(l) e(sigma(k,l)/(2n)) e_(k+l)(y),
sigma((u,l),(v,m))=v l-u m,
Op_n(a)Op_n(b)=Op_n(a star_n b).
This formula holds for all absolutely summable smooth coefficients, with finite modular aliases automatically carried by W_n. The smooth Poisson convention below is {f,g}=f_q g_p-f_p g_q. We prove the required critical-scale symbolic estimates in operator norm rather than infer them from an invalid generic delta=1/2 expansion.

### 2.1 Gaussian positive quantization controls scaled-frequency symbols

Let g_n(j) be the normalized real periodized Gaussian sum_a exp(-pi(j+na)^2/n). For all centered integer k=(u,l) with |k|≤B sqrt(n), fixed B, its ordinary overlap obeys
c_n(k)=<g_n,W_n(k)g_n>=exp(-pi(u²+l²)/(2n))(1+O_B(e^-c n)).             (2)
For explicit derivation expand the two periodizations in the overlap and set x=j+na∈Z, b the difference of the other lift. With L0=l+nb, the quadratic exponent is 2(x+L0/2)²+L0²/2, and the modulation phase e(u(x+L0/2)/n)e(-u b/2). Poisson summation of the shifted Gaussian over x gives sqrt(n/2) sum_h exp(-pi n(h-u/n)²/2) e(h L0/2). The leading b=h=0 is precisely the Gaussian in (2), and all other alias terms have uniformly exponentially small total relative magnitude in the compact scaled band (because |u|,|l|≤B sqrt(n)). Dividing by the same norm sum at u=l=0 proves (2). All ordinary half phases are included; no modular phase is discarded.

Write z=(a,b)∈(Z/n)², y_z=(a/n,-b/n) and G_z=W_n(-b,a). Let χ_z=G_z* g_n, P_z=|χ_z><χ_z|. Their exact Weyl twirl sum_z P_z=n I follows from ordinary irreducibility (or summing modulation phases and cyclic shifts). Define positive unital quantization AW_n(f)=(1/n)sum_z f(y_z)P_z. For any complex f its operator norm is at most sup_grid |f|, by applying Cauchy--Schwarz to the two scalar coherent-state amplitudes and the exact twirl. The ordinary Weyl coefficient in normalized trace is exactly
tr_n(W_n(k)* AW_n(f))=c_n(-k) n^-2 sum_z f(y_z)e(-k·y_z_reflected),
using the ordinary deck conjugation character and χ_z=G_z* g_n. For a finite polynomial supported |k|≤B sqrt(n), this discrete coefficient equals its true Fourier coefficient modulo the centered residues, with no collision when n is large. To quantize such a polynomial a, feed AW the polynomial with coefficient exp(pi|k|²/(2n)) a_hat(k). By (2) its Weyl quantization differs from Op_n(a) by exp-small operator error bounded by the coefficient l1 sum (at most O(n) sup |a|). The multiplier exp(pi|xi|²/2) with a smooth compact cutoff identically one on the fixed scaled support is the Fourier transform of a Schwartz kernel. Periodizing its epsilon-scaled inverse kernel gives an L¹ bound uniform n. Hence
||Op_n(a)||_op≤ C_B ||a||_infty                         (3)
for any finite symbol with |epsilon k|≤B and all sufficiently large n, adjusting C_B to absorb the exp-small error. This gives operator-norm control of critical-frequency symbols by their sup, not a naive l1 bound costing sqrt(n) or n.

We will use smooth WKB symbols F_epsilon(y)=exp(i S(y)/epsilon) a(y), where S real smooth periodic and all fixed derivatives of S,a uniformly bounded over the compact parameter/time family. Their Fourier l1 tail outside a sufficiently larger fixed scaled-frequency ball |epsilon k|≤B is O(epsilon^r) for every fixed r. Indeed the gradient of (S/epsilon)-2pi k·y_reflected is bounded below by c|k| there, and all its higher derivatives are O(|k|) or better. Repeated integration by parts along its normalized gradient bounds coefficients by C_M |k|^-M, uniformly |k|≥B/epsilon; sum the two-dimensional tail with any desired M. The same argument applies to scaled derivatives and finite smooth amplitude corrections. Their full Fourier l1 sum is at most O(epsilon^-2) by the bounded coefficients on the finite band plus negligible tails. Derivatives of the phases are periodic, so no seam terms occur. Consequently any residual with sup O(epsilon^r) and Fourier l1 outside a fixed enlarged compact scaled band O(epsilon^M) for arbitrarily large M is O_op(epsilon^r), by truncating to that band, applying (3), and bounding the discarded l1 tail. We check such spectral localization for both kinds of products below.

### 2.2 WKB product of two critical phases

For F=exp(i S/epsilon)a, G=exp(i T/epsilon)b with the described bounded smooth parameters, truncate their Fourier tails. The exact bilinear multiplier is p(epsilon k,epsilon l)=exp(pi i sigma(epsilon k,epsilon l)); after multiplication by smooth compact cutoffs in both variables equal to one on the significant scaled bands, its Euclidean inverse Fourier kernel in four variables is Schwartz. The resulting torus bilinear multiplier is its periodized scaled convolution, or equivalently the integral of a Schwartz kernel against F and G at two independent epsilon-scaled shifted coordinates (with the reflected p sign). This follows by testing the Fourier characters and then the absolutely convergent sums. Taylor the two phase functions at the common point to first order at these shifts: the quadratic phase remainders divided by epsilon are O(epsilon |u|²+epsilon |v|²), and amplitude differences O(epsilon(|u|+|v|)). Integrate their absolute bounds against the Schwartz moments, using real phases. The leading multiplier evaluates at the scaled reflected gradients (S_q,-S_p)/(2pi), (T_q,-T_p)/(2pi); its value is exp(i {S,T}/(4pi)), by the displayed sigma. The discarded Fourier tails are negligible by the l1 tail bounds multiplied by the other's polynomial l1 bound. Thus
F star_n G = exp(i(S+T)/epsilon) ab exp(i {S,T}/(4pi)) + O_sup(epsilon).
The product of truncated input Fourier supports remains in a fixed scaled ball, and the leading WKB term has negligible outer tail by its smooth bounded phase and amplitude. Therefore the sup residual has negligible outer Fourier l1 tail as required for (3). We obtain the operator-norm form
Op_n(F)Op_n(G)=Op_n(exp(i(S+T)/epsilon) ab e^{i {S,T}/(4pi)})+O_op(epsilon).       (4)
The fixed cutoffs can be selected larger than all the gradients of the finitely many phase combinations in use. This is a resummed critical product, not a first-order Moyal expansion of two rapidly oscillatory phases.

### 2.3 Smooth times WKB and the Hamiltonian commutator

For a fixed finite Fourier symbol a the exact product on the left has the simpler form
(a star_n F)(y)=sum_(u,l) a_hat(u,l)e(uq-lp)F(y+(l,u)/(2n)).
The product on the right is the same with the shift reversed when the finite symbol is placed on the right. Taylor with F=exp(i S/epsilon)A gives
 a star_n F = exp(i S/epsilon)[a A+epsilon {a,S}A/(4pi)] + O_sup(epsilon²),      (5)
by expanding the phase on the real shift of order epsilon²; the derivative identity is i sum a_hat e (l S_q+u S_p)/2={a,S}/(4pi). For the commutator the exact difference of opposite shifts has first term epsilon²(l,u)·∇F and residual O_sup(epsilon^6 sup|∇³ F|)=O(epsilon³), using the odd Taylor remainder (finite label set). Multiplying by i n=i epsilon^-2 gives
 i n(g_* star_n F-F star_n g_*)=X F+O_sup(epsilon),
 X=(-∂_p g_*,∂_q g_*)/(2pi).                           (6)
In (5),(6), finite shifts and finite label multipliers preserve scaled frequency localization up to a bounded fixed enlargement, and the displayed leading WKB symbols and their derivative terms have negligible outer tails (allow the explicit epsilon^-1 derivative factors, absorbed by more tail integrations). Thus the superoperator residual in (6) is O_op(epsilon) and the residual in (5) O_op(epsilon²) by the same cutoff argument. We also use the zero-order smooth product O_op(epsilon). This justifies these estimates without assuming all terms with highest possible derivatives in a full exotic symbolic series are small.

## 3. Relative kick differential equation and surviving mixed phase

Write D_v=v1∂_q-v2∂_p, a_v=D_v g_*, b_v=1/2 D_v² g_*. These are fixed finite Fourier symbols linear and quadratic in real v respectively. Taylor of the exact shifted Fourier coefficients yields
 n(A_n(sqrt(n)v)-A_n(0))=epsilon^-1 Op_n(a_v)+Op_n(b_v)+O_op(epsilon),
uniformly v in each compact set. The exact differential equation of E_n(v;t) is
∂_t E=i n[A_n(0),E]+ i n(A_n(sqrt(n)v)-A_n(0)) E, E(0)=I.
Solve the two real smooth transport equations on the physical reflected torus
(∂_t-X) S_v=a_v,   (∂_t-X) T_v=b_v+{a_v,S_v}/(4pi),
S_v(0)=T_v(0)=0.                                      (7)
They have global smooth solutions on the fixed time interval by integration along the smooth classical flow (for negative times use inverse), with S linear and T homogeneous quadratic in v, all fixed derivatives bounded uniformly on compact v. The sign of X is checked by the ordinary Weyl half-phase in (6), and the quadratic correction sign by (5); both are actual physical conventions.

For F_v(t;y)=exp(i S_v/epsilon+i T_v), equations (5),(6) and the shift Taylor expansion show that Op_n(F_v) solves the displayed exact E differential equation with residual O_op(epsilon). In detail the leading i epsilon^-1 a_v F cancels the equation for S; the critical smooth-left-symbol correction from (5), multiplied by i epsilon^-1, is i{a_v,S_v}F/(4pi), and the remaining order-one b_v F is the equation for T. The scalar derivative X acts on both phases as in (7). The O_op(epsilon) Taylor remainder multiplying Op_n(F_v) stays O(epsilon) by (3). The exact operator-space evolution (left multiplication by one unitary and right multiplication by the other) is isometric in operator norm, so Duhamel integrates the residual over fixed |t|≤tau. Therefore
 E_n(v;t)=Op_n(exp(i S_v(t)/epsilon+i T_v(t)))+O_op(epsilon).              (8)
There is no approximation of a linear number of kicks. Here the local relative kick is a true physical matrix with shift size n^-1/2 in the original torus.

Evaluate S,T at t=tau. Apply (4) twice to the three factors of R_n(v,w); adjoints exactly conjugate the Weyl symbol, leading phase of the first two is S_(v+w)-S_w=S_v, and the remaining -S_v cancels. Its additional bilinear phase is {S_(v+w),-S_w}/(4pi)=-{S_v,S_w}/(4pi); the second product bracket is zero. Consequently
 R_n(v,w)=Op_n(exp(i Theta(v,w)))+O_op(epsilon),          (9)
 Theta(v,w)=T_(v+w)-T_v-T_w−{S_v,S_w}/(4pi).
All bounds uniform v,w in each fixed compact set. The surviving phase is smooth real and bilinear in v,w. Its antisymmetric part is exactly
 Theta(v,w)-Theta(w,v)=−{S_v,S_w}/(2pi)
 =−det(v,w){S_e1,S_e2}/(2pi).                           (10)
The same formula for actual center rectangle (1) takes v,w replaced by Lv,Lw; the area determinant is unchanged because det L=1. Thus the large individual sqrt(n) oscillations cancel for this actual four-corner defect, but a generally nonzero order-one mixed phase remains. Keeping both the second derivative term T and the noncommutative Poisson term is necessary; simply invoking Lipschitz in the center would not give (9).

## 4. Literal nonzero area term, not a numerical tiny-parameter claim

For small real t, direct integration of (7) gives S_v(t)=t a_v+O(t²) in C¹. Hence
 {S_e1,S_e2}=t² {g_*q,−g_*p}+O(t³)=−t² det Hess(g_*)+O(t³).
We show it is nonzero at the literal positive tau at an explicit point (q,p)=(1/7,0). At q=1/7, r=r'=0 and the q-second derivative of the main cos(14pi q) is -196pi². The contribution from r/10 is at most 39.2pi² because r''≤392pi²; from the r sin(2pi q)/100 term at most 3.92pi²; the mandatory shifted term contributes at most 2.736pi² in magnitude, using |r''|≤456pi² and |cos alpha|=3/5. Thus g_*qq≤−150.144pi²<0. Meanwhile r(q+1/2)=2(1−cos(2pi/7))>0, and g_*pp=(4pi²)(3/5)r(q+1/2)/100>0. For a fixed explicit margin, 1−cos(2pi/7)=2sin²(pi/7)≥8/49 by the elementary chord bound sin x≥2x/pi on [0,pi/2]. Consequently the Hessian determinant is strictly negative with magnitude >90 (the cross square subtracts, and pi>3 suffices). The O(t³) derivative remainder cannot overturn this at tau=10^-80: the finite symbol Fourier labels have |u|≤9, |l|≤1 and at most 57 terms with coefficient modulus ≤1. For example bounds ||g_*||_(C^3)≤57(2pi*10)^3<3·10^7 using pi<4, and ||X||_(C²)≤10^8 follow immediately. Fixed |t|≤tau then gives ||Dh_t||≤2, and the C¹ difference S_ei(t)−t a_ei is at most 10^18 t² by differentiating a_ei∘h_t along the flow (use the displayed derivative bounds and ||Dh_t||≤2). The Poisson remainder is consequently at most 10^40 |t|³, a deliberately crude bound; at tau this is much smaller than 90 tau². Thus the coefficient in (10) is nonzero on the actual native map at literal tau, not merely for a generic parameter. It is of order tau², tiny but independent of n. No numerical experiment resolving tau is asserted.

## 5. Exact ordinary insertion commutator and geometric mixed phase

There is a direct link to ORDINARY native Weyl insertions, not only to continuous-center protocols. For integer z,w use exact physical deck covariance U_n(z)=G_(Lz) U_n(0) G_z* from the deformed holonomy source, G_z=W_n(-z2,z1), and Q=Ad(U_n(0)). A direct four-factor multiplication, retaining the two projective half phases G_z G_w=e(-det(z,w)/(2n))G_(z+w), gives the exact identity

U_n(z+w)U_n(w)*U_n(0)U_n(z)*
 = e(det(z,w)/n) G_(Lz) [G_(Lw) Q(G_z)* G_(Lw)* Q(G_z)] G_(Lz)*.          (11)

For example G_(-z-w)G_w=e(det(z,w)/(2n))G_(-z) and G_(L(z+w))=e(det(z,w)/(2n))G_(Lz)G_(Lw), giving the displayed scalar. At the bare map Q(G_z)=G_(Lz) and the inner commutator scalar is e(-det(z,w)/n), so (11) equals identity exactly. The left side is precisely (1) at the scaled integer-deck arguments v=z/sqrt(n), w=w/sqrt(n). Thus (9) computes a TRUE corrected quantum Weyl insertion commutator, after removing its bare area, at the physical Planck separation.

One can also evaluate its phase directly without computing T in (7). For real v define the linear lifted character phase s_v(y)=−2pi(v2 q+v1 p). If z=sqrt(n)v is integer, exp(i s_v/epsilon) is well-defined periodic and quantizes G_z exactly. Although s_v is written in real lifts, its derivatives are global and bounded for v compact; after the actual h pullback the same holds. The WKB multiplier and commutator arguments §2 apply to such phases with compatible local lifts, since the oscillatory scalar and its differentiated phase differential are periodic. Taylor on shifts across a seam uses a continuous lift near that point, and the change of lift contributes only a unit exponential period. In particular (6) and Duhamel during the fixed kick give operator-norm critical Egorov Q(G_z)=Op_n(exp(i s_v∘h/epsilon))+O_op(epsilon), with h=L∘h_tau exactly as in the holonomy proof; the bare pullback is exact. The same applies to centered compact scaled labels without a growing-time assertion.

Applying the bilinear critical product (4) three times to the inner group commutator in (11), its leading rapid phase cancels and the residual phase is {s_(Lw),−s_v∘h}/(2pi), since the commutator of two WKB principal phases A,B contributes twice their pair bracket divided by 4pi. Conjugation of this smooth leading result by G_(Lz) shifts its symbol by O(epsilon) (the ordinary deck conjugation character); it changes the operator norm estimate only by O(epsilon) using its fixed smooth derivative bounds. Therefore the phase on the left of (11) is explicitly

2pi det(v,w)−{s_(Lw),s_v∘h}/(2pi).                    (12)

Compare with (9) and (1) along integer sequences z_n/sqrt(n)→v, w_n/sqrt(n)→w, which exist for every real pair. Both limiting smooth scalar symbols are continuous in those compact arguments; the normalized HS trace calculus (6) of the holonomy source or direct Fourier Parseval implies equality of their unit phases from the operator-norm difference tending to zero. Since both actual phase functions are continuous real bilinear in v,w and zero when either vanishes, this unit-phase equality is equality of the actual real phases, not an arbitrary 2pi ambiguity. Using s_(Lv)=s_v∘L and det L=1 gives for all real a,b

Theta(a,b)=2pi det(a,b)−{s_b,s_a∘h_tau}/(2pi).          (13)

In particular the mixed phase admits the geometric derivative expression (13), measuring the area change when only ONE of the two displacement directions is transported by the actual local kick. If both were transported together their Poisson bracket would be unchanged by symplecticity; that is precisely not the one-link slide case. In two dimensions the matrix identity J D^T+D J=(tr D)J for J=[[0,1],[-1,0]], D=Dh_tau gives the exact antisymmetric formula

Theta(a,b)−Theta(b,a)=2pi(2−tr Dh_tau(y)) det(a,b).      (14)

Indeed gradients of s_b,s_a are constant and their ordinary bracket is 4pi² det(a,b); the difference of the transported two brackets is tr(D) times this. Equations (13),(14) independently characterize the same physical local correction as (7),(9),(10). They tie it to the actual ordinary insertion operators of the literal model and the actual local symplectic derivative, not to an arbitrary chosen matrix deformation. Neither establishes that the total weight of a multi-link primitive reconnection is the product of only these local commutators; that global corrected amplitude identity is the unresolved step.

**Actual limitation.** This proof evaluates this specific fractional center plaquette (and its compact parameter family) of genuine shifted kick matrices. It is a candidate local factor in stable/unstable encounter merging, not a representation theorem for every original W6 primitive graph or its weights. In particular independently evolving nonlinear relative leaves, shared-vertex errors, long-link conjugations, corrected amplitude factors and primitive exclusions must still be matched to the actual trajectory expansion before this local phase can enter a full signed J₂ proof. It neither implies that the plaquette is a Q-coboundary nor that its mixed phase can be discarded. The exact integer-deck network vertex-slide calculus in SHA ffda6e7f1481a1ac5a69c5242a4b39876faffbfc700ffa59643df0fcd8f19283 remains a separate exact zero-fractional-mismatch case.

**Dependencies/credit.** Original ordinary Weyl half-phase and finite symbol/covariance as in deformed holonomy SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a, source SHA fcd09f39ff2a940509e89522c44faee4212ac285e9f2ddf8e7cea599b7824644 for reflected flow convention. Gaussian coherent frame and Fourier/Poisson methods are classical; related native coherent-mask source SHA f1cff891090c7c940b6b898d8784211a9755c5afaf48642e29647883a2c07667. Critical Fourier multiplier/WKB and coherent anti-Wick ideas are classical techniques, but the explicit estimates (2)–(8) here supply the needed operator-norm control for this particular literal shifted-symbol plaquette without invoking an unproved delta=1/2 asymptotic calculus. No generator provider or external spectral model is used.
