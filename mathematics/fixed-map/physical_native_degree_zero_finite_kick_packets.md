# Complete finite kick packets and signed support at the two ends

Use the hypotheses and notation of the uniform kick crossover
(J1)–(J10). In particular \(T=S^t,\ S=L^{-1}\), \(K=\exp(iN\tau
{\rm Op}_N(g))\), \(U=KM\), \(\tau_N=\operatorname{Tr}/N\), and
\(\tau\) is real. Put \(K_s=M^s K M^{-s}\) and \(g_s=g\circ S^s\);
powers with real coefficients below mean the specified exponential,
not a choice of logarithm of K. Clock intervals have length \(O(N)\).
Thresholds in this note may depend on the entire **fixed finite**
list of dates and coefficients. Literal-coupling consequences which
do not need an unspecified threshold are made explicit below.

## P1. A signed term of the true folded expansion

Take \(k=m+1\) on a fixed positive Heisenberg band, set
\(A=U^*-\overline{\tau_N(U)}I\), and number the factors of
\((KM)^k\) from left to right by \(0,\ldots,m\). For a finite set
of dates D, let \(E_D(m)\) be the signed subtotal of the **full
folded** adjoint Lie expansion with positive order at every date
of D and order zero at every other date. Both exterior coefficient
arrays are those of the actual A. The normalization is \(N^{-2}\)
on the unnormalized supertrace, as in (L1). The dates in D consist
of fixed prefix dates p and/or fixed suffix dates \(m-q\), with p,q
nonnegative integers independent of N and m; the two lists are
disjoint eventually. These are orders of the **adjoint**
exponential, not independent unconjugated path selections.

For every fixed nonempty such D and sufficiently small fixed
\(\tau\ne0\),
\[
 \boxed{\quad
   \sum_{m\in I}\left| E_D(m)
      -(-1)^{|D|-1}|D\cap\{0,m\}|\,|\tau_N(M^m)|^2\right|
                       =O_D(1/\log N).\quad}                        \tag{P1}
\]
The two singleton endpoints therefore each give the bare profile,
and requiring **both** endpoints active and all other orders zero
gives **minus twice** that profile. These three conclusions apply
also to the original literal \(\tau=10^{-80}\) without a new
smallness assumption. The bare energy is bounded away from zero
on every fixed positive-width band by J2. In (P1) the absolute value
comes *after* the signed sum within a given support.

Here is the exact relation. For \(B\subset D\), sum unrestricted
orders at its dates and zero orders elsewhere. Let P,Q be its
prefix and suffix lists. The ordered physical matrix is
\[
  W_B=\prod_{i=0}^m (K^{{\bf1}_{i\in B}} M)
     = B_P M^m B_Q M,\qquad
  B_P=\prod_{p\in P}^{\uparrow}K_p,\qquad
  B_Q=\prod_{q\in Q}^{\downarrow} K_{-q}.
\]
Indeed factoring the bare flights puts the date i kick at \(K_i\),
and \(K_{m-q}=M^m K_{-q}M^{-m}\). Since
\(\exp(iN\tau\,{\rm ad}_{{\rm Op}_N(g)})={\rm Ad}_K\), the same
zero-character folding as in (L1) gives the unrestricted subtotal
\[
 \begin{split}
 F_B(m)&=|\tau_N(W_B A)|^2,\\
 \tau_N(W_B A)&=\tau_N(M^m B_Q K^{-1} B_P)
                   -\overline{\tau_N(U)}\,\tau_N(W_B),\\
 E_D(m)&=\sum_{B\subset D}(-1)^{|D|-|B|} F_B(m).                    \tag{P2}
 \end{split}
\]
The last formula is exact inclusion-exclusion, allowed also at
fixed non-small \(N|\tau|\) because each ordered exponential series
converges absolutely at fixed N,m. In particular this is a selection
inside the actual folded expansion, not a perturbative remainder
estimate or an assertion about a restricted deck set.

The first phase coefficient of \(B_Q K^{-1}B_P\) is
\[
                 f_B=-g+\sum_{p\in P}g_p+\sum_{q\in Q}g_{-q}.
\]
It is nonconstant unless B is one of the two singleton endpoints.
Indeed the pullbacks \(g_s\) are linearly independent modulo constants:
on any nonzero T-orbit meeting the Fourier support, the coefficient
sequence is finitely supported and nonzero. Its convolution with a
nonzero finitely supported sequence on \(\mathbb Z\) cannot vanish,
by taking the two highest indices, and T has no periodic nonzero
integer vector. Collecting dates now gives the assertion.
For a singleton endpoint \(B_Q K^{-1} B_P=I\) exactly. Otherwise
the first-order packet bound below gives
\(\sum_m |\tau_N(M^m B_Q K^{-1} B_P)|^2=O(1/\log N)\).
The centering correction in (P2) has squared cost \(O(1/N)\)
by \(|\tau_N(U)|=O(1/N)\) and unitarity. For the two singleton
profiles the resulting \(\ell^1\) square error is \(O(N^{-1/2})\)
by the bounded bare band energy and Cauchy. This proves (P1).
For \(D\subset\{0,m\}\) the only nonidentity words required are
\(K^{-1}\) and K, so (J1) with either sign suffices at the literal
coupling.

