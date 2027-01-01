# One free native deck pin, coset conditioning, and what the opposite-pin identity actually says

Use the actual fixed-coupling first-trace roots and the two genuine complete all-alignment observations of `native_all_target_relative_contact_signed_column_total_variation.md`, SHA256 `25b897626953563968ba19a9ec35b2bc2e1d1b72ddde815f6bd66439097836b9`. This is a finite Fourier consequence of that column theorem, not an independence assumption on the two native orbit phases. Let \(G=\operatorname{Fix}L^m\), \(\Gamma=\widehat G\), \(AN\le m\le BN\), \(u\ge K\log(3N)\), \(D\) distinct covered dates, \(T>0\), and \(M=\max(T,u)\). We write \(\beta_z=0\) for nonprimitive roots in this note. For every \(w\), choose a test \(h_w\) of its complete contact record with sup norm at most one, zero unless \(D\ge T\), and a finite first-shore multiplier \(J_w\) of uniformly bounded Wiener norm. These choices must not change with the *averaged output frequency* in each estimate, but they may otherwise depend on \(w\) and the fixed first pin \(\chi\). Define
\[
 c_\chi(w)=\sum_z\beta_z\chi(z)J_w(z)h_w(\mathscr R(z,w)),\qquad
 S(\chi,\rho)=\sum_w\overline{\beta_w}\rho(w)c_\chi(w).
\]
The actual nonradical displacement restriction \(z-w\notin K_N\) may be included: for each fixed \(w\) its indicator has Wiener norm at most two, since a subgroup-coset indicator has norm one. The additional distinct-geometric restriction is exactly the absence of a full-length contact at *every* offset and can be included in the record function. Thus the statements apply directly to the contact tail of the native distinct/nonradical sector, not just to unrestricted ordered pairs.

**One genuinely free frequency.** For **each fixed** first pin, especially the original \(\chi=1\), the prior theorem gives \(\sup_w|c_\chi(w)|\le C_B N e^{-cM}\). Plancherel on the true second Bloch group gives
\[
 \mathbb E_{\rho\in\Gamma}|S(\chi,\rho)|^2
       =\sum_w|\beta_w|^2|c_\chi(w)|^2\le C_B N^2 e^{-2cM},       \tag{1}
\]
because the total actual squared-modulus primitive mass is \(1+O(e^{-c'm})\). This is an all-pair signed coefficient evaluated at actual deck pins, with neither the first pin, the map nor the coupling randomized. It does average the second pin. For every threshold \(t>0\) the fraction of outputs with modulus at least \(t\) is bounded by the right side divided by \(t^2\).

For any subgroup \(K\subset G\), its annihilator \(H=K^\perp\subset\Gamma\), and any prescribed coset \(\rho_0H\), restriction of the same average has the **exact** right side
\[
 \mathbb E_{\rho\in\rho_0 H}|S(\chi,\rho)|^2
  =\sum_{a\in G/K}\left|\sum_{w\in a}\overline{\beta_w}
                               c_\chi(w)\rho_0(w)\right|^2
  \le |K|\, C_BN^2e^{-2cM}.                                      \tag{2}
\]
This is finite character orthogonality followed by Cauchy–Schwarz on each coset, not pointwise dominance of means. On the true arithmetic radical \(K_N=G[N]\), \(|K_N|\le N^2\) by containment in the \(N\)-torsion of the two-torus (TRACE1958 §2). It follows that even the conditional mean square with the true restriction \((\chi\rho)|_{K_N}=1\) is \(\le C_B N^4e^{-2cM}\) for each \(\chi\). One can consequently average these estimates over any input-pin distribution if the outputs retain the indicated conditional uniform law (or up to a bounded density factor). **Being opposite on the radical is not being opposite on the entire group.**

**Exactly opposite pins.** If the record and test are fixed independently of \(\chi\) and \(\rho\) before the average, orthogonality also gives
\[
 \mathbb E_{\chi\in\chi_0H} S(\chi,\overline\chi)
 =\sum_{z-w\in K}\beta_z\overline{\beta_w}\,\chi_0(z-w)
             J_w(z)h_w(\mathscr R(z,w)).                           \tag{3}
\]
For \(K=K_N\) and the *nonradical* test the right side is identically zero at every finite dimension. This is a **signed mean**, not an absolute error bound or an RMS estimate on the diagonal line. In fact for individual-displacement subtotals \(C(v)=\sum_w\beta_{w+v}\overline{\beta_w}J_w(w+v)h_w(\mathscr R(w+v,w))\),
\[
 \mathbb E_{\chi\in\chi_0H}|S(\chi,\overline\chi)|^2
       =\sum_{b\in G/K}\left|\sum_{v\in b} C(v)\chi_0(v)\right|^2,  \tag{4}
\]
a distinct object left uncontrolled by (1). If instead one selects unextracted exact full-length matches, the original point \((1,1)\) equals \(m\sum|\beta_w|^2\asymp m\) even though (1) at \(T=m\) is exponentially small. This is a true physical example of a distinguished exception, not evidence against the unmarked residual after diagonal subtraction. The point \((1,1)\) is neither an obligatory typical value in (1) nor determined by the zero in (3).
