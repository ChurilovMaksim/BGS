# The full Heisenberg-clock Floquet trace has exponential algebraic degree on almost every bare-supported returning Bloch sheet

This is the actual full \(m\)-step twisted Floquet trace, not just its individual kick gates. Retain the true \(N=41^n,\ \tau=10^{-80}\), any clock \(5N/4\le m\le7N/4\), the common normalized comb lift, and all actual returning characters \(\chi\). Write \(p_\chi(t)=\operatorname{Tr}(V_{N,\chi}^{(m)}(t))\), \(p_0\) the same physical time on the closed zero fibre, and \(Z_\chi=p_\chi(\tau)/p_0(\tau)\). Let \(\mathscr F\) be the actual zero-twist standard-basis observation field at all 41-tower dimensions, all rational multiples of the time and all coupling derivatives, over any number field \(K\) of bounded degree \(D\). It may be enlarged by all Bloch probes whose denominators are supported at 2 and 41, with arbitrary powers, at all those times and sizes. Write algebraic degree as \(+\infty\) for transcendental values.

Let \(\mathcal S_m=\{\chi:p_\chi(0)\ne0\}\). Its exact fraction of the full returning-sheet group is \(1/|G_m[N]|\): all sheets if \(5\nmid m\), and \(41^{-2\min(n,1+v_{41}(m/5))}\) when \(5\mid m\). For any fixed \(0<\epsilon<\tfrac12\log(3+2\sqrt2)\), on a fraction \(1-O_\epsilon(e^{-c_\epsilon m})\) of this exact support, simultaneously
\[
 [\mathscr F(Y):\mathscr F]\ \ge\ \exp\big((\tfrac12\log(3+2\sqrt2)-\epsilon)m\big),
 \qquad
 Y=Z_\chi,\ \operatorname{Re}Z_\chi,\ \operatorname{Im}Z_\chi,\
                    |Z_\chi-1|^2 .                                      \tag{1}
\]
The bounds are uniform on the full band and in \([K:\mathbb Q]\le D\); since the nonzero \(p_0(\tau)\) lies in the observed field the same complex-degree assertion applies to \(p_\chi(\tau)\) itself. The interferometric squared distance compares to the actual closed return rather than an externally chosen random phase. Its conclusion does not apply to the unreferenced intensity \(|p_\chi|^2\), which has constant bare value on this support. Nor is (1) a decision between finite high degree and transcendence. These are exact restrictions, not a lower bound on the magnitude of the nonlinear change or a proof of cold BGS.

## 1. Complete the genuine physical Gauss sum on its precise support

In the original odd-comb convention \(G=G_m=\operatorname{Fix}L^m\) and its actual common bare one-root amplitude is, up to a common scalar, the quadratic phase \(q(x)=e(NA_m(x))\) of 64e5945c §1 on \(G\). Its polarization
\(\langle x,y\rangle=q(x+y)/(q(x)q(y))\) is the original perfect alternating-coordinate-derived symmetric pairing raised to the \(N\)-th power (see the bare-anchor comparator, or TRACE1239 §§1–2 for the underlying perfect pairing). Thus its radical is exactly \(G[N]\). The original quadratic character is even; on this odd-order radical it is a linear character and even, so is identically one. Squaring the original full group sum gives \(|\sum_x q(x)|^2=|G|\cdot|G[N]|\) by character orthogonality (0ebb4245 §2). The unperturbed \(p_0(0)\ne0\); the exponential-polynomial representation and Lindemann–Weierstrass then also give \(p_0(\tau)\ne0\).

On the annihilator of \(G[N]\) write \(\chi(x)=\langle x,y\rangle\) for \(y\in G/G[N]\); this parametrization is bijective by finite duality. Completing the square in the exact character trace gives
\[
                 p_\chi(0)/p_0(0)=q(y)^{-1}.                            \tag{2}
\]
The value of \(q(y)\) is well defined on the quotient because it is trivial on the radical. A conjugate choice of Fourier sign replaces \(y\) by \(-y\), with no effect on order. Off this annihilator the bare trace vanishes by a radical translation. This proves the claimed support and density, using the explicit 41-valuation of the two invariant factors in 64e5945c §1. No randomization of bare phases is being made.

Write \(a+b\sqrt2=(3+2\sqrt2)^m\), \(g=\gcd(a-1,b)\), and let \(Q\) be the largest divisor of \(g\) coprime to \(82\). By the actual Smith computation f58af47c (independently fb2e4c04 §2), \(G\) has invariant factors \((g,g)\) or \((g,2g)\) at odd or even \(m\). Thus its prime-to-\(82\) summand \(H\) is \((\mathbb Z/Q)^2\); the complementary summand is 2,41-primary. Moreover
\[
                 \log Q=\tfrac m2\log(3+2\sqrt2)+O(\log m).
\]
For clarity, writing \(u+v\sqrt2=(1+\sqrt2)^m\) gives \(g=2u\) at odd \(m\) and \(g=2v\) at even \(m\). The odd case has just one factor of 2; at even \(m\), the doubling law for the \(\sqrt2\) component of \((3+2\sqrt2)^j\) gives \(v_2(g)=O(\log m)\); \(v_{41}(g)\) is zero or \(1+v_{41}(m/5)\) as above. The displayed logarithm follows. Different primary summands are orthogonal; on \(H\) the polarization of \(q\) is a perfect bilinear form. Since \(Q\) is odd and \(q(-x)=q(x)\), \(q(x)^2=\langle x,x\rangle\) and \(q(x)\in\mu_Q\) there. For example evenness gives the first identity; the quadratic law and \(Qx=0\) then give \(q(x)^{Q^2}=1\), excluding an extra sign. The residual factor of \(q\) from the complementary summand has 2,41-smooth order. A uniform supported character gives an independent *uniform* \(x\in H\), even after fixing all other primary data.

