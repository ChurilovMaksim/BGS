# Exact Pell dephaser for fixed rare clocks and a positive connected sign on a synchronized late ray

**BGS-TRACE-1061.**

Use the original pinned zero-character \(U=e^{iN\tau A}M\), \(N=41^n\), \(\tau=10^{-80}\), and \(T=5N/41\). All matrices, including their Floquet commutant projectors, are those of this fixed gate; no coupling, boundary, or comparison quantization is varied. Write \(A_d=U^d A U^{-d}\) and \(c_d=\operatorname{tr}_N(A A_d)\). Traces and HS norms with subscript N are normalized. The only arithmetic input here is exact projective independence of the *actual* simple eigenvalues, TRACE-1005. In particular late Cesàro averaging over \(k\) along \(kT\), or any nontrivial integer subprogression thereof, has projective Haar law, because multiplication by a fixed nonzero integer (for each fixed N) preserves the absence of a multiplicative relation among the eigenvalue ratios. We use this as an exact infinite-time fact, never as a uniform convergence rate.

## 1. A genuine late auxiliary dephaser, without moving the rare physical clock

For every integer \(r\), set \(B(r)=A U^r A\) in the actual Floquet eigenbasis, and use the exact rectangle
\[
 R(d,r)=\operatorname{tr}_N(A_0A_dA_{r+d}A_r).
\]
Expanding the four indices and grouping the opposite vertices yields
\[
 R(d,r)=\frac1N\sum_{b,e}|B(r)_{be}|^2 e^{id(\theta_b-\theta_e)}. \tag{1}
\]
Indeed the phase on the original quadrilateral \(a,b,c,e\) is \(d(\theta_b-\theta_e)+r(\theta_c-\theta_a)\), and the sums over \(a,c\) are the conjugate pair \((A U^{-r} A)_{eb}\), \((A U^r A)_{be}\). Thus the average in only the auxiliary variable \(d=kT+d_0\) is exactly
\[
 \mathbb E_k R(kT+d_0,r)=p_A(r)=N^{-1}\sum_b |B(r)_{bb}|^2
\]
for the chosen fixed \(r\) (allowed to depend on \(N\)), even at a rare exact Pell clock \(r=jT\). By absence of exact equal ordered gaps, its variance is exactly \(N^{-2}\sum_{b\ne e}|B(r)_{be}|^4\), which is \(O_\tau(N^{-1})\) uniformly in *all* r. There is a stronger concentration. Under the projective Haar law, (1) is the same as the function of N independent unit phases, invariant under their common rotation. Changing one phase in (1) changes its value by at most
\[
 \frac2N\left(\sum_e|B(r)_{be}|^2+\sum_a|B(r)_{ab}|^2\right)
                    \le \frac{4\|A\|^4}{N}.
\]
The bounded differences inequality applied to real and imaginary parts gives the exact late density estimate
\[
 \mathbb P_k\!\left(
  |R(kT+d_0,r)-p_A(r)|>\epsilon\right)\le4e^{-c_\tau N\epsilon^2}. \tag{2}
\]
Equivalently this bounds the upper natural density in k of the indicated event; continuous approximations to thresholds or a slight reduction of epsilon remove any boundary ambiguity. In particular one and the same auxiliary Pell clock reads every prescribed \(N^B\) collection of physical rare lags with error \(O_\tau(\sqrt{\log N/N})\) outside a vanishing fraction of late auxiliary starts. No shifts of those prescribed \(r\)'s occur. For signed external weights \(v_r\), independence gives the exact joint-variance identity
\[
 \operatorname{Var}_k\!\left[\sum_r v_r R(kT+d_0,r)\right]
       =N^{-2}\sum_{b\ne e}
                  \left|\sum_r v_r |B(r)_{be}|^2\right|^2
       \le C_\tau N^{-1}\left(\sum_r|v_r|\right)^2 .
\]
Thus unnormalized sparse-shell sums of \(o(\sqrt N)\) clocks have vanishing late-dephaser estimation error in mean square. This supplies a true accuracy bound on a physically computable rectangle estimator, not a bound on the estimator's unknown mean \(p_A(r)\), not a claim that one can select a practical finite \(k\), and not a density-one claim about changing the original Pell lag.

