# Actual early Pell two-hop and signed Hamiltonian echo certificates

**BGS-TRACE-1066.**

Take the original zero-boundary \(U=e^{i\beta A}M\), \(\beta=N10^{-80}\), at \(N=41^n\) for \(n=31,32,33\). Put \(T=5N/41\), so \(M^T=\omega I\). In the actual Floquet eigenbasis define \(w_{ab}=|A_{ab}|^2\), \(s_a=\sum_b w_{ab}=\langle\psi_a,A^2\psi_a\rangle\), \(q_m=\operatorname{tr}_N U^m\) and
\[
 P_m=\frac1N\sum_a\left|\sum_b w_{ab}\lambda_b^m\right|^2,\qquad
 C_m=\operatorname{tr}_N(AU^m A U^{-m}).
\]
Here \(P_m=p_A(m)\) is the same positive two-hop Fourier moment, \(C_m\) is the signed physical one-hop Hamiltonian echo, indices count ordinary actual eigenvalues, and \(\lambda_b=e^{i\theta_b}\). The following are actual finite bounds from the physical operator and analytic arithmetic—not model diagonalizations, late averages, or statements about an infinite fixed-strength subsequence.

## 1. Bare shadowing of the entire Hamiltonian clock commutant

Write \(a_v\) for the exact ordinary Weyl coefficients of \(A\). The coefficient identity
\[
     c_0=\operatorname{tr}_N A^2
                =\sum_v|a_v|^2=66033/160000
\]
is exact at these dimensions. In the raw modular convention the coefficients can change by midpoint signs but their moduli do not change. For an explicit replay, use \(R_0=4,\ R_{\pm1}=2,\ R_{\pm6}=R_{\pm8}=-1,\ R_{\pm7}=-2\), zero elsewhere. The numerator of the ordinary coefficient at \((b,0)\), with denominator 4000, is
\[
 2000\,\mathbf1_{|b|=7}+100R_b-400\mathbf1_{b=0}
             +5i(R_{b+1}-R_{b-1}),
\]
and at \((b,\ell)\), \(\ell=\pm1\), it is \((-1)^b R_b(-3-4i\ell)\). Summing 32 squared moduli gives the stated fraction (also the native mass in TRACE-813). The bound \(\sum|a_v|<2\) suffices below.

Let \(B=A^2-c_0I\). Each nonzero Fourier label of \(B\) has \(|k|\le18,|\ell|\le2\), so is primitive mod 41, regardless of whether its split norm is a unit. Indeed at least one of its two coordinates is a unit, hence at least one split eigen-coordinate of the Cartan diagonalization is a unit. The multiplier on that split coordinate has exact order \(T\), so every nonzero label in this support has bare orbit of length \(T\). The identity mode was subtracted exactly. For \(J\le T\), the \(J\) Weyl shifts of each such label are distinct and normalized-HS orthogonal (unit phase choices do not affect that assertion). Triangle therefore gives
\[
 \left\|\frac1J\sum_{j=0}^{J-1} M^j B M^{-j}\right\|_{2,N}
 \le \frac{\sum_{v\ne0}|b_v|}{\sqrt J}
 \le \frac{(\sum|a_v|)^2}{\sqrt J}<\frac4{\sqrt J}.
\]
There is no loss from conditioning the orbit on bare spectral multiplicities. Also \(\|U-M\|\le\beta\|A\|<2\beta\) by the unitary exponential estimate and \(\|B\|_{2,N}<5\). For any matrix \(X\) commuting with the *actual* \(U\), conjugating \(B\) by \(U^j\) leaves its pairing with \(X\) unchanged. Telescoping between \(U^j\) and \(M^j\) before averaging costs at most \((J-1)\|U-M\|\|B\|_{2,N}\) in normalized HS. Consequently
\[
 |\operatorname{tr}_N(B X)|\le
    \bigl(4/\sqrt J+10\beta(J-1)\bigr)\|X\|_{2,N}.             \tag{1}
\]
At the three stated dimensions, \(T>10^{18}\) and \(\beta<2\cdot10^{-27}\), so \(J=10^{18}\) gives (1) with \(\epsilon=3\cdot10^{-8}\), with room. This is a genuine large finite-Pell shadow of the **mark**, not a comparison of the early operator powers with the bare powers: the commutation is what allows only \(J\) short bare conjugations, even when \(X=U^{kT}\). In particular
\[
  N^{-1}\sum_a |s_a-c_0|^2\le\epsilon^2,\qquad
  P_0=c_0^2+N^{-1}\sum_a|s_a-c_0|^2\le c_0^2+\epsilon^2.
\]
It also gives \(c_0^2\le P_0\) exactly, and \(P_m\le P_0\) for every \(m\).

