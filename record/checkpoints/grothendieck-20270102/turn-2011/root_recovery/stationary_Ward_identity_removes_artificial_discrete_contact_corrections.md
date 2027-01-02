# Stationary Ward identity for exact discrete divergence: artificial contact strength cancels to all orders

**General formal theorem with quantitative application conditions.** Exact discrete integration-by-parts contact localization introduces L=N^(1-a') and corrections R_a whose individual principal sizes can be (L/N)^a. The artificial L/N errors need NOT be estimated one at a time: an exact formal stationary Ward identity cancels them to all fixed orders. This is a genuine composition mechanism for the signed discrete twirl once its native reindexing and signed stationary expansion are justified, not a proof of the exceptional scalar or BGS universality.

## 1. Centered analytic phase and full coefficient ratio

Fix a local centered real analytic nondegenerate phase Phi(u) with Phi(0)=0, D Phi(0)=0, real symmetric H=Phi''(0) invertible, and a nonvanishing analytic amplitude A(u) with bounded inverse on the local chart. Coefficients may take values in the maintained real-on-real independent-date Wiener algebra, with uniform fixed-strip analytic norms; A may be complex. For each N use h=1/N (possibly absorb 2pi in Phi), s=sqrt h; freeze the actual N-dependent phase/amplitude data as coefficients for the formal h expansion. Set C(u)=exp(i Phi(u)/h) A(u). Only its relative coefficient ratios are placed in the analytic algebra. At a fixed ordinary joined target, the grid shift must be the actual u→u+h e_j on the SAME target branch, with continued deck conventions so that

    d_j(u)=C(u+h e_j)/C(u)-1,
    D(u)=sum_j d_j d_j^#,
    P(u)=1-D(u)/16,
    chi=P^L,
    b_j=d_j^# (1-chi)/D.

Here # is coefficient conjugation on the real slice, and the quotient is the exact entire polynomial for integer L (constant 1/16 special to d=2; any fixed safe positive normalization works). There is no singular divisor. For R, define exact discrete divergence

    calD R(u)=sum_j[b_j(u-h e_j)R(u-h e_j)-b_j(u)R(u)].

Then C(1-chi)R=sum_j [C(u+h e_j)-C(u)]b_j R exactly pointwise on the branch.

## 2. Two-parameter formal expansion around the stationary point

Rescale u=s t and set lambda=L h independent as a formal second variable. Write

    C(s t)=exp(i t^T H t/2) V(s,t),
    V(s,t)=A(s t) exp(i[Phi(s t)-s² t^T H t/2]/s²).

V lies in formal series in nonnegative s with polynomial t coefficients in the fixed algebra, because the remainder begins at degree three. Its constant coefficient A(0) is invertible. Translation by h in u is translation by s in t. The full phase increment in d_j is

    [Phi(s(t+s e_j))-Phi(s t)]/s²
      = s (H t)_j + (s²/2)H_jj + higher nonnegative powers,

while the amplitude ratio also starts with 1+O(s²). Thus d_j,d_j^# are divisible by s in this formal algebra and D by s². No exact zero of the discrete increment at u=0 is assumed; its actual O(h) constant is correctly retained. Then log P is divisible by s² (use analytic series near 1), and

    chi=exp((lambda/s²) log P)

is a well-defined formal series in s,lambda with constant-in-lambda term 1. For the b coefficient the exact removable expression is

    b_j = (lambda/s²) d_j^# · [-log(1-D/16)/D]
            · [ (1-exp((lambda/s²)log(1-D/16))) / (-(lambda/s²)log(1-D/16)) ].   (1)

The first bracket starts at 1/16, the second is the entire function (1-e^{-x})/x. In particular b_j belongs to (lambda/s) times formal series with nonnegative s,lambda and polynomial t coefficients. This is a formal algebraic fact even at D=0; division by a nonzero polynomial in t has NOT been made. Every t→t-s e_j difference of a formal polynomial series is divisible by s. Therefore calD maps lambda^a series with nonnegative variables to lambda^{a+1} series with nonnegative variables, and R_0=1,R_{a+1}=calD R_a satisfies

    R_a in lambda^a · A[t][[s,lambda]].                                      (2)

The original exact formulas at actual h,L are the specializations of (1). Analytic uniformity of finite jets follows from the uniform phase/amplitude inverse and Cauchy; no infinite formal series convergence at large t is asserted.

## 3. Gaussian functional and exact translation Ward identity

Let G_H be the ordinary complex Fresnel Gaussian functional on polynomials, with moments prescribed by the inverse Hessian and correct signature factor (or a vanishing positive Gaussian regulator). Its algebraic integration by parts is

    G_H( (partial_{t_j}+i(Ht)_j) Q )=0                                  (3)

for every polynomial Q. This follows directly by differentiating the Gaussian Fourier generating function, with regularization if desired. Define D_H,j=partial_{t_j}+i(Ht)_j. Coefficientwise in formal s, the exact operator identity

    exp(s D_H,j) Q(t)= exp(i[(t+s e_j)^T H (t+s e_j)-t^T H t]/2) Q(t+s e_j)

follows by differentiation in the formal shift parameter, or by the conjugation D_H,j=e^{-i t^T H t/2} partial e^{i t^T H t/2}. Equation (3) yields G_H(exp(sD_H,j)Q)=G_H(Q), since every nonconstant power gives zero. This applies coefficientwise also to formal series with finitely bounded negative s power (as b has at most s^-1; multiplication by exact differences removes it).

Define the local stationary formal functional

    S(CR)=s^d G_H(V(s,t) R(s t)),

with the Lebesgue normalization absorbed in G_H. The translated integrand C(t+s) b_j(t) R(t) is a Gaussian translation of the full polynomial series V(t)b_j(t-s)R(t-s). The exact invariance just proved therefore gives, coefficientwise,

    S(C(u+h e_j) b_j(u) R(u)) = S(C(u) b_j(u-h e_j) R(u-h e_j)).

Apply this identity to C(1-chi)R in §1. We get the exact formal Ward identity

    S(C R) = S(C chi R) + S(C calD R).                                     (4)

No analytic contour, boundary or unsigned absolute sum is used in this algebraic identity. Iterating,

    S(C chi sum_{a<J} R_a)=S(C)-S(C R_J)
                         =S(C) modulo s^d lambda^J A[[s,lambda]].          (5)

In particular all corrections of fractional powers L/N in the artificial contact localization cancel to every required order if J is large enough. This is stronger than bounding the first correction O(L/N): the principal stationary law is that of the unguarded physical phase/amplitude, with its ordinary integer h expansion. Odd Gaussian moments vanish; even powers yield the standard integer stationary orders in h. The input A may have independent genuine N dependence, which is retained, not identified with a constant.

The same identity works starting from R_0 any analytic physical marker B(u), not just 1. Then calD acts on the FULL relative marker B and powers of b; (2) becomes R_J divisible by lambda^J times analytic jet factors. The exact shifted-root/history re-expansion is required before claiming that actual physical B has these jets; arbitrary nonanalytic masks are not allowed.

## 4. Quantitative application and precise scope

For the native L=N^(1-a'), lambda=N^-a'(1+o1), fix D and choose J so a'J>D plus any required polynomial trace/clock losses. Under all of the following actual proved premises, (5) promotes to the fixed-degree **signed relative** stationary expansion of the unguarded phase:

1. exact hard compact contact restriction and same-target branch reindexing, with actual C ratio and uniformly invertible amplitude A, continued label/deck phase; exact critical holonomy extracted;
2. complete finite correction sum chi sum R_a, with arbitrary inverse-power signed error (not only a pointwise stationary approximation);
3. quantitative signed lattice stationary expansion for each retained correction, including aliases, where the coefficients are obtained by the rescaled Gaussian Taylor expansion in s and lambda with a full relative Wiener remainder. One can expand the finite b_j sum of powers P^r, factor common centered guard strengths L+sum r, and Taylor their small Gaussian matrix parameter lambda_r. This produces the same finite coefficients as (1) by equality of the local analytic Taylor jets; the count is at most O(L^J) and is paid by requesting arbitrary higher fixed accuracy. Fixed centered chart cutoff equal one near stationary contributes no stationary jets. The physical history derivative Taylor terms use their true signed word bounds; they are not silently absorbed into a complex strip.

For clarity the formal identity alone does NOT prove uniform error estimates. If a valid stationary theorem supplies for each term the finite jet expansion to any prescribed O(N^-D) in the appropriate signed norm, expand sufficiently many terms in both s and lambda (each positive degree gives at least min(1/2,a') inverse powers) and retain the actual N-dependent coefficients. At any total finite cutoff only finitely many polynomial jets occur, with fixed-algebra norms bounded from the analytic phase/amplitude assumptions. Equation (5) removes all artificial terms below lambda^J. Thus the resulting native corrected twirl expansion is the stationary expansion of C with cutoff 1 at the true critical point, not with extraneous Gaussian-strength shifts. In dimension two the principal coefficient is the exact physical A(0)|det H|^-1/2 with correct 2pi/Weyl lattice normalization, and genuine next correction is of order h under bounded derivatives. One must still evaluate that A(0), including the exact vertical/feedback and deck ratios; the theorem is not a claim that the actual source-history scalar equals the complete twirl.

This mechanism is applicable far beyond a selected stationary sector, but only after complete signed branch regrouping and alias/remainder estimates. It retains all corrections rather than setting them to zero pointwise. It gives no direct bound on the exceptional rank-one signed cross of two different M-root library projections, and native J2/Sine2 remain open.
