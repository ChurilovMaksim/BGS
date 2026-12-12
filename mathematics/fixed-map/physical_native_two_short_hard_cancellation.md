# Stable-window cancellation in the once-counted two-short-link sector

12 December 2026. **BGS-TRACE-597.**. Same fixed nonlinear map, odd quantization,
Heisenberg clocks, primitive ordered orbit pairs, and annular section as in the
[once-counting theorem](physical_native_two_short_once_counting.md). No smoothing or averaging of the physical map. The use of a
selected sector cannot decide the full BGS trace law.

## Setup and claim

Fix \(d>0,\;0<c<(10\log B_0)^{-1}\), and exterior arcs at least \(\epsilon_*m\),
with \(0<\epsilon_*<1/2\). Keep \(1\le\ell<k\le c\log N\). Write
\((x,y,v,t)=\sqrt{2\pi N}(E_{p_A}^{-1}U,E_{p_B}^{-1}V)\), where \(U,V\) are the
small physical encounter displacements. Let \(J_d=[-2d,-d]\cup[d,2d]\).
Fix \(L>1\) and \(S=(\log N)^L\). Form the ordered unrooted pair set
\(\mathcal H_N(S)\) with unique annular description, good source, and
\[
 x,v\in J_d,\qquad |y|,|t|\le S.
\]
All marks on this set have weight 1. Put
\(H_N(S)=m^2\sum_{(P,Q)\in\mathcal H_N(S)}\overline{\beta(P)}\beta(Q)\).
Then
\[
 |H_N(S)|=O\bigl(N(\log N)^{2-2L}\bigr)=o(N).
\]
For the narrower hard patch \(\mathcal H_N^+\) defined using the same oriented
section and \(|y|,|t|\le1/(16d)\), its corresponding real sum has size
\(\asymp N(\log N)^2\) and is positive. Consequently the real sum on
\(\mathcal H_N(S)\setminus\mathcal H_N^+\) is negative, with opposite leading
subtotal up to \(O(N(\log N)^{2-2L})\). This is an unweighted signed cancellation
within the same exact reconnection topology. It does not show the sign of any
individual pair in the complement.

## Uniform physical reductions with a widening hard window

All points in the box satisfy \(|U|,|V|\le\delta_N=C_d S/\sqrt N\), for a
large fixed \(C_d\). This is still a polylogarithmic enlargement of the
microscopic scale, and its small lifts are unique for all sufficiently large
\(N\). Run the mixed-lag calculation and the once-counting proof with this
\(\delta_N\) in place of their smaller cutoff. We give the error accounting,
since evaluating the frozen integral on its own would not prove the claim.

* The sparse shadowing estimates and linearized ribbons use only the endpoint
  radii and long exterior lengths. Uniform errors in the action exponent are
  \(O(N\delta_N^{2+\gamma}+N\delta_N^2 5^{-\epsilon_*m})\); the scalar
  Gaussian cocycle changes by \(O(\delta_N^\gamma)\) relatively.
* The translated-defect determinant changes by relative
  \(O(\delta_N B_0^{3\ell})\); the branch freezing position errors are
  \(O(\delta_NB_0^{2\ell})\). Thus the error in the scaled moving coordinates
  is \(O(\sqrt N\delta_N(\delta_NB_0^{2\ell})^\gamma)\), and the frozen-phase
  error is \(O(N\delta_N^2(\delta_NB_0^{2\ell})^\gamma)\).
* Injectivity requires \(\sqrt N\Delta^{1+\gamma}=o(1)\) and
  \(\sqrt N\Delta^2=o(1)\) with \(\Delta=C\delta_N B_0^{\lfloor c\log N\rfloor}\).
  These estimates still have fixed power margins by the strict inequality
  on \(c\). The source exclusion of size \(O(N^{-P})\) for arbitrarily large
  fixed \(P\), and the primitive-target exclusions, have the same proofs.

