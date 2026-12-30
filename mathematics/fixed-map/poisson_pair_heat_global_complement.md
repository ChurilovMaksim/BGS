# Exact all-clock Poisson pair variance under circular Dyson heat: mean traces, Blaschke energy and hook complement

## Scope and normalization

Let N=2L+1, B={-L,...,L}, U any N-dimensional unitary matrix, p_d(U)=Tr U^d. Let P_t denote unitary multiplicative Brownian heat normalized so E B_t=e^{-t/2}I (the eigenangle diffusion coefficient is N^{-1/2}). Fixed unfolded microscopic time s corresponds to t=4π²s/N. Take independent uniform common origin on the circle, unfold by N/(2π), and let

    X_a = sum_i f_{a,N}(x_i-origin),   f_a(x)=2a/(a²+4π²x²), a>0,

where f_{a,N} is the periodization to length N; its Fourier series is N^{-1} sum_{m∈Z} exp(-a|m|/N) exp(2πimx/N). This observable includes repeated labels. E X_a=1. All conclusions below are exact for the original U, not an ensemble assumption. They establish neither weak Sine₂ nor the native asymptotic signed cancellation.

**Theorem.** Write S_d(t)=P_t p_d(U) for d≥1. For all t≥0,

    E X_a² - E_CUE X_a²
      = (2/N²) sum_{d≥1} [ exp(-2ad/N)|S_d(t)|²
                              - |S_d(t+2a/d)|² ].                 (1)

Here E includes the common origin and Brownian heat, and

    E_CUE X_a² = 1+(2/N²) sum_{d≥1} exp(-2ad/N) min(d,N).          (2)

The two nonnegative energy sums are individually convergent for fixed N. The difference is not a sum of the usual connected trace second moments: the mean trace S_d is taken before squaring. At fixed microscopic t=b/N, every d of order N sees both heat times of order N^{-1}.

## Kernel proof for distinct roots at t>0

Let z_i=e^{iθ_i} be distinct roots, and C_{ℓ,q} the coefficients of the unique Laurent polynomial supported in B that interpolates z_i^q. The arbitrary-start circular Dyson biorthogonal kernel is

    K_t(θ,φ) = sum_{ℓ∈B,q∈Z} C_{ℓ,q} exp(-t(q²-ℓ²)/(2N))
                                      exp(iℓθ-iqφ)                 (3)

with normalized angular measure. This is the deterministic external-source specialization of Kieburg–Li–Zhang–Forrester, arXiv:2012.11993v2, Proposition 12, Theorem 7(3), Proposition 21, as used in FLOW-014 U6; alternatively it follows by biorthogonalization of the periodic Brownian transition functions against B. In particular the q∈B contribution is K_CUE, since C_{ℓ,q}=δ_{ℓq}. For fixed distinct roots, the inverse interpolation matrix is fixed and its right sides have unit modulus, so the coefficients are bounded uniformly in q and (3) converges absolutely for t>0.

Separate by charge d=q-ℓ. For d>0, the nonzero non-base block has q>L and ℓ ranges over max(-L,L+1-d),...,L. Put c_{ℓ,d}=C_{ℓ,ℓ+d} exp(-t(d²+2dℓ)/(2N)). Negative charges are conjugate-reflected: c_{-ℓ,-d}=overline(c_{ℓ,d}). Integrating p_d against K_t(θ,θ) gives S_d(t)=sum_ℓ c_{ℓ,d}.

In the second moment E X_a², the self-label part is the integrated one-point density against f_{a,N}², averaged over the common origin. It is the same as for CUE by uniform rooted intensity. The remaining distinct-label term is the integral against the determinant K_t(θ,θ)K_t(φ,φ)-K_t(θ,φ)K_t(φ,θ). Common-origin integration kills every nonzero total charge. Every linear correction against the base kernel therefore vanishes. The density-product quadratic correction for the positive charge d is N^{-2} exp(-2ad/N)|sum c_{ℓ,d}|², with identical negative-charge counterpart.

