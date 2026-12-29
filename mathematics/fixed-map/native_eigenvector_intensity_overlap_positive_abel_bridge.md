# Exact native eigenvector-intensity overlap measure and positive Abel/diagonal-return criterion

**Registry:** BGS-TRACE-1970. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to the weighted Dyson phase-family bridge.** This identifies its two-eigenvector diffusion weights as the exact generator-diagonal spectral mass of the native adjoint. A natural microscopic weighted mass bound is equivalent to a positive long-clock return average in the generator basis, not to the existing one-step stochastic gap. The needed bound is not established here.

Keep the exact literal native odd-dimensional \(U_N\) and its fixed exact generator basis \(e_i\). Take an orthonormal Floquet eigenbasis \(\psi_a\) with eigenvalues \(z_a=e^{i\theta_a}\), including arbitrary degeneracies if any. Define
\[
  p_{ia}=|\langle e_i,\psi_a\rangle|^2,\qquad
  C_{ab}=\sum_i p_{ia}p_{ib},\qquad
  \mu_N=\sum_{a,b} C_{ab}\,\delta_{z_a\bar z_b}.
\]
Thus C is exactly the intensity Gram from the weighted Dyson/Brownian bridge, and \(\mu_N\) is a positive finite measure on the circle. The following identities and criterion are exact.

1. For the full adjoint \(Q=\operatorname{Ad} U_N\) on normalized HS, and the full generator-diagonal projector \(D_A\) (including scalar),
\[
 \mu_N(J)=\operatorname{Tr}\big(D_A 1_J(Q)\big),\qquad
                   \mu_N(\mathbb S^1)=N                         \tag{1}
\]
for every Borel arc or measurable set J. In particular aggregate C-weight at degenerate eigenangle gaps is basis-independent. The centered scalar removal subtracts one unit atom at 1.

2. For every integer d, put \(P_N(d)_{ij}=|\langle e_i,U_N^d e_j\rangle|^2\), the actual d-clock transition in the same fixed generator basis. Then
\[
       \widehat\mu_N(d)=\sum_{a,b} C_{ab}(z_a\bar z_b)^d
           =\sum_i |(U_N^d)_{ii}|^2
           =\operatorname{Tr}P_N(d)=:T_N(d)\ge0.               \tag{2}
\]
Thus \(T_N(-d)=T_N(d)\), \(T_N(0)=N\). This is not \(\operatorname{Tr}(P_N(1))^d\), the ordinary powers of the positive one-step transition whose singular gap is already known.

3. For any fixed \(a>0\), let \(r=e^{-a/N}\) and \(K_r(e^{ix})=(1-r^2)/|1-r e^{ix}|^2\) be the positive circle Poisson kernel. The following conditions are equivalent, with uniform constants allowed to depend on a and the fixed arc width:

* Uniform microscopic weighted mass: \(\sup_{|\zeta|=1}\mu_N\{|z-\zeta|\le L/N\}=O_L(1)\) for every fixed \(L>0\). It suffices to require this for one fixed positive L.
* A bounded central normalized positive Abel mass:
\[
 {\cal A}^{\rm diag}_N(a):=
 N^{-1}\int K_{e^{-a/N}}(z)\,d\mu_N(z)
              =1+\frac2N\sum_{d\ge1}e^{-ad/N}T_N(d)=O_a(1).     \tag{3}
\]
It suffices to require (3) at one fixed a>0; it then holds for every fixed a>0.

In particular (3) is also equivalent to a **single positive prefix bound** \(\sum_{1\le d\le\lfloor bN\rfloor}T_N(d)=O_b(N)\) for any one fixed \(b>0\). The same bound then holds for every fixed \(b>0\), and indeed uniformly for late blocks of comparable length. No separate tail hypothesis is needed because \(T_N\) are the nonnegative Fourier coefficients of the positive measure \(\mu_N\). This repairs the earlier tail caveat (see [ERR-143](../../record/audits/dirac_trace1970_prefix_fejer_correction_20261228.md)). This weighted criterion is **sufficient** for the actual unweighted positive microscopic pair tightness, although not equivalent to it: by Cauchy--Schwarz on the N generator-diagonal entries,
\[
            |\operatorname{Tr}U_N^d|^2
             \le N\sum_i |(U_N^d)_{ii}|^2=N T_N(d).
\]
Thus (3) implies
\[
  N^{-2}\operatorname{Tr} K_{e^{-a/N}}(Q_N^{\rm full})
    =1+2N^{-2}\sum_{d\ge1}e^{-ad/N}|\operatorname{Tr}U_N^d|^2
    \le {\cal A}^{\rm diag}_N(a)=O(1).
\]
Here \(Q_N^{\rm full}=\operatorname{Ad} U_N\) on the full N²-dimensional operator space, and the equality is its positive Poisson trace (the unnormalized trace). Since the scalar kernel is bounded below by \(c_{a,L}N\) on the gap arc \(|z-1|\le L/N\), this bounds the unweighted number of actual ordered eigenangle pairs in each such fixed microscopic gap arc by \(O_{a,L}(N)\), including multiplicities. Equivalently, the raw positive stationary common-origin local pair-count criterion of the maintained trace-to-statistics work follows. This does not by itself identify any pair correlation limit or prove the weighted signed factorial sums. The weighted overlap target is therefore a genuinely stronger sufficient positive bound, not an unrelated surrogate; the stated equivalence (3) itself concerns weighted overlap, not pair-by-pair Haar intensity comparison.

## Proof

