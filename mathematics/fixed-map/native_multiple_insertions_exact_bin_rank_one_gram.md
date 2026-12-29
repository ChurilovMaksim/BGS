# Exact actual rank-one phase-bin Gram law for common-source multiple fixed-point insertions

Keep the original literal zero-character native map \(F=C_\tau L,\ \tau=10^{-80}\), \(N=41^n\), unchanged canonical squared tent \(w\), and exact full W6 primitive traces. Inherit the geometric construction and the complete fixed-\(k\) source and site-set definitions of `native_multiple_fixed_point_insertions_polynomial_signed_compensation.md`, and the audited local amplitude factorization and isolated log-discrepancy \(D_r\) of `native_multiple_insertions_internal_cross_bin_compensation.md`. In particular \(k\ge1\) is fixed, \(r=\lceil\log N/\log\lambda_p\rceil+b\), \(d=m-kr\), \(B\) is the original two-sided aperture, and \(\mathcal H_d\) is the original retained geometric source family. There are exactly eight originally prescribed circular bins of the summed local ribbon angle, no new phase sample or changed selection. Let \(\kappa_k>0\) be the original fixed site separation constant (for \(k=1\) its value is immaterial), \(\ell=\lfloor\kappa_k d\rfloor\), and \(\rho_\eta=\Lambda_\eta^{-1}\).

For a source \(\eta\) and its true target bin \(a=0,\ldots,7\), set \(T_{\eta,a}=\sum_{S\in\mathcal L_{\eta,a}}\beta_{\gamma(\eta,S)}\). Define the exact signed \(8\times8\) bin-pair matrix of normalized canonical clock sums by
\[
 J_{ab,N}^{(k)}
 ={1\over N^2}\sum_{m\in I_N} w(m/N)m^2
  \sum_{\eta\in\mathcal H_d}
  \left[T_{\eta,a}\overline{T_{\eta,b}}-
       {\bf1}_{a=b}\sum_{S\in\mathcal L_{\eta,a}}|\beta_{\gamma(\eta,S)}|^2\right].
 \tag{1}
\]
Every pair represented here consists of two distinct actual geometric primitives of period \(m\) with the same recovered source; the same-target diagonal is removed when \(a=b\). The root factors \(m^2\) remain exactly as in the original construction.

Put
\[
 M_d=d\sum_{\eta\in\mathcal H_d}\rho_\eta,\qquad
 W_{k,N}={1\over N^2}\sum_{m\in I_N} w(m/N)m^2
                    d^{2k-1}\lambda_p^{-kr} M_d .
\tag{2}
\]
This is a positive actual physical normalization, entirely determined by the unchanged true retained source weights. The previous positive-source estimate gives \(M_d\asymp_k1\) uniformly, so \(W_{k,N}\asymp_k N^k\). No convergence of \(M_d\) or of \(N\lambda_p^{-r}\) is assumed.

**Theorem.** There is a fixed positive amplitude integral \(A_B=\int_B e^{-D_\infty(x)/2}\,dx\), with exact \(D_\infty\) below. Define
\[
 C_{k,B}={A_B^k\over k!}(1-k\kappa_k)^{k-1},
 \qquad
 u_a=\int_{a/8}^{(a+1)/8}e^{2\pi it}\,dt
       =e^{2\pi i(a+1/2)/8}{\sin(\pi/8)\over\pi},
 \tag{3}
\]
where the factor with \(\kappa_k\) is interpreted as \(1\) for \(k=1\). For every fixed \(k\ge1\), the full exact actual bin-pair matrix has the limit
\[
                   {J^{(k)}_{ab,N}\over W_{k,N}}
                             \longrightarrow C_{k,B}^2 u_a\overline{u_b}
                     \qquad(0\le a,b<8).
 \tag{4}
\]
This is an explicit rank-one Hermitian Gram profile of the selected physical signed histories on their diverging compensation scale. In particular every same-bin diagonal entry has strictly positive leading constant, whereas each individually specified pair of opposite bins \(b=a+4\pmod8\) has strictly negative real leading constant \(-C_{k,B}^2(\sin(\pi/8)/\pi)^2\); no appeal to subtraction from a full trace or unknown remainder is needed for either sign. Summing the eight diagonals gives normalized limit \(8C_{k,B}^2(\sin(\pi/8)/\pi)^2\), and summing the remaining bin pairs gives its exact negative because \(\sum_a u_a=0\). Equation (4) includes the complex individual nonopposite-bin phases and identifies their complete matrix, not just its trace or aggregate cancellation.

