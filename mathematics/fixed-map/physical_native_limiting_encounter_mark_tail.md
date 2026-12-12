# Pressure-typical orbit pairs. X: the sharp exponential tail of limiting clump marks

12 December 2026. **BGS-TRACE-627**, independently reviewed, in the setting of I and IX, using [physical_native_transverse_pair_zoom_weibull.md](physical_native_transverse_pair_zoom_weibull.md) (T). This note first takes the small-radius limit at **fixed** mark length and only then lets that length increase. Part XI treats the distinct joint limit. These are geometric, positive absolute-weight results only.

## 1. Statement

Use the adapted sup metric, \(P=p(1/2)\), \(p(t_\sharp)=2P\), \(\kappa=1-t_\sharp\), \(d_2=2\kappa\), \(Q=e^{-2P}\), and
\[
 c_k=\lim_{\delta\downarrow0}\delta^{-d_2}\Gamma_k(\delta),\qquad
 \pi_k=c_k-2c_{k+1}+c_{k+2}.
\]
Thus \(c_k=C_k\) of (T2); \(0<Q<1\). There exist \(C_\infty>0,\ 0<\rho<1\) such that
\[
 \boxed{
 \begin{split}
 c_{n+1}&=C_\infty Q^n(1+O(\rho^n)),\\
 c_{n+1}-c_{n+2}&=C_\infty(1-Q)Q^n(1+O(\rho^n)),\\
 \pi_{n+1}&=C_\infty(1-Q)^2 Q^n(1+O(\rho^n)).
 \end{split}}
 \tag{X1}
\]
In particular the limiting exact-length mark law has a geometric tail with exponential relative precision, not necessarily an exactly geometric law at finite lengths. Its conditional excess above a long threshold is within \(O(\rho^n)\) in total variation of the geometric law on \(\{1,2,\ldots\}\) of parameter \(1-Q\):
\[
 \Pr\{K-n=j\mid K>n\}=(1-Q)Q^{j-1}(1+O(\rho^n)),\qquad
 \Pr\{K=k\}=\pi_k/(c_1-c_2),\quad j\ge1 .
\]
An explicit positive constant appears in (X4) below. All limits here are at the same fixed physical coupling.

## 2. Tangent endpoints

Put \(E_n(x)=e^{-S_n^+\phi(x)}\le5^{-n}\). In (T2) use
\(v_s=a,\ v_u=E_n b\).
The scaled fiber density changes by the factor \(E_n^\kappa\), leaving \(|ab|^{\kappa-1}\,da\,db\). The two endpoint constraints are
\[
 \|B_x(a,E_n b)\|_\infty\le1,\qquad
 \|B_{F^nx}(E_n a,b)\|_\infty\le1,
 \qquad B_x=[e_s(x)/\Delta(x),e_u(x)] .
\]
All intervening constraints follow by the linear version of I §1: if a vector at an intermediate date has a dominant unstable coordinate, its sup norm grows by at least 5 at every forward step; otherwise use the backward stable cone. Endpoint control bounds \(|a|,|b|\) by a fixed constant since both frame inverses are uniformly bounded. Each endpoint norm differs by \(O(E_n)\) from the respective unmixed norm \(|a|/\Delta(x)\) or \(|b|\), as both dominant coordinates of \(e_s,e_u\) equal 1. For all sufficiently large \(n\), the region is between the rectangles \(|a|\le(1\pm C E_n)\Delta(x),\ |b|\le1\pm C E_n\), using minus signs for the smaller rectangle. Their weighted areas give
\[
 c_{n+1}=\frac{4C_*}{\kappa^2}
       \left(\int \Delta(x)^\kappa e^{-\kappa S_n^+\phi(x)}
                \,d\mu_{t_\sharp}(x)\right)(1+O(5^{-n})) .
 \tag{X2}
\]
Here \(C_*>0\) is the intrinsic transverse constant in (T1). The density in (T1) and not Lebesgue area determines the exponent \(\kappa\).

## 3. Two endpoints under a single real transfer tilt