More generally, on any varying-coupling tower with \(\beta_N=N|\tau_N|\to0\), the same proof with \(J\) chosen comparable to \(\min(T,\beta_N^{-2/3})\) gives the mark error \(O(\beta_N^{1/3}+N^{-1/2})\). At the literal **fixed** \(\tau\), eventually \(\beta_N\to\infty\), and this varying-coupling statement cannot be used as an asymptotic fixed-pin estimate.

## 2. Early weighted energy and signed echo inequalities

Averaging the rows by Cauchy and applying (1) to \(X=U^m\) gives the actual finite reduction
\[
       (c_0 |q_m|-\epsilon)_+^2\le P_m\le c_0^2+\epsilon^2.   \tag{2}
\]
For the signed echo, use self-adjointness of \(A\) and unitarity:
\[
 C_m=c_0-\tfrac12\|[A,U^m]\|_{2,N}^2 .
\]
Center \(U^m\) by \(q_m I\); write its diagonal entries \(y_a=\lambda_a^m-q_m\). By \(|y_b-y_a|^2\le2(|y_a|^2+|y_b|^2)\),
\[
 \|[A,U^m]\|_{2,N}^2
       \le 4N^{-1}\sum_a s_a |y_a|^2
       \le 4c_0(1-|q_m|^2)+16\epsilon.
\]
The last step uses \(N^{-1}\sum |y_a|^2=1-|q_m|^2\), \(|y_a|\le2\), and the controlled diagonal variance. Hence
\[
                  C_m\ge c_0(2|q_m|^2-1)-8\epsilon.          \tag{3}
\]
This sign test genuinely concerns the original Hamiltonian, not an inserted identity mark.

At \(n=32\) an extra signed estimate improves (3) at the four canonical rare clocks. TRACE-807 gives a set of good eigenangles of complement proportion \(L_{\rm bad}<.122\); for \(m=kT\), \(k=11,12,13,14\), their demodulated angles satisfy \(|\phi_a|\le.44\) (bare cage width \(\varepsilon=1/200\)). Good–good pairs have \(\cos(\phi_a-\phi_b)\ge 1-(.88)^2/2=.6128=:h\). The total actual normalized Hamiltonian weight of all pairs involving a bad label is at most \(2(c_0 L_{\rm bad}+\epsilon)\), by the two sided row sums and the diagonal bound in (1). All their cosine factors are at least \(-1\). Therefore
\[
              C_{kT}\ge h c_0-2(1+h)(.122\,c_0+\epsilon)
                              > .09049.                     \tag{4}
\]
This argument retains the weights of the bad pairs; it does not replace them by their unweighted fraction.

## 3. Exact guarded bounds at true early Pell clocks

Use TRACE-807's strict floors \(|q_{kT}|>.99666,.6592\) on the four \(k=11,12,13,14\), respectively at \(n=31,32\). At \(n=33\), TRACE-825's rational replay gives the loss of the first period <.074984, hence \(|q_T|>.925\) (the original slightly weaker printed .0751 floor would also suffice with marginally weaker constants). TRACE-834 gives four strict floors
\[
 (58531379/156000000,\ 4755863/13000000,\ 4416841/12000000,\
 5933297/15600000)
\]
for the demodulated real parts \(\Re(\bar\omega^k q_{kT})\), with exact canonical weights \((3600,19600,11664,784)/1681\) at all three dimensions.

