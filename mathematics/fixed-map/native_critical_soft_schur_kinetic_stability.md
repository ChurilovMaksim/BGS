# Kinetic stability of the complete native soft Schur correction at the critical logarithmic scale

**Claim:** BGS-TRACE-1126.

**Scope.** Original \(U=U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\). Let \(U_s=e^{is A_N/N}U\) be the actual physical family \(\tau+s/N^2\), with real kinetic s; \(Q_s=\operatorname{Ad} U_s\). At maximal isotropic depth, each color projection \(P_\chi\) has rank \(P\in\{1,41\}\), and \(\Pi\) is the corresponding equal-color projection on matrix Hilbert space, of ordinary rank \(r=PN\). The actual log-clock maximal-comb theorem gives \(H=\lfloor c_0\log N\rfloor\), \(\max_{\chi,\psi}\|P_\chi U^j P_\psi\|_{\rm op}\le C N^{-\gamma}\) for \(1\le |j|\le H\). The native Hamiltonian transport theorem gives \(\|\frac1H\sum_{j=0}^{H-1}U^j A_N U^{-j}\|_{2,N}=O(H^{-1/2})\) by literal smooth Egorov and classical mixing. We use both to prove the following derivative estimate at \(\varepsilon=O(H/N)\), where the previously proved *size* estimate for the soft correction did not imply \(o(1)\).

Write \(R_s=(I-zQ_s)^{-1}\), \(G_s=\Pi R_s\Pi\) on the aperture, and
\[
 L_\varepsilon(z;s)=\operatorname{Tr}_\Pi\log[I_\Pi+\varepsilon(G_s-I_\Pi)],
 \qquad 0\le\varepsilon\le1,
\]
with the principal right-half-plane matrix logarithm. This is the exact Schur/finite-rank logarithm for the all-orders coherent attenuation \((I-\varepsilon\Pi)Q_s\). Fix \(c>0\), \(|z|=e^{-c/N}\). Uniformly in the phase of z and real \(|s|\le N^{\delta_0}\) for a sufficiently small fixed \(\delta_0>0\),
\[
 \boxed{
 \frac1r|\partial_s L_\varepsilon(z;s)|
 \le C_c\varepsilon\left(\frac{N}{H^{3/2}}+\sqrt H\right).
 }
\tag{1}
\]
In particular for \(0\le\varepsilon\le C H/N\) it is \(O_c(H^{-1/2})\). The complete normalized **timed** soft correction for the original canonical band changes by \(O(|s|/\sqrt H)\) relative to \(s=0\) at this critical scale, hence stays asymptotically unchanged for \(|s|=o(\sqrt H)\). This result does not say the critical soft correction itself is \(o(1)\), does not control the hard endpoint \(\varepsilon=1\), and gives no signed unmarked Pell or BGS bound.

## 1. Uniform physical inputs and an exact marked Hilbert-space Gram estimate