All errors above are power-small up to powers of \(\log N\), uniformly
in the allowed lags. The independent starting-point support has area
\(O(\delta_N^4)\) by the same uniform coarea bound. The Gibbs periodic-to-area
comparison is relative on the padded two-block words; their physical errors
can be made \(O(N^{-P})\) for any prescribed fixed \(P\). To justify the
sharp indicator, compare both above and below by enlarging or shrinking the
box in frozen scaled coordinates by \(N^{-\eta}\), for a sufficiently small
fixed \(\eta>0\). This absorbs frame freezing and padding errors despite
the polylogarithmic width. The frozen boundary strips have four-dimensional
volume \(O(N^{-\eta}(1+S)^2)\) by rectangles; the coarea weights sum to a
bounded value and the Jacobian scale is \((2\pi N)^{-2}\). The integrand has
absolute value at most 1, so that comparison holds for signed or complex
integrals as an absolute error. All errors after multiplying by \(N^2\)
are \(O(N^{-\eta'})\) for some \(\eta'>0\). In particular per schedule the
frozen, scaled kernel is
\[
 \sum_{z\in\mathrm{Fix}F^{k-\ell}}\frac{I_S(h_z)}{|\det(I-DF^{k-\ell}(z))|}
 + O(N^{-\eta'}),\qquad
 I_S(h)=\frac1{(2\pi)^2}\int_{J_d^2\times[-S,S]^2}
               e^{i(-xy-vt+hvy)}\,dx\,dv\,dy\,dt,
 \quad 0\le h_z\le2/5.
\]
All constants are uniform on the compact Heisenberg band, with \(d,L,c,\epsilon_*\)
fixed.

The absolute subtotal before stable integration has size \(\asymp N(\log N)^2 S^2\). Indeed the frozen box has scaled volume bounded above and below by constants times \(S^2\); the interior subbox condition, coarea weights, relative amplitude comparison, sharp boundary estimate, and once-counted multiplicities give the same order for genuine absolute products. This positive comparison applies in both the polylogarithmic and power width regimes.

## Hard-boundary Fourier cancellation

First do the two stable integrations exactly. The numerator becomes
\(4\sin(S(x-hv))\sin(Sv)\), divided by \((x-hv)v\). On each of the four
rectangles making up \(J_d^2\),
\[
 |v|\ge d,\qquad |x-hv|\ge d-\tfrac25(2d)=d/5.
\]
Thus the denominator inverse is uniformly bounded in the derivatives
\(1,\partial_x,\partial_v,\partial_x\partial_v\) on each closed rectangle.
Expand the product of sines into its four exponentials. Their phases are
\(S(\sigma x+(\rho-\sigma h)v)\), with \(\sigma,\rho\in\{-1,1\}\).
Both frequency coefficients are bounded away from zero:
\(|\sigma|=1\) and \(|\rho-\sigma h|\ge3/5\).
Integrate by parts once in \(x\), then once in \(v\), keeping the edge
and corner terms. The estimate \(|I_S(h)|\le C_d S^{-2}\) follows uniformly.

There are \(O(m^2(\log N)^2)\) valid marked cut schedules and \(m\) target
rotations, and the source roots have already been summed. By annular
injectivity exactly \(m^2\) terms per selected unrooted ordered pair
remain, with no schedule duplication. Since \(m\asymp N\), the upper
bound is \(O(N(\log N)^2(S^{-2}+N^{-\eta'}))\), as asserted. The inner
positive patch is the previously certified smaller hard box and is a
subset for large \(N\). Subtraction gives the complementary sign and
cancellation. None of these selected sums is identified with the full
form factor or its discrepancy from Haar.

## A power-width version

For the same conclusion with a power saving, restrict
\(0<c<(20\log B_0)^{-1}\), take \(S=N^{1/100}\), and use
\(\delta_N=C_d N^{-49/100}\). The theorem and the nonstationary phase
estimate are the same, but the explicit shrinking errors below replace the
polylogarithmic argument. With \(\gamma=1/4\) and \(\ell<k\le c\log N\),
\(B_0^{\ell}\le N^{1/20}\), and the independent normalized support mass is
\(O(N^2\delta_N^4)=O(N^{1/25})\). The signed ribbon exponent error is
\(O(N^{-41/400})\) plus an exponentially small term; the determinant relative
error is \(O(N^{-17/50})\). Frame freezing changes the phase by at most
\(O(N^{-31/400})\) and the scaled components by \(O(N^{-35/400})\).
Multiplication by the coarse \(O(N^{1/25})\) rescaled support mass makes each
phase, modulus, and determinant error \(O(N^{-3/100})\) or better. The
frozen boundary thickness \(N^{-1/20}\) costs \(O(N^{-3/100})\) after scaling.
For injectivity, \(\sqrt N\Delta^{1+\gamma}=O(N^{-1/20})\) and
\(\sqrt N\Delta^2=O(N^{-19/50})\). A small fixed change of multiplicative
constants does not affect these power inequalities. The same Gibbs and
exceptional-pair bounds hold since every Hölder cost is polynomial. It follows
that \(H_N(N^{1/100})=O(N^{49/50}(\log N)^2)\), with the matching negative
complement of the positive hard patch. This remains a selected deterministic
sector, not a random-matrix law.
