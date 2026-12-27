# Actual critical effective law at genuinely growing balanced degree

**Registry:** BGS-TRACE-1733. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Scope.** This is a separate extension of the degree-one/two critical-window-effective-channel theorem and the critical-two-copy-norm-profile proof. It covers the actual same-return conditional moment on every compatible deck for growing balanced degree \(r\), at the Heisenberg scale. It is an effective *operator* comparison, not a higher-degree Haar theorem nor a relative all-genus expansion. All constants in the proof are tracked in r; no fixed-degree estimate is used with a degree-dependent hidden constant.

## 1. Statement

Use the native centered Fourier table with 32 terms, \(p=41,N=p^n\), \(\beta=Nt\), and the actual complete balanced degree-r moment
\[
 \mathcal M_{h,m}^{(r)}=\Delta_m^{-1}\sum_{D_m x=h/N}
 \rho_r(B_m(x)W_{Jh}),\quad
 \rho_r(U)=\mathrm{Ad}(U^{\otimes r}),\quad
 \mathcal K_r=\operatorname{End}((\mathbb C^N)^{\otimes r}).
\]
Here \(\Delta_m=|\det(R^m-I)|\), \(D_m=R^m-I\); all operator norms are \(2\to2\) for normalized Hilbert--Schmidt norm. On the full base-constant fibre set \(D=\rho_r(M_N)\), \(C_v X=[\sum_{j=1}^r W_v^{[j]}, X]\) and define
\[
 G_{N,r}=\sum_v c_v C_v^*C_v,\qquad
 c_v=\tfrac12|g_v|^2+\sum_{u:\ Tu=v}\Re(\bar g_v g_u),\quad
 \bar G_{N,r}=\frac1{P_n}\sum_{j=0}^{P_n-1}D^jG_{N,r}D^{-j}.
\]
As above \(P_n=5p^{n-1}\), \(c_v>0\) (the two corrected terminal weights are \(.22/400^2\)), and \(\sum_v c_v=\sigma_g^2/2\). This exact positivity is degree-independent because each collective Weyl is the sum of commuting normal operators on distinct slots and is itself normal.

For any fixed \(B<\infty\), \(0<a<A<\infty\), uniformly whenever \(N\beta^2\le B,\ aN\le m\le AN\), integer \(r\ge1\) and \(r|\beta|\le b_0\) for a sufficiently small fixed \(b_0>0\), put \(L=\lceil N^{3/4}\rceil\). For all sufficiently large N there are absolute constants \(C>0,\ q<1\) (independent of r) such that, provided \(\beta^2 r^2 L\le 1\),
\[
\begin{split}
 \big\|\mathcal M_{h,m}^{(r)}-
      e^{-m\beta^2\bar G_{N,r}}D^m\rho_r(W_{Jh})\big\|_{2\to2}
 \ \le C\big[ &r^2\beta^2+mr^3|\beta|^3+q^{m-1}\\
               &+m r^4\beta^4L+m\beta^2 r^2N^{-1/8}
                    +\beta^2 r^2L\big] .
\end{split}                                                     \tag{1}
\]
In particular the error tends to zero uniformly for every sequence \(r=r_N=o(N^{1/16})\) in the critical range, including degrees tending to infinity. The comparison acts on the whole actual fibre of dimension \(N^{2r}\) with the actual closing Weyl, not its scalar trace or a substitute tensor power of a one-copy expectation.

Moreover for those \(r_N\), the corresponding **normalized scalar** even moment satisfies, uniformly in h,m,
\[
 \mathbb E_{h,m}|\operatorname{tr}_N(B_m(x)W_{Jh})|^{2r}
   = e^{-r\sigma_g^2m\beta^2}
         |\operatorname{tr}_N(M_N^mW_{Jh})|^{2r}+o(1),
                                                                  \tag{2}
\]
where \(\operatorname{tr}_N=\operatorname{Tr}/N\). The right comparison can itself tend to zero; (2) is only an absolute \(o(1)\), not a relative estimate. It does **not** control the unnormalized \(2r\)th trace moment, the trace norm of the degree-r superoperator, or the genus expansion of a Haar integral. No claim is made here of any growing-degree Haar spectral gap.

