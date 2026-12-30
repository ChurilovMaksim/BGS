# Explicit Sine₂ Blaschke Fourier profile, full Schur reference shape, and the remaining native clock band

**Setting and main results.** Keep the actual $U_N$, $\tau=10^{-80}$, and the single-origin microscopic problem exactly as stated in the preceding single-radius criterion `native_single_radius_blaschke_fourier_full_weak_criterion_and_schur_shape.md` (SHA-256 `e2d92edeb8109765ce5e48a3cfab8a19f19e52704edc99bf9d0821bcfc065ac9`, independently reviewed). Fix $a>0$, set $r=e^{-a/N}$, and write $B_N(z)=D_r^*(z)/D_r(z)=\sum_{k\ge0}\beta_k z^k$ for the genuine finite inner function of that actual spectrum. Define $\mu_{N,a}=\sum_{k\ge0}|\beta_k|^2\delta_{k/N}$. Then the ordinary reference probability determined by the weak Sine₂ process in that criterion has the **explicit closed law**
\[
 \boxed{\quad \mu_{\mathrm{Sine}_2,a}=e^{-2a}\delta_0+
    a\big(e^{-2a|y-1|}-e^{-2a(y+1)}\big)\mathbf1_{y>0}\,dy .\quad}         \tag{1}
\]
Consequently a necessary condition for weak Sine₂ on the actual native spectra, without factorial UI, is exactly $\mu_{N,a}\Rightarrow$ (1). In particular there can be **no additional positive Fourier mass accumulating at zero** besides the exact $|\beta_0|^2=e^{-2a}$ (in the iterated small positive window sense). For every fixed $0<x\le1$ the limiting mass of $1\le k\le xN$ is
\[
 e^{-2a}\big(\cosh(2ax)-1\big),                                           \tag{2}
\]
and the same cumulative mass, for $x\ge1$, is $1-e^{-2a}-\tfrac12(1-e^{-4a})e^{-2a(x-1)}$. This is a concrete positive unmarked target rather than an unspecified probability of a nonlinear field. Pair energy convergence additionally requires second moment UI as explained in the preceding criterion. The ordinary law (1) alone is not claimed to imply the entire point-process law.

The full auxiliary Schur density (7) of that criterion is therefore explicit under weak Sine₂:
\[
 g_a(x)=\begin{cases}
 1-e^{-2a}\cosh(2ax),&0\le x\le1,\\
 \frac12(1-e^{-4a})e^{-2a(x-1)},&x\ge1.
 \end{cases}                                                            \tag{3}
\]
It is continuous and integrates to 1. Put $p_a=(1-e^{-4a})/(4a)\in(0,1)$, and define $V_a$ as the unique CDF quantile for the density (3). Its CDF is
\[
 G_a(x)=\begin{cases}x-e^{-2a}\sinh(2ax)/(2a),&0\le x\le1,\\
                   1-p_a e^{-2a(x-1)},&x\ge1.
         \end{cases}                                                     \tag{4}
\]
The actual normalized auxiliary full Young shape under weak Sine₂ thus converges in probability, uniformly over compact interior row fractions $p\in(0,1)$, to
\[
 \mathcal Y_a(p)=V_a(1-p)-1+p
   =\begin{cases}
      p+(2a)^{-1}\log(p_a/p),&0<p\le p_a,\\
      e^{-2a}\sinh(2aV_a(1-p))/(2a),&p_a\le p<1.
     \end{cases}                                                        \tag{5}
\]
There is no assertion of the convergence of the area or the extremal top row from weak convergence alone. No finite actual native $\beta_k$ is evaluated by replacing it with a Haar average.

**Actual finite-band reduction.** For every fixed finite list of signed fractional probes and every fixed bounded range of relative times $t$ in the preceding criterion, the actual characteristic functions have the following native uniform properties:

