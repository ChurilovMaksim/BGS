# Actual boundary scalar-level two-clock optical insertion Ward and native low-boundary-count deletion

**New signed boundary reduction with genuine native cancellation.** Use the exact d8b open colligation, d3c microscopic Cayley equivalence, c93 effective aperture QE/thinning, the legitimate narrow independent scalar-level average of cross, the full finite-count generator0a52, and the actual broad normalized Gaussian cot-generator transfer73e8547d (or the independently available equivalent native design). We do not assume stationarity. New results: exact two-clock/phase-degree boundary signed expansion; cancellation of every pure-shore higher rank-one insertion term in the cot generator at fixed boundary degrees; actual vanishing of the fixed low boundary-count coefficients at the microscopic radial scale and removal of a slowly growing low-count corridor from the entire signed generator. The remaining unequal mixed long boundary counts are explicitly identified. No full scalar-level average or artificial independent phases of returns are used.

## 1. Exact scalar-center feedback and affine physical cot scale

For Q,G,A,S as in d8b put lambda=exp(i chi), F_chi=(I+lambda Q)^-1, W_chi=Q+lambda G F_chi G, U_chi=U W_chi. Let y be a normalized external port independent of common origin Theta and u=(x+i)/(x-i) its rank-one phase. Feedback K=lambda(I+(u-1)yy*) is admissible for the actual strict smooth aperture Q<I; for hard apertures restrict to coupled channels as discussed below. Set alpha=u-1 and

    beta_chi=y* lambda Q F_chi y, 
    t_chi=y*G² F_chi F_chi* y=1-2 Re beta_chi.

Sherman-Morrison, exact operator multiplication gives

    K(I+QK)^-1 = lambda F_chi
                 + lambda alpha F_chi y y* F_chi/(1+alpha beta_chi).

The scalar-phase identities lambda W_chi* F_chi=F_chi* (all functions of Q commute) give

    U_K= U_chi [ I + alpha t_chi ww*/(1+alpha beta_chi) ],
    w=G F_chi* y/sqrt(t_chi), t_chi>0.

If t=0 there is no coupled change. The effective phase is exactly

    u_eff=(x-2 Im beta_chi+i t_chi)/(x-2 Im beta_chi-i t_chi),
    cot(phi_eff/2)=(x-2 Im beta_chi)/t_chi.                     (1)

Thus external cot Lebesgue measure is t_chi times physical cot measure, with a harmless level translation for symmetric PV. Near chi=0, H_chi=G² F_chi F_chi* is the actual effective aperture of the scalar-center Cayley proof. Its trace a_chi N satisfies a_chi/a=1+O(chi²), a=a_0>0, uniformly |chi| small. In particular E_y t_chi=a_chi for external Haar, and Var(t_chi)<=C a_chi/N by its exact quadratic moment (H_chi uniformly bounded there). The normalized physical port w (or U_chi w for the left reflector convention) is the normalized Gaussian direction with covariance H_chi, up to its commuting unitary phase.

We will use the actual independently verified narrow scalar feedback averaging |chi|<=b_N=L_N/(aN), L_N->infty slowly, not the full feedback ensemble. The actual scalar U_chi weak local laws agree uniformly with U and their effective relative QE is controlled as in cross's center-average source; slow thinning can impose all quantitative auxiliary requirements. At the end this identifies the boundary generator with the native Haar-physical generator (subject to genuinely verified effective QE). We first derive exact formulas.

## 2. Analytic boundary determinant ratio and exact signed two-clock expansion

Use fixed positive radial probe pairs w_Cj=e^-h_j/N exp[-i(Theta+offset_j/N)], w_Aj similarly with H_j>h_j, same offset, d_j=H_j-h_j. Write z=e^-iTheta and r_Aj,r_Cj for the radii INCLUDING their fixed microscopic offset factors. Let

    O_N(Theta)=prod_j e^-d_j |det(I-r_Cj z A)/det(I-r_Aj z A)|²,
    H(lambda,u,z;y)=prod_j det(I-lambda S(r_Cj z) R_y(u))
                              /det(I-lambda S(r_Aj z) R_y(u)),
    R_y(u)=I+(u-1)yy*.

The exact feedback determinant formula gives

    F_N(U_K,Theta)=O_N(Theta) |H(lambda,u,z;y)|².                 (2)

