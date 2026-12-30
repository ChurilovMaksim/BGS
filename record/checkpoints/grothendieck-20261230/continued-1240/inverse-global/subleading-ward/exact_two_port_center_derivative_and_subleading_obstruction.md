# Direct subleading marked Ward attempt: exact center derivatives of the two-port inner section (working note, no new claim)

2026-12-30 12:40 EKB. Inputs TRACE2462 (25f98511…), TRACE2463 (marked-two-port-actual-manifest 044d3c54…, sources b6068d0b and 7b688c76), TRACE2383 (c5b0d664). The aim was a genuinely native $o(1/N)$ signed cross/score compensation, not another sufficient criterion. The identities below retain all finite auxiliary Poisson rows; they identify a real subleading mixed defect which the established leading marked equality does not control. No actual $o(1/N)$ is claimed, and this work note is not a request for a new TRACE.

## Exact two-port polarization and center derivative

Fix physical origin $z$ and all phases other than $i,j$ on the boundary. Keep $0<a<b$, $r=e^{-a/N}$, $t=e^{-b/N}$, $h=1-t^2$ and the exact $2\times 2$ matrix $K=(hG_S^0-I)/t$ of TRACE2462. Write $\alpha=K_{ii}$, $\beta=K_{jj}$, $\delta=K_{ij}K_{ji}$, $d_i=1-|\alpha|^2$, $d_j=1-|\beta|^2$. The transformed inner section (up to constant unit phase) under the two disk automorphisms $w_k=(t+x_k)/(1+tx_k)$ is
\[
 f(x,y)=\frac{xy-\bar\alpha y-\bar\beta x+\overline{\alpha\beta-\delta}}{1-\alpha x-\beta y+(\alpha\beta-\delta)xy}.
\]
Set the own center of i to $t$, and allow the Poisson center of j to vary complex analytically/harmonically as $u_j$ inside the disk. Its terminal influence, with the other phases held fixed as above, is $A_i(u_j)=1-E_{\nu_{u_j}}|f(0,y)|^2$, where $y=(w_j-t)/(1-tw_j)$. Under this automorphism, the Poisson center is $v_j=(u_j-t)/(1-tu_j)$. For the one-variable disk automorphism $B_\beta(y)=(y-\bar\beta)/(1-\beta y)$ there is the **exact** expansion
\[
 f(0,y)=c+q B_\beta(y),\qquad c=-\bar\delta/d_j,\quad q=-\bar\alpha-\beta\bar\delta/d_j.
\]
Since $|B_\beta|=1$ on the boundary, $E|f(0,y)|^2=|c|^2+|q|^2+2\Re(\bar c q B_\beta(v_j))$. In particular
\[
 A_i(t)=d_i-\frac{|\delta|^2}{d_j},\qquad
 D_j A_i:= (\partial_{\Re u_j}-i\partial_{\Im u_j}) A_i\big|_{u_j=t}
       =-\frac2h\left(\delta\bar\alpha+\frac{\beta|\delta|^2}{d_j}\right).
\]
Indeed $dv_j/du_j|_t=1/h$ and $B'_\beta(0)=d_j$. The swapped formula holds for j. Consequently the genuine terminal pair interaction has the alternative exact identity
\[
 \boxed{J_{ij}=d_i d_j+\frac h2\Re(\bar\beta D_j A_i+\bar\alpha D_i A_j)-|\delta|^2.}
\tag{W1}
\]
The derivative combination cancels the two apparently singular quartic quotients and the signed transmission simultaneously; this identity is finite, not an asymptotic differentiation. It is also compatible with $A_i+A_j-J_{ij}=1-|\det K|^2$.

Summing (W1) over ordered i≠j, use $\bar\beta=(h\overline{G^0_{jj}}-1)/t$. Let $I_1(t,z)$ denote the full terminal first influence at fixed origin, including the other-phase averages; center differentiation here is of the exact rational expression at fixed N. Let $\widetilde G_{ii}$ be the one-row-reset Green entry (other phases boundary), and $\widetilde d_i$ its deficit. Then
\[
\begin{aligned}
I_2(t,z)=&\sum_{i\ne j}E d_i d_j -\frac ht\partial_t I_1-2I_1
 +\frac{2h}{t^2}\sum_i E\widetilde d_i\Re(\widetilde G_{ii}-1)\\
&+\frac{h^2}t\sum_{i\ne j}E\Re(\overline{G^0_{jj}}D_j A_i)-\sum_{i\ne j}E|\delta|^2.
\end{aligned}
\tag{W2}
\]
In fact the derivative with respect to the own real center of the terminal deficit at fixed other phases is $\partial_t \widetilde d_i=\widetilde d_i[-2t/h+(2/t)\Re(\widetilde G_{ii}-1)]$ by the scalar variance formula. Differentiate the independent other centers for all j≠i; the real derivatives sum to the derivative in the common real center minus this own-center derivative. Symmetry of ordered pairs gives (W2). For physically marked integrals the same pointwise equality holds multiplied by any fixed bounded physical mark, independent of all row phases; if the mark itself depends on t one must separately apply the Leibniz term. No dimension-asymptotic derivative has been taken.

