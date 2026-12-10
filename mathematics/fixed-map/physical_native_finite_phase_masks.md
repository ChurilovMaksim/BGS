# Finite phase masks with logarithmic randomness for the native Heisenberg readout

**BGS-TRACE-442 (scoped).**

In the [native one-state band theorem](physical_native_time_band_concentration.md)
and [exponential tail refinement](physical_native_band_exponential_tails.md),
one random native-coordinate phase vector is held fixed across the clocks.
Here only its preparation design is changed: the kick, Hilbert space,
position basis and the observed expressions are untouched. This does
not claim a single physical measurement of one copy returns all complex
amplitudes at all clocks.

**Exact low-order replacement.** Independent uniform continuous phases
can be replaced, for the first two moments of every band energy, by
**merely 8-wise independent uniform fifth roots**. For
\(b_m=N^{-1}\sum_{xy}\bar\xi_x(U^m)_{xy}\xi_y\),
\(H_a=\sum a_m |b_m|^2\), each monomial of \(H_a^2\) has at most eight
coordinate occurrences and each coordinate exponent lies in \([-4,4]\).
The circular and fifth-root expectations both vanish unless every net
exponent is zero; 8-wise independence factors the relevant expectations.
The same is true of \(H_a\), products \(H_aH_b\), and hence their first
two moments and covariances, **exactly at each dimension**. All variance,
mean, absolute-if-bounded and relative-if-diverging conclusions of the
native variance theorem survive unchanged. On a fixed macroscopic clock
interval \(J\), the integrated cumulative-discrepancy argument gives
\[
  \mathbb E\|\Delta_N\|_{{\rm BL}^*(J)}
      \le C_J\bigl[\sqrt{(1+C_{\rm central}(J))/T}+1/T\bigr]
\]
directly from the matching second moments of every prefix. These claims
do not assert the same full distribution or tails from only eight-wise
independence. Here and below \(T=\lfloor c\log N\rfloor\).

The number five cannot be lowered among cyclic uniform alphabets if
*exact* variance matching is required for every finite unitary. For
example the dimension-3 unitary swapping the first two coordinates and
fixing the last gives \(H=|b_1|^2=(1+z+z^{-1})^2/9\), where \(z\) is the
relative phase of the first two entries. In \(H^2\) the constant Laurent
coefficient is \(19/81\), and the coefficients at \(\pm3,\pm4\) are
\(4/81,1/81\). Uniform third or fourth roots add terms to this second
moment while leaving \(\mathbb EH=1/3\) unchanged; binary signs already
change the mean. This finite counterexample is not the physical unitary,
nor a claim that fewer levels cannot approximate its asymptotic statistics.

### Explicit codebook; distinguish entropy from a fixed binary seed

For any prime power \(q\), choose \(d=\lceil\log_q N\rceil\) (at least
one), \(N\) fixed distinct points \(x_i\in\mathbb F_{q^d}\), and a
fixed nonzero \(\mathbb F_q\)-linear map \(\ell:\mathbb F_{q^d}\to\mathbb F_q\).
Choose \(k\) independent uniform coefficients \(a_0,\dots,a_{k-1}\) in
the extension and use the phase masks
\[
 \xi_i=\exp\!\left(\frac{2\pi i}{q}\,
   \mathrm{label}\!\left(\ell\!\left(\sum_{r=0}^{k-1}a_r x_i^r\right)\right)\right),
\]
where \(\mathrm{label}\) is *any bijection* with \(\{0,\dots,q-1\}\);
it need not be additive. The first \(r\) columns of the evaluation
matrix at \(r\le k\) distinct sites form an invertible Vandermonde
matrix. Hence the selected polynomial values, their \(\ell\)-images,
and their phase labels are jointly uniform and independent. This construction
uses no information about the eigenbasis or the requested clock band.

For the minimal \(q=5,k=8\) choice this is exactly \(8d\) random base-5
digits, entropy \(8d\log_2 5\), and a codebook of at most \((5N)^8\)
masks; exact sampling may use rejection if only fair bits are available.
For a *fixed-length* fair-bit seed choose \(q=8,k=8\) instead: eight
mask levels and \(24\lceil\log_8 N\rceil\le8\log_2 N+24\) fair bits
suffice, with no rejection. Exact low-order equality follows equally
since no nonzero exponent of magnitude at most four is divisible by 8.

