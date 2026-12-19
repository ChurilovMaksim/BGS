# The marked rotation ramp and a difference of two resonant remainders

Use the original \(U=KM\) and its uncut three-strip return from
**BGS-TRACE-852.**
[the pointwise rotation theorem](physical_native_pointwise_rotation_diagonal.md).
Write \(K_Q=QUQ|_Q\) to distinguish the hidden compression from the kick.
All norms below on matrix coefficients are ordinary operator norms except
where a normalized Hilbert--Schmidt norm is specified. We use the
[resonant spectral-diagonal normalization](physical_native_resonant_stationary_constant.md).
There is no assertion of the sign of either remainder separately.

## Mark a single trace and rotate exactly

For a complex matrix \(A\) with \(\|A\|\le1\) set
\(U_s=e^{isA}U\) and use its analytic Schur return \(\Phi_s\) near \(s=0\).
For a rooted coordinate word \(C\) of length \(k\) define
\[
 b_{C,m}(A)=[w^m]\left.\partial_s
                \prod_{\ell=0}^{k-1}(\Phi_s(w))_{x_\ell,x_{\ell+1}}
                        \right|_{s=0}.
\]
It is complex-linear in \(A\) and unchanged under cyclic rotation.
Differentiating Schur trace/logarithm gives
\[
 \operatorname{Tr}(AU^m)-\operatorname{Tr}(K_Q^{m-1}QAUQ)
        =i^{-1}\sum_{k\le m}k^{-1}\sum_C b_{C,m}(A).
\]
Thus the rotation diagonal of this marked trace is
\[
 D_m(A)=\sum_{k\le m} k^{-2}\sum_C \ell(C)|b_{C,m}(A)|^2,
\]
where \(\ell(C)\) is the number of distinct rooted rotations.
For \(A=I\) the marked coefficient is \(im[w^m]f_C\);
hence \(D_m(I)\) is the unmarked rotation diagonal. For general \(A\)
only the upper bound \(\ell(C)\le k\) will be needed. The hidden marked
trace is exponentially small for \(m\asymp N\), uniformly \(\|A\|\le1\),
since its bound is \(\|K_Q^{m-1}\|_1\|A\|\le C N\rho^{m-1}\).
This is an internal Schur adjustment of \(U\), not a change of map.

## The marked double pole

For a fixed base angle \(\theta\) use the matrix
\(B_{s,t}(z)=\Phi_s(e^{i\theta}z)\circ
\overline{\Phi_{\bar t}(e^{i\theta})}\). The mixed derivative of
\(-\log\det(I-B_{s,t}(z))\), at zero mark parameters, is
\[
 G(z)=\operatorname{Tr}(R B_{st}+R B_t R B_s),\qquad
 R=(I-B_{0,0}(z))^{-1}.
\]
Here and below derivatives are evaluated at \(s=t=0\).
Exact angular Parseval gives
\[
 [z^m]\int G(z)\,\frac{d\theta}{2\pi}
            =\sum_{k\le m} k^{-1}\sum_C |b_{C,m}(A)|^2
            \ \ge D_m(A).
\]
The derivative normalization above already contains division by \(m\);
no extra time factor multiplies this last coefficient.

For any fixed \(\epsilon>0\), shrink the uniform outer disk if needed.
The literal power bound \(\|K_Q^j\|\le\min(1,C\sqrt N\rho^j)\) gives,
by splitting its resolvent series at \(C_0\log N\),
\(\|(I-wK_Q)^{-1}\|\le C_\epsilon N^\epsilon\) there.
Differentiating the Schur formula at zero gives
\(\|\dot\Phi_s(w)\|\le C_\epsilon N^{2\epsilon}\), uniformly in \(A\)
with \(\|A\|\le1\). Entrywise products are diagonal tensor compressions,
so \(\|B_s\|,\|B_t\|\le C N^{2\epsilon}\),
\(\|B_{st}\|\le C N^{4\epsilon}\).
Derivatives here are taken **at zero**; no uniform holomorphic mark
neighborhood is required for \(\Phi_s\).

