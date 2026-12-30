# Complete positive-time compact-band pair family determines the original single-probe Blaschke probabilities

**General scope.** Let arbitrary deterministic or random unitary spectra rooted at uniform origin. Assume for every fixed microscopic s>0 and every continuous compact frequency weight w on (0,∞) their actual circular heated pair energies converge to the finite-CUE limiting value ∫w(u)min(u,1)du. No original weak-law hypothesis, intensity preservation, count UI, or native premise is assumed. Then their actual unheated Blaschke coefficient probability μ_{N,a}=Σ|β_j(a)|²δ_{j/N} converges for every fixed a>0 to the explicit CUE single-probe measure below. In consequence every original one-point positive determinant-ratio expectation at every pair b>a is the sine reference, and every original weak subsequential limit has spatial intensity one a.s. This does not identify joint shifted ratios or the full Sine₂ law, and no heated pair premise is proved for the native map. The result is a scalar inverse of the complete pair family; it does not assert such an inverse from a single time or one canonical tent.

## 1. Unfreeze the moving radial shape by integrating positive microscopic times

Use the exact finite heated linear-clock identity from the established Blaschke lower-channel theorem (k=2π²s, a_p=k p/N, u_p=p/N):

 E|Tr(B_{4π²s/N} U_N)^p|² = |β_p(a_p)|²/[4sinh²(a_p/N)] + N S_{N,a_p}(u_p),
 S_{N,a}(u)=∫ min(u,v) μ_{N,a}(dv).

The probability measures μ_{N,a} have mass and mean one exactly; when starting spectra random take their averaged versions throughout (the identity is linear in them). For every compact positive s interval and compact u band away from zero, the recent univalent subordination theorem bounds N^-2 Σ E|p_p(heated)|² uniformly over spectra and s. Let F(u,a) be a continuous compact test supported in a rectangle strictly inside (0,∞)^2. In the pair energy formula at each s choose w_s(u)=2π² u F(u,2π²s u), a continuous compact u weight. Its active s range is compact and positive because both coordinate supports stay away from zero. By the assumed pointwise convergence for each such weight and the just-stated uniform compact-band cap, dominated convergence allows integration in s. Now for each p substitute a=2π² s u_p, da=2π²u_p ds. We get exactly

 ∫ da [∫_{u>0} F(u,a)/(4N² sinh²(a/N)) μ_{N,a}(du)
          + (1/N)Σ_{p≥1} F(u_p,a) S_{N,a}(u_p)]
        → ∫∫ F(u,a) min(u,1) du da.                       (1)

There is no moving diagonal left in this identity: the time integration has fixed the shape parameter within each inner probability. All sums are finite for the test, so Tonelli/Fubini legitimate even for signed F. The N dependence of admissible w_s is absent.

## 2. Compactness, exact radial probability equation and solution

