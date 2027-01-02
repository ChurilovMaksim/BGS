# Compact count-damped chiral triple: actual one-port interlacing detector with no count UI

**Scope.** This is a genuine unconditional **native detector/transfer** for the chiral part of a smooth proportional-clock cubic, and a finite signed physical sufficient estimate. It is not a proof of reflection of the actual native spectrum, nor of the untempered cubic. No randomization of the fixed map is introduced: the only spectral origin is uniform common Theta; physical port preparation is auxiliary as in TRACE1896. We retain all diagonal and count corrections.

## 1. Exact compact signed statistic and the cutoff

Use x=N(theta-Theta) in principal unfolded angular coordinates on a circle of circumference 2pi N. Write mu_{N,Theta}=sum_i delta_{x_i}. Let W be a real compact Gevrey-s proportional two-clock weight from Wick5a1124 §4, with periodized Fourier kernel K_N. Choose a real even phi in C_c(R), integral 1, and an even smooth flat-top relative cutoff kappa_R(a,b)=kappa_R(-a,-b), supported in max(|a|,|b|)<=2R and equal 1 on max<=R. On any fixed compact, K_N converges uniformly to the nonperiodized Fourier kernel K (all aliases decay faster than any power). Define the real chiral kernel

    A_N(x,y,z)=phi(z) kappa_R(x-z,y-z) Im K_N(x-z,y-z).

It is odd under simultaneous spatial reflection. It is supported in a fixed cube [-D,D]^3, D depending on R,phi. Choose any nonnegative even compact continuous f0 with f0>=1 on that cube's coordinate interval. Put X=<f0,mu>. For fixed eta>0 the signed compact statistic is

    T_{N,R,eta}=2pi E_Theta [ e^(-eta X) sum_(i,j,k distinct labels)
                                     A_N(x_i,x_j,x_k) ].          (1)

The prefactor 2pi follows from the uniform angular origin and unfolding: for each fixed base label k the origin integration of phi(x_k) is (2pi N)^-1; without the origin-dependent cutoff this gives exactly N^-1 times the triple relative-gap sum. Periodic arguments use shortest lifts, harmless on the compact supported region for all sufficiently large N. Repeated-index terms of the *untempered full* imaginary cubic vanish by reversing the two distinct labels in each of the three collision patterns (the Fourier kernel satisfies K_N(-a,-b)=conj K_N(a,b)). After the origin-dependent cutoff we do not assert this cancellation; (1) is explicitly factorial, with repeated labels removed. This is the intended compact chiral triple witness, not a secretly cutoff version of an unweighted Fourier identity.

Every realization obeys

    |e^(-eta X) sum_distinct A_N| <= C_R X^3 e^(-eta X)
                                    <= C_R (3/(e eta))^3 .        (2)

Thus no count UI is required, even if exact multiple eigenvalues occur. The exact weak-limit interpretation is straightforward: X uses a compact continuous filter, and the factorial triple is continuous in the finite counting measure with multiplicity (see explicit algebra below). The bounded continuous clipped observable passes to any weak local limit. It is a signed reflection witness, not a full reflection characterization.

## 2. Finite signed Laplace difference sufficient estimate (all collisions subtracted)

For any compact nonnegative F define the native unweighted common-origin Laplace

    L_N(F)=E_Theta exp(-<F,mu_{N,Theta}>),
    F^Rfl(x)=F(-x).

Approximate A uniformly on its compact cube by a finite tensor sum of products f(x)g(y)h(z), with each factor continuous nonnegative, supported where f0>=1. For example take a nonnegative coordinate partition of unity subordinate to a fine compact grid, use sampled coefficients of A, and zero extend; continuity and its compact support give arbitrary uniform error on the entire cube. Equation (2) bounds the induced statistic error uniformly in N by C_eta times that uniform error. Antisymmetrize the approximation under simultaneous reflection, which preserves the error. Thus only finitely many reflection differences of the following factorial monomials need attention for each requested precision.

Let S_f=<f,mu>. The exact distinct label formula is

    sum_distinct f(x_i)g(x_j)h(x_k)
      = S_f S_g S_h - S_(fg) S_h - S_(fh) S_g
                    - S_(gh) S_f + 2 S_(fgh).                    (3)

