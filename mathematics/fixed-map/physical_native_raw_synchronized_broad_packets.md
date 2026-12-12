# Beyond square-root Fourier width: the true broad packets are below the raw form-factor scale

Registry: **BGS-TRACE-664**. Independently checked internally; no external refereeing.

12 December 2026. Working proof for independent audit. Inputs R = **raw_synchronized_analytic**, W = **exact_wiener_sector_harmonics**, A = **actual_phase_encounter_array**, P = **raw_synchronized_poisson_packets**, X = **raw_displaced_saddle**, O = **raw_macroscopic_chord**, together with their cited generating-function and comb inputs. The argument uses the **real** displaced action and the weighted Fourier bounds, not a uniform Taylor expansion of the unshifted insertion when \(h|n|^2\) is large.

Use the original literal fixed kick \(10^{-80}\), odd \(N\to\infty\), and a fixed compact positive Heisenberg band \(m\asymp N\). All traces are unnormalized. The estimates are on the **physical zero-character rooted sums**. Auxiliary characters are used only to bound sums with Fourier coefficients. The comparison below is at \(o(N)\) in the raw pair statistic. It does not evaluate that statistic.

## B1. Statements

There are fixed \(0<\delta<a<1/16\) for which the following hold. Use
\[
 R_N=\lfloor N^{1/2+\delta}\rfloor,\quad
 \mathcal B_N=\{n\in\mathbb Z^2:\ |n|_\infty\le R_N\},\quad
 M=(2R_N+1)^2,\qquad
 q_R(v)=M^{-1}\sum_{n\in\mathcal B_N}e(n\cdot v),
 \quad e(u)=e^{2\pi i u}.
\]
Write R for \(R_N\) in formulas with frequencies. The zero mode is included. For independent uniform dates \(j_i\in\mathbb Z/m\) and independent uniform labels \(n_i\in\mathcal B_N\), all independent with replacement, define
\[
 I_k^R=\mathbb E\left|
      \sum_{X\in Z_m}\beta(HX)
          e\Big(\sum_{i=1}^k n_i\cdot HL^{j_i}X\Big)\right|^2 .
\]
Use \(J_k^R\) for the corresponding Weyl trace squares as in P, with these labels, allowing any order at ties. Thus
\(I_0^R=J_0^R=|\operatorname{Tr}U^m|^2\).
Then
\[
 \boxed{\displaystyle
 0\le I_k^R\le(1+o(1))\,\frac{N^2}{M}\quad(1\le k\le N^a),\qquad
 0\le J_k^R\le \frac{N^2}{M}\quad(k\ge1).}                       \tag{B1}
\]
The first estimate also holds for **each** prescribed collection of dates cyclically spaced by at least \(N^{1/8}\), averaging only the first label while the other labels are fixed in the box. For arbitrary dates we use the independence in the displayed definition; we do not assume separated sampling. The quantum inequality follows directly by conditioning on all but one label and applying Weyl Parseval to the remaining unitary word. The physical inequality is the new step. It allows insertion of phase-space frequencies beyond the square-root scale without postulating that their uncorrected physical and Weyl phases are close.

Set
\[
 S_R(x,y)=\sum_{j=0}^{m-1}\big[1-q_R(F^jx-F^jy)\big],
 \qquad
 T_R(s)=\sum_{x,y}\beta(x)\overline{\beta(y)}
                                  \exp(-s S_R(x,y)/m),
\]
where x,y range independently over the original period-m roots. Then uniformly for \(0\le s\le N^\delta\),
\[
 \boxed{\displaystyle
 0\le T_R(s)-e^{-s}|\operatorname{Tr}U^m|^2
             \le (1+o(1))(1-e^{-s})\,\frac{N^2}{M}.}              \tag{B2}
\]
For instance at \(s=\delta\log N\) the positive weight \(\exp(s(1-S_R/m))\) ranges between \(N^{-\delta}\) and \(N^\delta\), and the corresponding physical signed sum is \( |\operatorname{Tr}U^m|^2+O(N^{1-\delta})\). At \(s=(1+2\delta)\log N\), the damped sum \(T_R(s)\) itself is \(O(N^{1-2\delta})\) without assuming any bound better than unitarity for the unmarked trace.