### Higher confidence with a still polylogarithmic seed

Let \(p\) be an integer with \(1\le p\le C_0 T\), \(q>4p\) a power of
two less than or equal to \(8p\), and use \(k=8p\) in the construction.
Every monomial of the even power \((H_a-D_a)^{2p}\), where
\(D_a=\sum a_m|{\rm tr}_N U^m|^2+N^{-1}\sum a_m\), involves at most
\(8p\) sites and has coordinate exponents of magnitude at most \(4p\).
Thus its expectation exactly matches the continuously random preparation.
This uses \(8p\,d\log_2q\le8p(\log_2 N+\log_2 q)\) fair bits.

In the continuous model, the good-event proof of the exponential band
estimate gives for each normalized \(0\le a\le A\) in a prescribed
\(O(N)\) band
\[
 \|H_a-D_a\|_{2p}
       \le C\{\sqrt{D_a\,p/T}+p/T\}+C N p_N^{1/(2p)},\qquad
       p_N=N e^{-c_1N/T}.
\]
Indeed on the common good event use
\(H-D=2\sqrt D(\sqrt H-\sqrt D)+(\sqrt H-\sqrt D)^2\) and its Gaussian
root moments; on its complement use the deterministic \(O(N)\) bound.
For \(p\le C_0T\) the last term is \(o(1/T)\) uniformly. By exact even
moment matching, Markov gives the *coded* tail
\[
 \Pr\{|H_a-D_a|>C[\sqrt{D_a\,p/T}+p/T]\}\le e^{-2p}                   \tag{1}
\]
after increasing the absolute band constant. It implies a root error
\(O(\sqrt{p/T})\) with the same probability: when \(\sqrt D\le\sqrt{p/T}\)
bound \(\sqrt H\) directly, and otherwise divide by \(\sqrt H+\sqrt D\).
For \(K\le e^p\) prescribed bands use one coded mask and a union bound.
The same moment estimate for the cumulative prefix energies and Minkowski's
inequality give the [bounded-Lipschitz discrepancy](physical_native_band_exponential_tails.md)
bound \(C_J[\sqrt{(1+C_{\rm central}(J))p/T}+p/T]\) with failure at
most \(e^{-2p}\). At constant accuracy this permits exponentially small
failure in \(T\) with only \(O((\log N)^2)\) fair bits. Vanishing error at
this confidence rate is not asserted: for a vanishing root error choose
\(p=o(T)\). The mask parameters depend on the confidence sought; no
sub-Gaussian tail for arbitrary order is implied for fixed \(k=8\).

### Fixed-label marked spectral readout

For the separate [native microscopic marked-spectrum bridge](physical_native_coordinate_single_state_bridge.md),
use any one fixed alphabet \(q\ge3\) that is a prime power (in particular
\(q=5\) or \(8\)) and \(k=k_N\to\infty\), however slowly. Every *fixed*
joint polynomial moment of finitely many amplitudes
\(Z_j=\sum_x\overline{u_{jx}}\xi_x\) then eventually equals its value
for independent \(q\)-th roots. The latter are centered, bounded and
proper complex variables (\(\mathbb E\xi^2=0\)); uniformly for fixed
tuples of distinct orthonormal eigenrows, the actual short-time estimate
\(\max_{j,x}|u_{jx}|\to0\) gives the same joint standard circular
Gaussian limit. For example Cramér–Wold plus Lindeberg proves weak
convergence in the independent model; all fixed moments are uniformly
integrable by the bounded-variable exponential moment bound for each
real linear combination (or finite cumulant expansion). Gaussian moment
determinacy now transfers the same joint limit to the coded masks.
The original finite-window truncation and double-origin argument
therefore give the same one-random-mask local Laplace criterion. This
uses only \(O(k_N\log N)\) randomness at a fixed alphabet, not any
Gaussian statement about all \(N\) components simultaneously. The exact
eight-wise low-moment result by itself is not a full Laplace-transform
theorem or a BGS law.