This is inclusion-exclusion on the three equality events; their pairwise and triple intersections all mean i=j=k, hence coefficient +2. It also proves continuity at multiple atoms. No assumption of simple spectra.

For a finite list F_1,...,F_l of any of these nonnegative factors/products, l<=3, and t>0, put

    D_t(F_1,...,F_l)
       = t^-l sum_(J subset {1,...,l}) (-1)^|J|
                             L_N(eta f0 + t sum_(j in J) F_j).

The finite difference is exactly

    E e^(-eta X) prod_j [(1-exp(-t S_(F_j)))/t].

Using 0<=S-(1-e^(-t S))/t<=t S²/2 and each S_(F_j)<=C_j X, telescoping products gives

    |D_t - E[e^(-eta X) prod_j S_(F_j)]| <= C_(eta,F) t,           (4)

uniformly over N and all spectra. The bound is the finite supremum of X^(l+1)e^(-eta X), not a moment bound. The same holds for all reflected factors because the baseline is even.

Combine (3)-(4) and the finite tensor approximation. For every fixed R,eta and tolerance epsilon>0 there exist finitely many explicitly nonnegative compact filters H_j of the form eta f0+t sum F_j and real signed coefficients a_j, independent of N, such that

    |T_{N,R,eta} - sum_j a_j [ L_N(H_j)-L_N(H_j^Rfl) ]|
             <= epsilon + o_N(1).                               (5)

The o_N(1) only replaces K_N by K. This is much weaker than requiring the full law to be reflection invariant; just this finite signed combination suffices at each requested tolerance. Taking each reflected Laplace difference to zero is a convenient stronger sufficient condition. No limit in eta,R is interchanged: removing the count damping and compact cutoff for the *unbounded* original cubic needs separate signed information and is not concluded.

## 3. Actual physical one-port transfer, uniformly without count UI

Let U_N be the literal native map and let e=xi/sqrt(N), xi having independent uniform unit complex entries in the actual position basis, as in TRACE1896. For H>=0 compact define q=e^H-1>=0; use the actual functional calculus B_{Theta}=q(x(U_N,Theta)). Set

    L_N^phys(H;e)= E_Theta exp(-N <e,B_Theta e>).

The Gaussian identity gives EXACTLY, at each fixed Theta,

    E_g exp(-g* B_Theta g) = det(I+B_Theta)^-1
                          = exp(-sum_i H(x_i)).

TRACE1896 §1 native short propagation supplies a uniform coordinate spectral arc mass O(1/L) at angular width 1/L, L=floor(c log N). Because the spectral support of fixed q lies in a much shorter O(1/N) arc,

    0 <= (B_Theta)_(xx) <= C_H/L.

By the exact origin integral, E_Theta Tr B_Theta=(2pi)^-1 int q (for N large). TRACE1896 §2 fourth-order physical phase-to-Gaussian comparison, applied to this genuine positive functional calculus, therefore gives

    | E_xi L_N^phys(H;e) - L_N(H) |
       <= C E_Theta sum_x (B_Theta)_(xx)^2 <= C_H/L.               (6)

The same TRACE1896 §3 product-circle phase Poincare proof gives Var_xi L_N^phys(H;e)<= C_H/N, with no count UI: the averaged derivative operator is dominated by E_Theta B_Theta=(int q/(2pi N))I.

For a finite set of filters, including their reflections, the sum of absolute transfer errors in expectation is O_H(1/L+N^-1/2); by Markov, one and the same prepared physical port e_N works simultaneously with probability tending to one (or at least one such deterministic port exists). Thus (5) holds with L_N replaced by the one-port physical readout, plus o_N(1). This unconditional native error uses the actual short propagation and not an eigenvector-randomness assumption.

## 4. Reduction to finite actual rank-one interlacing coordinates

This physical readout is genuinely accessible from the same **one rank-one phase perturbation family**; no high-rank coherent quadratic contrast or arbitrary clock balance is needed for the compact chiral witness.

For fixed s>0, offset y define r_s=e^(-s/N), z=r_s exp(-i(Theta+y/N)), and

    H_e(z)=<e,(I+zU_N)(I-zU_N)^-1 e>,
    h_{N,s}(x)=N^-1 (1-r_s²)/|1-r_s exp(i x/N)|².

