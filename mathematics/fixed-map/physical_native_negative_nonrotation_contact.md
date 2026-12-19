# A strictly negative duration-resolved nonrotation contact test

Registered scope: **BGS-TRACE-869**.

This is a noncanonical, positive clock test of the actual contact subtraction, not a result about the full physical spectral statistic or about the no-meeting complement. It does not impose a separate local detector on the constituent paths. Its radial port factor and every retained physical coefficient weight are nonnegative.

Use the original actual returned \(\Phi\) and its doubled operator \(Y(\theta,\sigma)\), no-meet compression \(T\), and diagonal resolvent \(G(z)\) of the signed contact Gram identity. At equal physical duration let \(c_{h,m}\) be the real coefficient of \(\operatorname{Tr}(Y^h-T^h)\), obtained by the common actual angular average as in that identity. Let \(d=\operatorname{rank}P\sim(4/7)N\), \(\mu=N/d\), and \(r=e^{-a/d}\).

Take \(V_1=\phi*\tilde\phi/\|\phi\|_2^2\) for smooth compactly supported nonnegative real \(\phi\ne0\), so \(V_1(0)=1\), \(V_1\ge0\), and \(\widehat V_1\ge0\). Set \(V_B(t)=V_1(t/B)\) for a fixed \(B>1\), and \(K_N(\sigma)=N\widehat V_B(N\sigma)/(2\pi)\) on the real lift. Set the port phase jointly as \(z=r e^{i\mu\sigma}\), and use the analytic branch \(g(z;\theta,\sigma)=\log\det G(z;\theta,\sigma)\) with \(g(0)=0\). Define the tested signed contact subtotal
\[
  \mathcal D_N(B) =
     \sum_{h,m\ge h}
       \frac1{h^2}\frac h d\,\frac{m+\mu h}{N}\,
       e^{-a h/d} V_B((m+\mu h)/N)\,c_{h,m}.
\]
It is exactly
\[
    \frac1{dN}\int_0^{2\pi}\int_{\mathbb R}
      K_N(\sigma)\,
      \frac{d}{d\sigma}\Im g(r e^{i\mu\sigma};\theta,\sigma)
                    \,d\sigma\,\frac{d\theta}{2\pi}.
\]
Here the derivative is **total** along the displayed joint curve: it differentiates the actual physical angle as well as the port angle. Indeed Jacobi gives \(g=\sum_h z^h Z_h/h\), with \(Z_h=\operatorname{Tr}(Y^h-T^h)\). Integrating the common angle first fixes equal duration \(m\) and yields a real coefficient \(c_{h,m}\) with phase \(e^{i(m+\mu h)\sigma}\). Taking the imaginary part and differentiating multiplies the cosine by \(m+\mu h\); Fourier inversion with \(K_N\) gives precisely \(V_B\). For each fixed \(N\) the actual return is analytic in its angles on a neighborhood of the boundary, and \(r<1\). Fixed-\(h\) duration sums and the \(h\) series may therefore be differentiated after restriction to the boundary: the derivative grows at most linearly in \(h\) times a fixed \(N\)-dependent constant in the unitary/compression estimates, and the geometric factor \(r^h\) is summable. Equivalently first integrate by parts against the Schwartz kernel and use the uniform geometric bound \(|Z_h|\le 2d^2\) and absolute convergence before differentiation. Compact support of \(V_B\) leaves only finitely many \(h,m\) at each \(N\).

