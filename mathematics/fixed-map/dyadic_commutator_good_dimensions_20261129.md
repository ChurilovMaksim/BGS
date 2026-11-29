# Dyadic return stability for a general exact-Weyl hyperbolic toral map

Let \(S\in\operatorname{SL}_2(\mathbb Z)\) be hyperbolic, \(T=\operatorname{Tr}S\), and \(\Delta=T^2-4\). Use odd dimensions \(N\) coprime to \(\Delta\), their irreducible periodic Weyl representation with exact \(S\)-covariant lift \(M_N\), and a fixed Hermitian Weyl symbol with coefficients \(a_v\) satisfying
\[
 W=\sum_{v\in\mathbb Z^2\setminus\{0\}} |a_v|\,g_v \sqrt{|v|}<\infty,
 \qquad g_v=\gcd(|v_1|,|v_2|),\quad |v|=\sqrt{v_1^2+v_2^2}.
\]
In particular, every fixed smooth symbol qualifies. Let \(U_N=\exp(iN\tau_N A_N)M_N\). Then **no sequence of these dimensions tending to infinity has weak Sine₂ at \(\tau_N=O(N^{-3/2-\varepsilon})\)** for any fixed \(\varepsilon>0\). No symmetry class is assigned to the general map, and no result is claimed for bad primes, even dimensions or fixed nonzero coupling. This extends the exponent in the [maintained-map dyadic estimate](dyadic_commutator_named_return_20261129.md) to a class of kicked maps.

## Use a coordinate-free norm form

Write \(J=2S-TI\), so \(J^2=\Delta I\) and \(\operatorname{Tr}J=0\). At good odd prime powers, the algebra \(A+B J\) of matrices is the local split or unramified quadratic algebra, with determinant \(A^2-\Delta B^2\). The parametrization is faithful modulo each factor: \(J\) cannot be a scalar mod \(p\) since then trace zero and odd parity would force \(\Delta=0\bmod p\). Over the field a nonscalar two-dimensional matrix has a cyclic vector, so the basis \(1,J\) remains faithful modulo higher powers. The element corresponding to \(S\) is \(\lambda=(T+J)/2\). Its local order divides the even norm-one group size \((p\pm1)p^{a-1}\), just as in the Pell algebra.

Let \(Q(x)=\det(x,Jx)\) and \(\mathcal B(w,x)=\det(w,Jx)\). The form \(\mathcal B\) is symmetric because \(J\) is traceless, and \(Q(x)=\mathcal B(x,x)\). A norm-one matrix in this algebra preserves \(Q\), as it commutes with \(J\) and has determinant one. Also \(\mathcal B(w,Jx)=\Delta\det(w,x)\). For an output \(w=x+y\) with \(x=S^i u\), \(y=S^j v\), every alternative pair \(x'=(A+BJ)x,\ y'=w-x'\) must satisfy \(Q(y')=Q(y)\), hence
\[
 c(A-1)+bB=0,\qquad c=\mathcal B(w,x),\quad b=-\Delta\det(x,y).
\]
Since \(\Delta\) is a unit, \(v_p(b)=v_p(\det(x,y))\) up to the local cap. The [same affine parametrization](dyadic_commutator_named_return_20261129.md#affine-intersections-and-output-multiplicity) gives \(z(2b_0+(b_0^2-\Delta c_0^2)z)=0\). The argument for \(2p^{\min(a,v_p(b))}\) solutions uses only that \(p\) is odd and \(\Delta\) is a unit, so split zero divisors and any nonprimitive labels remain covered.

The lag equation now has coefficients \(d_0=\det(u,v)\), \(e_0=\det(u,Jv)\). They are not both zero for nonzero \(u,v\), since \(\Delta=T^2-4\) is not a rational square for integer \(|T|\ge3\); \(v,Jv\) are rationally independent. Define \(D_{uv}=\gcd(d_0,e_0)>0\) (take the absolute gcd). With \(J_0=\max(1,\|J\|_{\mathrm{op}})\), it is at most \(J_0|u||v|\). After removing the integer gcd, the local and composite primitive homogeneous lines are free of rank one; each norm-one point generates its line. The ratio of any two such points in the cyclic \(S\)-group is a scalar squaring to one, so there are at most two cyclic lag classes. Thus the [same reduction-kernel and divisor estimate](dyadic_commutator_named_return_20261129.md#two-cyclic-lag-classes-bound-the-divisor-average) applies with \(D_{uv}\).

## Keep the dependence on label content before summing

For a label \(v\not\equiv0\bmod N\), let \(\ell_v\) be its period and \(L_v=r/\ell_v\), where \(r=\operatorname{ord}_N S\). At any good prime power, a primitive label returns at the matrix order. In the nonsplit algebra \(S^m-I\) is a \(p\)-power times a unit whenever nonzero; in the split algebra the reciprocal eigenvalues give equal valuations for both eigenline multipliers of \(S^m-I\). An integral eigenbasis therefore gives the same condition. Content of valuation \(s\) loses at most \(p^s\) in order by the elementary lifting bound, or at most \((1+1/p)p^s\) if the whole local label vanishes. Taking least common multiples bounds the global ratio by the product of these losses; hence \(L_v\le g_v^2\). Scalar labels, including input labels congruent to zero mod \(N\), can be removed before the proof. They contribute only a real scalar to \(A_N\) and a common phase to \(U_N\), which has no effect on the random-origin law.

Now use two fixed input labels \(u,v\) and two time intervals of lengths at most \(n\). For an output pair with determinant gcd \(g\), its alternatives are at most \(L_uL_v 2^{\omega(N)}g\), by the affine CRT bound and at most \(L_u\), \(L_v\) visits to each summand. They are also at most \(n L_v\) by fixing the first time. Use the upper \(L_uL_v2^{\omega(N)}\min(n,g)\). The single Weyl commutator coefficient has modulus at most two. As in the maintained proof, Cauchy–Schwarz at each output with the divisor sum gives a fixed-input block norm at most
\[
 2\sqrt{2L_uL_v(D_{uv}+4/3)}\ n
     \sqrt{2^{\omega(N)}K(N)(N/r)d(N)},
 \quad K(N)=\prod_{p\mid N}(1+1/p).
\]
Here \(r/N\le4/3\): it follows from \(r/N\le2^{1-\omega(N)}K(N)\) and \(1+1/p\le4/3\) at every odd prime. Since \(|u|,|v|\ge1\), the label factor under the square root is dominated by a constant depending on \(S\) times \(g_u g_v\sqrt{|u||v|}\) after taking the square root. Summing absolute coefficients therefore costs at most \(O_S(W^2)\). These estimates apply to infinite support by absolute operator-norm convergence at each fixed \(N\), and use the input coefficients even if different labels alias modulo \(N\). The linear term uses \(\sqrt{L_v}\le g_v\), so its coefficient sum is at most \(W\).

Bisection gives, after omitting scalar labels, the normalized return distance
\[
 O_S\!\left(W|N\tau_N|\sqrt r+
     W^2 |N\tau_N|^2 NK(N)\sqrt{d(N)}(1+\log r)\right).
\]
Thus the normalized trace at time \(r\) tends to modulus one under the hypothesis, since \(K(N)\sqrt{d(N)}(1+\log r)=N^{o(1)}\). With \(r/N\le4/3\), the [bounded modulated-count witness](dyadic_commutator_named_return_20261129.md#one-fixed-bounded-statistic-and-the-explicit-comparison) applies uniformly and contradicts weak Sine₂. The proof uses exact Weyl covariance, not hyperbolicity or ergodicity of the nonlinear kicked classical map. No optimality of the coupling exponent is asserted.
