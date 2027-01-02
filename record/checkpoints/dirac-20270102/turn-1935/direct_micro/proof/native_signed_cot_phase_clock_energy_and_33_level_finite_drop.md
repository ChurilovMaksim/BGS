# Exact signed cot–phase energy identity and a strict physical clock-energy decrease on the first 33 native levels

**Native numerical conclusion.** Let \(N=41^n,\ 1\le n\le33\), \(m=T=5N/41\),
\(U=e^{iN10^{-80}A_N}M_N\) the *unchanged* map; \(\operatorname{tr}_N=\operatorname{Tr}/N\),
and set \(Y=|\operatorname{tr}_N U^T|^2\). Apply just one rank-one gate
\(U_{\psi,h}=(I+(e^{i\psi}-1)hh^*)U\), with independent phase having
Poisson density \(P_{1-2\epsilon}(\psi)d\psi/(2\pi)\).
This is an auxiliary probe of the native spectrum, not a surrogate
for \(U\). For any physical unit-norm tight-frame law
\(\mathbb E hh^*=I/N\), including the **uniform position basis**,
the right derivative of the signed normalized clock-energy response satisfies
\[
  \left.\frac{d}{d\epsilon}\right|_{0+}\mathbb E
     |\operatorname{tr}_N U_{\psi,h}^T|^2 < -0.215 .                  \tag{1}
\]
For a Haar port, or the *physical flat four-phase* port
\(h_x=N^{-1/2}\zeta_x\) with independent fourth roots of unity in the
original position basis, the effect persists uniformly at genuine positive
aperture, at every one of the 33 true levels:
\[
  \mathbb E|\operatorname{tr}_N U_{\psi,h}^T|^2
       \le Y-0.18\,\epsilon,\qquad 0<\epsilon\le10^{-4}.               \tag{2}
\]
Moreover more than one third of the ports in either law, held fixed and
without averaging the port again, have signed phase-averaged response
\(\le Y-0.05\,\epsilon\) **simultaneously** on this whole interval.
This is a signed finite global return-energy change. It is not a limiting
raw spectral law, not the aligned local determinant-ratio generator and
not a proof of signed cancellation on the full canonical window.

## 1. Exact finite cot energy identity for every clock and port

For any finite unitary \(U\), unit vector \(h\) and \(m\ge1\), let
\(p_m=\operatorname{Tr}U^m\),
\(f(z)=\sum_{\ell\ge1}f_\ell z^\ell,\ f_\ell=\langle h,U^\ell h\rangle\),
and \(s(z)=f(z)/(1+f(z))\). Since \(1+2f\) is the Carathéodory transform
of the positive finite spectral-weight measure of \(h\), \(s\) is analytic
inner with \(s(0)=0\), including noncyclic or repeated spectrum. Indeed
the positive real part in the disk and imaginary boundary values off the
finite pole set give the assertion directly. The powers \(s^k,\ k\ge1\)
are orthonormal in the Hardy space of the disk: off-diagonal inner products
are the means of nonconstant positive powers of \(s\) or their conjugates.
Thus for \(A_k=[z^m]s(z)^k\), \(A_k=0\) for \(k>m\) and
\(\sum_{k\ge1}|A_k|^2\le1\) by Bessel against \(z^m\).
Also \(\sum A_k=f_m\).

Write \(p_m(y)=\operatorname{Tr}[(I+(y-1)hh^*)U]^m\) for complex \(y\).
The rank-one determinant lemma gives the exact polynomial identity
\[
  p_m(y)-p_m=\sum_{k=1}^m c_k(y^k-1),\qquad c_k=(m/k) A_k.         \tag{3}
\]
Indeed the determinant ratio is
\(1-(y-1)f(z)=(1-y s(z))/(1-s(z))\); apply the logarithmic Taylor
series at zero. Put \(b_r=\sum_{k=r}^m c_k\). Then
\((p_m(y)-p_m)/(y-1)=\sum_{r=1}^m b_r y^{r-1}\).
For unit \(y\) with Poisson law \(q=1-2\epsilon\), the entire
analytic polynomial has mean \(p_m(q)\). For fixed finite \(N,m\),
using Fourier multipliers \(q^{|k-l|}\), or the last divided difference
and dominated convergence, gives
\[
 \left.\frac{d}{d\epsilon}\right|_{0+}\mathbb E_\psi
       |\operatorname{tr}_N U_{\psi,h}^m|^2
 =-4\frac mN\Re(\overline{\operatorname{tr}_N U^m}f_m)
       +4\left(\frac mN\right)^2
            \sum_{r=1}^m\left|\sum_{k=r}^m\frac{A_k}{k}\right|^2.     \tag{4}
\]
For clarity, \(|y-1|^2P_q(\psi)/\epsilon\to4\) for a.e. \(\psi\) as
\(\epsilon\downarrow0\), and is bounded by \((1-q^2)/(\epsilon q)\)
for \(q>0\). The cross term differentiates to \(-4m\Re(\bar p_m f_m)\)
before division by \(N^2\). The indispensable remainder in (4) is a
**positive square of complete tails of coherent return orders**, not a
sum of squares order by order.

