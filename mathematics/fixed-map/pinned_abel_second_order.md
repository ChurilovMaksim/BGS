# A downhill interval for the full Abel statistic at the actual coupling

**Claim ID:** `BGS-TRACE-367`

**Result and boundary.** Let \(r\ge3\) be odd, \((1+\sqrt2)^r=h_r+v_r\sqrt2\), \(N=h_r\), and retain \(L_N(\tau;1)=\sum_{m\ge1}e^{-2m/N}|\operatorname{tr}_N U_N(\tau)^m|^2\) and the literal physical time \(\tau_*=10^{-80}\). At **each** of the 28 indices \(r=37,39,\ldots,91\),
\[
 L_N(\tau_*;1)-L_N(0;1)\le -\frac{\tau_*^2N^5}{6400r^2}.              \tag{1}
\]
At \(r=89\) the decrease exceeds 13; at \(r=91\), where \(N=34006142477945877445895155433144599\), it exceeds 85,807. This compares the physical kick to *its own bare cat*, not to a shrinking-coupling model or to a Haar realization. An absolute decrease this large need not give a small distance to Haar. The sufficient window is finite at fixed \(\tau_*\); there is no implication for the limit or higher correlations.

## Bare short-period structure

The inputs are the [literal model](fixed_map_resolvent_frontier.md), the [uniform first-variation bound](pinned_abel_note.md), and the algebraic block Hessian identity (7) of [TRACE-111](pell_weighted_curvature.md). The latter proof treats a compact smooth weight and a different Pell parameterization; its already-proved Hessian computation is an input, not a purported new identity. Here the Abel weight, the bounds on the full infinite sum, the one-sided physical Taylor comparison and the stated dimensions must be checked separately.

For \(1\le j<r\), put \(d=\gcd(j,r)\). Since \(S^r=I\pmod N\), Bézout gives \(\ker(S^j-I)=\ker(S^d-I)\) on \((\mathbb Z/N)^2\). For odd \(d\), \(S^d-I\) has both Smith entries \(2h_d\): it represents multiplication by \((h_d+v_d\sqrt2)^2-1\) and its entries have gcd \(2h_d\) and determinant of modulus \(4h_d^2\). The odd ratio \(r/d\) implies \(h_d\mid h_r\), by the binomial expansion of \((h_d+v_d\sqrt2)^{r/d}\). Thus the kernel has size \(g_j^2\), \(g_j=h_d\). Since the proper divisor \(d\le r/3\) and \(h_{3d}=4h_d^3+3h_d\), we have \(g_j\le N^{1/3}\). These facts do not assume primality of the modulus or the index.

Rotate \(M_N\) by a scalar so that \(M_N^r=I\). Let \(P_l\) be its eigenspace projectors for all \(r\)-th roots of unity, with ranks \(n_l\), and let \(Q=\sum_l Q_l,\ Q_l=P_l A_N P_l\). The bare Weyl trace gives \(|\mathrm{Tr}M_N^j|=g_j\), hence Fourier inversion gives \(n_l\ge N/r-N^{1/3}\). The same character sum on the kernel gives
\[
 |\mathrm{Tr}(T(w)M_N^j)|=g_j\,\mathbf1_{g_j\mid w_1,\ g_j\mid w_2}.
\]
Indeed conjugation by \(T(w)M_N^j\) permutes the Weyl basis with a character on its fixed set, the subgroup \((N/g_j)(\mathbb Z/N)^2\). Thus a nonconstant integer mode has trace modulus at most \(\gcd(|w_1|,|w_2|)\). For \(N>9\), \(\mathrm{Tr}A_N=0\); the literal Fourier coefficients satisfy \(\sum(|\Re c|+|\Im c|)=593/500\), and every mark has gcd at most 9. Consequently
\[
 \sum_l(\mathrm{Tr}Q_l)^2
 =r^{-1}\sum_{j=0}^{r-1}|\mathrm{Tr}(A_N M_N^j)|^2\le121.
\]

