# Joint quantum statistics of the two literal edge quadratures

**BGS-TRACE-394 (scoped).**

This extension concerns two Hermitian Birkhoff sums, not the eigenangles of
the original unitary and not the distribution of matrix diagonals in its
eigenbasis. Keep the actual coupling tau = 10^-80, the original odd-N
midpoint quantization, and the same reduced endpoint E_{N,+} used by the
physical noncentral trace. Write mu = area(cos Phi), nu = area(sin Phi).
Let
\[
 A_{1,N}=(\operatorname{Re}E_{N,+}-\mu I)/\tau^2,\qquad
 A_{2,N}=(\operatorname{Im}E_{N,+}-\nu I)/\tau,\qquad
 B_{i,N}=\sum_{j<T}U_N^{-j}A_{i,N}U_N^j,\quad T=\lfloor c\log N\rfloor.
\]
The normalization can be omitted at fixed tau, but is convenient for
strict quantitative nondegeneracy. Write h=(h_1,h_2) for the corresponding
normalized centered cosine and sine functions, B^{cl}_T(x)=sum_{j<T} h(F^j x).
Let phi be the physical unstable geometric Jacobian potential for area
with the selected forward direction F, so P_F(-phi)=0.

## Quantum construction and laws

For all sufficiently small fixed c>0 there exist commuting Hermitian
C_{1,N},C_{2,N} with
\[
  \max_i\|C_{i,N}-B_{i,N}\|=O_\tau(N^{-\eta})
\]
for some eta>0. Let their joint empirical spectral law put mass 1/N
on each common eigenpair, counting multiplicity. For ANY such
approximants at a power rate, the following limits are the same:
1. At scale 1/sqrt(T), the law converges to a positive definite centered
   bivariate Gaussian, with covariance the Hessian at zero of
   Lambda(z)=P_F(-phi+z dot h)-P_F(-phi).
2. At scale 1/T the joint law satisfies the full large deviation
   principle with speed T and good rate Lambda* on R^2.
3. At the unscaled level its 2-Wasserstein distance from the probability
   law of B_T^cl under area is O_tau(N^-eta), decreasing eta if necessary.

