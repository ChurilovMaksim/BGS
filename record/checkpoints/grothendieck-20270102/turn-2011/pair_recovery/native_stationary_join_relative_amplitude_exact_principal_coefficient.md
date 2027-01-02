# Exact relative translated-source amplitude on the joined target arrays and principal stationary coefficient

**Native companion to Half f19733, root's local branch regrouping, and 6a0d082b Banach Morse core.** Keep true ordinary corrected W6 magnetic/determinant/vertical conventions. For each actual joined M-root Z with stipulated chronological cuts d=m, e=n and M=d+e, the exact stationary opposite translated source pair is the pair of its segments x=Z_0 and y=Z_d, closed by the opposite physical displacements v_*=y−x and −v_*, in matching local lifts. This source gives the critical coefficient, its relative analytic amplitude under additional small translation δ, and the resulting principal stationary normalization. It is not by itself the global discrete Poisson proof or scalar mixed cubic.

## 1. Pure action and exact stability at the joining critical point

Let A=DF^d(x), B=DF^e(y), the true derivatives along the two segments, and H_* the Hessian of the normalized opposite-twist join action at its stationary translation ξ_*=J^-1 v_*. As shown exactly in Half f19733,

    H_*=[I+(A−I)^−1+(B−I)^−1] J,
    det H_* = det(AB−I)/[det(A−I)det(B−I)] <0.

All three return determinants in this formula are those of actual translated or joined graphs with translation derivative identity; A and B here need not be ordinary closed d,e returns. The noncommuting factor identity (A−I)[I+(A−I)^−1+(B−I)^−1](B−I)=AB−I proves the determinant relation. The critical pure magnetic phases of the two opposite marked cycles concatenate to the actual joined target pure phase. The two inserted connection transports along the same chord x↔y are inverses, and their explicit ordinary factors multiply to exp(−iπ k·v_*)=1 because k=Nξ_* and ξ_*·Jξ_*=0, interpreted as the exact continuous stationary action lift and then its quantized magnetic exponent. Branch deck lifts and common per-date scalar calibration are retained at total M. No approximate flat action or unweighted torus midpoint is substituted.

Write c_M(Z) for the actual corrected ordinary target coefficient (with the exponentially contracting vertical determinant omitted in the maintained convention), c_d^*,c_e^* for the corresponding critical translated source coefficients, and B_*^{vert}=B_d^*+B_e^*−B_M the difference of the exact relative scalar feedback logs. The feedback is imaginary on real data. Then the exact identity is

    c_d^* c_e^*
          = c_M(Z) sqrt(|det H_*|) exp(B_*^{vert}/N).         (1)

Indeed the positive stability ratio is exactly sqrt(|det(BA−I)|/(|det(A−I)||det(B−I)|))=sqrt|det H_*|, while pure phases concatenate as above. The extra vertical scalar is not postulated equal across separately closed cyclic graphs.

## 2. Analytic relative coefficient defined on the true target date array

Use the cyclic independent-date algebra with fixed strip of TRACE1517/372b4edc on the M target dates, and view the two critical source reference arrays as its two consecutive slices. The critical vertical graph on each source segment is the exact cyclic graph for that segment with its marked connection closing; the vertical mark acts identically on the graph fiber. The target vertical graph is the single exact cyclic graph on M dates. Comparing a source cyclic graph and the restriction of the target graph to its segment, their propagation equations coincide on every interior date, but the boundary fiber input can differ by a bounded amount. The strict .2 contraction gives a norm bound C(.2)^distance from its seam, by iterating the same recurrence. This comparison holds in the actual independent-date algebra on the fixed graph polydomains, since the maps are local analytic with the uniform contraction coefficient there. The one-step feedback integrand has fixed bounded relative derivative, so summing differences over both segments costs O(1), uniformly m,e. Thus B_*^{vert} is a bounded analytic relative coefficient on the target arrays, with seam-localized dependence (freezing distant input arrays changes the relative sum exponentially by the same contraction/localization argument). Any common step-scale factor cancels by the exact total M. This justifies retaining exp(B_*^{vert}/N) as an actual analytic O(1/N) correction.

