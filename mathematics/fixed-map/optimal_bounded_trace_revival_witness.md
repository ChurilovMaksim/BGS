# Optimal compact variance-budget witnesses for an actual normalized trace revival

Claim: **BGS-TRACE-389**.

Let \(z_j=e^{2\pi i\theta_j}\), \(1\le j\le N\), be arbitrary circle
nodes, including repetitions, let \(\Xi_N\) be their uniform-origin
periodic unfolded process on the line, and write
\(T_N(k)=N^{-1}\sum_j z_j^k\). No distribution or moment assumption on
these finite spectra is required. The comparison process \(\Xi\) has
intensity one and translation-invariant variance
\[
  \operatorname{Var}_{\Xi}\Xi(f)
    =\int_{\mathbb R} S(s)|\widehat f(s)|^2\,ds,\qquad
  \widehat f(s)=\int f(x)e^{-2\pi isx}\,dx ,
\]
where for complex \(f\) the variance means the squared absolute deviation.
Assume \(0\le S(s)\le C|s|^\alpha\) with \(0<\alpha\le2\). The formula is
used for the profiles below; both expectations exist by the first
intensity. In particular Sine\(_2\) has \(C=\alpha=1\) and
\(S(s)=\min(|s|,1)\). This follows from the sine determinantal
pair identity: the squared sinc kernel has Fourier transform
\((1-|s|)_+\), leaving that variance multiplier after the diagonal term.

## The fixed-support optimum for the homogeneous variance budget

For \(L>0\), let
\[
 w_{\alpha,L}(x)
 =\frac{(1-x^2/L^2)_+^{\alpha/2}}
        {L\,\mathrm B(1/2,1+\alpha/2)},\qquad
 a_\alpha=\frac{\Gamma((1+\alpha)/2)\Gamma((3+\alpha)/2)}
                  {\pi^{1+\alpha}}.
\]
Of all mass-one real functions in \(H^{\alpha/2}(\mathbb R)\) supported
on \([-L,L]\), even allowing signed functions, \(w_{\alpha,L}\) uniquely
minimizes the homogeneous variance budget
\[
 \mathcal Q_\alpha(f)=\int |s|^\alpha|\widehat f(s)|^2\,ds,\qquad
 \mathcal Q_\alpha(w_{\alpha,L})=a_\alpha L^{-1-\alpha}.                 \tag{1}
\]
This is optimal for the homogeneous *upper bound* on the variance,
not a minimization of the exact Sine\(_2\) variance at each finite width
or of all bounded point-process observables.

