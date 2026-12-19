# An explicit translated-triangle negative contact test

Registered scope: **BGS-TRACE-871**.

This is a located width-ten shifted physical test with the total-angle derivative port weight, not the exact retained half-turn multiplier of the broader theorem. Its signed result concerns duration-resolved nonrotations in the meeting/contact subtotal of the actual returned operator.

Let \(T_W(t)=(1-|t|/W)_+\) with \(L=20\), \(W=5\), and set \(U(t)=T_W(t-L)+T_W(t+L)\). Use \(u=h/d\), \(\mu=N/d\), \(t=(m+\mu h)/N\) and \(a=1/2000\). The nonnegative coefficient weight is
\[
           h^{-2} u\,t\,e^{-a u}U(t).
\]
On \(m\ge h\ge1\) its shifted support is \(15\le t\le25\), and every physical duration satisfies \(m/N\ge 15/(1+\mu)=60/11-o(1)\). The equality of physical durations is enforced by the actual common angle. As in [TRACE-869](physical_native_negative_nonrotation_contact.md), with \(g=\log\det G\) and port phase \(z=e^{-a/d}e^{i\mu\sigma}\) on a real relative-angle lift, this score is
\[
 \frac1{dN}\int_\theta\int_{\mathbb R}
  \frac{N\widehat U(N\sigma)}{2\pi}\,
          \frac{d}{d\sigma}\Im g(z;\theta,\sigma)\,d\sigma .
\]
The complete derivative inserts \(m+\mu h\) on the diagonal tied by the common angle. Both \(\widehat U\) and \(\widehat U'\) are integrable; at fixed \(N\) the return analyticity and geometric \(h\) factor justify interchanging the sums or integrating first by parts. The Fourier kernel need not be nonnegative. Integration by parts and the bounded phase yield absolute total at most \(\|\widehat U'\|_1/4\).

The Fourier transform is \(\widehat T_W(\xi)=W\,\mathrm{sinc}^2(W\xi/2)\), nonnegative of integral \(2\pi\), and \(\widehat U=2\cos(L\xi)\widehat T_W\). The even periodic function \(|\sin L\xi|\) has mean \(2/\pi\) and nonconstant harmonics at \(2nL\), which integrate to zero against \(\widehat T_W\) because \(T_W(2nL)=0\). Thus \(\int|\sin L\xi|\widehat T_W(\xi)\,d\xi=4\). The initial \(\mathrm{sinc}^2\) lobe has variation one, and each later positive side lobe has exactly one local maximum of height at most \(1/(n\pi)^2\); the latter follows because the derivative numerator \(x\cos x-\sin x\) is monotone between consecutive zeros of \(\sin x\). Summing both halves bounds \(\|\widehat T_W'\|_1\le 2W+4W\sum_{n\ge1}(n\pi)^{-2}=8W/3\). Consequently
\[
      \frac14\|\widehat U'\|_1\le 2L+\frac43W=\frac{140}{3}.
\]

The genuine positive meeting rotation pairs rotate both the port words and their resolved physical durations; any label-rotated but differently timed pair is in the complementary class. Count partners once, with the exponentially small proper-period correction previously established. For \(h/d\in[7.5,12.5]\) their actual meeting mass is \(h(1-e^{-h/d})+o(h)\) uniformly by the no-meet rotation calculation. Their duration concentrates at \(m=\mu h+o(N)\) by the actual tilted Markov chain of return lengths. All other such rotation contributions are nonnegative. Therefore the positive part has lower limit at least
\[
 \frac12\int_{15}^{25} t\,T_W(t-L)e^{-at/2}(1-e^{-t/2})\,dt
 \ge 50 e^{-1/160}(1-e^{-7.5})>49.19 .
\]
The last strict inequality follows from \(e^{-1/160}\ge159/160\) and \(e^{-7.5}<1/100\). The signed complementary contact score thus has a strictly negative upper limit. The profile's triangular corners cause no convergence difficulty, since the proof uses the integrability of its Fourier derivative, not pointwise differentiability of \(U\). If a smooth profile is preferred, convolve \(U\) with an even nonnegative compact unit mollifier at scale \(\delta\). The absolute bound worsens by at most \(\delta\|\widehat U\|_1/4\), while the positive rotation integral is continuous under uniform convergence; the strict gap survives. This does not settle the canonical band, nor the sign of the unmarked no-meeting subtotal.