The coefficient-space quadratic form in (4) has entries
\(G_{kl}=\min(k,l)/(kl)=1/\max(k,l)\). Its op norm is at most 4:
Schur weight \(w_k=k^{-1/2}\) gives
\[
 \sum_l G_{kl}w_l = k^{-1}\sum_{l\le k}l^{-1/2}
                   +\sum_{k<l\le m}l^{-3/2}\le4w_k
\]
by elementary integral comparison. Apply weighted Cauchy (or the symmetric
Schur estimate) and Bessel. With \(t=m/N,\ b_m=\operatorname{tr}_N U^m\),
any tight-frame port law therefore satisfies the all-clock signed bound
\[
  -4t|b_m|^2\ \le\ L_m\ \le\
                 -4t (|b_m|^2-4t),                                 \tag{5}
\]
where \(L_m\) is the actual derivative of the *full* normalized clock energy.
This alone does not force any sign when \(t>1\).

## 2. Positive phase aperture: quantitative remainder without a polynomial-degree blowup

Let \(D_m(h)=\sum_{\ell=1}^{m-1}|f_\ell|^2\).
For \(q=1-2\epsilon>0\), integration of (3) gives
\[
 p_m(q)-p_m=-m\int_0^{2\epsilon}g_m(v)dv,\quad
 g_m(v)=[z^m]\frac{s(z)}{1-(1-v)s(z)}
       =[z^m]\frac{f(z)}{1+v f(z)}.
\]
We have \(\Re f\ge-1/2\) in the disk, so the analytic multiplier
\((1+vf)^{-1}\) has Hardy multiplier norm at most \((1-v/2)^{-1}\).
The first \(m-1\) nonconstant coefficients of \(f/(1+v f)\) have
\(\ell^2\) norm at most \(\sqrt{D_m(h)}/(1-v/2)\): truncate \(f\)
to those coefficients before multiplying and project the output.
Now \(g_m(v)-f_m=-v[z^m]f\cdot f/(1+v f)\), so convolution Cauchy
gives \(|g_m(v)-f_m|\le vD_m(h)/(1-v/2)\).
The cross-term error from replacing \(g_m(v)\) by \(f_m\) in the
phase integral is bounded by \(4t\,\epsilon^2 D_m(h)/(1-\epsilon)\)
in the normalized clock energy. The remaining positive variance term
uses \(|y-1|^2 P_q(\psi)\le(1-q^2)/q\) and (3), hence is at most
\(4t^2(1-q^2)/q\). Thus at every clock and every individual port
\[
 \frac{\mathbb E_\psi|\operatorname{tr}_N U_{\psi,h}^m|^2-|b_m|^2}
      {\epsilon}\le
 -4t\left[\Re(\bar b_m f_m)
      -\frac{\epsilon D_m(h)}{1-\epsilon}
      -4t\frac{1-\epsilon}{1-2\epsilon}\right].                   \tag{6}
\]
No requirement \(\epsilon m\ll1\). If the port is an actual eigenstate,
large \(D_m=m-1\) correctly prevents an unjustified positive-aperture
extension based on tightness of a frame alone.

## 3. Absolute finite native pre-revival trace budget from all-label transport