Use the simple analytic branch \(\lambda(z)\) and rank-one spectral
projection \(P_{\rm sp}(z)\) of the base matrix at \(z=1\).
Write \(R=P_{\rm sp}/(1-\lambda)+R_\perp\) there, and set
\(\mu=\lambda_z(1)=N/d+O(d^{-1})\).
The numerator of the double pole is
\(\operatorname{Tr}(P_{\rm sp}B_tP_{\rm sp}B_s)=\lambda_t\lambda_s\),
where \(\lambda_s=\operatorname{Tr}(P_{\rm sp}B_s)\). At \(z=1\)
one has \(\lambda_t=\overline{\lambda_s}\) because the left and right
constant eigenvectors are the same and the second mark is conjugated.
The Laurent principal double coefficient is consequently
\(|\lambda_s(1)/\mu|^2\); the simple coefficient has size \(O(N^{4\epsilon})\)
by the rank-one trace, uniform analytic bounds, and Cauchy on a
fixed neighborhood. After subtraction of these two principal parts
the remainder is analytic \(O(d N^{4\epsilon})\) on a fixed larger
disk, using the pointwise theorem's uniform inverse away from \(1\).
For some \(r_0>1\) this gives
\[
 D_m(A)\le (m+1)\int
           |\lambda_s(1)/\mu|^2\,\frac{d\theta}{2\pi}
            +O(N^{4\epsilon}+dN^{4\epsilon}r_0^{-m}).
\]
We take \(\epsilon<1/8\). Only the unmarked theorem uses a proper-period
error to obtain equality; the upper bound suffices for all other marks.

## The leading mark and the residual identity

For invertible \(U_s\) the exact block determinant is
\[
 \det\Phi_s(w)=(-1)^q w^d \det U_s\,
 \frac{\det(wI_Q-Q U_s^{-1}Q|_Q)}
      {\det(I_Q-wQ U_s Q|_Q)},\qquad q=N-d.
\]
It follows from the Schur complement of \(wU_s-Q\); it does not
require \(U_s\) to be unitary for nonreal or non-Hermitian marks.
At \(s=0, |w|=1\), use \(QU^{-1}Q=K_Q^*\) and differentiate.
For the constant eigenmode of \(B\) at \(z=1\),
\[
 d\lambda_s(1)
 = i\left[\operatorname{Tr}A+
   \sum_{j\ge0}w^{j+1}\operatorname{Tr}(K_Q^jQAUQ)
   +\sum_{j\ge0}w^{-j-1}\operatorname{Tr}((K_Q^*)^j Q U^*A Q)
 \right].
\]
The normalized Hilbert--Schmidt geometric bounds for \(K_Q^j\)
make both normalized traces summably bounded, uniformly for \(\|A\|\le1\).
Thus the bound above gives \(D_m(A)=O(N)\) for all these \(A\) at \(m\asymp N\).

At fixed resonant divisor \(g\), take \(A=C_h=W_h K W_h^*K^*\)
as in the [resonant spectral-diagonal calculation](physical_native_resonant_stationary_constant.md).
For \(h\ne0\), \(\mathrm{tr}_N C_h\to0\) by [TRACE-804](physical_native_critical_directed_sector_profile.md), §1.
For each fixed \(j\), the two normalized masked traces in the displayed
series also vanish: soften the finitely many masks in normalized
Hilbert--Schmidt norm, then apply the fixed-time marked graph cutoff.
The echo is isotopic to the identity, and the two products have
respectively homology \(T^{j+1}\) and \(T^{-(j+1)}\), neither the
identity. Their analytic canonical maps therefore have fixed sets
of area zero. Take \(N\to\infty\) before the softening width shrinks,
and then the series tail tends to zero by the uniform open-block
bound. Hence \(\lambda_s(1)=o(1)\) uniformly in \(\theta\), for each
nonzero \(h\) of the fixed finite group; \(D_m(C_h)=o(N)\).
For \(h=0\), the unmarked theorem gives \(D_m(C_0)=m+O(e^{-cN})\).

The residue marks \(A_\rho=K_\rho K^*\) are the exact Fourier inverse
of \(C_h\) on the group of \(g^2\) shifts. Applying Parseval to each
complex-linear \(b_{C,m}(A)\) gives
\(\sum_\rho D_m(A_\rho)=g^{-2}\sum_h D_m(C_h)\).
For every fixed \(g\) it follows that the rotation diagonal in the
cross-residue observable is
\[
 D_m(I)-\sum_\rho D_m(A_\rho)=(1-g^{-2})m+o(N)
\]
uniformly at its Heisenberg clocks. The uniform \(O(N)\) bound on the
group average controls the tail of large divisors by the clock density,
exactly as in the resonant spectral calculation. All \(A_\rho\) have
operator norm at most one by Fourier inversion of unitaries; even a
polynomial number of hidden marked corrections stays exponentially small.

Consequently on \(5\mid m\) the canonical Schur cross-residue rotation
diagonal tends to \((4/5)(1722/1723)\), whereas its spectral same-index
piece tends to \((8/15)(1722/1723)\). The full physical cross-residue
observable is common to the two decompositions. Its spectral
unlike-index remainder **minus** its Schur nonrotation remainder
therefore tends to
\[
 \frac4{15}\frac{1722}{1723}=\frac{2296}{8615}.
\]
This is a difference of two still uncontrolled signed remainders,
not the value of either one. It gives no sign of the physical total.