More generally, using the first-order crossover below, uniformly
for \(|\tau|\le\tau_0(D)\),
\[
 E_D(m)=|\tau_N(M^m)|^2
       \sum_{B\subset D}(-1)^{|D|-|B|}
                \left|\int e^{iN\tau f_B(z)}dz\right|^2
                     +O_{\ell^1(I)}((\log N)^{-1/2}).              \tag{P3}
\]
This covers the empty support as well. In particular, at both
endpoints the coefficient in (P3) is
\(2(|\int e^{iN\tau g}|^2-1)\).
Here \(O_{\ell^1(I)}(\eta)\) means the sum of absolute errors over
the indicated band is \(O(\eta)\).

## P2. A finite ordered block, including compensated words

Consider any fixed signed list
\[
 B(\tau)=\prod_{\ell=1}^{a}
       \exp\big(iN\tau\,{\rm Op}_N(f_\ell)\big),\qquad
                            f_\ell=t_\ell g_{s_\ell},
\]
in the displayed order, for integer \(s_\ell\) and fixed real
\(t_\ell\). The proof works also for arbitrary fixed real
trigonometric polynomials \(f_\ell\). Its exact integer twisted
symbol has form
\[
       e^{iN\Phi(\tau,z)}A_N(\tau,z),\qquad
       A_N=1+O(|\tau|),                                             \tag{P4}
\]
on a fixed analytic spatial strip, uniformly in N. The phase is
real on real arguments, periodic and independent of N. It is
analytic also in \(\tau\) near zero. In fact apply the characteristic
and ordered amplitude proof of (J8) piecewise: propagate from
the **rightmost** factor first on consecutive unit intervals,
with Hamiltonian \(-\tau f_\ell(z-Jp/(4\pi))\), starting from
zero phase. The total displacement and derivative error on a
reserved tube are \(O(|\tau|)\) for the fixed list. The near-identity
characteristic inversion is uniform through all switches and
holomorphic in the small parameter by the analytic ODE. Across
a fixed strip gap the rth ordered amplitude term is bounded by
\((Ce a|\tau|/D)^r\), since only the simplex volume and the largest
shift bound in the finite list enter. The amplitude is identified
at each real \(\tau\) by uniqueness, as in (J8).

Suppose the first **nonconstant** Taylor coefficient occurs at
order \(r\ge1\). Write
\[
 \Phi(\tau,z)=p(\tau)+\tau^r f(z)+O(\tau^{r+1}),\qquad
 p(\tau)=\sum_{l=1}^{r-1} c_l\tau^l,\quad c_l\in\mathbb R,
 \qquad b_f(x)=\int e^{ix f(z)}dz .
\]
The order-r coefficient f includes any constant part at that order.
Define \(x=N\tau^r\) and
\(\delta_r=\min(1/10,1/(2(r+1)))\). Uniformly for all sufficiently
small real \(|\tau|\), possibly depending on N,
\[
 \boxed{\quad
 \sum_{m\in I}\left|\tau_N(M^m B(\tau))
               -e^{iN p(\tau)} b_f(x)\tau_N(M^m)\right|^2
                 \le C
   \begin{cases}
       N^{-\min(1/2,1/r)},& |x|\le N^{\delta_r},\\
       1/\log N,& |x|>N^{\delta_r}.
   \end{cases} \quad}                                               \tag{P5}
\]
The scalar phase \(e^{iN p(\tau)}\) matters in the complex comparison;
it need not be near one. The assertion assumes a finite r. An
identically cancelling word is instead treated directly.

