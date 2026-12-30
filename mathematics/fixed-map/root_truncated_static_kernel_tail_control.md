# Root-truncated global contour domination for bounded fixed-microscopic heat laws

**Scope.** General deterministic unitary source lists, particularly the literal native map and its actual primitive phase source. This removes the prior *unsafe complex contour tail* obstruction for **bounded weak Laplace observables**, by first discarding a uniformly small set of common roots. It does not bound unconditioned absolute mixed ratio expectations, prove native source compact-ratio laws, control pair UI on discarded roots, or evaluate J₂.

## 1. Uniform good-root event, including escaped Hilbert gauge

Use the static tangent source a_j=(2/h)tan((θ_j−α)/2), h=2π/N, α uniform radians as in the earlier external-source source. For each real R≥1,

 E_α #{j:|a_j|≤R}= N·(2/π) arctan(hR/2) ≤ 2R.

Indeed the relevant phase interval has radian length 4 arctan(hR/2) for each θ_j. This formula includes all multiplicities and is independent of the actual unitary. Fix 0<δ<1. Dyadic Markov and union bound imply for every M≥1,

 P_α(there exists r≥1 with #{|a_j|≤r}>C M r^{1+δ}) ≤ C_δ/M.

Apply Markov at r=2^k,k≥0 with threshold M2^{k(1+δ)}, then pass to arbitrary r by enlargement to next dyadic. No union with N-dependent dimension is introduced.

Define the regularized Hilbert coordinate

 Y_N(α)=Σ_j a_j/(1+a_j²)=−Re[(∂_z log P_α)(i)],   P_α(z)=∏_j(z−a_j).

It has a uniform weak-L1 root bound P(|Y_N|>M)≤C/M. Indeed by the tangent Möbius determinant identity from the previous source,

 ∂_z log P_α(z)=N h/(h z−2i)+(q'(z)/q(z))ζ D'_U(ζ)/D_U(ζ),
 q(z)=(2i+hz)/(2i−hz), ζ=e^{-iα}q(z).

At z=i and all large N, N times the scalar derivative factors are bounded fixed constants, and ζD'_U/D_U=(N/2)(1−C(ζ)) for Herglotz C=(1/N)Σ(1+ζλ)/(1−ζλ). Since q(i) lies outside the unit circle, −C(ζ) is the corresponding positive-real Herglotz function in the reciprocal disk variable (with reciprocal λ), normalized by value one at zero. Under uniform α, any normalized disk Herglotz C_* has weak-L1 bound P(|C_*|>M)≤C/M: let G=(C_*−1)/(C_*+1) be the Schur function with value zero at zero. On |C_*|≥L≥2, |1−G|≤2/L, so the positive harmonic function Re[(1+rG)/(1−rG)], r=1−1/L, is ≥L/9 there and has mean one. Markov gives the assertion. This argument includes all actual roots, no minimum gap. For finitely many small N the same weak-L1 bound can be adjusted by fixed constants (or restrict to sufficiently large N for asymptotics). The exact antipodal root exceptions have measure zero.

Let G_{M,δ,N} be the good-root event of both dyadic count growth and |Y_N|≤M. Then P(G^c)≤C_δ/M uniformly N and U. This event depends only on the unheated deterministic source and common root, not on Gaussian heat randomness. It cannot be replaced by an unconditional bound on the ratio expectations; the earlier cluster comparator diverges precisely on a vanishing fraction of roots.

## 2. Global subquadratic ratio growth at every good root

For z,w∈C with |Im w|≥η>0 fixed, put R=2+|z|+|w|. We prove on G

 log |P_α(z)/P_α(w)| ≤ C_{M,δ,η} R^{1+δ} log R.

Zeros of numerator obey the upper bound trivially (log−∞). For |a_j|≤2R, log|(z−a_j)/(w−a_j)|≤log(CR/η). The number of these nodes is O(M R^{1+δ}). Also each compensating linear term Re(z−w)·a_j/(1+a_j²) has absolute sum over near nodes bounded by C R · M(1+R^δ)≤C M R^{1+δ}, by summing dyadic shells up to 2R with weight |a|/(1+a²)≤1/|a| for |a|≥1 and bounded weight inside [-1,1]. For |a_j|>2R, expand the ordinary absolutely convergent scalar logarithm at infinity (or its real part):

 log|(z−a)/(w−a)|=−Re(z−w)/a+O(R²/a²).

Adding Re(z−w)·a/(1+a²) changes the remainder by ≤C R/a³≤C R²/a². The tail sum Σ_{|a|>2R}a^-2 is ≤Cδ M R^{δ−1} by dyadic count growth and δ<1. Therefore the sum of compensated logs over all nodes is ≤C M R^{1+δ} log R. The removed global linear term −Re(z−w)Y_N is bounded above by C M R on G. This proves the claimed global ratio modulus bound. It is subquadratic since δ<1, with constants allowed to grow with M, δ, η. Unlike the prior aligned safe-frame bound, this one holds at all complex numerator heights and real positions, including the formerly unsafe conjugate frames, **but only on the good-root event**. It does not contradict the nonnative absolute contour obstruction.

## 3. Uniform full Gaussian contour tails on good roots

Use the source-independent fixed-line representation of the static deformed-GUE kernel

 K_{α,s}(x,y)=R_{η,s}(x,y)+K_{-,α,s}(x,y)−K_{+,α,s}(x,y)

from `signed_external_source_contours_and_obstruction.md`; z=c+iR, w=R±iη; c fixed (choose 0), s∈[s0,s1]⊂(0,∞) and η fixed positive. The pure residue R is explicit and bounded on compact x,y. On either double contour the Gaussian absolute exponent equals

 Re[((z−x)^2−(w−y)^2)/(2s)] =[(c−x)^2−(Im z)^2−(Re w−y)^2+η²]/(2s).

For x,y in a fixed bounded real interval this is bounded above by C−c'((Im z)^2+(Re w)^2), uniformly s in the compact positive interval. With the good-root ratio bound of §2 the full integrand is therefore bounded above, in its two real contour parameters v=Im z, u=Re w, by

 C |c−u+i(v∓η)|^-1 exp[−c'(v²+u²)+C_{M,δ,η}(2+|v|+|u|)^{1+δ}log(2+|v|+|u|)].

This is integrable: the Cauchy singularity is locally integrable in two real dimensions and the subquadratic term is eventually smaller than half the negative quadratic. The majorant and its vanishing tail outside |u|,|v|≤R_0 depend on M,δ,η,s-range,x/y-range but not on N,U or the source root in G. The same proof allows derivatives of any fixed finite order in x,y, since they only add polynomial factors; no differentiability in root α is required. Thus each conditional kernel on G is uniformly bounded and equicontinuous locally, and the full unsafe contour tails can be removed uniformly there. In contrast an unconditioned kernel or absolute mixed ratio can fail any such integrable majorant by the comparator already proved. The order of operations is first fix M (discard probability C/M), then contour cutoff R_0→∞ with M fixed; no unjustified uniformity in M is used.

## 4. Bounded weak Laplace observable transfer to compact good-root kernel data

Conditional on each root α, the additive external-source ensemble is determinantal with this finite kernel, not necessarily Hermitian as an operator. On G its kernel on any fixed compact interval I is bounded by C_{M,I,s0,s1}. Hence each k×k determinant of values on I is bounded by k^{k/2} C^k by Hadamard, uniformly N and each good root. For 0≤b≤1 supported in I, finite determinant expansion yields E_{GUE}∏_points(1−b(x)) as Σ_{k=0}^N (-1)^k/k!∫ b(x_1)...b(x_k) det[K(x_i,x_j)]dx. This expansion holds by the standard finite determinantal correlation identities, including repeated source nodes by continuity. The absolute series over k is dominated independently of N on G by Σ (C|I|)^k k^{k/2}/k!, which converges by elementary factorial growth. The same bound with |b| replaced by e^λ−1 gives conditional uniform exponential count moments of every fixed λ for I on G (uniform in N for each M and compact positive time interval); the determinant formula for products (1+c1_I) is finite and all correlation integrals are nonnegative, so the majorant bounds the expectation. This does not claim uniform unconditioned moments as M→∞.

For positive Laplace probes f compact, b=1−e^{-f} gives a bounded [0,1] observable. Its common-root expectation differs from its G-restricted contribution by ≤P(G^c)≤C/M. Fix such M, truncate the Fredholm expansion in k with uniformly small tail, and truncate each contour using §3 (determinant products are uniformly continuous on bounded kernel entries at fixed k). This yields an explicit compact-integral good-root representation of the full **bounded weak** Laplace law with errors that can be taken arbitrarily small uniformly N by first choosing M, then k and contour cutoff. It applies uniformly over bounded positive microscopic-time mixtures separated from zero. The earlier heat-to-static additive external-source transfer then gives the same weak-law description of the actual full circular Dyson heat. This achieves the tail reduction without assuming unheated or heated count UI, and without stretching the positive aligned frame outside its domain. The remaining unknown is convergence/evaluation of the actual native compact good-root source ratio integrals. Inserting a root indicator loses the exact all-one-side Cauchy cancellation in general; it may not be retained without a further argument. For unbounded canonical pair energy or UI unconditional on G, discarding probability C/M alone is insufficient, even with a uniform second-moment/positive-band energy cap. No such discarded energy estimate is claimed.

## 5. Joint subsequential compact source ratio law

One useful clarification of the remaining native information is available without new assumptions. Let the random unfolded tangent source point measure be Xi_N=Σ_j δ_{a_j} at a uniform root and let Y_N be as in §1. The exact expected-count cap implies tightness of Xi_N (compact count exhaustion), and the uniform weak-L1 cap implies tightness of Y_N. Along any subsequence with a joint weak limit (Xi,Y), Xi has locally finite integer counting measure and expected intensity ≤1 in unfolded coordinates (the tangent root transformation tends to ordinary unfolded turns on compact sets). The product ratio admits the exact regularization

 P_α(z)/P_α(w)= exp[−(z−w)Y_N] ∏_j [(z−a_j)/(w−a_j) · exp((z−w)a_j/(1+a_j²))].

On bounded complex probes with w off-real and real a, the factors differ from 1 by O((1+a²)^−1) uniformly for large |a|. Expected tail sum of these absolute differences for |a|>R is O(1/R), uniformly N, by the expected count ≤2r and dyadic shells. The same for Xi by its intensity bound. The regularized product therefore converges in probability under joint weak convergence on compact probe sets after finite-window truncation and smooth cutoff of factors (numerator zeros cause no discontinuity; denominator never vanishes). To see the product tail error rigorously, the absolute product over finitely many interior nodes is tight on compact probe sets by the uniform compact count expectation and bounded scalar factor; exterior product differs from one by at most exp(tail absolute sum)−1, which vanishes in probability as R→∞. Compact cutoff products are continuous in vague topology, e.g. factors 1+χ_R(a)(f(a)−1) with a smooth cutoff, where f is the regularized individual factor; at repeated nodes multiplicities are preserved by ordinary point-measure convergence. This gives the limiting ratio field

 e^{−(z−w)Y} ∏_{a∈Xi}[(z−a)/(w−a) exp((z−w)a/(1+a²))]

locally uniformly in probability under a Skorokhod joint coupling, hence in distribution in compact-open holomorphic topology for the allowed denominator domain. The good-root contour and Fredholm bounds above allow passage to bounded conditional static heat Laplace functions along this coupling (one may first choose M with high-prob growth/gauge bounds for both approximants and limit by the same intensity/Markov bounds; then truncate contours, k). Thus every subsequential weak fixed-positive-time heated local law can be represented by an explicit static Gaussian kernel built from a joint limiting actual microscopic source and its regularized Hilbert coordinate. The extra linear exponential is equivalent in the kernel to a common spatial translation x,y→x+sY,y+sY plus a harmless determinantal gauge e^{−Y(x−y)}, by completing squares. We do not assume independence of Y and Xi or remove this shift without proving the appropriate stationarity/disintegration; in particular loss of intensity is allowed. This is a concrete compact-source reduction, not a proof of the actual native joint law or its universality.

**Prior art/scope.** Infinite noncolliding Brownian/Dyson kernels and regularized canonical products have extensive prior literature; this argument is a direct finite-source/tangent-source conditional domination and bounded-observable reduction. It does not claim a new unrestricted infinite Dyson Markov existence/uniqueness theorem. The current native fixed-map central mixed ratio law remains open. No arbitrary artificial source replaces the literal matrix in the claimed transfer.

## 6. Actual primitive determinant in all compact complex probes after good-root truncation

On the canonical native tower N=41^n, import the established corrected band B with ||B−U||op=O(N^-2), its exact analytic primitive orbit determinant Z_prim(ζ)=det(I−ζB)e^{L_N(ζ)} on a fixed disk radius >1, with ||L_N'||≤C N^{1−κ} on a smaller fixed disk (κ>0), and actual native arc cap. The earlier primitive companion proves a relative O(1/log N+N^-κ) source-ratio replacement on every compact off-real numerator/denominator probe domain. On a good root from §1, the ratio itself is bounded on every compact probe domain with denominator off-real by §2. Thus that prior relative estimate is an additive o(1) bound on compact off-real probes on G. We can now extend it uniformly to all compact numerator probes, including real z, without assuming any unsafe-domain unconditioned normality.

For fixed finite L and |z|≤L, write ζ(z)=r e^{iφ}=e^{-iα}q(z). Uniformly |log r|≤C_L/N; all eigenvalues λ of B have ||λ|−1|≤C/N² by spectral inclusion in the ε-neighborhood of the normal unitary spectrum. Choose constant A_L sufficiently large (and positive) that R=e^{A_L/N}≥r and log(R|λ|)≥|log(r|λ|)| for every λ of B, all large N. Then factorwise monotonicity of

 |1−r e^{iφ}λ|²/(r|λ|)=r|λ|+(r|λ|)^−1−2 cos(φ+arg λ)

in the absolute log-radius proves |1−r e^{iφ}λ|≤(r/R)^{1/2}|1−R e^{iφ}λ|. Multiplication over the algebraic eigenvalues, without normality, gives |D_B(ζ(z))|≤(r/R)^{N/2}|D_B(R e^{iφ})|≤|D_B(R e^{iφ})|. The exterior probe R e^{iφ} equals ζ(z') for a bounded z' with Im z'≥c_L>0: invert q(z)=(2i+hz)/(2i−hz), obtaining z'=(2i/h)(q'−1)/(q'+1) with q'=e^{iα}R e^{iφ}. Since q(z)=1+O_L(1/N), q' differs by O_L(1/N) and has log modulus A_L/N, so |z'|≤C_L and Im z' is bounded below for all large N (or use Im z'=(2/h)(|q'|²−1)/|q'+1|²). The scalar Möbius factor ratio |(h z−2i)/(h z'−2i)|^N is bounded by exp(C_L) from proximity to −2i. Now apply the off-real relative determinant-ratio comparison at z' and the fixed denominator w in a compact domain with |Im w|≥η. The actual ratio at z',w is bounded on G by §2. This gives a uniform bound on the B source ratio at all |z|≤L including real numerator. The factor e^{L_N(ζ(z))−L_N(ζ(w))} converting B to Z_prim is bounded by exp(C_L N^-κ), by derivative bound and |ζ(z)−ζ(w)|≤C_L/N. The strictly primitive replacement ratios are therefore uniformly bounded holomorphic functions of z on each fixed enlarged disk, for every good root and every compact off-real w; w denominator is nonzero by the prior relative comparison.

Let F_N(z,w) be the actual source ratio minus its strictly primitive Möbius-zeta replacement. For z in a fixed target compact disk, take three concentric disks centered at a fixed point iη_0>0: small radius <η_0/2 so all those probes off-real, an intermediate disk covering the target disk, and a larger disk of fixed radius. The above bound holds on the larger disk uniformly in all good roots, compact off-real w and all large N. The earlier off-real relative estimate and good-root actual ratio bound give sup |F_N|=O(1/log N+N^-κ) on the small disk. Hadamard three-circles (log-convex maximal modulus) then gives

 sup_{|z|≤L, w in compact off-real domain, α∈G} |F_N(z,w)| ≤ C_{M,L,η,δ}(1/log N+N^-κ)^c

with c>0 depending only on the chosen radii. All functions are holomorphic in z on the enlarged disk, and the denominator fixed in the stated safe domain; no continuation of an unconditioned mixed-ratio expectation is used. This genuinely extends the earlier native compact primitive ratio substitution to unsafe numerator heights and real numerator points **on good roots only**.

Combine §§3–4: for any compact supported nonnegative f, fixed positive bounded microscopic s-range, and desired cutoff accuracy, first choose M to discard common roots of probability ≤C/M, then choose finite Fredholm order k and compact double-contour box cutoff R_0 using the actual source majorants. On that compact box all w stay a fixed imaginary height off-real; replace the true tangent ratio by

 ((h z−2i)/(h w−2i))^N Z_prim(e^{-iα}q(z))/Z_prim(e^{-iα}q(w))

with the uniform additive compact error just proved. The Cauchy singularity |z−w|^-1 remains integrable on the compact box, so kernel integral error is O((1/log N+N^-κ)^c) for each fixed cutoff and M, uniformly in good roots, x/y compact and s-range. The unchanged universal residue term is retained. The bounded finite determinant and Fredholm truncation propagate this o(1) error. This gives an explicit approximation of the actual native **heated bounded weak local Laplace law by direct strictly primitive orbit zeta contour integrals**, with only compact probe boxes on a high-prob root set. It neither claims uniform domination of an uncut primitive contour nor adopts an artificial unitary source. The root indicator and the actual compact primitive values still have to be evaluated; no native Sine₂ or J₂ conclusion follows. In particular removing bad roots for the unbounded pair statistic is still unjustified by this bounded-observable argument.
