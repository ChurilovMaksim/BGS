# A strict negative whole-clock entropy–Coulomb response at all first 33 literal levels

**Native signed quantitative consequence, not just an identity.** At \(N=41^n\),
\(1\le n\le33\), denote \(T=5N/41,\ t=T/N,\ b_m=\operatorname{tr}_N U^m\) for the
actual zero-character fixed-coupling propagator. Use either full Haar on unit
ports \(h\) or *physical flat four-phase* masks in the position basis. Let
\(L_m\) be the actual finite-\(N\) Poisson phase derivative of
\(\mathbb E|\operatorname{tr}_N[(I+(e^{i\psi}-1)hh^*)U]^m|^2\) at
\(q=1-2\epsilon,\ \epsilon=0+\). Then, at every one of these true tower levels,
\[
 \boxed{\quad
   \sum_{m=1}^\infty \frac{e^{-m/N}}{4(m/N)^2} L_m < -6.1 .
 \quad}                                                               \tag{1}
\]
The entire left side is an absolutely convergent signed response over **all**
positive clocks with one exponential Heisenberg cutoff. This is not a
fixed-clock positivity certificate, and no truncation of the signed response
to seven selected harmonics is made. Seven actual harmonics are only used
to lower bound a **different, positive** unmarked energy on the RHS of an
exact identity. The Abel/inverse-square weight here is not the canonical
compact post-Heisenberg \(w\). The first 33 levels are finite; no
substitution of later \(n\), no Sine identification.

## 1. Normalizations and structural input

Use the all-clock signed Hardy energy identity of bebd694a, with its positive
coefficient \(E_m(h)=\sum_{r=1}^m|\sum_{k\ge r}[z^m]s_h(z)^k/k|^2\).
For a tight port frame and \(0<\rho<1\), this gives exactly
\[
  \sum_{m\ge1}\frac{\rho^{2m}L_m}{4(m/N)^2}
  =\mathbb E_h\operatorname{Ent}(u_{h,\rho})
     - N\sum_{m\ge1}\frac{|b_m|^2\rho^{2m}}{m},                       \tag{2}
\]
where \(\operatorname{Ent}(u)=\int u\log u\,d\theta/(2\pi)\),
\(u_{h,\rho}=\sum_i p_i P_\rho(\theta-\theta_i)\),
\(p_i=|\langle e_i,h\rangle|^2\). For completeness the short independent
Fisher proof of the generating function for \(E_m(h)\) is as follows. In
the disk, let \(H=(1+s_h)/(1-s_h)\), \(u=\Re H>0\), and
\(F_j(z)=\sum_{k\ge j}s_h(z)^k/k\). On compact subdisks all such series
and derivatives are summable after taking the indicated squares, since
\(|s_h|<1\). Direct differentiation gives
\[
 \sum_j |F'_j|^2=\frac{|s_h'|^2}{|1-s_h|^2(1-|s_h|^2)}
          =\frac{|H'|^2}{4u}.
\]
Thus \(\Delta\sum_j|F_j|^2=\Delta(u\log u)\), because
\(\Delta|F_j|^2=4|F_j'|^2,\ |\nabla u|^2=|H'|^2,\ \Delta u=0\).
Their difference is harmonic and vanishes at zero. Angular averages at
radius \(\rho\) therefore agree. Parseval gives
\(\sum_m E_m(h)\rho^{2m}=\operatorname{Ent}(u_{h,\rho})\).
A reflection of angular convention does not change the integral.
The bound \(E_m(h)\le4\) and fixed \(\rho<1\) justify the series and
the port average in (2). For (1) use \(\rho=e^{-1/(2N)}\).

## 2. Compare the marked output to a *uniform-tooth* positive density