For small scaled kicks one must **not** truncate the individual
factor series at order \(N^{\delta_r}\) when \(r>1\).
Instead remove \(e^{iN p(\tau)}\). On a fixed strip the remaining
symbol (P4) has norm at most \(C e^{C|x|}\) by the Taylor
expansion. Shifting Fourier contours bounds its coefficient
\(\ell^1\) tail beyond radius \(C' N^{\delta_r}\) by
\(O(e^{-c N^{\delta_r}})\) for \(C'\) large. These retained
integer labels are distinct after folding. The unitarity and
low-orbit argument of (J6) now apply unchanged, since
\(\delta_r\le1/10\). The scalar trace differs from
\(e^{iNp(\tau)} b_f(x)\) by at most
\[
 C\left(|\tau|+|x\tau|+e^{-cN^{\delta_r}}\right)
        \le C' N^{-1/(2r)} .
\]
Indeed use the zero Fourier coefficient, the same alias tail,
and \(|\tau|\le N^{-(1-\delta_r)/r}\).
The bounded bare energy proves the first line.

For larger scaled kicks the phases divided by \(\tau^r\) after
removing \(p(\tau)\) form a compact analytic family with nonconstant
limit f and are all nonconstant for a sufficiently small threshold.
Exactly as in (J10), along the irrational stable line the maximum of
some finite list of derivatives of orders at least two is bounded
below uniformly in the point and the parameter. Otherwise analyticity
and boundedness give a constant on the dense line. In the marked
correlations of B, (J9) applies with its new symbol; scalar phases
cancel. The positive-order stable derivatives of the composed term
are contracted at order l by \(\lambda^{-lj}\). The Poisson
integrals thus have the same finite-type estimate
\(O(|x|^{-1/d})\) for some fixed d at every lag beyond a fixed
threshold, uniformly in the final marker. The large-alias tail
is unchanged. Choose the coefficient of \(\log N\) in the lag
cutoff small relative to \(\delta_r/d\); the bound in (J10) remains
\(O(N^{-\epsilon})\) with some possibly smaller \(\epsilon>0\).
The shell summation in J5 proves an \(O(1/\log N)\) squared band
bound for \(\tau_N(M^m B)\) itself. The same one-dimensional
finite-type estimate gives \(|b_f(x)|\le C(1+|x|)^{-1/d}\)
after increasing d, proving (P5).

## P3. A nonzero quadratic phase for the neighboring commutator

In the Poisson convention \(\{a,b\}=\nabla a\cdot J\nabla b\)
the first two terms of (P4)'s phase are
\[
 \Phi(\tau,z)=\tau\sum_i f_i(z)-
          \frac{\tau^2}{4\pi}\sum_{i<j}\{f_i,f_j\}(z)+O(\tau^3).
                                                                    \tag{P6}
\]
This follows by expanding the eikonal for each left factor acting
on the phase of its right neighbors. The self term vanishes by
\(\{f_i,f_i\}=0\). Thus the ordered commutator
\[
 B=K_0 K_1 K_0^{-1} K_1^{-1}
\]
has r equal to two, with
\(f=-\{g,g\circ S\}/(2\pi)\), as we now verify without a genericity
assumption.

Take an irrational real eigendirection \(\eta\) of S with eigenvalue
\(\mu\). On the nonzero Fourier support of g the maximum of
\(v\cdot\eta\) occurs at a unique v and is positive by symmetry.
For \(g\circ S\) the corresponding unique maximizer is
\(w=\operatorname{sgn}(\mu)T v\). The coefficient of the bracket
at \(v+w\) therefore has just one summand,
\[
              -4\pi^2\,\sigma(v,w)\,g_v\,g_{\operatorname{sgn}(\mu)v}.
\]
It is nonzero because T has no rational eigenline. This frequency
is nonzero, proving the assertion for both signs of the trace.

For the literal ordinary symbol of [TRACE-106 (5)](physical_kick_trace_decay.md)
take \(\eta=(\sqrt2,1)\). The unique highest frequency is \(v=(9,0)\):
the other horizontal indices are smaller, and
\(8\sqrt2+1<9\sqrt2\) for the mixed terms.
The coefficient \(g_v=i/800\) comes from
\(r(q)\sin(2\pi q)/100\). Here \(w=(27,36)\),
\(\sigma(v,w)=324\), and
\[
                  f_{(36,36)}=-81\pi/80000 .                        \tag{P7}
\]
The sign also follows from
\([W_v,W_w]=-2i\sin(\pi\sigma(v,w)/N)W_{v+w}\).

To check the nonzero threshold at the **literal** kick, the four
symbols have coefficient sum \(<2\) each and frequency one-norm
at most 63. On \(|\Im z|_\infty,|p|_\infty<10^{-3}\) the Hamiltonians
without the small parameter have values \(<10\), and first two
derivative row bounds \(<10^9\) by summing the finite Fourier modes.
For complex \(|\tau|\le10^{-16}\), across four unit intervals the
displacement and derivative error are \(<10^{-5}\), by the integral
equation and \(\exp(4\cdot10^9|\tau|)-1\). Start on width
\(5\cdot10^{-4}\), invert on width \(3\cdot10^{-4}\), and integrate
the phase equation at fixed endpoints to get
\(\|\Phi\|\le100|\tau|\), also at intermediate times.
Cauchy in the complex parameter on that disk gives
\(\|\Phi-\tau^2 f\|\le10^{35}|\tau|^3\)
for \(|\tau|\le10^{-80}\). Thus the coefficient in (P7) survives
throughout this punctured interval after dividing by \(\tau^2\).
For the amplitude on real times, reserve a \(10^{-4}\) phase
gap. The first and second spatial derivatives are then bounded
by \(10^7|\tau|\) and \(10^{12}|\tau|\), respectively, by Cauchy.
The two removable differences of (J8) cost at most
\(10^{20}|\tau|/\Delta\) in the transformed generator on the unit
time intervals (shift norm at most \(63/(2N)\) and multiplier
modulus \(<10\)). A further total gap \(10^{-4}\) therefore suffices
for the ordered series at the literal kick, with ample margin.
Compactness gives the required finite type on this entire parameter
interval. Thus (P5) applies with the genuine scale \(N\tau^2\)
also for the original neighboring kick symbols.

The compensated commutator is an auxiliary ordered word of actual
kick factors and their inverses. It is **not** asserted to be a
positive-time subset of the unmodified product. The exact support
selection of that product is instead (P1)–(P3); those conclusions
concern the complete folding, not a selected translated strip,
the remaining distinct-orbit sum, or arbitrary dates growing with N.
