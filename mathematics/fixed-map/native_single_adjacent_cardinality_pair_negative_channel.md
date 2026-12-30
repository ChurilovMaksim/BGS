# Explicit negative native single-pair count-channel coefficients

Keep the literal native odd tower, zero characteristic, fixed \(\tau=10^{-80}\), true all-lap W6 orbit trace, and sole uniform unfolded origin \(x\). Fix \(L>0\), use \(a=e^{-N^2}\), and use the exact one-interval continuous physical counting marker of the native counting-cardinality tomography theorem. Write \(C=C_L(x)\), \(C_a=C_{L,a}(x)\), and let \(S_0=\pi^2\sum_{m\ge1}m|A_m|^2=N^2/2+O_L(1)\). For real \(-1\le\theta\le1\), use its genuine coefficients \(B_j(\theta,x)\) and the true count-channel coefficients
\[
 D_{j,n}(x)=\tfrac12\int_{-1}^1e^{i\pi\theta(L-n)}B_j(\theta,x)\,d\theta,\qquad n\in\mathbb Z.
\]
Let \(0<\rho<1\) be fixed and \(h=h_N\) be any sequence of nonnegative integers with \(h/S_0\to\rho^2\). The adjacent pair is \(j=2h,2h+1\), not a broad shell.

**Theorem.** For every integer-valued (possibly origin-dependent and dimension-dependent) label \(n=n(x)\),
\[
 \mathbb E_x\left|D_{2h,n}+D_{2h+1,n}
       -\int_0^1 e^{-\theta^2 S_0}{(\theta^2 S_0)^h\over h!}
                        \cos\{\pi\theta(C-n)\}\,d\theta\right|
       =o(N^{-2})
 \tag{1}
\]
uniformly over all such labels. In particular for every fixed \(k\in\mathbb Z\) and exact recentered channel \(n=C(x)+k\),
\[
 N^2(D_{2h,C+k}(x)+D_{2h+1,C+k}(x))
       \longrightarrow \rho^{-1}\cos(\pi\rho k)
 \quad\text{in }L^1(dx/N).
 \tag{2}
\]
This is an absolute evaluated native signed individual adjacent-cardinality pair, including all true primitive charges and repeated laps. For \(k=1\) and \(\rho>1/2\) it is strictly negative. For example \(\rho=2/3\) gives the exact limit \(-3/4\). Neither \(n=C+k\) nor the pair count is a count probability; the readout is deliberately the actual wrong-count channel.

There is also a negative result at the fixed unconditioned readout \(n=1\) with no recentering:
\[
 \limsup_N N^2\mathbb E_x(D_{2h,1}+D_{2h+1,1})
 \le { (1-L)\cos(\pi\rho)+L\over \rho}
 \quad\text{for }\rho>1/2,\ 0<L<1.
 \tag{3}
\]
It is strictly negative for \(L<-\cos(\pi\rho)/(1-\cos(\pi\rho))\). In particular \(\rho=2/3,L=1/4\) gives the explicit upper bound \(-3/16\). The channel quantities are real by the existing symmetry in the native counting-cardinality theorem.

## Proof

Use the maintained counting-cardinality theorem `native_full_euler_counting_cardinality_tomography_and_negative_gap_shell.md`, equations (7)–(9). For the single interval its logarithmic expansion is
\[
 \mathcal E_\theta(z,x)=\exp\{iz u+(z^2-1)S+R(z,\theta,x)\},\quad
 u=\pi\theta(C_a-L),\quad S=\theta^2 S_0 ,
 \tag{4}
\]
with \(R\) analytic and uniformly \(O_L(\log^2(2N)/N^2)\) on \(|z|\le2\). The sharp and positively smoothed counts satisfy the same cap \(O_L(N/\log(2N))\), exact mean \(L\), and \(\mathbb E|C_a-C|\le C_La\). Thus \(|u|^2/S=O_L(\log^{-2}N)\) whenever \(S>0\), and \(\mathbb E|u|\le2\pi L\). The prior theorem's all-order centered Wiener estimate states, for every fixed positive integer \(H\),
\[
 |B_j(\theta,x)|\le C_{L,H}(1+|j-2S|/\sqrt{1+S})^{-H}
 \tag{5}
\]
uniformly in \(\theta,x,N,j\).

Let \(p_h(S)=e^{-S}S^h/h!\). For \(|\theta|\) bounded below by a fixed positive constant, the analytic individual-coefficient estimate from the fixed-window central-profile theorem applies to (4), with \(u,S\) in place of its \(\Phi,S_0\). Its proof uses the elementary circle \(L^1\) bounds on \(P(e^{iz u}-\cos u-iz\sin u)\) and \(P e^{izu}\) with \(P=e^{(z^2-1)S}\). It gives
\[
 \mathbb E_x\big|B_{2h}(\theta,x)+B_{2h+1}(\theta,x)
                   -p_h(S)e^{iu}\big| \le C_{L,\rho}/N^2 .
 \tag{6}
\]
Here \(S\asymp N^2\); averaging uses \(\mathbb E|u|\le2\pi L\). This estimate is independent of \(h\) and uses no extra Markov distribution for the actual orbits.