To prove (1), put \(s_0=\alpha/2\). The unnormalized beta profile belongs
to \(H^{s_0}\). For \(0<s_0<1\), near each endpoint this follows from
the fractional quadratic form for \(x_+^{s_0}\) on a bounded collar:
the inside-inside integral reduces by \(y=t x\) to a constant times
\(\int_0^1(1-t^{s_0})^2(1-t)^{-1-2s_0}\,dt<\infty\), and the
inside-outside part is bounded by the integral of
\(x^{2s_0}x^{-2s_0}\). Multiplication by the smooth nonvanishing factor
at either endpoint and the smooth interior do not affect finiteness.
For \(\alpha=2\) the truncated parabola is in \(H^1\).
[Dyda, Theorem 1](https://arxiv.org/pdf/1103.3387v2#page=1), with
\(d=1\), \(p=\alpha/2\) and with sign changed from the stable generator (this specialization is credited there to Getoor),
gives the constant positive value of the fractional Laplacian on the
interior. The hypergeometric factor there equals one at the stated
\(p\), and after normalization the value is
\((2\pi)^\alpha a_\alpha L^{-1-\alpha}\).
For \(\alpha=2\) this follows directly by differentiating twice in the
interior. The multiplier of this operator is \((2\pi|s|)^\alpha\).
Therefore the quadratic-form cross pairing with any smooth function
supported strictly inside the interval is \(a_\alpha L^{-1-\alpha}\)
times its mass. It extends to every \(H^{s_0}\) function supported on
\([-L,L]\) by first contracting the support via dilation and then
mollifying inside; dilation and mollification converge in \(H^{s_0}\)
and the masses converge by bounded support. Testing with \(w_{\alpha,L}\)
gives the value in (1). For any other admissible \(f=w_{\alpha,L}+v\)
one has \(\int v=0\). The cross pairing is zero, so
\(\mathcal Q_\alpha(f)=\mathcal Q_\alpha(w_{\alpha,L})+\mathcal Q_\alpha(v)\).
Equality forces the Fourier transform of \(v\) to vanish off zero and,
as \(v\in L^2\), forces \(v=0\).

## Exact Sine₂ variance, and its sharp large-width constant

For contrast with the homogeneous budget, define \(V_L\) to be the
infimum of the **actual** Sine\(_2\) variance over all \(L^2\) mass-one
profiles supported on \([-L,L]\). With
\(K_L f(x)=\int_{-L}^L \operatorname{sinc}^2(\pi(x-y))f(y)\,dy\)
on the interval, the unique minimizer and value are
\[
  f_L^*=\frac{(I-K_L)^{-1}1}{\langle1,(I-K_L)^{-1}1\rangle},
  \qquad
  V_L=\langle1,(I-K_L)^{-1}1\rangle^{-1}.                              \tag{5}
\]
The continuous nonnegative kernel has row integrals strictly less
than one (the full-line integral is one and its tail is positive).
Compactness of the interval gives a uniform strict upper bound.
Schur's estimate and the Neumann series imply coercivity and provide
the stated inverse; minimizing its positive quadratic form at fixed
mass gives (5). The optimizer is positive and continuous *up to the
endpoints from inside*, since the integral adds a nonnegative
continuous term to a positive constant. Its zero extension therefore
jumps at both endpoints. No compact continuous profile can exactly
attain (5), but the infimum is unchanged because smooth interior
profiles approximate it in \(L^2\), with normalization.

One has the quantitative sandwich
\[
 \frac{1}{\pi^2(L+1/(2\pi))^2}\le V_L<\frac{1}{\pi^2 L^2}.              \tag{6}
\]
For the lower bound convolve any competitor with the uniform
probability density on \([-1/(2\pi),1/(2\pi)]\), whose Fourier multiplier
is \(\sin(s)/s\). The pointwise inequality
\(|s|\,|\sin(s)/s|^2\le\min(|s|,1)\) shows that the original variance
dominates the homogeneous energy of the convolved mass-one density.
That density has the widened support, so (1) gives the bound.
Testing with the semicircle gives the strict upper bound, since the
difference between the two multipliers has positive mass on its
nonzero Fourier tail. More generally the same convolution lower
bound uses \(|s|^\alpha|\sin(s)/s|^2\le\min(|s|^\alpha,1)\) for
\(0<\alpha\le2\). Positivity of the finite inverse asserted in (5)
is specific to the sine kernel.

For example, the rescaled optimizers \(L f_L^*(Lx)\) converge in
\(L^2([-1,1])\) to \(w_{1,1}\) with error \(O(L^{-1/2})\). In these variables the quadratic form
is \(L^2\operatorname{Var}=\int\min(|s|,L)|\widehat u(s)|^2\,ds\),
which dominates \(\|u\|_2^2/16\) uniformly for \(L\ge1\): the Fourier
mass on \(|s|<1/8\) is at most \(\|u\|_2^2/2\) by the interval support.
The mass-zero difference between \(u_L\) and \(w_{1,1}\) is orthogonal
to the minimizer in the quadratic form. Its form norm squared is
therefore the gap of their form values, which is \(O(L^{-1})\) by (6).
The rescaled infimum \(L^2 V_L\) is strictly increasing: for
\(L'<L\), the \(L\)-minimizer has a nonzero entire Fourier transform,
so on the set where \(\min(|s|,L')<\min(|s|,L)\) the two values differ
strictly. Testing that minimizer in the \(L'\)-problem proves the
strict inequality. This is exact variance optimization for linear
statistics, not optimization of all nonlinear bounded witnesses.

For the normalized homogeneous beta window \(w_{\alpha,1}\), the
clipped-multiplier deficit has the exact first-order tail
\[
 a_\alpha-\int\min(|t|^\alpha,L^\alpha)
                 |\widehat w_{\alpha,1}(t)|^2\,dt
 =\frac{\alpha\Gamma((\alpha+3)/2)^2}
        {(\alpha+1)\pi^{\alpha+3}L}+O_\alpha(L^{-2}).                  \tag{7}
\]
Indeed let \(\nu=(1+\alpha)/2\);
[NIST DLMF 10.9.4](https://dlmf.nist.gov/10.9.E4) gives
\(\widehat w_{\alpha,1}(t)=\Gamma(\nu+1)J_\nu(2\pi t)/(\pi t)^\nu\)
for \(t>0\). The squared leading asymptotic from
[DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3) is
\(\Gamma(\nu+1)^2\pi^{-\alpha-3}t^{-\alpha-2}
 [\cos^2(2\pi t-\pi\nu/2-\pi/4)+O_\alpha(t^{-1})]\).
Integrate this on \(t>L\) against \(2(t^\alpha-L^\alpha)\).
The oscillatory part is \(O_\alpha(L^{-2})\) by integration by parts;
the nonoscillating integral of \(t^{-2}-L^\alpha t^{-\alpha-2}\)
is \(\alpha/((\alpha+1)L)\). The pointwise asymptotic error also
integrates to \(O_\alpha(L^{-2})\).
Using this beta trial profile and the spreading lower bound proves
\(\ a_1-L^2 V_L=\Theta(L^{-1})\) for the actual sine variance; it
does **not** identify the second coefficient of the true minimizer.
The analogous two-sided order follows for the abstract clipped
\(\alpha\)-quadratic form, without asserting a point process for
each such structure factor.

## A bounded continuous, unmodulated test

Set \(F(\Xi)=(1-\Xi(w_{\alpha,L}))_+\). It takes values in \([0,1]\)
and is continuous for the vague topology. Given \(k\ne0\), uniform-origin
Fourier integration gives
\[
 \mathbb E_{\Xi_N}F\ge \frac{|T_N(k)|}{2}
                  |\widehat w_{\alpha,L}(k/N)|,\qquad
 \mathbb E_{\Xi}F\le\frac{\sqrt{C a_\alpha}}{2L^{(1+\alpha)/2}}.          \tag{2}
\]
Indeed \(Z=\Xi_N(w_{\alpha,L})\) has mean one, so
\(2\mathbb E(1-Z)_+=\mathbb E|Z-1|\). A nonzero Fourier coefficient of
\(Z-1\) has magnitude \(|T_N(k)\widehat w_{\alpha,L}(k/N)|\), bounded by
that \(L^1\) norm. For the target use the same mean identity and then
Cauchy--Schwarz and (1). The coefficient identity follows by summing
the translates in the periodic unfolding and substituting the origin
variable in the integral over one full period. No prelimit variance
or uniform integrability of squares is needed.
The beta integral gives \(\int x^2w_{\alpha,L}(x)\,dx=L^2/(3+\alpha)\);
hence the real Fourier coefficient is at least
\[
          1-\frac{2\pi^2L^2(k/N)^2}{3+\alpha}.                          \tag{3}
\]
Use its positive part for a lower bound.

For Sine\(_2\) this is the semicircle and \(a_1=1/\pi^2\). If along a
sequence \(\liminf |T_N(k_N)|\ge d>0\) and \(k_N/N\to0\), choosing
\(L=1/d\) gives a bounded continuous gap
\((1/2-1/(2\pi))d>0.3408d\), at diameter \(2/d\).
For a finite nonzero \(b=|k|/N\), optimizing the elementary bound (3)
at \(L=(d\pi^3 b^2)^{-1/3}\), where \(d\le|T_N(k)|\), gives the
lower bound \(d/2-(3/4)d^{1/3}b^{2/3}\) on the same expectation gap.
When this lower bound is positive the use of (3) is valid as written.
One can do better without a numerical Fourier evaluation. If \(b>0\),
choose \(L=9/(10\pi b)\). The semicircle even moments are
\(L^{2j}(2j)!/[4^j j!(j+1)!]\), by a beta integral. In the cosine series
this gives
\[
 \widehat w_{1,L}(b)
 =\sum_{j\ge0}\frac{(-1)^j(9/10)^{2j}}{j!(j+1)!}
 >\frac{29}{45}.
\]
The alternating partial sum through \(j=3\) already exceeds \(29/45\)
(the terms decrease with consecutive ratio \(81/[100(j+1)(j+2)]\)).
The guaranteed finite gap is then greater than \(29d/90-5b/9\),
positive whenever \(d>50b/29\). This only uses a rational series guard.

These are explicit positive local separations, not a purported
necessary bound stronger than the existing qualitative vanishing
theorem at every linear time.

## A bounded frequency-matched test for every fixed linear time band

Fix a carrier \(\kappa\in\mathbb R\) and
\(f(x)=w_{\alpha,L}(x)e^{2\pi i\kappa x}\). Put
\(a=|\int f|\le1\) and define the genuinely bounded continuous test
\[
 \Psi(\mathcal X)=
 \min\bigl(|\mathcal X(f)-\textstyle\int f|,1+a\bigr)
                         +(1-\mathcal X(w_{\alpha,L}))_+ .
\]
Its range is in \([0,1+a]\subset[0,2]\); divide by \(1+a\) if a
unit-range observable is desired. For \(Z<1\), the uncapped magnitude
is at most \(Z+a\), and adding \(1-Z\) leaves at most \(1+a\); for
\(Z\ge1\) this is the cap itself. For \(k
e0\) the exact finite lower bound and comparison upper bound are
\[
 \begin{split}
 \mathbb E_N\Psi&\ge |T_N(k)|\,|\widehat w_{\alpha,L}(k/N-\kappa)|,\\
 \mathbb E_\Xi\Psi&\le
 \sqrt{\int S(s+\kappa)|\widehat w_{\alpha,L}(s)|^2\,ds}
          +\frac{\sqrt{C a_\alpha}}{2L^{(1+\alpha)/2}}.                 \tag{4}
 \end{split}
\]
For the lower bound write \(V=|\mathcal X(f)-\int f|\), \(Z=\mathcal X(w)\).
Then \(V\le Z+a\), so pointwise
\(V\le \min(V,1+a)+(Z-1)_+\). Replace the expectation of the last positive
part by the deficit using the exact mean. Now apply the Fourier
coefficient identity to the complex \(f\).
For the upper bound use variance and (2). In the general structure
factor class,
\[
 S(s+\kappa)\le 2^{(\alpha-1)_+} C(|\kappa|^\alpha+|s|^\alpha),
\]
and the \(L^2\) term scales as \(L^{-1}\). For every fixed \(\kappa\)
the right side of (4) tends to zero as \(L\) grows.

For Sine\(_2\), the first variance in (4) is at most
\[
 \frac{16\min(1,|\kappa|)}{3\pi^2 L}+\frac1{\pi^2 L^2},
\]
using \(\|w_{1,L}\|_2^2=16/(3\pi^2 L)\) and
\(\min(1,|s+\kappa|)\le\min(1,|\kappa|)+|s|\).
Thus an explicit sufficient width for asymptotic gap at least \(d/2\)
in the unrescaled bounded test, for \(k_N/N\to\kappa\) and
\(\liminf|T_N(k_N)|\ge d\), is
\[
 L=\max\left(\frac{6}{\pi d},
             \frac{256\min(1,|\kappa|)}{3\pi^2d^2}\right).
\]
The two positive terms in the upper bound are then each at most
\(d/4\) after using \(\sqrt{x+y}\le\sqrt x+\sqrt y\).
At finite \(N\) keep the mismatch factor in (4); choosing a different
carrier at every \(N\) does not give a single fixed weak-law test.

The [existing fixed-frequency qualitative obstruction](weak_sine2_linear_trace_necessary_20261129.md)
already rules out any persistent peak at \(k=O(N)\) in a weak
Sine\(_2\) sequence. The contribution here is a **specific bounded
continuous support-efficient witness**, with finite coefficients and no
prelimit moment assumption, plus the fixed-support homogeneous optimum.
For an application with a certified input, the
[resolved varying-coupling Pell law](pell_resolved_trace_energy.md)
gives \(T_N(r)\) in modulus asymptotic to
\(\exp(-\sigma^2 a_N^2/2)\) when \(a_N=N\tau_N\sqrt r\) stays bounded.
Indeed its initial-window bound at \(T=r\) controls the single
return error, and \(r/N	o0\). For any fixed bound \(|a_N|\le A\),
use \(d=\exp(-\sigma^2 A^2/2)\) in (2) to give a fixed support,
explicitly bounded weak-local observable separating these sequences
from Sine\(_2\). This improves witness width for that already certified
revival; it is not a new return or an assertion at fixed nonzero
coupling as \(N	o\infty\).

These observations do not produce a new fixed-coupling trace revival.
They can be applied only when a revival is independently certified.
