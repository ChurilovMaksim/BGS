# Sharp loss of sign-blind spectral comparison on the physical plateau

**BGS-TRACE-683.**
Use the strict plateau weight of [TRACE-672](physical_native_plateau_deficit_7power.md).
Write \(w_0(t)=16(1-4|t|)_+^2\), \(w(t)=w_0(t-3/2)\),
\(e(x)=\exp(2\pi i x)\), and let \(e(x_j/N)\) be **any** N eigenvalues
with multiplicities, in particular those of the original physical map.
Put \(z_m=\operatorname{tr}_N U^m\) and define
\[
  K_N(d)=\sum_{m\in\mathbb Z} w(m/N)e(md),\qquad
  \langle f\rangle=N^{-2}\sum_{j,k} f((x_j-x_k)/N).
\]
Thus \(V_N=\langle\Re K_N\rangle=\sum_m w(m/N)|z_m|^2\) is the
actual full signed statistic. Let
\(B_N=\langle|K_N|\rangle,\ P_N=\langle(\Re K_N)_+\rangle,
D_N=\langle(-\Re K_N)_+\rangle=P_N-V_N\).
We prove the sharp universal asymptotic floors
\[
                B_N\ge16-o(1),\qquad
                P_N\ge4+V_N/2-o(1).                               \tag{S1}
\]
They are simultaneous even along the odd seven tower, **in comparison
spectra**, not asserted sharp for the physical family itself.
Consequently replacing the spectral kernel by any nonnegative majorant
of its real part loses even the possibility of the \(8/3+o(1)\)
CUE upper bound on this plateau. This includes the replacement by
its positive part; it does not exclude comparisons retaining some
negative terms.

## 1. Exact finite inequality and a literal cancellation cost

For odd \(N\ge3\), write \(K_N(d)=e(3Nd/2)H_N(d)\), where \(H_N\)
is real by reflection of the coefficients. Although \(H_N\) is
antiperiodic, \(L_N(d)=\cos(\pi d)H_N(d)\) has **integer frequencies**
and nonnegative Fourier coefficients \(\ell_j\): it is the average
of the two demodulations by \((3N\pm1)/2\).
In particular \(\ell_j=\ell_{-j}\) and
\(\ell_0=16(1-2/N)^2\).
Pointwise,
\[
  |K_N|\ge L_N,\qquad
  |\Re K_N|\ge L_N\cos^2(3\pi N d).
\]
Since \(\langle e(jd)\rangle=|z_j|^2\), this gives
\[
 \begin{split}
 B_N&\ge\sum_j\ell_j|z_j|^2\ge\ell_0,\\
 P_N-V_N/2=D_N+V_N/2
 &\ge\tfrac14\sum_j\ell_j\big(|z_j|^2+|z_{j+3N}|^2\big)
        \ge\ell_0/4.                                             \tag{S2}
 \end{split}
\]
No positivity of \(H_N\) was assumed. If the scalar plateau meets
its canonical target \(V_N\to8/3\), then necessarily
\[
  \liminf P_N\ge16/3,\qquad
  \liminf D_N\ge8/3,\qquad
  \liminf D_N/P_N\ge1/2 .
\]
Indeed \(D_N/P_N=1-V_N/P_N\). At least half the positive real mass
must cancel. All three constants are sharp under this one scalar
target alone, as proved below.

For the unmodified literal
\(N=7^n,\ 3\le n\le46\), TRACE-672 gives \(V_N<9/4\). Hence on
these 44 sizes the actual negative spectral contribution satisfies
\(D_N>4(341/343)^2-9/8>2.82\). No such signed upper bound is
inferred for an unbounded sequence.

## 2. Absolute-kernel periodization and the extremizing motif

In unfolded units the inverse Fourier transform of \(w_0\) is
\[
  h(x)=16(1-\sin y/y)/y^2,\qquad y=\pi x/2,\qquad h(0)=8/3 .
\]
This follows by integrating \(8\int_0^1(1-s)^2\cos(ys)\,ds\).
It is positive and \(O((1+x^2)^{-1})\). Periodization gives
\[
 N^{-1}K_N(x/N)=\sum_{a\in\mathbb Z} h(x+aN)e(3(x+aN)/2).          \tag{S3}
\]
Indeed the right side is continuous, and its Fourier coefficients
on the N-circle are \(N^{-1}w(m/N)\).
For \(|x|\le N/2\) all terms with \(a\ne0\) have total absolute
value \(O(N^{-2})\). Taking modulus or positive real part therefore
commutes with this periodization up to \(O(N^{-2})\), **not exactly**.
After the double sum the error is \(O(1/N)\), uniformly without
spacing assumptions. In particular
\[
 B_N=\sum_m w_0(m/N)|z_m|^2+O(1/N),
 \qquad
 P_N=\frac1N\sum_{j,k,a}
 h(x_j-x_k+aN)(\cos(3\pi(x_j-x_k+aN)))_++O(1/N).                  \tag{S4}
\]

On the line repeat the four points \(\xi=(0,5/6,10/6,15/6)\) every
four units. For \(N=4M+r,\ 0\le r<4\), use the first M complete
cells and add points \(4M,\ldots,4M+r-1\) on the N-circle.
These are simple spectra, with minimum unfolded gap at least \(5/6\).
For any \(f(x)=O((1+x^2)^{-1})\), the periodized pair sum divided
by N on this spectrum equals
\[
          \Gamma(f)=\tfrac14\sum_{j,k=1}^4\sum_{a\in\mathbb Z}
                          f(\xi_j-\xi_k+4a)
\]
up to \(O(\log(2N)/N)\). Indeed for each source at distance s from
the nearer end of the repeated block, the two periodic configurations
agree inside radius s, with the tails bounded by \(C/(1+s)\) by the
minimum gap. Sum these errors, including the bounded number of extra
sources. The normalization changes by \(O(1/N)\).