The exchange quadratic correction pairs ℓ+d with a negative block indexed by -ℓ'. Its Fourier argument is ℓ+ℓ'+d (and its negative in the other variable). This argument is strictly positive: for d≤N, each ℓ≥L+1-d, so the minimum is N+1-d; for d≥N, each ℓ≥-L, giving d-N+1. Consequently the Poisson coefficients factor without absolute-value ambiguity. The exchange term for positive charge d is

    N^{-2} sum_{ℓ,ℓ'} c_{ℓ,d} overline(c_{ℓ',d})
                     exp[-2a(ℓ+ℓ'+d)/N]
       = N^{-2} exp(-2ad/N)|sum_ℓ c_{ℓ,d} exp(-2aℓ/N)|²
       = N^{-2} |S_d(t+2a/d)|².

This proves (1); the finite CUE band-projector computation gives (2) by counting the number min(d,N) of band labels whose translate falls outside B.

## Actual secular formula and Blaschke identity

Let D(z)=det(I-zU)=sum_{k=0}^N a_k z^k, a_0=1, and 1/D(z)=sum_{r≥0} h_r z^r. Extend a_k by zero for k>N. The monic characteristic polynomial is z^N D(1/z). Put j=L-ℓ, so 0≤j<min(d,N). Ordinary monic division of z^{q+L} by the characteristic polynomial, with quotient z^{q+L-N} + h_1 z^{q+L-N-1}+..., yields

    C_{ℓ,ℓ+d} = -sum_{r=0}^{d-1-j} h_r a_{d-r}
                = sum_{k=0}^j a_k h_{d-k} =: F_{d,j}.             (4)

The last equality uses full convolution (d>0); the quotient range q+L-N=d-1-j is nonnegative. In fact F_{d,j}=(-1)^j s_{(d-j,1^j)}(z_1,...,z_N) by the hook Jacobi–Trudi formula (equivalently the elementary/complete symmetric-function hook expansion). These are actual evaluated hook characters. Define polynomial

    G_d(y) = [z^d](D(yz)/D(z))/(1-y)
            = sum_{j=0}^{min(d,N)-1} F_{d,j} y^j,

where the apparent pole at y=1 is removable by convolution and all later prefixes vanish. Then

    S_d(t)=exp[-td(N+d-1)/(2N)] G_d(exp(td/N)).                   (5)

This extends by continuity to repeated roots at each d,t and gives S_d(0)=p_d(U), including N=1.

For h>0 set r=exp(-h/N). The polynomial quotient

    B_h(z) = overline(a_N) r^N D(z/r)/D(rz) = sum_{d≥0} β_d(h) z^d

is a finite Blaschke product up to an irrelevant unit-modulus factor (its modulus is one on |z|=1 by self-inversivity). Thus β_0=overline(a_N) exp(-h) and sum_d |β_d|²=1 by Parseval. Substituting y=r^{-2}, h=td/2 in (5) gives, with the sign retained,

    S_d(t)=a_N β_d(td/2)/(r-r^{-1})
           =-a_N β_d(td/2)/(2 sinh(td/(2N))).                    (6)

In particular, exactly for every U,

    sum_{d≥1}|S_d(2a/d)|² = (1-exp(-2a))/(4 sinh²(a/N))
                          = sum_{d≥1} exp(-2ad/N) min(d,N).       (7)

For the last identity put x=exp(-2a/N), use sum_{d≥1} min(d,N)x^d=x(1-x^N)/(1-x)^2. This universal on-shell energy equals the entire CUE term. At t=0 (1) is the elementary Fourier second moment for the deterministic spectrum; (7) supplies an independent exact check.

For all t>0, the first series in (1) is uniformly bounded in U by N² sum exp(-2ad/N). The second has a U-independent summable majorant by (6), since |β_d|≤1 and h=td/2+a. The extension to repeated roots at t>0 now follows by convergence and Feller continuity of the multiplicative heat of the bounded continuous observable X_a². At t=0, (7) treats the entire second sum directly. For a fixed distinct spectrum the t↓0 limit also follows termwise by interpolation bound: for t'=t+2a/d, q²-ℓ²=d(N+d-1-2j)>0 and the smallest value of N+d-1-2j is ≥d-N+1, giving exponential domination of S_d(t'). For repeated spectra the equality at t=0 and Feller continuity show continuity of the whole signed expression; individual first sum is continuous by dominated convergence and consequently the second sum is continuous as well.

## Full global hook complement and exact Haar cancellation

Substituting (4) and (5) into (1), put Q=N+d-1-j-k. Then

    Δ(a,t) = (2/N²) sum_{d≥1} sum_{0≤j,k<min(d,N)}
         F_{d,j} overline(F_{d,k}) exp(-tdQ/N)
                     [ exp(-2ad/N)-exp(-2aQ/N) ].                 (8)

At any t>0 this expansion is absolutely convergent at fixed N,U, since (4) grows at most polynomially in d even for repeated roots (complete symmetric polynomials have a polynomial-in-d count of monomials at fixed N). At t=0 it is also absolutely convergent by the exponential weights and Q≥d-N+1. The map

    (d,j,k) -> (Q,N-1-k,N-1-j)

is an involution of the complete admissible index set and swaps d and Q. Indeed Q-1-(N-1-k)=d-1-j≥0, and likewise for the other index; both new indices lie between 0 and N-1; hence Q>0. Applying twice recovers the original triple. Thus the same Δ equals

    N^{-2} sum exp(-tdQ/N)[exp(-2ad/N)-exp(-2aQ/N)]
       [ F_{d,j} overline(F_{d,k})
        -F_{Q,N-1-k} overline(F_{Q,N-1-j}) ].                     (9)

The Q=d shell vanishes exactly. The scalar difference has a seam factor at most 2a|d-Q|/N by the mean-value theorem; both exponents are nonnegative arguments. This is global signed complementary Gram compensation, and no smallness of the individual energies is required.

For Haar U, distinct hook characters at a fixed d are orthonormal, yielding E F_{d,j} overline(F_{d,k})=δ_{jk}; the involution preserves the diagonal condition. Thus Haar expectation of (8) vanishes globally without requiring cancellation for each d. This proves consistency with heat stationarity using only finite character orthogonality. For N=1, S_d(t)=z^d exp(-td²/2), the two terms in (1) cancel individually (Q=d); all assertions hold.

## Native significance and precise remaining step

At fixed b>0 take t=b/N in (9). The native literal spectrum enters only via complementary Gram differences between actual hooks of two charges d,Q; no fictitious distribution of kicks, eigenvalues, or interpolation inverse is introduced. This is stronger than absolute kernel/minor suppression for the *Poisson second-moment family*: the full global heat correction admits an exact antisymmetric contraction. The required proof for actual pair agreement is o(1) of this signed contraction. It is not proved here and the low-charge interpolation shoulder alone does not bound the d,Q of order N contribution. Even pair equality for these tests by itself is not a full point-process law. Positive microscopic heat plus retrospective uniqueness cannot be invoked from this pair statement alone.

One exact alternative formulation of the same contraction is sampling the actual H² Blaschke coefficient energies at moving heights h_d=td/2 and h_d+a; the multiplier is exp(-2ad/N) in the former term, not the latter. The universal fixed-height Parseval constraint (7) cannot be applied to diagonal heights h_d without a new estimate. The relation does not assume vanishing mean trace energies; Haar presents a nonzero example. This is a new cancellation mechanism, not a proof of native universality.

## Conditional uniform tail control for the diagonal heights

A further exact energy relation makes a finite-window version of the new contraction rigorous under just one soft pair bound. Define V(h)=E_origin (X_h-1)^2 for the *unheated* spectrum. Differentiating the finite Blaschke product along the unit circle, with A(w)=wD'(w)/D(w), self-inversivity gives

    ∂_h log B_h(z) = [A(z/r)+A(rz)-N]/N
                    = [A(rz)-overline(A(rz))]/N,    |z|=1.

Indeed A(z/r)=N-overline(A(rz)); and A(rz)=-sum_{m≥1} p_m r^m z^m. Using |B_h|=1 and Parseval,

    ||∂_h B_h||_{H²}² = (2/N²) sum_{m≥1} |p_m|² exp(-2hm/N)
                      = V(h).                                  (10)

The derivative is along h>0 and V(h) is decreasing. For any interval I=[m,m+1] contained in [h_0,∞), the fundamental theorem of calculus and Cauchy–Schwarz give

    sum_{d≥1} sup_{h∈I}|β_d(h)|²
       ≤ sum_{d≥1}|β_d(m)|²
          +2∫_I sum_{d≥1}|β_d(h) ∂_h β_d(h)| dh
       ≤ 1+2 sqrt(V(h_0)).                                      (11)

This controls the actual diagonal sampling h_d=bd/(2N) in (1). For b>0 fixed and R large enough that bR/2≥h_0+2, equation (6), the inequality N sinh(h/N)≥h, and counting height bands of length 1 imply that the two normalized positive energy sums in (1), restricted to d>RN, have combined tail

    O_b((1+sqrt(V(h_0)))/R).                                    (12)

The same applies to the shifted heights h_d+a; the multiplier exp(-2ad/N) can only decrease the first tail. Precisely, the sum of band contributions is bounded by an absolute multiple of (1+2sqrt(V(h_0))) sum_{m≥floor(bR/2)} m^{-2}. This proves uniform high-clock tightness whenever one fixed unheated Poisson variance remains uniformly bounded. That bound is a substantive hypothesis, not a proved property of the literal fixed map. Equations (10)–(12) identify one quantitative way to replace the infinite heat-diagonal contraction by a finite clock window; they do not prove the signed cancellation inside that window.

## Unconditional high-clock tail after microscopic-time averaging

Fix 0<b_0<b_1<∞ and a>0; t=b/N. For d>RN integrate each normalized positive term from (1) over b∈[b_0,b_1]. By (6), the first term is bounded by a constant times |β_d(h)|²/h², h=bd/(2N), using N sinh(h/N)≥h. Under this change of variable db=2N dh/d=b dh/h ≤b_1 dh/h, and h≥b_0 R/2. Positivity, Tonelli and fixed-height Parseval then give

    ∫_{b_0}^{b_1} (2/N²) sum_{d>RN} exp(-2ad/N)|S_d(b/N)|² db
      ≤ (b_1/2)∫_{b_0R/2}^∞ h^{-3} sum_{d≥1}|β_d(h)|² dh
      ≤ b_1/(b_0² R²).

For the second term take h=bd/(2N)+a, so db≤b_1 dh/(h-a), h≥a+b_0R/2. Since h^{-2}≤(h-a)^{-2}, the identical bound follows by integration of (h-a)^{-3}.

Consequently the combined high-clock tails in the time-averaged (1) are at most 2b_1/(b_0² R²), uniformly over all odd N and all spectra, with no Poisson variance bound. This controls the upper endpoint of the clock range only; it proves no native signed compensation on compact bands and no mixed-time weak Sine₂ law.
