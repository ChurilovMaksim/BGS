# An explicit 32-clock endpoint horseshoe and the information ceiling for a quantum trajectory

**BGS-TRACE-417 (scoped).**

Fix the actual unitary endpoint \(E=E_{N,+}\), the actual map \(F_\tau\) and its Floquet quantization \(U_N\), \(\tau=10^{-80}\). There is **one fixed smooth binary endpoint detector** and, for every \(k\), \(2^k\) classical initial points realizing every binary word at physical clocks \(0,32,\ldots,32(k-1)\). For \(32k\le c\log N\), the actual sequential unsharp endpoint instrument recovers every such word with probability \(1-O_\tau(kN^{-\eta})\) when initialized in its corresponding coherent packet. No encoding of the words by a single \(N\)-dimensional quantum state can extend this assertion uniformly through superlogarithmic times, even with arbitrary detectors and feedback: its **average** exact-word success is at most \(N/2^k\). Separate, incompatible one-clock readouts obey a random-access entropy obstruction too. A fixed detector can also be chosen for which the time-and-area averaged error of classically labeled readout cannot vanish at superlogarithmic clocks.

These are sharp **orders** for tracking many resolved endpoint values, not an optimal constant for the entire physical Ehrenfest range, nor a bound on unconditional scalar trace statistics. No external party may hand the decoder the encoded word or initial point; independent ancillary workspaces are allowed.

## 1. An exact endpoint-resolved full shift in the actual map

Use the linear coordinates of the physical conjugacy \(F_\tau H=H A\), \(A=S^{-1}\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\). The metric of the two eigen coordinates is the quotient sup metric. Write \(P_u,P_s\) for the complementary eigendirection projections of \(A\). Let \(y=(1/4,1/8)\) be the bare period-two point, lift it to the indicated real vector, set \(m=16\) and
\[
           n=(A^m-A^{-m})y\in\mathbb Z^2,\qquad z=P_u n\bmod\mathbb Z^2.
\]
Then \(z=(1-\lambda^{-m})y\bmod\mathbb Z^2\). Indeed \(A^{\pm m}y-y\) are integer vectors. The unstable projection of \(A^m y-y\) is congruent to minus its stable projection, namely \((1-\lambda^{-m})P_s y\); subtract the unstable projection \((\lambda^{-m}-1)P_u y\) of \(A^{-m}y-y\). This proves the claimed equality. The representatives \(P_u n\) and \(-P_s n\) of the same point yield
\[
   d(A^r z,0)\le \|y\|_{\rm eig}\lambda^{m-|r|}\quad(r\in\mathbb Z).
\]
Use the unstable representative for \(r\le0\) and the stable one for \(r\ge0\). Explicitly \(\|y\|_{\rm eig}=1/(8\sqrt2)+1/16<1/4\). Thus \(z\) is homoclinic.

For every bi-infinite binary sequence \(w\) define the torus sum
\[
              x_w=\sum_{j\in\mathbb Z} w_j A^{-32j}z.
\]
The two tails converge absolutely in the torus metric; the map of the compact sequence space is continuous and \(A^{32}x_w=x_{\sigma w}\). At clock \(32i\) the term for \(j=i\) is \(w_i z\), all the other terms are bounded by the homoclinic tails, and
\[
 d(A^{32i}x_w,w_i y)
 \le \|y\|_{\rm eig}\left(\lambda^{-16}
         +\frac{2\lambda^{16-32}}{1-\lambda^{-32}}\right)<\lambda^{-16}.    \tag{1}
\]
No pseudo-orbit shadowing constant enters.

Let \(G(x)=\sin\Phi_\tau(Hx)/(16\pi\tau)\). Its \(C^{1/4}\) seminorm is \(<84\) by [the physical edge source bound](physical_edge_cumulant_hierarchy.md). At the protected origin \(G(0)=0\), and \(G(y)>.38\): [the full two-arm calculation](physical_edge_period_two_rank.md) gives bare \(153/400+\sqrt2/6400\) with literal error \(<6\cdot10^{-61}\). Equation (1) changes \(G\) by \(<84/\lambda^4<.075\). Thus at every sampled clock the scaled sine is \(\le.075\) for bit zero and \(>.305\) for bit one. Take a smooth \(p:\mathbb S^1\to[0,1]\) equal to zero when \(X=\operatorname{Im}z/(16\pi\tau)\le.1\), one when \(X\ge.3\). It may have a narrower transition within \((.1,.3)\). The resulting symbolic reads are **exact** for every \(H x_w\). Distinct sequences are distinguished at some clock and the continuous injective coding from a compact space is a homeomorphism onto its image. This is a true \(F_\tau^{32}\)-invariant two-shift with symbols resolved by the specified *physical endpoint*. In particular its endpoint record system has topological entropy at least \(\log 2\) per 32 clocks; this is not a statement about eigenangle entropy or that area is supported on this horseshoe.

