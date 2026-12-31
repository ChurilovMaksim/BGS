# The exact short-time positive-certificate cost for the original Planck spectral measure

Use the original closed fixed-coupling odd tower, \(Q=\mathrm{Ad}\,U_N\), and the actual positive synchronous Gabor contact \(B=\sum_{x,y}|\langle g_x,g_y\rangle|^2 E_x\otimes\bar E_y\). No true spectral value, weight or mark is replaced. Write \(\mu(d\phi)=\operatorname{Tr}(B\,dE_Q(\phi))\), \(\Omega=I/\sqrt N\) for the normalized physical Bell vector, \(\beta_N=\langle\Omega,B\Omega\rangle\), and \(\mu^\circ=\mu-\beta_N\delta_0\). The latter removes **one** genuine eigenline, not all stationary eigenvectors and not the label-space scalar floor. Both measures are nonnegative. Let \(G_m=\sum_{g^m z=z}|\det(I-Dg^m(z))|^{-1}\) for the actual classical map of the signed Planck trace theorem. With \(c_m=G_{|m|}-1\) for nonzero integers define the real-analytic periodic functions
\[
 g_0(\theta)=\sum_{m\ne0}c_m e^{im\theta},\qquad
 g_1(\theta)=\sum_{m\ne0}|m|c_m e^{im\theta}.
\]
Take \(L=\lfloor c\log N\rfloor\) with a fixed sufficiently small positive \(c\); more generally any diverging \(L\le c\log N\) below. For fixed \(K<\infty\), \(0\le h\le K/N\), and a positive measure \(\sigma\), define its **actual optimum** \(M_{\sigma,L}(\theta,h)=\inf\int F\,d\sigma\), over all real trigonometric polynomials of degree \(<L\) that are nonnegative on the whole circle and at least one throughout \(|\phi-\theta|_{\mathbb T}\le h\). At \(h=0\) only the center needs domination. Then uniformly in the angle and these widths, for system constants \(\gamma,\kappa>0\),
\[
\begin{split}
 M_{\mu^\circ,L}(\theta,h)
  &=\frac{N-\beta_N}{L}
     +\frac{g_0(\theta)}{2L}-\frac{g_1(\theta)}{2L^2}
       +O_K\big(L/N+N^{-\gamma}+e^{-\kappa L}/L\big),\\
 M_{\mu,L}(\theta,h)
  &=\frac{N-\beta_N}{L}
     +\beta_N\left|L^{-1}\sum_{j=0}^{L-1}e^{ij\theta}\right|^2
     +\frac{g_0(\theta)}{2L}-\frac{g_1(\theta)}{2L^2}
       +O_K\big(L/N+N^{-\gamma}+e^{-\kappa L}/L\big).
\end{split}                                                            \tag{1}
\]
Here \(\beta_N=1/2+O(e^{-c' N})\). Thus at the original microscopic target arc, *even the best* positive certificate from these exact closed-map Planck moments costs \(N/L+O(1)\), vastly larger than \(\log N\). On the scale \(\theta=\xi/L\), removing the Bell vector changes the optimum by \(\tfrac12(\sin(\xi/2)/(\xi/2))^2+o(1)\). After Bell removal the next profile \(L M_{\mu^\circ,L}-(N-\beta_N)\) tends uniformly to \(g_0/2\), which is nonconstant in this actual nonlinear system: its first Fourier coefficient is \((G_1-1)/2=5\pi\tau+O(10^{13}\tau^2)\), strictly between \(15\tau\) and \(16\tau\) for the literal \(\tau=10^{-80}\). This subleading signal is a statement about the original genuine positive spectral response, not an extrapolation of an individual Heisenberg-time return. When \(h=0\), the optimum is also the exact largest mass which any positive measure with **all the very same complex moments** of orders \(|m|<L\) could put at \(\theta\).

## 1. Genuine Toeplitz input and two quadratic perturbation scales

Tight-frame rows of the actual squared overlap sum to \(N\); \(\operatorname{Tr}E_x=1/N\) and there are \(N^2\) labels, so \(\mu(\mathbb T)=\operatorname{Tr}B=N\) exactly. The Weyl-axis diagonalization b74c239b gives the claimed physical Bell weight; \(Q\Omega=\Omega\). For \(m\ne0\) within this log corridor, cbf0103e §3 (5) with *one* contact and \(b_0(0)=1/2\), then conjugation at negative dates, gives
\[
  \widehat\mu(m)=\tfrac12G_{|m|}+O(e^{C|m|}N^{-1/2}),
  \qquad
  \widehat{\mu^\circ}(m)=\tfrac12 c_m+O(N^{-\gamma}).
                                                                        \tag{2}
\]
Choose \(c\) small enough here and in the preceding native theorem. Its admitted actual weighted-periodic estimate gives \(c_m=O(e^{-\kappa'|m|})\). The small but nonzero first coefficient follows from its doubly centered first-clock calculation: the actual response is \(-\tfrac12(G_1-1)=-5\pi\tau+O(10^{13}\tau^2)\) with the stated strict sign margins. The label-space scalar-centered opening is not being declared a positive spectral measure.

For \(\sigma=\mu,\mu^\circ\), define \(T_{ij}=\int e^{i(j-i)\phi}\,d\sigma(\phi)\) for \(0\le i,j<L\) and \(v_j=\exp(-\mathrm i j\theta)\). For \(p(\phi)=\sum a_j e^{ij\phi}\), this convention gives \(p(\theta)=v^*a\) and \(\int|p|^2d\sigma=a^*Ta\). Put \(m_N=N-\beta_N\). For the centered Gram \(T^\circ=m_N I+E\), \(E_{ii}=0\) and (2) gives \(\|E\|_{\rm op}\le C+O(LN^{-\gamma})=O(1)\), by row sums. For the uncentered Gram, add the **actual** rank-one \(\beta_N{\bf1}{\bf1}^*\); the total deviation from \(m_N I\) is \(O(L)\). Both Grams are positive definite for all sufficiently large \(N\).

The point optimum in either case is \(1/(v^*T^{-1}v)\). Indeed every nonnegative trigonometric polynomial of degree \(<L\) is \(|p|^2\) with \(\deg p<L\): for a nonzero polynomial of exact degree \(d\), multiplying the Laurent polynomial by \(z^d\) pairs its roots off the circle as \(\alpha,1/\bar\alpha\), including multiplicities. Boundary roots have even multiplicity by nonnegativity in the real angle. Choose one from each reciprocal pair (with multiplicity) and half of each boundary block. The resulting polynomial times its circle-reflected conjugate agrees with the Laurent polynomial up to a constant; evaluation at a nonzero boundary value makes this constant positive after matching to \(|p|^2\). The zero polynomial does not qualify as a majorant. After an inessential constant phase, minimizing with \(|p(\theta)|\ge1\) is the stated quadratic minimization with \(v^*a=1\), by Cauchy–Schwarz in the positive \(T\)-metric.

For \(T=m_N I+A\) one has the elementary uniform expansion
\[
 \frac1{v^*T^{-1}v}
    =\frac{m_N}{L}+\frac{v^*Av}{L^2}
            +O(\|A\|^2/(N L)).                                        \tag{3}
\]
For \(\|A\|/m_N=o(1)\), expand the inverse through its linear term with norm remainder \(O(\|A\|^2/m_N^3)\), then take an ordinary scalar reciprocal using \(\|v\|^2=L\). The errors are \(O(1/(NL))\) for the centered and \(O(L/N)\) for the uncentered input. At the explicit trial polynomial \(p_\theta(\phi)=L^{-1}\sum_{j<L}e^{ij(\phi-\theta)}\) the *exact* integral already equals the first two terms on the right of (3). Its squared modulus is at least \(1-C_K L^2/N^2\) throughout the required arc, by the cosine expansion of its square (or \(1-\cos t\le t^2/2\)). Scaling the trial by this squared-modulus floor in the nonnegative majorant thus costs only \(O_K(L/N)\) in either case. The lower bound is the point optimum in the same Gram. This also covers zero-width targets and arcs crossing the angle convention's cut.

Finally, the part of \(v^*Av/L^2\) due to \(E\) equals
\((2L)^{-1}\sum_{0<|m|<L}(1-|m|/L)c_m e^{im\theta}+O(N^{-\gamma})\)
(the sign of \(\theta\) is immaterial for this real even classical sequence). Completing the exponentially decreasing sums gives \(g_0/(2L)-g_1/(2L^2)\) with the remainder displayed in (1), reducing \(\kappa<\kappa'\) if necessary. The rank-one part supplies the normalized squared Dirichlet profile exactly.

## 2. Why using the *exact* short moments rather than their estimates cannot improve this positive bound

Let \(T\) be either true positive definite trigonometric Gram. A positive measure placing mass \(a\) at \(\theta\) must have \(T-a vv^*\succeq0\), whence \(a\le(v^*T^{-1}v)^{-1}\). At equality the subtraction is positive semidefinite and Toeplitz. For clarity every such finite Toeplitz form \(h_{ij}\), \(0\le i,j<L\), has a positive circle representing measure: realize it as the Gram of finite vectors \(x_j\); the map \(\sum_{j<L-1}c_jx_j\mapsto\sum_{j<L-1}c_jx_{j+1}\) is an isometry between its two equal-dimensional ranges by the Toeplitz identity and extends to a unitary on the whole finite span. Its \(x_0\) spectral measure represents the form, including any rank defect (and zero form). Add back \(a\delta_\theta\); it has exactly the original moments. An extra atom at the same point would violate the already proved maximality. This is finite truncated-positive-moment duality, not a physical spectral construction. No altered Floquet operator or possible limit for the original spectrum is claimed. Since an arc contains its center, this same obstruction applies to every positive inference about its total mass based on these truncated moments alone.

The hoped-for input was a true \(O(\log^{o(1)}N)\) microscopic Planck mass cap, which could control the original unweighted crowding by positive cluster injection. Equation (1) shows concretely where this route fails at short times, even after stationary Bell subtraction and optimization and even though the nontrivial periodic-orbit correction can be resolved. This does **not** preclude a proof from longer native traces, matrix-valued or nonpositive dynamical information, joint structural data, or higher-order correlations. It proves neither \(C_N=o(\log N)\) nor \(I=1\) for an unheated stationary component. Fejér–Riesz factorization, Christoffel minimization and the finite trigonometric moment representation are classical elementary tools, with proofs included; no novelty is claimed for them.