The theorem is only about these original same-source insertion families. It does not evaluate the order-one residual after subtracting their large leading terms, the other cross-source orbits, or \(J_2\) for the full unmarked pin.

## 1. Uniform limit of the actual local relative amplitude

Recall the exact relative log-multiplier discrepancy
\[
 \begin{split}
 D_r(x)={}&\sum_{j<0}[\phi(F^j y_r)-\phi(F^j x)]\\
 &+\sum_{j=0}^{r-1}[\phi(\Psi_p(u\lambda_p^{j-r},s\lambda_p^{-j}))-\phi(p)]\\
 &+\sum_{i\ge0}[\phi(F^i z_r)-\phi(F^i x)],
 \end{split}
 \tag{5}
\]
where \(x=\Psi_p(u,s)\in B\), \(y_r=\Psi_p(u/\lambda_p^r,s)\), \(z_r=F^r y_r=\Psi_p(u,s/\lambda_p^r)\), and \(\phi=\log J^u F\). The previous internal theorem establishes \(\sup_B|D_r|\le C\) and a fixed positive Hölder norm \(O(1+r)\). We now identify its actual uniform limit.

Put \(y_-=\Psi_p(0,s)\), \(z_+=\Psi_p(u,0)\). Uniformly on the compact two-sided aperture \(B\), these are the limits of \(y_r,z_r\), respectively. The two tails in (5) have a common absolutely summable exponential bound by stable/unstable shadowing and Hölder regularity of \(\phi\), independently of \(r\); for every fixed tail date uniform convergence follows from continuity of the corresponding finite iterate of \(F\) and \(\phi\). For the middle sum split the index into \(j\le\lfloor r/2\rfloor\) and the remaining dates with \(i=r-j\ge1\); adjust the endpoint assignment if necessary, with no overlapping index. Its absolute summand is bounded by
\[
 C(\lambda_p^{-\alpha(r-j)}+\lambda_p^{-\alpha j})
\]
for a fixed \(\alpha>0\). On the first half this is at most \(2C\lambda_p^{-\alpha j}\), and on the second at most \(2C\lambda_p^{-\alpha i}\). For fixed first-half \(j\) the summand tends uniformly to \(\phi(\Psi_p(0,s\lambda_p^{-j}))-\phi(p)\); for fixed second-half \(i\) it tends uniformly to \(\phi(\Psi_p(u\lambda_p^{-i},0))-\phi(p)\). Summable tails and uniform convergence for every fixed date give the uniform limit
\[
 \begin{split}
 D_\infty(x)={}&\sum_{j<0}[\phi(F^j y_-)-\phi(F^j x)]\\
 &+\sum_{j\ge0}[\phi(\Psi_p(0,s\lambda_p^{-j}))-\phi(p)]\\
 &+\sum_{i\ge1}[\phi(\Psi_p(u\lambda_p^{-i},0))-\phi(p)]\\
 &+\sum_{i\ge0}[\phi(F^i z_+)-\phi(F^i x)] .
 \end{split}
 \tag{6}
\]
Here the entry middle sum includes the initial date \(j=0\), and the exit middle sum starts at \(i=1\), correctly excluding the original source date at the end of the inserted block. All four series converge uniformly by the same bounds, so \(D_\infty\) is continuous and bounded on \(B\). In particular \(a_r=e^{-D_r/2}\to a_\infty=e^{-D_\infty/2}>0\) uniformly. This proves \(A_B=\int_B a_\infty(x)\,dx>0\) and requires no hidden regularity or stochastic replacement of the true unstable multiplier.

