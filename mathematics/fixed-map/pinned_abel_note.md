# Signed Abel response of a linear toral quantization and finite checks at the physical pin

**Scope.** This note gives a dimension- and time-uniform *first variation at zero*, a short-period cancellation for the Abel observable, and separately certified finite comparisons at **the nonzero physical coupling**. None bounds the nonlinear remainder uniformly as odd dimensions tend to infinity at that coupling. It does not settle BGS-BGS-001, BGS-TRACE-005 or any universality limit. No claim of external priority or full Lean verification is made.

Use the raw Weyl operators and fixed symbol of [the model](fixed_map_resolvent_frontier.md). Write \(U_N(\tau)=\exp(iN\tau A_N)M_N\), \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), \(F_m(\tau)=|\operatorname{tr}_N U_N(\tau)^m|^2\), and \(L_N(\tau;s)=\sum_{m\ge1}e^{-2sm/N}F_m(\tau)\). The [interaction-picture note](interaction_phase_form_factor.md) supplies the raw Weyl cocycle, exact Egorov and the unperturbed trace kernel; this is not its independently randomized phase average. The [weighted Pell curvature paper](pell_weighted_curvature.md) already uses oddness and periodicity for a *smooth compactly supported* weight. The Abel cusp is treated directly below.

## All powers and odd dimensions at the linear base

Let \(S\in SL_2(\mathbb Z)\) be hyperbolic, and suppose \(M_NT(v)M_N^{-1}=T(Sv)\). Write \(A_N=\sum_{w\in\mathbb Z^2}c_w T(w)\), \(c_{-w}=\overline{c_w}\). One may take any finite symbol, or an absolutely summable symbol with \(\sum_{w\ne0}|c_w|\gcd(w_1,w_2)^2<\infty\). Write \(g(w)=\gcd(|w_1|,|w_2|)\). All modular statements below are modulo the odd dimension \(N\).

Define \(h_m=F'_m(0)/m\). For \(B=S^m\), \(\omega(u,v)=u_1v_2-u_2v_1\), and \(\bar c_a=\sum_{w\equiv a}c_w\), the exact signed formula is
\[
 h_m=-\frac2N\sum_{v\bmod N}\Re\bar c_{(I-B)v}\,
 \sin\!\left(\frac{2\pi}{N}[2^{-1}\omega(v,Bv)]_N\right).            \tag{1}
\]
Here the sum runs over the entire two-dimensional module. Indeed \(N^2 F_m=\operatorname{Tr}_{HS}(\operatorname{Ad} U_N)^m\). Differentiating and cyclically moving the insertion gives \(iNm\operatorname{Tr}_{HS}(\operatorname{ad}_{A_N}\operatorname{Ad}_{M_N}^m)\). In the normalized Weyl basis the diagonal commutator coefficient is \(\bar c_{v-Bv}(e_N(\omega(v,Bv)/2)-e_N(-\omega(v,Bv)/2))\). Pair \(v,-v\) to retain only the real coefficient. The scalar mode contributes zero, even when nonzero integer labels reduce to zero. On a given nonempty affine fibre the phase is constant, since \(\omega((I-B)v,k)=0\) for \(Bk=k\).

Let \(\kappa_S\) be the larger Smith-invariant ratio \(d_2/d_1\) of the two integer matrices \(S-I\) and \(S-S^{-1}\). Both are nonsingular by hyperbolicity. Then for **every** \(N\) odd and \(m\ge1\),
\[
 |F'_m(0)|\le \frac{2m\kappa_S}{N}\sum_{w\ne0}|\Re c_w|g(w)^2.       \tag{2}
\]
To see this, for odd exponents factor
\[
 S^{2k+1}-I=\left(1+\sum_{j=1}^k\operatorname{Tr} S^j\right)S^k(S-I).
\]
For even exponents, \(S^{2k}-I=b_k S^k(S-S^{-1})\), where \(b_0=0,b_1=1,b_{k+1}=(\operatorname{Tr}S)b_k-b_{k-1}\); both identities follow from the determinant-one Cayley–Hamilton relation. Thus for each power the Smith entries of \(I-B\) have ratio \(a\le\kappa_S\), and absolute values \(d,ad\). With \(g=\gcd(N,d)\) the kernel size is \(g\gcd(N,ad)\le a g^2\). If \(w\equiv(I-B)v\), both of its integer coordinates are divisible by \(g\). A nonzero integer label therefore contributes at most \(a g(w)^2\) terms in (1). This proves (2), and also explains why large unperturbed multiplicities cannot simply be assigned to every nonconstant mark.

For the literal \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), those invariant pairs are \((2,2)\) and \((4,8)\). Odd \(N\) makes the second ratio harmless: every kernel has size **exactly \(g^2\)**, so one can take \(\kappa_S=1\) in (2). The explicit constant \(C=2\sum_{w\ne0}|\Re c_w|g(w)^2=12306/125\). Its contributions before doubling are \(44.1\) from \((0,\pm7)\), \(0.1\) from \((0,\pm1)\), \(5\) from \((0,\pm6),(0,\pm8)\), and \(0.024\) from the \(w_1=\pm1\) modes. In particular at Heisenberg time \(m\asymp N\) the *normalized* form-factor derivative at the bare map is bounded; this does not assert such a bound at the physical pin.

## Abel cancellation at a short arithmetic period

