# Log-free arithmetic returns for hyperbolic toral maps at all odd dimensions

Let \(S\in\operatorname{SL}_2(\mathbb Z)\) be fixed and hyperbolic. For each odd \(N\ge3\), use the irreducible periodic Weyl representation and an exactly \(S\)-covariant unitary lift \(M_N\). Fix a real Weyl symbol with coefficients \(a_v\), and assume
\[
 W=\sum_{v\ne0}|a_v|\, |v|^{3/2}\sqrt{1+\log(2+|v|)}<\infty .
\]
Here \(|v|\) is the Euclidean norm; every smooth symbol qualifies. Let \(U_N=e^{iN\tau_N A_N}M_N\) with real \(\tau_N\). Define \(J=(2S-TI)/M\), where \(T=\operatorname{Tr}S\) and \(M\) is the positive gcd of the entries of \(2S-TI\). Write \(J^2=\Delta I\) and
\[
 K_S(N)=\prod_{p\mid N,\ p\nmid\Delta}(1+1/p)
          \prod_{p\mid N,\ p\mid\Delta}2 .
\]
No odd sequence tending to infinity has the random-origin weak Sine₂ limit if
\[
 |\tau_N|N^{3/2}K_S(N)^{1/2}d(N)^{1/4}\longrightarrow 0,
 \qquad d(N)=\#\{d:d\mid N\}.
\]
In particular this allows \(|\tau_N|=O(N^{-3/2-\varepsilon})\) on **all** odd dimensions, including primes dividing the primitive discriminant. The same bounded local statistic stays uniformly separated from Sine₂ when the displayed scaled coupling is bounded by a sufficiently small positive constant depending on \(S,W\). On odd primes the criterion simplifies to \(o(N^{-3/2})\). This extends the [good-dimension dyadic result](dyadic_commutator_good_dimensions_20261129.md) and the [log-free argument for the maintained map](log_free_chronological_return_20261130.md). It says nothing about fixed nonzero coupling, even dimensions or the symmetry class of a general kick.

## Primitive quadratic algebra and the reduction kernel

By Cayley–Hamilton, \(\Delta=(T^2-4)/M^2\) is an integer and is not a rational square: for integer \(|T|\ge3\), \(T^2-4\) lies strictly between \((|T|-1)^2\) and \(T^2\). The primitive traceless matrix \(J\) is nonscalar mod every odd prime: if scalar, odd parity and trace zero would make it zero, contrary to primitivity. A cyclic vector modulo \(p\) lifts, and \(A+BJ\) gives a faithful quadratic algebra modulo \(p^a\), with determinant \(A^2-\Delta B^2\). The element \(\lambda=(T+MJ)/2\) is \(S\) in this algebra. The norm-one group has order \((p-1)p^{a-1}\) when \(\Delta\) is split nonzero modulo \(p\), \((p+1)p^{a-1}\) in the nonsplit case, and \(2p^a\) when \(p\mid\Delta\). Indeed in the last case \(A=\pm1\) and \(B\) is arbitrary modulo \(p\); in all cases a derivative of the norm equation is a unit, so exactly \(p\) lifts occur at each next modulus. These observations also justify the usual split and nonsplit counts by the norm over the residue field.