The finite positive approximation by the same estimator explicitly isolates an arithmetic obstruction. Give the dephaser nonnegative triangular time weights with normalization \(J^{-1}\) and use the progression \(d=kT\). Positivity in (1) gives
\[
 \mathcal R_{J,T}(r)-p_A(r)
   =\frac1N\sum_{b\ne e}|B(r)_{be}|^2
       \left|\frac1J\sum_{k=0}^{J-1}e^{ikT(\theta_b-\theta_e)}\right|^2
       \ge0.                                                   \tag{3}
\]
Therefore the finite-onset question for this long arithmetic dephaser depends on matrix-weighted mass near the **whole bare comb** \(\theta_b-\theta_e\in (2\pi/T)\mathbb Z\) with tooth width \(1/(TJ)\), and the corresponding dyadic tails. A microscopic bound about the original zero gap alone cannot justify (3) at a finite \(J\). For \(J\asymp N\) the comb teeth have order \(N^{-2}\) width. Both (2) and (3) are exact for the physical \(A_r\).

## 2. Positive signed connected Cesàro law on a synchronized Pell ray

The actual diagonal-subtracted Hamiltonian \(A^\circ=A-\Pi_U A\), with \(\Pi_U\) the normalized HS projection onto the **full** Floquet commutant, is an observable of the original map, not a new generator used to change it. By simple spectrum it has zero eigenbasis diagonal and retains every original off-diagonal \(A_{ab}\). Use \(A^\circ\) in the definitions of \(R,c\), denoted by \(R^\circ,c^\circ\), and put
\[
 L^\circ(d,r)=R^\circ(d,r)-|c_d^\circ|^2-|c_r^\circ|^2,\qquad
 W^\circ_N=\frac1N\sum_{a\ne b}|A_{ab}|^4 .
\]
Then for **every** fixed pair of nonzero integers \(j,\ell\) and fixed integer offsets \(d_0,r_0\), the common arithmetic progression mean is
\[
 \boxed{\quad \mathbb E_k L^\circ(jkT+d_0,\ell kT+r_0)
                         =(1-2/N)W^\circ_N>0. \quad}           \tag{4}
\]
No independent sampling of the two dates is used. To prove the exact synchronized assertion, the quadrilateral's time charge is \(j(e_b-e_e)+\ell(e_c-e_a)\). Its coefficients sum to zero, so exact projective independence implies this charge is literally zero whenever it survives. If \(|j|\ne|\ell|\), the only partitions of the four occurrences into label groups with vanishing summed coefficients are the two opposite pairs \(\{b,e\},\{c,a\}\), or their union. For \(|j|=|\ell|\) there is one extra Wick pairing: for \(j=\ell\) it has \(b=a,c=e\), and for \(j=-\ell\) it has \(b=c,a=e\). Both extra pairings have zero weight because \(A^\circ\) has zero diagonal. Thus the raw rectangle has exactly the average \(W^\circ_N\), with no dependence on offsets. Either echo square has the exact mean \(W^\circ_N/N\) by nonzero ordered-gap independence. This proves the sign and factor. Classical centered Hamiltonian variance gives \(\|\Pi_U A\|_{2,N}^2=O(1/\log N)\) by the existing logarithmic Egorov average; \(\|A^\circ\|_{2,N}^2=c_0+o(1)\), \(c_0=\int g^2>0\). Cauchy over the \(N(N-1)\) off-diagonal labels gives
\[
 W^\circ_N\ge\|A^\circ\|_{2,N}^4/(N-1)
              =(c_0^2+o(1))/(N-1).
\]
The existing two-hop short gap estimate also gives \(W^\circ_N=O_\tau(1/\log N)\) because it is bounded by the zero atom of the positive two-hop measure. This is a genuine positive sign and scale floor for the *late synchronized observable*, not a sign at a prescribed finite \(k\) or an upper bound at the microscopic \(N^{-1}\) scale.

