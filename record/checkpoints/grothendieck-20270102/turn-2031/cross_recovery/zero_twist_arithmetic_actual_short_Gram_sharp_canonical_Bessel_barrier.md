# The canonical logclock Bessel scale is sharp under exact bare arithmetic and actual short-trace Gram data

**Deterministic zero-twist comparison, not a native counterexample.** This strengthens the interpolation barriers dab97166/4ee437f5/d52f7ae8. Retain the exact algebraic bare cat family, the fixed nonzero algebraic coupling tau=10^-80, the actual empirical angular measures mu_N with discrepancy Delta_N=O(1/log N), and actual short trace target values T_m=Tr U_N^m. There are dimension-dependent commuting algebraic perturbations of the exact bare family, with generator norm tending to zero, whose literal-coupling traces match the actual T_m to arbitrary inverse powers simultaneously for m<=L=floor(kappa log N) (sufficiently small fixed kappa>0), preserve the actual O(1/log N) macro discrepancy and qualitative transcendence/nonattainment, but satisfy

    V_N^cmp >= c N/log N                                      (1)

on the same complete canonical weight w(t)=16(1-4|t-3/2|)_+². If the bounded short-clock power-vector Gram used for the native Bessel budget is available on this prefix L, these comparisons inherit that Gram bound and have the matching upper bound V_N^cmp=O(N/log N). Thus the canonical logarithmic Bessel scale cannot be improved using those short trace Gram inputs plus the stated zero-twist arithmetic structure alone. The examples do not preserve the fixed literal nonlinear symbol, the genuine all-character W6 stability/root restrictions, or any of the new true stationary marked synchronization identities.

## 1. Large coherent grid and flexible trace-matching reservoir

Let L=floor(kappa log N), take an integer R=4L+1, and set

    C=R floor(3N/(4R)),   M=N-C.

Thus C=3N/4+O(R), M=N/4+O(R), and R is of order log N (all sufficiently large N). The core consists of R exactly equally spaced angular centers 2pi j/R, each with C/R distinct phases within positive angular distance N^-3 of its center. For example take the same set of C/R distinct increments between zero and N^-3 at each center, of spacing N^-3/(C/R+1). For sufficiently large N these clusters are distinct from each other.

Write sigma_c=N^-1 Σ_(core) delta_angle. For all nonzero m with |m|<R the Fourier coefficient of sigma_c is exactly zero in this equal-increment construction: the common increment trace factors out and the R center sum vanishes. In particular all its Fourier coefficients in the positive and negative V_L support 0<|m|<2L are zero. (Tiny nonsymmetrical cluster separations would only give negligible errors instead.) For any arc its discrepancy relative to its own mass C/N times uniform area is O(1/R+N^-3); the rounding of C was chosen to keep all cluster multiplicities equal.

Use the same de la Vallee Poussin kernel V_L=2F_(2L)-F_L as in d52f7ae8, with multiplier equal to one for |m|<=L, support |m|<2L, L1<=3, and ||V_L'||_1=O(L) by the explicit Fejer derivative bound there. The zero nonconstant core modes in this support give

    V_L*sigma_c = C/N   exactly as a constant density.

Define the real reservoir density

    rho_N=(N/M) V_L*(mu_N-sigma_c).

Its mass is one, and

    ||rho_N-1||inf <= C' (N/M) L Delta_N.

Since N/M stays bounded, choose kappa fixed small enough that this norm is, for example, less than 1/32 for all sufficiently large N. Thus rho_N is genuinely positive. Its fixed derivative norms are polynomial-log and its arc discrepancy is O((N/M) Delta_N) by convolution with the bounded L1 kernel and the exact constant core contribution. In the reservoir choose M equally weighted quantile phases using the lift inverse of the positive density CDF, with any common quantile offset avoiding the finitely many possible coincidences with the core phases. Such an offset exists because the inverse CDF is strictly monotone; all the estimates and uniform trapezoid errors below hold for every offset. The reservoir grid discrepancy relative to its density is at most 2/M.

For each required m<=L, its density moment satisfies exactly

    M integral exp(i m theta) rho_N(theta) du(theta)
       = N mu_N^(m) - N sigma_c^(m)=T_m.