## 2. Weighted phase measure of the exact site-set sums

Let \(\mu=dx\) be true classical pressure-zero invariant area and \(\nu_d\) the actual normalized stability-weighted rooted periodic law as in the internal theorem. On any rooted \(F^d\)-fixed point \(x\), whether or not its geometric source is selected, define the finite positive measure on the circle
\[
 \Xi_{d,k}(x)=d^{-k}
    \sum_{\substack{S\subset\{0,\ldots,d-1\},\,|S|=k\\
                    {\rm cyclic\ pair\ distances}\ge\ell\\
                    F^j x\in B\ \mathrm{for\ all}\ j\in S}}
       \prod_{j\in S}a_r(F^j x)\
       \delta_{\{N\sum_{j\in S}\Delta_r(F^j x)\bmod1\}}.
 \tag{7}
\]
For a selected primitive source this is exactly the weighted original unordered site collection, without the common source phase and with no bin restriction. Its mass is uniformly bounded because each \(a_r\) is bounded and there are at most \(d^k\) sets. The measure is cyclic-re-root invariant, and unlike the original quantum phases its positivity is only a positive weighting of actual site labels, not a phase averaging that alters them.

We prove the following measure statement, with \(L^2(\nu_d)\) convergence uniform for \(d=m-kr\asymp N\): for every fixed continuous test \(f\) on the unit circle,
\[
                 \int f\,d\Xi_{d,k}
                       \longrightarrow C_{k,B}\int_0^1 f(t)\,dt .
 \tag{8}
\]
In fact (8) holds for each bounded piecewise continuous test with finitely many discontinuities.

For each fixed integer \(n\), put \(g_{N,n}={\bf1}_B a_r e^{2\pi inN\Delta_r}\). Its area mean satisfies
\[
 \mu g_{N,0}\to A_B,\qquad \mu g_{N,n}\to0\quad(n\ne0).
 \tag{9}
\]
The first follows from uniform convergence above. The latter is the same actual stable-coordinate nonstationary phase of the internal theorem (the frequency is \(nN\) with fixed nonzero \(n\)), with \(O((1+r)N^{-\sigma})\) error and constants allowed to depend on \(n\). Its proof uses \(\partial_s\Delta_r=\pm\int_{u/\lambda_p^r}^u q_p(v,s)\,dv\), bounded away from zero on the fixed aperture, and a one-dimensional Fourier translation estimate on the transformed Hölder density. The Hölder cost \(O(1+r)\) and uniform amplitude bounds already established for \(a_r\) apply unchanged. This works for negative as well as positive harmonic numbers.

For each such fixed \(n\), the exact positive periodic block argument of the internal theorem yields, uniformly over consecutive date intervals \(I\subset\{0,\ldots,d-1\}\),
\[
 \left\|\,d^{-1}\sum_{j\in I}g_{N,n}(F^j x)
      -{|I|\over d}\mu g_{N,n}\right\|_{L^2(\nu_d)}=o(1).
 \tag{10}
\]
For precision, that argument is for the centered observable even when its mean is not small: use the same \(N^{-10}\) aperture smoothing to make the fixed Hölder norm polynomial in \(N\), then actual area mixing controls the centered block variance by \(O(\log N/b_d)\) for \(b_d=\lfloor\sqrt d\rfloor\). Actual weighted periodic equidistribution transfers the squared block test with norm \(\operatorname{poly}(N)e^{O(b_d)}=e^{o(d)}\), since \(b_d=o(d)\). Invariance and splitting \(I\) into such blocks give (10), with the residual bounded block length contribution tending to zero. The conjugate symmetry of complex observables causes no change to the covariance estimate. All constants are uniform on the full physical band for each fixed \(n,k\).

