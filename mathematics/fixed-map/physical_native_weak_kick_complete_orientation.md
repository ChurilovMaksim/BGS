# Complete-band orientation: the inverse-kick odd response survives all clocks

12 December 2026. Extension of **raw_clock_turn_orientation** (H) with the conductor estimate in **raw_clock_carry_turns** (C11) and **raw_clock_zero_free_turns** (Z10). This is an asymptotic statement for complete tested bands of the actual pinned family, not only its resonant subset. The coupling is \(\tau_N=\beta/N^2\), **not** the fixed literal coupling. Neither the orientation effect nor the comparison with an averaged generator is an assertion of microscopic universality.

## A. Statements

Use H's odd Pell periods \(R\to\infty,\ N=h_R\), normalized trace and \(t=\beta/N\). Recall \(U(t)=e^{itA}M,\ A_j=M^j A M^{-j},\ B=\sum_{j<R} A_j,\ M^R=\rho I\). Define the **single** averaged-generator Floquet comparator \(V(t)=e^{it B/R}M\); it is well defined with \([M,B]=0\) since the conjugation orbit closes. For a fixed real compactly supported bounded-variation test \(\varphi\) on \([0,\infty)\) let
\[
 \mathcal E_R(W;\varphi)=\frac RN\sum_{m\ge1}\varphi(m/N)
                    |\operatorname{tr}W^m|^2,\qquad
 J_2(\varphi)=\int_0^\infty \varphi(r)r^2\,dr .
\]
Then, for all bounded real \(\beta\), uniformly on each such bounded set,
\[
 \boxed{\begin{split}
 RN^2\,[\mathcal E_R(U(\beta/N);\varphi)-\mathcal E_R(V(\beta/N);\varphi)]
    &=2\beta^3(\mathcal D\beta/24-\alpha) J_2(\varphi)+O_\varphi(R^{-1}),\\
 RN^2\,[\mathcal E_R(U(\beta/N);\varphi)-\mathcal E_R(U(-\beta/N);\varphi)]
    &=-4\alpha\beta^3 J_2(\varphi)+O_\varphi(R^{-1}).
 \end{split}}                                                     \tag{B1}
\]
Here \(\alpha=291\pi/10^5,\ \mathcal D=.76282651181261497131\ldots\), and the constants also depend on the bound on \(|\beta|\). The second line contains **no comparator**: it gives the odd response of the true signed kick family. For a nonnegative test with positive integral and fixed positive \(\beta\), the true positive-kick energy is strictly below the negative-kick energy for all sufficiently large odd R. The first line has a sign transition at \(\beta_*=24\alpha/\mathcal D=.287626121443204360\ldots\) in its leading coefficient, and alone gives no sign exactly there.

In particular for the complete raw band \(N<m\le2N\), \(J_2=7/3\), the coefficient of \(\beta^3\) in the second line is \(-28\alpha/3=-.08532565647\ldots\). For the canonical pair weight \(w=|\widehat b_*|^2\) and the usual full CUE subtraction one has
\[
 \boxed{\displaystyle
 R^2 N [\Delta_{2,N}(b_*;\beta/N)-\Delta_{2,N}(b_*;-\beta/N)]
       \longrightarrow -4\alpha\beta^3 J_2(w).}                   \tag{B2}
\]
The \(\Delta\) arguments here are the **quantum** kicks t. In fact \(\Delta_{2,N}(b_*;t)=\sum_{m=1}^{2N-1}w(m/N)(|\operatorname{tr}U(t)^m|^2-\min(m,N)/N^2)\), with \(w(2)=0\). Thus the CUE terms cancel exactly, with no reference truncation error. By the directed intervals of **raw_clock_literal_canonical_pair**, \( .00040025135797<4\alpha J_2(w)<.00040025135800\). Likewise the first line of (B1) applies with \(R^2 N\) times the difference of the two CUE-subtracted pair tests of U and V. These comparisons resolve a small nonzero difference between large quantities; they do not identify either quantity with the CUE reference.

## B. Nonmultiples are negligible **in the difference**

The distinction between the difference and the separate energies is essential. Use the finite twisted group algebra with basis \(T(u)\) over \(u\bmod N\) and norm
\(\|\sum c_u T(u)\|_{\mathcal W}=\sum|c_u|\). This norm is submultiplicative by the Weyl law, and \(\|A_j\|_{\mathcal W}\le6/5\) for every j by exact covariance. Put \(W_d(t)=\prod_{j=0}^{d-1}e^{itA_j}\) in increasing order. For \(m=qR+d,\ 0\le d<R\),
\[
 U(t)^m=W_R(t)^q W_d(t)M^m,\qquad
 V(t)^m=e^{im t B/R}M^m .
\]
If \(m\le C N\), where C bounds the support of \(\varphi\) plus 1, then both factors to the left of \(M^m\) have norm at most \(e^{(6/5)m|t|}\). In the full R-block the constant and linear terms of \(W_R\) and \(e^{itB}\) agree. All higher terms are bounded by their exponential series. In the residual d-block use the same series starting at first order. Telescoping gives
\[
 \|W_R(t)^q W_d(t)-e^{im t B/R}\|_{\mathcal W}
 \le C_1 e^{C_1 m|t|}\bigl(qR^2|t|^2+d|t|\bigr)
 =O_{\beta,C}(R/N).
 \tag{B3}
\]
The bound before the last equality is valid also at \(q=0\) since then \(m=d\). It does not claim \(\|M^m\|_{\mathcal W}\) is bounded.