The exact terminal first influence has $I_1(t,z)=(hN/t^2)X_{a+b}(U,z)-(h^2/t^2)\sum_i E|\widetilde G_{ii}|^2$. Since $-(h/t)\partial_t=(hN/t^2)\partial_b$, the known leading marked first term in TRACE2463 is consistent with the leading radial term in I₂, but subtracting it in (W2) leaves the derivative of the actual same-port square defect, plus the explicitly weighted mixed derivative and self terms. TRACE2463 does not bound this defect at order $o(1/N)$, and replacing it by its Haar counterpart would beg the question.

A related exact derivative identity: for fixed other rows and i reset to t, the diagonal Green section as function of y is $G_{ii}(y)=g_i+A y/(1-\beta y)$ with $g_i=G^0_{ii}$ and $A=(h/t)G^0_{ij}G^0_{ji}=(t/h)\delta$ (from row resolvent differentiation at y=0). Rewrite as $g_i+A\bar\beta/d_j+(A/d_j)B_\beta(y)$. The harmonic center derivative of its squared norm is
\[
 D_j T_i=\frac{2t}{h^2}\bar g_i\delta+\frac{2t^2}{h^3}\frac{\beta|\delta|^2}{d_j},\qquad T_i(u_j)=E_{\nu_{u_j}}|G_{ii}(y)|^2.
\]
Thus $D_j A_i=(2/(ht))\delta-(h^2/t^2)D_jT_i$ exactly. The mixed correction is the radial derivative of a *conditional same-label spectral-square*, not solely a holomorphic contour integral. This is where analytic origin cancellation of the leading term stops.

## Exact finite small-noise coefficients expose the subleading same-label term

At fixed N and fixed a, put $b\downarrow0$, $G=G(U,z;a)$, $X=X_a(U,z)$, $D=N^{-2}\sum_i|G_{ii}|^2$. The formulas extend at b=0 by analyticity of the finite Poisson averages of the rational functions about t=1 at fixed r<1. The marked physical origin may be held fixed independently of b. Expansion of the exact first influence gives
\[
 I_1(t,z)=2bX+b^2[2\partial_a X+2X/N-4D]+O_{N,a,z}(b^3).
\]
For every pair $d_i=hH_i+O_N(b^2)$, $\delta=h^2G_{ij}G_{ji}+O_N(b^3)$ at t→1 and phases reset at b=0; the rational quartic quotients are higher order because the Poisson diagonal densities at r<1 are strictly positive. Hence
\[
 I_2(t,z)=4b^2\left[X^2+\partial_a X+X/N-2D\right]+O_{N,a,z}(b^3).
\]
Here the finite identity in the coefficient is
\[
\begin{aligned}
\sum_{i\ne j}H_iH_j-2\Re\sum_{i\ne j}G_{ij}G_{ji}
 &=N^2X^2-\sum_i H_i^2 -2\Re\operatorname{Tr}G^2+2\Re\sum_iG_{ii}^2\\
 &=N^2(X^2+\partial_aX)+NX-2\sum_i|G_{ii}|^2,
\end{aligned}
\]
using $H_i=2\Re G_{ii}-1$, $2\Re\operatorname{Tr}G=N(1+X)$ and the exact radial derivative of $X$. Consequently $I_1-I_2/2=2bX-2b^2X^2+O_N(b^3)$, consistent with the exact scalar ratio at swapped parameters. The apparently useful cancellation of the diagonal Gram and $1/N$ term here is **only inclusion-exclusion of the already exact scalar pin**, not a new loop equation. The remainders are fixed-N only. Uniform derivative or leading small-b identities do not determine the desired microscopic same-port fluctuation as N→∞.

## Mixed contour antisymmetrization and precise remaining obstruction

For illustration of the true retarded/advanced issue, in a *common* unitary state V (rather than the pair-dependent resets) put $g_{w,i}=G(V,z;s_w)_{ii}$ at fixed positive width and shift w, and similarly v. Define $K_{wv}=\sum_i g_{w,i}\overline{g_{v,i}}$, $L_{wv}=\sum_i g_{w,i}\overline{(G_v^2)_{ii}-g_{v,i}^2}$. The exact identity
\[
 L_{wv}-\overline{L_{vw}}=N(\partial_{s_w}-\partial_{s_v})K_{wv}+\sum_i g_{w,i}\bar g_{v,i}(g_{w,i}-\bar g_{v,i})
\]
follows from the radial derivative of G. With origin coordinate chosen so z=e^{-2πix/N}, the anti-symmetric radial derivative is $(2πi)^{-1}\partial_x K_{wv}$, moved exactly to the derivative of a smooth physical mark by periodic integration by parts. The same-port cubic remains. Moreover actual two-port G^0 depends on the selected pair, so recovering this common-state identity at order $o(1/N)$ would itself require a stronger signed reset comparison than TRACE2462. Physical ratio-damped marks suppress large global physical density but have zeros at physical eigenvalues, not at the moving poles of pair-reset auxiliary Green functions. Thus they do not justify deleting mixed noisy contour contributions.

**Actual missing input:** order $1/N$ control of the combined marked own-label resolvent-square derivative, phase score and mixed derivative correction (or the equivalent unweighted signed loop). Leading marked ANOVA and true physical current estimates are insufficient at this precision. No new sufficient criterion or nonnative counterexample claim is registered here.
