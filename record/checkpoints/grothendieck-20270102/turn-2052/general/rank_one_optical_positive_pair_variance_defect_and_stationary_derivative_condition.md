# Positive pair variance defect in the exact radial optical generator

Companion to Pair73e8547d797d236a6b88b30ad8c0dadf0a4fe7931f3924d2cee0e0c94f8ce145 (independent scoped PASS). This is an exact deterministic finite spectral formula and a positivity-resolved stationary condition for the co-radial single ratio. It applies to the actual Haar generator, hence to the actual broad normalized Gaussian implementation by that source's established comparison. It does NOT prove native stationarity or any asymptotic factorization of spectrum-dependent pair terms.

## 1. Radial optical production and exact pair variance

Fix 0<h<H, put s=e^-h/N, r=e^-H/N, so 0<r<s<1. Use a single actual common origin, write ζ_i=e^(i(theta_i−Theta)) for its unit spectral points (include any fixed common offset), and let
    f=F_(s,r)=(r/s)^N |D_U(s e^-iTheta)/D_U(r e^-iTheta)|².
The normalizing power is the original e^-(H-h), so 0<f≤1. Let L(h,H)=E_Theta f. Define
    H_(t,i)=(1+t ζ_i)/(1−t ζ_i),  h_(t,i)=Re H_(t,i)
                    =(1−t²)/|1−t ζ_i|²,
    Q_h=N^-1Σ_i h_(s,i),  Q_H=N^-1Σ_i h_(r,i).
For the normalized Haar port let p_i=|<ψ_i,v>|², a Dirichlet(1,...,1) probability vector in any chosen eigenbasis. Set h_i=h_(r,i)>0 and
    Δ_i=rζ_i/(1−rζ_i)−sζ_i/(1−sζ_i).
Then the Hardy production of 73e8547d for q=1 is exactly 4pi f times
    P_v = |Σ_i p_i Δ_i|²/(Σ_i p_i h_i).
Define the nonnegative pair variance defect
    D_v = [Σ_(i<j) p_i p_j h_i h_j |Δ_i/h_i−Δ_j/h_j|²]/[Σ_i p_i h_i].
The elementary weighted variance identity gives exactly
    P_v = Σ_i p_i |Δ_i|²/h_i − D_v.                          (1)
It is not a diagonal scattering-count truncation. It retains all distinct spectral label interactions with an explicit positive sign after extracting the independent one-label upper production. The lower Jensen bound is
    E_v P_v ≥ |N^-1Σ_i Δ_i|²/Q_H,                           (2)
by Cauchy in the port probability with denominator Σ p_i h_i, while (1) gives the upper bound E_v P_v≤N^-1Σ |Δ_i|²/h_i. Both are exact without any estimate of spectrum.

For co-radial probes direct Möbius arithmetic gives
    |Δ_i|²/h_i = γ h_(s,i),
    γ=(s−r)²/[(1−r²)(1−s²)],
    Δ_i/h_i=(r−s)(ζ_i−r)/[(1−r²)(1−sζ_i)].
Subtracting the last expression at i and j gives
    h_i h_j |Δ_i/h_i−Δ_j/h_j|²
      =(s−r)²(1−rs)² |ζ_i−ζ_j|² /
          (|1−rζ_i|² |1−rζ_j|² |1−sζ_i|² |1−sζ_j|²).       (3)
In particular the variance is zero exactly on collapsed supported spectral phases (apart from the zero radial difference); there is real pair geometry in the positive defect.

The exact radial derivatives are ∂_h f=f Q_h and ∂_H f=−f Q_H (the e^-(H-h) normalization cancels the −1 terms). The optical generator therefore satisfies
    J_Haar(f;U)/(2pi)=(1+2γ)∂_h L + ∂_H L − 2 E_(Theta,v) f D_v.   (4)
Moreover, if a_m are the analytic Fourier coefficients of the co-radial determinant ratio D(s z)/D(r z), common-height shifting t multiplies them by e^-tm/N. Hence
    (∂_h+∂_H)L = −(2/N)(r/s)^N Σ_(m≥1) m |a_m|² ≤0.       (5)
This is a deterministic negative coherent drift, exact at every finite unitary after common-origin averaging. Together (1),(2),(4),(5) give both an upper and a lower positive production bound with no unknown sign of the individual jump terms.

## 2. Integrate the Dirichlet denominator exactly: positive spectral pair kernel, no port

Represent p_i=E_i/S where E_i are independent mean-one exponentials, S=Σ E_i. For i≠j, use two positive Laplace integrals:
    E[p_i p_j/(Σ p h)]
      = E[E_i E_j/(S Σ E h)]
      = ∫_(t,y≥0) Π_l(1+t+y h_l)^-1
              [(1+t+y h_i)(1+t+y h_j)]^-1 dt dy.
Tonelli is legitimate because every quantity is nonnegative. Substitute y=(1+t)u, and integrate (1+t)^(-N-1) over t to obtain the exact one-dimensional identity
    E[p_i p_j/(Σ p h)]
       = (1/N) ∫_0^∞ Π_l(1+u h_l)^-1 [(1+u h_i)(1+u h_j)]^-1 du.    (6)
(The same-index formula has the factor two but is not needed in D_v.) This identity works for repeated eigenphases because it is a finite Dirichlet identity in any basis.