The denominator det(I-D K) cancels across radial heights exactly. The open factor O_N is independent of both phase parameters. For fixed N with Q<I, S(r z) is strictly contractive on the closed physical z disk (unitary colligation strictness because G invertible and |r|<1), so H is analytic on a neighborhood of the closed tridisk in lambda,u,z (R_y(u) contraction for |u|<=1); uniform-in-y radius for each fixed N follows by compactness, not a uniform-in-N radius. For an exact hard aperture Q projection use the coupled channel space where the same strictness holds. Thus the finite-N Taylor expansion is absolutely convergent with all fixed derivatives:

    H(lambda,u,z)=sum_(p,k,d>=0) h_(p,k,d) lambda^p u^k z^d.

Here p is the boundary degree (number of scattering factors), k the external phase power, d the total true physical return duration. Expanding log determinant in lambda gives

    log H = -sum_(p>=1) lambda^p/p sum_j [
             Tr((S(r_Cj z) R_y(u))^p)
              -Tr((S(r_Aj z) R_y(u))^p) ].                     (3)

Each p coefficient is polynomial in u of degree <=p, so h_(p,k,d)=0 for k>p. For fixed p,d each term is a finite polynomial of exact short open-return words: S(z)=D+sum_(n>=1) z^n G (UQ)^(n-1) U G. The zero-length reflection D=-Q is retained. If the finite FUP memory polynomial is used, d<=ell p; for exact S higher d terms remain. No absolute root variation estimate is inferred. At z=0 both probe S's coincide, so

    H(lambda,u,0)=1, h_(p,k,0)=0 except h_(0,0,0)=1.
    H(0,u,z)=1 as well.                                        (4)

