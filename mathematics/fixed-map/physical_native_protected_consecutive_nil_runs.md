# Consecutive null runs under the complete self-translate guard

Registered scope: **BGS-TRACE-877**.

This extends the protected isolated nil/double family of [TRACE-875](physical_native_separated_nil_double_gas.md), not the unrestricted nonfunctional sector. Fix its exact-half threshold, qualified large-\(h\) lag, nonconstant functional skeleton, exact hard bottom tests and isolated doubles. Allow the null dates of the bottom word to occur in consecutive physical runs \(I=[t,t+L-1]\). For each run, the FULL guarded interval \(J\), including both length-\(R\) exterior collars and endpoint knots, must be disjoint from \(J\pm\ell\). Its exact predecessor tested sites must be strict. Its target and opposite-veto labels under either old color must be outside every integrated run/collar and all modified interiors; they remain fixed parameters of the local cap. Require the expanded protected reserves of different runs, doubles and exterior functional contours to be disjoint, including their needed tested translates. For example impose translated \(O(R)\) guards through \(\pm4\) lag levels, with each \(L+2R+C<h\), where \(h=\gcd(k,\ell)\); the actual expanded guard conditions, not just core interval separation, govern the cap. Old color one is reindexed at \(t+\ell\) and uses lag \(-\ell\); its raw opposite-veto label can occur at \(t+2\ell\) and is part of the guard.

This self-shift guard is necessary for the following proof. For \(\ell=1\) and a two-site null run, a target or opposite-veto index can lie within the run, and the original predecessor strict test is absent. Treating its label as a fixed hard veto would then change the chart. Even core-self-disjointness with \(\ell=L+1\) can leave a target in a summed exterior collar. No such configuration is included below.

## Exact consecutive-run caps

Write \(z_j=x_{t+j}\), \(p_j=y_{t+j}\) for the upper skipped and bottom free labels of a null run in old color zero. Let \(u_j,v_j\) be its fixed target and opposite tested labels. The hard conditions within the run are
\(p_j\ne z_j,u_j\) and \(z_j\ne v_j\); a condition \(z_j\ne u_j\) is not inserted. The last veto comes from the strict ordinary predecessor. Keep these tests outside outer IE. All \(z_j\) are unused by the bottom elsewhere, all \(p_j\) are new. Their exterior target/veto labels may coincide as fixed values, but are never summed by the cap.

For a matrix with rows \(p\) and columns \(z\), let
\[
    \Pi_j X=\big(1_{p\ne u_j}\,1_{z\ne v_j}X_{p z}\big)_{\rm off},
    \qquad {\cal T}X=B^*XA .
\]
Then \(\Pi_j\) is an orthogonal HS projection, and has operator-to-operator norm at most two, by subtracting the diagonal of the masked matrix. \({\cal T}\) is a contraction in both norms. The left/right clean exterior endpoint matrices are \(F_L=B^*\operatorname{diag}(d M^R(a,\cdot))A\) and \(F_R=A\operatorname{diag}(d M^R(\cdot,b))B^*\). At two clean sides the exact run expression is the trace pairing with the iterated \(\Pi_j {\cal T}\), normalized by \(d^{-2}\). Both boundary matrices occur off diagonal because the terminal and initial \(p_j\ne z_j\) tests are retained. Their normalized HS norm is \(O(e_R)\), \(e_R=|\sigma|+1/N+\rho^R\). Thus the cap max is \(C e_R^2/d\), independent of the run length \(L\). The clean side angular dampings are not discarded.

If only the left exterior is clean, the other pairing is with the fixed endpoint columns \(B e_y,A e_y\), each of norm at most one. The clean off-diagonal matrix has operator norm \(u_{\rm op}\ll\operatorname{polylog}(d)(|\sigma|+1/N)+\rho^R\); the \(\Pi_j\) factors cost at most \(2^L\), giving \(C^L u_{\rm op}/d\). The right-clean case is its adjoint. If both sides are dirty, hold the exterior endpoints fixed and expand just the exact off-diagonal tests as \(1-1_{\{p_j=z_j\}}\) at the null dates. All fixed \(u_j,v_j\) masks remain. Each block between selected diagonal coincidences is now a product of two independently masked fixed-length \(A,B\) powers. Their max product is \(C^p/d\) by arbitrary fixed-power flatness with rank-one fixed-label veto expansion for a block of length \(p\). If there are \(b\) selected coincidence labels, the \(b+1\) such pieces yield at most \(d^b\cdot C^{L+1}d^{-(b+1)}\); sum over the at most \(2^L\) choices to get a raw \(C^L/d\) bridge. These internal exact coincidences are not optional outer tested edges.

Exterior dirt may hit only actual integrated slots. Under the full self guard a tested edge cannot dirty both exterior sides of this run; no witness can be shared across distinct expanded reserves or with exterior contour caps. The same rank argument with mandatory disjoint double edges, ineligible for dirt, therefore gives the normalized activity of a length-\(L\) run at most
\[
       C^L a(\sigma),\qquad a=e_R^2+\xi u_{\rm op}+\xi^2,\quad \xi=CR/d.
\]
There is one ordinary \(C/d\) bridge normalization, regardless of how many nil symbols were summed internally, not an extra \(d\) at each null date.

## Exact quota gas and angular estimate

For \(r\) runs and \(n=\sum_{b=1}^{r}L_b\) null sites, the hard half budget forces \(m\ge n\) doubles exactly as in TRACE-875. Their isolated packing forces \(m=O(k/R)\), hence the total replaced run interior length \(n\) is \(O(k/R)\) even if an individual run is long. A homogeneous skeleton would require at least \(k/2\) added opposite matches and is thus impossible. The same nonconstant exterior contour factor survives.

Rooted placements are bounded by \(k^r/r!\) for run starts and \(k^m/m!\) for doubles, and there are at most \(\binom{n-1}{r-1}\) ordered positive run lengths. With \(A= Cka\) and \(D=Ck/d=O(1)\), exact identification of the hard chart and majorization only after coherent collapse give
\[
 \sum_{m\ge n\ge r\ge1}\frac{A^r}{r!} C^n
       \binom{n-1}{r-1}\frac{D^m}{m!}
 \le e^{D+CD}\sum_{r\ge1}\frac{(CDA)^r}{(r!)^2}
 \le C' A e^{C'\sqrt A}.
\]
Here use the factorial \(m\)-tail and \(\binom{n-1}{r-1}\le\binom nr\); the count does not replace the exact old-color quotas before the cap calculation.

The equality witness rank ledger remains TRACE-875's: forced doubles are matching and dirt-ineligible, the minimal witnesses cannot form a full tested cycle together with them, optional completions obey the conditional cycle bound. Keep pure Gaussian losses only at actual cap pivots, replaced interiors and selected IE splits. Their length cost is \(O(n+m+\#\mathrm{knots})\), with total replaced interiors \(O(k/R)\), so the moderate case retains its ordinary angular damping. The same nonconstant skeleton and small-angle integration of \(A e^{C\sqrt A}(e^G-1)\) as TRACE-875 yield \(O(\operatorname{polylog}(d)/d)\) per qualified fixed lag and the stated common-origin summation. The raw far/dense case loses only the subexponential quota entropy and is absorbed as before. This extends isolated defects to consecutive runs under self and mutual guards only. It does not cover a nil paired with its own tested translate, interacting unprotected runs, cutoffs above one half, or the general nonfunctional residual.
