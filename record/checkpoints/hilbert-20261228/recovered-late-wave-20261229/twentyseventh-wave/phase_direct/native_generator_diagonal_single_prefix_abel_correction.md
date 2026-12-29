# A single initial finite native return budget controls every shifted block and the full positive Abel statistic

**Correction to TRACE-1970, not an estimate of the missing native budget.** In §3 of the statement (numbered item 3 before “Proof”) of `native_eigenvector_intensity_overlap_positive_abel_bridge.md`, the sentence “Conversely such a finite-band average without control of the tail does not itself justify (3)” is incorrect **for the initial positive return sum explicitly displayed there**, namely the sum over \(1\le d\le bN\). One fixed \(b>0\) suffices; no independent tail hypothesis is required. The initial interval and the unshifted time zero are essential to this deduction; an upper bound on one isolated positive-time band disjoint from zero is not being substituted. The original equivalence of the weighted microscopic cap with the central Poisson/Abel integral and its sufficient implication for unweighted microscopic pair tightness are correct. Nothing here proves that the true initial budget is bounded.

## A positive-definite window inequality

Let \(\mu\) be a positive finite measure on the circle, and suppose all its Fourier coefficients \(c_n=\int z^n\,d\mu\) are real and nonnegative. Then \(c_{-n}=c_n\). For any integer \(H\ge1\), set
\[
 A(H)=c_0+2\sum_{1\le n<H}c_n,\qquad
 F_H(z)=H^{-1}|1+z+\cdots+z^{H-1}|^2.
\]
The coefficients of \(F_H\) are \(t_H(n)=(1-|n|/H)_+\). Positivity in the *spectral* variable gives
\[
 \left|\sum_{|n|<H}t_H(n)c_{j+n}\right|
 =\left|\int z^j F_H(z)\,d\mu\right|
 \le\int F_H\,d\mu=\sum_{|n|<H}t_H(n)c_n\le A(H).                 \tag{1}
\]
Positivity of the *time coefficients* permits discarding terms: if \(I\) is any \(H\) consecutive integer dates and \(j\) is an integer midpoint (either permissible midpoint for even \(H\)), then \(|n-j|\le H/2\) throughout \(I\), so
\[
               \sum_{n\in I}c_n\le2A(H).                              \tag{2}
\]
Cover arbitrary intervals of length \(L\) by at most \(\lceil L/H\rceil\) such blocks. This gives linear rather than merely polynomial growth of the complete tail. In particular for every \(0<r<1\), covering the positive dates by contiguous \(H\)-blocks gives
\[
  c_0+2\sum_{n\ge1}r^n c_n\le
             c_0+\frac{4A(H)}{1-r^H},
 \qquad c_0+2\sum_{n\ge1}r^n c_n\ge r^{H-1}A(H).                  \tag{3}
\]
All sums are finite or absolutely convergent since \(|c_n|\le c_0\). The proof requires both signs of positivity; it is not valid for an arbitrary nonnegative list supplied without positive definiteness.

There is also a direct spatial proof of the cap. Every translate of \(F_H\) has integral at most its unshifted integral by the nonnegative Fourier coefficients. On an arc of angular radius \(1/H\) about its center the translate is at least \(4H/\pi^2\), using the elementary sine quotient, including its limit at zero. Thus
\[
 \sup_\phi\mu\{ |\arg z-\phi|_{\mathbb T}\le1/H\}
     \le\frac{\pi^2}{4H}A(H).                                      \tag{4}
\]
This is the translated Fejér version even if only an arc cap, rather than all shifted time sums, is needed.

## Exact native consequence

Take the literal generator basis \(e_i\), Floquet eigenbasis \(\psi_a\), and the TRACE-1970 measure \(\mu=\sum_{a,b} (\sum_i|\langle e_i,\psi_a\rangle|^2|\langle e_i,\psi_b\rangle|^2)\delta_{z_a\bar z_b}\). Its coefficients are \(c_n=T_N(n)=\sum_i|\langle e_i,U_N^n e_i\rangle|^2\), hence meet both hypotheses, and \(c_0=N\). For any fixed \(a,b>0\), set \(r=e^{-a/N}\) and \(H=1+\lfloor bN\rfloor\), so both constants in (3) are uniform in \(N\). Consequently the following are equivalent:

1. \(\sum_{1\le n\le bN}T_N(n)=O(N)\) for **one** fixed \(b>0\);
2. \(\sup_{j\in\mathbb Z}\sum_{n=j}^{j+\lfloor cN\rfloor}T_N(n)=O_c(N)\) for **each** fixed \(c>0\);
3. the full central normalized positive Abel statistic \(1+(2/N)\sum_{n\ge1} e^{-an/N}T_N(n)\) is bounded for one, equivalently every, fixed \(a>0\);
4. the \(C/N\)-arc masses of the native eigenvector-intensity overlap measure are uniformly \(O_C(1)\) over their center for any (or one) fixed positive \(C\), as in TRACE-1970.

(1)–(3) follow from (2)–(3) and positivity, and (4) follows by (4) and fixed interval covering or by TRACE-1970's positive Poisson spatial comparison. Conversely that comparison gives (3) from (4). In particular a candidate proof need control only the **literal** positive prefix (1), including its coherences; it need not estimate dates beyond the first chosen multiple of the Heisenberg time. The known unconditional logarithmic-clock budget does not reach this order of magnitude.

**Separated-band guard.** Among general positive measures the conclusion fails if the initial prefix is replaced by one remote band of length proportional to \(N\). For \(d_N\to\infty\), \(d_N=o(N)\), take a positive density \(N F_{d_N}(e^{it})\,dt/(2\pi)\). Its time coefficients are \(N(1-|m|/d_N)_+\): the entire remote band \([N,2N]\) vanishes exactly, whereas \(A(N)/N=d_N\). This is only an abstract positive-definite control; the measure is continuous and is not claimed to come from a native finite unitary. A failure to control a remote interval is different from the false statement about the initial interval in TRACE-1970. The universal window inequality is elementary Fejér positivity; no priority or new fixed-map asymptotic value is claimed.
