# Exact bounded-quantum-kick Gauss bound for mixed-sign native path flats

**BGS-TRACE-449 (scoped).**

Take \(U_N(\alpha)=e^{i\alpha A_N}M_N\) with the actual frozen generator and odd \(N\ge3\), where \(|\alpha|\le A_0\) for any specified finite \(A_0\). Consider any fixed collection of native plus paths (ordinary amplitudes) and minus paths (conjugates), with \(R\) one-step edges in total and \(B_o\) open paths. Count positions cyclically for each closed path, leaving \(R+B_o\) coordinate occurrences. Impose any nonempty fixed affine flat \(X\) obtained by partitioning these occurrences into independently variable signed blocks \(x_a=\varepsilon_a y_{b(a)}+t_a\), \(\varepsilon_a=\pm1\), and arbitrarily pinned occurrences. A redundant description can always use one variable per unpinned block. Write \(j=R+B_o-\#\{\text{unpinned blocks}\}\). The endpoint tensor of the signed constrained sum, denoted \(A_X\), has unnormalized Frobenius norm; when all paths are closed this is absolute value.

Condition on its outer endpoint indices. There are \(e\) variable blocks containing some outer endpoint and \(d=R+B_o-j-e\) remaining free variables. Restrict the single-edge symmetric matrix \(\begin{psmallmatrix}-3&1\\1&-3\end{psmallmatrix}\) to these free variables using the signed occurrence map for that edge, multiplying by \(-1\) for a minus edge; sum all such pullbacks to form the \(d\times d\) integer matrix \(H\). Repeated endpoints in one block are pulled back with their signs, not counted as separate variables. The matrix \(H\) is independent of the numerical endpoint values, grid shifts and Fourier modes. Set \(\rho=\operatorname{rank}_{\mathbb Q} H\), including \(\rho=0\) for the empty matrix. Then
\[
  \|A_X\|_F \le C_{A_0}^{\,R}N^{(B_o-j)/2}
                       \sqrt{|\ker(H\bmod N)|}
     \le \widetilde C_{A_0}^{\,R}N^{(B_o-j+d-\rho)/2}.
\]
In particular a nonsingular integer mixed Hessian buys the same \(N\)-exponent as in a one-sign flat, even at composite moduli. A synchronous diagonal pair has zero \(H\), so its true diagonal contribution is not discarded. These are fixed-flat estimates, valid even for long paths but with a constant exponential in \(R\); they are not statements about a sum over all affine patterns, and the bounded-\(\alpha\) hypothesis does not include the fixed nonzero physical \(\tau\) when \(\alpha=N\tau\to\infty\).

## Exact proof

By the [Weyl character expansion used for the weak-kick ramp](physical_native_equal_occupation_reversal_crossover.md), \(U_{xy}/M_{xy}\) has a discrete Fourier expansion with coefficient \(\ell^1\) norm at most \(\exp(A_0\|a\|_W)\), independently of modulus. This holds for conjugates with opposite characters as well. After the affine substitution each Fourier product is a character in the free variables. The bare signed phases therefore give exactly the polynomial \(\bar8 z^{\mathsf T}H z+L\cdot z+\text{constant}\) on \((\mathbb Z/N)^d\), for each shift-dependent and Fourier-dependent \(L\). For any such \(L\), the squared magnitude of the complete sum is exactly
\[
 \left|\sum_z e_N\!\left(\bar8 z^{\mathsf T}H z+L\cdot z\right)\right|^2
  =N^d\sum_{v\in\ker(H\bmod N)} e_N(L\cdot v).
\]
To see this, substitute \(z+v\) and \(z\) for the two summation variables and sum first in \(z\); the cross coefficient \(\bar4\) is a unit. The quadratic term at \(v\) vanishes on the kernel. The last character sum is either its group cardinality or zero. Thus the pointwise absolute sum, including all Fourier weights and one-step prefactors, is bounded by \(C_{A_0}^R N^{(d-R)/2}\sqrt{|\ker(H\bmod N)|}\). There are at most \(N^e\) supported endpoint tuples because each variable endpoint block contributes one degree of freedom, giving the first estimate.

For the second, integer Smith normal form yields \(|\ker(H\bmod N)|=N^{d-\rho}\prod_{i=1}^{\rho}\gcd(N,s_i)\) for its positive invariant factors. Their product divides every nonzero rank-size minor and hence is at most the absolute value of any chosen nonzero one. If \(n_i\) is the native incidence count of the \(i\)-th remaining variable block (loops count twice), the row absolute sum is at most \(4n_i\), and \(\sum_i n_i\le2R\). This is true after aggregating repeated endpoints, since signs and collisions cannot increase the sum of absolute contributions. Hadamard, bounding Euclidean row norm by the absolute row sum, gives \(|\det H_{I,J}|\le\prod_{i\in I}4 n_i\le C^R\): each nonzero selected row has \(n_i\ge1\) and \(4n_i\le 4^{n_i}\). The empty product is one if \(\rho=0\).

For example, one plus and one minus cycle on the same variable positions have cancelling diagonal incidence; isolated opposite-sign exclusive-edge pairs retain \(H=\begin{psmallmatrix}0&\pm1\\\pm1&0\end{psmallmatrix}\) and buy a complete factor \(N\) relative to absolute summation on the pair. Identical forward copies instead have \(H=0\) and buy none. More complicated signed cancellation is governed here by a concrete integer nullity, not by whether individual vertices have a majority of one sign.