Averaging \(A_N\) on its Weyl orbits computes \(Q=r^{-1}\sum_{j<r}M_N^jA_NM_N^{-j}\). The marks \((0,\pm7)\) have coefficient \(9/20\) each and cannot lie on the same orbit for odd \(r\), since negation of a nonzero vector in an odd modulus has order two on its pair. The sum of \(|\Re c|+|\Im c|\) over all other marks is \(143/500\). In one peak orbit of length at most \(r\), the modulus of the assembled coefficient is therefore greater than \(4/25\). Orthogonality of Weyl operators yields \(\mathrm{Tr}Q^2\ge(16/625)N/r\). If
\[
 N\ge256r,\qquad N^2\ge8r^3,
\]
then all \(n_l\ge N/(2r)\), and the within-block velocity variance satisfies
\[
 V:=\sum_l[n_l\mathrm{Tr}Q_l^2-(\mathrm{Tr}Q_l)^2]
 \ge(8/625)(N/r)^2-121\ \ge\ (N/r)^2/100.                         \tag{2}
\]

## Negative Abel curvature with explicit constants

Set \(q=e^{-2/N}\), \(z=qe^{ix}\), \(H(x)=\Re[z(1+z)/(1-z)^3]\), \(J(x)=\Im[z/(1-z)^2]\). In a clock eigenbasis diagonalizing \(Q_l\) on each block, write \(\mu_a=Q_{aa}\), \(\lambda_a=e^{ix_a}\), and
\[
 i\beta_a=\sum_{\lambda_b\ne\lambda_a}|A_{ab}|^2
             \frac{\lambda_a+\lambda_b}{\lambda_a-\lambda_b}.
\]
The cited Hessian identity, by absolute convergence of the Abel series and its two finite-\(N\) differentiated series, is
\[
 L_N''(0;1)=-\sum_{ab}(\mu_a-\mu_b)^2H(x_a-x_b)
            +2\sum_a\beta_a\sum_b J(x_a-x_b).
\]
Here derivatives are in the **physical** \(\tau\), not in the matrix exponential time \(N\tau\); the factors of \(N\) cancel the normalization in this formula. The same-level part is precisely \(-2H(0)V\), and \(J(0)=0\). For \(N\ge4\), \(q\ge1/2\) and \(1-q\le2/N\), so \(H(0)\ge N^3/16\). Distinct clock phases satisfy \(|1-z|^2\ge4q\sin^2(\pi/r)\ge 1/r^2\), whence \(|H|\le2r^3\), \(|J|\le r^2\). Also \(|\mu_a|\le\|A_N\|<2\) and \(|\beta_a|\le(r/2)\|A_N\|^2\), since \(|\cot((x_a-x_b)/2)|\le r/2\). The magnitude of **all** terms outside \(-2H(0)V\) is therefore at most \(36N^2r^3\). If also \(N^3\ge57600 r^5\), (2) gives
\[
 L_N''(0;1)\le -N^5/(1600r^2).                                    \tag{3}
\]

## At positive coupling, without dropping the nonlinear remainder

From the [first-variation bound](pinned_abel_note.md), \(|L_N'(0;1)|\le9r^3/N^2\). For the third derivative at **all real couplings**, Leibniz and unitarity give \(|\partial_\tau^3 |\operatorname{tr}_N U_N^m|^2|\le(2mN\|A_N\|)^3\). Since \(1-q\ge1/N\) for \(N\ge2\), \(\sum_{m\ge1}m^3 q^m=q(1+4q+q^2)/(1-q)^4\le6N^4\), hence \(|L_N'''|\le384N^7\). For any real \(\tau>0\) satisfying
\[
 \tau N^7\ge115200r^5,\qquad 819200\tau N^2r^2\le1,                 \tag{4}
\]
combine these estimates:
\[
 L_N(\tau;1)-L_N(0;1)\le 9\tau r^3/N^2
 -\tau^2N^5/(3200r^2)+64\tau^3N^7
 \le-\tau^2N^5/(6400r^2).
\]
The two positive terms each cost at most \(\tau^2N^5/(12800r^2)\). Substituting \(10^{-80}\) into the stated inequalities and the integer recurrence \((h,v)\mapsto(h+2v,h+v)\) gives (1). Failure of a sufficient inequality outside the listed window is not a change of sign. In particular this method stops, and the mathematical fixed-positive-coupling asymptotic remains open.

## Quantitative loss and a separate shrinking-coupling asymptotic