A qualitative construction needs only a primitive two-sided Markov code onto the mixing map. Choose cylinders of common width \([-h,h]\) projecting compactly into the two strict plateau neighborhoods. If the coding graph has a positive \(d\)-th adjacency power, bridges of \(d\) steps join any two terminal/initial vertices; arbitrary words concatenate at spacing \(2h+d\). The explicit construction above fixes the otherwise unspecified spacing.

## 2. Positive logarithmic range for the actual sequential instrument

For a desired finite word extend by zeros, choose a physical grid point \(q_w\) nearest to \(H x_w\), and prepare its coherent packet \(v_{q_w}\). The same detector is used for every word. At sampled clocks \(t=32j<T\) its two Lüders Kraus operators are
\[
 K_{1,t}=\sqrt p(U^{-t}EU^t),\qquad K_{0,t}=\sqrt{1-p}(U^{-t}EU^t).
\]
Do not insert extra incompatible measurements at the skipped clocks. By the uniform plateau margin from (1), the grid point has the *same* prescribed reads for \(T\le c\log N\), all words at once. Indeed \(\operatorname{Lip}(F_\tau)^T/N=o(1)\) for small \(c\); the exact phase is **Hölder**, not assumed Lipschitz, and compactness plus that margin suffices. By [the individual-vector functional calculus](physical_edge_functional_calculus.md), every correct \(K_{w_j,32j}\) satisfies \(\|(K_{w_j,32j}-I)v_{q_w}\|\le C N^{-\eta}\), uniformly. Telescope the product against the identity using that each exact factor is a contraction. The correct record has probability at least \((1-CkN^{-\eta})^2\) for all sufficiently large \(N\). This is an actual experiment on one prepared state, not a simultaneous sharp observation of noncommuting matrices.

## 3. No encoding, including adaptive decoding, beats the bit budget

Suppose an arbitrary state \(\rho_w\) on an \(N\)-dimensional system is prepared for each of the \(2^k\) words above. All process dynamics, ancillas and feedback in an algorithm not told \(w\) induce final decoder effects \(M_y\ge0,\ \sum_y M_y=I\) on that input system. Thus
\[
 2^{-k}\sum_w {\mathbb P}_w(\widehat w=w)
   =2^{-k}\sum_w\operatorname{Tr}(\rho_w M_w)
   \le 2^{-k}\sum_w\operatorname{Tr} M_w
   =N/2^k .                                                               \tag{2}
\]
Constrain each success probability or only its uniform average: either way \(k-\log_2N\to+\infty\) forces the average success to zero. The same trace proof, interchanging the sums over \(w,y\), gives
\[
 2^{-k}\sum_w{\mathbb P}_w\{d_H(w,\widehat w)\le d\}
     \le \frac{N}{2^k}\sum_{a=0}^d {k\choose a}.
\]
It still imposes logarithmic time for any fixed Hamming error fraction below \(1/2\). The elementary dimension bound itself is standard; the point here is an explicit family of **actual** endpoint records that realizes its hypothesis, with a matching-order physical lower construction.