In particular for \(D=N^{\delta/2}\),
\[
 \boxed{\displaystyle
 \sum_{x,y}\beta(x)\overline{\beta(y)}
                 \int_0^D s\,e^{-s S_R(x,y)/m}\,ds
            =|\operatorname{Tr}U^m|^2+O(N^{1-\delta}).}           \tag{B3}
\]
The weight is \([1-(1+Dv)e^{-Dv}]/v^2\), \(v=S_R/m\), with value \(D^2/2=N^\delta/2\) at \(v=0\). The damping interval in the individual-date parameter is \([0,D/m]\), **not** \([0,1]\). More generally with any positive cutoff \(D\le N^\delta\) the leading coefficient in (B3) is \(1-(1+D)e^{-D}\), and the error is between zero and \((1+o(1))D^2 N^2/(2M)\). There is no assertion of a strong-damping floor at this N-dependent Fourier width. These are smooth comparison and cancellation statements, not hard restrictions on orbits nor a proof of a CUE prediction.

## B2. Multiple displacements and local control on the whole real line

Below \(L\), H and \(Z_m\) are as in O; use \(h=(2\pi N)^{-1}\), \(s_h=\sqrt h\), and \(J_0(q,p)=(-p,q)\). Denote cyclic distance by \(d(i,j)\). Write \(\mathcal A_m\) for the Wiener algebra of the finite group \(Z_m\) with the sum norm of its Fourier coefficients, and \(\mathcal A_\sigma\) for the full torus Fourier algebra with weight \((1+|l|_1)^\sigma\), where \(\sigma=1/100\). Restriction to \(Z_m\) and composition by a power of L cost at most one from \(\mathcal A_\sigma\) into \(\mathcal A_m\).