1. Their probabilities on Fourier degrees scaled by $N$ are uniformly tight and satisfy a universal tail bound $\mu_{N,a,s,\gamma}(\{|y|>M\})\le C\min(1,\sum_j|\gamma_{j,N}|/M)$, $M>0$, hence all absolute moments of orders $0<\alpha<1$ are uniformly bounded. For the ordinary nonfractional probe mean one remains exact.
2. All original clocks $1\le m\le c\log N$ can be deleted (in the **phase increment** defining the scalar characteristic function) at uniform $o(1)$ cost for a fixed sufficiently small $c>0$. Thus the literal level-one dimension echo and its entire secular explosion/condensation hierarchy at double-logarithmic clocks give no discrepancy here by themselves.
3. For any $M\ge1$, the complete phase increment can be replaced by one using a fixed smooth cutoff in $|m|/N$ supported in $[0,M+1]$ and equal to one on $[0,M]$, with common-origin mean absolute error at most $C_a(1+|t|)e^{-aM}\sum_j|\gamma_{j,N}|$ (constants may depend on the chosen smooth transition). The same is then an absolute error in its characteristic function. This uses only the exact unit intensity, not an unproved bound on the high-clock form factor. In particular proving (4) of the preceding criterion reduces to evaluating a family of bounded oscillatory functions of **actual trace coefficients in the remaining Heisenberg band**, with arbitrarily small fixed-band tail and vanishing prefix error, rather than an uncontrolled signed sector normalization. That evaluation is still open; the present theorem does not prove or refute BGS or give $J_2$.

## 1. Exact finite reference coefficients from ordinary hook characters

For an arbitrary finite unitary $U$ (now the integration variable of Haar, not the actual $U_N$), put $D(z)=\det(I-zU)=\sum_{j=0}^N(-1)^je_j(U)z^j$. The genuine Blaschke product obeys by self-inversive symmetry
\[
 B_N(z)=\overline{[z^N]D(z)}r^N \frac{D(z/r)}{D(rz)}.
\]
Use the actual formal ratio $D(uT)/D(u)$, whose positive degree coefficient is
\[
 [u^m]\frac{D(uT)}{D(u)}=(1-T)\sum_{j=0}^{\min(m-1,N-1)}(-T)^j s_{(m-j,1^j)}(U),\quad m\ge1.          \tag{6}
\]
For clarity $D(u)^{-1}=\sum_{k\ge0}h_k(U)u^k$. Before division by $1-T$ the coefficient is $\sum_{j=0}^{\min(m,N)}(-T)^je_j h_{m-j}$. Its value at $T=1$ is zero for $m>0$. The coefficient of $T^j$ after division is the prefix $\sum_{k=0}^j(-1)^k e_k h_{m-k}=(-1)^j s_{(m-j,1^j)}$ for $j<m$, by the elementary hook Jacobi–Trudi identity; for $j\ge N$ it is also zero by the total cancellation. This proves (6) with no extra truncation at clock $m=N$. The identity is already used in `native_lower_secular_channel_exact_rational_characters_and_cue_hs_scale.md` §1 (signed hook coefficients $G_{p,r}$); the new step here is to evaluate the full ordinary Blaschke Fourier probability through it.