The prior radial modulus theorem gives uniformly in N and starting spectra ∑_j ||β_j(a)|²−|β_j(a')|²|≤C√|a−a'| on each fixed positive height interval (via Herglotz weak-L1), hence the averaged μ_{N,a} are equicontinuous in total variation there. Tightness follows from their exact mean one and total mass. From every subsequence extract a further subsequence with μ_{N,a}→μ_a weakly for every a>0, locally uniformly in bounded-Lipschitz topology by equicontinuity and a countable dense set. The limiting μ_a are probabilities (tightness), mean at most one by Fatou; no moment UI is assumed. The family is weakly continuous in a. Since min(u,v) is bounded continuous in v and 1-Lipschitz in u, S_{N,a}(u)→S_a(u)=∫min(u,v)μ_a(dv) uniformly for u,a in compact sets. For example combine finite nets in u,a with the equicontinuity and Lipschitz bounds. Also N² sinh²(a/N)→a² uniformly on positive compact height intervals. Passing in (1), including Riemann convergence of the second term, gives in distributions on the positive quadrant

 (1/(4a²)) μ_a(du)da + S_a(u)du da = min(u,1)du da.

Weak continuity in a and continuity of S_a allow testing product functions and then approximating a point a; hence for every a>0 individually, on u>0,

            (1/(4a²)) μ_a(du) + S_a(u)du = min(u,1)du.      (2)

In particular no positive-u atoms remain; the μ_a density is continuous on the positive half-line. Since S_a(u)=∫min, its distributional second derivative is −μ_a restricted to u>0. S_a(0)=0, S_a bounded by mean ≤1. Equation (2) yields the elementary boundary-value ODE

        −S_a''/(4a²)+S_a=min(u,1), u>0, S_a(0)=0, S_a bounded.

It has a unique solution: on (0,1), S_a=u+C sinh(2au); on (1,∞), S_a=1+D e^{−2a(u−1)} (the growing exponent excluded by boundedness). Equation (2) implies S_a and its first derivative continuous across1 (indeed S'' continuous), so D=C sinh(2a) and 1+2a C cosh(2a)=−2a D. Thus C=−e^{-2a}/(2a), D=−(1−e^{-4a})/(4a). Explicitly,

 S_a(u)=u−e^{-2a}sinh(2au)/(2a),     0≤u≤1,
 S_a(u)=1−(1−e^{-4a})e^{-2a(u−1)}/(4a),     u≥1.

The probability has atom at zero 1−S_a'(0+)=e^{-2a}, and positive density −S_a'' equal to

  a[e^{-2a(1−u)}−e^{-2a(1+u)}],                0<u<1,
  a(1−e^{-4a})e^{-2a(u−1)},                     u≥1.

In particular S_a(∞)=1, so the limiting degree measure has full mean. Every extracted subsequence gives this same family; hence the entire family converges at each fixed a. Independent Haar CUE starting spectra meet the hypothesis by stationarity and exact finite ramp/plateau, so the displayed unique solution is precisely their limiting Blaschke probability. We have not made an independent CUE ratio formula assumption in deriving it.

## 3. Consequences for one-probe positive ratios and the original density diagnostic

For each b>a>0, exact Parseval gives ordinary positive two-interior-radius determinant-ratio mean E Z_{N,a,b}(0)=∫ e^{-2bu} μ_{N,a}(du). Weak convergence to the above family gives exactly its CUE limiting value for every such pair. This is only the one-probe expectation; it does not furnish products at several shifts or higher powers, and does not by itself identify full weak law. It is an inverse at the scalar pair-family level.

Every subsequential original weak point-process law Ξ is stationary finite-intensity (≤1) by exact finite root intensity and tightness. The maintained scalar Blaschke criterion establishes along any such subsequence that μ_{N,a} converges to μ_{Ξ,a} whose zero atom is E exp(−2a Λ), Λ the possibly random spatial conditional intensity of Ξ. Comparing with the atom found above gives E e^{-2aΛ}=e^{-2a} for every a>0, hence Λ=1 a.s. by Laplace uniqueness (also Jensen and EΛ≤1 at any one positive a once equality is known). Thus each possible original weak limit has full spatial density, even though no uniform original moments were assumed. This excludes intensity loss and nonunit-density mixtures under the complete pair-family premise. It is consistent with the previously proved density diagnostics; it does not claim Sine₂ follows from density alone or merely all one-point ratio expectations.

The proof uses standard weak compactness, ordinary ODE uniqueness and exact finite project pair identity plus uniform positive-band cap. No artificial source is substituted for native values. Establishing the premise for the actual fixed map remains the genuine signed cancellation problem.

For explicit comparison the one-probe Laplace value at b>a simplifies to

 E Z_{a,b}(0) → e^{-2a}[1 + a² (1−e^{-2(b−a)})/(b²−a²)].

This follows by integrating the displayed density over [0,1] and [1,∞) with e^{-2bu} and adding the atom; it agrees with the direct finite Haar hook formula. Indeed s_{H(p,r)}(e^{-a/N}−e^{a/N})=(e^{-a/N}−e^{a/N})e^{-a(p−r−1)/N} (−e^{a/N})^r, and finite Schur orthogonality over r≤min(p−1,N−1) gives the averaged finite coefficient

 E_Haar |β_p(a)|² = e^{-2a}(e^{-a/N}−e^{a/N})² Σ_{r=0}^{min(p−1,N−1)} e^{-2a(p−r−1)/N}e^{2a r/N},  p≥1.

The elementary Riemann limit of N times this formula at p/N=u is exactly the density above, providing an independent finite reference check of the ODE inversion. The p=0 coefficient remains e^{-2a}. This calculation is not required for the converse implication since Haar satisfies its hypothesis directly.