Parametrize u by a deeper radius 0<rho≤r:
    rho+rho^-1 = r+r^-1+u(r^-1−r).
Then exactly
    |1−rζ|²+u(1−r²)=(r/rho)|1−rho ζ|²,
    Π_l(1+u h_l)^-1 = (rho/r)^N |D_U(r e^-iTheta)/D_U(rho e^-iTheta)|²
                       = F_(r,rho).
The extra two factors in (6) equal (rho/r)^2 |1−rζ_i|² |1−rζ_j|² /
                          [|1−rhoζ_i|² |1−rhoζ_j|²].
Their numerator cancels the r denominators of (3). Multiplying by the existing f=F_(s,r) also gives the exact telescoping determinant ratio f F_(r,rho)=F_(s,rho). Finally
    (rho/r)^2 |du| = (1−rho²)/[r(1−r²)] d rho.
Consequently the weighted variance defect in (4) is the fully deterministic **positive spectral pair integral**
    E_(Theta,v) f D_v
     = (s−r)²(1−rs)²/[N r(1−r²)]
       ∫_0^r (1−rho²) E_Theta [ F_(s,rho)
             Σ_(i<j) |ζ_i−ζ_j|² /
               (|1−sζ_i|² |1−sζ_j|² |1−rhoζ_i|² |1−rhoζ_j|²) ] d rho.   (7)
All factors are nonnegative; all manipulations are finite-dimensional positive integrals, not interchanges of unbounded limits. The lower endpoint is harmless by the exponential radius factor of F. The pair sum has the alternate exact low-rank expression
    (Σ_i A_i)²−|Σ_i A_i ζ_i|²,  A_i=[|1−sζ_i|² |1−rhoζ_i|²]^-1.
Thus it is computable by two actual spectral fields. No randomized port or absolute Hilbert gauge remains; the only probability is the original common origin. Equation (7) is a positive resolution of the UNKNOWN optical balance into true spectral-gap data, not a proof of its value.

## 3. Necessary stationary inequalities and second derivative at fixed N

From (2),(4)–(5), any exact stationarity for this family would imply
    0 ≤ −(∂_h+∂_H)L ≤ 2γ ∂_h L,
    −(∂_h+∂_H)L ≥ 2 E_Theta f |N^-1Σ Δ_i|²/Q_H,
and more precisely
    (1+2γ)∂_h L+∂_H L = 2 times the positive integral (7).     (8)
For the native actual broad physical probe, if its full generator were o(1) at fixed h,H, the proved comparison transfers these equations and inequalities with o(1) errors. Every fixed positive height is admissible without count UI; the finite formula itself needs none. Equation (8) provides a deterministic positive optical-defect condition, rather than a claim that the unequal scattering channels vanish individually.

A second-order diagnostic is available at each fixed N, with NO exchange of N→∞ and height difference. Let H=h+d, d→0; using ∂_h log determinant,
    f=exp(-∫_0^d Q_(h+t) dt),
    L=1−d+d²/2 E Q_h²+O_N(d³),
because the exact origin mean of Q_h is one and its derivatives have zero mean. Write H_v(h)=Σ p_i H_(s,i). The production difference Δ_v= b_(h+d,v)−b_(h,v)=d ∂_h H_v/2+O_N(d²). Therefore
    lim_(d→0) J_Haar(F_(h,h+d);U)/(pi d²)
       = ∂_h E Q_h² + E_(Theta,v) |∂_h H_v|²/Re H_v.          (9)
The first term is negative and explicit:
    E Q_h² =1+(2/N²) Σ_(m≥1) e^-2hm/N |Tr U^m|²,
    -∂_h E Q_h²=(4/N³) Σ_(m≥1) m e^-2hm/N |Tr U^m|².
The Dirichlet weighted Jensen upper bound on the second term is
    E |∂_h H_v|²/Re H_v ≤ 4 s²/[N²(1−s²)²].
This follows either by differentiating (1) at fixed N or directly by Cauchy in p and |∂_h H_(s,i)|²/h_(s,i)=4 s² h_(s,i)/[N²(1−s²)²], followed by common-origin mean one. A corresponding lower bound is the Jensen expression with the unmarked H mean. If zero second-order production were established, it would force the explicit Poisson-weighted high-clock trace-energy inequality
    (1/N³) Σ_(m≥1) m e^-2hm/N |Tr U^m|² ≤ s²/[N²(1−s²)²].
This is a necessary diagnostic, not a claimed native bound from fixed-height comparison alone: (9) is a finite-N expansion and its O_N constants need not be uniform without additional hypotheses. The finite positive-height relation (7)–(8) avoids that issue entirely. In particular no count UI, derivative interchange or escaped gauge is smuggled into the asymptotic fixed-height statement.

## 4. Scope

This extends the single-ratio optical Hardy Ward by an exact positive distinct-label variance defect with all port weights integrated out as true determinant ratios and true pair differences. The actual broad-port comparison transfers its finite-height balance under the already verified short QE assumptions, but does not show that balance is zero. No pointwise optical cancellation, universal sign of the full generator, microscopic count law, or J2 closure is claimed. The exact native missing input is the equality of the deterministic radial derivative combination and the positive pair integral (7), not merely vanishing of one optical term.