Now perturb ξ=ξ_*+δ with small bounded complex δ. The shifted source segments' relative displacement equations have opposite additional impulses Jδ, starting from the true critical target slices. Use the uniformly contracting cyclic Green equations about those slices. The bare response is linear in δ, its nonlinear correction is O_A(τ|δ|), and each is exponentially localized away from its seam. The corresponding relative slope/vertical graph and one-step rate increments satisfy the same summable localization, by their fixed contractions and local analytic derivative bounds. Therefore the exact logarithmic positive half-density ratio and feedback difference from each critical source coefficient are bounded analytic functions of (δ,target arrays), vanish at δ=0, with fixed Cauchy derivatives. Determinant factors are handled through the genuine expanding rate plus the convergent 1−Λ^-1 denominator; there is no derivative of a raw unsigned coefficient and no approximation of a huge ordinary phase.

The normalized pure action difference is φ(δ;Z)=∫₀¹ δ·g(tδ;Z)dt as in 6a0d082b, where g is the exact relative seam gap from the two displacement solutions. At actual real roots this is the exact stationary envelope difference. It vanishes through degree one and has Hessian H_*. The critical square-root determinant has a fixed analytic extension to the independent-date algebra by the near-constant invertible Hessian around the bare H₀: use the positive real branch of sqrt(−det H_*) on the actual root slice. Consequently

    c_d(ξ_*+δ) c_e(−ξ_*−δ)
      = c_M(Z) sqrt(|det H_*|) exp(B_*^{vert}/N)
                          exp(2π i N φ(δ;Z)) a_rel(δ;Z),    (2)

with a_rel(0)=1 and a_rel analytic bounded in the fixed relative-date algebra, for a small fixed δ box. This equality is on actual continued root branches; the analytic relative factors just constructed may then be used as independent-date marks on the target library. We do not analytically extend the global lift ξ_*(Z) as a torus-periodic scalar: the relative forcing δ and critical exact connection cancellation remove that need. Any alias character in ξ_* is a separate exact integer deck/seam Fourier character.

## 3. Exact stationary leading normalization after Banach Morse

Apply the local analytic Morse construction of 6a0d082b:

    φ(δ(t);Z)=½ tᵀ H₀ t,
    Dδ(0)=C(0)^−1,  C(0)=[H₀^-1 H_*]^{1/2}.

The square root is near identity with positive determinant on the real slice. Hence

    det Dδ(0)=sqrt(det H₀/det H_*).

The two-dimensional stationary Gaussian integral with the opposite-Weyl prefactor N has real signature factor one (both Hessians have signature(1,1)) and magnitude |det H₀|^-1/2. Multiplying the critical determinant amplitude from (2) gives the exact cancellation

    |det H₀|^-1/2 sqrt(|det H_*|) det Dδ(0)=1.

Thus the principal stationary coefficient relative to c_M(Z) is exactly exp(B_*^{vert}/N), multiplied by the value at zero of every retained analytic contact/historical/differential mark. For the polynomial contact χ_L of c47, at δ=0 its leading physical gap w is zero; the exact one-grid increment differs from the identity by O(N^-1), so D=O(N^-2) in the relative algebra at zero, and

    χ_L(0)=1+O(L/N²).

All finite differential IBP marks R_a and all subsequent stationary Taylor powers are retained as actual analytic relative coefficients. The local continuous expansion of 6a0d082b gives their controlled algebra remainders for unmarked analytic amplitudes; no claim that the first correction of this stationary twirl is identically zero is needed.

## 4. Actual chronology at the critical join

A physically marked translated segment has its g entry at the postmark root and its q factors on the genuine preceding dates. At the stationary opposite join the two original source paths exactly concatenate, with source d postmark x and premark y, and source e postmark y and premark x. Thus the product of entry g factors is exactly g(x)g(y). The preceding q history of the d-source entry ends at the tail of the x→y segment; in the joined orbit it is the history before seam y. The preceding q history of the e-source entry lies before seam x. Therefore, at criticality, the two backward history lengths are interchanged between the joined target seam points, with the original full q chronological products unchanged. This fact uses the actual marked position side and right-to-left word order; there is no retiming of source clocks. Away from the critical translation those histories are evaluated on the relative shifted source arrays and must be Taylor-corrected as in General's actual two-terminal differential history lemma or the signed shift expansion of 7d42. The critical geometry does not pay those signed errors for free.

This principal normalization and analytic relative amplitude are the missing amplitude input for collective local stationary folding. They do not prove alias removal, moving-domain treatment, or the scalar exceptional contraction. The latter requires the actual complete discrete signed comparison, not multiplication of a pointwise stationary remainder by exponential root mass. No native J2/Sine2 value is claimed.
