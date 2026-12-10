# Exponential root-energy tails and a simultaneous bounded-Lipschitz Heisenberg readout

**BGS-TRACE-440 (scoped).**

Use the actual fixed odd-\(N\) operator \(U_N(10^{-80})\), independent uniform
phases \(w_x=e^{i\alpha_x}/\sqrt N\) in the *original position basis*, and
\(T=\lfloor c\log N\rfloor\) from
[the native time-band variance theorem](physical_native_time_band_concentration.md).
For deterministic weights \(0\le a_m\le A\) supported on any interval
of at most \(C_0N\) consecutive signed clocks, set
\[
  H_a=\sum a_m|\langle w,U^m w\rangle|^2,\quad
  D_a=\sum a_m|{\rm tr}_N U^m|^2+N^{-1}\sum a_m .
\]
There are constants depending only on the stated uniform bounds and the
fixed short-time input such that for every sufficiently large odd \(N\),
every finite deterministic family \({\cal A}_N\) of such bands/weights,
and every \(s\ge0\), **one and the same preparation** obeys
\[
 \Pr\!\left[\max_{a\in{\cal A}_N}
     |\sqrt{H_a}-\sqrt{D_a}|>C/\sqrt T+s\right]
    \le N e^{-c_1 N/T}+2|{\cal A}_N|e^{-c_2 T s^2}.                     \tag{1}
\]
The right side may of course be truncated at one. Thus \(\log|{\cal A}_N|=o(T)\)
suffices for the maximum absolute *square-root* error to vanish in
probability. Along exponentially growing dimension subsequences it does
so almost surely under any coupling across dimensions, by Borel–Cantelli.
Bounded \(D_a\) converts this to an absolute energy comparison; divergence
of central energy in general gives only relative comparison, not
vanishing absolute energy error. No value of the unweighted central
form factor, additional state, eigenphase count hypothesis, or uniform
all-starts claim is inserted in (1).

### One good event, no geodesic convexity assumption

