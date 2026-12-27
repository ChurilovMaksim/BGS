# The predictive erasure sector: mixed physical observable algebra at the critical clock

**BGS-TRACE-429 (scoped).**

Consider the literal nonlinear torus map, nearest-grid unsqueezed tent
preparations \(P_x=|v_{q_N(x)}\rangle\langle v_{q_N(x)}|\), normalized
area \(dx\), and \(j=\lfloor j_0+t w_N\rfloor\) in
[the Gaussian cutoff theorem](physical_edge_predictive_gaussian_cutoff.md).
Write \(p=\Phi(t)\), \(\mu_f=\int f\,dx\), and \({\rm tr}_N={\rm Tr}/N\).
The erased cylinder event \(A=A_N\) is as in that proof, on its stationary
symbolic lift \((\Sigma,\mathfrak m,\pi)\), where \(x=\pi\omega\).
It differs by \(o(1)\) in probability from the physical large-expansion
event there. Its probability tends to \(p\). Define the physical prediction
operator for each bounded score by
\[
  T_N(f)=N\int f(F^j x)P_x\,dx .
\]
This is a unital positive linear map (\(\int P_x dx=I/N\)),
\(T_N(\overline f)=T_N(f)^*\), and \(\|T_N(f)\|\le\|f\|_\infty\).
Indeed \(W:\psi\mapsto \sqrt N\,\langle v_{q_N(x)},\psi\rangle\) is an
isometry into \(L^2(dx)\), and \(T_N(f)=W^*M_{f\circ F^j}W\).
In particular \(T_N(|f|^2)-T_N(f)^*T_N(f)\ge0\), since the difference
is \(W^*M_{\bar f\circ F^j}(I-WW^*)M_{f\circ F^j}W\) (Kadison–Schwarz).
All claims below are for fixed bounded measurable scores with their
area-a.e. representatives, and fixed finite products; no growing alphabet
or operator-norm approximation is implicit.

**Exact one-score finite algebra.** For real \(f\), the Bayes-optimal squared
risk is exactly
\[
 R_{N,j}(f)=\int f^2\,dx-{\rm tr}_N[T_N(f)^2].
\]
The optimum is attained by the spectral measurement of \(T_N(f)\), with
its eigenvalues as predictions. To see the lower bound without assuming a
projective measurement, for any clipped real-outcome POVM \(M\) put
\(B=\int y\,M(dy)\), \(C=\int y^2\,M(dy)\). Then
\(C-B^2=\int(yI-B)M(dy)(yI-B)\ge0\); this identity also follows by bounded
approximation for general outcome spaces. The risk is
\(\int f^2+{\rm tr}_N(C-2BT_N(f))\), hence at least the displayed value
plus \({\rm tr}_N[(B-T_N(f))^2]\), with equality for the stated projective
measurement. Its outputs lie in the closed range interval of \(f\) by
positivity and unitality. This is a finite-dimensional calculation, not an
assumption about the optimal measurement.

**Conditional vector control.** Write \(v_x=v_{q_N(x)}\) and
\[
 L_f(\omega)=\begin{cases}\mu_f,&\omega\in A,\\
                       f(F^j x),&\omega\notin A.\end{cases}
\]
For every fixed bounded score,
\[
  \int_\Sigma\|(T_N(f)-L_f(\omega)I)v_x\|^2\,d\mathfrak m=o(1).        \tag{1}
\]
For a real score the spectral measurement has conditional squared loss
\(\|(T_N(f)-f(F^j x))v_x\|^2\). On \(A\), expand it about \(\mu_f\):
the linear cross term is \(o(1)\) after integration by the trace-norm
estimate (8) in the linked paper (test with \(T_N(f)-\mu_f I\), uniformly
bounded). The scalar conditional variance contributes
\(\mathfrak m(A){\rm Var}(f)+o(1)\), by that same estimate at \(D=I\) for
\((f-\mu_f)^2\). The achieved total risk tends to \(p\,{\rm Var}(f)\)
by the matching lower/upper cutoff. What remains is precisely the sum of
the two nonnegative squared residuals in (1). For bounded Borel \(f\),
the scalar optimal cutoff follows by the \(L^2\)-risk approximation in
the linked theorem; the erased-sector estimate itself already holds
directly for Borel scores. Real and imaginary parts yield (1) for complex
scores.

**Joint tracial limit and an actual common projective flag.** For each fixed
word (conjugations and repetitions allowed),
\[
 {\rm tr}_N[T_N(f_1)\cdots T_N(f_s)]
   \longrightarrow p\prod_i\mu_{f_i}+(1-p)\int\prod_i f_i\,dx.          \tag{2}
\]
Indeed telescope the product minus \(\prod L_{f_i}\), from the right, with
operators left of each difference and scalars to its right. By boundedness
and (1) the norm squared of the resulting vector difference, averaged
against \(\mathfrak m\), is \(o(1)\), without imposing commutativity.
The mean frame state is \(I/N\). On \(A^c\) the mean scalar product converges
to \((1-p)\int\prod f_i\) by stationarity and (8) at \(D=I\); on \(A\)
all factors are the indicated prior means. For each fixed real \(f\),
the normalized eigenvalue distribution of \(T_N(f)\) therefore tends
weakly to \(p\,\delta_{\mu_f}+(1-p)\,f_*dx\), by polynomial approximation
on the common bounded spectral interval.