The eigenvalues of \(G\) lie in the open right half-plane. The analytic logarithm therefore satisfies \(|\Im g|\le\pi d/2\) on the entire real \(\sigma\) curve. An integration by parts gives
\[
   |\mathcal D_N(B)|
    \le \frac{\pi}{2}\frac{\|\widehat V_B'\|_{L^1}}{2\pi}
    =C_\phi B .
\]
This is a total signed bound, not a bound for the individual coefficients or a transfer of the earlier signed port derivative bound to the total derivative.

To identify a positive subfamily, expand each actual return in its exact coherent Schur coefficient by physical duration. A rooted paired word belongs to the duration-resolved rotation class if the second word is a cyclic shift of both the first port-label word **and** its duration vector. Its summand is nonnegative, the product of \(|(A_j)_{xy}|^2\) at matching edges. Count a pair once even if a proper stabilizer allows multiple shifts; the bound on proper-period port words in the native rotation calculation handles that overcount. Rotated labels with different duration vectors are in the complementary class. The no-meet exclusion is only the aligned fixed-relative-root test; the contact rotation subtotal is the total positive rotation subtotal minus the one that never meets. For each fixed compact positive band of \(u=h/d\), the actual native Markov transition \(W=\sum_j|A_j|^{\circ2}\) and its no-meet rotation estimate give
\[
                 \mathcal R_h=h(1-e^{-h/d})+o(h).
\]
Here the full cyclic rotation weights are \(h+o(h)\) by the flat bistochastic chain, and the contact part removes \(h e^{-h/d}+o(h)\) by [TRACE-798](physical_native_rotation_meeting_deficit.md), in the duration-resolved realization. The duration tilt of \(W_j=|A_j|^{\circ2}\) concentrates the positive rotation mass at \(m=\mu h+o(N)\) uniformly over each such fixed band; bounding tails without the meeting condition is sufficient.

Now choose \(a=1/B\), and take a fixed subband \(u\in[c_0 B,c_1 B]\) with \(0<c_0<c_1\) chosen so \(V_1(2u/B)\ge v_0>0\). Take \(B\) fixed and large before the \(N\) limit. On this subband, \(e^{-u/B}\) and \(1-e^{-u}\) are bounded below independently of \(B\), and \(t=(m+\mu h)/N=2u+o(1)\) on all but negligible positive rotation weight. In the displayed test, the positive rotations after division by \(h^2\) therefore give the subband lower limit
\[
     \liminf \mathcal R_N^{\rm test}(B)
       \ \ge\ 2\int_{c_0 B}^{c_1 B}
              u e^{-u/B} V_1(2u/B)(1-e^{-u})\,du
       \ \ge\ c_\phi B^2 .
\]
All omitted rotation terms are nonnegative, so no small-\(h\) asymptotic is needed. The complementary duration-resolved nonrotation contact score has upper limit at most \(C_\phi B-c_\phi B^2<0\) for a sufficiently large fixed \(B\). This is a genuine signed upper bound in the original returned contact model for this test. It does not identify a limit or a sign for the canonical squared tent, the entire no-meet spectator, or the full original form factor.

## If desired, support wholly away from short physical clocks

Take a smooth even \(0\le \chi_0\le1\) equal to one on \([-4,4]\) and supported in \([-5,5]\), and replace \(V_B(t)\) by \(U_B(t)=V_B(t)(1-\chi_0(t))\). Each clock coefficient weight remains nonnegative. The Fourier kernel need not be nonnegative, which is not used in the total-derivative integration-by-parts bound. By the product Fourier inequality,
\[
 \|\widehat U_B'\|_1\le B\|\widehat V_1'\|_1+
          (2\pi)^{-1}\|\widehat V_B\|_1\,\|\widehat{t\chi_0}\|_1
             \le C_1 B+C_0,
\]
because the Wiener norm of \(V_B\) is scale invariant. For the fixed large \(B\) chosen above the positive rotation band is past the cutoff, giving the same lower bound \(c_\phi B^2\). The complete coefficient test is now supported on shifted \(t=(m+\mu h)/N\ge4\), hence \(m/N\ge4/(1+\mu)>1.4\) for large \(N\) by \(m\ge h\), and is also bounded above by a constant depending on \(B\). Thus the strict negative conclusion can be placed entirely on a compact genuine post-Heisenberg physical-duration band, while still not being the original canonical weight.

One may furthermore impose a compact port-count window away from zero without changing the order comparison. Multiply the coefficient by a fixed nonnegative smooth \(\psi(h/(Bd))\), equal to one on the witness band \(h/(Bd)\in[c_0,c_1]\), with compact support away from zero. Act on \(\Im g\) by periodic angular convolution in an auxiliary port angle, with even multiplier \(\psi(|h|/(Bd))\). The convolution kernel has uniformly bounded \(L^1\) norm by the standard second-difference estimate for a smooth compact multiplier. The convolution commutes with the total \(\sigma\) derivative along the port/physical curve. Thus the \(O(B)\) bound persists and the positive lower band is unchanged. This allows both port count and physical duration to be supported in compact macroscopic bands. Since \(\frac14\|\widehat U'\|_1\ge(\pi/2)\|tU(t)\|_\infty\), while the positive rotation limit for a nonnegative test of width \(w\) is at most \(\frac w2\|tU(t)\|_\infty\), this proof by itself cannot make the analogous comparison win for a canonical-width \(1/2\) test. That is a limitation of the uniform strip-bound method, not a proof of the opposite canonical sign.

## The exact retained half-turn prefactor also gives strict negativity

Use instead the exact retained prefactor
\[
 b_h=\frac{(1-e^{-2h/d})^2}{(2h)^2}
     =\frac1{d^2}\int_0^1\int_0^1 e^{-2(u+v)h/d}\,du\,dv .
\]
Keep the same shifted time \(t=(m+\mu h)/N\) and notched profile \(U_B(t)\). This result does not need the total derivative in the previous proof. For each mixture radius use the exact lifted port-current identity of [TRACE-867](physical_native_signed_gram_joint_abel.md), with real \(\sigma\) and port phase \(\mu\sigma\). The complete normalized complex port current is bounded by \(1/a\) for \(r=e^{-a/d}\), \(a=2(u+v)>0\). The Fourier kernel of \(U_B\) has bounded total variation independent of \(B\), because the normalized Wiener norm of \(V_B=V_1(\cdot/B)\) equals \(V_1(0)=1\) and multiplication by the fixed notch \(1-\chi_0\) multiplies the norm by at most \(1+\|\widehat\chi_0\|_1/(2\pi)\). Therefore the entire signed clock test obeys the uniform bound
\[
 \left|\sum_{h,m\ge h} b_h U_B((m+\mu h)/N)c_{h,m}\right|
       \le \left(1+\|\widehat\chi_0\|_1/(2\pi)\right)\log 2 ,
\]
regardless of the fixed choice of \(B\). The \(u,v\) mixture has \(\int a^{-1}du\,dv=\log2\). The clock coefficients are still nonnegative; as in the prior subsection the signed Fourier kernel does not require positivity.

The selected positive meeting rotations contribute at least \(c/h\) at each \(h\) with \(h/d\in[u_0,c_0 B]\), for any fixed \(u_0>3\) and small enough \(c_0>0\). Indeed their meeting mass is at least \(c h\) uniformly on this fixed compact band, their positive durations concentrate at \(m=\mu h+o(N)\), and \(U_B(2h/d)\) is bounded below there above the notch. The lower bound times \(b_h\) follows since \(1-e^{-2h/d}\) is bounded away from zero. Summing that subband and taking \(N\to\infty\) gives a positive lower bound \(c'\log B-O(1)\). Choose \(B\) large but fixed so this exceeds the uniform total bound. All other rotation terms are nonnegative. Hence the exact retained half-turn normalization itself gives a strictly negative upper limit for its complementary duration-resolved contact subtotal, supported wholly at \(m/N>1.4\) for sufficiently large \(N\). No local residual tag is attached to these trajectories. The optional consistent rounded clock differs by \(o(1)\) in the complete score by the same Fourier/shift estimate in TRACE-867; the rotation lower bound is unchanged by a rounding error bounded uniformly by one date. This is the contact subtraction in the retained spectator model for that broad clock profile, not a transfer of an all-lone approximation outside its established weight scope and not the original canonical form factor.
