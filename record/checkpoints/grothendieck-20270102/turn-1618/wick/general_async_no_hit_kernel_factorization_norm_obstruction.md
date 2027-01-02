# A genuine obstruction to dimension-free edge-factor contraction for asynchronous no-hit schedules

For the literal soft mesh mark χ=C^-1 Σ_i g_i(x)g_i(y) of 40d38, or the near-Boolean χ of bf86, take a mutually separated subcollection of required mesh centers x_1,...,x_M', at separation ≥δ_N by a fixed larger packing constant. Its cardinal M'≈δ_N^-2→∞; actual cell plateaux give χ(x_j,x_j)≥c_0>0 uniformly, while off-diagonal χ(x_i,x_j)≤C M E_N for i≠j, by the true hard exterior condition (for Boolean χ diagonal even ≥1−2E_N). Set A_ij=1−χ(x_i,x_j), a genuine tested submatrix of the actual asynchronous edge factor.

Suppose this factor has a Hilbert feature representation A_ij=<v_i,w_j> with both max_i||v_i|| and max_j||w_j|| bounded. For arbitrary complex Hilbert vectors, nuclear norm inequality gives
||A||_* ≤ ||V||_F ||W||_F ≤ M' (max_i||v_i||)(max_j||w_j||).
Indeed take column factorization from the finitely many test vectors, then Schatten Cauchy. There is a direct lower bound even for variable diagonal deficits d_i=χ(x_i,x_i). Let P=11^T/M', the rank-one constant projection, and J=11^T. The matrix S=2P−I is a self-adjoint unitary. For A≈J−diag(d_i),
Tr(SA)=M'+(1−2/M')Σ_i d_i +O(M'^2 E_N M).
By duality ||A||_*≥|Tr(SA)|. Therefore any such factorization has product of feature sup norms at least
1+c_0(1−2/M')−O(M'M E_N),
which tends to at least 1+c_0>1. The conclusion applies to the actual evaluated soft kernel, not just an artificial 0/1 example; no claim that its full graph-contraction norm must always attain this lower bound.

In particular one cannot obtain a dimension-free norm-one asynchronous memory network merely by factoring each analytic edge as an inner product of two unit-norm controlled environments and composing contractions. For all-balanced-round schedules 40d38 with K~polylog·m edges, the resulting naive inflation exponential in K overwhelms a one-body logarithmic damping gap. Scaling χ by ε reduces the lower-bound excess to order ε but the number of edges needed for the same success floor rises as 1/ε, so this naive product estimate does not improve the exponential budget. (For bf86 short-grid schedules K~polylog only, the inflation is subexponential m, but those schedules no longer provide a full-clock damping word either.)

The obstruction is not an impossibility of signed cancellation: exact graph-specific routing, coherent cancellations among feature components, or genuine two-body dynamics may beat this naive bound. It only falsifies the automatic inference from bounded-degree analytic edge factors to an operator-valued contraction with no multiplicative cost, particularly for asynchronous pair dates where the synchronous joint transfer theorem does not apply.
