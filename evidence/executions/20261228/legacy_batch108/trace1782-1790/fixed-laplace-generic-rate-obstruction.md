# No universal convergence rate even for a single fixed continuous Laplace test of deterministic spectra

**Registry:** BGS-TRACE-1786. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope and novelty relative to BGS-TRACE-1587.** The deterministic common-origin geometry rules out a prescribed convergence rate not just in a supremum over local bounded-Lipschitz tests, but generically for a **single fixed, nonnegative, compactly supported continuous Laplace test**. For every countable collection of specified rates tending to zero, one test (indeed a Baire-residual set in an explicitly specified Banach parameter space) fails all of them. This is unconditional for the literal fixed-coupling tower, including comparison to its already established growing-arc circular Gibbs reference. It does **not** refute weak Sine(2) convergence, assert a rate for a given named test, or give this result for smooth tests or a uniformly regular class. Frequencies used in the proof may be arbitrarily large. TRACE-1587 §2 proves a quantitative lower bound in a supremum over observations and explicitly leaves single fixed Laplace tests outside its conclusion. The present theorem closes that separate rate question for continuous tests. No external priority claim for the Baire category method or the standard simultaneous recurrence/Riemann-Lebesgue lemmas.

## 1. Statement

Let \(N\to\infty\) along any sequence of positive integers. Let \(x_{1,N},\ldots,x_{N,N}\) be arbitrary deterministic points, with multiplicities allowed, on the circle \(\mathbb R/N\mathbb Z\). Write \(P_N\) for their uniform-origin process law. Fix any compact interval \(K=[a,b]\), \(a<b\), and a continuous nonnegative envelope \(\psi\) on \(K\), positive on \((a,b)\) and zero at its two endpoints. Extend it by zero to \(\mathbb R\). Put
\[
 \mathcal U=\{f\in C(K,\mathbb R):\min_K f>0\}
\]
with the sup norm. Each \(f\) specifies a **fixed** test \(\phi_f=\psi f\in C_c(\mathbb R;[0,\infty))\), extended by zero. For a law \(P\) on finite counting measures on \(K\), write
\[
 L_P(f)=\mathbb E_P\exp(-\langle \psi f,\xi\rangle).
\]
Let \(S\) be the unit-intensity Sine(2) restriction to \(K\). The comparison law \(Q_N\) may be \(S\) itself, or any sequence with
\[
 \|Q_N-S\|_{\rm TV}\longrightarrow0.                                      \tag{1}
\]
For every countable collection of positive sequences \(r_N^{(j)}\to0\), the set
\[
 \mathcal G=\bigcap_{j\ge1}\left\{f\in\mathcal U:
  \limsup_{N\to\infty} \frac{|L_{P_N}(f)-L_{Q_N}(f)|}{r_N^{(j)}}=+\infty\right\}
                                                                            \tag{2}
\]
is Baire-residual, hence dense and nonempty in \(\mathcal U\). In particular there is one fixed \(\phi\ge0\), continuous and compactly supported in \(K\), such that for **every** \(c>0\),
\[
 \limsup_N N^c|L_{P_N}(\phi)-L_{Q_N}(\phi)|=+\infty.                      \tag{3}
\]
Here the notation \(L_P(\phi)\) in (3) directly uses the stated test rather than its parameter \(f\). Use \(r_N^{(j)}=N^{-1/j}\) in (2). The same statement holds if the array has repeated positions, if only a specified infinite subsequence of \(N\)'s is considered, or if both fixed Sine and one or more local-TV comparison families are imposed at once (countable intersection).

## 2. At each finite dimension, arbitrarily high Fourier modes synchronize all marks

For each fixed \(N\), there are positive integers \(k_\ell\to\infty\) such that
\[
 \max_{1\le j\le N}|e^{2\pi i k_\ell x_{j,N}/N}-1|\longrightarrow0.          \tag{4}
\]
Indeed, simultaneous pigeonhole approximation in the torus \(\mathbb T^N\), with \(Q\) subintervals per coordinate, gives a positive integer \(k\le Q^N\) with each distance to zero at most \(1/Q\). If the selected integers stay bounded on a subsequence of \(Q\to\infty\), some positive integer is an exact simultaneous period and its multiples give (4). Otherwise choose an unbounded subsequence. This requires neither irrationality nor quantitative bounds at a usable Fourier scale.