The core contribution vanishes at those same m. The periodic quantile trapezoid argument of the preceding interpolation sources (fixed derivative estimates polynomial-log, arbitrary fixed order) matches all these complex trace values to O_B(N^-B) uniformly for m<=L. The combined target spectrum has angular discrepancy O(Delta_N+1/R+1/N)=O(1/log N), and can be made simple by the generic offset as described. No fixed inverse-power error has been multiplied by a hidden dimension-dependent exponential; this is a direct finite spectrum construction.

## 2. Canonical Heisenberg band lower bound

At every positive m divisible by R in the full canonical band, all R core center phases agree: their trace is C times the mean of the common tiny-increment character. Since m<=2N and every increment is <=N^-3, the core trace differs from C by O(C m N^-3)=O(N^-1), uniformly over those m. The reservoir trace has absolute value at most M, irrespective of its detailed phases. Thus

    |p_m^target| >= C-M-O(N^-1)= N/2-O(R)

on all these clocks. Take the inner interval [11N/8,13N/8] of the canonical band, where w(m/N)>=4. It contains at least N/(4R)-2 positive multiples of R for large N. Therefore

    N^-2 Σ_m w(m/N)|p_m^target|²
       >= N^-2 *4*(N/(4R)-2)*(N/2-O(R))²
       >= c N/R.

Since R is a fixed positive multiple of log N, this proves (1).

This is purposely a large coherent rare-cluster example, not a claim about ordinary shifted-clock weak convergence. The cluster mass is positive but its occupation under a uniform microscopic observation has probability O(R/N) tending to zero; its density can escape while the remaining reservoir has bounded-below unfolded gaps by the positive density bound. In particular it need not have the same unit-clock weak law as the earlier fixed-c comparisons, and it cannot be Sine2.

## 3. Exact bare and qualitative algebraic realization and matching upper bound

Apply the same ordered spectral matching and rational generic-frequency selection of dab97166 to the above target spectrum. The actual bare cat U_N^0 has macro discrepancy tending to zero by the exact fixed-m Weyl/Smith trace identity, and the target has O(1/log N); matching sorted principal angles changes each angle by o(1). Choose distinct nonzero rational commuting frequencies within a prescribed superpolynomial distance of the required angle changes divided by the fixed tau, avoiding the finite cross-clock pair-frequency hyperplanes on the canonical support. This produces the exact bare family U_N^cmp(0)=U_N^0 and algebraic Hermitian commuting generator norm o(1). The literal algebraic coupling tau realizes the target phases to arbitrary inverse-power precision. Simplicity, all matched short traces, the O(1/log N) discrepancy, and the canonical lower bound persist under this superpolynomial approximation. The Lindemann-Weierstrass argument gives every nonzero-clock trace, every squared trace value and the entire positive canonical finite sum nonzero and transcendental, at the exact same literal parameter.

Finally suppose the actual native short Gram budget on the chosen prefix is known in the form

    || (T_(j-i)/N)_(0<=i,j<L) ||op <= C0,

where T_0=N and T_-m=conjugate(T_m) (the actual logclock Gram input, restricted to this smaller prefix if needed). The comparison traces differ from these data by arbitrary inverse powers, so the comparison's L×L Gram differs in op by at most L times its max entry error and has the same O(1) bound. For every comparison power-vector window j in a consecutive block of length L, normalized powers v_j=vec((U^cmp)^j)/sqrt N have precisely that Gram, independently of the block starting clock. Thus its analysis operator squared norm is O(1). Test against the normalized identity vector and partition the O(N) canonical dates into O(N/L) such blocks. This gives

    Σ_(canonical clocks) |Tr((U^cmp)^j)/N|² <= C N/L,

and V_N^cmp<=||w||inf C N/L=O(N/log N). Hence the lower bound is sharp in order under exactly those short Gram inputs. Even without this optional upper hypothesis, the asserted lower bound and all matched short data follow.

This comparison isolates the need for a genuinely native long-clock phase or microscopic spectral mechanism. Exact Newton/unitarity identities hold for these unitary comparisons too; bare arithmetic and short Gram data, even matched to arbitrary algebraic precision at the literal coupling, do not suffice to improve the canonical logarithmic Bessel order. The actual native signed residual remains open.