Fix any one nonconstant bounded real pilot \(s\) with \(V_s={\rm Var}(s)>0\).
Let \(\Delta_s=T_N(s^2)-T_N(s)^2\ge0\) and take the ordinary spectral
projection
\[
 E_N={\bf1}_{[V_s/2,\infty)}(\Delta_s).
\]
The two conditional values of \(L_{s^2}-L_s^2\) are exactly \(V_s\) and
zero. By (1) and the vector product argument,
\(\int\|(\Delta_s-V_s{\bf1}_A)v_x\|^2=o(1)\). Spectral calculus gives,
for \(a_0\in\{0,1\}\),
\(\|(E_N-a_0I)v\|^2\le4V_s^{-2}\|(\Delta_s-V_s a_0 I)v\|^2\). Hence
\[
 \int\|(E_N-{\bf1}_A I)v_x\|^2\,d\mathfrak m=o(1),\qquad
 {\rm tr}_N E_N\to p.                                                 \tag{3}
\]
The integral in (3) is exactly the error probability of the two-outcome
measurement of \(E_N\) for the actual erased event. For any two different
fixed nonconstant pilots the resulting projections differ in normalized
Hilbert–Schmidt norm by \(o(1)\), by (3) and \(\int P_x=I/N\).

More explicitly let \(\|D\|_{2,{\rm tr}}^2={\rm tr}_N(D^*D)\).
For every pair of fixed bounded scores, (1), (3), and telescoping as before
give
\[
 \|(T_N(f)-\mu_f I)E_N\|_{2,{\rm tr}}+
 \|E_N(T_N(f)-\mu_f I)\|_{2,{\rm tr}}=o(1),
\]
\[
 \|T_N(fg)-T_N(f)T_N(g)-(\mu_{fg}-\mu_f\mu_g)E_N\|_{2,{\rm tr}}
       =o(1).                                                         \tag{4}
\]
Use that a squared normalized Hilbert–Schmidt norm *equals* the averaged
squared norm on the prepared vectors. In particular every fixed pair of
predictive observables asymptotically commutes in this norm. For \(0<p<1\)
the resulting tracial observable model is exactly the pair
\(f\mapsto(\mu_f,f)\) with flag \((1,0)\), product componentwise and state
\(p z+(1-p)\int g\) on \(\mathbb C\oplus L^\infty(dx)\); the pilot produces
the flag, and subtracting \(\mu_f E_N\) leaves the \((0,f)\) component. This
is a description in tracial moments/mean-square only, not a simultaneous
diagonalization in operator norm. A genuine operator-norm obstruction is a separate statement.

## Fixed finite deterministic label experiment

For fixed indicator scores f_i of a finite measurable partition of the future point, let sigma_i^A and sigma_i^C be its subnormalized erased/nonerased preparations. The trace-norm estimate (8) of the cutoff proof gives sigma_i^A = pi_i sigma^A + o(1) in trace norm. By (3), compressing sigma_i^A and sigma_i^C to E_N and I-E_N respectively changes them by o(1) in trace norm (integrate the rank-one estimate with Cauchy--Schwarz). The POVM with effects E_N and (I-E_N)T_N(f_i)(I-E_N) returns an erasure or the revealed bin; the mean classification error on A^c is o(1) by (1) and boundedness. Conversely prepare the normalized common erased state upon erasure and the normalized bin-conditional nonerased state upon the revealed bin, with arbitrary preparation on null-probability bins. The total cq trace-distance error tends to zero since the finite subnormalized weights converge to p*pi_i and (1-p)*pi_i. Thus these two fixed-label experiments approximate one another.

For the mutual information use data processing and the fixed-label conditional-entropy continuity bound. For two cq states rho,sigma at trace distance eps with d labels, their signed difference has positive and negative parts of trace eps, each cq; the common mixture obtained by adding the opposite part and dividing by 1+eps has two flag decompositions. Since 0<=S(X|Q)<=log d, concavity and the classical flag entropy bound give |S(X|Q)_rho-S(X|Q)_sigma| <= eps log d+(1+eps)h_2(eps/(1+eps)). This tends to zero for fixed d, independently of the quantum output dimension. The input prior is fixed, so mutual information also converges. This is not a statement for growing alphabets or arbitrary quantum inputs, nor does reconstruction of probability scores imply exact recovery of a separately randomized detector outcome.