Write \(P_j\) for the phase projections into the \(N\) equal angular bins.
The precedent gives \(\max_j{\rm tr}_N P_j\le C_0'/T\), an exact
four-phase expectation formula, and the deterministic Gram estimate
\(\|\operatorname{Gram}(U^m w)\|\le C N \max_j\|P_j w\|^2\) in any such
band, also on the reflected band. Each \(\|P_j w\|\) is \(N^{-1/2}\)-Lipschitz
as a function of the Euclidean vector of phase angles, and its mean is
\(\le({\rm tr}_N P_j)^{1/2}\). In particular the *single* event
\[
 G=\{\max_j\|P_jw\|^2\le C_3/T\},\qquad \Pr(G^c)\le p_N:=N e^{-c_1N/T}       \tag{2}
\]
is independent of the later choice of bands. Here and below dimension-free
concentration for angle-Lipschitz functions follows directly by taking
\(\alpha_i=2\pi\Phi(Z_i)\) for independent real standard Gaussians.
This map has Euclidean Lipschitz constant \(\sqrt{2\pi}\). A real
\(L\)-Lipschitz function of the Gaussian vector has two-sided mean-centered
tail \(\le2\exp[-s^2/(2L^2)]\), by the
[Gaussian logarithmic Sobolev inequality of Gross](https://doi.org/10.2307/2373688):
apply it to \(e^{\lambda F/2}\), integrate
\((\lambda^{-1}\log\mathbb E e^{\lambda F})'\le L^2/2\), and optimize the
exponential Markov bound. Bounded approximation covers Lipschitz functions.
Taking a one-sided bound and a union over the \(N\) bins proves (2).

For two *different good* phase inputs \(w,z\), write \(b_m(w)=\langle w,U^m w\rangle\).
Exactly
\[
 b_m(w)-b_m(z)=\langle w-z,U^m w\rangle+
                         \langle U^{-m}z,w-z\rangle .
\]
Taking the weighted vector \(\ell^2\) norm and using both Gram estimates gives
\[
 |\sqrt{H_a(w)}-\sqrt{H_a(z)}|
 \le C\sqrt{N/T}\,\|w-z\|
 \le C T^{-1/2}\|\alpha-\alpha'\|_2 .                                 \tag{3}
\]
The constants are uniform in the start, \(a\), and membership of the
other tested bands. This is a genuine pairwise good-set Lipschitz
estimate, not a local gradient bound integrated along a path that
might leave \(G\).

Extend (3) by the infimum Lipschitz extension from the good subset of
\([0,2\pi]^N\) to the cube and clip to \([0,M_N]\), \(M_N=\sqrt{AC_0N}\)
(up to rounding the bandwidth constant). For large \(N\) the set is
nonempty by (2). The resulting \(F_a\) agrees with \(Y_a=\sqrt{H_a}\)
on \(G\), and \(0\le F_a,Y_a\le M_N\) everywhere. Thus explicitly
\[
 |\mathbb E F_a-\mathbb E Y_a|\le M_Np_N,\qquad
 \mathbb E|F_a-Y_a|^2\le M_N^2p_N .
\]
Gaussian concentration gives \({\rm Var}(F_a)\le C/T\) by integrating
its tail. Consequently \({\rm Var}(Y_a)\le2{\rm Var}(F_a)+2M_N^2p_N
=O(1/T)\). Since \(Y_a\ge0\),
\(|\mathbb E Y_a-\sqrt{\mathbb E H_a}|\le\sqrt{{\rm Var}(Y_a)}\).
The proven all-start mean formula \(|\mathbb EH_a-D_a|\le C/T\)
gives \(|\sqrt{\mathbb E H_a}-\sqrt{D_a}|\le\sqrt{C/T}\).
In combination \(|\mathbb EF_a-\sqrt{D_a}|\le C'/\sqrt T\) uniformly.
Apply the Gaussian inequality to \(F_a\) and use (2) *only once*;
the union bound for the extensions gives (1).

### All translated smooth weights, actually the whole bounded-Lipschitz class

Fix a macroscopic compact interval \(J=[a,b]\), allowing any deterministic
clock translation \(M_N\) in the positions \(s_m=(m-M_N)/N\). Let
\[
 \Delta_N=\sum_{s_m\in J}
    \left(|b_m(w)|^2-|{\rm tr}_N U^m|^2-N^{-1}\right)\delta_{s_m},\qquad
 C_J=\sum_{s_m\in J}|{\rm tr}_N U^m|^2 .
\]
With probability at least \(1-p_N-e^{-u}\), \(u\ge1\),
\[
 \sup_{\|f\|_\infty\le1,\ {\rm Lip}(f)\le1}
       |\Delta_N(f)| \ \le\
 C_J'\left[\sqrt{(1+C_J)u/T}+u/T\right],                              \tag{4}
\]
where \(C_J'\) depends on the interval's length and the fixed input
constants but **not** on its central energy \(C_J\), its initial clock,
or \(N\). The supremum is over real tests on \(J\); complex tests follow
by their real and imaginary parts with an absolute constant. In
particular when \(C_J\) is uniformly bounded this is an \(O_{\Pr}(1/\sqrt T)\)
simultaneous comparison, without a logarithmic covering penalty.
It includes all shifts of a fixed compact Lipschitz weight over a
bounded scaled range, even a continuum of shifts or order-\(N\)
integer starts, provided their supports are in the single enlarged
compact \(J\). It does not extend to an arbitrary class of discontinuous
bands or arbitrary unrelated large starts.

Indeed put \(D_N(s)=\Delta_N([a,s])\). For any real Lipschitz test,
absolute continuity and Fubini, including point masses at the interval
endpoints, give
\[
 |\Delta_N(f)|\le |D_N(b)|+\int_a^b |D_N(s)|\,ds.
\]
For each deterministic \(s\), apply the single-band root inequality
to the subinterval \([a,s]\); its deterministic reference root is at
most \(\sqrt{C_J+|J|+O(1/N)}\). On the common good event (3) and its
Gaussian extension give, uniformly in \(p\ge1\),
\[
 \|{\bf1}_G(\sqrt{H}-\sqrt D)\|_{L^p}\le C\sqrt{p/T}.
\]
This follows either by Gaussian tail integration or the standard
\(\sqrt p\) bound for a sub-Gaussian variable plus the uniform centering
error. From \(H-D=2\sqrt D(\sqrt H-\sqrt D)+(\sqrt H-\sqrt D)^2\),
\[
 \|{\bf1}_G D_N(s)\|_{L^p}
       \le C\{\sqrt{(1+C_J)p/T}+p/T\}.
\]
Minkowski over \(s\) and the separate endpoint yield the same estimate
for the supremum in (4), with a factor \(1+|J|\). Markov at
\(p=\lceil u\rceil\), increasing the constant, proves (4). The
supremum is measurable, e.g. by a countable dense subfamily of the
compact Lipschitz class. This strengthens the finite-family statement
for this structured one-dimensional class, not for arbitrary
data-selected weights.