## 2. Uniform analytic bounds with degree dependence retained

The ordinary full-cover weighted transfer is \({\cal T}=e^{i\beta K}{\cal L}_0\), \({\cal L}_0f(x)=D f(Rx)\), \(K f=\sum_v g_v e(v\cdot x)C_vf(x)\). The weight is the same fixed anisotropic exponential in F6. For every integer r,
\(\|C_v\|\le2r\), hence \(\|K\|_w,\|K\|_{w^{-1}}\le C_0r\) uniformly, because the Fourier support, coefficients and every individual weight shift are fixed. The genuine real-\(\beta\) transfer is unitary in ordinary \(L^2(\mathbb T^2;\mathcal K_r)\) for any r, no matter its dimension. The bare weighted base shift still has \(\|Q{\cal L}_0Q\|\le20/21\), with Q excluding the whole base-zero cell P. Thus for \(\zeta=r|\beta|\le b_0\) the perturbation has norm \(O(\zeta)\); its first- and second-order Taylor remainders are \(O(\zeta^2)\), \(O(\zeta^3)\) by the exponential series, all with absolute constants. Select \(b_0\) so the Q block \(F=Q{\cal T}Q\) has norm \(\le q<1\) alongside the bare \(F_0\).

In the notation \(A=P{\cal T}P,\ B_0=P{\cal T}Q,\ C_0'=Q{\cal T}P\) (the subscript avoids confusing \(B_0\) with the phase-window constant), the exact expansions are
\[
 A=D-\tfrac12\beta^2PK^2PD+O(\zeta^3),\quad
 B_0=i\beta PK{\cal L}_0Q+O(\zeta^2),\quad
 C_0'=i\beta QKPD+O(\zeta^2).
\]
Replacing \(B_0 F^\ell C_0'\) by \(-\beta^2PK{\cal L}_0^{\ell+1}KPD\) costs \(C\zeta^3(\ell+1)q^{\max(\ell-1,0)}\), since both middle powers are contractions and the exact middle telescope costs \(O(\zeta\ell q^{\ell-1})\). The lag support calculation is a property of the unchanged **integer base-frequency** table, independent of r; only lag one survives. For \(x_j=P{\cal T}^jP\), ordinary unitarity on the constant initial input gives \(\|x_j\|\le1\). Its exact recursion
\(x_{j+1}=A x_j+\sum_{\ell=0}^{j-1}B_0F^\ell C_0' x_{j-1-\ell}\)
therefore has total Taylor error \(O(\zeta^3)\). It also gives \(\|x_j-Dx_{j-1}\|=O(\zeta^2)\). Replacing \(Dx_{j-1}\) by \(x_j\) in the leading lag term costs \(O(\zeta^4)\) since that term has norm \(O(\zeta^2)\). Exact metaplectic covariance then gives precisely \((I-\beta^2G_{N,r})D x_j\) as the effective term after combining the two opposite signs (see the native coefficient calculation). Because \(\|G_{N,r}\|\le4r^2\sum c_v\) and \(G_{N,r}\ge0\), replacing its truncated step by the positive exponential costs \(O(\zeta^4)\) and retains contraction. The first step has an \(O(\zeta^2)\) initial error and the subsequent per-step error is \(O(\zeta^3)\). Telescoping against contractions proves
\(\|x_m-(e^{-\beta^2G_{N,r}}D)^m\|\le C(\zeta^2+m\zeta^3)\).
No error is multiplied by the number of internal basis vectors.

The entire nonzero base-diagonal estimate has the same degree dependence. From ordinary-constant-data contraction and the Q recurrence, \(\|Q{\cal T}^jP\|\le C\zeta\). The exact first-P-visit formula gives \(\|Q{\cal T}^jQ\|\le q^j+C\zeta^2\), with another crossing factor \(B_0=O(\zeta)\). At a weighted nonzero base embedding \(\iota_k\) the first step \({\cal T}{\cal D}_h\iota_k\) carries the same bare factor \(e^{-|k|_\infty/20}\), with its P component \(O(\zeta)\) relative to this factor and Q component \(O(1)\). Hence its contribution back in the k diagonal at time m is at most \(C(\zeta^2+q^{m-1})e^{-|k|_\infty/20}\). The scalar sum over every integer k is dimension-free. The exact F6 matrix-valued partial trace remains valid for each finite r and N: the finite analytic matrix multiplier has absolutely convergent Fourier series, and the weighted full transfer has trace norm bounded by \(C N^{2r}e^{C \zeta}\), hence is trace class. But we bound its diagonal blocks in *operator* norm before summing, with no \(N^{2r}\) penalty. The base-zero block carries the actual right \(\rho_r(W_{Jh})\). This proves the \(C(\zeta^2+m\zeta^3+q^{m-1})\) raw time-ordered comparison.

## 3. Uniform many-leg arithmetic and genuine noncommutative homogenization

For a fixed native seed v the orbit average of \(C_{T^jv}^*C_{T^jv}\) is handled by expanding the sum of \(r\) left and \(r\) right unitary Weyl factors. It has \(2r\) identical diagonal-square terms, and a total of \((2r)(2r-1)/2\) pair terms with coefficients of modulus two after taking real parts. We bound each pair *separately*, irrespective of the degree.

As shown in the two-copy proof, **each** native seed has both split coordinates units at p. The translated length-L orbit versus its complete \(P_n\)-period mean is \(O(N^{-1/8})\) uniformly over all pure conjugation characters: for conductor \(p^s\), \(s\le n/2\) gives the elementary \(O(P_s/L)=O(N^{-1/4})\); \(s>n/2\) gives the F8 completion bound
\(O(N^{-1/8}+n^2\sqrt N/L)=O(N^{-1/8})\).
The full-period phase itself on high s is also \(O(N^{-1/8})\); zero is exact. A left/right pair on the same slot is just this pure adjoint character in a product Weyl basis. For distinct slots conjugate the pair by right multiplication by the fixed transposition of those slots, moving the right slot to the left's slot. This is a unitary on \(\mathcal K_r\) preserving the Hilbert--Schmidt norm; hence its bound is identical. No commutation of different paired bases is assumed.

A same-side pair is a mixed Weyl family \(W_v^*\otimes W_v\) on the two selected slots (or its right-multiplication version), tensored with identities on the other slots. Its operator norm as a left/right multiplier on normalized HS equals the corresponding physical multiplier norm, independently of r. Its length-L average is bounded by the 2-coordinate finite Weyl block and additive-energy estimate:
\((2N/L^2+(p/5)(1+16n)/L)^{1/4}=O(N^{-1/8})\).
The full-period norm, at \(L=P_n\), is \(O(((1+n)/N)^{1/4})=o(N^{-1/8})\). A shifted interval of dates is an invertible linear shift of all its Weyl coordinate labels and preserves the exact additive-energy estimate. The count is valid at length \(P_n\) itself (the dates \(0,\ldots,P_n-1\) have distinct points). These statements are independent of how many unused tensor slots there are.

Summing the \(O(r^2)\) pairwise operator-norm estimates with the *fixed* positive weights \(c_v\) gives, without diagonally commuting the pairs,
\[
 \sup_{j_0}\left\|L^{-1}\sum_{j=j_0}^{j_0+L-1}D^jG_{N,r}D^{-j}
                            -\bar G_{N,r}\right\|\le C r^2 N^{-1/8}.
\]
The complete average is over the actual period modulo N, since \(M_N^{P_n}\) is scalar and thus \(D^{P_n}=I\) for every degree. For the ordered product of \(m\) positive exponentials, each generator norm is \(O(r^2)\). On one block of L factors, the difference between the ordered product and the exponential of the sum has norm \(O((\beta^2r^2L)^2)\) whenever \(\beta^2r^2L\le1\). This follows by the same uniform absolute product expansion as in the two-copy theorem; its constants only use the uniform bound \(\beta^2\sum_{j\ {\rm block}}\|G_j\|\le C\beta^2r^2L\). Replacing this block exponential by \(e^{-\beta^2L\bar G_{N,r}}\) costs \(C\beta^2 L r^2N^{-1/8}\) by Duhamel and positivity. Contraction of every full block gives total error \(Cmr^4\beta^4L+Cm\beta^2r^2N^{-1/8}\), and a last short block costs \(C\beta^2r^2L\). That proves (1).

At bounded \(\beta^2N\) and \(m\asymp N\), the six error scales in (1) are
\[
 O(r^2/N),\qquad O(r^3/\sqrt N),\qquad O(q^{aN-1}),
 \qquad O(r^4N^{-1/4}),\qquad O(r^2N^{-1/8}),
 \qquad O(r^2N^{-1/4}),
\]
all tending to zero if \(r=o(N^{1/16})\). This condition automatically makes \(r|\beta|\le b_0\), \(\beta^2 r^2 L\le1\) eventually. All error constants have the claimed independence of r.

## 4. Normalized scalar moment comparison, including growing degree

Let \(d_r=N^{2r}\) be the dimension of \(\mathcal K_r\). The full-period generator has a simple scalar bulk in **normalized trace norm**:
\[
 d_r^{-1}\|\bar G_{N,r}-r\sigma_g^2I\|_1
                 \le C r^2\big((1+n)/N\big)^{1/4}.              \tag{3}
\]
To prove this directly, expand into the same \(2r\) square terms and \(O(r^2)\) pairs. The square terms give exactly \(2r\sum c_v I=r\sigma_g^2 I\). Each same-side mixed average has operator norm \(O(((1+n)/N)^{1/4})\) by the full-period block bound; its normalized trace norm is at most that. For an opposite-side averaged pure potential, in the conjugation chart it is a scalar diagonal weight on one Weyl label, other slots arbitrary. Cut conductor at \(S_n=\lfloor n/2\rfloor\); the number of low labels (including zero) is \(p^{2S_n}\), hence its fraction of each chart is at most \(1/N\). Above that cutoff the complete pure average has modulus \(\le2/P_{\lfloor(S_n+1)/2\rfloor}=O(N^{-1/4})\) by the untwisted half-conductor simple root count. The unitary recoupling to any distinct left/right pair preserves trace norm. Thus each pure pair has normalized trace norm \(O(N^{-1/4}+1/N)\). Summing separately over all pairs and the fixed c_v gives (3). No spectral assertion about the low-lying levels of the growing-degree generator is needed.

For \(T=m\beta^2\), Duhamel in trace norm between the two nonnegative generators gives
\[
 d_r^{-1}\|e^{-T\bar G_{N,r}}-e^{-Tr\sigma_g^2}I\|_1
 \le T\,d_r^{-1}\|\bar G_{N,r}-r\sigma_g^2I\|_1
\]
because the flanking exponentials are contractions. With \(T\) bounded at the stated clocks, the RHS tends to zero for \(r=o(N^{1/16})\). Use \(U_0=D^m\rho_r(W_{Jh})\), unitary on \(\mathcal K_r\); the normalized trace against \(U_0\) is bounded by normalized trace norm, and against the operator-norm error (1) by that operator norm. The exact character identity
\[
 d_r^{-1}\operatorname{Tr}_{\mathcal K_r}\rho_r(V)
       =|\operatorname{tr}_NV|^{2r}
\]
for each physical matrix V proves (2). The absolute normalization matters: replacing the normalized trace by the ordinary trace costs \(N^{2r}\) and is not justified by these arguments. The growing-degree comparison is not a uniform-in-r Haar design or a controlled Weingarten topological expansion. It is an actual critical complete operator result for degrees growing polynomially with N, and a separate *absolute normalized* moment result. It cannot be used to infer a fixed characteristic from deck averages.

## 5. Dependencies and limits

The physical ingredients are F6 weighted cover/partial trace, TRACE1609 native coefficient/variance and scalar bare period, F8 incomplete primitive character estimate, the audited long-orbit restricted additive-energy packet and the critical-window-effective-channel proof. The new ingredient is explicitly retaining every degree power in their analytic and four-leg/general-pair bounds. This does not resolve any higher-degree Haar coercivity or the literal globally growing dimensionless coupling as \(N\to\infty\). It does not duplicate the separate polynomial-clock strong growing-genus transfer result; that concerns a different norm, time scale and actual Haar comparison.