The Fourier coefficient \(\int e^{2\pi int}\,d\Xi\) is the normalized exact separated-site sum of products of \(g_{N,n}\). Define the limiting separation volume
\[
 v_k=\int_{[0,1)^k}
          {\bf1}_{\{\operatorname{dist}_{\mathbb T}(t_i,t_j)\ge\kappa_k
                       \ {\rm all}\ i\ne j\}}\,dt_1\cdots dt_k .
\]
For \(k=1\) this equals \(1\). For \(k\ge2\) our chosen \(\kappa_k\) satisfies \(k\kappa_k<1\). The pairwise cyclic distance condition is equivalent to all successive cyclic gaps being at least \(\kappa_k\). By rotation fix \(t_1=0\), then sort the remaining \(k-1\) coordinates, giving a factor \((k-1)!\) and Lebesgue volume of the simplex of \(k\) nonnegative successive gaps of total one. Shifting every gap by \(\kappa_k\) and scaling the resulting simplex by \(1-k\kappa_k\) multiplies its \((k-1)\)-dimensional volume by \((1-k\kappa_k)^{k-1}\). The original probability is one at \(\kappa_k=0\); thus \(v_k=(1-k\kappa_k)^{k-1}\) as in (3).

Apply the original exact macroscopic separation mask grid argument: replace the unordered sum by \(1/k!\) of the ordered distinct-site sum, and partition the normalized date circle into \(Q\) fixed equal intervals. Product grid cells where the mask is ambiguous are \(O_k(Q^{k-1})\) uniformly in \(d\), by the pair-distance boundary count. Their contribution is \(O_k(1/Q)+o_{k,Q}(1)\) in supremum norm. The threshold is the true finite \(\ell/d\to\kappa_k\); the fraction of cells fully allowed tends to \(v_k\) up to \(O_k(1/Q)\) as \(N\to\infty\), because the limiting pair-distance boundaries have measure zero and the same grid-neighborhood count. Each fully allowed cell factors exactly as a product of the \(k\) normalized block sums for its consecutive date intervals. For fixed \(Q\), (10) shows each such factor converges in \(L^2(\nu_d)\) to the constant \(\gamma_n/Q\) with \(\gamma_0=A_B,\ \gamma_n=0\) for \(n\ne0\); indeed the interval fraction tends to \(1/Q\). Their uniform boundedness makes the product converge in \(L^2\) to \((\gamma_n/Q)^k\). Sum the finite grid products and then let \(Q\to\infty\). We obtain
\[
 \int e^{2\pi int}\,d\Xi_{d,k}
       \longrightarrow {v_k\over k!}\gamma_n^k
       =C_{k,B}{\bf1}_{n=0}
 \quad\text{in }L^2(\nu_d).
 \tag{11}
\]
All this concerns the exact separation mask, not a replacement by an independent \(k\)-fold date sample.

For continuous \(f\), approximate uniformly by trigonometric polynomials; the uniform deterministic upper bound on the mass of \(\Xi\) passes (11) to (8). For a bounded piecewise continuous \(f\) with finitely many jumps and continuous restrictions between them, choose continuous \(f_\epsilon\) agreeing with it outside the \(\epsilon\)-neighborhoods of those endpoints, with bounded height. Majorize \(|f-f_\epsilon|\) by a constant times a nonnegative continuous bump \(\psi_\epsilon\) supported in the corresponding \(2\epsilon\)-neighborhoods, whose uniform circle integral is \(O(\epsilon)\). By (8) for continuous \(\psi_\epsilon\), the \(L^2(\nu_d)\) norm of \(\int\psi_\epsilon\,d\Xi\) has limsup at most \(C_{k,B}\int\psi_\epsilon=O(\epsilon)\). The mean against Haar has the same error. First apply (8) to \(f_\epsilon\), then take \(\epsilon\to0\); this proves (8) for the bin tests including any exact ties at bin endpoints. No assertion of total variation convergence of the discrete phase measures to the continuous law is made.