Choose a fixed \(\delta=1/4\). Split the \(\theta\) integral into the set \(E_N=\{|\theta^2 S_0-h|\le N^{1+\delta}\}\) and its complement. Since \(h/S_0\to\rho^2\) with \(0<\rho<1\), for large \(N\) this set lies in two intervals around \(\pm\rho\), bounded away from zero and of total length \(O_\rho(N^{-1+\delta})\), by the mean value theorem applied to \(\theta^2\). The bound (6) integrated there is \(O_{L,\rho}(N^{-3+\delta})=o(N^{-2})\).

On the complement, each of \(j=2h,2h+1\) satisfies \(|j-2S|\ge N^{1+\delta}\) eventually. Since \(\sqrt{1+S}=O(N)\), (5) with \(H=16\) makes the integral of each exact signed coefficient \(O_L(N^{-4})\). The Poisson comparison satisfies the same tail bound. Indeed, for a Poisson variable \(Y_S\) of mean \(S\),
\(\mathbb E|Y_S-S|^{16}\le C(1+S)^8\). For completeness its centered moment generating function is \(\exp(S(e^t-1-t))\). The coefficient of degree 16 comprises only products of at most eight factors of positive degree at least two, hence its 16th derivative at zero is a polynomial in \(S\) of degree at most eight with fixed nonnegative coefficients. For \(S=0\) the statement is exact. Markov's inequality at \(|h-S|>N^{1+\delta}\) gives \(\Pr(Y_S=h)\le C N^{-16\delta}=C N^{-4}\), as claimed. This legitimizes full \(\theta\)-integration of the coefficient comparison with \(o(N^{-2})\) error.

The count-channel phase multiplier has modulus one for every real \(\theta\) and arbitrary integer \(n(x)\), so the entire bound is uniform before choosing that label. Replace \(C_a\) by \(C\) in \(e^{iu}\) with mean error at most \(\pi\mathbb E|C_a-C|=O_L(a)\); the Poisson coefficients are at most one. Then the \(\theta\)-phase in (4) combines exactly to \(e^{i\pi\theta(C-n)}\). Its sine part cancels in the integral over the symmetric interval since \(S=\theta^2 S_0\). This proves (1).

The normalization weight is evaluated without any physical replacement:
\[
 W_h=\int_0^1p_h(\theta^2S_0)\,d\theta
 ={1\over2\sqrt{S_0}}{\Gamma(h+1/2)\over h!}
       \Pr(Y\le S_0),\qquad Y\sim\operatorname{Gamma}(h+1/2,1).
\]
Here the gamma variable is only an elementary integral representation of the explicit comparison weight, not a randomization of the spectrum. In the substitution \(y=\theta^2S_0\), its density is proportional to \(y^{h-1/2}e^{-y}\). Its mean and variance equal \(h+1/2\), so \(Y/S_0\to\rho^2\) in probability by Chebyshev and \(\Pr(Y\le S_0)\to1\). Stirling gives \(\Gamma(h+1/2)/h!\sim h^{-1/2}\), whence \(N^2 W_h\to1/\rho\). Inserting any fixed continuous function of \(\theta\) into the integral therefore multiplies this limit by its value at \(\rho\). For \(n=C+k\), the integrand cosine is exactly the fixed function \(\cos(\pi k\theta)\) at every \(x\); (2) follows.

For fixed \(n=1\), on the actual void event \(C=0\) this same calculation gives the scaled comparison \(\rho^{-1}\cos\pi\rho+o(1)\). On its complement the integral is bounded above by \(W_h\), since the Poisson weights are nonnegative and cosine is at most one. The exact mean count gives \(\mathbb P(C=0)\ge1-L\). Because \(\cos\pi\rho<0\), replacing its actual void weight by this lower bound gives (3) after (1); no count moment convergence is needed.

## Exact scope

The prior counting-cardinality tomography theorem evaluates a wide radial shell and its Gram law, including a negative wrong-count channel. Here the local cardinality coefficient estimate narrows the negative evaluation to one adjacent pair of integer cardinalities near \(2\rho^2S_0\), with explicit \(N^{-2}\) normalization and limit; this is not obtained by dividing the wide-shell total by a presumed uniform coefficient count. The proof simultaneously uses the explicit central profile and all-order derivative tail controls. No unmarked count probability, parity expectation, pair-correlation limit or BGS universality is inferred. In particular the active damping is still \(a=e^{-N^2}\), not the canonical Heisenberg band.