For the original \(A\), the same charge table gives the exact diagonal leakage. Let \(S_1=N^{-1}\sum_a A_{aa}^2\) and \(D_4=N^{-1}\sum_a A_{aa}^4\). If \(|j|\ne|\ell|\), the mean of the original connected rectangle is
\[
 \mathbb E_k L(jkT+d_0,\ell kT+r_0)
       = (1-2/N)W^\circ_N +D_4-2S_1^2.                       \tag{5}
\]
For \(j=\ell\), add
\(N^{-1}\sum_{a\ne b} A_{aa}A_{bb}|A_{ab}|^2
\,e^{i(d_0-r_0)(\theta_a-\theta_b)}\),
with the sign of the displayed phase immaterial on summing the reversed pair. For \(j=-\ell\) the extra offset is \(d_0+r_0\) instead. These expressions come from the additional pairings listed above, excluding their overlap with all indices equal. In particular neither sign for the *original* diagonal leakage is inferred. Taking two independent late Pell dates instead of a synchronized ray also gives (5) with no extra pairing.

The same bounded-differences argument describes typical auxiliary Pell starts of (4): replacing one phase in the common independent-phase representation changes any \(A_d^\circ,A_r^\circ,A_{d+r}^\circ\) by ordinary trace norm at most a fixed multiple of \(\|A^\circ\|\), because the changed diagonal phase is a rank-one difference with norm at most 2, regardless of j and \(\ell\). Telescoping the product changes normalized trace by \(O_\tau(N^{-1})\); echo squares satisfy the same Lipschitz bound. Thus the connected quantity concentrates at width \(N^{-1/2}\) about its true positive mean even on the synchronized ray. That width is larger than the proven positive \(N^{-1}\) floor, so it does not certify positive sign for most individual k.

## Interpretation

Equation (2) makes the late-d connected rectangle a usable quantitative deterministic oracle *in accuracy* for all sparse prescribed Pell lags, without the short dephasing \(1/\log N\) floor. Equation (3) states exactly what is missing for a finite effective dephaser, namely weighted near-resonance at the fine bare comb rather than mere absence of exact relations. Equation (4) gives an actual sign on a synchronized late Pell subgroup with explicit physical diagonal correction, not a replacement of the fixed gate by a comparator. None of these deals with the limit at the nontranslated central Heisenberg band, establishes small \(p_A(jT)\) there, or quantitatively bounds the comb weights in (3).

## Two adjacent arithmetic directions remove the finite comb aliases

One can keep the dephaser concentrated on large sums of return-related clocks, but use both periods \(T\) and \(T+1\) rather than one strict Pell progression. At each integer parameter \(J\ge2\), average \(R(d,r)\) over
\[
                 d=kT+\ell(T+1)
\]
with independent centered triangular weights \((1-|k|/J)_+/J\), \((1-|\ell|/J)_+/J\). This is a finite deterministic positive-weight computation; the physical lag \(r\) is untouched. Its exact excess above the true diagonal \(p_A(r)\) is
\[
 \frac1N\sum_{b\ne e}|B(r)_{be}|^2
       \left|\frac{D_J(Tx)}J\right|^2
       \left|\frac{D_J((T+1)x)}J\right|^2,\qquad
 x=\theta_b-\theta_e,\quad D_J(x)=\sum_{h=0}^{J-1}e^{ihx}.       \tag{6}
\]
Since \(d(x,2\pi\mathbb Z)\le d(Tx,2\pi\mathbb Z)+d((T+1)x,2\pi\mathbb Z)\), the product kernel is bounded by
\[
             \frac{C}{1+J^2 d(x,2\pi\mathbb Z)^2}
\]
uniformly in \(T\). The full bare comb of (3) is therefore removed from this error bound, with no Diophantine loss. In particular for every \(R>0\) the excess is at most
\[
 \frac{C}{N}\sum_{\substack{b\ne e\\
                    d(\theta_b-\theta_e,2\pi\mathbb Z)\le R/J}}
                 |B(r)_{be}|^2 \,+\, C_\tau(1+R^2)^{-1} .
\]
This reduces a finite return-related dephasing problem to genuine near-zero off-diagonal weights for the marked operator \(B(r)\), not near-resonance at \(T\) unrelated teeth. The schedule spans order \(JT\) clocks, may not use only Pell dates, and does not by itself bound the retained genuinely microscopic weight. This does not yield a finite uniform effective onset without that extra estimate.