Fix \(f_0\in\mathcal U\), \(0<t<\min_K f_0\), and define
\[
 f_{N,k}(x)=f_0(x)+t\cos(2\pi k x/N),\qquad
 I_0(u)=\int_0^{2\pi}e^{u\cos v}\,\frac{dv}{2\pi}.                         \tag{5}
\]
All these tests are nonnegative and their parameters have sup distance at most \(t\) from \(f_0\). For a given finite \(N>|K|\), lift the translated array to \(K\) from a uniformly chosen origin \(s\in[0,N)\). Let
\(A(s)=\langle\psi f_0,\xi_s\rangle\) and \(B(s)=\langle\psi,\xi_s\rangle\).
They are continuous periodic functions of \(s\) because the envelopes vanish at the endpoints. Every included label has phase \(2\pi k(x_{j,N}-s)/N\) modulo \(2\pi\); lifts by multiples of \(N\) make no difference. Along (4), uniformly in \(s\), its cosine differs from \(\cos(2\pi k_\ell s/N)\) by at most the quantity in (4). The error in the summed exponent is bounded by \(tN\|\psi\|_\infty\) times this quantity, which tends to zero at this **fixed** dimension. Both ideal and actual exponents have nonpositive real value since \(A\ge tB\). Thus
\[
 L_{P_N}(f_{N,k_\ell})-\frac1N\int_0^N e^{-A(s)-t B(s)\cos(2\pi k_\ell s/N)}ds\to0.
\]
For a continuous function of \((s,v)\) on this compact product of circles, averaging along \(v=2\pi k s/N\) converges as integer \(k\to\infty\) to the independent product average. This follows by uniform approximation by two-variable trigonometric polynomials: for each fixed mode \((u,v')\), the integral is zero unless \(u+kv'=0\), eventually only the constant mode. Applying it to the last integrand yields the exact coherent-mark limit
\[
 \lim_{\ell\to\infty}L_{P_N}(f_{N,k_\ell})
   = H_t(P_N):=\mathbb E_{P_N}\left[e^{-\langle \psi f_0,\xi\rangle}
                                      I_0(t\langle\psi,\xi\rangle)\right].     \tag{6}
\]
No iterate of the native dynamics has been altered: this is a Fourier test on the one actual deterministic spectrum, with its one common origin. The limits in (4) and (6) are taken at fixed \(N\) first.

## 3. On Sine(2), high Fourier marks become independent

For Sine(2), the joint position measure on the event of exactly \(n\) labels in \(K\) is absolutely continuous for each \(n\ge1\): its ordered distinct-label measure is dominated by the \(n\)-th factorial measure, which has determinantal density \(\det[\sin\pi(x_i-x_j)/(\pi(x_i-x_j))]_{i,j}\). Equivalently one can use its Janossy densities as in TRACE-1587 §1. Conditional densities need not be bounded uniformly in \(n\) here.

Fix \(n\), \(N\), and a real frequency \(h=2\pi k/N\). On the \(n\)-label event, write the torus mark function as the product of factors \(e^{-t\psi(x_i)\cos(hx_i)}\). More explicitly consider the continuous function of positions and independent mark coordinates \(v_i\in\mathbb R/2\pi\mathbb Z\) with integrand
\[
 e^{-\sum_i\psi(x_i)f_0(x_i)}\prod_i e^{-t\psi(x_i)\cos v_i}.
\]
Uniform approximation by trigonometric polynomials in the mark coordinates, with continuous position-dependent coefficients, is valid on the compact product. Every nonconstant mark Fourier mode \(\boldsymbol m\) becomes \(e^{ih\boldsymbol m\cdot \boldsymbol x}\). Its integral against the corresponding integrable position density tends to zero by the Euclidean Riemann-Lebesgue lemma. The constant mark Fourier coefficient is its independent-mark product average. All original and averaged exponentials are bounded by one, and summing the count events is justified by truncating the tail probability. Thus at fixed \(N\), as integer \(k\to\infty\),
\[
 L_S(f_{N,k})\longrightarrow J_t(S):=
 \mathbb E_S\left[e^{-\langle\psi f_0,\xi\rangle}
                  \prod_{x\in\xi} I_0(t\psi(x))\right].                     \tag{7}
\]
The law S need not be translation invariant for this step; absolutely continuous conditional position laws suffice.

The coherent and independent values are strictly different at S:
\[
 \Delta_t:=H_t(S)-J_t(S)>0\qquad(t>0).                                    \tag{8}
\]
For \(a,b>0\), \(I_0(a+b)>I_0(a)I_0(b)\). In fact if \(V=\cos U\) with \(U\) uniform, the difference equals \(\operatorname{Cov}(e^{aV},e^{bV})\), or half the expectation of the product of their two increments at independent \(V,V'\). It is positive because both functions are strictly increasing and \(V\) is nonconstant. With nonnegative a,b the inequality is non-strict; iteration proves the corresponding product inequality for any finite list. On a configuration with at least two labels in the interior of \(K\) the inequality is strict since \(\psi>0\) there. Such configurations have positive Sine probability: its integrated second factorial density on the interval's interior is positive, as \(1-[\sin(\pi s)/(\pi s)]^2>0\) for real \(s\ne0\). Endpoint atoms have zero probability. The weighting exponential is strictly positive and the quantities are bounded by one, establishing (8).

## 4. Every open test ball has a nonvanishing worst discrepancy along an unbounded subsequence

The restrictions \(P_N\) to \(K\) are tight. Uniform origin and exact count \(N\) on circumference \(N\) give \(\mathbb E_{P_N}\xi(K)=|K|\), for \(N>|K|\). Markov's inequality and compactness of the space of counting measures on compact K with at most a fixed number of labels prove tightness. Choose an infinite subsequence with a weak limit P. It has no endpoint atoms: for any continuous nonnegative \(g\) on K, continuity of \(\langle g,\xi\rangle\) and truncation imply \(\mathbb E_P\langle g,\xi\rangle\le\int_K g\), hence the mean measure is dominated by Lebesgue measure. The same endpoint property holds for S. Our argument splits according to this one subsequential limit.

**Case P=S.** Given any nonempty open ball \(B\subset\mathcal U\), choose \(f_0\in B\) and fixed \(t>0\) small enough that every parameter of (5) lies in B and \(t<\min f_0\). The integrand in (6) is a bounded continuous function of the finite counting measure in the weak topology: the two positive continuous statistic sums are continuous, and \(I_0(tB)\le e^{tB}\le e^A\). Thus \(H_t(P_N)\to H_t(S)\) along the chosen subsequence. For each sufficiently large N in it, choose k from (4) large enough for both (6) and (7) to have error less than \(\Delta_t/8\). The frequency can depend on N and on the chosen ball; no quantitative bound on k is needed. By (1), the comparison with \(Q_N\) differs from the comparison with S by at most \(\|Q_N-S\|_{\rm TV}\), since all Laplace observables have values in \([0,1]\). Hence for these N, with the other two convergence errors also at most \(\Delta_t/8\),
\[
 \sup_{f\in B}|L_{P_N}(f)-L_{Q_N}(f)|\ge\Delta_t/2.                       \tag{9}
\]

**Case P\(\ne\)S.** On \(\mathcal U\), Laplace functionals determine laws with no endpoint atoms. To check this with the stipulated fixed envelope, for arbitrary nonnegative \(g\in C_c((a,b))\) write \(g=\psi(g/\psi)\), extending the quotient by zero near the endpoints, and use the parameter \(\epsilon+g/\psi\in\mathcal U\) with \(\epsilon\downarrow0\). Its Laplace limit is that for g by bounded convergence. The usual finite-measure Laplace uniqueness follows, e.g. by using joint Laplace transforms of any finite list of nonnegative continuous compact tests and then a countable determining class. Therefore a parameter \(f_1\in\mathcal U\) distinguishes P from S.

The set of parameters with \(L_P(f)=L_S(f)\) has empty interior in \(\mathcal U\). Otherwise it contains a ball about some \(f_0\in\mathcal U\). On the line \(f_s=(1-s)f_0+s f_1\), both Laplace functions are holomorphic in a complex neighborhood of the real segment \([0,1]\): the real parts of \(f_s\) are bounded below by a positive constant there, and the exponential integrands with all their local derivatives are dominated using \(u^k e^{-c u}\) bounded for \(u=\langle\psi,\xi\rangle\ge0\). The difference vanishes near zero along this line, so the identity theorem contradicts its nonzero value at one. Thus in every given ball B there is a fixed \(f_*\) with \(L_P(f_*)\ne L_S(f_*)\). The bounded continuous Laplace observable converges at this fixed parameter under \(P_N\to P\), and (1) gives convergence under \(Q_N\to S\). Consequently (9) holds along the chosen infinite subsequence with some strictly positive constant depending on B instead of \(\Delta_t/2\).

This completes the local uniform separation assertion needed for all arrays, without assuming that any particular deterministic sequence has weak Sine convergence.

## 5. Baire turns the worst deviations into one fixed Laplace test

For each fixed N, both Laplace functionals are continuous on \(\mathcal U\). For example on a small sup ball with all parameters bounded below by c>0, the pointwise difference is at most \(\|f-g\|_\infty B e^{-cB}\le\|f-g\|_\infty/(ec)\). For each rate j and positive integers K0,M define the open set
\[
 O_{j,K0,M}=\bigcup_{N\ge M}\left\{f\in\mathcal U:
                |L_{P_N}(f)-L_{Q_N}(f)|>K0\,r_N^{(j)}\right\}.
\]
It is dense by §4: every open ball has a strictly positive discrepancy lower bound in its parameter supremum for all large dimensions in some infinite subsequence, and \(r_N^{(j)}\to0\). The open subset \(\mathcal U\) of the Banach space \(C(K,\mathbb R)\) is Baire. Intersect the sets over all j,K0,M. Membership is exactly (2), and each member is one fixed continuous test independent of N. The eventual rate failure may use different subsequences for different prescribed rates. No uncountable simultaneous-rate assertion is made.

## 6. Application to the literal fixed native map and limitations

Use the actual fixed physical kick and odd prime-power tower \(N=41^n\), with its deterministic unfolded eigenphase array. No score approximation, time change, extra random evolution, or eigenphase independence is needed for this theorem. The uniform-origin P_N is the native local process law. In the growing-arc setting of TRACE-1587 §1 (literal admissible radius \(R_N=N/\sqrt{\log N}\), via TRACE-651 discrepancy), the reference averaged about its midpoint has local total variation distance to Sine(2) tending to zero. This is exactly (1); hence a Baire-residual set of fixed compact continuous Laplace observables has a native growing circular Gibbs comparison residual violating every polynomial rate, while the residual itself could still tend to zero. The same holds for comparison directly to Sine(2), and the two conclusions can use the same fixed observable by a countable intersection. If the true local law does not converge to Sine(2), case P≠S already gives nonvanishing discrepancy at some fixed test. No inference that one named smooth test has a nonzero limiting residual is permitted.

**Operational implication.** It is impossible to close a proof by claiming a polynomial rate for *each* fixed continuous Laplace test, even with arbitrary separate constants and powers depending on the test. A valid BGS theorem could obtain quantitative rates on a specified smoother or bandlimited test class with constants controlled by regularity, then use a density/approximation argument without preserving that rate for arbitrary continuous tests. The result does not contradict any polynomial rates for smooth Fourier tests or for the canonical form factor. It does not evaluate native signed orbit sums.

**Checks appropriate to this proof.** An independent numerical replay may compare the exactly coherent I0(t(a+b)) and independent I0(ta)I0(tb), and demonstrate simultaneous high integer phase recurrence on a fixed rational array while retaining common-origin integration. Finite replay cannot prove the Baire theorem or the native asymptotic. A narrow Lean gate can formalize the covariance-product sign or the abstract open-dense-rate reduction if appropriate libraries are available, rather than describing the full analytic theorem as Lean-formalized.
