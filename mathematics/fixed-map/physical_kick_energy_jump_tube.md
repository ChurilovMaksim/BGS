# Hard kick-energy restrictions for the actual quantum map

6 December 2026. **Status:** analytic proof for the actual odd-dimensional quantization, uniform over every real value of the kick parameter. The separate scalar certificate checks a concrete feature of the fixed midpoint symbol; it is not an asymptotic or Lean proof.

## Statement

Let $A_N=\operatorname{Op}_N(g)$ for the ordinary midpoint symbol of the model, $U_N=\exp(i\tau N A_N)M_N$, and $L(q,p)=(3q-4p,-2q+3p)$ on the torus. Denote the exact spectral projections of $A_N$ by $P_a$. Define the compact relation
$$\Gamma=\{(g(x),g(Lx)):x\in\mathbb T^2\},$$
with input energy first. Fix $\delta>0$ and remove any subset $\mathcal B$ of the blocks $P_a U_NP_b$ for which $\operatorname{dist}((b,a),\Gamma)\ge\delta$. Write $U_{\rm allow}$ for the resulting matrix. There are fixed $c,C>0$ such that
$$
 \|U_N-U_{\rm allow}\|_{\rm op}\ \le\ \|U_N-U_{\rm allow}\|_{\rm HS}
 \ \le C N \exp[-cN\min(\delta^2,1)].
 \tag{1}
$$
The Hilbert–Schmidt norm here is unnormalized. For a fixed gap the error is exponentially small. For a shrinking gap $\delta_N=\sqrt{\log N\log\log N/N}$ the error is smaller than every inverse power of $N$. The same constants apply if the kick is replaced by any diagonal unit-modulus phase in the $A_N$ spectral basis, with a different phase allowed at each time.

### What the matrix estimate removes

The one-step metaplectic covariance is exact: $M_N^*A_N M_N=\operatorname{Op}_N(g\circ L)$. Also $P_aU_NP_b=\exp(i\tau Na)P_a M_NP_b$, since the phase commutes with the kick-energy projections. Thus the bound comes from the actual metaplectic step, not from small $\tau N$. If $\epsilon=\|U_N-U_{\rm allow}\|_{\rm op}$, then the telescoping identity gives $\|U_N^m-U_{\rm allow}^m\|_{\rm op}\le m\epsilon(1+\epsilon)^{m-1}$. On expansion in the exact projections the trace difference is the entire signed subtotal of histories having at least one forbidden jump. For two histories, the difference of the squared trace moduli removes the entire paired subtotal in which either history has a forbidden jump. Thus (1) with the shrinking gap preserves the full weighted Heisenberg-time pair test to every polynomial precision. It does not bound an arbitrary subfamily of the removed signed union.

## Coherent-state moment bound

