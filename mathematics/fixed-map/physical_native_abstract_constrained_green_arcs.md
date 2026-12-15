# Exact contraction of short arcs in the reciprocal linear Green phase

**BGS-TRACE-781.** This is a linear reciprocal-cocycle identity with **physical-type short-arc constraints** imposed exactly. It is not a claim that the full nonlinear physical measure satisfies independent encounter weights, nor an evaluated form factor. In particular unweighted long order alone does not determine the phase rank.

Let \(c\) be the original cycle on arc labels and \(\sigma\) the successor relinking permutation, with target arc cycle \(t=\sigma\circ c\). Let \(C_c\) and \(P\) be row-permutation matrices \(i\mapsto c(i)\) and \(i\mapsto\sigma(i)\), \(\mu_i\in(0,1)\) the reciprocal unstable stretch, \(B=D_\mu C_c\), \(A=PB\), and \(D=P-I\). The affine unstable equation for the actual shadow labels is
\(\widehat u_{\sigma^{-1}(i)}-u_i=\mu_i(\widehat u_{c(i)}-u_{c(i)})\)
on each arc. Thus \((I-A)\widehat u=(P-A)u\) and
\(\widehat u=u+(I-A)^{-1}Du\). In the [exact cut phase](physical_native_exact_finite_relinking_phase.md)
the linear-chart row is \(s_i(\widehat u_i-\widehat u_{\sigma^{-1}(i)})\).
Using \(-D^\top-D^\top D=D\), the exact periodic linear phase is
\[
Q=s^\top\left(D-D^\top A(I-A)^{-1}D\right)u.
\]
Since \(D^\top A=-DB\), this equals \(s^\top(I-B)(I-A)^{-1}Du\). In the absence of constraints the left correction \((I-B)(I-A)^{-1}\) preserves \({\rm Im} D\), is identity on the quotient and has restricted determinant one, because the two weighted cycles have the same product \(r=\prod_i\mu_i\). This last statement does not commute with the constraints below.

Put \(\alpha=(I-B^\top)s\) and \(\beta=(I-B)u\); then \(D=P(I-B)-(I-A)\) gives the second exact formula
\[
Q=\alpha^\top\big[(I-PB)^{-1}P-(I-B)^{-1}\big]\beta .
\]
If a short source arc \(i\) obeys \(u_{c(i)}=\mu_i^{-1}u_i,\ s_{c(i)}=\mu_i s_i\), it imposes \(\beta_i=\alpha_{c(i)}=0\). Since both coordinate changes are invertible, these are precisely the associated linear constraints. Let \(L\) be the nonempty complement of the short arcs and write \(\widetilde\alpha_i=\alpha_{c(i)}\). The restricted matrix entries indexed by \(i,j\in L\) read from end of arc \(i\) to start of arc \(j\). For the original cycle, the first available arc is \(c(i)\); for the target it is \(\sigma(c(i))\). In either case the path contributes the product of \(\mu_k\) over traversed intermediate arcs, excluding \(i,j\). Every further complete circuit multiplies by \(r\).

For either arc cycle \(\pi\in\{c,t\}\), let \(S_{\pi,L}\) be the positive weighted permutation whose \(i\)-row points to the next long arc \(j\) in \(\pi\), with weight the product of all intermediate short \(\mu_k\). An empty product is one. The end-to-start Green matrix on long arcs is exactly
\[
G_\pi=S_{\pi,L}(I-D_LS_{\pi,L})^{-1},\qquad D_L={\rm diag}(\mu_i:i\in L).
\]
Indeed each long-to-long next step integrates the short run exactly by concatenation; the resolvent supplies successive long arc weights. Consequently the restricted phase has matrix
\[
G_t-G_c=(I-S_{t,L}D_L)^{-1}(S_{t,L}-S_{c,L})(I-D_LS_{c,L})^{-1}.
\]
Both flanking determinants are \(1-r\); their inverses preserve rank. If \(R=S_{c,L}^{-1}S_{t,L}\), the rank is
\[
|L|-\#\{\text{permutation cycles of }R\text{ with weight product }1\}.
\]
The determinant is \(\det(S_{c,L})(-1)^{|L|}\prod_\Gamma(1-\rho_\Gamma)/(1-r)^2\), where \(\rho_\Gamma\) is the cycle weight of \(R\). For \(\mu_i=\lambda^{-\ell_i}\), each \(\rho_\Gamma\) is an integer power of \(\lambda\), recording a short elapsed-time imbalance. Their product is one; individual values need not be one.


## Return to paired long-cut axes

Write \(U_i=u_i,\ S_i=s_i\) for the actual long source-cut coordinates left after imposing the linear constraints. Let \(b=D_L S_{c,L}\) and \(a=D_L S_{t,L}\). On each source short run unstable and stable axes scale reciprocally, so direct substitution gives
\[
  \beta_L=(I-b)U,\qquad
  \widetilde\alpha_L=S_{c,L}^{-\top}(I-b^\top)S.
\]
There is no paired area Jacobian from the short run itself: each propagation has reciprocal stable and unstable scales with product one. This does not fix a Gibbs/coarea factor for a nonlinear distribution supported on such strata.

Substituting these identities into the Green formula yields the paired matrix
\[
 T_{\rm pair}=(I-b)b^{-1}(I-a)^{-1}(a-b)
              =b^{-1}C'(a b^{-1}-I)b,\qquad C'=(I-b)(I-a)^{-1}.
\]
The correction \(C'\) preserves \({\rm Im}(a b^{-1}-I)\), is identity on the quotient and has determinant one, since \(\det(I-b)=\det(I-a)=1-r\). Hence the rank and the full determinant of the paired phase are precisely those of \(a b^{-1}-I\). This distinguishes a coordinate invariant paired obstruction from a defect-coordinate determinant which contains long resolvent factors.

## Exact nonzero and null witness at unchanged long order

Let labels be 0,1,2,3; the source order is 0,2,1,3 and target order is 0,3,1,2. Keep long arcs 0 and 1; eliminate arcs 2 and 3. Use \(\mu=(1/8,1/16,1/2,1/4)\), all reciprocal powers of \(\lambda=2\). The reduced **unweighted** order is identical on both sides, but the off-diagonal weights of \(S_{t,L}\) and \(S_{c,L}\) are exchanged. Their matrix difference has determinant \(1/16\) and rank two. Since \(r=1/1024\), the restricted linear Green difference in defect coordinates has determinant \(65536/1046529\), whereas the paired coordinate determinant is \(-1/2\). Replacing \(\mu_3\) by \(\mu_2\) makes the restricted phase exactly zero while the cut permutation remains nontrivial.

There is thus an exact reduced condition for an algebraic null bubble: equality of both long successor and all associated total short reciprocal products. Equal long order alone is insufficient. Neither the unweighted cycle count nor the unrestricted reduced phase determinant can be inserted into a genuinely short-cluster integral without tracking these weights and its coarea density. The result is exact for any finite number of arcs, but supplies no uniform nonlinear shadowing error, no Gibbs density on all such cluster strata, and no global summability estimate. Those, not the linear inverse, remain necessary for a complete resummation.

[Exact finite verification and scope](../../evidence/research/20261215_abstract_constrained_green_arcs/README.md).