Even if the decoder wants only one bit at a time and may choose a different, incompatible POVM for each queried clock, let \(W\) be the uniform random word and \(Q\) its encoded system. With base-two entropy, the classical–quantum Holevo bound is \(I(W:Q)\le\log_2N\). By conditional entropy subadditivity and data processing/Fano for each binary bit,
\[
     \log_2 N\ \ge\ k-\sum_{j=1}^k H_2(e_j)
                   \ \ge\ k(1-H_2(\bar e)),                                \tag{3}
\]
where \(e_j\) is its average error, \(\bar e=k^{-1}\sum_j e_j\). This is [Nayak's random-access-code lower bound, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2), not a new quantum-information inequality. It rules out a vanishing tracking error for separately read clock labels as well. Coarsening so severely that the two plateaus merge changes the question rather than beating (2) or (3).

## 4. A single smooth endpoint effect that cannot be tracked even in area-and-time mean

This part does not identify a hidden initial classical point with an unconditioned sample from maximally mixed quantum output. It tests accurate probabilities **conditional on the classical input label**, averaged over true physical area. There is a fixed choice of the preceding smooth plateau detector for which this obstruction holds.

Choose a non-atomic threshold \(s_0\in(.1,.3)\) for \(X(\chi(x))\) under physical area. Such thresholds exist since there are at most countably many atoms; the image contains this interval and full support of area gives both sides positive mass. Let \(J(x)=\mathbf1_{\{X(\chi(x))>s_0\}}\) and \(b=\int J\in(0,1)\). The mixing Anosov Gibbs physical system is Bernoulli by [Bowen, *Bernoulli equilibrium states for Axiom A diffeomorphisms*, pp. 289–294](https://link.springer.com/article/10.1007/BF01780576), as stated in [Walters, Theorem 6](https://www.numdam.org/item/PSMIR_1975___S4_A26_0.pdf#page=7); no assertion is made for an arbitrary topologically chaotic but nongibbs measure. In Bernoulli coordinates approximate \(J\) in probability by a binary finite-coordinate function \(\widetilde J\), with mismatch \(e>0\) small. This follows from density of the algebra of finite cylinders in measure. For any fixed spacing \(L\) exceeding that block width, successive \(\widetilde J\) reads are independent. If \(b'=\int\widetilde J\), the true sampled bits satisfy, for every \(k\),
\[
 H(J_0,J_L,\ldots,J_{(k-1)L})
   \ge k\,[H_2(b')-H_2(e)]=:kh>0.                                        \tag{4}
\]
Indeed conditional entropy of the independent-bit vector given the true-bit vector is at most the sum of its individual binary error entropies; choose \(e\) small using \(b\in(0,1)\). This \(L\) is finite but is **not** asserted to be 32.

Narrow the smooth transition of \(p\) around \(s_0\) so \(e_0=\int|p(\chi)-J|\) satisfies \(H_2(e_0)<h\) and \(e_0<1/2\); the previous plateau properties are preserved. Given *any* measurable assignment \(x\mapsto\rho_x\), and arbitrary probability readout effects \(0\le D_j\le I\) which are not told \(x\), put
\[
 \bar d=k^{-1}\sum_{j<k}\int\left|
        \operatorname{Tr}(\rho_xD_j)-p(\chi(F^{Lj}x))\right|dx .
\]
An outcome of \(D_j\) guesses the true \(j\)-th threshold bit with average error \(e_j\). Invariance yields \(\bar e\le e_0+\bar d\). Now the uniform word entropy \(k\) in (3) is replaced by the genuine source entropy lower bound \(kh\) in (4): since \(H(J^k|Q)\le\sum_j H(J_j|Q)\le\sum_j H_2(e_j)\), the dimension bound implies \(\log_2 N\ge k(h-H_2(\bar e))\). In particular if \(k/\log N\to\infty\),
\[
                 \liminf \bar d\ \ge\ H_2^{-1}(h)-e_0>0,                  \tag{5}
\]
with the inverse on \([0,1/2]\) (and if \(\bar e>1/2\) the lower bound is automatic). The same impossibility of a **vanishing** mean holds averaged over every consecutive clock up to \(T\gg\log N\), since the sampled subsequence has positive density \(1/L\) and the other errors are nonnegative. This neither controls an unlabeled maximally mixed law nor disproves any Heisenberg-time trace conjecture.

## 5. A protected half-Lyapunov obstruction for the specific unsqueezed tent packets

Let \(p_*=(0,0)\) and let \(\lambda_*>1\) be the expanding eigenvalue of \(DF_\tau(p_*)\). In the eigen-coordinate metric \(\operatorname{Lip}F_\tau<6,\ \lambda_*>5\): [the short-kick derivative bound](physical_edge_cumulant_hierarchy.md) is \(9000\) in physical coordinates, so the kick's Jacobian error from the identity is at most \(3(e^{9000|\tau|}-1)\) in eigen coordinates. Multiplying by the bare \(S^{-1}\) changes its norm and trace negligibly (\(\|S^{-1}\|_{\rm eig}=\lambda<5.83,\ \operatorname{tr}S^{-1}=6\)). Area preservation fixes determinant one. Hence for any fixed
\[
    \tfrac12<\vartheta<\log(\lambda_*)/\log 6,\qquad
                  j_N=\lfloor\vartheta\log N/\log\lambda_*\rfloor ,
\]
the following minimax limit for the one-clock lower symbol is exact:
\[
 \lim_{N\to\infty}\quad
   \inf_{0\le D_N\le I}\ \sup_{x\in X_N}
   |\langle v_x,D_Nv_x\rangle-p(\chi(F_\tau^{j_N}x))|=1/2 .               \tag{6}
\]
Indeed the unstable leaf \(W^u_F(p_*)\) is dense by conjugacy to the irrational unstable line of the linear torus. Choose \(y_*\) on it in the strict one plateau. By the one-dimensional local unstable manifold and \(C^1\) differentiability,
\(d(F_\tau^{-j}y_*,p_*)\le \lambda_*^{-j+o(j)}\): enter the local curve, parametrize it by arclength, and multiply the inverse one-dimensional derivatives tending to \(\lambda_*^{-1}\). The grid neighbor \(x_N\) nearest \(F^{-j_N}y_*\) is within \(o(N^{-1/2})\) of \(p_*\), yet its forward iterate is within \(O(6^{j_N}/N)=o(1)\) of \(y_*\). Thus its target bit is one for large \(N\), but that of \(p_*\) is zero.

The clock and position displacements between these two tent frames are both \(o(\sqrt N)\) grid steps. Their unit vectors coincide in norm up to phase with error \(o(1)\), by the tent first-difference and single-clock errors \(O(N^{-1/2})\) from [the frame proof](physical_edge_operator_thermodynamics.md), commuting the clock past the displacement at unit phase. Every effect gives those two preparations probabilities differing by \(o(1)\). Its maximum error is at least \(1/2-o(1)\), and \(D_N=I/2\) gives the matching trivial upper bound. This obstructs even uniformly tracking a single marginal on this frame at the indicated clocks. It does not assert (6) at every later, potentially aliased grid time, give a matching optimal constant below \(\vartheta=1/2\), or apply this packet-specific coefficient to all squeezed preparations. The general dimension/entropy obstructions above do not rely on tent shape.