## 3. Full true bin amplitudes and diagonal subtraction

For each of the original bins \(I_a=[a/8,(a+1)/8)\), choose the fixed test \(f_a(t)=e^{2\pi it}{\bf1}_{I_a}(t)\). These are bounded with two discontinuities, so (8) gives
\[
                      \int f_a\,d\Xi_{d,k}
                                 \longrightarrow C_{k,B}u_a
                       \quad\text{in }L^2(\nu_d).
 \tag{12}
\]
For a true eligible source \(\eta\), the actual target phase and relative amplitude formula of the audited internal theorem gives, for its unchanged exact bin sums,
\[
 T_{\eta,a}=\Omega_{\eta,N}\rho_\eta^{1/2}\lambda_p^{-kr/2}d^k
                  \left(\int f_a\,d\Xi_{d,k}(x)+O_k(N^{-1})\right)
 \tag{13}
\]
for any rooted representative \(x\) on that source. Indeed each exact target first-lap trace differs by relative \(O_k(N^{-1})\) from its common native phase times \(\rho_\eta^{1/2}\lambda_p^{-kr/2}\prod a_r\,e^{2\pi iN\sum\Delta_r}\). The local angle bins are exactly the original explicit bins of that summed ribbon, so no sharp physical bin has been moved by the phase approximation. The bounded total normalized site weight controls the sum of all relative errors by \(O_k(N^{-1})\), even for a bin with small net total. All target amplitudes and their common phase are actual fixed-pin W6 quantities.

Let \(Z_{\eta,a}\) denote the bracketed normalized factor in (13). It is uniformly bounded, and by cyclic invariance and positivity (12) gives
\[
        \sum_{\eta\in\mathcal H_d} d\rho_\eta
          |Z_{\eta,a}-C_{k,B}u_a|^2=o(1).
 \tag{14}
\]
Indeed each geometric primitive has \(d\) equal positive root weights, so the retained-source sum is bounded by the full rooted periodic expectation times its bounded normalization, plus the uniform \(O(N^{-1})\) error. This remains valid with the exact source-global exclusions; no independence or convergence of their indicator is needed. By the uniform bounds, Cauchy--Schwarz in this weighted source measure gives for any \(a,b\)
\[
 \sum_{\eta\in\mathcal H_d} T_{\eta,a}\overline{T_{\eta,b}}
   =d^{2k-1}\lambda_p^{-kr}
       \left[M_d C_{k,B}^2 u_a\overline{u_b}+o(1)\right]
 \tag{15}
\]
uniformly over the actual canonical clocks. The common true source phase cancels exactly in this Gram product.

When \(a=b\), the same-target diagonal to be deleted has total at most \(C_k d^{k-1}\lambda_p^{-kr}\), by the original genuine modulus comparison and site count. Relative to the scale in (15) this is \(O_k(d^{-k})=o(1)\). When \(a\ne b\), the bins are disjoint by definition and geometric injection, so no same target is shared and no correction is needed. Multiply (15) by \(w(m/N)m^2/N^2\) and sum over canonical clocks. Since \(M_d\asymp1\) uniformly, the summed \(o(1)\) errors are \(o(W_{k,N})\), and the diagonal removal is also \(o(W_{k,N})\). This proves (4). The explicit \(u_a\) is its elementary interval integral, and \(u_{a+4}=-u_a\), proving all sign statements.

This result strengthens the internal-compensation theorem from a vanishing full same-source normalized sum to the **complete deterministic bin-resolved signed Gram profile**, with exact constant in terms of actual local multiplier and admissible site separation volume. The limiting uniform phase test law in (8) is for weighted actual finite source site collections measured in the true positive periodic-source law; it is not a statement of independent primitive actions or a new randomization of the fixed pin. The normalization \(W_{k,N}\) explicitly retains the actual source retention and integer insertion-length rounding. No conclusion is made about the unresolved residual canonical \(J_2\) after all physical sectors.

