# Split rare clusters force full low-to-Heisenberg and power-wide high-clock trace-energy divergence

**Stable claim:** BGS-TRACE-1179


Let fixed smooth split-prime skew V, q=p^n, N=q², phases θ_j, p_m=Tr U_q^m. Previous split divergence note proves for every ε>0 arbitrarily small actual cluster subset: T_n~q teeth, M_n~q/p^{b_n} identical-grid near-labels per tooth, b_n≤2ε n+C, unfolded pair differences o(1), and total all cycles ≤Cq, each period ≤Cq. Analytic V improves p^{b_n}≤C(log q)².

For fixed c>0 take M=⌊c N⌋. Fejér kernel F_M(x)=Σ_{|m|<M}(1−|m|/M)e(mx)=M^−1(sin pi Mx/sin pi x)^2≥0, with F_M(0)=M. Exact Fourier identity
N^−2 Σ_{|m|<M}(1−|m|/M)|p_m|²=N^−2 Σ_{i,j}F_M(θ_i−θ_j).
On rare clustered tooth pairs (distinct labels among M_n cycles), representative difference=o(1/N) uniformly hence F_M=(1−o(1))M. All other terms nonnegative. Thus RHS≥(1−o(1))M T_n M_n(M_n−1)/N² ≥ c_ε q^{1−4ε}. m=0 contribution 1, negative clocks same positive clocks, so weighted positive energy E_c=N^−2 Σ_{1≤m<M}(1−m/M)|p_m|² has lower c'_ε q^{1−4ε}, and for analytic V ≥c q/(log q)^4.

Uniform all positive-clock upper on any integer L≥1: exact cycle trace p_m=Σ_{o:T_o|m} T_o e(m phase_o). Cauchy over at most Cq cycles yields |p_m|²≤Cq Σ_o T_o² 1_{T_o|m}. Summing m=1..L gives ≤Cq Σ_o T_o² floor(L/T_o)≤Cq L Σ_o T_o=C q L N. Dividing N² yields positive-clock upper C q L/N, valid every L, every V. At L=M, E_c≤C_c q, hence exact logarithmic exponent log E_c/log q→1 for every fixed smooth V.

For any fixed θ∈(0,1), remove low clocks 1≤m≤N^{1−θ}. Their unweighted energy upper Cq N^{−θ}=C q^{1−2θ}, so choose ε<θ/2 and subtract from E_c lower; resulting Fejér-weighted band energy over N^{1−θ}<m<M ≥c_ε q^{1−4ε}. Its unweighted energy at least as large, upper C_c q, so both weighted and unweighted positive band have exact log exponent1. In particular divergence is not confined to polynomially sub-Heisenberg clocks.

Important limit: cannot deduce divergence on a prescribed fixed ratio window [aN,bN], a>0, from this argument. Low portion up to aN upper O(aq) need not be negligible compared to q^{1−o(1)}, and shifted Fejér/time-window inverse transform changes sign. No sign-free rare-cluster estimate evaluated high-only canonical V_N. Literal native 2D map also has no proven cluster subset of this asymptotic type, and exact O(q) cycle trace model belongs only to skew comparison class. General abstract form: any spectrum with r_N labels forming cluster pairs count C_N at o(1/N) gives two-sided Fejér energy minus the zero clock at least (1−o(1))(M/N²) C_N−1 (and half this lower bound for positive clocks alone); exact model-specific short-clock budget permits removal of low bands. Weak Poisson alone does not supply C_N or lower fixed high band.