In normalized HS, \(X_{ab}=\sqrt N\,|\psi_a\rangle\langle\psi_b|\) form an orthonormal adjoint eigenbasis of eigenvalues \(z_a\bar z_b\). The orthogonal diagonal projection has squared normalized norm
\[
 \|D_A X_{ab}\|_{2,N}^2
  =\sum_i |\psi_a(i)|^2|\psi_b(i)|^2=C_{ab}.
\]
Summing over the eigenoperators in any spectral set proves (1), including degenerate gaps; each row of C sums one. The scalar vector I is a unit fixed eigenoperator completely inside D_A, proving the exact centered subtraction. Summing its finite weighted Fourier coefficients in the opposite order gives
\[
 \sum_{a,b}C_{ab}(z_a\bar z_b)^d
 =\sum_i \left|\sum_a|\psi_a(i)|^2 z_a^d\right|^2
 =\sum_i|\langle e_i,U_N^d e_i\rangle|^2 .
\]
This proves (2). In the case of a simple Floquet spectrum, the mass at 1 is exactly \(\sum_a C_{aa}\), so even a bounded weighted cap implies \(\sum_a C_{aa}=O(1)\), the scale of total inverse participation in the generator basis; the native known o(N) centered bound is much weaker.

For fixed r<1 the Poisson series is absolutely convergent against the finite positive measure and (2) gives the translated value
\[
 \int K_r(e^{-i\vartheta}z)\,d\mu_N(z)
      =N+2\sum_{d\ge1}r^d T_N(d)\cos(d\vartheta)
      \le N+2\sum_{d\ge1}r^d T_N(d).
\]
Thus central positive Abel mass dominates that at all angular centers. Uniformly for circular angular distance \(|x|_{\rm circ}\le\pi\), the exact kernel at \(r=e^{-a/N}\) is comparable, with fixed positive constants depending on a, to
\[
                            \frac{N}{1+N^2|x|_{\rm circ}^2},
\]
using \(|1-r e^{ix}|^2=(1-r)^2+4r\sin^2(x/2)\). Bounded (3) therefore bounds the mass of each fixed width L/N arc by the lower bound of this kernel on the arc and the translated upper bound above. Conversely the uniform cap for one width covers each angular strip of width comparable to \(1/N\) by a bounded number of such arcs independent of location. Summing the annular kernel bound over strips then gives \(N^{-1}\int K_r\,d\mu_N\le C_a\sum_{j\ge0}(1+j^2)^{-1}=O_a(1)\). This proves the equivalence and the independence of the chosen fixed width and radial parameter. The same proof with O(1) replaced by o(N) gives the corresponding weaker bounds. For the prefix equivalence, (3) implies the bound for any fixed \(b>0\) by nonnegativity and the lower bound \(e^{-ad/N}\ge e^{-ab}\) on \(1\le d\le\lfloor bN\rfloor\). Conversely, suppose the prefix bound holds for one such \(b\), and set \(M=\lfloor bN\rfloor+1\). The nonnegative Fejér kernel
\[
  F_M(x)=M^{-1}\left|\sum_{j=0}^{M-1}e^{ijx}\right|^2
       =\sum_{|k|<M}(1-|k|/M)e^{ikx}
\]
satisfies
\[
 \int F_M(\theta-\phi)\,d\mu_N(e^{i\theta})
 \le N+2\sum_{d=1}^{M-1}T_N(d)=:A_M^{\rm pref}=O_b(N)
\]
uniformly in \(\phi\), by the finite Fourier expansion and \(T_N(d)\ge0\). For circular distance \(|x|\le\pi/M\), the sine quotient gives \(F_M(x)\ge4M/\pi^2\), including \(x=0\) by continuity. Hence every such arc has mass at most \(\pi^2 A_M^{\rm pref}/(4M)=O_b(1)\). A bounded number of these arcs covers any fixed microscopic width \(L/N\), proving the weighted cap and therefore (3) for every fixed \(a>0\).

For every integer \(h\) the Fourier coefficient of the positive measure \(F_M(\theta)\,d\mu_N(e^{i\theta})\) has absolute value at most its mass, which is bounded above by \(A_M^{\rm pref}\). Expanding it and using the nonnegative coefficients \(T_N\) gives
\[
 \sum_{|j|<M}(1-|j|/M)T_N(h+j)\le A_M^{\rm pref},\qquad
 \sum_{|j|\le\lfloor M/2\rfloor}T_N(h+j)\le2A_M^{\rm pref} .
\]
Thus all translated blocks of length comparable to \(bN\) have uniformly bounded \(O_b(N)\) return sums, and a linear cumulative bound follows by covering. These implications do not establish the needed prefix bound for the actual native map.

## Actual limitation and next requirement

TRACE1447 fixed-iterate regular-slab compactness and high-rank diffusion, used in TRACE1450, give only \(\operatorname{Tr}(D_A1_J(Q_N))=o(N)\) uniformly over fixed microscopic arc widths after the negligible scalar adjustment. By (1) this is precisely an o(N) bound on the same weighted pair measure, and by the preceding positive Abel comparison only \(o(N^2)\) for the corresponding exponentially weighted sum of diagonal returns (plus its zero-frequency term). It is not the O(N) needed in (3). The known singular gap of \(P_N(1)\) bounds powers of that *one-step stochastic matrix*, but \(P_N(d)\) is the coherent native unitary d-step transition: inserting the modulus after every clock does not produce its diagonal return. Static repeated-label deletion and phase-mark design are likewise not a bound for these unrestricted positive diagonal returns. Establishing an actual O(N) weighted long-clock return sum, or a finer genuinely signed/pair intensity estimate, remains an independent problem. Although the weighted cap would imply unweighted positive microscopic tightness as above, it would not ensure the individual \(C_{ab}\) have the Haar relative intensity or make the scaled Dyson/DLR residual vanish.
