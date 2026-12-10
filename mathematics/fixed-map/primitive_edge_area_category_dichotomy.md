# The primitive edge is differentiable almost everywhere and rough on a residual set

**Claim ID:** `BGS-TRACE-371`

**10 December 2026. Classical, fixed nonzero coupling.** Fix
\(0<|\kappa|\le 10^{-12}\), \(\tau=2\pi\kappa\), and the actual
area-preserving torus map \(G=S\circ\Phi_g^\kappa\) of
[FM-001, §§1–3](fixed_model_symmetry_theorem.md).
Write \(m\) for normalized Haar area, \(\lambda=3+2\sqrt2\), and
\(h=\log\lambda\). Use the continuous real phase \(\Phi_\tau\) of the
[opposite primitive insertions](physical_full_pair_equivalence_two_primitive_marks_20261209.md),
with the [canonical endpoint formula](primitive_edge_normalization.md).
In particular, the averaged symbol is \(\cos\Phi_\tau\), not a single
complex exponential.

**Theorem.** Each of \(\Phi_\tau\), \(e^{i\Phi_\tau}\) and
\(\cos\Phi_\tau\) is Fréchet differentiable at \(m\)-almost every point.
Its classical derivative belongs to \(L^p(m)\) for every \(0<p<1\).
For the phase the termwise differentiated, two-ended series below
converges absolutely almost everywhere and converges in \(L^p(m)\).
On a common dense \(G_\delta\) set all three functions have
point-difference Hölder exponent at most
\[
  \alpha_\kappa=\frac{h}{\operatorname{arcosh}(3-2\kappa b)}<1,
  \qquad b=\begin{cases}
  -19606\pi^2/125,&\kappa>0,\\
   24306\pi^2/125,&\kappa<0 .
  \end{cases}
\]
Here an exponent is the supremum of \(\beta\) such that
\( |f(y)-f(x)|=O_x(d(x,y)^\beta)\), with no polynomial subtraction.
In particular the set where a given one of these functions fails to be
differentiable is residual and has zero area. One does **not** obtain
failure of differentiability at every point: at the selected fixed
point the cosine even has derivative zero. The statement includes the
literal value \(\tau=10^{-80}\); all asymptotic estimates in this note
are for each fixed nonzero coupling, not uniformly as \(\tau\to0\).

## 1. Why the area exponent is strictly below the discount

