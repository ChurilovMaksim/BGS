# Uniform anticommutator gap and exact two-hop Dirichlet comparison

**Claim:** `BGS-TRACE-1098`.

Use the literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\),
\(N=41^n\), and the actual centered real Hamiltonian symbol \(g\)
with its Anosov map \(F\). All traces and Hilbert--Schmidt norms are
normalized. Write \(A=A_N\), \(U=U_N\), and \(c_0=\operatorname{tr}_N A^2\).
Use the [finite observation theorem](actual_hamiltonian_delay_finite_exceptions.md)
and [polynomial stationary commutant gap](native_polynomial_commutant_gap.md);
in particular let \(\gamma_N\ge cN^{-2+2\alpha}\) be the latter gap.

## 1. Finitely many opposite-record pairs

Define
\[
  {\cal E}_{-}=\{(x,y):g(F^j x)=-g(F^j y)\quad(j\in\mathbb Z)\}.
\]
It is compact and invariant under \(F\times F\). The finite analytic
strata extraction in the finite observation theorem applies to these
analytic equations and yields a finite defining date list. Enlarge
that list to a common finite observation map \(H=(g\circ F^j)_j\)
which includes date zero and whose critical set \(C\) is finite.
Each fiber of \(H\) is finite, by analytic stratification and immersion
off \(C\). Hence \(B=C\cup H^{-1}(-H(C))\) is finite.

For \(x\notin B\) and \(H(y)=-H(x)\), both \(x\) and \(y\) are
regular. Fix two coordinates of \(H\) with nonsingular Jacobian at
\(y\); they furnish an analytic local graph \(y=h(x)\) containing all
opposite-record points in the product chart. A two-dimensional
opposite-record germ makes all the remaining equations vanish
identically on this graph. The set of \(x\) which admit such a germ
is open and closed in \(\mathbb T^2\setminus B\): for closedness,
select a limiting equality partner \(y\), still regular, and use
the same two-coordinate chart and analytic continuation from a
nearby open graph germ. The punctured torus is connected. The literal
symbol has minimum \(-1.1\) and maximum at most \(.94\), so there is
an open set of \(x\) for which even the date-zero opposite observation
has no partner. Consequently the set of regular two-dimensional
germs is empty.

Pairs whose first projections lie in \(B\) are finite. The whole
relation therefore has dimension at most one. A compact subanalytic
set of dimension at most one has finite length, by the same
uniformization input as in the finite observation theorem. If it
contained a regular arc, either its unstable tangent component on a
subarc would expand under forward iterates of the product Anosov
map or its stable component would expand under backward iterates.
The images remain in the invariant finite-length set, a
contradiction. Thus \({\cal E}_{-}\) is finite, with periodic
projection points (or empty).

## 2. Uniform anticommutator bound

We claim that there is \(\eta_->0\), independent of sufficiently
large \(N\), such that
\[
 \|AX+XA\|_{2,N}^2\ge\eta_-\|X\|_{2,N}^2
       \qquad ([X,U]=0).                                      \tag{1}
\]
Suppose otherwise along a sequence, normalized by
\(\|X\|_{2,N}=1\). Since \(X\) commutes with \(U\), the same small
anticommutator norm holds for each fixed conjugate \(A_j=U^{-j}AU^j\).
Use the positive doubled anti-Wick measure of \(X\) as in the
stationary joining proof. Its mass is one, its first marginal is
the state \(XX^*\), and fixed smooth product tests have the stated
normalized trace representation. Fixed-time Egorov and fixed-symbol
Weyl product calculus give, in every subsequential weak limit
\(\Gamma\),
\[
 \int |g(F^j x)+g(F^j y)|^2\,d\Gamma(x,y)
      =\lim\|A_j X+X A_j\|_{2,N}^2=0.
\]
Thus \(\Gamma\) is supported on \({\cal E}_{-}\).
If the set is empty this contradicts its mass. Otherwise take a
fixed nonnegative smooth symbol vanishing exactly on the finite
first projection of \({\cal E}_{-}\). Its positive anti-Wick
operator has expectation tending to zero in the state \(XX^*\).
This state commutes with \(U\) and is a positive mixture of exact
Floquet eigenstates, also in the presence of multiplicities.
Choose one eigenstate per dimension with expectation no larger
than the mixture average. A subsequential semiclassical measure
of those eigenstates is supported on a finite periodic set.

