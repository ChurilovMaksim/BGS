# A finite, explicitly enumerable flat change of basis inside every true charge packet

Companion to 50164b27d436b27da671fce77e302e6ffb74428f78b4d93da85367f9702cec0b.
There is no need to choose an unspecified Haar basis. Given *any* prescribed
orthonormal microbasis e_0,…,e_{m−1} in a nonempty true charge block of
rank m=d_j, a single diagonal phase mask followed by the m-dimensional
discrete Fourier transform gives the required good basis. Its every column
has *exactly flat* coefficient modulus 1/√m in that prescribed microbasis.

**Explicit list, without random variables.** Fix L=2m²+1,
a_u=L u+u², M=2a_{m−1}+1 (M=1 at m=1). For b=0,…,M−1 and k=0,…,m−1
take
$$
 \psi_{b,k}=m^{-1/2}\sum_{u=0}^{m-1}
      \exp[2\pi i(b a_u/M+k u/m)]\,e_u .
$$
Each b gives an orthonormal basis; the list has O(m³) bases. The distinct
unordered pairs of indices have distinct integer sums a_u+a_v, all between
0 and M−1. Indeed equality forces equality of u+v by the quotient on
division by L, and of u²+v² by the remainder, so the two unordered pairs
agree. Thus the average of exp[2π i b(a_u+a_v−a_w−a_z)/M] over b is zero
unless those unordered pairs coincide. There is no group assumption on
m, no need to find primes and no large-N number-theoretic input.

Keep G and D_j from 50164b27, set v_u=G e_u, and
ρ(v)=Tr_2|v⟩⟨v|. For each k separately this finite phase identity yields
$$
 \frac1M\sum_b \operatorname{Tr}\rho(G\psi_{b,k})^2 =
     \operatorname{Tr}D_{j,1}^2+\operatorname{Tr}D_{j,2}^2
       -m^{-2}\sum_u\operatorname{Tr}\rho(v_u)^2
     \le 4/(N p_j).
$$
The two balanced pairings give the two marginal-purity contractions and
are counted twice exactly at u=v=w=z, yielding the explicit subtraction;
the Fourier column phases cancel in all surviving terms. Choose a b_j
minimizing the average over k. This separately ensures the purity bound
on **every nonempty block**, including a singularly trimmed block, not
just the absolute weighted sum. All choices use only the given matrices
and the finite list, independent of any later rank budgets or true clocks.

In addition to all the simultaneous conclusions of 50164b27, write
Δ_j=1−Tr D_j, with Σ_j p_jΔ_j≤Δ. On **each** block and all adaptive
rank budgets r_k after the basis choice one has
$$
 \frac1m\sum_k F_{r_k}(\psi_{b_j,k})
 \le \Delta_j+2\sqrt{\frac{m^{-1}\sum_k r_k}{Np_j}},\qquad
 \frac1m\sum_k S(\psi_{b_j,k})
 \ge (1-\Delta_j)\log_+(Np_j)-4 .
$$
The first follows by contraction of each ordered singular value and
Cauchy exactly as in the main source, and the second by its same
rank-tail integral up to log_+(Np_j). For any reference pure basis
transported by the same true unitary as the charge block, the exact
mutual-unbiasedness is preserved at every time. The physical inputs
are not independently phase randomized: this is a constructive change
of coordinates inside each actual subspace. This does not establish
delocalization in every basis, nor large entanglement in every column.