## Exact kinetic-curvature versions (same pinned commutant)

For any Hermitian observable \(D\) keep the same pinned \(U\) and define
\[
 v_m(D)=\left\|\partial_s[(e^{isD/N}U)^m]_{s=0}\right\|_{2,N}^2
       = N^{-2}\left\|\sum_{a=0}^{m-1}\operatorname{Ad}_U^aD\right\|_{2,N}^2,
       \qquad v_0(D)=0 .
\]
This is simply a derivative measurement at the original gate; the exact observable \(D=A\) follows the user's original Hamiltonian coupling path. Set \(\Delta_m^2 v_m=v_{m+1}-2v_m+v_{m-1}\) for \(m\ge1\). Triangular expansion gives
\[
                  (N^2/2)\Delta_m^2 v_m(D)
                   = \operatorname{tr}_N(D U^m D U^{-m}).    \tag{7}
\]
For \(D=A\), the difference from \(D=A^\circ\) in (7) is exactly the constant \(S_1=N^{-1}\sum A_{aa}^2\), so subtracting the true stationary commutant component does not change the variance of the measured curvature. In particular (4) has the exact version
\[
 \mathbb E_k L^\circ(jkT+d_0,\ell kT+r_0)
       =\frac{(N-2)N^4}{4}
          \operatorname{Var}_k\!\left[\Delta_m^2 v_m(A)\big|_{m=kT}\right].
                                                                    \tag{8}
\]
Indeed the centered one-hop variance of \(c_{kT}\) is \(W_N^\circ/N\) under exact projective independence; the square follows from (7). This is an exact signed long-time curvature formula for the true Hamiltonian path. No assumption of time-independent energy levels in a finite pin neighborhood is made.

For **each fixed physical lag** \(r\), including \(jT\), put \(E_r=A U^r A U^{-r}\), \(D_+=(E_r+E_r^*)/2\), \(D_-=(E_r-E_r^*)/(2i)\), both Hermitian. Their weighted gap measures sum to the symmetrization of the \(E_r\) gap weights; \(|(E_r)_{be}|=|B(r)_{be}|\). Thus
\[
 \Re R(d,r)=\tfrac{N^2}{2}\Delta_d^2
                   \big[v_d(D_+)+v_d(D_-)\big],\qquad
 p_A(r)= \lim_{d\to\infty}
                \frac{N^2}{d^2}\big[v_d(D_+)+v_d(D_-)\big].     \tag{9}
\]
The last formula is the finite-dimensional mean ergodic theorem: the rescaled squared kinetic isolates the full actual diagonal, and \(D_+\), \(D_-\) contribute precisely the squared real and imaginary diagonal parts. For a finite auxiliary time \(d\), its right hand expression before the limit is \(p_A(r)\) plus the **nonnegative** one-hop marked Fejér-square mass off the actual commutant. The comparison is therefore a rigorous *upper* detector; it uses ordinary gaps, unlike a strict single Pell progression. Note that \(D_\pm\) are long-time observables, not fixed smooth Hamiltonians to which the short-symbol kinetic bounds can be applied without new information. No finite rare-clock upper bound follows from (8)–(9) alone.

## Synchronized finite Pell bundle: typical positive signed score