Equations (2)–(4) give the following actual early two-hop intervals and signed Hamiltonian echoes:
\[
\begin{array}{c|l|l}
 n,\ {\rm clocks}&\text{strict weighted two-hop bounds}&
                                      \text{strict signed echo lower bounds}\\ \hline
 31,\ kT,\ k=11,\ldots,14 & .16919<P_{kT}<.170327 & C_{kT}>.40720\\
 32,\ kT,\ k=11,\ldots,14 & .074014<P_{kT}<.170327 & C_{kT}>.09049\\
 33,\ T                 & .14573<P_T<.170327 & C_T>.29353\\
 33,\ kT,\ k=11,\ldots,14  & P_{kT}>(.02397,.02279,.02307,.02463)_k
                                &\text{no sign claimed}
\end{array}
\]
The lower operator statistic contained in the four-clock canonical window satisfies, respectively at \(n=31,32,33\),
\[
          \sum_{k=11}^{14} w(kT/N) P_{kT}
                        >(3.5879,\ 1.5695,\ .48874)_n .
\]
All numbers are guarded by exact rational arithmetic with \(c_0=66033/160000\), \(\epsilon=3/10^8\); e.g.
\[
 \sum_k w(kT/N)(c_0 a_k-\epsilon)^2
    >(3.5879265,\ 1.5695814,\ .4887457)_n
\]
where \(a_k\) are the corresponding previously certified trace floors. The earlier finite first-period TRACE-825 replay was also rerun without edits and returned .07498357860996548 for the directed upper loss.

There is an actual folded microscopic **weighted comb** consequence. Normalize the positive two-hop gap measure \(\nu^{A,2}\) (total mass \(P_0\)) and push it forward by \(x\mapsto m x\bmod2\pi\). Its cosine mean is \(P_m/P_0\). Hence its mass in \(|x|\le\pi/3\) is at least \(2P_m/P_0-1\), since the cosine is at most \(1/2\) outside that arc. At the early \(m=T\) at \(n=33\) this mass is \(>.71124\). For each of the four canonical early \(m=kT\) at \(n=31\), the mass exceeds \(.98666\). These are genuine weighted gap-comb bounds with tooth halfwidth \(\pi/(3m)=O(1/N)\) at the original spectrum. They do not say that the mass belongs to the single tooth at zero.

This is a finite obstruction to treating every early two-hop signal as negligible and proves a strict positive actual Hamiltonian echo on two whole early canonical rare-clock lists. It is not a new unweighted trace floor, not an upper bound on the unweighted microscopic gap count, and not an inference about the unresolved infinite fixed-strength regime. No operator, spectrum, or phase ensemble is replaced in these claims.

## 4. Centered averaging through exponent 35 (26 December)

The mark estimate extends further than the trace inputs. Take
\(L=1.186\), the sum of absolute real and imaginary parts of the
coefficients above. The nonconstant mass of \(A^2\) is at most
\(L^2-c_0<1\) by the twisted convolution triangle inequality and
subtraction of the constant coefficient. Moreover
\[
  \|B\|_{2,N}^2=\operatorname{tr}_N A^4-c_0^2\le c_0(L^2-c_0),
  \qquad L\sqrt{c_0(L^2-c_0)}<77/100.
\]
Use the consecutive times \(-J/2,\ldots,J/2-1\) for even \(J\le T\).
Orthogonality on each orbit is unchanged. For either sign of \(j\),
telescoping the two unitary powers bounds the normalized HS difference
of the conjugates of \(B\) by \(2|j|\beta L\|B\|_{2,N}\).
The mean of \(|j|\) on this interval is \(J/4\). Since the pairing with
a commuting \(X\) is invariant under actual conjugation, (1) holds with
\[
  \epsilon_J=1/\sqrt J+(77/200)\beta J .
\]
For \(n=31,32,33,34,35\), respectively choose
\(\sqrt J=10^6(11000,3200,920,266,77)_n\), in the indicated order.
All five errors are below \(2\cdot10^{-8}\). The
[exact replay](../../computations/verification/replay_early_marked_pell.py)
checks each period by testing \(S^T=I\) and excluding returns at \(T/5\)
and \(T/41\) for every nonzero label in the support box.
This proves the stronger diagonal RMS estimate at all five dimensions
and (2)–(3) with the smaller error. The numerical rare-clock conclusions
still use the previous trace inputs for exponents 31 through 33 only.
