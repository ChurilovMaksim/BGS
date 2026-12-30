# Direct actual leading derivative of the first marked influence (working addendum, no subleading claim)

Retain the exact source `exact_two_port_center_derivative_and_subleading_obstruction.md` SHA 67d3a524… and TRACE2462/2463. Fix a,b in compact subsets of $0<a<b$, and a bounded physical origin marker M independent of the auxiliary centers and held fixed under the b derivative. Put
\[
 E_1(b)=\frac{h^2}{t^2}\sum_i\int M E|\widetilde G_{ii}|^2.
\]
The proof of TRACE2463 gives E₁=o(1), uniformly with bounded M. Here we may also evaluate its first center derivative directly, without differentiating that dimension limit. finite rational/harmonic averages are differentiated at each fixed N, with the resolvent at r<1. The derivative of the scalar coefficient $h^2/t^2$ relative to it is uniformly bounded on these compact b intervals, so that part is o(1). The own-row reset derivative uses $\partial_t\widetilde G_{ii}=\mu_i\widetilde G_{ii}^2$, hence $|\partial_t|\widetilde G_{ii}|^2|\le2|\widetilde G_{ii}|^3$. Since $|\widetilde G_{ii}|\le C_a N$ for all contractions and $|\partial_b t|=t/N$, its contribution is bounded by $C_{a,b}h^2\sum_i\int E|\widetilde G_{ii}|^2=o(1)$, with the bounded marker inserted.

For another center j≠i (all remaining phases fixed), the exact polarized first-return formula of the working note is
\[
 D_j T_i=\frac{2t}{h^2}\overline{G^0_{ii}}\delta+\frac{2t^2}{h^3}\frac{\beta|\delta|^2}{d_j},
\quad D_j=(\partial_{\Re u_j}-i\partial_{\Im u_j}),\quad T_i=E_{\nu_{u_j}}|G_{ii}(y)|^2.
\]
The real part gives the real-center derivative. Multiplying by the prefactors $h^2/t^2$ and $t/N$ gives respective coefficients $2/N$ and $2t/(Nh)$. On a good pair as in TRACE2462, $|G^0_{ii}|\le C N/L$, since the two-port Schur gap controls $\|(I-tM_S)^{-1}\|$. On all pairs the global bound $C_a N$ suffices. The sum of $\int E|\delta|$ is bounded, and its bad portion has arbitrarily small limsup, by $2|\delta|\le(h/t)^2(|G^0_{ij}|^2+|G^0_{ji}|^2)$ and the weighted full-extension estimate. Therefore the first derivative contribution tends to zero by the ordered good-gap and bad-label limits of TRACE2462. The second coefficient is bounded and the sum of $|\delta|^2/d_j$ already tends to zero. This proves $\partial_b E_1=o(1)$ at leading order. All constants are uniform on the aforementioned compact width intervals by the same fixed-date good sets and strictly positive lower widths; b differentiation does not act on M.

Consequently the exact actual relation from (A) differentiates with its residual now separately justified:
\[
 \partial_b I_{1,M,N}=2\int M X_{a+b}(U,z)dz+2b\int M\partial_R X_R(U,z)dz+o(1).
\]
This is not the requested subleading Ward rate. In (W2) the needed $1/N$ refinement would require the complex weighted same-port contributions rather than this o(1), and the actual $E_1$ itself is not known to be o(1/N). No new registration is asserted.