Now set $u=rz$ and $T=r^{-2}$ in (6). The common scalar multiplier of the product has modulus $r^N$ regardless of Haar determinant phase. The hooks in (6) for fixed $m$ are distinct irreducible characters of $U(N)$, with the length limits exactly those in the sum. Schur orthogonality makes their cross terms vanish under Haar. For each $m\ge1$ this gives
\[
 \begin{split}
 \mathbb E_{\rm Haar}|\beta_0|^2 &=r^{2N},\\
 \mathbb E_{\rm Haar}|\beta_m|^2
    &=r^{2N+2m}(1-r^{-2})^2\sum_{j=0}^{\min(m-1,N-1)}r^{-4j}\\
    &=r^{2N+2m}\,\frac{1-r^2}{1+r^2}\big(r^{-4\min(m,N)}-1\big).            \tag{7}
 \end{split}
\]
The last equality uses the entire finite geometric series and holds even for $m=1$. Classical character orthogonality is as in Bump–Gamburd CMP 265 (2006), DOI [10.1007/s00220-006-1503-1](https://doi.org/10.1007/s00220-006-1503-1), [arXiv:math-ph/0502043v1](https://arxiv.org/pdf/math-ph/0502043v1) §2.2 Prop. 2 (17), p.6; the maintained hook source supplies the finite identity in (6). No novelty is claimed on either ingredient.

Put $r=e^{-a/N}$. Since $N(1-r^2)/(1+r^2)\to a$, for $m/N\to y>0$ the product $N\mathbb E|\beta_m|^2$ in (7) tends to the density in (1). This product is uniformly bounded on compact $y$ intervals and by $C_a e^{-2ay}$ for all $y\ge1$; the atom at zero is exactly $e^{-2a}$. Riemann summation thus gives weak probability convergence of the fully averaged Fourier measures to (1). The density integrates to $1-e^{-2a}$, a direct check on all missing-mass factors. Independently the Haar CUE microscopic point process tends to Sine₂, by its scaled determinantal kernel with $N$ consecutive Fourier modes. The proof of (12) and its passage to the weak point-process limit in the preceding criterion uses only expected intensity one and convergence of the common-origin point-process law. Those same facts hold after Haar averaging: rotating by the uniform origin preserves Haar law and its intensity is one. Hence the Fourier probability just computed must be the specified Sine₂ reference measure. This proves (1) with no assumption that native spectra are Haar, and uniqueness of characteristic functions suffices to identify it.

Integrating the density on $(0,x]$ for $x\le1$ gives $e^{-2a}(\cosh(2ax)-1)$; for larger $x$ use the explicit exponential tail. Weak convergence of native $\mu_{N,a}$ under weak Sine₂ comes from the preceding criterion, and subtracting the exactly matching $k=0$ atom proves (2) and the absence of an extra atom in the iterated small positive windows. The survival function of (1) equals (3) for $x\ge0$, with $g_a(0)=1-e^{-2a}$. Integrate it to obtain (4); this gives its normalization directly. Formula (5) is precisely the quantile formula from the preceding shape theorem, solving the exponential part of (4) explicitly and using the first branch of (4) on the other range. The junction agrees because $V_a(1-p_a)=1$. All assertions about native shape remain conditional on weak Sine₂. The mean-one and variance in (1), either by direct integration or the previous variance theorem, are respectively $1$ and $(1-e^{-2a})/(2a^2)$.

## 2. A native first-order bound for every rounded fractional probe

For the actual function of (2) in the preceding single-width criterion, denote its scaled Fourier probability's characteristic function by $\Phi_N(t)$. The exact identity (12) there and stationarity of $\Xi_N$ give for every $t,t'$,
\[
 |\Phi_N(t)-\Phi_N(t')|\le 2\pi |t-t'|\sum_j|\gamma_{j,N}|,                 \tag{8}
\]
since the Cauchy-smoothed density is nonnegative of mean one at each evaluation point. This is a fully native estimate for arbitrary weights of either sign and actual rounded phase lifts, without any second moment. To obtain the tail bound integrate $1-\Re\Phi_N(t)$ over $[-1/M,1/M]$ with normalized uniform weight: its value is
\[
 \int\left(1-\frac{\sin(2\pi y/M)}{2\pi y/M}\right)\mu_{N,a,s,\gamma}(dy).
\]
On $|y|>M$ the bracket is at least $1-1/(2\pi)>0$. On the other hand (8) bounds the integrated value by $\pi M^{-1}\sum_j|\gamma_{j,N}|$. This proves the claimed tightness and tail rate. The absolute fractional moment bound follows by integrating the tail via $\mathbb E|Y|^\alpha=\int_0^\infty\alpha M^{\alpha-1}\mathbb P(|Y|>M)dM$; for any bounded coefficient list and $\alpha<1$ the integral is finite uniformly. This simple estimate does not give the second moment (5) of the ordinary measure or its actual limit.

## 3. Exact microscopic phase increment and controlled finite clock cutoff

For the unmarked actual $U_N$, the normalized trace logarithm, valid on $|z|<1$, gives at boundary point $e(x)$
\[
 \phi_N(x)=Nx+\frac{1}{\pi}\Im\sum_{m\ge1}\frac{r^m p_m e(mx)}m 
\]
up to an irrelevant integer; the series converges absolutely for each fixed $N,r<1$. Set $W_m(t,s)=e(ms/N)(e(mt/N)-1)$. The exact increment in (12) of the preceding proof can be written as
\[
 I_N(x,t)=t\sum_j\gamma_{j,N}+
    \frac1\pi\Im\sum_{m\ge1}\frac{r^m p_m e(mx)}m\sum_j\gamma_{j,N}W_m(t,s_j).    \tag{9}
\]
Then $\Phi_N(t)=\int_0^1 e(I_N(x,t))dx$. No large sign cancellation is assumed in this expression; $|e(I)|=1$. The short prefix $m\le\lfloor c\log N\rfloor$ of the second term is bounded in absolute value, uniformly in $x$ and all shifts, by
\[
 \frac{2|t|}{N}\sum_j|\gamma_{j,N}|\sum_{m\le c\log N}|p_m|
        \le C_{t,\gamma}\,N^{-1+c\log a_*},                              \tag{10}
\]
where $1<a_*<\sqrt\lambda$ comes from the actual TRACE-113 uniform trace bound $|p_m|\le C a_*^m$. Take any fixed $c<1/\log a_*$; the bound vanishes, and certainly deletes all double-log clocks of the dimension echoes. This is a deterministic supremum correction even on the selected high-amplitude echo set. The short influence cannot be resurrected by characteristic-function growth, since the elementary exponential difference is Lipschitz. It is an actual direct evaluation of the complete short band, not a proof of long-band behavior.

For the upper cutoff let $\psi_M$ be an even $C^2$ cutoff equal to one on $[-M,M]$, zero outside $[-M-1,M+1]$, with a fixed translated transition and uniformly bounded first two derivatives. Define $c_{a,M}$ by Fourier transform $e^{-a|\xi|}\psi_M(\xi)$ (here $\xi$ continuous). The omitted transform $v_M=e^{-a|\xi|}(1-\psi_M)$ is zero near zero and continuously differentiable with integrable second derivative. Differentiating on $\xi>0$, mirroring on $\xi<0$, and using the fixed transition gives $\|v_M\|_1+\|v_M''\|_1\le C_a e^{-aM}$. Fourier inversion and twice integration by parts imply
\[
 |c_a(y)-c_{a,M}(y)|\le C_a e^{-aM}\min(1,|y|^{-2}),\qquad
 \|c_a-c_{a,M}\|_1\le C'_a e^{-aM}.                                       \tag{11}
\]
Everything is integrable; no finite-spectrum trace-energy estimate has been used. With one common uniform origin, the expected absolute difference between the two smoothed microscopic densities, integrated in any oriented interval of length $|t|$, is at most $C'_a|t|e^{-aM}$ by exact intensity one and Fubini, despite the replacement kernel not being positive. Periodization of the replacement kernel has finite Fourier series by its compact Fourier support, just as in (11) of the preceding source: each mode of the physical density at unfolded time $v$ is now multiplied by $\psi_M(m/N)$. Consequently the integral defining the phase increment in (9) is exactly truncated with these multipliers; there is no alias or untracked low-frequency term since $\psi_M(0)=1$. The summed weighted phase error and the corresponding characteristic error are bounded by a constant times $|t|e^{-aM}\sum_j|\gamma_{j,N}|$. This proves the finite-band reduction including the two operations with their distinct order of limits (first $N\to\infty$ at fixed $M$, then $M\to\infty$). The rounding and cutoff estimates hold uniformly for bounded $t$, shifts and weights.

In summary, the ordinary reference profile (1) and the fractional full-law criterion give explicit positive tests of the actual determinant. All known pressure-prefix and dimension-coherent echoes are removed at negligible cost by (10), and the remote Fourier tail by (11) without any UI or absolute signed-periodic-orbit control. The unresolved central band is $c\log N<m\le(M+1)N$, particularly $m\asymp N$. Showing that its bounded characteristic functionals tend to the Sine₂ values in (3) of the preceding proof, or that its ordinary positive Fourier profile tends to (1) **and** has the required second moment UI, would be genuine progress on the full weak law or the signed canonical pair test respectively. No such estimate follows merely from the classical symmetries, short-clock growth, or prior partial signed-sector deletions. The exact coefficient formula (7) is a Haar calibration only. This packet isolates what is still missing, rather than identifying a comparator with the native result.