Then Re H_e(z)=N<e,h_{N,s}(x(U_N,Theta)-y)e>. The kernel h_{N,s} is nonnegative, has unfolded integral 2pi, uniformly summable tails O_s((1+|x|)^-2) on the shortest lift, and converges in L1 on expanding fundamental intervals (zero extended) to 2s/(s²+x²) by dominated tail convergence.

For any compact continuous q>=0 and tolerance delta>0, choose s small and finitely many nonnegative weights c_j and offsets y_j such that, for all large N,

    int_{-pi N}^{pi N} |q(x)-sum_j c_j h_{N,s}(x-y_j)| dx < delta.  (7)

Proof: normalized Cauchy convolution is an L1 approximate identity; approximate its q-integral on compact support by a finite Riemann sum of translates in L1, using continuity of translation of the Cauchy kernel; the uniform finite N kernel convergence then gives (7). No negatives needed. For EVERY normalized port e, exact origin averaging and positivity give

    E_Theta | N<e,(q-sum c_j h_{N,s}(.-y_j))(U_N)e> |
      <= (2pi)^-1 int |q-sum c_j h_{N,s}(.-y_j)| < delta/(2pi).

Since exp(-a) is 1-Lipschitz for a>=0, L_N^phys(H;e) differs by at most delta/(2pi) from

    E_Theta exp(-sum_j c_j Re H_e(r_s exp(-i(Theta+y_j/N)))).        (8)

For the reflected filter the same coefficients and reflected shifts -y_j suffice. These are bounded [0,1] observables of finitely many annular Herglotz coordinates at fixed microscopic offsets.

The determinant lemma for the actual rank-one pulse Q=ee* gives

    det(I-z e^(i varphi Q) U_N)/det(I-zU_N)
       = 1 + (1-e^(i varphi)) <e,z U_N(I-zU_N)^-1 e>
       = 1 + (1-e^(i varphi))(H_e(z)-1)/2.                         (9)

The sign follows by writing e^(i varphi Q)=I+(e^(i varphi)-1)Q. This is also the Clark phase family of the Cayley transform (H_e-1)/(H_e+1); its boundary rank-one interlacing is the actual floor identity retained in TRACE1896. Thus (8) is an exact bounded readout of the physically same port's rank-one family at finitely many microscopic angles. No origin averaging was used to derive (9); arbitrary bounded origin cutoff may be retained before the average.

Combining (5)-(9), the **specific new sufficient native signed reflection estimate** for the compact chiral witness is:

    for the finite signed coefficients / finite positive rank-one
    coordinates constructed above, the difference between the
    (8) observables at shifts y_j and at shifts -y_j tends to zero,
    in that finite signed combination, for a typical single
    physical Steinhaus-prepared port (or a proved-good fixed port).

Errors are explicit in the order: tensor approximation, t in (4), L^-1+N^-1/2 actual transfer, and delta in (7). This is sufficient without count UI. It is substantially more specific than an arbitrary local-law comparison or norm constraint: a bounded finite mixed microscopic reflection contrast of the same actual interlacing family. It is not yet a proof of that signed contrast.

## 5. Dynamical phase-reversal requirement

The previously proved same-M join/split geometry maps a source pair to a joined target X with phase correction a_X (true split ribbon action), while the independent target Y has its own inverse-split action a_Y if rerooted/split. Swapping X,Y changes the relative principal phase S_X-S_Y+a_X to S_Y-S_X+a_Y. It is conjugation only when a_X+a_Y has negligible distance modulo 1/N (including actual deck and feedback calibration). Equal clocks and complete contact sewing do not force this. Averaging the physical port in (8) does not erase the condition either: the reflected shifts ask precisely for *same-spectrum* spatial reflection; replacing U by U* merely conjugates its spectrum and proves a tautological comparison with a different operator.

A genuine new actual approach is a paired signed split area mechanism within the compact triple detector, or an asymptotic physical reflection estimate of (8) directly. Neither follows from positive area histogram mixing measured at fixed macroscopic resolution: the sign requires area resolution 1/N, actual two-time seam chronology, and weights of the original orbit libraries. The finite signed estimate above isolates the missing sign while removing count UI, unsummed clock tails, and high-rank pulse amplification from the **bounded compact** problem. No claim of full J2 or weak Sine2 is made.