Let \(D_N(\tau;s)=L_N(0;s)-L_N(\tau;s)\) (positive means a decrease). For every fixed compact \(K\subset(0,\infty)\), as the odd Pell index \(r\to\infty\), the following holds uniformly for \(s\in K\):
\[
 \frac{r^2D_N(\tau_N;s)}{\tau_N^2N^5}\;\longrightarrow\;
 \frac{\sigma^2}{4s^3},\qquad \sigma^2=\frac{1650797}{4000000},
 \quad
 \frac{r^5}{|\tau_N|N^7}\to0,\quad |\tau_N|N^2r^2\to0.             \tag{5}
\]
Both signs of \(\tau_N\) are allowed. This is a law for a **difference of two observables**, not a claim that either has a finite CUE limit and not a fixed-\(\tau\) theorem. In particular with \(\tau_N=N^{-2-\epsilon}\), \(0<\epsilon<1/2\), \(D_N(\tau_N;s)\to+\infty\), even though for every fixed \(T\), \(\max_{m\le TN}\|U_N(\tau_N)^m-M_N^m\|\le 2T|\tau_N|N^2\to0\). Per-time closeness cannot bound this uncentered sum on its absolute scale.

**Proof.** The already proved second moment in [FM-002](fixed_model_pell_crossover.md), with this same symbol and these same dimensions, gives \(r\operatorname{tr}_N Q^2=\sigma^2+O(1/r)\). Fourier inversion above bounds \(|n_l-N/r|\le N^{1/3}\). Consequently
\[
 \frac{r^2 V}{N^2}=\sigma^2+O(1/r+r/N^{2/3}+r^2/N^2).
\]
With \(q=e^{-2s/N}\), \(H(0)/N^3=q(1+q)/(N^3(1-q)^3)\to1/(4s^3)\) uniformly on \(K\). The same off-block estimates cost \(O_K(N^2r^3)\); the first and third derivatives are \(O_K(r^3/N^2)\) at zero and \(O_K(N^7)\) uniformly in real coupling respectively. After multiplication by \(r^2/(\tau_N^2 N^5)\), the error beyond \(H(0)V/N^5\) times \(r^2\) is therefore
\[
 O_K\left(\frac{r^5}{|\tau_N|N^7}+\frac{r^5}{N^3}
                         +|\tau_N|N^2r^2\right).
\]
This proves (5). The quoted second moment identifies its coefficient; no fixed positive coupling is hidden in this asymptotic.

The comparison is small on the relative scale. Multiples of \(r\) contribute exactly
\((e^{2sr/N}-1)^{-1}\) to \(L_N(0;s)\). For nonmultiples the normalized squared bare trace is at most \(N^{-4/3}\), so their full contribution is \(O_K(N^{-1/3})\). Consequently, uniformly on the same compact sets,
\[
 L_N(0;s)\sim \frac{N}{2sr},\qquad
 \frac{D_N(\tau_N;s)}{L_N(0;s)}
 \sim\frac{\sigma^2\tau_N^2N^4}{2s^2r}\longrightarrow0.
\]
Thus a diverging absolute decrease in this two-parameter regime does not make the statistic approach the Haar scale.


**Two-sided finite replay at the actual pin, \(s=1\).** Write \(a=r\max_{1\le j<r}g_j/N\) and \(v=r\operatorname{tr}_N Q^2\), exactly computable by finite Weyl-orbit assembly. (An orbit of length \(L\) and total complex coefficient \(c\) contributes \(r|c|^2/L\) to \(v\).) The normalized \(r^2V/N^2\) lies between \(v(1-a)-121r^2/N^2\) and \(v(1+a)\). Multiply this interval by \(H(0)/N^3\), shift by the signed first jet \(-L'_N(0;1)r^2/(\tau_*N^5)\), and enlarge in each direction by
\[
 18r^5/N^3+64\tau_*N^2r^2.
\]
This brackets the actual \(r^2D_N(\tau_*;1)/(\tau_*^2N^5)\). The separate rational replay uses (1) of the first-variation note for small periods and the bound (3) there for the remaining first jets. It resolves positive loss for **each** odd \(r=31,33,\ldots,95\); \(r=29\) gives gain, and \(r=97\) remains inconclusive by this enclosure. For example:
\[
 56{,}656{,}788 <D_{h_{91}}(10^{-80};1)<56{,}663{,}521,\qquad
 2.1762\times10^{15}<D_{h_{95}}(10^{-80};1)<2.5277\times10^{15}.
\]
At \(r=95\) this does **not** make the observable small: \(L_N(0;1)\ge (e^{2r/N}-1)^{-1}\ge N/(4r)\), from the bare clock returns and \(2r/N<1\). Hence \(L_{h_{95}}(10^{-80};1)>3\times10^{33}\). That gap is finite and is not new evidence against an asymptotic merely because the dimension is large. The stronger two-sided bounds are rational computation plus the displayed analytic inequalities; the Lean file checks the coarser 28 sufficient budgets and their two endpoints only.