Let \(\varphi(x)=\log\|DG(x)|_{E^u(x)}\|\), using the Euclidean metric,
and let \(P(t)=P_G(t\varphi)\) be pressure. The hypotheses here are
specific: \(G\) is a smooth area-preserving, topologically mixing Anosov
surface diffeomorphism conjugate to the linear cat, by
[FM-001, §3.1](fixed_model_symmetry_theorem.md#31-hyperbolicity-and-a-quantitative-conjugacy).
[FM-006, §2](nonlinear_bracket_pressure.md#2-weighted-endpoint-lemma-and-bracket-norm)
identifies area as the equilibrium measure for \(-\varphi\), with
\(P(-1)=0\) and \(h_m(G)=\int\varphi\,dm\). This Hölder equilibrium
for a topologically mixing Anosov map is mixing, so every positive
power of \(G\) and \(G^{-1}\) is ergodic for \(m\). The Gibbs and
mixing inputs are those of FM-006; see also its
[registered primary sources](../../literature/external_dependencies.json).
[FM-006, §3](nonlinear_bracket_pressure.md#3-strict-pressure-gap-for-every-allowed-nonzero-kick)
gives \(P(0)=h\) and strict convexity of \(P(t)\) because the unstable
multipliers at the four fixed points are not all equal for any of the
nonzero couplings under consideration. Consequently
\[
      \chi_m:=\int\varphi\,dm=h_m(G)<h .                             \tag{1}
\]
Indeed if equality held, the area term in the variational principle
would give the chord \(P(t)\ge (1+t)h\) on \([-1,0]\), whereas strict
convexity puts the graph strictly below this chord in its interior.

For \(n\ge1\), put \(S_n\varphi=\sum_{j=0}^{n-1}\varphi\circ G^j\).
The angle between the invariant lines is uniformly bounded away from
zero. Stable lengths contract uniformly and unstable lengths expand
uniformly up to fixed multiplicative constants. Thus
\[
 e^{S_n\varphi(x)}\le\|DG^n(x)\|\le C_0 e^{S_n\varphi(x)}.           \tag{2}
\]
In particular \(n^{-1}\int\log\|DG^n\|\,dm\to\chi_m\). The same
integrals hold for \(G^{-n}\): for a real two-by-two matrix with
determinant one its Euclidean operator norm equals the norm of its
inverse, and \(m\) is invariant.

### Explicit entropy gap at the literal coupling

The parameter here is the **quantum exponent coefficient**
\(\tau=2\pi\kappa\), not the classical kick time \(\kappa\).
Use \(p_\tau(t)=P_L(-t\phi_\tau)\) of the
[primitive diagonal pressure calculation, introductory definition and §5](physical_primitive_diagonal_phase_modulus_joint_20261208.md#5-numerical-variance-and-nondegeneracy).
The pulled-back potential there is the unstable log-multiplier for
\(G^{-1}\). At real coupling its negative-potential equilibrium is
the pullback of physical area; pressure differentiation gives
\(-p_\tau'(1)\) equal to the inverse map's mean unstable exponent.
This equals \(\chi_m\) for \(G\) by (2), area invariance and the inverse
norm identity. Equivalently the two maps have equal unstable products
on closed orbits. This is not a derivative of the angular eigenphase law.

That calculation supplies the complex parameter disk
\(|\tau|\le R=10^{-19}\), \(|t-1|\le1/4\), the bound
\(|p_\tau(t)-(1-t)h|<0.06\) there, and the jet
\[
  p_\tau(t)=(1-t)h+(t^2-t)\Sigma_B^2\,\tau^2/2+O(\tau^3),
  \qquad
  \Sigma_B^2=\frac{7834656061}{4000000}\pi^2.
\]
Write \(H(\tau)=\partial_t[p_\tau(t)-(1-t)h]_{t=1}\). On the
real interval \(H(\tau)=h-\chi_m\), while on the complex disk it
denotes the analytic continuation, **not** entropy of a complex map.
Cauchy's estimate in \(t\) bounds \(|H|\le0.24\) on the \(\tau\)-disk.
The jet gives \(H(0)=H'(0)=0\) and its quadratic coefficient is
\(\Sigma_B^2/2\). Cauchy coefficient bounds in \(\tau\), followed by
a geometric tail, imply
\[
 \left|H(\tau)-\tfrac12\Sigma_B^2\tau^2\right|
 \le 0.24\,\frac{(|\tau|/R)^3}{1-|\tau|/R}\qquad (|\tau|<R).
\]
Thus at \(\tau=10^{-80}\),
\[
 \boxed{\quad\left|\frac{h-\chi_m}{10^{-160}}
       -\frac{7834656061}{8000000}\pi^2\right|<3\cdot10^{-24}.\quad}  \tag{1a}
\]
This is an **absolute** error for the normalized gap. Its exact main
coefficient is approximately \(9665.6194925833773132\); the gap itself
is about \(9.66561949258\cdot10^{-157}\). Indeed
\(|\tau|/R=10^{-61}\), giving the rigorous normalized tail
\(2.4\cdot10^{-24}/(1-10^{-61})\). The source's
[finite replay](../../computations/verification/physical_primitive_diagonal_phase_modulus_replay.py)
checks the Fourier coefficient with rational arithmetic; the remainder
here comes from the stated analytic disk and Cauchy's inequalities.
Neither the entropy derivative nor this tiny difference was obtained
by subtracting or finite-differencing floating-point pressure values.
The explicit disk is not needed for (1) at larger nonzero couplings.

## 2. A local block argument gives an ambient derivative

Here is the point at which the global Lipschitz norm of \(G\) must
**not** be substituted for an area-typical growth rate. Let
\(T\in\{G,G^{-1}\}\), take \(Q\) smooth, and set
\[
 H_T(x)=\sum_{j\ge0}e^{-hj}Q(T^j x).
\]
Choose \(\chi_m<\gamma<h\). By (1)–(2) some fixed block length \(b_0\)
and then some fixed \(r>0\), below the flat torus injectivity radius,
satisfy
\[
 A(z)=\max_{d(w,z)\le r}\|DT^{b_0}(w)\|,\qquad
 b_0^{-1}\int\log A\,dm<\gamma .
\]
Indeed the derivatives of a fixed iterate are continuous and the
shrinking-ball suprema tend uniformly to their point values. For
almost every \(x\), Birkhoff for \(T^{b_0}\) gives a finite \(C_x\ge1\)
such that, simultaneously for every \(n\ge0\),
\[
       \prod_{i=0}^{n-1} A(T^{i b_0}x) \le C_x e^{\gamma b_0 n}.       \tag{3}
\]
Let \(C'_x=C_x\max_{0\le l<b_0}\max(1,\operatorname{Lip}(T^l))\).
For \(d=d(x,y)\) sufficiently small set
\(J=\lfloor\log(r/(2C'_x d))/\gamma\rfloor\). At block endpoints
through \(J\), the induction hypothesis keeps \(T^{i b_0}y\) within
\(r\) of \(T^{i b_0}x\); apply the mean-value bound \(A(T^{i b_0}x)\)
on the short lifted segment, then (3). The bounded remaining
\(l<b_0\) iterates prove
\[
 d(T^j y,T^j x)\le C'_x d\,e^{\gamma j},\qquad 0\le j\le J.          \tag{4}
\]
For each fixed \(j\), letting \(y\to x\) in (4) also bounds
\(\|DT^j(x)\|\le C'_x e^{\gamma j}\).

Hence \(\sum_j e^{-hj} D(Q\circ T^j)(x)\) converges absolutely. It
really is the ambient Fréchet derivative, not only a formal series
or a derivative restricted to a set of typical points. For \(j\le J\)
the value increment and its linear part, divided by \(d\) and
multiplied by \(e^{-hj}\), are each bounded by
\(C'_x\operatorname{Lip}(Q)e^{-(h-\gamma)j}\). Each individual
normalized Taylor remainder tends to zero as \(y\to x\) through
arbitrary directions. Dominated convergence deals with \(j\le J\).
The omitted **value** increments divided by \(d\) are
\(O_x(e^{-hJ}/d)=O_x(d^{h/\gamma-1})=o(1)\), and the omitted
**linear** tail tends to zero by absolute convergence. This proves
the asserted differentiability of \(H_T\).

For the physical phase use the two smooth forcings from the
[edge normalization](primitive_edge_normalization.md):
\(Q_w(x)=\int_0^1 w\cdot\nabla g(\Phi_g^{s\kappa}x)\,ds\),
\(u=(1/2,-1/(2\sqrt2))\) and
\(v=-\lambda^{-1}(1/2,1/(2\sqrt2))\). The two series for
\(\Phi_\tau/\tau\) have \((T,Q)=(G,Q_u)\) and
\((T,Q)=(G^{-1},Q_v\circ G^{-1})\), respectively. The second
forcing includes the necessary one-step late shift. Intersect the two
full-area sets; the ordinary chain rule now applies to both functions
of the phase.

## 3. The derivative's subunit moments

For \(0<p<1\) the same bounded-distortion Gibbs-cylinder comparison
as [FM-006, §2, equation (6)](nonlinear_bracket_pressure.md#2-weighted-endpoint-lemma-and-bracket-norm),
now with potential \((p-1)\varphi\) in place of \(\varphi\), gives
\[
         \int e^{pS_n\varphi}\,dm\asymp_p e^{nP(p-1)} .
\]
On a cylinder with word length \(n\), its area is comparable to
\(e^{-S_n\varphi}\); the equilibrium mass for \((p-1)\varphi\) is
comparable to \(e^{(p-1)S_n\varphi-nP(p-1)}\). Multiply the first
mass by \(e^{pS_n\varphi}\) and sum over words. Strict convexity on
\([-1,0]\) gives \(P(p-1)<ph\). Formula (2), and the same inverse
norm identity used above, now give for either endpoint
\[
 \sum_{j\ge0} e^{-phj}\int \|D(Q\circ T^j)(x)\|^p\,dm(x)
     \le C_{Q,p}\sum_{j\ge0}e^{-j(ph-P(p-1))}<\infty .             \tag{5}
\]
Subadditivity \((u+v)^p\le u^p+v^p\) for \(u,v\ge0\) bounds the
\(p\)-th moments of the derivative tails. Dominated convergence,
or the same inequality for the infinite tail and Tonelli, gives
\(L^p\)-convergence to the a.e. derivative. The chain rule and the
bounded derivative of sine, cosine and the unit exponential on the
real line preserve these moment bounds. A single common full-measure
set for all such conclusions is available by taking countably many
\(p\uparrow1\); the space has measure one.

## 4. Topological genericity, not an area estimate

The [fixed-point and dense-stable-leaf proof](literal_primitive_edge_holder_exponent.md)
shows explicitly that for each \(\beta>\alpha_\kappa\) none of these
three continuous functions obeys a uniform \(\beta\)-Hölder bound on
any nonempty open set. For the cosine this uses points where
\(\sin\Phi_\tau\ne0\); the cosine is not locally invertible at the
chosen fixed point. To pass to pointwise estimates, for integers
\(a,k\ge1\) let
\[
 C_{a,k}=\{x: |f(y)-f(x)|\le a d(x,y)^\beta
                   \text{ whenever }d(x,y)<1/k\}.
\]
This is closed by continuity (use the strict inequality in the radius).
If it had interior, a ball of diameter less than \(1/k\) in its interior
would have a uniform \(\beta\)-Hölder restriction, a contradiction.
The pointwise \(\beta\)-Hölder points are exactly
\(\bigcup_{a,k} C_{a,k}\), a meagre set. Intersecting the complementary
dense \(G_\delta\) sets for a countable sequence
\(\beta\downarrow\alpha_\kappa\) and the three functions proves
the common topological conclusion. A differentiable function is
pointwise Lipschitz at that point, so these common exceptional points
are actual nondifferentiability points, not just failures of a
neighbourhood estimate.

**Boundary and precedent.** The paper of [Stark on regularity of forced invariant
graphs](https://doi.org/10.1017/S0143385799126555) studies nonuniform regularity,
including Whitney notions; [Hadjiloucas, Nicol and Walkden](https://doi.org/10.1017/S0143385702000226)
study rigidity and Hölder alternatives over hyperbolic bases. No priority
claim is made for general invariant-graph regularity. The assertions here
concern the specified two-ended observable, its ambient derivative for
Haar-typical base points, and the contrast with its explicit fixed-model
roughness. Equations (1)–(5) are analytic deductions using FM-001/006;
the fixed-point replay checks only finite inputs, not null sets or pressure
limits. We do not obtain an effective rate uniform as \(\kappa\to0\), an
\(L^1\) estimate, a weak derivative or a Sobolev endpoint, an area-generic
*value* of the exponent, any eigenstate measure or any quantum trace or
pair limit.

For quantitative area-mean translation and Fourier-tail estimates, see the [companion pressure modulus](primitive_edge_pressure_modulus.md). These do not assert distributional endpoint regularity.
