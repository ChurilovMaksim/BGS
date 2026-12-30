# The actual first projected positive interior determinant ratio is a bounded sine-mixture pin

**Status.** Direct combination of the independently proved bounded marked Ward mixture theorem and one-Laplace upper pin with the actual matched W6 projected reference evaluation. It reduces full weak Sine₂ along the literal zero-twist tower to bounded marked Ward limits and a **single one-sided upper bound** on the true first projected unmatched determinant ratio. Neither of those native limits is established here. No all-order determinant-ratio cancellation hierarchy and no cubic/pair moment or density bound is needed for this conditional weak-law route. The canonical unbounded pair value still requires an appropriate pair UI/upper moment estimate.

Exact inputs: `inverse-global/packet/native_bounded_positive_ward_mixture_and_one_pair_abel_pin.md` SHA 1ca6c95fdc85743e0674967d29721f576584b62e0b3058c0edb7b591ead778a2; `inverse-global/packet/native_bounded_ward_one_laplace_or_void_upper_pin.md` SHA 32f8896e3f22f2f3c257042cfc4e8c8b49aabe92b44f9452f91ab6f3dcfa4ff0; `groth-next/reflection/native_projected_matched_positive_interior_ratio_exact_reference.md` SHA a52c8b6d9616482f37e77e0ee0da960c05089255637ded4a98fa09cdf0252eb4. The determinant primitive/triangular projection definitions and light-heavy matched correction in that input are retained exactly; this note adds no assumption on the actual unmatched representation. No new external theorem is needed beyond the existing mixture and Laplace pin inputs.

Keep the literal $N=41^n$, $U_N=e^{iN10^{-80}A_N}M_N$, characteristic determinant $D_N(z)=\det(I-zU_N)$, and one uniform common origin $X$ on the angular circle. Fix **one** pair of positive parameters $0<a<b<\infty$ independent of $N$. Put $A=e^{-(b+a)/N}$, $C=e^{-(b-a)/N}$, and the actual bounded positive ratio
\[
        Z_N=e^{-2a}\left|\frac{D_N(Ce(-X))}{D_N(Ae(-X))}\right|^2.                  \tag{1}
\]
Both radii lie strictly in the disk. In the actual triangular projection notation set $x=A^2$, $T=T'=C/A=e^{2a/N}$, and retain the known decomposition of the represented germ into $Z_{\rm match}+Z_{\rm unmatched}$. Then the represented actual origin expectation is exactly $e^{-2a}H_N(Z_{\rm match}+Z_{\rm unmatched})$ evaluated at these parameters. The exact matched reference theorem gives, including its whole weighted radial light-heavy correction,
\[
 e^{-2a}H_N Z_{\rm match}= e^{-2a}\left[1+\frac{(A-C)^2}{(1-A^2)(1-C^2)}(1-C^{2N})\right]+O_{a,b}(1/N).         \tag{2}
\]
The explicit bracket is exactly the finite Haar positive ratio reference, and its limit is
\[
                 \mathcal M(a,b)=e^{-2a}+\frac{a^2}{b^2-a^2}(e^{-2a}-e^{-2b}).        \tag{3}
\]
The finite triangular reflected term $C^{2N}$ is indispensable; do not use the unprojected matched ratio. All statements (1)–(3) follow from the cited exact reference proof, not from a diagonal or unsigned estimate for the actual unmatched part.