For integer b, Fourier series on the 4-circle give
\[
 \Gamma(h(x)e(3bx/2))
     =\sum_{m\in\mathbb Z} w_0(m/4-3b/2)
          \left|\tfrac14\sum_{j=1}^4 e(m\xi_j/4)\right|^2
     =16\,\mathbf1_{\{4\mid b\}} .
\]
Only \(m=6b\) has nonzero weight, and the four phases for \(b=1\)
are exactly the fourth roots of unity. Equivalently the h-weighted
distribution of \(e(3x/2)\) under \(\Gamma\) gives mass 4 at each
fourth root. Therefore (S3)–(S4) imply
\[
      (V_N,B_N,P_N)=(0,16,4)+O(\log(2N)/N)
\]
along every sequence of dimensions. For \(4\mid N\) these values
are exact: in (S3) all lifts have the same phase, so the modulus and
positive part commute with periodization by positivity of h; the
entire configuration repeats the cell without a seam.

For the conditional extremizer, add the second four-point cell
\(\xi'=(0,5/6,8/6,13/6)\). Its phases are \(1,i,1,i\).
For this repeated cell the same Fourier calculation gives moments
\(16,8,0,8\) at \(b=0,1,2,3\) of the h-weighted fourth-root measure.
Its mass at 1 is therefore 8 and at −1 is zero. Its limiting
\((V,B,P,D)\) is \((8,16,8,0)\), compared to \((0,16,4,4)\)
for the first cell. Use \(\lfloor M/3\rfloor\) consecutive cells of
the second type, the other complete cells of the first type and the
same leftover points. The minimum gap is at least \(1/2\), and the
previous tail estimate applies separately inside each block, with
only a bounded number of seams. This gives
\[
          (V_N,B_N,P_N,D_N)=(8/3,16,16/3,8/3)+O(\log(2N)/N).
\]
In fact by varying the proportions, \(P=4+V/2,\ B=16\) are
simultaneously attained in the limit for every \(0\le V\le8\).
These deterministic examples match the indicated scalar values,
not the Sine₂ point process.

**Stronger necessity under weak Sine₂.** For the usual random-origin
unfolded process, weak local convergence alone implies
\(\liminf D_N\ge27/(2\pi)\). Indeed (S4) for the negative part gives
the expectation of the spatial pair test
\(f(x)=h(x)(-\cos(3\pi x))_+\) up to \(O(1/N)\). Use on the first
point a fixed nonnegative continuous compact bump of integral one.
For the second-point difference first truncate f from below by continuous
compact cutoffs, then clip the nonnegative double integral and apply
weak convergence. Remove both truncations monotonically; no prelimit
moment bound is used. Since \(f(0)=0\), the reference expectation is
\(\int f(x)(1-\operatorname{sinc}^2 x)\,dx\), with normalized sinc.
The Fourier transform of \(h(1-\operatorname{sinc}^2)\) is supported
on \([-5/4,5/4]\), so only the mean \(1/\pi\) of the rectified
cosine contributes (its continuous periodic function can be uniformly
approximated by its Fejér sums). The remaining integral is
\(16-\int w_0(t)(1-|t|)_+\,dt=16-5/2=27/2\).
Consequently under both weak Sine₂ and \(V_N\to8/3\), the necessary
cancellation fraction strengthens to
\(\liminf D_N/P_N\ge81/(81+16\pi)\).

## 3. Why the geometric Floquet majorant also fails at linear period

In [the finite overlapping-slab proof, (O6)](physical_native_finite_floquet_overlap_transport.md)
and [the carry-turn proof, §4](physical_native_literal_signed_carry_turns.md)
the upper bound has the form
\(R\,\mathbb E\min(1,c/(Nd))\), \(c=10\), where d is the circular
distance in **radians** of two independent uniform labelled eigenangles.
Uniformly over all spectra and any fixed \(c>0\),
\[
 \inf_{\text{spectra}}\mathbb E\min(1,c/(Nd))
                    =\frac{c}{\pi}\frac{\log N}{N}+O_c(N^{-1}).
\]
Indeed sort the angles cyclically. The forward arc to the j-th successor
has mean \(2\pi j/N\), including multiplicities. For \(j\le N/2\)
use \(\min(1,c/(Nd))\ge c/(c+Nd)\), circular distance at most
the forward arc, and Jensen's inequality for the latter convex kernel.
The resulting average is at least \(c/(c+2\pi j)\).
Use the backward arc for the other half. Summing and dividing by N
gives the lower bound. Equally spaced points attain the same leading
term by direct summation. Thus when \(R=3N/7\) this method pays at
least \((30/(7\pi))\log N-O(1)\), even for optimal spectra.
This does not invalidate the earlier finite sublinear-period estimates.

These are restrictions on sign-blind **proof methods**, distinct from
the previously proved first chronological norm barrier in TRACE-672
and the positive spatial defect comparison in
[TRACE-673](physical_native_relative_plateau_excess.md).
They give no new fixed-coupling asymptotic value of the physical
signed statistic or any one raw normalized trace.