The late mean sign in (4) can be turned into a sign for a **finite bundle on a single late Pell start**, without requiring independent starts, and at its true \(N^{-1}\)-or-larger mean scale. Use the same centered observable \(A^\circ\). For any positive integer \(L\) define
\[
  \overline L^\circ_L(k)
       =\frac1L \sum_{j=1}^L L^\circ((2j-1)kT,(2j-1)kT).
\]
Then with \(\mu_N=(1-2/N)W_N^\circ\),
\[
 \operatorname{Var}_k[\overline L^\circ_L(k)]
            \le C_\tau W_N^\circ/(NL),\qquad
 \mathbb P_k\{\overline L^\circ_L(k)<\tfrac12\mu_N\}
            \le C_\tau/L                                       \tag{10}
\]
for all sufficiently large N. These are exact late Cesàro statements, with the variance over one common arithmetic clock \(k\); the number \(L\) may tend to infinity with \(N\) when the time average is still taken first. They are not estimates at an isolated central Pell \(k\).

Here are the Fourier and size arguments. Let \(W=(|A^\circ_{ab}|^2)\), a real symmetric matrix with zero diagonal and uniformly bounded nonnegative row/column sums. Thus \(W_N^\circ=N^{-1}\operatorname{Tr}W^2\) and \(\operatorname{Tr}W^4\le C_\tau N W_N^\circ\). On the projective phase torus with coordinate phases \(z_a\) write
\[
 R^\circ(t,t)=N^{-1}\sum_{a,b,c,e}
      A^\circ_{ab} A^\circ_{bc} A^\circ_{ce} A^\circ_{ea}
                        z_b z_c\bar z_a\bar z_e,\qquad z_a=e^{it\theta_a}.
\]
Among nonzero monomials all adjacent vertices of the cycle have unequal labels. When the four are distinct, for each charge there are at most four tuples, so the sum of squared Fourier coefficients of this part is at most \(4N^{-2}\operatorname{Tr}W^4\) by Cauchy. A single opposite identification \(a=c\) or \(b=e\) gives the coefficients \(2(W^2)_{be}/N\) on the charge \(z_b\bar z_e\), \(b\ne e\); their squared sum is at most \(4N^{-2}\operatorname{Tr}W^4\). Both opposite identifications give just the constant \(W_N^\circ\). The Fourier supports of the first two parts are disjoint. The remaining echo square has variance \(O_\tau((W_N^\circ)^2/N^2)\): \(c_t^\circ=N^{-1}\sum_{a,b}W_{ab}z_a\bar z_b\) is real; its fourth moment under independent unit phases is bounded by counting the four directed \(W\)-edges whose exponent charge vanishes. A balanced directed multigraph with four nonloop edges decomposes into either two 2-cycles or one 4-cycle, yielding \(O(N^{-4}[(\operatorname{Tr}W^2)^2+\operatorname{Tr}W^4])\) by summing the associated nonnegative products. Thus the connected single-ray variance is at most \(C_\tau W_N^\circ/N\).

The nonconstant Fourier supports of \(L^\circ(t,t)\) have integer coordinates bounded in absolute value by 2, both for the rectangle and the echo square. For distinct positive odd \(h,h'\), the rescaled charge supports \(h u\) and \(h'v\) are disjoint on the nonzero part. Indeed any nonzero coordinate equality permits a ratio only \(1,2,1/2\) for these bounded coordinates, which cannot occur for distinct odd multipliers. Projective independence of the *actual* phases now gives exact zero Cesàro covariances between all the centered scores on the different odd rays, in the same k variable and without any assumption of independent starts. Their means equal \(\mu_N\) by (4). Division by \(L^2\) gives the variance in (10), and Chebyshev gives the probability bound using \(N W_N^\circ\ge c_\tau>0\). This exhibits a statistically stable positive signed linked score on the actual arithmetic family, without resolving the unaveraged early-return energy.

For weighted sparse-shell use, require total absolute weights o(sqrt(N)); bounded weights and o(sqrt(N)) clocks suffice.