Use the full code of T §2, with future \(z\) and reversed past \(s\) sharing their central symbol. Write \(\ell=\ell^+\) for its expanding future log derivative, \(c_u>0\) for the unstable column multiplier of the chart. Thus on the full code \(\ell=\phi+\log c_u-\log c_u\circ\sigma\). In (X2) let
\[
 A=(\Delta c_u)^\kappa,\qquad D=c_u^{-\kappa},\qquad
 \mathcal A(z)=\int_{s_0=z_0} A(s,z)H_{z_0}^{\sharp}(s,z)\,dm_\sharp^-(s).
\]
Here \(H^{\sharp}\) is the density of (T10) at \(t_\sharp\); all quantities are in the chosen chart. Both \(A,D\) are positive bounded Hölder functions on the full code. The function \(\mathcal A\) is bounded above and below by positive constants and is Hölder in \(z\). Indeed the normalized finite-past densities of T §6 have uniformly Hölder logarithms in the common future: when two tails agree in their first \(j\) symbols, variation of the \(n\)-step sum along a fixed length-\(n\) prefix is bounded by \(C\sum_{l=1}^n\theta^{j+l}\), \(0<\theta<1\), and the initial eigenfunction contributes \(O(\theta^{j+n})\). Normalization is constant in the future variable. Take the uniform limit and multiply by the past eigenfunction independent of that variable. Enlarging \(\theta<1\) if necessary gives the desired bound for \(\mathcal A\), and also variation \(O(\theta^r)\) for \(D\) under changes of symbols strictly before date \(-r\).

Let \(\mathcal L_\sharp,\mathcal L_1\) be the one-sided transfers for \(-t_\sharp\ell-2P\) and \(-\ell\). Both have leading eigenvalue 1. Write \(m_\sharp^+,m_1^+\) for the probability dual eigenmeasures and \(h_1\) for the positive eigenfunction of \(\mathcal L_1\), normalized by \(m_1^+(h_1)=1\). For any future \(z\), let \(\mathbf E_z^1\) denote sampling its past with the probability kernel \(h_1^{-1}\mathcal L_1(h_1\cdot)\) on inverse steps. In particular \(\mathbf E_z^1 D\) uses the entire sampled past and unchanged future \(z\). Put
\[
 I_n=e^{2Pn}\int \Delta^\kappa e^{-\kappa S_n^+\phi}\,d\mu_{t_\sharp}.
\]
By the roof cohomology the integrand before the normalization factor is \(A\,e^{-\kappa S_n\ell}\,D\circ\sigma^n\). Replacing the two-sided \(D\) at the right endpoint by its value on the last \(r\) preceding symbols and full future, with a fixed admissible earlier extension for each initial state, gives \(D_r(\sigma^{n-r}z)\) and changes the normalized integral by \(O(\theta^r)\), \(0\le r\le n\). To see uniform boundedness of the normalizing mass, integrate out the left past as above with \(D=1\); transfer duality and \(\kappa+t_\sharp=1\) give exactly \(m_\sharp^+(\mathcal L_1^n\mathcal A)\), uniformly bounded since \(\mathcal L_1 h_1=h_1>0\).

For the truncated integrand the same transfer identity gives
\[
 \begin{split}
 I_n
 &=m_\sharp^+\!\left(\mathcal L_1^r
               (D_r\,\mathcal L_1^{n-r}\mathcal A)\right)+O(\theta^r)\\
 &=m_1^+(\mathcal A)\,m_\sharp^+\!\left(h_1\,\mathbf E_{\cdot}^{1}D\right)
                    +O(\theta^r+\eta^{n-r}) ,\qquad 0<\eta<1 .
 \end{split}
 \tag{X3}
\]
Indeed \(\mathcal L_\sharp^n(e^{2Pn-\kappa S_n\ell}\cdot)=\mathcal L_1^n(\cdot)\). Apply the mixing real transfer estimate only to the **fixed** Hölder function \(\mathcal A\) for the first \(n-r\) steps. Multiplication by \(D_r\) and the remaining transfer are bounded in sup norm independently of \(r\). Finally \(\mathcal L_1^r(h_1 D_r)=h_1\mathbf E_{\cdot}^{1}D+O(\theta^r)\) by the earlier-extension construction. There is no high-frequency operator estimate in this argument.

Taking \(r=\lfloor n/2\rfloor\) in (X3) and using (X2) proves (X1) with
\[
 \boxed{
 C_\infty=\frac{4C_*}{\kappa^2}\,
        m_1^+(\mathcal A)\,m_\sharp^+\!\left(h_1\,\mathbf E_{\cdot}^{1}D\right)>0 .
 }
 \tag{X4}
\]
The three estimates in (X1) follow by fixed differences. For \(j\ge1\) their relative errors at \(n+j-1\) are uniformly \(O(\rho^n)\), giving the conditional excess assertion by telescoping. This computation alone does **not** substitute a diverging \(n\) into the vague limit (T1).