Nonnenmacher's entropy lower bound for the actual
Hamiltonian-kick--metaplectic quantization, Theorem 7(ii) and
Section 5.2(3) of the source specified in the polynomial commutant
gap, is strictly positive in the native near-cat metric. A measure
supported on finitely many periodic points has zero entropy. This
contradiction proves (1); no operator-norm bound on \(X\), entropy
continuity, or eigenvalue spacing is assumed.

## 3. Exact reversible eigenbasis comparison

Choose a Floquet eigenbasis, let
\[
 W_{ab}=|A_{ab}|^2,\quad r_a=\sum_b W_{ab}=(A^2)_{aa},\quad
 R=\sup_N\|A_N\|_{\rm op}^2.
\]
The three-date native Hamiltonian ellipticity bound
\(\sum_{j=0}^2 U^{-j}A^2U^j\succeq c_A I\)
gives \(r_a\ge r_0=c_A/3>0\) in each eigenstate, while \(r_a\le R\).
This holds for all large native dimensions. Put
\[
 {\cal P}_{ab}=W_{ab}/r_a,\qquad
 \pi_a=r_a/(Nc_0).
\]
This is a reversible stochastic matrix, self-adjoint in
\(L^2(\pi)\), with stationary vector \(\mathbf 1\). For any complex
vector \(x\) and \(X=\operatorname{diag}(x)\), exact multiplication
gives
\[
 \langle x,(I-{\cal P})x\rangle_\pi
     =\frac{\|[A,X]\|_{2,N}^2}{2c_0},\quad
 \langle x,(I+{\cal P})x\rangle_\pi
     =\frac{\|AX+XA\|_{2,N}^2}{2c_0}.
\]
Uniform mean-centered Euclidean variance dominates
\((c_0/R)\operatorname{Var}_\pi(x)\), by minimizing over a scalar
in the bound \(r_a\le R\). Hence the positive-side gap of
\({\cal P}\) on the weighted centered subspace is at least
\(\gamma_N/(2R)\), whereas (1) gives
\(I+{\cal P}\succeq\delta_- I\), \(\delta_-=\eta_-/(2R)>0\).
The former ensures uniqueness of the stationary vector.
These are an actual normalized transition-matrix polynomial
positive gap and a uniform negative gap, not a mixing
estimate for the original Floquet powers.

For \(D_r=\operatorname{diag}(r)\), set
\(H_1=D_r-W\) and \(H_2=\operatorname{diag}(Wr)-W^2\).
By Jensen and symmetry of \(W\),
\[
 \frac{x^*H_2x}{N}
  =\frac1N\sum_a r_a^2
       [({\cal P}|x|^2)_a-|({\cal P}x)_a|^2],
\]
whose summands are nonnegative. Substituting \(r_0\le r_a\le R\)
compares this with \(c_0\langle x,(I-{\cal P}^2)x\rangle_\pi\).
Since \(I-{\cal P}\succeq0\) commutes with
\(\delta_-I\preceq I+{\cal P}\preceq2I\), we have the exact
finite-matrix Loewner bounds
\[
       r_0\delta_- H_1\preceq H_2\preceq 2R H_1.              \tag{2}
\]
These compare arbitrary native diagonal marks, rather than only
a trace statistic.

## 4. Undressed two-hop deficit

Use the original signed echo \(C_h=\langle e_h,We_h\rangle_N\)
and undressed \(P_h=\langle e_h,W^2e_h\rangle_N\) for
\(e_{h,a}=e^{ih\theta_a}\). Here \(\langle\cdot,\cdot\rangle_N\)
is the normalized Euclidean inner product. Since \(|e_{h,a}|=1\),
the two quadratic forms in (2) are \(c_0-C_h\) and \(P_0-P_h\).
Hence at every signed clock,
\[
 r_0\delta_-(c_0-C_h)\le P_0-P_h\le2R(c_0-C_h),\qquad
 P_0-P_h\ge\frac{r_0\delta_-}{2}\gamma_N(1-|q_h|^2).            \tag{3}
\]
This is exact at finite sufficiently large \(N\), without an
additional \(o(1)\) error that would exceed the polynomial gap.
In particular an undressed revival within \(o(\gamma_N)\) of the
**actual** value \(P_0\) forces \(|q_h|\to1\).

Neither (1)--(3) asserts that \(P_h\) decays at a prescribed early
Pell clock nor compares \(P_h\) to \(c_0^2\) at the polynomial
precision. The original signed canonical energy and its
unmarked BGS limit remain open.