For \(R\nmid m\), let \(g_m=\gcd(N,a_m-1,b_m)\) where \(S^m=\left(\begin{smallmatrix}a_m&2b_m\\b_m&a_m\end{smallmatrix}\right)\). The C11 bound and the odd proper-divisor argument of Z10 give
\[
 \left|\operatorname{tr}(T(u)M^m)\right|\le g_m/N,\qquad
          g_m\le 2 h_{\gcd(m,R)}=O(N^{1/3}).
\]
Indeed \(S^m=S^R=I\bmod g_m\) implies the same at their period gcd, at most \(R/3\). The odd Pell identity there gives the bound. Applying C11 linearly to (B3) gives
\[
 |\operatorname{tr}U^m|+|\operatorname{tr}V^m|\ll_{\beta,C}g_m/N,\quad
 |\operatorname{tr}U^m-\operatorname{tr}V^m|\ll_{\beta,C}R g_m/N^2 .
\]
Thus the total nonmultiple error in the **first scaled difference** of (B1) is
\[
 O_{\beta,\varphi}\!\left(
       R N^2\frac RN N\,\frac{R N^{2/3}}{N^3}\right)
        =O_{\beta,\varphi}(R^3 N^{-1/3}).
 \tag{B4}
\]
This is smaller than every inverse power of R. For multiples \(m=qR\), \(|\operatorname{tr}V^m|=|\operatorname{tr}e^{iqtB}|\) exactly. The H5 comparison and \(|\operatorname{tr}e^{iqtB}|^2=1+O_{\beta,C}(R^{-1})\) therefore give the first line of (B1) by the mesh-\(R/N\) Riemann sum, whose error for a bounded-variation test is \(O_{\varphi,C}(R/N)\). No precision at this level is claimed for the nonmultiple energies separately.

## C. Removing the comparator by reflection of the residual clock

At multiples the modulus of the V-trace is exactly even. On every nonmultiple \(m=qR+d\), \(1\le d<R\), let \(m'=qR+R-d\). This involution preserves the full residual block, \(g_{m'}=g_m\), and
\[
 M^{m'}=\rho^{2q+1}(M^m)^* .
\]
Consequently by adjunction and cyclicity of the trace
\[
 |\operatorname{tr} e^{im t B/R} M^m|
        =|\operatorname{tr} e^{-im t B/R} M^{m'}| .
\]
Changing m to \(m'\) in this last exponential costs \(O_{\beta,C}(R/N)\) in \(\mathcal W\), since \(|m-m'|<R\) and \(\|B/R\|_{\mathcal W}\le6/5\). The C11 estimate once more bounds the resulting scaled squared-trace error by (B4). Here \(g_{m'}=g_m\) follows because \(S^{m'}=S^{-m}\bmod N\) and multiplying by a unimodular matrix does not change the common divisor of the entries relative to N.

After this pairing, the only remaining price is replacing \(\varphi(m/N)\) by \(\varphi(m'/N)\). Extend the weight by zero outside its compact support. Its variation summed over these pairs is bounded by
\[
 \sum_{q\ge0}\sum_{d=1}^{R-1}
        |\varphi((qR+d)/N)-\varphi((qR+R-d)/N)|
                       \le R\,\mathrm{Var}(\varphi).
\]
This includes either partial endpoint block and permits jumps, including the raw indicator. Each squared trace on these nonmultiples is \(O_{\beta,C}(N^{-4/3})\). Thus the scaled variation error is at most \(O_{\beta,\varphi}(R^3 N^{-1/3})\) yet again. We have proved that the entire scaled odd response of V is negligible. Subtract the two versions of the first line of (B1) at \(\beta\) and \(-\beta\). The \(\mathcal D\) contributions cancel and the second line, hence (B2), follows.

## D. Extension to growing kicks within the central range

If \(1\le|\beta|=o(\sqrt R)\), the same argument gives
\[
 \frac{R N^2}{\beta^3}[\mathcal E_R(U(\beta/N);\varphi)
                       -\mathcal E_R(U(-\beta/N);\varphi)]
      =-4\alpha J_2(\varphi)+O_\varphi((1+\beta^2)/R)+o(R^{-A})
 \tag{B5}
\]
for every fixed A, where the final term comes from the nonmultiples. In fact (B3)–(B4) and §C now cost at most \(C_\varphi e^{C_\varphi|\beta|}(1+\beta^2)R^3 N^{-1/3}=o(R^{-A})\). On multiples use (H4) for \(q'=\infty\) and opposite signs of x, **subtracting before estimating**: the entire even-in-x part cancels. For \(x=q\beta/N\) this gives the log modulus difference \(r^2\beta^3(-2\alpha+O_\varphi((1+\beta^2)/R))/(RN^2)\). Both squared normalized traces are \(1+O_\varphi(\beta^2/R)\) by Z2. The exponential difference inequality, or the mean value theorem, gives (B5). No such relative uniformity as \(\beta\) tends arbitrarily fast to zero is asserted.

**Scope.** These are all-clock asymptotics of differences at a moving, weak quantum kick. Formula (B2) compares actual positive and negative kicks, not two powers of a fixed unitary. It neither predicts the size of \(\Delta\) at \(\tau=10^{-80}\) nor resolves the full signed core of BGS.
