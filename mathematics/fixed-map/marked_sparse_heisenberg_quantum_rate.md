# A sparse-time quantum rate and an operator-norm obstruction for the literal marked edge

**Claim ID:** `BGS-TRACE-374`

**10 December 2026.** Fixed nonzero \(\tau\), \(|\tau|\le2\pi10^{-12}\), original odd-dimensional unitary. There is no quantitative onset or uniform assertion as \(\tau\to0\). The logarithmic quantum-ergodicity rate for smooth observables of perturbed cat maps is classical: [R. Schubert, *Upper bounds on the rate of quantum ergodicity*, §4, Theorem 4](https://arxiv.org/abs/math-ph/0503045). That theorem for a fixed smooth observable cannot by itself be applied to this continuous nonsmooth edge or to a family of arbitrarily long words. Below the additional uniform estimates are given.

Let \(A_N=(E_{N,+}+E_{N,-})/2\) be the actual coherent endpoint and \(\mu=\int\cos\Phi_\tau\); use the [December 9 endpoint notation](physical_full_pair_equivalence_two_primitive_marks_20261209.md). The following actual, unconditional quantitative bounds hold for any choice of eigenbasis of \(U_N\):
\[
 \frac1N\sum_a |\langle a,A_Na\rangle-\mu|^2=O_\tau(1/\log N),
 \qquad \sup_{m\in\mathbb Z}
 \frac{|\operatorname{Tr}U_N^m(A_N-\mu I)|}{N}
        =O_\tau((\log N)^{-1/2}).                                    \tag{1}
\]
For the physical marked traces \(Y_m\) restore their common phase \(\eta_m\) and the edge remainder:
\[
  N^{-1}|\eta_mY_m-\mu\operatorname{Tr}U_N^m|
     \le C_\tau\big[(\log N)^{-1/2}+\lambda^{-\lfloor m/2\rfloor}\big].
                                                                         \tag{2}
\]
In particular, for any bounded nonnegative weights on any \(o(\log N)\) arbitrarily selected Heisenberg times \(aN\le m\le bN\), \(a>0\), the marked and central root energies (with \(N^{-2}\) normalization and mark divided by \(\mu\)) differ by \(o(1)\). There is no decorrelation assumption on the selected times: apply the triangle inequality and square-sum the error in (2). For \(O(N)\) times this argument loses a factor \(\sqrt{N/\log N}\), **not** a limiting full-window estimate. Each unnormalized trace error in (2) may be much bigger than \(\sqrt N\).

## Quantitative semiclassical details

Below \(C^s\) is the sup norm of all derivatives through a fixed integer \(s\). Finite constants and fixed derivative orders may increase between inequalities but not with the word length. For smooth torus symbols, the ordinary midpoint Weyl product gives
\[
 \|\operatorname{Op}_N(a)\operatorname{Op}_N(b)-\operatorname{Op}_N(ab)\|
       \le C N^{-1}\|a\|_{C^s}\|b\|_{C^s}.
\]
This follows termwise by \(|e^{i\pi\omega(k,l)/N}-1|\le\pi |k||l|/N\) and absolutely summing weighted Fourier coefficients. Likewise
\(|N^{-1}\operatorname{Tr}\operatorname{Op}_N(a)-\int a|\le C N^{-1}\|a\|_{C^s}\) (only nonzero indices divisible by \(N\) can contribute). These imply the corresponding normalized Hilbert–Schmidt norm-square comparison with \(\int|a|^2\), error \(O(N^{-1}\|a\|_{C^{s'}}^2)\).

For one quantum step, fixed-time Hamiltonian and exact linear metaplectic Egorov give, with \(F=G^{-1}\),
\[
 \|U^{-j}\operatorname{Op}_N(a)U^j-\operatorname{Op}_N(a\circ F^j)\|
       \le C N^{-1}e^{C|j|}\|a\|_{C^s}.                             \tag{3}
\]
For the one-step error differentiate the conjugation by the bounded-time kick and compare the Weyl commutator with its Poisson bracket: the normalized sine multiplier differs from its linear part by \(O(N^{-2}|k|^3|l|^3)\); absolute Fourier sums and bounded-time derivatives of the smooth flow suffice. Integrate the operator error by Duhamel and use the exact cat covariance for the remaining factor. The same proof applies to the inverse step. Telescoping the one-step bound now uses only \(\|a\circ F^{\pm k}\|_{C^s}\le C_s e^{C_s k}\|a\|_{C^s}\), by the chain rule on a compact manifold. Thus (3) uses a fixed derivative order, not an order growing with \(j\).

For each relative kick \(D_N(w)=U(w/N)U^{-1}\) with \(|w|\le1\), its principal symbol is \(d_w=\exp(i\tau Q_w)\) [as derived in the edge calculation](primitive_edge_normalization.md). In fact the operator error is \(O_\tau(N^{-1})\) uniformly in this ball. The Taylor remainder in \(N(g(\cdot+w/N)-g)-w\cdot\nabla g\) is \(O_s(N^{-1})\) in every fixed \(C^s\); use bounded-time Egorov for the interaction generator, the preceding Weyl product estimate, and Duhamel against the unitary exact evolution to compare to the smooth scalar principal ODE. All symbols and their required finite seminorms are uniform in \(w\) and in flow time in \([0,1]\). Reconjugation by the kick is another bounded-time estimate.

Form both edges up to \(R\). Formula (3) approximates each transported relative kick by the quantization of its smooth unit-modulus symbol, with error \(O(N^{-1}e^{CR})\). Quantizing their scalar product costs another error of this same form, adjusting \(C\). To see there is no uncontrolled word-length constant, telescope with unitary exact prefixes and the *single quantization of the remaining scalar product* as each suffix. For any fixed derivative order, a derivative of a suffix product distributes at most that many derivatives among the factors; the others have pointwise modulus one. Its seminorm is therefore bounded by \(C R^s e^{C_sR}\), absorbed into \(e^{C'R}\). The infinite edge adds \(O_\tau(\lambda^{-R})\) in operator norm. We have proved
\[
 \|A_N-\operatorname{Op}_N(a_R)\|
    \le C_\tau(\lambda^{-R}+N^{-1}e^{C R}),\quad
 a_R=\cos\Phi_{\tau,R},\quad
 \|a_R-\cos\Phi_\tau\|_\infty\le C_\tau\lambda^{-R}.                \tag{4}
\]
For a single sign the identical argument uses \(e^{\pm i\Phi_{\tau,R}}\); in particular \(\|E_{N,-}-E_{N,+}^*\|=O_\tau(N^{-c})\) for some \(c>0\) by taking small enough \(R\asymp\log N\). No uniform absolute derivative series has been assumed.

The \(a_R\) have uniformly bounded \(C^\beta\) norm for some \(\beta>0\): choose \(\beta\) with \(\max(\operatorname{Lip}F,\operatorname{Lip}F^{-1},1)^\beta<\lambda\), and sum the discounted transported smooth forcings. Their \(C^s\) norm for fixed integer \(s\) is at most \(e^{C_s R}\). The actual area equilibrium has exponential correlation decay for Hölder observables, by the primitive Markov coding and the Ruelle–Perron–Frobenius spectral gap for the Hölder geometric potential used in [the model's pressure proof](physical_primitive_diagonal_phase_modulus_joint_20261208.md). Hence the classical \(L^2\) norm squared of the length-\(T\) orbit average of \(a_R-\int a_R\) is \(O_\tau(1/T)\), uniformly in \(R\), by summing correlations over the time lag.

Average \(U^{-j}(A_N-\mu I)U^j\) for \(0\le j<T\); every diagonal matrix element in an eigenbasis is unchanged. By (3)–(4) its normalized Hilbert–Schmidt distance from the quantization of the corresponding classical length-\(T\) average of \(a_R-\mu\) is \(O_\tau(\lambda^{-R}+N^{-1}e^{C(R+T)})\). That classical mean differs from the centered one by \(O_\tau(\lambda^{-R})\). Its Hilbert–Schmidt comparison error in the square is again \(O(N^{-1}e^{C'(R+T)})\). Take \(R=T=\lfloor c\log N\rfloor\) with sufficiently small fixed \(c>0\); all semiclassical errors are negative powers of \(N\), whereas the classical variance is \(O(1/\log N)\). Diagonal Hilbert–Schmidt contraction proves the first inequality in (1). The second follows by Cauchy–Schwarz on the eigenangle sum, without propagating the dynamics to time \(m\). The known summable same-time edge replacement then proves (2).

## A uniform near-coboundary is impossible, even with arbitrary quantum transfer operators

At a protected fixed point \(p\) the finite cosine symbols \(a_R(p)=1\), while \(1-\mu>0\) at the literal coupling by [the edge normalization](primitive_edge_normalization.md). For arbitrary matrices \(B_N\), if \(\|B_N\|=o(\log N)\), then
\[
 \liminf_{N\to\infty}
 \|A_N-\mu I-(B_N-U^{-1}B_NU)\|\ge 1-\mu .                         \tag{5}
\]
Thus a uniform bounded-transfer commutator cannot explain small signed traces of this mark, even though the **mean-square** diagonal fluctuation tends to zero as in (1).

For completeness take unit coherent states \(v_{p,N}\) at \(p\) in the standard fibre. The elementary torus coherent estimate
\(|\langle v,\operatorname{Op}_N(b)v\rangle-b(p)|\le C N^{-1/2}\|b\|_{C^s}\)
suffices. One direct construction at the origin is a normalized periodic discrete Gaussian of width \(\sqrt N\) in the position index. For a position/momentum Weyl label \((k,l)\), its displacement in norm relative to the value at the center is bounded by \(C(|k|+|l|+1)^2/\sqrt N\): telescoping integer translations of the Gaussian costs \(C|l|/\sqrt N\), multiplication by a basic clock costs \(C|k|/\sqrt N\) using the Gaussian second moment, and the midpoint phase costs \(C|kl|/N\). The width and first-difference estimates follow by summing the Gaussian and its derivative, or integrating the derivative on unit intervals; wrap errors are exponential. Translate the packet by position and momentum lattice centers nearest the coordinates of \(p\), costing another \(O((|k|+|l|)/N)\). Absolute Fourier summation proves the estimate.

First choose any fixed large \(R\); (4), (3), and this coherent estimate show that \(\langle U^jv,A_N U^jv\rangle=1+O_\tau(\lambda^{-R})+o_N(1)\) uniformly for \(0\le j<T=c\log N\), taking \(c\) small for (3) and the coherent error at fixed order. Here it is crucial that \(F^j p=p\) for every \(j\). On the density obtained by averaging these \(T\) vector states, any coboundary \(B_N-U^{-1}B_NU\) has expectation bounded by \(2\|B_N\|/T\) by exact telescoping. Send \(N\) to infinity, then \(R\) to infinity, to get (5). In particular residual norm bounded eventually by \((1-\mu)/2\) requires \(\|B_N\|\ge c_\tau(1-\mu)\log N\) eventually, by fixing sufficiently accurate \(R\). No statement here rules out a large transfer, a small Hilbert–Schmidt residual, or genuine cancellation of the scalar Heisenberg trace.