Let \(r=\operatorname{ord}_N S\), \(h=N/r\), and \(\omega=\#\{p:p\mid N\}\). Each local order divides the even local group size. Hence
\[
 r\le 2^{1-\omega}N K_S(N),\quad r/N\le2,\quad
 r/r_d\le K_S(N)N/d\quad(d\mid N),
\]
where \(r_d=\operatorname{ord}_d S\), \(r_1=1\). For the last inequality, use the kernel of reduction on the cyclic subgroup: a retained prime contributes \(p^{a-b}\) to the full group kernel and an omitted one at most its group size. In particular \(K_S(N)\le 2^{\omega(|\Delta|)}(1+\log N)\); for good primes expand the product into squarefree divisors. The standard elementary estimate \(d(N)=N^{o(1)}\) follows by using \(a+1\le2^a\) at sufficiently large primes and absorbing a finite constant at each small one.

## The affine count, also at a ramified prime

Write \(Q(x)=\det(x,Jx)\) and \(\mathcal B(w,x)=\det(w,Jx)\). The latter is symmetric by tracelessness, and \(Q\) is invariant under every norm-one element. For \(w=x+y\) the alternative \(x'=(A+BJ)x\), \(y'=w-x'\) must preserve \(Q(y)\). Expanding and using that 2 is a unit forces \(c(A-1)+bB=0\), where \(c=\mathcal B(w,x)\), \(b=-\Delta\det(x,y)\).

Modulo \(p^a\), if \(b=0\) the full group gives the bound \(2p^a\). Otherwise remove \(p^e\), \(e=\min(v_p(b),v_p(c))\), and write \(m=a-e\), \(b_0=b/p^e\), \(c_0=c/p^e\). The primitive line is \((1+b_0 z,-c_0 z)\). The norm equation is \(z(2b_0+qz)=0\pmod{p^m}\), \(q=b_0^2-\Delta c_0^2\). Set \(v=v_p(b_0)<m\), \(j=v_p(q)\), allowing infinity. If \(j>v\) the second factor has valuation exactly \(v\), so there are \(p^v\) solutions. If \(j\le v\), remove \(p^j\); at modulus \(p^{m-j}\) the coefficient of \(z\) in the second factor is a unit. One of the two factors has valuation at most \(v-j\) (their difference after multiplying the first by the unit is a constant of that valuation). Thus the other factor vanishes modulo \(p^{m-v}\). The two root classes contain at most \(2p^{v-j}\) solutions modulo \(p^{m-j}\), and at most \(2p^v\) after lifting \(z\). Smooth lifting of the norm-one points adds \(p^e\), so at most \(2p^{\min(a,v_p(b))}\) points occur. No division by \(\Delta\) is used. Consequently the CRT bound is \(2^\omega|\Delta|\gcd(N,\det(x,y))\), also when \(\det(x,y)=0\bmod N\).

## Lag classes, fourth moment and chronological return

Fix two nonzero integer input labels \(u,v\); put \(D_{uv}=\gcd(\det(u,v),\det(u,Jv))>0\). Nonvanishing follows from nonsquareness of \(\Delta\), and \(D_{uv}\ll_S|u||v|\). For a divisor \(d\mid N\), the condition \(d\mid\det(S^i u,S^j v)\) is the primitive homogeneous line for \(\lambda^{j-i}\) modulo \(d'=d/\gcd(d,D_{uv})\). The line is free of rank one; a norm-one point is a generator since its norm is a unit. The quotient of any two such points is a scalar whose square is one. A cyclic group has at most two such elements. Thus for fixed \(i\) in a block of length \(m\), the number of eligible \(j\)'s there is at most \(2(1+D_{uv}K_S(N)hm/d)\), using the reduction bound. The bound includes \(d'=1\).

Discard zero-mod-\(N\) input labels: they are scalar kicks and only change the common phase. If \(S^k v=v\bmod N\), then \(S^k\) also fixes \(Jv\). Multiplication by the adjugate of \([v,Jv]\) shows \(S^k=I\bmod N/g\), with \(g=\gcd(N,q_v)\), \(q_v=|\det(v,Jv)|>0\). Writing \(\ell_v\) for the label period, the sharper kernel estimate with \(K_S(g)\) in place of \(K_S(N)\) holds for this divisor reduction: only primes dividing \(g\) can contribute a factor. Thus the return repetition satisfies
\[
 L_v=r/\ell_v\le g K_S(g)\ll_S q_v(1+\log q_v)
       \ll_S |v|^2(1+\log(2+|v|)).
\]

At a fixed Weyl output use the affine CRT bound above and a factor at most \(L_u L_v\) for repetitions, and alternatively at most \(m L_v\) by fixing the first time. For a pair with determinant gcd \(g\), the resulting multiplicity is at most \(L_u L_v 2^\omega|\Delta|\min(m,g)\). At each output apply Cauchy–Schwarz before summing over pairs. Since \(\min(m,g)\le\sum_{d\mid g}\min(m,d)\), the lag bound above, summed over \(i\) and divisors, bounds the sum of these weights by \(2m^2d(N)(1+D_{uv}K_S(N)h)\). The same bound applies to chronological pairs, and the Weyl commutator coefficient has modulus at most two. With normalized Schatten norms this gives, for \(B_I=\sum_{i\in I}M_N^i A_N M_N^{-i}\) on any contiguous subblock of length \(m\),
\[
 \|B_I\|_2\le C_S W\sqrt m,qquad
 \max\left(\|B_I^2\|_2,\ \tfrac12\left\|\sum_{i<j\in I}[A_i,A_j]\right\|_2\right)
 \le C_S W^2m\sqrt{2^\omega K_S(N)h\,d(N)} .
\]
Here \(A_i=M_N^i A_N M_N^{-i}\); the first bound is orbit orthogonality with at most \(L_v\) repeats. For the second bound, \(K_S(N)h\ge1\) by the order bound, and the fixed-label factor is at most a constant times \(\sqrt{L_uL_v(D_{uv}+1)}\). The weighted mass factors it into \(O_S(W^2)\). Infinite support follows by absolute norm convergence for fixed \(N\), including aliases.

Apply the [balanced chronological trace expansion](log_free_chronological_return_20261130.md#a-quadratic-trace-expansion-which-does-not-accumulate-errors-at-each-scale) to the root interval of length \(r\), with \(t=N\tau_N\),
\[
 a=C_S W|t|\sqrt r,qquad
 z=\sqrt2\,C_S W^2 t^2 N K_S(N)\sqrt{d(N)} .
\]
The order inequality gives the \(z\) bound at every subblock. Exact covariance gives \(M_N^r=\rho I\) by irreducibility; writing \(U_N\) for the scalar-subtracted quantization in this trace comparison, the product is \(\rho^{-1}U_N^r\). The normalized real trace is at least \(1-a^2/2-13az-(11/4)z^2\), so its modulus tends to one under the stated hypothesis. A sufficiently small bounded scaled coupling instead gives modulus uniformly above \(1/2\). In either case the same [bounded modulated local count](dyadic_commutator_named_return_20261129.md#one-fixed-bounded-statistic-and-the-explicit-comparison) bounds the expectation from below since \(0<r/N\le2\), whereas under Sine₂ its expectation is below 0.104. This uses weak convergence of bounded tests and needs no uniform integrability of pair statistics.

The estimates also apply to a dimension-dependent real symbol \(a_{v,N}\) with finite weighted mass \(W_N\) for each \(N\), since their constants depend only on \(S\) once \(W\) is displayed explicitly. The corresponding sufficient condition is \(W_N|\tau_N|N^{3/2}K_S(N)^{1/2}d(N)^{1/4}\to0\). The common witness is unchanged; no regularity uniform in \(N\) is invoked beyond this weighted condition.

The [integer replay](../../computations/verification/ramified_toral_return_replay.py) checks small-modulus instances of the norm group, affine count, and reduction/label-period inequalities, including ramified primes. It is not a computational proof of the asymptotic statement.
