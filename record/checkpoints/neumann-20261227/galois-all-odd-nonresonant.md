# General nonresonant clocks: every odd dimension away from 7

This companion makes the nonresonant-clock portion of the main result independent of the special tower, sparse-polynomial arguments, the seven-cut simplicity theorem, and the size of the dimension. The same literal centered raw symbol and odd-dimensional Weyl convention are used. Twists change only the algebraic cyclotomic inputs and keep the symbol coefficients fixed.

**Theorem.** For every odd \(N\ge3\) with \(7\nmid N\), every nonzero clock \(m\) with \(\det(I-S^{2m})\) a unit mod \(N\), every distinct \(u,v\in G=(\mathbb Z/N)^\times\), and every nonzero real algebraic \(s\),
\[
 I_{u,m}(s)\ne I_{v,m}(s).
\]
In particular this is a fixed physical \(s=10^{-80}N\) conclusion, covering \(m=1\) in *every* such dimension. At zero bare parameter the genuine metric response bound is
\[
  \left(\frac1{\varphi(N)}\sum_{g\in G}
    |I'_{gu,m}(0)-I'_{gv,m}(0)|^2\right)^{1/2}
          \ge (52/1000)|m| .
\]
This numerical lower bound refers to the conjugate-averaged derivative at zero, not to the evaluations of the intensity at the fixed pin.

**Proof.** It suffices to take \(m>0\). Write \(S^m=\left(\begin{smallmatrix}A&2B\\B&A\end{smallmatrix}\right)\), \(A^2-2B^2=1\). Since \(\det(I-S^{2m})=-8B^2\), the hypothesis ensures both \(B\) and \(A\pm1\) are units, so \(\kappa_m=B/[4(A-1)]\) is a unit. The Weyl conjugacy, quadratic-form and Parseval derivation in §5 of galois-all-twists.md was ring-theoretic and applies unchanged for any such odd modulus. In particular (4) holds, even if some of the seven displayed frequencies coincide modulo a small \(N\): the terms are summed rather than assumed independent. Let \(\chi_a(g)=e_N(ag)-e_N(-ag)\), regarded as a vector over uniform \(g\in G\).

For every odd \(N\ge3\) and every two *distinct units* \(a,b\), \(\|\chi_a-\chi_b\|_{L^2(G)}\ge1\). Indeed, write \(c_N(k)=\mathbb E_g e_N(kg)\). This is \(\mu(D)/\varphi(D)\), \(D=N/\gcd(N,k)\): the projection on units mod \(D\) is uniform by the Chinese remainder theorem, and the complete primitive-root sum is \(\mu(D)\) by elementary inclusion-exclusion. For \(D>1\) odd its positive values are at most \(1/8\): a positive Möbius value requires at least two distinct odd primes, giving \(\varphi(D)\ge8\). All its values, including that for \(D=1\), are at least \(-1/2\). The exact norm is
\[
 \|\chi_a-\chi_b\|_2^2
   =4\{1-c_N(1)-c_N(a-b)+c_N(a+b)\}\ge4(1-1/8-1/8-1/2)=1.
\]
We used \(c_N(2a)=c_N(2b)=c_N(1)\), and \(a-b\ne0\bmod N\); \(a+b=0\bmod N\) causes no problem. For arbitrary labels \(a,b\), including nonunits, the trivial upper bound is 4. In (4) the index \(98\) is a unit since \(N\) is odd and \(7\nmid N\). The corresponding term in the norm of the twisted difference divided by \(m\) therefore gives at least \(900/1000\). The norm of all six remaining terms together is at most \(4(100+50+50+3+6+3)/1000=848/1000\). This proves the claimed \(52/1000\) gap. If the two derivatives were equal at one embedding, their explicit rational cyclotomic expansions divided by \(im\) would yield the same equality at every conjugate \(\zeta\mapsto\zeta^g\), a contradiction. Hence the physical intensities are distinct exponential polynomials. Algebraic spectral projectors exist even in a degenerate Hermitian matrix (use distinct *values* only), so Lindemann-Weierstrass gives the claimed physical distinction at every nonzero real algebraic \(s\). For \(m=1\), \(B=2\) and the nonresonance hypothesis holds in every odd dimension.

The explicit derivative also has the optional finite-embedding bound \(|I'_{u,m}(0)-I'_{v,m}(0)|\ge |m|/(1000\cdot4448^{\varphi(N)-1})\): after multiplication by \(1000/(im)\) the difference is a nonzero cyclotomic integer with every absolute conjugate at most \(4(1112)=4448\), so use its integral field norm. This is submicroscopic and still not a metric lower bound at nonzero \(s\).

**All large primes, density one in a Heisenberg band.** Let \(N=p^n\) for any odd prime \(p\ne7\). The exceptional \(m\)'s are exactly the multiples of the order \(D_p\) of the physical matrix \(S\) modulo the scalar subgroup \(\{\pm I\}\) at \(p\): \(p\mid B_m\) iff \(S^m=\pm I\bmod p\). This order obeys \(D_p>\log p/\log(3+2\sqrt2)\), since the strictly positive integral entry \(B_{D_p}\) is a multiple of \(p\) and \(B_d=((3+2\sqrt2)^d-(3-2\sqrt2)^d)/(2\sqrt2)<(3+2\sqrt2)^d\). For any fixed \(0<a<b\), in the full interval \(aN\le m\le bN\), the proportion of clocks at which all \(\varphi(N)\) fixed-coupling conjugate intensities are pairwise distinct is therefore at least \(1-O_{a,b}(1/\log p)\), uniformly in \(n\ge1\) as \(p\to\infty\). This is a true physical, all-prime(-power), density-one clock statement, but it does not estimate the magnitude of the differences, imply a difference of arbitrary signed weighted filters, or calculate any local eigenphase law.
