# Exact Heisenberg trace packets and a cubic phase ambiguity invisible on the entire canonical band

**Theorem (odd circular spectra, hence available on every \(41^n\)).** There are two explicitly prescribed deterministic sequences of simple unitary spectra, with the same determinant, such that for every sufficiently large odd \(N\):

1. both have **exactly** \(V_N=8/3\), for the project's sampled one-sided canonical squared tent;
2. their complex power traces are both exactly zero for \(1\le m<N/2-O((\log N)^2)\);
3. on the entire canonical band \(5N/4\le m\le7N/4\), the absolute difference of their **raw unnormalized complex** traces is \(O_A(N^{-A})\) for every fixed \(A>0\), uniformly in \(m\);
4. their unweighted logarithmic gap-peak sets are both within \(O(1/N)\) in unfolded sup distance of the same regular clock;
5. their unmarked, common-spatial-origin microscopic **root** limits are nevertheless distinct. A bounded continuous observable of a point-Palm nearest gap distinguishes them explicitly. Neither root limit is Sine\(_2\).

No eigenphases of the fixed native matrix are being replaced in a proof about that matrix. This is a comparator obstruction on its exact dimensions, clocks and normalization: even superpolynomial accuracy in the full complex canonical-band data and the other listed information does not, for general deterministic spectra, stably identify the microscopic eigenphase law. It does not construct an ambiguity between the *actual* native spectral data and a comparator, or specifically at the Sine critical-point law. The finite odd unweighted inverse and a simpler fixed-envelope construction appear in odd_unweighted_peak_inverse_and_two_crystal_instability.md.

## 1. Exact finite packet formula, not a local-limit substitution

Let \(h(s)=\sum_{|r|\le D}h_r e^{2\pi i r s}\) be any real antiperiodic trigonometric polynomial with \(r\in\mathbb Z+1/2\), \(D<N/2\), \(\|h\|_\infty<1\). Set
\[
 P_{N,h}(z)=z^N+1+2\sum_r h_r z^{N/2+r},\qquad
 p_m=\sum_{P_{N,h}(z_j)=0}z_j^m .
\]
The real dephased polynomial on the unfolded circle is \(2[\cos(\pi x)+h(x/N)]\). Its opposite signs at the two ends of each unit cell give \(N\) distinct unit roots and its determinant is \((-1)^N\). Use \(H(z)=\sum_r h_r z^r\) as a formal Laurent polynomial in \(z^{1/2}\). The generating identities
\[
 -\sum_{m\ge1}\frac{p_m}{m}z^{-m}
 =\log(z^{-N}P_{N,h}(z))
 =-\sum_{j\ge1}\frac2j\,T_j(-H(z))z^{-jN/2}                     \tag{1}
\]
hold as formal series at infinity, where \(T_j(\cos\phi)=\cos(j\phi)\). Indeed \(\log(1-2ut+t^2)=-2\sum_{j\ge1}T_j(u)t^j/j\), by factorization over a formal quadratic extension or by differentiation and the Chebyshev recurrence. Substitute \(t=z^{-N/2}\), \(u=-H(z)\). This substitution is locally finite in the formal series, since its \(j\)-th summand has top degree at most \(-j(N/2-D)\). The half-integer exponents give integer powers after multiplication, since \(N\) is odd and all powers in \(T_j\) have parity \(j\).

Thus the exact positive clock trace is the sum of components indexed by \(j\), supported in \(|m-jN/2|\le jD\), with coefficient \(p_m/m=(2/j)[T_j(-h)]_{jN/2-m}\) when no other packet overlaps. In particular for \(N>16D\) and \(5N/4\le m\le7N/4\) only \(j=3\) can contribute, and all its harmonics fit in the band. With \(A_h=3h-4h^3\),
\[
 \frac{p_m}{m}=\tfrac23[A_h]_{3N/2-m},\qquad
 V_N=16\sum_{r\in\mathbb Z+1/2}
       (1-4|r|/N)^2\!\left(1+\frac{4r^2}{9N^2}\right)|[A_h]_r|^2 .     \tag{2}
\]
In the energy the summand vanishes outside \(|r|\le3D\) because its coefficient is zero. Indeed before averaging \(r\) and \(-r\), the multiplier is \(16(1-4|r|/N)^2(1-2r/(3N))^2\); \(h\) is real, making the coefficient moduli symmetric. These are exact Fourier coefficients of the *unmodified monic finite polynomial*, not a prelimit stationary model. The same formal calculation makes \(p_m=0\) identically for \(0<m<N/2-D\).