Let \(r=\mathrm{ord}_N(S)\), put \(t=2s/N\), and let \(C\) be the coefficient on the right of (2) before \(m/N\). Then
\[
 |\partial_\tau L_N(0;s)|\le
 \min\left(\frac C N\frac{e^{-t}}{(1-e^{-t})^2},\,
                  \frac{C s r^3}{12N^2}\right).                       \tag{3}
\]
Indeed \(h_m\) is periodic and \(h_{-m}=-h_m\); the latter follows either by \(B\mapsto B^{-1}\) in (1), or by conjugating the single-insertion trace. Thus the residues 0 and, if present, \(r/2\) vanish. Geometric summation gives
\[
 \sum_{m\ge1}h_m e^{-tm}
 =\sum_{1\le j<r/2}h_j
   \frac{\sinh((r/2-j)t)}{\sinh(rt/2)}.
\]
The negative \(t\)-derivative is precisely \(\partial_\tau L_N(0;s)\); both differentiated series are absolutely convergent at each fixed \(N,s>0\). For \(x>0,0<a<1\), \(0< H_a(x)=\sinh(ax)/\sinh x\le1\). Since \(x\coth x\) is increasing and at least one,
\[
 0\le-H'_a(x)=H_a(x)(\coth x-a\coth(ax))\le\coth x-1/x\le x/3 .
\]
The last inequality is elementary: \((x^2+3)\sinh x-3x\cosh x\) vanishes at zero and has derivative \(x(x\cosh x-\sinh x)\ge0\). Put \(x=rt/2\), sum fewer than \(r/2\) terms using (2), and obtain (3). In particular the *starting derivative* of the full Abel statistic is \(O_s((\log N)^3/N^2)\) on short-period Pell sequences. This is not a control of its value at a fixed positive coupling.

## Finite physical coupling: two independent routes

For \(q=e^{-2s/N}\), \(K_j=\#\ker(I-S^j)\), the bare value and slope are the finite evaluations
\[
 L_N(0;s)=\sum_{j=1}^r\frac{q^j K_j}{N^2(1-q^r)},\qquad
 \partial_\tau L_N(0;s)=\sum_{j=1}^r q^j h_j
          \left(\frac{j}{1-q^r}+\frac{r q^r}{(1-q^r)^2}\right).
\]
Here \(K_j=|\mathrm{Tr}M_N^j|^2\) follows immediately by tracing the Weyl permutation. For all real physical couplings,
\[
 |L_N(\tau;s)-L_N(0;s)-\tau\partial_\tau L_N(0;s)|
 \le 2\tau^2N^2\|A_N\|^2\frac{q(1+q)}{(1-q)^3}.                    \tag{4}
\]
Leibniz and unitarity give \(|\partial_\tau^k\operatorname{tr}_N U^m|\le(mN\|A_N\|)^k\), hence \(|F''_m|\le4(mN\|A_N\|)^2\). Sum the Taylor remainder; the bound is \(O_s(\tau^2 N^5)\), not uniform at a nonzero pin. The row bound from the literal tridiagonal matrix gives \(\|A_N\|<2\).

For \(s=1\), the finite Haar mean is \(H_N=q(1-q^N)/(N^2(1-q)^2)\) from the finite ramp. At \(\tau_*=10^{-80}\), the certified change \(L_N(\tau_*;1)-L_N(0;1)\) has signs \(+,+,0,-,-,+,-\) for \(N=3,5,7,9,13,15,21\) respectively. The magnitude of the gap to **this finite-dimensional mean** shrinks at \(3,5,21\), grows at \(9,13,15\), and is exactly unchanged at \(7\) where the generator is scalar. Thus a monotone approach to the Haar mean under this physical kick cannot hold in every finite dimension. This is not evidence against a large-dimension limit.

The accompanying script uses exact modular counts, a Machin enclosure of \(\pi\), alternating exponential and sine series with rational outward rounding, and (4) for the nonzero pin. A separate 200-digit position-space matrix exponential/eigensolver evaluates the **entire** Abel sum using \(N^{-2}\sum_{a,b}\Re[z_{ab}/(1-z_{ab})]\), \(z_{ab}=q\lambda_a\bar\lambda_b\); the dense solve is a numerical cross-check, not an interval eigenvalue proof. The code reports the tiny differences rather than comparing two rounded bare values. It cannot certify the large-\(N\) physical asymptotic or replace an estimate for the signed nonlinear term.

### A second finite scale, without dense diagonalization

For the fixed cat, set \(g=\gcd(N,(I-S^j)_{11},(I-S^j)_{12},(I-S^j)_{21},(I-S^j)_{22})\). Then \((I-S^j)/g\) is invertible modulo \(N/g\) by the odd-modulus Smith factors above; a mark contributes iff both its coordinates are divisible by \(g\). Solve once modulo \(N/g\) by the adjugate, evaluate its common phase in (1), and weight by \(g^2\). The residue \(N/g=1\) has only the zero class and zero sine. Thus only the marked Fourier support and the cat period have to be traversed, not the \(N^2\)-point Weyl grid. The separate sparse replay compares exact histograms with full enumeration in small dimensions and uses rational outward bounds in the large ones.

At Pell index \(29\), \(N=63018038201\), the actual pinned change lies strictly between \(4.2880290\cdot10^{-100}\) and \(4.2880331\cdot10^{-100}\). At index \(31\), \(N=367296043199\), it lies strictly between \(-1.2763474\cdot10^{-101}\) and \(-1.0089597\cdot10^{-101}\). At \(r=33\), the first-order remainder test does not determine the sign. These are resolved or unresolved finite differences, not statistical samples or a sequence of numerical diagonalizations.