Use ordinary Frobenius norm \(\|\cdot\|_{F}\) on matrix operators, and likewise on superoperators when domain is explicitly matrix HS. The physical normalized norm is \(\|A\|_{2,N}=N^{-1/2}\|A\|_F\). By telescoping, for \(|j|\le H\),
\(\|U_s^j-U^j\|_{\rm op}\le C |j s|/N\). Choose \(\delta_0<1-\gamma\) if necessary, so the log comb block cap \(a_N=C'N^{-\gamma}\) remains valid throughout the allowed kinetic interval. The same telescoping preserves the average-generator norm bound: for \(\bar A_s=H^{-1}\sum_{j<H} U_s^j A_N U_s^{-j}\),
\(\|\bar A_s\|_{2,N}\le C H^{-1/2}+C H|s|/N=O(H^{-1/2})\). Both original inputs can use a common shortened H.

For a fixed Hermitian physical matrix C, denote physical multiplication operators on HS by \(L_C(X)=CX,\ R_C(X)=XC\); this R_C is not a resolvent. For integers i,j, exact trace on the diagonal color algebra yields
\[
 \langle L_C Q_s^i\Pi,\ L_C Q_s^j\Pi\rangle_F
 =\sum_\chi \operatorname{Tr}(P_\chi U_s^{-i} C^2 U_s^j P_\chi)\,
                   \overline{\operatorname{Tr}(P_\chi U_s^{j-i}P_\chi)} .
\tag{2}
\]
Indeed \(Q_s^{-i}L_{C^2}Q_s^j\) acts by left \(U_s^{-i}C^2U_s^j\) and right \(U_s^{i-j}\); compression trace on each \(\operatorname{End}(P_\chi)\) is a product of the two physical traces. For i=j the sum is \(P\|C\|_F^2\). For \(1\le |i-j|<H\) the second factor has modulus at most \(P a_N\), and the sum of absolute first factors is at most \(\|C\|_F^2\): block HS Cauchy gives \(\sum_\chi\|C U_s^iP_\chi\|_F\|C U_s^jP_\chi\|_F\le\|C\|_F^2\). Thus on a block of at most H consecutive dates the Gram operator has norm at most \(P\|C\|_F^2(1+H a_N)\), uniformly even for a moving block start. The analogous identity for \(R_C\) interchanges which factor carries C and the same bound holds. In particular with C=I it gives \(r(1+H a_N)\) for \(Q_s^j\Pi\). This estimate uses sparse short differences, not an approximation to \(Q_s^j\) at long j.

Sum the resolvent series in consecutive H-blocks. For \(\rho=|z|=e^{-c/N}\), the scalar \(\ell^2\) norm of coefficients on block number \(\ell\ge0\) is at most \(\sqrt H\,\rho^{\ell H}\). Use (2) within each block and triangle across blocks; \((1-\rho^H)^{-1}=O_c(N/H)\). This proves, uniformly in the angle,
\[
 \|L_C R_s\Pi\|_F+\|R_C R_s\Pi\|_F
       \le C_c \sqrt P\,\|C\|_F\,\frac{N}{\sqrt H},
 \qquad
 \|R_s^*\Pi\|_F+\|R_s\Pi\|_F
       \le C_c\sqrt r\,\frac{N}{\sqrt H}.
\tag{3}
\]
For \(R_s^*\) use adjoint powers (negative dates), whose Gram estimate is the same. In particular for \(\bar B_s=\operatorname{ad}(\bar A_s)=L_{\bar A_s}-R_{\bar A_s}\),
\(\|\bar B_s R_s\Pi\|_F\le C_c\sqrt r N/H\), and \(\|\bar B_s\Pi\|_F\le C\sqrt r/\sqrt H\) by (2) at one clock. This is the new extra \(H^{-1/2}\), beyond an unweighted compressed resolvent trace bound.

## 2. Temporal coboundary and derivative

Let \(B=\operatorname{ad} A_N\). Exact differentiation gives \(\partial_s Q_s=(i/N)B Q_s\). The averaged superoperator is \(\bar B_s=H^{-1}\sum_{j=0}^{H-1}Q_s^j B Q_s^{-j}\). Define the bounded temporal primitive
\[
 C_s=\sum_{j=0}^{H-2}(1-(j+1)/H)\, Q_s^j B Q_s^{-j},
 \qquad \|C_s\|_{\rm op}\le C H.
\]
Then \(B-\bar B_s=C_s-Q_s C_s Q_s^{-1}\) by exact telescoping, hence \((B-\bar B_s)Q_s=[C_s,Q_s]\). No derivative of \(C_s\) is taken; this is a pointwise algebraic decomposition at the given s. The resolvent derivative and \(zQ_sR_s=R_s-I\), \(zR_s[C_s,Q_s]R_s=[C_s,R_s]\) give
\[
 \partial_s G_s
  =\frac{i}{N}\Pi R_s\bar B_s(R_s-I)\Pi
     +\frac{i}{N}\Pi[C_s,R_s]\Pi .
\]
Use Schatten Cauchy–Schwarz and (3). The first term has trace norm at most
\[
 \frac1N\|R_s^*\Pi\|_F
      (\|\bar B_s R_s\Pi\|_F+\|\bar B_s\Pi\|_F)
     \le C_c\, r N/H^{3/2}.
\]
The commutator term has trace norm
\(\le N^{-1}\|C_s\|_{\rm op}\sqrt r(\|R_s\Pi\|_F+\|R_s^*\Pi\|_F)
\le C_c r\sqrt H\).
All norms here are ordinary superoperator Schatten norms; r normalization in (1) is explicit.

Because \(\Re G_s>I_\Pi/2\) for the actual unitary Q_s, \(I+\varepsilon(G_s-I)\) has inverse norm at most 2, uniformly for \(0\le\varepsilon\le1\). Jacobi's derivative formula for the analytic trace logarithm then gives (1). For the entire timed difference use the exact coefficients
\[
 L_\varepsilon(z;s)=\sum_{m\ge1}\frac{z^m}{m}
   \big(\operatorname{Tr}Q_s^m-\operatorname{Tr}[(I-\varepsilon\Pi)Q_s]^m\big).
\]
On radius \(\rho=e^{-c/N}\), the compensated canonical weights \(m\omega(m/N)\rho^{-m}\) have angular Fourier \(L^1\) norm \(O_c(N)\) as in the earlier Schur note. The extraction integral on either \(L_\varepsilon(s)-L_\varepsilon(0)\) or its imaginary part bounds the normalized timed difference by \(C_c(r/N)|s|H^{-1/2}\) when \(\varepsilon\le C H/N\). At maximal depth \(r/N=P\) is bounded. This is true kinetic stability of a resummed soft sector, not termwise diagram stability or continuity up to hard deletion.


## 3. Using the logarithm denominator: a larger soft range and the hard-scale missing density

Let \(F_\varepsilon=I+\varepsilon(G_s-I)\), \(\mathsf H_\varepsilon=\Re F_\varepsilon\), \(S_\varepsilon=\mathsf H_\varepsilon^{-1/2}\) (this S is not the cat matrix). Then \(\|S_\varepsilon\|\le\sqrt2\) and
\[
 F_\varepsilon^{-1}=S_\varepsilon T_\varepsilon S_\varepsilon,\quad
 T_\varepsilon=(I+iS_\varepsilon\Im F_\varepsilon S_\varepsilon)^{-1},
 \qquad \|T_\varepsilon\|\le1.
\]
For \(0<\varepsilon\le1\), the exact positive resolvent identity gives
\[
 \mathsf H_\varepsilon
  =(1-\varepsilon/2)I+\tfrac{\varepsilon(1-\rho^2)}2\,\Pi R_s^*R_s\Pi .
\]
Consequently \(\|R_s\Pi S_\varepsilon\|_{\rm op}\) and \(\|R_s^*\Pi S_\varepsilon\|_{\rm op}\) are at most \(C_c\sqrt{N/\varepsilon}\) (normality of \(R_s\)). Frobenius versions cost \(\sqrt r\). Use these bounds in combination with (3), cutting the trace between the two normalized shores. The two bounds for the left Frobenius factor are \(C\sqrt r\min(N/\sqrt H,\sqrt{N/\varepsilon})\); for the right smooth \(\bar B_s(R_s-I)\Pi S_\varepsilon\) they are \(C\sqrt r\min(N/H,\sqrt{N/\varepsilon})\), the latter using only \(\|\bar B_s\|_{\rm op}=O(1)\). For the coboundary put one normalized resolvent shore in Frobenius and one \(S_\varepsilon\Pi C_s\) in Frobenius, at most \(C\sqrt r H\). Thus
\[
 \frac1r|\partial_s L_\varepsilon|
 \le C_c\left[
   \min\left(\frac{\varepsilon N}{H^{3/2}},
               \frac{\sqrt{\varepsilon N}}H,1\right)
  +\min\left(\varepsilon\sqrt H,\ H\sqrt{\varepsilon/N}\right)
              \right].
\tag{11}
\]
The case \(\varepsilon=0\) is identically zero. This proves kinetic stability for bounded s (and the corresponding quantified intervals from the right-hand side) throughout \(\varepsilon=o(H^2/N)\), a larger soft regime than (1), even though old size control there can be O(1). The coboundary part separately is \(o(1)\) after normalization even at hard \(\varepsilon=1\), because \(H/\sqrt N\to0\); the smooth term at the hard endpoint is still only O(1).

The exact metric for the remaining smooth derivative is the positive rank-\(\le r\) matrix-space density
\[
 J_\varepsilon=\varepsilon(1-\rho^2)
      R_s\Pi S_\varepsilon^2\Pi R_s^* \ \preceq\ 2I.
\]
Indeed \(\|\bar B_s R_s\Pi S_\varepsilon\|_F^2
  =[\varepsilon(1-\rho^2)]^{-1}\operatorname{Tr}(\bar B_s^2 J_\varepsilon)\), since \(\bar B_s\) is selfadjoint on matrix HS. Using the normalized metric bound for the left shore, the smooth derivative divided by r is at most
\[
 C_c \left[\operatorname{Tr}(\bar B_s^2 J_\varepsilon)/r\right]^{1/2}
          +O\!\left(\sqrt{\varepsilon/(NH)}\right).
\tag{12}
\]
The last term comes from the explicit \(-I\) on the right, using \(\|\bar B_s\Pi\|_F\le C\sqrt{r/H}\). At the hard endpoint the desired extra decay would follow if the two reduced physical partial traces of \(J_\varepsilon\) are bounded in operator norm by \(C r/N\): by \(\bar B_s^2\preceq2(L_{\bar A_s^2}+R_{\bar A_s^2})\) and \(\|\bar A_s\|_F^2\le C N/H\), this gives the right-hand side \(O(H^{-1/2})\). No such distribution of the nonstationary normalized resolvent density has been proved.

In contrast, the **stationary** part of the metric cannot block small drift. For simple \(U_s\) and \(P_0=E_{Q_s}(\{1\})\), \(P_0 J_\varepsilon P_0\preceq2P_0\) and the two physical partial traces of \(P_0\) are exactly I (it sums \(|R_j\rangle\langle R_j|\) for unit HS orthogonal rank-one Floquet projectors). Equivalently,
\[
 \operatorname{Tr}(\bar B_s^2 P_0 J_\varepsilon P_0)
 \le2\operatorname{Tr}(\bar B_s^2 P_0)
 =2\sum_j\|[\bar A_s,R_j]\|_F^2
 \le4\|\bar A_s\|_F^2
 \le C N/H .
\]
Triangle in the Frobenius norm splitting \(R_s\Pi S_\varepsilon=P_0 R_s\Pi S_\varepsilon+(I-P_0)R_s\Pi S_\varepsilon\) avoids any assumption on cross terms. Thus the stationary right-shore contribution to (12) is \(O(H^{-1/2})\) at hard strength even though the stationary term itself gives a positive real-part floor for the unperturbed \(G_s\). At the literal algebraic pin \(s=0\), simplicity holds by FM-008; the same substatement applies at other simple \(U_s\), not at arbitrary repeated spectra.

## 4. No transfer from the bare, Haar, or another macroscopically different pin

The kinetic parameter is \(s=N^2(\tau'-\tau)\). The bare parameter \(\tau'=0\) is at \(s=-10^{-80}N^2\), eventually far outside even the neighborhood in which the short-comb estimates used here were transported, much less the \(o(\sqrt H)\) stability window at critical \(\varepsilon\). Any distinct fixed coupling is asymptotically just as far on this scale. The Haar and CUE Fourier references are different operators, not kinetic shifts of the literal one-parameter family. Even for a nearby kinetic pin, the proof supplies stability of the complete soft correction, not its value at any such reference point. It gives no valid continuation from \(\varepsilon=o(H^2/N)\) to hard \(\varepsilon=1\); (12) separates the exact missing nonstationary partial-trace information.


## 5. Hard kinetic stability in angular average, not at the canonical microscopic direction

The remaining density in (12) can be bounded after a genuine angular average, even for the hard endpoint. For fixed real s, fixed Hermitian C, and \(z=\rho e^{i\theta}\), define the positive scalar function
\[
 b_C(\theta)=\frac{1-\rho^2}{r}
      \|L_C R_s(z)\Pi\|_F^2 .
\]
Its zero Fourier coefficient is exactly \(\|C\|_F^2/N\), by the i=j case of (2) and the geometric sum. For \(1\le |j|<H\) the Fourier coefficient is bounded by \(a_N\|C\|_F^2/N\): expand both resolvents, apply (2) to pairs of dates differing by j even when their common starting time is arbitrarily large, and sum \((1-\rho^2)\rho^{2m+|j|}\). The same holds for the function with \(R_C\) in place of \(L_C\). Positivity and the usual length-H Fejér bound at an arbitrary arc center imply, with normalized angular integration, for every arc I,
\[
 \int_I b_C(\theta)\,d\theta/(2\pi)
 \ \le C(|I|+H^{-1})\, \|C\|_F^2/N ,
\]
where \(|I|\) is the radian length and constants absorb \(2\pi\). Indeed the degree-\((H-1)\) Fejér integral is \(O(\|C\|_F^2/N)\) since \(H a_N=o(1)\); the kernel is \(\gtrsim H\) on an arc of radius \(c/H\). Divide by H and cover I with \(O(1+H|I|)\) such arcs. Use \(C=\bar A_s\) so \(\|C\|_F^2/N=O(H^{-1})\).

Now \(J_\varepsilon\preceq2\varepsilon(1-\rho^2)R_s\Pi R_s^*\), because \(S_\varepsilon^2\preceq2I\). By positive forms \(\bar B_s^2\preceq2(L_{\bar A_s^2}+R_{\bar A_s^2})\); this follows also from \((L_A-R_A)^2\preceq2(L_A^2+R_A^2)\). The preceding estimates give
\[
 \int_I \frac{\operatorname{Tr}(\bar B_s^2 J_\varepsilon)}r
                   \,d\theta/(2\pi)
 \le C\varepsilon (|I|+H^{-1})/H .
\]
Use (12) and the hard-scale coboundary bound from Section 3 (its squared error \(O(H^2/N)\) is \(o(H^{-1})\)). At \(\varepsilon=1\) this gives
\[
 \int_I \left|\frac1r\partial_s L_1(\rho e^{i\theta};s)\right|^2
             d\theta/(2\pi) \le C_c (|I|+H^{-1})/H.
\tag{13}
\]
All estimates are uniform for the same real s corridor. In particular the normalized hard log is \(L^2\)-stable in angle under kinetic changes \(|s|=o(\sqrt H)\) on the full circle, and in averaged \(L^2\) on every moving arc with \(|I|\gtrsim H^{-1}\), by integration in s and Minkowski. For arcs of length \(\asymp N^{-1}\), (13) provides at most \(O(N/H^2)\) after renormalizing by arc length, hence no usable control at the canonical microscopic angular direction. This formally separates an actual angular-average hard result from the hard canonical timed stability still missing.