Let \(x_i=N\theta_i/(2\pi)\) and let \(y_i\) be the bare tooth assigned by
the true all-label transport. In the actual split Cartan representation
there are \(T\) equally spaced distinct teeth, spaced \(D=N/T=41/5\)
in unfolded units, of multiplicities
\(d_j=8\sum_{b=0}^{n-1}{\bf1}_{41^b\mid j}+{\bf1}_{j=0}\),
\(0\le j<T\), up to a common phase; write \(d(y_i)\) for its multiplicity.
Reference label probabilities \(q_i=1/(T d(y_i))\) induce uniform
reference mass \(1/T\) per tooth. The positive Poisson density of those
uniform teeth is exactly
\[
 u_{\rm grid}(\theta)=P_{\rho^T}(T(\theta-\theta_0)),\qquad
 \max u_{\rm grid}=\frac{1+\rho^T}{1-\rho^T}=\coth(t/4).             \tag{3}
\]
Marginalization, or pointwise log-sum, bounds the KL divergence of the
angular outputs by that of their joint label and output. Consequently
\[
 \operatorname{Ent}(u_{h,\rho})\le
 \log\max u_{\rm grid}+\sum_i p_i\log(p_i/q_i)
 +\sum_i p_i\,D\!\left(P_{\rho,\theta_i}\,\middle\|\,P_{\rho,\phi_i}\right),
                                                                         \tag{4}
\]
where \(\phi_i=2\pi y_i/N\). No independence of the true spectral weights
is assumed. Since either port law is tight and \(N\mathbb E\sum p_i^2\le2\),
Jensen gives the expected mark entropy \(\mathbb E\sum p_i\log(Np_i)\le
\log2\). For the four-phase mask the individual fourth moments are
\((2-\sum_x|e_i(x)|^4)/N^2\); for Haar they are \(2/[N(N+1)]\).
The remaining mean label term is the bare-tooth multiplicity entropy,
bounded by
\[
 \frac1N\sum_j d_j\log(d_j/D)
 \le\log\left[\frac1{TD^2}\sum_jd_j^2\right]<.027 .                  \tag{5}
\]
Indeed \(T^{-1}\sum_jd_j^2=64\sum_{b=0}^{n-1}(2b+1)41^{-b}
 +(16n+1)/T\). The infinite sum is \(42\cdot41/40^2\);
for \(n\ge2\) the correction is at most \(33/205\), while \(n=1\)
gives \(T^{-1}(9^2+4\cdot8^2)\) directly.

For two translated Poisson kernels of equal radius, exact harmonic
mean-value applied to \(\log|1-\rho e^{i\theta}|\) gives
\[
 D(P_{\rho,\theta}\|P_{\rho,\phi})
  =\log\!\left(1+\frac{\sin^2((\theta-\phi)/2)}
                        {\sinh^2(1/(2N))}\right)
  \le \log(1+(2\pi d)^2),                                          \tag{6}
\]
\(d=x-y\) any signed unfolded lift, since \(\sinh(1/(2N))\ge1/(2N)\).
The last function of \(2\pi d\) has Lipschitz constant at most one.
Through level 32, the actual all-label Cayley transport is \(<.043\),
so the average last term of (4) is at most \(2\pi(.043)\).
At level 33, the actual TRACE1600 §3 (5) matching writes \(d=u+v\)
modulo \(N\), with averaged \(u^2<(.233)^2,\ |v|<.01614\). Thus by
concavity of \(\log(1+x)\), positivity, and tightness,
\[
   \frac1N\sum_i D(P_{\rho,\theta_i}\|P_{\rho,\phi_i})
        \le \log(1+(2\pi\cdot.233)^2)+2\pi\cdot.01614.               \tag{7}
\]
These estimates give a single uniform \(\mathbb E\operatorname{Ent}
(u_{h,\rho})<5.55\) at all first 33 levels. For transparent rational
guards, use \(\coth(t/4)\le 1+4/t<34\), \(\log34<3.53,\ \log2<.694\),
\(\pi<22/7\), \(\log(1+((44/7).233)^2)<1.15\),
\((44/7).01614<.102\). Their sum with .027 is \(<5.503\).
Substantial marked crowd at these levels is allowed; the bound is on its
full positive entropy.

## 3. Seven positive actual harmonics beat the whole entropy

For \(1\le k\le7\), all bare labels yield the same \(kT\)-phase
\(\omega^k\). The *actual* trace real part is at least the minimum
of the following two bounds:
\[
 \Re(\bar\omega^k b_{kT})\ge r_k=
 \min\{1-2\pi tk\,(.043),\
       1-(2\pi tk)^2(.233)^2/2-2\pi tk\,(.01614)\}.                 \tag{8}
\]
The first alternative applies at \(n\le32\) by angular Lipschitz and the
same Cayley matching; the second at \(n=33\) by \(1-\cos x\le x^2/2\)
for its first leg and the cosine Lipschitz bound for its second leg.
All seven are strictly positive. Inserting \(\pi<22/7\) and the elementary
odd Taylor lower bound \(e^{-x}\ge\sum_{j=0}^{7}(-x)^j/j!\) for
\(0\le x\le7t<1\) gives the finite rational bound
\[
  N\sum_{m\ge1}|b_m|^2 e^{-m/N}/m
    \ \ge\ \sum_{k=1}^7 \frac{r_k^2 e^{-kt}}{kt}\ >11.67.          \tag{9}
\]
Keeping only these summands is legitimate because every term in this
particular log-energy is nonnegative. Subtracting (9) from the full
entropy bound (4)–(7) in (2) proves (1).

This is a nonlocal first-order response of an explicit positive physical
probe law. The proof uses the actual first 33 levels and never requires
numerical diagonalizations there. The exact signed right-side representation
holds at every level; the native transport bounds used to give it a sign
do not presently hold on an infinite subsequence. In particular removing
the inverse-square Abel clock weight, restricting (1) to the canonical
compact band, or identifying \(J_N(F;U)\) with (1), is not warranted.
