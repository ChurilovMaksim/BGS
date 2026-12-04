# The fixed kick suppresses the bare arithmetic radical

Analytic fixed-map result, 4 December 2026. Throughout,
\(L=S^{-1}=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\),
\(\lambda=3+2\sqrt2\), \(N\) is odd, and \(\tau=10^{-80}\) is fixed.
Let \(F_m=\operatorname{Fix}_{\mathbb T^2}(L^m)\). Use the exact
Gaussian-sector amplitudes \(\beta_{N,m}(x)\) in the forward conjugacy
labeling, including repetitions, with the common scalar phase removed.
For \(v\in F_m\) set
\[
 W(v)=\sum_{x\in F_m}|\beta_{N,m}(x+v)\beta_{N,m}(x)|,\qquad
 K_N=F_m[N]=\{v\in F_m:Nv=0\}.
\]
Uniformly on every fixed band \(aN\le m\le bN\), \(0<a<b<\infty\),
\[
 \sum_{v\in K_N\setminus\{0\}}W(v)
 \le C_{a,b,\tau}N^2\exp[-c_\tau m/\log(2N)].                         \tag{1}
\]
For the linear map these same displacements each contribute exactly
\(+1\) to the squared trace. The fixed nonlinear kick thus suppresses the
entire nonidentity coherent sector of the linear trace identity, in
every odd dimension. This is not a bound for the full physical trace
or its signed complement, nor for the individual short Pell return.

## 1. Support-sensitive physical affinity

Choose centered lifts \(u_j\in[-1/2,1/2)^2\) of \(L^jv\), and define
the cyclic integer digits \(d_j=u_{j+1}-Lu_j\). Write \(\sigma(v)\)
for the number of nonzero digits. The alphabet is bounded:
\(\|d_j\|_\infty\le4\), so 80 bounds the number of nonzero choices.
The full cyclic word determines \(v\), since a difference of two
lifts with equal words obeys the homogeneous recursion and
\(L^m-I\) is invertible over \(\mathbb R\).

The physical inputs are the nonzero basis Fourier coefficients of the
conjugate equilibrium measure and the uniform separated-time Gibbs
bound in [the affine-normalizer proof, §§1 and 3](physical_affine_normalizer_partner_suppression_20261202.md).
That bound permits an arbitrary deterministic list of spaced times and
a uniformly bounded Lipschitz family, not only empirical sums over all
times. Also use the same source's comparison of the periodic law
\(\pi_m(x)=\Lambda_m(Hx)^{-1}/Z_m\), \(Z_m\asymp1\), with the exact
physical modulus, \(|\beta_{N,m}(x)|\le C e^{Cm/N^2}\Lambda_m(Hx)^{-1/2}\).

If \(d_j\ne0\), then at least one of \(\|u_j\|_\infty,\|u_{j+1}\|_\infty\)
is at least \(1/8\), because \(1+\|L\|_\infty=8\). Thus at least
\(\sigma(v)/2\) distinct times see a coordinate of absolute value at
least \(1/8\). Retain one basis mode \(k=e_1\) or \(e_2\) on at least
half these times, then greedily thin the times by the fixed Gibbs
spacing, also on the cyclic seam. The retained count is
\(\gg_\tau\sigma(v)\). With \(e(z)=e^{2\pi iz}\) and \(z_k\) the
equilibrium coefficient, put \(D_j=z_k(1-e(-k\cdot L^jv))\).
The deterministic statistic \(\operatorname{Re}\sum_j\overline{D_j}
e(-k\cdot L^j y)\) has equilibrium centers differing by
\(\sum_j|D_j|^2\) between \(y=x\) and \(y=x+v\), since translation
multiplies each Fourier term by \(e(-k\cdot L^jv)\). This difference
is bounded below by a positive constant times the retained count.
The observables on both sides have uniformly bounded Lipschitz
norm and fixed deterministic coefficients for the given \(v\).
Apply the separated-time estimate to the two wrong tails cut at
the midpoint. Cauchy--Schwarz on the cut and its complement bounds
the Hellinger affinity by \(C e^{-c_\tau\sigma(v)}\); the affinity here
is exactly \(\sum_x\sqrt{\pi_m(x+v)\pi_m(x)}\). Hence
\[
 W(v)\le C\exp[Cm/N^2-c_\tau\sigma(v)].                              \tag{2}
\]
For short lists a larger prefactor covers the trivial affinity bound.
No new hypothesis about oscillatory endpoints or random phases is used.

## 2. Denominator and winding entropy

For \(v\ne0\) of order dividing \(H_0\ge2\), take the least integer
\(J\) with \(5^J>2H_0\). No block of \(2J\) consecutive digits can
vanish. Otherwise the centered lifts evolve linearly on that block.
At the middle lift, the stable and unstable coordinates
\(u_1\pm\sqrt2u_2\) are bounded by \((1+\sqrt2)\lambda^{-J}/2\)
using the opposite endpoints. Its supremum norm is less than
\(1/H_0\), impossible for a nonzero \(H_0\)-grid point.
Use the periodic extension if the block is longer than the period.
Counting cyclic gaps gives \(2J\sigma(v)\ge m\).
Set \(H_0=N\) in (2) and sum at most \(N^2\) terms to obtain (1).