Use any integer array \(v_j\) of combined labels, one at each date, allowing zeros, and write \(t_j=v_j/N\). Let \(B_v(X)\) be the one-copy sector coefficient with \(W_{v_j}\) before the jth step. The exact identity with the common scalar in R6 is used throughout; finite linear combinations at each date are permitted. Write \(x_j=HL^jX\). We have
\[
 B_v(X)=\beta(HX)\,e\Big(\sum_j v_j\cdot x_j\Big)\,C_{\bf t}(X),
 \qquad
 C_{\bf t}=\exp(iS_{\bf t}/h)\,\mathcal R_{\bf t}.                \tag{B4}
\]
The rightmost ratio is defined also for real arrays \(\bf t\). The exact phase in this formula is generally large. The following bounds, including their independence of the number of dates, will be used:
\[
 \begin{split}
 \rho_j({\bf t})&=\sum_i2^{-d(i,j)}|t_i|,\qquad
 \|\mathcal R_{\bf t}^{\pm1}\|_{\mathcal A_m}
                     \le C\exp\big(C\sum_j |t_j|\big),\\
 S_{\bf t}(X)&=\sum_{j:t_j\ne0}s_j({\bf t},L^j X),\qquad
 \|s_j({\bf t},\cdot)\|_{\mathcal A_\sigma}
                     \le C |t_j|\rho_j({\bf t}),                 \tag{B5}\\
 \|s_j({\bf t})-s_j({\bf t}')\|_{\mathcal A_\sigma}
                     &\le C |t_j|\rho_j({\bf t}-{\bf t}')
                         \quad\text{if } t_j=t'_j .
 \end{split}
\]
Each \(s_j\) is real on the real torus for real displacements. Real displacements in these estimates may be arbitrarily large, with no N-dependent compactness assumption.

Here are details extending O2–O3. In local bare frames use a periodic family \(H_j^{\bf t}=\mathrm{id}+c_j^{\bf t}+u_j^{\bf t}\), satisfying
\[
     H_{j+1}^{\bf t}\circ L= F(H_j^{\bf t}+J_0t_j).
\]
Use lifts, and \(\mathscr L w=w_{j+1}\circ L-Lw_j\) in O5. Invert \(\mathscr L\) with forcing \(LJ_0t_j\) for the constants, then with nonlinear forcing \(f(\mathrm{id}+c_j^{\bf t}+u_j^{\bf t}+J_0t_j)\), \(f=F-L\), for the small functions. The inverse norm in O2 is \(<100\) also with date weight \(2^{d(i,j)}\) about any center i. The constant shifts are real and arbitrary; they cost one on Fourier coefficients. The imaginary parts for a complex continuation are bounded by fixing a small **uniform** polydisc radius for the imaginary parts of every \(t_j\), since the inverse has bounded unweighted norm. Thus the same strip bounds and contraction as O2 apply, yielding \(\|u_j^{\bf t}\|_{\mathcal A_\sigma}<10^{-30}\). Changing a single displacement at i and applying the weighted inverse to the difference equation costs \(C2^{-d(i,j)}|t_i-t'_i|\) in the local frame at j. Telescope over i, also on the indicated complex neighborhood. Consequently
\[
 \|(H_j^{\bf t}-H_j^{{\bf t}'})\|_{\mathcal A_\sigma}
                            \le C\rho_j({\bf t}-{\bf t}').        \tag{B6}
\]
The norm is taken on the periodic correction, constants included. The lift coding is bijective exactly as in O2 by the unique bounded correction on two-sided real sequences. The displaced stationary orbit in the original winding sector has pre-pulse positions \(H_j^{\bf t}(L^jX)\).

Use the edge generating functions
\(\mathcal S(Q,u-t_{j,p})+t_{j,q}(u-t_{j,p}/2)\).
R7 and the deformed contour re-centering of X3/O3 apply at all dates: the Hessian stays uniformly strictly negative on cyclic position variables, and real shifts at each fixed N,m only translate the regularizer in the Fresnel limit. The multipliers are integer Weyls, so the original winding sectors and the common R6 scalar apply. This proves (B4) with the action difference minus \(\sum_j t_j\cdot x_j\) as \(S_{\bf t}\). On a consistent lift its derivative with respect to a displacement \(t_j\), in direction w, is
\[
       w\cdot\big(H_j^{\bf t}(L^j X)-x_j+J_0 t_j/2\big)
\]
by the stationary action midpoint formula H6 of **raw_synchronized_displacement_response**, now without the \(2\pi\) in the displacement. Equivalently differentiate the displayed edge and use \(-\mathcal S_u=p_{\rm pre}+t_{j,q}\); the critical variables contribute no derivative. Integrate radially from zero to \(\bf t\). Since \(t_j\cdot J_0t_j=0\), the summands are precisely
\[
 s_j({\bf t},Y)=\int_0^1 t_j\cdot
                        (H_j^{\lambda{\bf t}}(Y)-H(Y))\,d\lambda .
\]
This is crucial: the action is charged only to **occupied dates**, not to every time in the exponentially decaying orbit tails. Equations (B6) and this expression give all phase bounds in (B5).

For the transverse trace ratio, the real translations and the small periodic functions at the new pre-step phase-space point \(H_j^{\bf t}+J_0t_j\) preserve all centered-kernel estimates of O3. In particular the kernels are uniformly within \(10^{-4}\) of the reference in ordinary trace-class Wiener norm for all sufficiently large N. By the same physical strip substitution, their differences in local frames are bounded by \(C\rho_j({\bf t}-{\bf t}')\). The ordinary Wiener graph contraction with factor \(<.172\) propagates this bound to the sections and hence to the logarithms of the leading scalars: for a change at one date i use the weighted maximum norm \(2^{d(i,j)}\), for which the contraction factor is at most twice as large, then telescope over i. Thus for the local logarithmic scalar differences \(g_j({\bf t})=\log\gamma_j^{\bf t}-\log\gamma_j^{\bf 0}\), with the fixed branch near the reference,
\[
 \|g_j({\bf t})-g_j({\bf t}')\|_{\mathcal A_0}
                      \le C\rho_j({\bf t}-{\bf t}'),\qquad
 \log\mathcal R_{\bf t}=\sum_j g_j({\bf t})\circ L^j
                                +O_{\mathcal A_m}(.22^m).         \tag{B7}
\]
Here the logarithm is defined by this sum and the small complementary logarithms of the two normalized traces, as in W4. This proves the first line of (B5); all bounds remain valid in a sufficiently small complex neighborhood of the real displacements, except that real-valuedness of \(s_j\) is asserted only on the real slice. These arguments use only bounds uniform in real translations of the phase-space base, even if the real constants \(c_j^{\bf t}\) themselves are large.

## B3. Global growth per label and relative separation

For \(v_j\) formed from \(m_j\) labels of length at most \(2R\) in sup norm, with \(k=\sum_jm_j\), we have
\[
       \|C_{\bf t}^{\pm1}\|_{\mathcal A_m}
                            \le (C N^{C\delta})^k\quad (k\ge1).  \tag{B8}
\]
All unspecified exponent constants C here and below can be bounded independently of sufficiently small \(\delta,a>0\). Indeed X4's real exponential bound implies
\(\|e^{iu}\|_{\mathcal A_0}\le(1+\|u\|_{\mathcal A_\sigma})^{C}\)
for real u, increasing C at norm \(\le1\) by the exponential series. Apply this in the local frame separately to \(s_j/h\). Its norm before exponentiation is bounded by
\(C N^{2\delta}m_j\sum_i2^{-d(i,j)}m_i\).
The sum over occupied j of logarithms of one plus these bounds is at most
\[
 k\log(1+C N^{2\delta})+
       \sum_j\log(1+m_j)+
       \sum_j\log(1+\textstyle\sum_i2^{-d(i,j)}m_i)
       \le k\log(1+C N^{2\delta})+C k .
\]
The log of the transverse bound costs only \(O(1+kR/N)\), proving (B8). In particular the **physical** amplitude with any such labels is bounded by \(N(CN^{C\delta})^k\): multiply its identity (B4) by the inverse ratio and use the all-character trace cap N for the inserted unitary word. Combining labels on the same date here is exact on the physical side; on the quantum side the Weyl product scalar may simply be fixed by using the single combined Weyl.

Let \(G=\lceil N^{1/8}\rceil\). Suppose \(k\le N^a,\ a<1/16\), and partition the labels into groups with supports on mutually separated dates of cyclic distance at least G **between** groups. Denote the restricted arrays by \(\bf t_U\). Then
\[
        C_{\bf t}=\Big(\prod_U C_{{\bf t}_U}\Big)
                       (1+O_{\mathcal A_m}(e^{-cG})).           \tag{B9}
\]
Indeed at an occupied date j the difference of its own phase term from the one in its group is bounded in (B5) by \(C|t_j|\sum_i |t_i|2^{-G}\). For the logarithmic scalars in (B7), at each j take a nearest occupied group; all others are at distance at least \(G/2\), so their total direct and indirect effect costs at most \(C2^{-G/2}\sum_i|t_i|\) there. If every displacement is zero (B9) is exact. Summing, multiplying the phase by \(1/h\), and including the at most \(k+1\) complementary logarithms gives \(O_{\mathcal A_m}(e^{-cG})\) in the **difference of exponents**. Exponentiate that difference, rather than charging a full Wiener norm to the principal phase at each date.

## B4. A near-unitary and near-orthogonal correcting family

At an isolated slot put \(\xi=n/\sqrt N\) and use X4's smooth truncated slope quadratic \(D_{y,J}\) for the **unshifted** map, \(J=\lfloor\zeta\log N\rfloor\) with a small fixed \(\zeta>0\). Define
\[
 f_n(y)=\exp[-i\pi D_{y,J}(\xi)]
       =\sum_l f_{n,l} e(l\cdot y),\qquad
 \widehat W_n=\sum_{|l|_\infty\le N^{1/8}}f_{n,l} W_{n+l}.       \tag{B10}
\]
The hat denotes the corrected operator, not a Fourier transform. On each comb fibre there is \(\mu>0\) such that uniformly
\[
 \begin{split}
      \|\widehat W_n\|_{\rm op}&\le1+O(N^{-\mu}),\\
      \sum_{n\in\mathcal B_N}
               |\operatorname{Tr}(Z\widehat W_n)|^2
               &\le (1+O(N^{-\mu}))N^2\|Z\|_{\rm op}^2 .        \tag{B11}
 \end{split}
\]
In addition let \(C_n(X)\) stand for (B4)'s ratio when n is the only insertion at date zero. The residual after applying the correcting family at a single slot is
\[
 D_n^{\rm corr}(X)=\sum_{|l|_\infty\le N^{1/8}}
                  f_{n,l} e(l\cdot HX) C_{n+l}(X).
\]
Use \(n=Ru\) for real \(u\in[-1,1]^2\), evaluating C by its smooth continuation (X6); no noninteger Weyl is needed. Then
\[
          \|D_n^{\rm corr}-1\|_{C^2_u(\mathcal A_m)}
                  +\|(D_n^{\rm corr})^{-1}-1\|_{C^2_u(\mathcal A_m)}
                         \le C N^{-\mu}.                       \tag{B12}
\]
Here the derivatives are in the scaled variable u. A different slot is obtained by a cyclic shift, isometric in \(\mathcal A_m\).

We justify the three estimates and the order of choices of small exponents. On a slightly enlarged u-box, X4's slope derivatives and the unit modulus of the phase give
\[
 \sup_u \max_{|\alpha|\le 2} |\partial_u^\alpha f_{Ru,l}|
       \le C N^{C(\zeta+\delta)} (1+|l|)^{-20}.                \tag{B13}
\]
Use twenty spatial derivatives and two u derivatives, with their finite exponential-in-J costs. First choose \(\zeta\) sufficiently small and then an upper bound on \(\delta\) so the power in (B13) is below \(1/32\). In particular all tails beyond the cutoff with up to four extra powers of \(|l|\) cost \(O(N^{-1})\).

For the first estimate of (B11) expand \(\widehat W_n^*\widehat W_n\). Without Weyl product phases and with the Fourier tails restored the coefficients at \(W_{l'-l}\) give exactly the identity by \(|f_n|=1\). Removing the tails costs \(O(N^{-1})\) by (B13), even with the full other sum. The cost of the phases is bounded by
\[
 C N^{-1}\sum_{l,l'} |f_{n,l} f_{n,l'}|
              (R(|l|+|l'|)+|l||l'|)=O(N^{-1/2+\delta+1/16}).
\]
For the second estimate use the Gram matrix in **normalized** Hilbert–Schmidt norm. Two frequencies \(n+l,n'+l'\) in (B10) coincide modulo N precisely when they coincide on the integer lattice, for all large N. Thus the Gram entry is
\[
         \sum_{n+l=n'+l'}\overline{f_{n,l}} f_{n',l'}
\]
with both cutoffs. Replace \(f_{n',l'}\) by \(f_{n,l'}\). The total change summed in absolute value over a row is at most \(C N^{1/16}/R\): use (B13) and \(|n-n'|\le |l|+|l'|\), with at most one \(n'\) per \(l,l'\). Restoring the omitted tails in this new expression costs \(O(N^{-1})\) in the row sum by the same counting. The resulting matrix is the identity by \(|f_n|=1\). Hermitian symmetry and the row bound prove a Bessel estimate with constant \(1+O(N^{-\mu})\), giving (B11) upon testing against \(Z^*\) and returning to unnormalized trace. This proof needs no globally controlled phase-space derivative of the true limiting slopes.

For (B12), the estimates (X8)–(X9), with the scaling \(\nu=s_h n=\xi/\sqrt{2\pi}\), give
\[
 \begin{split}
 \|C_n^{\pm1}\|_{C^2_u(\mathcal A_m)}
              &\le C N^{C\delta},\\
 \|C_n^{-1}-f_n(HX)\|_{C^2_u(\mathcal A_m)}
              &\le C N^{C\delta}(N^{-1/2}+2^{-J}),\\
 \|C_{n+l}-C_n\|_{C^2_u(\mathcal A_m)}
              &\le C N^{C\delta}N^{-1/2}|l|
                             \quad(|l|_\infty\le N^{1/8}).
 \end{split}                                                     \tag{B14}
\]
Indeed the last bound is the fundamental theorem along the real scaled segment with one extra derivative in (X8); every derivative in u costs at most an additional \(O(N^\delta)\). The constant exponent multiplying \(\delta\) does **not** depend on \(\zeta\): (X9) controls the truncated slopes in the pulled-back weighted algebra with no growing spatial derivative norm. Replace \(C_{n+l}\) in \(D_n^{\rm corr}\) by \(C_n\) and restore the tails. The errors are \(O(N^{-1/2+1/32+C\delta}+N^{-1+C\delta})\) using (B13), (B14), and the A4 cap \(\|e(l\cdot HX)\|_{\mathcal A_m}\le C(1+|l|)^2\). Crucially the remaining factor is the **whole** \(f_n(HX) C_n\), so its discrepancy from 1 costs only \(C N^{C\delta}(N^{-1/2}+2^{-J})\), not the spatial derivative loss \(N^{C\zeta}\). Choose the upper bound for \(\delta\) smaller, after \(\zeta\) is fixed, so all these powers are negative with a fixed margin \(\mu>0\). This proves (B12) by Neumann inversion, including derivatives. One can keep the same \(\mu>0\) when decreasing \(\delta\) further.

## B5. Arbitrary dates: only the nonisolated labels pay

Choose \(a<\min(1/16,\mu/2)\), to be fixed before the last decrease in \(\delta\). In a given list of \(1\le k\le N^a\) dates call an index isolated if its date has cyclic distance at least G from every other date; let b be the **number of labels**, with multiplicity, that are not isolated. A tie always makes both labels nonisolated. Use the corrected operator \(\widehat W_{n_i}\) at isolated slots and the original combined Weyl at each remaining occupied slot. Call the resulting sectors \(\widehat B(X)\), and let \(\mathbf t_{\rm bad}\) be the array containing just the nonisolated labels, grouped by date.

We claim for the physical amplitude \(\mathcal L\) in (B1) at these dates and labels that
\[
 \begin{split}
   \mathcal L
     &=\sum_X \widehat B(X) D(X)+O(N e^{-cG}),\\
   D&= C_{\mathbf t_{\rm bad}}^{-1}
             \prod_{i\ \mathrm{isolated}}
                   (D_{n_i}^{\rm corr}\circ L^{j_i})^{-1}.
 \end{split}                                                       \tag{B15}
\]
Indeed expand every corrected slot by (B10) and apply (B4) and (B9) to the shifted array. The unshifted physical carrier \(e(\sum_i n_i\cdot x_{j_i})\) is factored out. With (B9)'s error omitted the remaining expression is exactly \(D^{-1}\): each isolated slot gives the defining sum of \(D_{n_i}^{\rm corr}\), and the entire nonisolated array is a single group. This partition is allowed by the definition of isolation. In ordinary Wiener norm the error in the remaining factor is \(O(e^{-c'G})\). Indeed for the shifted labels \(|n_i+l|\le2R\); (B8) for all the groups, (B13) for the summation, and A4 for the factors \(e(l\cdot x_{j_i})\) cost at most \(\exp(Ck\log N)\), absorbed since \(k\le N^a\). Multiplication by D still leaves an exponentially small error by (B8) and (B12). Invert \(1+\text{error}\) in \(\mathcal A_m\) by the Neumann series. The all-character cap on the corrected sector sum is \(N(1+C N^{-\mu})^k\) by (B11) and R6, proving (B15) after possibly reducing c. **The exponentially small factor is not summed against the absolute orbit population.**

Regard the first label as the free variable \(n_1=Ru\), keeping all other labels fixed. Write \(\widehat D(\chi;u)\) for the finite character coefficients of D. We have
\[
 \sum_\chi\sup_{u\in[-1,1]^2}|\widehat D(\chi;u)|
   \le
 \begin{cases}
     1+O(k N^{-\mu}),& b=0,\\
     (C N^{C\delta})^b,& b>0 .
 \end{cases}                                                       \tag{B16}
\]
For b=0 use (B12) for the product minus one in \(C^2_u(\mathcal A_m)\). For b>0 only the nonisolated factor needs further checking. Its zeroth-order bound is (B8), equally valid for the real displacement. For derivatives when the first label is nonisolated, (B5) on a fixed complex enlargement of the u-box bounds \(S_{\mathbf t_{\rm bad}}/h\) in ordinary Wiener norm by \(C b^2 N^{2\delta}\) and \(\mathcal R_{\mathbf t_{\rm bad}}^{\pm1}\) by C since \(bR/N=o(1)\). The complex estimates concern the phase **before exponentiation** and the transverse trace quotient. Cauchy through order two and the product rule therefore cost at most \(C(1+b^2 N^{2\delta})^2\) in addition to (B8) on the real slice. This is absorbed into \((C N^{C\delta})^b\) for \(b\ge1\). Finally for any scalar coefficient the supremum on the u-box is bounded by a fixed constant times the sum of the integrals of the absolute values of that coefficient, its first derivatives and the mixed second derivative, by the one-dimensional fundamental theorem twice. Sum these inequalities over characters, applying them to \(D-1\) when b=0. This proves (B16). It is essential to control the sum **after** the supremum, not merely the supremum of the Wiener norm.

For each fixed character \(\chi\), the sum \(\sum_X\widehat B(X)\chi(X)\) is up to a scalar of modulus one the trace on a comb fibre by R6. By cyclically basing the trace at the first slot, its dependence on \(n_1\) is solely through the corrected operator \(\widehat W_{n_1}\) if isolated, or \(W_{n_1+n_{\rm rest}}\) if not, where \(n_{\rm rest}\) is the fixed sum at that slot excluding \(n_1\). All other operators have combined norm \(\le(1+C N^{-\mu})^k\). In the latter case the frequencies are distinct modulo N as \(n_1\) varies, so ordinary Weyl Parseval applies. In either case the \(\ell^2\) norm of these traces over \(n_1\) is at most \(N(1+O(kN^{-\mu}))\) by (B11). Triangle inequality over \(\chi\) in (B15), with (B16), gives
\[
 \frac1M\sum_{n_1\in\mathcal B_N} |\mathcal L|^2
 \le\frac{N^2}{M}
 \begin{cases}
    1+O(kN^{-\mu}),& b=0,\\
    (C N^{C\delta})^b,& b>0 .
 \end{cases}                                                       \tag{B17}
\]
This proves the stated result for prescribed separated dates and **arbitrary other labels in the box**.

For independent uniform dates draw a graph on the k indices by joining distances \(<G\). If b indices are nonisolated the graph contains a forest of at least \(\lceil b/2\rceil\) edges, by using spanning trees on the nonsingleton components. For any specified forest of q edges the probability that all are short is at most \(((2G+1)/m)^q\) by removing leaves. There are at most \(k^{2q}\) possible forests of q edges. Hence
\[
   \Pr(b\text{ nonisolated labels})\le
            (C k^2 G/m)^{\lceil b/2\rceil}\quad(b>0).
\]
The sum of these probabilities times \((C N^{C\delta})^b\) is \(o(1)\) uniformly for \(k\le N^a\) on taking \(\delta>0\) sufficiently small, since \(2a+1/8-1<0\). This proves (B1). The proof also permits any joint rule for the remaining labels that is independent of the free label conditional on the dates, as long as they stay in the box; positivity in the next section uses the original independent rule.

## B6. From packet bounds to genuine positive weights

By P2's multinomial argument, at each finite N
\[
                 T_R(s)=e^{-s}\sum_{k\ge0}\frac{s^k}{k!} I_k^R .
\]
All terms are nonnegative although \(q_R\) can be negative. To control the part beyond \(N^a\), (B8) gives \(I_k^R\le N^2 (C N^{C\delta})^k\) for **all** k, with constants enlarged after squaring. Finally take \(\delta>0\) so small that also \((C+1)\delta<a/2\), which is possible because \(\zeta,\mu,a\) were fixed before this last choice. Then for \(s\le N^\delta\) and \(k>N^a\),
\[
        \frac{s^k}{k!} I_k^R
             \le N^2 \min(1,s)\big(C e N^{(C+1)\delta}/k\big)^k.
\]
The sum is \(o((1-e^{-s})N^2/M)\) uniformly (zero when \(s=0\)). The remaining positive terms with \(k\ge1\) have total Poisson weight at most \(1-e^{-s}\). This proves (B2), and integrating against \(s\,ds\) proves (B3) and the general cutoff statement.

**Scope.** Only the physical sum contains no auxiliary operator; the correcting family is a proof device. No averaging of the physical operator, its coupling, boundary, or clock appears in (B2)–(B3). The Fourier distribution is part of an explicit positive pair weight. The estimate does not bound the unmarked term in that weight and should not be interpreted as a calculation of the full unweighted form factor.