For each fixed lambda,z,y the exact optical cot Ward of73e applies to the unnormalized H: if H1=H(lambda,1,z), G=(H-H1)/(u-1), then the PV generator of |H|² is

    4pi( ||G||_(H²_u)^2 - Re[H'(lambda,1,z) conjugate(H1)] )
       = -2pi sum_(k,l>=0) |k-l| h_k conjugate(h_l),              (5)

where h_k=[u^k]H. This follows by the same expansion as73e without dividing by the nonzero H1; all finite N analytic sums justify (5).

## 3. Exact insertion-count optical cancellation (higher pure sides deleted)

The powers k,l in (5) are Fourier degrees in u; the literal insertions in (3) instead carry alpha=u-1. For each fixed boundary/physical degree p,d expand its polynomial

    h_(p,d)(u)=sum_(k=0)^p c_(p,k,d) alpha^k.

This is exactly the rank-one insertion-count coefficient of the actual boundary return expansion, not a Fourier phase multiplicity. For the cot measure dphi/(2 sin²(phi/2))=2dphi/|alpha|², elementary circle integration gives the following bilinear optical form on monomials (constant-base subtraction understood):

    W_(0,0)=0,
    W_(1,0)=W_(0,1)=-2pi,
    W_(k,0)=W_(0,k)=0 (k>=2),
    W_(k,l)=4pi (-1)^(k+l-2) binom(k+l-2,k-1) (k,l>=1).          (6)

Proof: alpha+conjugate(alpha)+|alpha|²=0 and alpha/|alpha|²=u/(1-u) has PV mean -1/2, giving -2pi after the factor2. For k>=2, alpha^k/|alpha|²=-u (u-1)^(k-2), whose period average vanishes exactly. For k,l>=1 divide out alpha conjugate(alpha); the remaining (u-1)^(k-1)(u^-1-1)^(l-1) mean is the stated signed binomial by elementary Vandermonde convolution. This is the exact all-order optical deletion of EVERY higher pure-shore insertion, before any root averaging. Only coherent linear drift and mixed nonempty insertion classes remain. It is not the statement that all mixed classes cancel. Formula (6) is applied to the FINITE u-polynomials at each pair of boundary/physical degrees. An ungrouped infinite alpha Taylor sum around u=1 need not converge, and is not interchanged; grouped equality with the absolutely convergent u-Fourier representation (5) fixes rigor.

For hard coupled aperture Q=I-P a projection, S on PH has D=0 and every return duration positive, so d>=p>=k in (3). For any operator V (in particular the exact boundary unitary or its analytic interior S_P(w)) and normalized port y in PH,

    Tr[(V R_y(u))^p]
      = Tr V^p + sum_(k=1)^p (p/k) alpha^k
              sum_(ell_i>=1, sum ell_i=p) prod_i <y,V^ell_i y>.   (7)

This is exact cyclic insertion counting: choose k distinct pulse sites on a circle of p steps, each rooted gap composition corresponds to p starts but every marked word is counted k times; rank-one insertion collapses the trace to the product. It requires the same actual port on every site and no phase reassignments. For the smooth aperture, (7) remains true with V=S(w), but V powers include zero-duration D reflections. Thus (6) and (7) identify precisely the mixed boundary return words of the signed generator.

## 4. Actual open factor tends constant and can be legitimately dropped

At each maintained fixed physical hole, cross's uniform total-delay source proves the actual absolute trace sum sum_(d>=1)|Tr A^d|/N->0. For the smooth fixed-radius heat-majority aperture one may also prove it directly with a simpler spectral-radius tail: fixed-hole FUP ||A^(C_r log N)||<=N^-B gives r(A)<=e^-B/C_r<1 for all large N. Thus |Tr A^d|/N<=r_r^d (trace eigenvalues, no normality). For each fixed d, approximate the actual Q in normalized HS by a fixed smooth aperture using c93's fixed-hole L² symbol convergence; fixed products and fixed-time Egorov reduce its normalized open trace to a fixed smooth marked trace of U^d. TRACE1506 all-nonzero Weyl row bound plus TRACE113 fixed scalar short trace give this normalized trace ->0 by Fourier l1. Then dominated geometric sum gives the result. The authenticated cross hard-aperture version is stronger in other scopes and can be used instead.

It follows uniformly in Theta for the actual microscopic ratios that O_N(Theta)->c_0=exp(-sum_j d_j): the normalized radial logdet derivative of open A is bounded by sum_|Tr A^d|/N=o(1), multiply by fixed height separations. In particular O_N bounded away from zero.

This factor may be removed from the SCALED generator without multiplying its error by a crude polynomial cot cutoff. For a normalized physical port and any fixed deterministic unitary, write the registered gauge-centered ratio response R(u_real) at real cot level. Let W=max absolute centered marked Herglotz coordinate <=C R_v where R_v is positive reference marked Poisson density. Interlacing gives bounded |R| and bounded relative positive ratios; outside |u_real|>2W, |R-1|<=C W/|u_real| and the symmetric |R(u)|²+|R(-u)|²-2 is <=C W²/u². Thus both the nonnegative scattering production and absolute integrated signed symmetric difference are at most C W, splitting the integral at 2W. Averaging the physical common origin, E_Theta R_v=1 for every fixed normalized port independent of origin. After the exact affine cot change (1), the external PV absolute bound is therefore C t_chi conditionally per external port, in common-origin expectation, and E_y t_chi=a_chi<=C a. Gauge centering is only a change of integration variable at each realization; the multiplier O_N depends on Theta but not the level. Hence replacing O_N by c_0 costs at most C sup_Theta |O_N/c_0-1| times a before dividing by a. This tends zero, with NO unproved moment UI or N^8 cutoff loss. Slowly shrinking fixed holes can be chosen by diagonal thinning retaining this uniform convergence (fixed-hole estimates only).

Consequently after common-origin averaging the exact physical Fourier delay equality d=d' holds for the limiting signed boundary expansion. For any legitimate narrow scalar-level probability nu_N on chi independent Theta, its characteristic weight hat nu_N(p-p') retains the actual degree coupling. The resulting scaled boundary generator is exactly, up to o(1),

    -(2pi c_0/a) E_y sum_(d>=1) sum_(p,p',k,l)
          |k-l| h_(p,k,d) conjugate(h_(p',l,d)) hat nu_N(p-p').     (8)

Equivalently replace the u-Fourier multiplier by the finite bilinear insertion kernel (6) acting on c_(p,k,d), within each p,p',d group. Full circle scalar-level average would impose p=p' exactly, but is NOT asserted equivalent to the frozen target. For a smooth narrow profile chi=b_N t, hat nu_N(delta)=hat nu_base(b_N delta): only approximate filtering of return-number mismatches. The common physical origin always gives exact physical total duration equality in (8) after the controlled open factor removal. Neither equality by itself forces equal port insertion counts.

## 5. Genuine native low-boundary-count deletion

We now prove more than an index reformulation: every fixed positive boundary-degree coefficient of the microscopic radial ratio vanishes, uniformly in actual Theta,y,u. Work first with a fixed physical hole. The maintained sublogarithmic positive area-escape proof (cross uniform total-delay source and actual short-time Egorov) extends to the fixed-radius heat-majority symbols q_N: their fixed derivative norms are polylog and q_N<=kappa<1 uniformly on a fixed interior observation ball. For j<=t0=floor(sqrt(log N)), the genuine survivor product calculation gives

    ||A^j||_(2,N) <= C exp(-c j)+O(N^-c').

The exponential survival is the positive fixed Gibbs-cylinder return/avoidance estimate, not cancellation of signed phases. At later j between t0 and ell=O_D(log N), use contraction and the t0 bound; the FUP block tail beyond ell pays arbitrary fixed polynomial weights. For any fixed Schatten r>=2, ||A^j||_(r,N)<=||A^j||_(2,N)^(2/r) because op norm<=1, and for r<=2 use monotonicity. Thus for every FIXED K,r

    sum_(j>=0) (1+j)^K ||A^j||_(r,N) <= C_(K,r,hole).             (9)

The same proof works with hard aperture if the authenticated prior hard open gap and smooth-transition approximation are used (ell then polylog, still paid by exp(-c a t0) at fixed hole). Only fixed-hole claims are made here, with safe slow diagonal choice in the end.

The actual S derivatives in z of every fixed order therefore have uniformly bounded normalized Schatten r norms on |z|<=1, by the literal return expansion and ||G||,||Q||<=1. For fixed p, use Leibniz and normalized Schatten Hölder on the p factors S(z) to bound every fixed derivative of f_p(z)=Tr S(z)^p/N uniformly. For fixed physical Fourier degree d>0, [z^d]S(z)^p is a finite collection of true fixed-duration words of Q,G,U with total U count d. Approximate Q,G in normalized HS by fixed smooth symbols using c93's actual fixed-hole L² limit and polynomial functional calculus for sqrt(1-Q²) (continuous on [0,1], bounded fixed polynomial approximation); fixed-time Egorov contracts these finite words to a smooth marked U^d. TRACE1506 + TRACE113 again gives [z^d] f_p->0. Uniform higher derivative bounds of f_p imply Fourier coefficient tail |[z^d]f_p|<=C_K (1+d)^-K at every fixed K. Dominated summation therefore yields

    sup_|z|<=1 |f_p'(z)| ->0                                    (10)

for every FIXED boundary p. This also proves the macro boundary trace limit f_p(z)-Tr(-Q)^p/N ->0 uniformly on the circle. At fixed hard-limit hole Q->outside indicator, the empirical boundary eigenangle measure tends in probability (indeed via fixed moments uniformly Theta) to (1-a) delta_{-1}+a Haar in ordinary angular scale. Only the macroscopic active density is identified, not microscopic spacings.

Now include the external rank-one pulse R_y(u). For |u|<=1, expansion by telescoping
(S R)^p-S^p has finitely many rank-one factors R-I. Its z derivative has normalized-independent trace bound O_p(ell²) by the actual short return derivative op bound ||S'||<=C ell² (take any fixed sufficiently deep FUP tail); rank and ||S||<=1 control the trace. Therefore for fixed p, every fixed probe pair,

    sup_(Theta,y,|u|<=1) |Tr((S(r_C z)R)^p)-Tr((S(r_A z)R)^p)|
         <= C N |r_C-r_A| sup|f_p'| + C_p |r_C-r_A| ell² ->0.     (11)

The radii differ by O(1/N), including the same phase offset. The polynomial in u has fixed degree p, so all of its fixed u derivatives also tend to zero uniformly on the unit circle (finite coefficient norm). By (3), for every fixed p>=1, h_p(u,z;y)=[lambda^p]H and its u derivatives tend uniformly to zero. This statement concerns the actual microscopic radial ratio, not the unweighted boundary trace, whose inactive constant need not be small.

## 6. Remove low boundary degrees from the entire signed generator

Fix P and set L_P(lambda,u,z)=sum_(1<=p<=P) lambda^p h_p(u,z), H_hi=H-1-L_P. By (11), L_P and its first u derivative are uniformly o(1); G_low=(L_P(u)-L_P(1))/(u-1) uniformly o(1) including at u=1. The constant 1 has zero G term. For |lambda|=1 the original H is bounded uniformly because (2) is a positive bounded physical ratio and O_N is bounded below. Also E_(chi,Theta,y)||G||²_(H²_u)=O(a): by the exact production term (5) its unnormalized value is |H1|²/(4pi) times the external |relative response-1|² level integral; the physical cot change (1), origin mean bound and |H1|²<=C give the stated O(a). Finally E|H'(1)|<=C a: at u=1 the effective phase derivative from (1) is t_chi, and the marked derivative is a finite sum of paired resolvent differences with its common Hilbert gauge canceled, bounded by C t_chi R_v |H1|. The exact origin mean and Haar t expectation give the result.

The production difference upon deleting L_P is bounded in average by 2||G_low||_infty (E||G||²)^1/2+||G_low||²_infty, hence o(a) for fixed a>0. The coherent term's extra constant cross vanishes EXACTLY after Theta averaging by (4) (physical degree zero has no H' component). The remaining difference between H'(1) conj H1 and H_hi'(1) conj H_hi(1) is bounded in average by ||L_P||_infty E|H'| + ||L_P'||_infty E|H_hi(1)|, also o(a) at a fixed hole. On slowly shrinking choices one may prescribe any growing sparse positive boundary cutoff P_j and make all the uniform low-degree errors o(a_j) (or the displayed required powers) by taking N_j sufficiently large after each fixed-hole proof. This uses precisely the diagonal thinning freedom in c93, no guessed uniform-in-growing-p estimate.

It follows that in the physical scaled signed boundary generator (8) BOTH p,p' may be restricted to p,p'>P_N for a slowly diverging P_N, with o(1) error. This is an actual low-Boundary-COUNT deletion, distinct from the known low physical-clock seam estimates. It retains all remaining long returns and all mixed signs. The pure higher-shore insertion cancellation (6) remains exact within the retained degrees.

## 7. Equivalence to native generator and the remaining physical signed class

For each narrow chi the physical affine feedback direction is normalized H_chi-Gaussian as in section 1. Exact Haar t concentration gives E|t_chi/a-1|->0 under aN->infty and chi->0. The conditional common-origin absolute level integral bound C for every fixed port shows the external weighting t_chi/a can be removed in expectation at o(1) cost (the direction is allowed to be dependent on t). The actual uniform relative QE under narrow scalar feedback from the cross and c93 sources, and the broad normalized Gaussian full-generator transfer73e, then identify the resulting physical generator with its Haar-port counterpart at U_chi. Even if only fixed-hole rates have been verified, the same slow thinning retains these uniform bounds. The known gauge-free generator weak continuity plus the legitimate scalar feedback weak-law equivalence imply that averaging narrow chi of this Haar generator has the same limit as the original generator at U: along any weak subsequence the laws agree, with uniformity following by the sequential contradiction argument over permitted chi_N. No full-circle feedback ensemble is substituted.

Thus (8), after the rigorously deleted low boundary degrees, is a genuine equivalent boundary criterion for the original bounded positive ratio stationarity problem. The original signed residual now has common positive physical duration d, both long boundary degrees p,p', the actual narrow-scalar Fourier weight, and the exact optical insertion kernel (6): a linear coherent drift plus mixed nonempty rank-one return histories only. Formula (7) shows that each term is a literal product of port returns between actual insertion dates. If those histories produce a complete matched common-contact right permutation with the same or precisely cross-wired physical ports, the new native local optical laws9176,d61f evaluate that matched sector (real leading contact) and true adjacent inverse slots cancel by projector unitarity. But showing that the scalar boundary coefficient in (8) is exhausted by such matched histories, or bounding the remaining unequal/nonlocal products, is still a new signed problem. Equality of physical duration and approximate boundary-count balance does not enforce equal insertion counts or individual chronological gaps. Unbounded J2 requires separate signed/UI control even if the bounded generator is solved. No proof of stationarity, Sine2 or J2 is made.