A stronger union bound applies to mixed rational orders. Let
\(\mathcal D_R=\{v\in F_m:2\le\operatorname{ord}(v)\le R\}\),
choose \(J\) least with \(5^J>3R^2\), and put \(t=2J\).
Every specified \(t\)-digit block determines its point uniquely
in \(\mathcal D_R\cup\{0\}\). Equal words force homogeneous
evolution of the difference of centered lifts, whose endpoint
norms are at most 1; the middle sup norm is at most
\((1+\sqrt2)\lambda^{-J}<1/R^2\). But that difference belongs to a
grid with denominator at most \(R^2\), so it must be zero.
In particular no nonzero point in this set has a zero block.

Choose \(q=\lfloor m/t\rfloor\ge1\) disjoint \(t\)-blocks, and let
\(\sigma_i(v)\) be the support within block \(i\). By generalized
Hölder and block injectivity, with \(K=80\),
\[
 \begin{split}
 \sum_{v\in\mathcal D_R} W(v)
 &\le C e^{Cm/N^2}\prod_{i=1}^{q}
       \left(\sum_{v\in\mathcal D_R}e^{-c_\tau q\sigma_i(v)}\right)^{1/q}\\
 &\le C e^{Cm/N^2}\left[(1+K e^{-c_\tau q})^t-1\right].
 \end{split}
\]
The term \(-1\) reflects exclusion of the zero block. For every
fixed \(A>0\), choosing \(R\le\exp(c_{A,\tau}m/\log m)\) with a
sufficiently small \(c_{A,\tau}>0\) gives \(O(m^{-A})\) even after
the \(m^2\) cost of full root saturation. Indeed \(q\) can be
made at least \((A+5)\log m/c_\tau\) and \(t\le m\). Root saturation
is valid because each selected geometric primitive pair has a
witnessing rooted pair, all its rooted products have equal
modulus by cyclic invariance, and there are at most \(m^2\) of them.
This upper bound is unchanged by restricting to distinct primitive
orbits or to any subset of the selected directions.

## 3. Exact bare comparison and quantum Fourier consequence

Let \(D=L^m-I\) and \(n=Dx\) for a lift of \(x\). The bare
rooted amplitude equals \(|F_m|^{-1/2}\chi(x)\) up to the common
phase, where
\[
 \chi(x)=(-1)^{N n_1n_2}e(N\det(n,x)/2).
\]
Use the [bare phase computation](physical_bloch_cross_interference_20261203.md),
section on zero coupling. Its polarization is
\(\chi(x+v)/(\chi(x)\chi(v))=e(N\det(Dx,v))\). In fact
symplecticity gives the cross term
\(\det(Dx,v)+\det(Dx,Dv)/2\) in the bare quadratic action; the
cross term of the winding correction makes the extra half-integer
term integral. The pairing \(\det(Dx,v)\bmod1\) on \(F_m\) is
perfect: it is independent of the lift by symplecticity and \(Dx\)
ranges over all integer vectors as lifts of \(F_m\) vary. Averaging
over \(x\) therefore gives zero for \(v\notin K_N\). On \(K_N\),
\(\chi\) is an even character of a group of odd exponent, hence
is 1. This proves the \(+1\) claim. In particular at odd Pell
dimensions \(N=u_s\), every multiple of \(s\) has \(|K_N|=N^2\);
the bare nonzero sector gives order \(N/\log N\) to the original
normalized band test, since its weight is positive on an interior
interval. The corresponding physical sector contributes \(o(1)\).

Write \(T_\xi=\sum_{x\in F_m}\beta_{N,m}(x)\overline{\xi(x)}\),
with \(\xi\) in the dual of \(F_m\), and let
\(H_2=\sum_x|\beta_{N,m}(x)|^2\). For any character \(\rho\) of
\(K_N\), average \(|T_\xi|^2\) over all extensions of \(\rho\).
Finite character orthogonality leaves the sum of the signed
autocorrelations over \(v\in K_N\) multiplied by
\(\overline{\rho(v)}\), with the autocorrelation at \(v=0\) equal
to \(H_2\). By (1) the mean is
\(H_2+O(N^2e^{-c_\tau m/\log(2N)})\), uniformly in \(\rho\).
For the linear map the corresponding mean is \(|K_N|\) on the
trivial restriction class and zero on all others. Thus a normalized
Fourier-energy marginal across restriction classes becomes
uniform in the physical model (the [physical diagonal estimate](physical_dense_winding_mass_and_sign_20261202.md)
gives \(H_2\asymp1\) on the bands above).
A fibre mean does not fix any particular coefficient, including
the scalar physical trace. Also, the rooted diagonal is not
the entire same-orbit ramp.

## Finite replay and scope

Run the [integer replay](../../computations/verification/replay_physical_arithmetic_radical_20261204.js)
with Node.js. It verifies winding occupancy on 208,250 grid
points of denominator at most 85 and injectivity on 35,616
reduced grid points of order at most 50, as well as finite bare
phase identities. Arithmetic is exact on the stated ranges; the
replay checks neither the Gibbs estimates nor a limiting law.
This proof is not a Lean certificate and does not resolve
TRACE-005 or BGS-BGS-001.
