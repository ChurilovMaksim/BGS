# The two open sufficient tests miss all 59 certified 7-power deficits

**BGS-TRACE-724.** A finite literal limitation of the two sufficient open-spectrum tests.

Let \(p(\xi)=\det(\xi I-U)\) for any unitary of dimension \(N\ge2\).
Count the roots \(\alpha\) of \(p'\) with multiplicity, including boundary
roots. Write \(s_h=N^{-1}\#\{\alpha:N(1-|\alpha|)<h\}\) for \(0<h\le N\),
\(z_m=\operatorname{Tr}(U^m)/N\) and \(A_m=|z_m|-m/N\). For any integer
\(m\ge1\) and \(c>0\),
\[
 \frac1N\left|\sum_\alpha\alpha^m\right|\ge A_m,\qquad
 E_N(c)\ge e^{-2cm/N}(A_m)_+^2,\qquad
 s_h\ge\frac{A_m-(1-1/N)e^{-hm/N}}{1-e^{-hm/N}} .                  \tag{F1}
\]
Indeed take the flat spectral vector \(v\) and \(P=I-vv^*\) of
[TRACE-719, (O3)](physical_native_plateau_open_derivative.md).
In the decomposition \(\mathbb Cv\oplus v^\perp\), \(UP\) is block upper
triangular with diagonal blocks 0 and the characteristic compression C.
The **unnormalized** trace norm of \(U-UP=Uvv^*\) is 1. Telescoping
powers of these two contractions gives
\(\left|\operatorname{Tr}U^m-\sum_\alpha\alpha^m\right|\le m\).
Keep the m-th summand of (O1); for the last bound split the absolute
power sum into the shallow terms (each at most 1) and the remaining
\(N-1-Ns_h\) terms (each at most \(e^{-hm/N}\)).

Now specialize to the literal zero-character \(U_N=e^{iN\tau A_N}M_N\),
\(\tau=10^{-80}\), \(N=7^n,\ 3\le n\le61\). By
[TRACE-712, (P1), (P2), (P4), (P6)](physical_native_plateau_signed_transport.md)
one has \(V_N<2\), \(M_N^T=\zeta I\) for \(T=3N/7,\ |\zeta|=1\), and
\[
 2-2\Re(\bar\zeta z_T)=\|U_N^T-M_N^T\|_{2,\mathrm{tr}}^2
       \le D^2<95/10^6 .
\]
Thus \(A_T>A:=4/7-95/(2\cdot10^6)\). In all **59 finite dimensions**
\[
 E_N(c)>e^{-6c/7}A^2,\qquad E_N(1)>0.137,\qquad
 s_2>0.254,\quad s_8>0.556,\quad \chi_N\ge s_{64}>0.57138 .        \tag{F2}
\]
Here \(\chi_N\ge s_{64}\) follows from \(C_b^2\ge C_b\) in
[TRACE-723, (S1)](physical_native_plateau_shallow_critical.md).
The sufficient smallness threshold of TRACE-719 fails for every \(c>0\):
\(3e^{7c/2}A_cE_N(c)>108A^2>1\) since \(A_c\ge36\).
Neither that smallness nor \(\chi_N\le1/21000\) explains the known
deficits. This does **not** preclude either mechanism beyond this range,
and no fixed-coupling asymptotic is asserted.

**Rational guards.** Set \(x=6/7\) and \(L=\sum_{j=0}^6x^j/j!\).
Direct fraction arithmetic and the geometric tail give
\(40/17<L<e^x<L+x^7/(7!(1-x/8))<50/21\).
Then \((21/50)A^2>137/1000\) and for the three displayed shell bounds
\((h,b)=(2,254/1000),(8,556/1000),(64,57138/100000)\) one has
\(A>b+(1-b)(17/40)^{h/2}\). These imply (F2) by (F1).