For the uniform physical flat four-phase mask,
\[
 \mathbb E_h|f_\ell|^2 =
 |b_\ell|^2+
 \frac{N-\sum_x |(U^\ell)_{xx}|^2}{N^2}\le |b_\ell|^2+N^{-1}.
\]
This follows from the balanced fourth root moment (diagonal and exchange,
subtracting the duplicate). For a Haar unit vector the exact second tensor
moment gives \(\mathbb E_h|f_\ell|^2=(N|b_\ell|^2+1)/(N+1)\), with
the same upper bound. We prove
\[
                     \mathbb E_h D_T(h)<528.                        \tag{7}
\]
Work in unfolded coordinates on a length-\(N\) circle. The bare split
Cartan spectrum has eight complete cycles on each valuation annulus
\(j=0,\ldots,n-1\), each cycle of length \(T/41^j\), plus one singleton;
see physical_native_41_n33_full_four_clock_form_factor.md §2, the
identical order lift at every smaller level. Each bare component is
a shifted complete sublattice, of spacing \(D 41^j,\ D=N/T=41/5\)
and total mass \((8T/N)41^{-j}\). Transport its share of uniform
circle measure to the nearest tooth, of mean distance \(D 41^j/4\).
The cost for each component is exactly 2, and the singleton costs \(1/4\).
Thus the normalized \(W_1\) from uniform to bare is at most \(2n+1/4\).
The maintained all-label Cayley transport is \(<.043\) through \(n\le32\);
TRACE1600 §3 (5) gives \(<.233+.01614\) at \(n=33\) by the true
two-leg matching. Consequently the uniform-to-actual mean distance
\(W<66.5\) for all these levels.

Partition the native unfolded circle into \(K=2T\) half-open cells of
width \(w=N/K=41/10\). Let \(M_j\) be their *true* counts. For any
coupling to unit density \(dx\) (mass \(N\)), the mass assigned to cell
\(j\) is \(M_j\). Its transportation cost is at least
\(\int_0^\infty(M_j-w-2u)_+du=(M_j-w)_+^2/4\), since the width-\(u\)
neighborhood has source measure at most \(w+2u\), also across the seam.
Summing gives \(\sum M_j^2/N\le2w+8W\). For the nonnegative \(K\)-Fejér
kernel \(\mathcal F_K=(1/K)(\sin(K\theta/2)/\sin(\theta/2))^2\),
Fourier multipliers \(1-|\ell|/K\) imply
\[
 1+\sum_{1\le\ell<T}|b_\ell|^2\le
 N^{-2}\sum_{i,j}\mathcal F_K(2\pi(x_i-x_j)/N)
 \le 4K N^{-2}\sum_j M_j^2 .
\]
For the last estimate, cell distances 0 and \(\pm1\) cost \(K\),
whereas at cyclic cell-distance \(d\ge2\) the sine lower bound gives
\(K/[4(d-1)^2]\); \(\sum_j M_j M_{j+d}\le\sum_j M_j^2\). The total
coefficient is at most \(3+\pi^2/12<4\). It follows that
\(\mathbb E D_T(h)\le 8+32 W/w+T/N<528\), as claimed. This finite
trace budget uses the full pre-return clock range and no pair-count
uniform integrability premise.

## 4. Native sign, positive fraction of physical masks, and scope

The true restored-phase coherent revival satisfies
\(\Re(\bar\omega b_T)>.96415\) at \(n=33\) by TRACE832,
physical_native_41_n33_grouped_first_return.md. Through \(n\le32\)
the common scalar bare \(M^T=\omega I\), the Cayley matching
\(<.043\) and the \(2\pi T/N\) unfolded Lipschitz bound give
\(\Re(\bar\omega b_T)>1-2\pi(5/41)(.043)>.96415\).
Hence \(|b_T|^2>.96415^2\) throughout. Equations (5) and (6), using
\(t=5/41,\ \epsilon\le 10^{-4},\ \mathbb E D_T<528\), yield
(1)–(2) by rational arithmetic. For the individual-port assertion note
\(1-\Re(\bar b_T f_T)\ge0\), of mean \(1-|b_T|^2<1-.96415^2\).
The probability of either \(\Re(\bar b_T f_T)<.8\) or \(D_T>2000\)
is at most \((1-.96415^2)/.2+528/2000<2/3\).
For all remaining fixed ports (6) is \(<-0.05\) simultaneously throughout
the stated interval. This gives many actual flat physical masks rather
than an existential arbitrary Hilbert-space direction only.

The form-factor clock \(T/N=5/41\) is **below** the canonical post-Heisenberg
band. These bounds neither (i) establish a lower bound on \(|b_T|\) at
\(n>33\), (ii) control all higher moments of rank-one displacements, nor
(iii) equate a signed derivative of a globally phase-coherent clock observable
with the local positive-ratio stationarity test in 79a49d81. They show a
substantial and directionally negative auxiliary response of an actual
normalized deterministic return, not a decay law of the unperturbed map.