As one simple finite consequence, the two fixed-shape profiles \(a\cos\pi s\) and \(b\cos^3\pi s\) of the preceding companion can be tuned separately at each sufficiently large \(N\) for exactly \(V_N=8/3\) by continuity and (2). Their different microscopic limits persist because their limiting energy functions are strictly increasing for amplitudes in \((0,1/2)\): \(u\mapsto 3u-4u^3\) is strictly increasing on \([0,1/2]\), and both profiles are nonzero on positive measure. We next make not merely their scalar energies, but their *whole complex high-band traces*, asymptotically indistinguishable.

## 2. A nontrivial phase ambiguity with controllable analytic tails

Let \(r_0=(2/3)^{1/3}\) and fix a compact real interval \(I\subset (0,1)\) with \(r_0\) in its interior. In this section \(r\in I\) is a shape parameter, not a Fourier index. For \(z=e^{2\pi i s}\) define
\[
 B_r(z)=\frac{z+r}{1+rz},\qquad
 W_r(s)=e^{\pi i s}
  \exp\!\left(\tfrac12[\log(1+r e^{-2\pi i s})-\log(1+r e^{2\pi i s})]\right).
\]
Use the usual power-series logarithms on a fixed strip \(|\Im s|<c_I\) where \(r e^{2\pi|\Im s|}<1\) for all \(r\in I\). Then \(W_r(s)^2=B_r(e^{2\pi is})\), \(W_r(s+1)=-W_r(s)\), and \(W_r\) is unit modulus for real \(s\). Write \(W_r=e^{i\theta_r}\) there; no particular lift of \(\theta_r\) is necessary. For \(\omega=e^{2\pi i/3}\) let
\[
 h_{1,r}=\frac{W_r-W_r^{-1}}{2i},\qquad
 h_{2,r}=\frac{\omega W_r-(\omega W_r)^{-1}}{2i}.
\]
These are real antiperiodic analytic functions, both bounded by one on the real axis. They give the *identical signed cubic function*
\[
 3h_{1,r}-4h_{1,r}^3=3h_{2,r}-4h_{2,r}^3
 =A_r(s)=\frac{W_r^3-W_r^{-3}}{2i}.                               \tag{3}
\]
This is not just equality of power spectra. For the uniform \(s\in[0,1]\), every nonnegative integer \(j\) satisfies \(\int W_r^{2j}\,ds=r^j\): the analytic function \(B_r^j\) on the disk has value \(r^j\) at zero. It follows that
\[
 16\int A_r^2\,ds=8(1-r^3),\quad
 \int h_{1,r}^2\,ds=\tfrac12(1-r),\quad
 \int h_{2,r}^2\,ds=\tfrac12(1+r/2).                               \tag{4}
\]
In particular the common canonical value tends to \(8/3\) at \(r=r_0\) while the two slow second moments differ by \(3r_0/4>0\).