## 2. Most of the actual quadratic values have almost full tame conductor

Choose any group basis of \(H\), and write \(q(x)=e(t(x)/Q)\) on that summand. Because 2 is invertible, \(t(x)\) is the ordinary half-diagonal of an invertible symmetric matrix over \(\mathbb Z/Q\). Thus reduction modulo any divisor \(h\mid Q\) is a nondegenerate quadratic form on \((\mathbb Z/h)^2\) and the uniform \(x\) remains uniform after reduction. For \(0\le j<h\), expanding the square of the normalized quadratic character sum gives
\[
 \left|h^{-2}\sum_{a\in(\mathbb Z/h)^2}e(jt(a)/h)\right|
                    \le \gcd(j,h)/h .
\]
Indeed the radical after multiplying the invertible polar form by \(j\) has \(\gcd(j,h)^2\) elements, so character orthogonality gives this bound, also valid at \(j=0\). Therefore
\[
 \Pr(h\mid t(x))\le h^{-2}\sum_{0\le j<h}\gcd(j,h)\le \mathrm d(h)/h,
\]
where \(\mathrm d(h)\) is the number of positive divisors. For \(0<\delta<1\), summing over divisors \(h\ge Q^\delta\) bounds
\[
 \Pr\big(\operatorname{ord}(q(x))<Q^{1-\delta}\big)
       \le \mathrm d(Q)^2 Q^{-\delta}=Q^{-\delta+o(1)} .                \tag{3}
\]
Here \({\rm ord}(q(x))=Q/\gcd(t(x),Q)\). The elementary \(\mathrm d(Q)=Q^{o(1)}\) follows by bounding \(e+1\le p^{\eta e}\) on all sufficiently large prime powers \(p^e\), absorbing the finitely many remaining primes into a constant times \(Q^\eta\). Similarly \(\varphi(s)=s^{1-o(1)}\) from its Euler product, or the same large-prime split. This is a uniform arithmetic counting bound for the actual two-dimensional nondegenerate form, independent of its isomorphism class.

## 3. Transfer of algebraic degree at the unchanged common coupling

Any finite expression in the permitted measurements has Taylor coefficients at zero in \(K(\mu_{2^\infty},\mu_{41^\infty})\) after clearing its actual denominators, by aae55c19 and the genuine comb formula 3576f597. Call this field \(J\). Each measured numerator and denominator is at the same time an algebraic-coefficient finite exponential polynomial in \(t\). If a nonzero polynomial of degree \(h\) over the measured field vanished at \(Y\), clear its true denominators, as well as powers of \(p_0(\tau)\) and its conjugate from the definition of \(Y\). By Lindemann–Weierstrass this gives an identity of the corresponding functions near zero; \(p_0(0)\ne0\). At the first collective nonzero Taylor coefficient of the cleared coefficient vector exactly as in 0b5d7c28, the bare value \(Y^0\) satisfies a nonzero polynomial over \(J\) of degree at most \(h\). This handles coefficients singular at zero and arbitrary numbers of measured levels. It suffices to bound the genuine bare algebraic degree; no Galois action on nonlinear trace values is presumed.

Fixing the complementary primary data in (2), put \(s={\rm ord}(q(x))\) for the \(H\)-part. Then \(Z_\chi^0=\eta\xi\) with \(\eta\in J\) a 2,41-smooth root of unity and \(\xi\) primitive of odd order \(s\) coprime to 41. The full 2,41 cyclotomic union has intersection \(\mathbb Q\) with \(\mathbb Q(\zeta_s)\) by coprime conductors, hence adjoining \(K\) reduces the degree by at most \(D\). It follows that \([J(Z_\chi^0):J]\ge\varphi(s)/D\). As \(|Z_\chi^0|=1\) and \(i\in J\), prescribing its real part, imaginary part, or \(|Z_\chi^0-1|^2=2-2\operatorname{Re}Z_\chi^0\) leaves a polynomial equation of degree two for \(Z_\chi^0\); thus each corresponding bare degree is at least \(\varphi(s)/(2D)\). Insert (3) and \(\log Q\) and choose a sufficiently small fixed \(\delta(\epsilon)>0\) to prove (1).

TRACE1239 supplies a related exact quadratic **determinant** law. The quantities transferred here are instead the original full chronological **trace**, its two referenced quadratures and one referenced intensity, at the same physical clock. The proof uses the bare quadratic phase but does not claim that the full trace is identically that phase at the nonzero coupling. It is also distinct from a single-step kick or a pure-state matrix element of the full return. Averaging over twists or erasing their labels can cancel these high-degree contributions, so no conclusion here about the unmarked critical magnitude or the zero-twist spectral law follows.