Set $\hbar=(2\pi N)^{-1}$. Use the exact torus coherent-state resolution $N\int |\varphi_x\rangle\langle\varphi_x|\,dx=I$ from [the coherent trace construction](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md#6-exact-coherent-frame), with $\varphi_x=\Theta\psi_x$. For a fixed real trigonometric polynomial $f$, put $H=\operatorname{Op}_N(f)$. For $1\le j\le c_0N$,
$$
 \|(H-f(x))^j\varphi_x\|
 \ \le C(1+j)^2\bigl(C\sqrt{j/N}\bigr)^j .
 \tag{2}
$$

To see this, before periodizing, center the plane coherent state at zero and dilate by $\sqrt\hbar$ to the fixed Gaussian. Exact Weyl covariance writes the centered finite Fourier sum as a sum of $c_k e^{2\pi i k\cdot x}(T_{\sqrt\hbar v_k}-I)$ with finitely many fixed $v_k$. Each Weyl difference is the integral from $0$ to $\sqrt\hbar$ of $L_k\exp(s L_k)$, where $L_k$ is the corresponding linear skew-adjoint generator. Move all exponential factors to the left in a product of $j$ such integrands. By the Weyl commutation relation each reassignment changes $L_k$ only by an imaginary scalar of size at most $Cj\sqrt\hbar$. Each remaining linear generator increases the Hermite degree by at most one, with operator bound $C\sqrt{j+1}$ on levels up to $j$; the scalar error obeys the same bound since $j\le c_0N$. The vector after the generators and before the single product displacement therefore has norm at most $(C\sqrt j)^j$ and lies in the first $j+1$ levels. The integration cube contributes $\hbar^{j/2}$ and the sum of absolute Fourier coefficients contributes only $C^j$.

Periodization after reinstating scales and translations costs at most $C(1+j)^2$. Indeed, for a vector $w$ in Hermite levels $0,\ldots,j$ the ladder identities and one-dimensional Sobolev bound give $\sup_u(1+|u|)^2|w(u)|\le C(1+j)^2\|w\|$. In the sampling formula for $\Theta$, use the weights $W_i=(1+|i/N-q|/\sqrt\hbar)^{-2}$ at an arbitrary displaced center $q$. Each sum over a residue class mod $N$ is uniformly bounded, and $\sum_i W_i\le C(1+N\sqrt\hbar)$. Squaring and summing the samples by this bound costs squared prefactor $CN^{-1}\hbar^{-1/2}(1+N\sqrt\hbar)=O(1)$. The displaced momentum has modulus-one phases. This proves (2) also after periodization.

By the spectral theorem, the complete squared weight of $\varphi_x$ in eigenvalues of $H$ a distance $s$ or more from $f(x)$ is bounded by $s^{-2j}\|(H-f(x))^j\varphi_x\|^2$. Choose $j=\lfloor c_1N\min(s^2,1)\rfloor$ with $c_1$ small and use (2), or use the uniform coherent norm if this $j$ is bounded. The squared weight is $\le C\exp[-cN\min(s^2,1)]$.

## Arbitrary hard masks without counting eigenvalues

Put $Q_a=M_N^*P_aM_N$. Removing the unitaries on the left of the masked difference, it is enough to bound $\sum_{\mathcal B}Q_aP_b$. Insert the coherent frame to represent this as $N\int F_x\,dx$, where
$$F_x=\sum_{(a,b)\in\mathcal B}|Q_a\varphi_x\rangle\langle P_b\varphi_x|.$$
The summands are orthogonal in Hilbert–Schmidt space: inner products factor into the left and right columns of two orthogonal projection families. For each $x$ and each forbidden pair, at least one of $|a-g(Lx)|$, $|b-g(x)|$ is $\ge\delta/\sqrt 2$. The orthogonal sum thus has
$$
 \|F_x\|_{\rm HS}^2\le\|\varphi_x\|^2
 \left(\sum_{|a-g(Lx)|\ge\delta/\sqrt2}\|Q_a\varphi_x\|^2+
       \sum_{|b-g(x)|\ge\delta/\sqrt2}\|P_b\varphi_x\|^2\right).
$$
Apply the complete tail estimate to $g\circ L$ and $g$ and integrate. This proves (1), including degenerate energy eigenspaces and arbitrary subsets of the forbidden blocks.

## A nonempty physical sector

Using $h_q=\cos(14\pi q)$, $C_q=\cos(2\pi q)$, $S_q=\sin(2\pi q)$ and $C_p=\cos(2\pi p-\alpha)$, the exact midpoint symbol is
$$g=h_q-.1+(1-h_q)(1+C_q)(.1+.01S_q)+.01(1+h_q)(1-C_q)C_p,\qquad
 e^{i\alpha}=(-3+4i)/5.$$
The [finite certificate](../../computations/verification/physical_kick_energy_cap_replay.js) gives $\max_x [g(x)+g(Lx)]/2<.93434$. Thus the exact energy blocks with $(a+b)/2\ge .935$ are a forbidden sector at a fixed positive distance from $\Gamma$. On each of the rectangles with $|q-3/7|\le10^{-3}$ or $|q-4/7|\le10^{-3}$ and circle distance $|p-\alpha/(2\pi)|\le1/40$ the elementary cosine bounds give $h_q>.999$, $1-C_q>1.892$, and $C_p>.987$, so $g>.9362$. Their total area is $1/5000$. Fixed finite Fourier moments of the Weyl symbol, then polynomial approximation of continuous functions, give the normalized spectral Weyl law for $A_N$. Consequently $\liminf_N\operatorname{rank}(P)/N\ge1/5000$ for $P=\mathbf 1_{A_N>.9355}$, yet $\|P U_NP\|_{\rm op}\le C e^{-cN}$ by (1).

The certificate uses an integer enclosure of the cosine table by half-angle square-root intervals at scale $10^{20}$, then an integer grid calculation at scale $10^6$ over $4096^2$ nodes. The rounded symbol at every node differs from the exact value by less than $.00002$: the errors in scaled $R=(1-h_q)(1+C_q)$, $v=.1+.01S_q$, the separable $q$ term, and the $p$ coefficient are at most $9$, $.53$, $6$, and $.59$ units respectively, while the error in the rounded $C_p$ is at most $3.4$ units. The resulting integer maximum for twice the two-step mean is $1{,}867{,}488{,}327{,}740$ at scale $10^{12}$. Between nodes, the sum of the sup bounds on the two pure second derivatives of the mean is at most $(2\pi)^2(.79)(81+841+1+1521)$. Here $\|\widehat g\|_1\le1.58$, original coordinate frequency bounds are $(9,1)$, and transported bounds are $(29,39)$. Tensor linear interpolation adds at most the sum divided by $8\cdot4096^2$, bounded by $.000575412$. All three margins sum to less than $.93434$. This certificate and the rank estimate are not needed for the general arbitrary-mask theorem.

**Boundary.** The proof does not show that compatible energy words shadow a single actual orbit at long times. It gives no estimate of the signed subtotal over those retained words, does not identify the coordinate or classical primitive-orbit shadow sectors with these histories, and does not close BGS-TRACE-005 or BGS-BGS-001.
