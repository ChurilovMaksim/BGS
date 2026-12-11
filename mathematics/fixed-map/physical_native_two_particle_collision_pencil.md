# Collision-free two-particle pencils for the native coherent trace remainder

**BGS-TRACE-468 (scoped).**

Keep all hypotheses of the [signed renewal bridge](physical_native_disjoint_renewal_bridge.md).
For the literal odd-dimensional native operator \(U\), let \(R_*(1)\) be the coherently summed maximal charge sector, as there. Put
\[
 V_+=\overline U,\qquad V_-=\overline U^{\,\mathsf T},
 \qquad A_\pm(z,w)=(I-zU)\otimes(I-wV_\pm).
\]
Here overline is entrywise conjugation; \(z,w\) are independent formal variables, not conjugates. Let \(P_D\) project onto the coincidence subspace spanned by \(\{|x,x\rangle\}\), and \(Q_D=I-P_D\). Interpret all compressed determinants on the indicated range, not on the full singular compression.

There is a constant \(C\) such that for sufficiently small absolute \(c>0\), \(1\le m\le c\log N\),
\[
\begin{split}
|\operatorname{Tr}U^m|^2-R_*(1)
={}&m^2[z^mw^m]\left(
\log\det\nolimits_{Q_D} (Q_D A_+ Q_D)+
\log\det\nolimits_{Q_D} (Q_D A_- Q_D)\right)\\
&+m^2\sum_x|(U^m)_{xx}|^2+
\frac{m^2}{2}\sum_{x,y}
\left|\sum_{a=1}^{m-1}(U^a)_{xy}(U^{m-a})_{yx}\right|^2
+O(C^{2m}/\sqrt N).
\end{split}
\]
The two explicit counterterms are nonnegative. The true two-particle mixed log determinants still have unknown signs. No microscopic statistics or signed maximal-sector bound follows.

## Exact compression before estimating any error

Identify the diagonal subspace with the one-particle coordinate labels. For either sign, the exact bivariate matrix coefficients of \(P_DA_\pm^{-1}P_D\) are
\[
P_DA_\pm^{-1}P_D= I_D+D_z+D_w+T^\pm(z,w),
\]
where \(D_z=\operatorname{diag}\big(\sum_{a\ge1}z^a(U^a)_{xx}\big)\) and \(D_w\) is the corresponding diagonal series of \(V_\pm\). In particular \(D_w\) is independent of the sign. The mixed kernel is exactly \(T^\pm\) of the signed renewal bridge. Jacobi's complementary-minor identity (or the formal Schur determinant) gives
\[
\det\nolimits_{P_D}(P_D A_\pm^{-1}P_D)=
\det\nolimits_{Q_D}(Q_D A_\pm Q_D)/\det A_\pm .
\]
This holds over the formal power series ring because the relevant matrices have identity constant term, and is also an exact analytic identity near \(z=w=0\). The log of \(\det A_\pm=(\det(I-zU)\det(I-wV_\pm))^N\) has no mixed coefficients.

## Local error accounting and explicit corrections

The [native one-sign contour](physical_native_identified_path_kernel.md) gives \(|(U^a)_{xy}|\le C^a/\sqrt N\) for true gap powers. A degree-\((a,b)\) factor from \(T^\pm\) is entrywise \(C^{a+b}/N\). A degree-\(a\) single-coordinate factor is diagonal and at most \(C^a/\sqrt N\). In a cyclic trace with \(k\ge1\) transfer factors and \(s\ge1\) diagonal factors there are at most \(k\) independent site labels. The total is bounded by \(C^{2m} N^{-s/2}\) at coefficient \((m,m)\), including free-site sums. Terms with only diagonal factors have one free site, so \(s\ge3\) costs \(C^{2m}/\sqrt N\) as well. The number of ordered factor choices and allocations of degrees is exponential in \(m\): at each step record the nonempty set of variables used (at most three possibilities), and for each variable allocate its total \(m\) among its positive-degree factors (at most \(2^{m-1}\) choices). The maximum number of factors is \(2m\); polynomial prefactors are absorbed by the exponential constant.

The sole leading difference between the two log coefficients is the \(s=2\) term with one diagonal factor of each type, which gives
\[
[z^m w^m]\left(\operatorname{Tr}\log(I_D+D_z+D_w+T^\pm)
-\operatorname{Tr}\log(I_D+T^\pm)\right)
=-J_m+O(C^{2m}/\sqrt N),\qquad J_m=\sum_x|(U^m)_{xx}|^2 .
\]
There are two orders for the cross pair and the log coefficient is \(-1/2\). The uncompressed renewal identity counts its rank-one and rank-two cuts only once. Its explicit reverse correction is \(-[z^mw^m]\operatorname{Tr}T^- + [z^mw^m]\operatorname{Tr}((T^-)^2)/2\); the first coefficient is \(J_m\), and the second is the displayed squared site-pair sum, by replacing the negative lag \(b\) by \(m-b\) and collecting the independent two gap compositions. Substitution of both compressed logs therefore leaves \(2J_m-J_m=J_m\), proving the claim. For \(m=1\) the mixed compression coefficients vanish exactly, the rank-two term is empty, and the original nonmaximal sector is exactly \(J_1\).

The trace log of the compressed pencil is an observable on genuine two-particle paths constrained to avoid simultaneous position coincidence at intermediate steps of the pencil. This does not turn the original two-time combinatorics into an independent-particle probability law, nor does it justify taking a logarithm at either formal variable equal to one.
