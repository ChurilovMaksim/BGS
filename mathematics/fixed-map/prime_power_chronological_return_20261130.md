# Discrete prime-power return bounds at the literal kick

For every odd prime power \(N=p^e\) between \(10^{16}\) and \(7.25\cdot10^{52}\), the physical expectation of the fixed 100,000-spacing [bounded modulated count](shared_return_orders_20261130.md) exceeds the Haar CUE and Sine₂ reference expectations by more than 0.140. Through \(7.40\cdot10^{52}\), the gap is more than 0.056. Both bounds use the original operator at \(\tau=10^{-80}\). They do not assert a fixed-coupling limit or any comparison for general composite dimensions above the all-odd cap.

The chronological trace estimate, phase centering and reference mean \(<0.036\) from the [shared-order proof](shared_return_orders_20261130.md) apply directly. This note only improves their input bounds using the prime-power restriction.

## Use local content and separate antipodal labels on short blocks

Let \(R_p=r_p/p\) for the bare order at \(p\), and \(K_p=1+1/p\). Then \(r/N\le R_p\) because \(r_{p^e}\mid r_p p^{e-1}\). In the lag bound the coefficient \(D_{uv}\) is replaced by its \(p\)-part, which bounds \(\gcd(N,D_{uv})\). For a Weyl label \(v\), its orbit repeat is at most the \(p\)-part \(L_{v,p}\) of its coordinate gcd: after division by that part the remaining label is primitive at \(p\), and the congruence kernel down to the reduced modulus has size at most \(L_{v,p}\). The labels at \(p=3,5,7\) lose at most two exponents and \(N\ge10^{16}\) leaves a positive reduced exponent. Other labels already have \(p\)-part one.

For a contiguous subblock of length less than \(r/2\), the two orbits of \((0,\pm7)\) have disjoint outputs inside the subblock. If \(p\ne7\), a power taking one label to the other acts as \(-I\) on the basis \(v,\sqrt2 v\) modulo \(N\), so it is at position \(r/2\bmod r\), if present. If \(p=7\), reduce by seven and use the odd order \(3\cdot7^k\) at every positive reduced exponent. Therefore their contribution to the squared linear norm per time index is at most \(2\cdot0.45^2 L_{(0,7),p}\). The remaining labels are grouped by their distinct integer norm before squaring, just as in the shared-order proof. Adding the squares of their orbit-weighted absolute masses defines \(A_p^2\) together with the dominant contribution. Thus for any subblock of fraction \(x\) of the return and length below \(r/2\),
\[
 \|X\|_2\le a\sqrt x,\qquad a=A_p|\tau|N^{3/2}\sqrt{R_p}.
\]

For the quadratic moment, define \(Z_p\) by the same label sum as in the shared-order proof, using the \(p\)-parts for both lag content and repeat factors. For the four dominant pairs at \(p=7\) instead use the quotient by seven, with reduced odd content one and the safe multiplier \(7^3/7=49\); the remaining ratios of arithmetic factors are at most one. With \(\mathcal D(N)=1+e(1-1/p)\) and \(\omega(N)=1\), the input bound becomes
\[
 b=Z_p\,\tau^2N^3\sqrt{R_pK_p\,\mathcal D(N)}.
\]
The order symmetry still yields \(\|Y\|_2\le bx/\sqrt2\).

## Exact finite verification

At either stated cap \(X_0\), for each prime \(p<167\) evaluate the positive upper inputs at \(N_0=p^{\lfloor\log_p X_0\rfloor}\), the largest feasible power, and use its exact exponent. Both inputs are increasing in \(N\) along that tower. The replay finds the order \(r_p\) by integer matrix iteration on the first coordinate vector, a cyclic vector for this particular matrix because its second entry after one step is \(2\), a unit at odd \(p\). For all primes \(p\ge167\), all label and pair contents are smaller than 167, so these parts are one, use \(R_p,K_p\le168/167\), \(N_0=X_0\) and the upper bound \(1+\lfloor\log_{167}X_0\rfloor(1-1/p)\) for \(\mathcal D\). In the product \(K_p\mathcal D\) the endpoint \(p=167\) still upper-bounds all those \(p\): for a fixed exponent \(e\ge1\), \((1+x)(1+e(1-x))=1+e+x-ex^2\). To avoid assuming it increases at every possible \(e\), it suffices here that the exponent bound is at most 24, hence \(2ex<1\) on \(0<x\le1/167\).

Cut the return into 12 nearly equal blocks; when \(r\ge8192\) each block and all its subblocks have length strictly below \(r/2\). Replay the same real trace bound
\[
 1-(a\sqrt{12}+b/\sqrt2)^2/2-10ab\sqrt{1/12+1/8192}
 -(10/7)b^2(1/12+1/8192).
\]
When \(r<8192\), the direct telescope gives normalized distance less than \(10^{-23}\). The [integer replay](../../computations/verification/prime_power_chronological_replay.cjs) checks the finite prime list, weighted constants, positive radical bounds and the two finite comparisons using outward-rounded integer arithmetic. None of these computations approximates eigenphases.

## Keep the angular distance and the exact constant term

Two refinements give a larger certified range, with no change to the operator or the statistic. First, the divisor calculation gives, before factoring out \(K_p(N/r)\), the coefficient \(1+D_{uv}K_p(N/r)\). Hence after factoring it, use \(D_{uv}+r/(NK_p)\) in place of \(D_{uv}+4/3\). At a prime power the new additive term is at most \(r_p/(p+1)\). This also bounds the additive term in the reduced \(7\)-power modulus of the four dominant pairs, since the local base prime is unchanged. The exact replay rounds each resulting radical upward.

Second, unit vectors on the real Hilbert–Schmidt sphere have spherical distance \(\arccos(\operatorname{Re}\langle v,w\rangle)\), which is at most the length of any piecewise smooth path connecting them. Keep the angle in the proof for the unitary comparison product: if \(\theta=a\sqrt{12}+b/\sqrt2\), its normalized real trace is at least \(\cos\theta\) as long as \(\theta<\pi\). Replay checks the stronger bound \(\theta<2\). For \(0\le\theta\le2\), the alternating cosine series gives the rigorous lower polynomial \(1-\theta^2/2+\theta^4/24-\theta^6/720\); evaluate this using the outward upper angle after using monotonicity of the cosine. Subtract the same trace-norm comparison error as before.

Compute actual orders and greatest feasible sizes for every prime below 4099 to remove a coarse exponent loss. For the remaining prime powers apply the same one-row argument with 4099 in place of 167 and \(r_p/(p+1)\le1\). All label contents remain units in this last row. The exact integer comparisons with no eigensolver give:

| Upper odd prime-power dimension, starting at \(10^{16}\) | Gap strictly greater than |
|---:|---:|
| \(7.90\cdot10^{52}\) | 0.139 |
| \(8.00\cdot10^{52}\) | 0.092 |
| \(8.10\cdot10^{52}\) | 0.043 |
| \(8.15\cdot10^{52}\) | 0.018 |

The earlier two comparisons remain in the replay. Like the earlier estimates, these concern finite dimensions at \(\tau=10^{-80}\).