Proof of commutation: the quantitative smooth cutoff operator estimates
for each sign give B_{i,N}=Op_N(b_{i,R,T})+O(N^-eta), with real smooth
b approximate to B_T^cl uniformly and all fixed derivative seminorms
at most C exp(C(R+T)), R=floor(c log N). Norms of each true operator
are O_tau(T). The scalar symbols commute, and the Weyl product estimate
in both orders gives [B_1,B_2]=O(N^-eta), absorbing logarithms.
For Z=B_1+iB_2, [Z,Z*]=-2i[B_1,B_2]. Apply the matrix case of
[Kachkovskiy–Safarov, Theorem 1.1](https://arxiv.org/abs/1403.2021)
to approximate Z in operator norm by a normal matrix to order
O(||[Z,Z*]||^{1/2}). The invertible-distance term vanishes for complex
finite matrices (invertibles are dense). Take the real and imaginary
parts of that normal matrix. The same proof includes tiny dimensions
by enlarging constants, and does not change the unitary U_N.

The coherent-state coupling works jointly: choose any common eigenbasis
of C_1,C_2, and use probability |<psi_l,v_x>|^2/N^2 on pairs (l,x)
for a tight N^2-element torus frame. Both marginals are uniform. The
conditional mean squared Euclidean deviation from b_{R,T}(x) is the
sum of the two vector residual norm-squares
\(\|(C_i-b_{i,R,T}(x))v_x\|^2\), each O(N^-2eta).
Jitter x uniformly within its phase-space cell to get exact area and use
derivative bounds and the finite-edge tail. This proves W_2 and implies
the quantum Gaussian limit from the Gibbs one (apply each real
projection and Cramér–Wold). All estimates are in finite dimension and
uniform over the arbitrary choice of common eigenbasis.

For each fixed real z=(z_1,z_2), apply the scalar relative
Berezin–Lieb comparison to z_1 B_1+z_2 B_2. The norm error in using C
changes the log partition by at most O(|z|N^-eta) (ordered eigenvalues
are norm-Lipschitz). The classical real partition has limiting
per-T log equal to Lambda(z) by the mixing Anosov Gibbs pressure.
The logarithmic moment-generating function of the bivariate joint
empirical law at speed T therefore converges to Lambda on all R^2.
The pressure is analytic at every real z (Hölder potentials on a
primitive Markov code). The joint statistics have compact uniformly bounded support at this scale.
Here is the finite-dimensional large-deviation argument. For a law
with log moment generating function at speed T converging to Lambda,
Chernoff bounds and a finite covering give the upper bound. For an
interior x of K, the variational pressure estimate below shows
Lambda(z)-z dot x tends to infinity as |z| tends to infinity: the
support function of K differs from Lambda by a bounded amount, and an
interior ball around x gives a positive uniform linear margin. Choose
a minimizer z_*; differentiability gives grad Lambda(z_*)=x.
Tilt the finite law by exp(T z_* dot X)/Z_N(z_*). In each signed
coordinate direction, its limit log-Laplace transform near zero is
Lambda(z_*+u)-Lambda(z_*). The tangent is u dot x, so Chernoff
implies the tilted law of X concentrates exponentially in every
neighborhood of x. Undoing the tilt in a small ball gives the lower
bound at x with rate z_* dot x-Lambda(z_*). A boundary point of K
is reached from its interior on the segment from zero; convexity
gives limsup of the rate along that segment no larger than the rate
at the boundary. This gives the lower bound on every open set,
including those meeting K only near its boundary. The same tilt
proof with the positive definite quadratic variance, and exponential
tightness from the coordinate Chernoff bounds, also gives the joint
moderate-deviation law at any speed a_N^2 with 1 << a_N << sqrt(T);
use the locally uniform O(1) Gibbs log-partition remainder at
z=u a_N/sqrt(T) and Taylor expansion of Lambda.
Every eigenbasis of U instead gives a joint law of the two scaled
diagonal entries; for each real z, trace-exponential Jensen supplies
the corresponding LDP upper bound by a finite covering Chernoff
argument. There is NO matching eigenbasis lower bound, and the two
physical Birkhoff sums themselves need not commute exactly.

## Strict positive physical covariance

At the original protected fixed point p=(0,0), Phi(p)=0 exactly, hence
the centered normalized pair of periodic means is
((1-mu)/tau^2,-nu/tau).
At the bare period-two orbit (q,p)=(1/4,1/8),(1/4,7/8), average each
summand of the discounted edge formula around the orbit. At critical
zero coupling it equals the average of (g_q-g_p)/2, because
(u+s)/(1-lambda^-1)=(1/2,-1/2).
In original g the ordinary-midpoint shift is mandatory. Put x=2pi q,
y=2pi p and r(x)=(1-cos(7x))(1+cos x). At q=1/4,
r(x)=r(x+pi)=1, r'(x)=-8, r'(x+pi)=8. The average of
cos(y-alpha) is -3sqrt(2)/10 and the average of its y derivative
is 2sqrt(2)/5. Thus the average of (g_q-g_p)/2 is exactly
\[
 \pi\left(\frac{153}{25}-\frac{7\sqrt2}{250}\right)>19.
\]
At the true period-two orbit given by the conjugacy in the
primitive-diagonal phase proof, the same periodic averaging reduces
the infinite geometric transport to the bounded-time kick-flow
average of (g_q-g_p)/2. The conjugacy displacement is at most
10^14 |tau|, the flow displacement at most 400 |tau/(2pi)|, and the
gradient Lipschitz bound is 3000. Thus the average of Phi/tau
on the true orbit differs from this exact number by less than
10^18 |tau|. The source normalization gives ||Phi||_infty < 41 tau,
area(Phi)=0 and 100 < (1-mu)/tau^2 < 106 at the literal positive tau.
It follows that |nu| <= 41^3 tau^3/6 and that the true two-cycle
average of sin(Phi)/tau exceeds 18 (sine Taylor remainder).
Also |average cos(Phi)-1|/tau^2 <= 41^2/2. Subtract the fixed-point
row from the two-cycle row; the determinant of their normalized
two-vector periodic means is
\[
 \frac{1-\mu}{\tau^2}\frac{\langle\sin\Phi\rangle_{O_2}}{\tau}
  +\frac{\nu}{\tau}\frac{\langle\cos\Phi\rangle_{O_2}-1}{\tau^2}
 >1799 .
\]
For any nonzero real projection onto these quadratures, at least
one of its centered periodic means is nonzero. A Hölder observable
has zero asymptotic variance for the mixing Gibbs area if and only
if it is cohomologous to its mean; such a centered coboundary has
zero periodic sums. This proves positive definiteness without
numerically subtracting 1 at machine precision. In fact the area invariant vector is exactly zero; together with the
two periodic vectors these three invariant vectors are affinely
independent. If a nonzero projection had zero variance under ANY real
tilted equilibrium, the pressure variance criterion would make it
cohomologous to a constant, so all three invariant integrals would
coincide. Thus the real pressure Hessian is positive definite at every
tilt, though differentiability alone suffices for the LDP.

## Full limiting support of the joint law

Let K = { integral h d rho : rho an invariant Borel probability } be the
compact convex classical rotation set. The zero and the two exact
periodic vectors above show directly that K has nonempty interior.
The pressure variational formula identifies the effective domain of
Lambda* with K. Indeed, if x comes from rho, pressure is at least
z dot x + h_rho(F) - integral phi d rho for every z, giving
Lambda*(x) <= integral phi d rho - h_rho(F) < infinity. Outside K, a
separating direction and the uniform boundedness of the entropy plus
potential terms force Lambda* to be infinite.

Every neighborhood of every point of K therefore has eventually
positive joint spectral mass by the full LDP lower bound. Conversely
let w=(w_1,w_2) be any common eigenpair of C_1/T,C_2/T. With b_i the
smooth truncated unscaled classical orbit sum and ||w||=O(1), the
self-adjoint polynomial Weyl product estimate, the commuting
approximation, and the anti-Wick norm comparison give
\[
  \sum_i(C_i/T-w_i I)^2
    =\operatorname{AW}_N\left[\sum_i(b_i/T-w_i)^2\right]
      +O(N^{-\eta})
\]
in operator norm, uniformly in w. Take the common eigenstate
expectation. Positive anti-Wick quantization and resolution of
identity bound it below by the minimum of the classical nonnegative
symbol, hence w is within O(N^{-eta/2}) of the image of b/T.
Classical Birkhoff averages have distance to K tending uniformly to
zero: otherwise a weak accumulation of their empirical orbit
probabilities would be invariant and still give a vector outside K.
Together with the finite-cover consequence of the LDP lower bound,
this proves Hausdorff convergence of joint spectral supports to K.
For single Hermitian projections the exact same proof plus coherent
quasimodes gives the finite extrema close to the classical extrema
with negative-power error.