**Theorem.** Assume the finite fixed bounded positive Poisson marked screened Ward expectations of the mixture theorem tend to zero along this exact tower. Assume just the single one-sided bound
\[
               \limsup_{N=41^n\to\infty}
                    e^{-2a}H_N Z_{\rm unmatched}\big|_{x,T,T'}\le0 .                 \tag{4}
\]
Then the literal common-origin weak point-process law tends to unit Sine₂. The single first unmatched value in (4) consequently tends to zero (not merely has nonpositive limsup). This is only this first projected ratio: no statement is made about higher ratios or separate marked sectors. In particular (4) is a signed upper bound, not an absolute unmatched variation estimate or an arbitrarily high-order phase-independence assertion.

## Proof: identify the actual bounded Laplace test without count moment assumptions

For unwrapped local positions $y_j=N(\theta_{j,N}-X)$ in the length-$N$ circle, the exact identity
\[
 |1-e^{-u/N}e^{2\pi i y/N}|^2=2e^{-u/N}[\cosh(u/N)-\cos(2\pi y/N)]
\]
gives from (1)
\[
 Z_N=\exp\left[-\sum_j q_{a,b,N}(y_j)\right],\qquad
 q_{a,b,N}(y)=\log\frac{\cosh((b+a)/N)-\cos(2\pi y/N)}{\cosh((b-a)/N)-\cos(2\pi y/N)} .                 \tag{5}
\]
The factor $e^{-2a}$ in (1) exactly cancels the product over labels of $e^{2a/N}$ from the denominator/numerator radial factors. In particular $0<Z_N\le1$, $q_{a,b,N}\ge0$. There is uniform compact convergence to the nonzero bounded continuous line function
\[
           q_{a,b}(y)=\log\frac{(b+a)^2+4\pi^2 y^2}{(b-a)^2+4\pi^2 y^2}\ge0.        \tag{6}
\]
In fact the circular tail has the uniform positive bound
\[
       0\le q_{a,b,N}(y)\le C_{a,b}(1+\operatorname{dist}(y,N\mathbb Z)^2)^{-1}.      \tag{7}
\]
Use $\log(1+t)\le t$ with numerator minus denominator $\cosh((b+a)/N)-\cosh((b-a)/N)=O_{a,b}(N^{-2})$; the denominator is bounded below by $c_{a,b}(1+d_N(y)^2)/N^2$ since $b-a>0$, $\cosh(t)-1\ge t^2/2$ and $1-\cos(2\pi y/N)\ge c d_N(y)^2/N^2$. The limiting $q_{a,b}$ obeys the same line tail. Thus for any common-origin weak subsequential limit $P$, finite exact unit intensity and the integrable tail imply
\[
                     EZ_N\to E_P\exp[-\langle q_{a,b},\xi\rangle].                  \tag{8}
\]
To check without count UI, truncate $q_{a,b,N}$ smoothly to a fixed bounded interval and use its compact uniform convergence and point-count tightness to pass the bounded exponential test; the contribution of the discarded tail to expectation is bounded by the mean linear-stat tail $O(1/L)$ using the 1-Lipschitz exponential on nonnegative arguments. Pass $L\to\infty$. The limit $P$ has intensity at most one by stationarity/weak compactness, so its tail estimate still holds. In particular taking the finite Haar unitary ensembles and their known weak Sine₂ limit gives $\mathcal L_{\mathrm{Sine}_2}(q_{a,b})=\mathcal M(a,b)$ exactly, either directly by (2)'s finite Haar expression or by the cited ratio passage.

Under the bounded marked Ward limits, every weak subsequential limit is a sine density mixture by the first of the cited inputs. Its density mean is at most one even if intensity has been lost. By (2)–(4) and (8) the one Laplace upper condition at the **fixed nonzero test** (6) holds at each such subsequential limit. The strict decreasing strictly convex density response of the single bounded Laplace pin then forces its density parameter identically one. Hence all weak limits are Sine₂; uniqueness yields convergence along the tower. Once convergence holds, (8) gives $EZ_N\to\mathcal M(a,b)$. Subtract the matched limit (3) from the exact complete projected equality, proving the convergence to zero of the single projected unmatched value as well. This consequence uses the full weak law, not an independent unmatched cancellation estimate for any other probe.

The theorem therefore joins the positive bounded Ward route and the native triangular projected ratio route: it is enough to evaluate the marked Ward family and prove the true unmatched part of **one** first positive interior scalar has nonpositive limiting upper sign. No higher ratio reference evaluations, total variation deletion, pair/cube positive cap or additional macroscopic density hypothesis are imposed by this weak-law implication. In particular the unprojected matched all-order obstruction is irrelevant to the exact finite projected single pin used here. If ordinary square-count UI (or a suitable one-width positive pair upper pin) is separately available for the literal spectrum, the earlier pair-transfer result upgrades this weak conclusion to the canonical $J_2=-4/3$ value. If only (4) is obtained in a weak-law-transferable small phase ensemble, the corresponding projected ratio reference would itself need genuine verification in that ensemble; the source a52c8b6d concerns the original literal zero-twist tower and is not automatically transferred as a matched/unmatched decomposition. The actual scalar bounded ratio expectation and bounded marked residuals, unlike a particular orbit-sector partition, are robust under the previously established mean spectral matching.
