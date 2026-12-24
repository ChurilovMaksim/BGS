# Pressure-normalized half-clock seam and uniform prefix operator convergence

**Stable claim:** BGS-TRACE-1226

Retain the independently audited fixed-point Fredholm estimate and selected raw prefix Gram from native_positive_first_half_clock_seam_prefix_gram.md, and the exact pressure factorization from native_w6_exact_scalar_pressure_matched_factorization.md.

## 5.  Pressure-normalized fixed classical half-seam and uniform quantum/classical prefix operator convergence

Use the independently audited generalized scalar-pressure factorization
\(\texttt{native_w6_exact_scalar_pressure_matched_factorization.md}\):
\[
 Z_{\rm match}=R(a_h x,T,T')\,\widetilde L_h(x,T,T'),
 \qquad a_h=e^{P_h},\quad |P_h|=O(h^2),\quad h=(2\pi N)^{-1},
\]
and \(\|\widetilde L_h-\widetilde L_0\|_{\rm analytic}=O(N^{-\delta})\) on a fixed tridisk of radius greater than 1. All source marginals equal 1, and the pressure \(P_h\) is real. These results were independently checked before using them here, including the all-period normalized classical transfer sum and exact physical coding-boundary comparison. The heavy factor relative to \(R(x,T,T')\) now has exact zero-numerator-shell cumulative \(C_N(M)=e^{MP_h}\) for \(M\ge0\); this is still \(1+O_B(N^{-1})\) on \(M\le BN\).

The same derivation (1) for the pressure light \(\widetilde L_h\) replaces the constant \(2\) in the bracket by \(2a_h\), because the small-degree universal term being subtracted is now \(-a_h x(1-T)(1-T')\). The actual period-one GC estimate and the bare computation prove positivity uniformly as before. Alternatively, by the fixed analytic convergence,
\[
 \widetilde A_{1,h}:=\partial_t\widetilde L_h(1,t,t)|_{0}
   =\widetilde A_{1,0}+O(N^{-\delta}),
 \quad \widetilde A_{1,0}>0:
\]
positivity of the classical coefficient follows exactly from §§1–2, using \(K_0\), and the scalar \(a_0=1\). The fixed positive classical constant includes actual nonlinear classical Gaussian monodromies, not just the bare cat. All seam and coefficient bounds in the whole two-single feedback apply unchanged to this pressure split. Thus (A) strengthens to the fixed coefficient statement
\[
 V_{2,\{d_*\}}=\frac43\widetilde A_{1,0}(u_N-1)
       +O\big((1+u_N)N^{-\delta'}\big),\qquad
 \delta'=\min(1,\delta)>0 .
 \tag{B}
\]
The exact cumulative \(e^{(m-d_*)P_h}\) should be retained if resolving \(O(N^{-1})\) relative pressure effects on an amplified seam; it differs from1 by \(O(N^{-1})\) here, already accounted for in (B). This gives a genuine fixed classical susceptibility for the selected native early-clock feedback, not a numerical fit.

There is also uniform **operator-norm quantum-to-classical convergence of the actual matched prefix Gram**. This complements, rather than duplicates, the separately audited matched-prefix Toeplitz trace-norm law and nonconstant symbol in \(\texttt{native_unmatched_prefix_gram_completion_excess_observable.md}\) §§5–6. Let \(d_s=(1-T)(1-T')\), \(J_{p,h}=[x^p](Z_{\rm match}-1)/d_s\) interpreted as the p×p prefix matrix, and \(J_{p,0}\) its classical Gaussian analogue. With
\[
 J_{R,a}:=\frac{R(a x,T,T')-1}{d_s}
           =\frac{a x}{(1-a x)(1-a xTT')},
\]
the degree-p matrix is \(a^p I_p\). The exact identities
\[
 J_h=J_{R,a_h}\widetilde L_h+(\widetilde L_h-1)/d_s,\quad
 J_0=J_{R,1}\widetilde L_0+(\widetilde L_0-1)/d_s
\]
give
\[
 J_h-J_0=(J_{R,a_h}-J_{R,1})\widetilde L_h+
      J_{R,1}(\widetilde L_h-\widetilde L_0)
      +(\widetilde L_h-\widetilde L_0)/d_s .
\]
For \(p\le BN\), \(|a_h^p-1|\le C_B/N\), and multiplying shifted coefficient matrices by any monomial \(x^aT^uT'^v\) is a row and column isometric embedding (then restriction), of operator norm at most the original matrix norm. The uniformly analytic light factor has bounded absolute coefficient \(\ell^1\) norm on a smaller fixed radius. Its difference from the classical factor has \(\ell^1\) norm \(O(N^{-\delta})\) there by Cauchy. The divided difference has the same bound on a still smaller fixed radius because both one-source margins vanish: express the quotient by the mixed derivative integrated on straight segments from each source 1 to its variable, bounded by Cauchy on a larger fixed tridisk. Hence for every fixed \(B\),
\[
 \sup_{1\le p\le BN}\|J_{p,h}-J_{p,0}\|_{\rm op}
                    \le C_B N^{-\delta'} .                 \tag{C}
\]
This compares the actual finite-\(N\) matched Gram with the full phase-free classical Gaussian matched Gram at the *same* prefix degree, uniformly even at degree proportional to \(N\), rather than only a weak empirical spectral law. It does not compare the entire unmatched \(M_p=A_pA_p^*-J_{p,h}\) to a classical prefix aggregate: \(A_p\) retains all physical interference. The separately established Toeplitz negative bulk/inertia obstruction therefore has a stronger uniform classical reference, but the physical rank-one direction and its indefinite completion-excess/seam pairing still require control.

Independent audit requested for these two pressure-normalized refinements (B),(C); no separate claim of a new Toeplitz distribution theorem.