Use \(D_N=\lfloor(\log N)^2\rfloor+1/2\). Truncate each \(h_{i,r}\) at \(|\ell|\le D_N\) and multiply by the same \(1-e^{-cD_N}\), for a sufficiently small fixed \(c>0\), giving \(\tilde h_{i,N,r}\). Uniform strip bounds for \(W_r,W_r^{-1}\) and their first \(r\) derivatives imply uniform exponential decay of the half-integer Fourier coefficients of \(h_{i,r}\) and its first \(r\) derivative, by shifting the real Fourier integration contour on a period two (or on one period after removing \(e^{\pi i s}\)). The same estimates hold with any fixed powers of frequency in the coefficient norm after reducing the decay exponent. Choose \(c\) strictly below the tail exponent. Then for all large \(N\), \(\|\tilde h_{i,N,r}\|_\infty<1\) even if an untruncated envelope attains one; their real \(s\)-derivatives of all fixed orders are bounded. The difference from \(h_{i,r}\), including its first \(r\)-derivative, is \(O(e^{-c' D_N})\) in every fixed polynomially weighted Fourier \(\ell^1\) norm for some \(c'>0\). The algebra product inequality for these norms and (3) give this same bound for the difference between their cubic functions and \(A_r\).

Define \(V_{i,N}(r)\) by the exact finite (2), and also define \(V_N^*(r)\) by the same sum and multiplier with the *full* infinite Fourier coefficients of \(A_r\). In this last auxiliary sum the printed polynomial multiplier is used also outside \(|\ell|\le3D_N\); it grows at most polynomially there and does not change it into a physical band sum. The weighted exponential bounds yield
\[
 \|V_{i,N}-V_N^*\|_{C^1(I)}\le C e^{-c'D_N},\qquad
 \|V_N^* -8(1-r^3)\|_{C^1(I)}=O(N^{-1}).                           \tag{5}
\]
For the second bound expand the multiplier about \(16\); its difference is bounded by \(C(1+|\ell|)^4/N\), and use Parseval (4), also after one parameter derivative. Thus both finite functions decrease strictly near \(r_0\), with derivative bounded away from zero uniformly there, and bracket \(8/3\) on any sufficiently small fixed neighborhood. Define \(r_{i,N}\) to be their unique roots there of \(V_{i,N}(r)=8/3\). Both converge to \(r_0\), and (5) with the mean-value theorem gives \(|r_{1,N}-r_{2,N}|\le C e^{-c'D_N}\). Use precisely these finite parameters, not just their common limit, in the spectra. Their true finite \(V_N\) coincide exactly with the requested scalar.

The two resulting cubics in (2) differ in Fourier \(\ell^1\) norm by \(O(e^{-c'D_N})\), using (3), the derivative bound and that parameter difference. Each band trace difference is therefore at most \(CN e^{-c'D_N}\), superpolynomially small in \(N\). Note that most band clocks on both arrays are zero exactly by the packet support. The common determinant and long exact trace prefix follow already from (1). Strict unit-root simplicity at all sufficiently large odd dimensions is supplied by the truncated strict envelope inequality above.

## 3. What differs after these observations have been matched

The actual critical points solve \(\sin(\pi y)=\tilde h'_{i,N,r_{i,N}}(y/N)/(\pi N)\); the uniformly bounded first derivative gives exactly one peak at \(j+O(1/N)\) for every integer \(j\), by the same sign-change and degree argument as for a fixed envelope. The roots still lie one per open unit cell. Uniform convergence of the envelopes to \(h_{i,r_0}\) and uniform continuity of arcsine on \([-1,1]\) give, for every cell uniformly,
\[
 x_j=j+\tfrac12+(-1)^j d_i(j/N)+o(1),\qquad
 d_i(s)=\arcsin(h_{i,r_0}(s))/\pi .
\]
This step does not use a bounded arcsine derivative, which would be false for these profiles. In every finite spatial window the limit is the stationary mixture over \(s\in[0,1]\) of the two-site period-two crystals translated uniformly over a period. Even and odd Riemann sums and the uniform fractional origin give this assertion; at most two points occupy any unit interval before the limit, so no rare local mass is missed. The possible contact values \(|h_{i,r_0}(s)|=1\) have zero Lebesgue measure since the envelope is analytic and nonconstant. The limit is thus simple almost surely.

At a uniform spectral label the random limiting gap is \(g=1\pm2d_i(s)\) with equiprobable sign, using the same \(s\)-law. The bounded continuous gap statistic \(\sin^2(\pi(g-1)/2)\) has expectation precisely \(\int h_{i,r_0}^2\,ds\), which differs between the two arrays by \(3r_0/4\) by (4). In particular their weak stationary root laws cannot agree (their nonreduced point-Palm laws are determined by the common stationary laws and intensity, or apply the direct uniform-label construction). Each configuration is exactly period-two and contains two points per such period. The sine process does not have this property: it has positive probability of an interval shorter than two containing three points, since its third factorial density is strictly positive on triples of distinct arguments (positive definite Gram matrix of three distinct continuous exponentials on the Nyquist interval). Positive mean for this nonnegative locally finite triple count implies positive probability. This proves non-Sine for each comparator without assuming that their smallest gaps stay uniformly positive.

**Boundary.** The ambiguity loses the frequency branches selected by the cubic, and does not preserve every Heisenberg clock band simultaneously; (1) states what other packets see. Nor do we prove that an array sharing a Sine limit of these observables can be chosen as a counterexample. The construction strictly separates the specified, unusually rich finite observations for general deterministic spectra, with no numerical extrapolation or random alteration of physical phases.
