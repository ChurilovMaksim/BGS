# Full native weak-law tomography from one physical raw exterior; supercritical post-calculus positive aperture erasure

**Actual quantitative theorem and complete weak criterion.** Keep the original unchanged $U_N=e^{iN10^{-80}A_N}M_N$, modular midpoint, literal zero character, tower $N=41^n$, and genuine pair $W_N=U_N\otimes\overline U_N$. At every fixed microscopic height, arbitrary soft physical diagonal apertures of total rank-weight $d_N=o(N\log N)$ may be erased **after the full positive spectral functional calculus** without changing any of the bounded reciprocal partial-trace sensors of 5ef9a208. In fact their one-shore partial-trace error is $O_a(d_N/\log N)$ in trace norm, uniformly over the actual angular center. This includes the full rank-N physical coincidence aperture, despite its critical rank and its nonnegligible signed contact words. For that specific aperture the complete positive microscopic compression can be reconstructed exactly from just its single raw no-contact exterior $C_N=QW_NQ|_Q$ by the already established common-metric inverse, without a higher tensor power or any unstable gap-graph reconstruction. The resulting bounded raw exterior sensor hierarchy is **necessary and sufficient** for the weak Sine₂ law with the sole original common origin, no moment UI hypothesis, and is stable under compatible rank-o(N) changes of the raw exterior before nonlinear metric recovery. The actual convergence of these sensors and the original $J_2$ remain open.

## 1. Uniform microscopic positive spectral weight bound at arbitrary physical apertures and one-shore contractions

Use the actual native short-power plane-comb entry estimate of TRACE433 and TRACE824 §2:
\[
        \max_{x,y}|(U_N^m)_{xy}|\le C^m/\sqrt N,\qquad m\ge1,                     \tag{1}
\]
with a fixed C>1 (only m up to a small multiple of log N is needed here). Let $P$ denote for the moment **any** diagonal positive contraction on the physical pair-coordinate basis $(x,y)$, not necessarily a projection, with diagonal weights $p_{xy}\in[0,1]$ and $d=\operatorname{Tr}P$. Let $X$ be **any** one-shore N×N contraction, arbitrary and possibly chosen from the actual microscopic operators. Define on the full physical pair Hilbert space for fixed a>0, any real angular phase φ,
\[
 B_\phi=\left[I+\frac{a^2N^2}{2}(I-\Re(e^{i\phi}W_N))\right]^{-1},\quad 0<B_\phi\le I.           \tag{2}
\]
The scalar function is $f_{a,N}(\theta)=[1+(a^2N^2/2)(1-\cos\theta)]^{-1}$. On the circle define the positive Fejér kernel of integer order M by
\[
 F_M(\theta)=\frac1M\left|\sum_{j=0}^{M-1}e^{ij\theta}\right|^2
             =\sum_{|m|<M}(1-|m|/M)e^{im\theta} .                                \tag{3}
\]
For $|\theta|\le 1/M$ in principal angle, $F_M(\theta)/M\ge4/\pi^2$ by the elementary sine lower bound on $[0,\pi/2]$. For $1/M\le|\theta|\le\pi$, $1-\cos\theta\ge2\theta^2/\pi^2$, hence $f_{a,N}(\theta)\le\pi^2 M^2/(a^2N^2)$. Therefore the following **global** positive majorant is valid for all θ (no assumption about the zeros of the Fejér kernel):
\[
    f_{a,N}(\theta)\le\frac{\pi^2}{4M}F_M(\theta)+\frac{\pi^2 M^2}{a^2N^2}.        \tag{4}
\]
It also holds as an operator inequality in the true unitary W_N with arbitrary center e^{iφ}.

Let $P_X=(X\otimes I)P(X^*\otimes I)\succeq0$, $\operatorname{Tr}P_X\le d$. For each positive integer m the tensor product gives the exact physical trace
\[
 \operatorname{Tr}(P_X W_N^m)=\sum_{x,y}p_{xy}\langle x|X^*U_N^m X|x\rangle\,\overline{(U_N^m)_{yy}}. \tag{5}
\]
The first factor has modulus ≤1 by contraction and unitarity, and the second ≤$C^m/\sqrt N$ by (1). Thus $|\operatorname{Tr}(P_X W_N^m)|\le d C^m/\sqrt N$, uniformly over all X. Negative m have conjugate trace because $P_X$ is self-adjoint. Choose $M=\max(1,\lfloor (\log N)/(4\log C)\rfloor)$, so for large N, $C^M\le N^{1/4}$. It follows by (3) and (5) that
\[
 \operatorname{Tr}[P_X F_M(e^{i\phi}W_N)]\le d+2d\,N^{-1/2}\sum_{m=1}^{M-1}C^m\le d(1+O_C(N^{-1/4})).
\]
Combining with (4) proves the uniform **one-shore transported positive microscopic weight** bound
\[
        \boxed{\operatorname{Tr}(P_X B_\phi)\le K_a\,d/\log N}                    \tag{6}
\]
for large N, with K_a depending only on the fixed native C and a. The zero-d case is immediate. The same holds for X=I, giving physical aperture weight and in particular $\operatorname{Tr}(P_{\rm coincidence}B_\phi)=O_a(N/\log N)$. Crucially (6) holds after arbitrary first-shore contraction X; it is not just a bound on the diagonal of B or on a selected clock. It is also uniform in the center φ, even φ depending on N. The full actual short-time estimate (1) is the map-specific input; no random eigenbasis or long-time mixing is assumed.

## 2. Supercritical soft aperture erasure in the reduced positive microscopic operator

Let $D$ now be any diagonal physical pair positive contraction of trace d and put $J=(I-D)^{1/2}$, $P=I-J$, a diagonal positive contraction with $0\le P\le D$ by $1-\sqrt{1-t}\le t$. Thus $\operatorname{Tr}P\le d$. The hard aperture case D=P is included, with J=Q=I−P. We claim the **partial-trace** trace-norm estimate
\[
       \boxed{\|\operatorname{Tr}_2(B_\phi-J B_\phi J)\|_1\le 3K_a d/\log N .}     \tag{7}
\]
Here $\operatorname{Tr}_2$ is the original unnormalized trace over the second physical factor. The proof uses the trace duality over first-shore contractions, not a rank or whole-pair trace-norm estimate (which in general gives only square-root loss). For any N×N contraction X,
\[
 |\operatorname{Tr}[(X\otimes I)P B_\phi]|
 =|\operatorname{Tr}[ B_\phi^{1/2}(X\otimes I)P^{1/2}\,P^{1/2}B_\phi^{1/2}]|
 \le\sqrt{\operatorname{Tr}(P_X B_\phi)\operatorname{Tr}(P B_\phi)}
 \le K_a d/\log N .                                                              \tag{8}
\]
The first inequality is Hilbert–Schmidt Cauchy–Schwarz for the two indicated factors; its first squared norm is $\operatorname{Tr}(P_X B_\phi)$ and second $\operatorname{Tr}(P B_\phi)$. Equation (6) applies to both. Taking the supremum over all X proves $\|\operatorname{Tr}_2(P B_\phi)\|_1\le K_a d/\log N$. The term $B_\phi P$ has the same bound as the adjoint, and $P B_\phi P\succeq0$ has partial-trace trace norm equal to $\operatorname{Tr}(P^2 B_\phi)\le\operatorname{Tr}(P B_\phi)$ because $P^2\le P$. Finally
$B_\phi-JB_\phi J=P B_\phi+B_\phi P-P B_\phi P$ gives (7).

For the bounded reciprocal operators of 5ef9a208, set φ=2πu/N and
\[
 R_{u,N}=[I+a\operatorname{Tr}_2 B_\phi]^{-1},\qquad
 R^J_{u,N}=[I+a\operatorname{Tr}_2(JB_\phi J)]^{-1}.                                 \tag{9}
\]
Both are positive contractions. The exact reciprocal resolvent identity and (7) give
\[
          \|R^J_{u,N}-R_{u,N}\|_1\le 3aK_a d/\log N .                             \tag{10}
\]
The comparison operators for different u need not commute; fix the same product order as in 5ef9a208. For the weighted bounded mixed scalar sensors
\[
 M_N(\mathbf u,\mathbf k)=N^{-1}\operatorname{Tr}\left[R_{u_0,N}\prod_i R_{u_i,N}^{k_i}\right]
\]
and the analogous $M_N^J$ using (9), trace-norm telescoping with norm-one factors yields
\[
 |M_N^J-M_N|\le\frac{3aK_a (1+\sum_i k_i)d}{N\log N}.                             \tag{11}
\]
The entire full weak-law criterion survives every such deterministic choice of masks D with d=o(N log N). This is a **supercritical rank scale** beyond N, unlike arbitrary rank deletion before the pair spectral calculus, and requires no mixing information beyond (1). The mask can vary with N and u; using the maximum d over the finite selected shifts suffices. The erasure is strictly after taking the true full resolvent B_φ; generally replacing W_N by QW_NQ and naively taking its positive resolvent is a different operation and is not justified by this proof.

## 3. Exact post-calculus compression reconstructed from one native raw coincidence exterior

Now fix the genuine hard full coincidence aperture $P=\sum_x |x,x\rangle\langle x,x|$, $Q=I-P$, of rank N. The exact native stationary sector E of W_N consists of the N diagonal spectral tensors. By the actual full physical intensity rank theorem 2fb0924f its overlap into P is invertible. Therefore $X=(I-E)|_Q$ is invertible onto the nonstationary complement R=I−E (here X denotes that map, not the arbitrary first-shore contraction in §1). Use the exact physical raw exterior $C=QW_NQ|_Q$, $A=I_Q-C$, and the directly recoverable metric and Cayley matrices
\[
       H=A(A+A^*)^{-1}A^*>0,\qquad T=-A^{-1}A^*,\qquad V=H^{1/2}T^{-1}H^{-1/2}.     \tag{12}
\]
These identities established in 00a3952d and 9d857dfd yield $H=X^*X\le I_Q$, $T=X^{-1}W_R^*X$, and the genuine unitary $V=(XH^{-1/2})^* W_R(XH^{-1/2})$, where $W_R=W_N|_R$. The ordinary finite functional calculus of the **original full W_N** separates its exactly stationary part and R. Consequently, writing now $f_{u,N}(z)=[1+(a^2N^2/2)(1-(e^{2\pi i u/N}z+e^{-2\pi i u/N}z^{-1})/2)]^{-1}$ on |z|=1 and its rational continuation at T^{-1}, the exact physical compression of (2) is
\[
 \boxed{ B^Q_{u,N}:= Q B_{2\pi u/N}Q|_Q
 =f_{u,N}(1)(I_Q-H)+H^{1/2}f_{u,N}(V)H^{1/2}
 =f_{u,N}(1)I_Q+H[f_{u,N}(T^{-1})-f_{u,N}(1)I_Q].}                               \tag{13}
\]
The stationary part of the full B contributes $f(1)QEQ|_Q=f(1)(I-H)$, while the other part is the congruence by X. The last expression follows by exact common similarity. In particular (13) is an explicitly positive contraction in the physical exterior metric, completeness holding even without diagonalizing U_N, solving a pair-ratio combinatorial inverse, or considering higher tensor charge clocks. It involves only rational operations on the one actual raw exterior C and its adjoint, despite the displayed common whitening expression. No uniform conditioning of these inverses is asserted.

Extend $B^Q_{u,N}$ by zero on P in the original physical pair space, denoting that extension $\widehat B^Q_{u,N}$. Define solely from the raw C the positive contraction
\[
       R^Q_{u,N}=[I+a\operatorname{Tr}_2\widehat B^Q_{u,N}]^{-1}.                  \tag{14}
\]
Because this is exactly (9) with J=Q, (11) has error $O_{a,\mathbf k}(1/\log N)$, uniformly in the chosen shifts u. The full theorem 5ef9a208 says the original $M_N$ converge to the explicitly defined prescribed stationary point-law values iff the original common-origin weak point process converges to that law. Its conditions allow any one fixed a>0, any anchor shift $u_0$, and any countable offset subset of the line with finite accumulation point, even in an arbitrarily narrow nonzero interval. It uses bounded reciprocal weighted Campbell field injectivity and does not require factorial-moment UI, target intensity equality or an ergodicity assumption. Applying its criterion with (11) therefore gives the **equivalent full weak-law criterion from the single raw native no-contact exterior**: for every fixed finite list of offsets in that countable set and nonnegative integer exponents, the normalized traces
\[
                N^{-1}\operatorname{Tr}[R^Q_{u_0,N}\prod_i(R^Q_{u_i,N})^{k_i}]      \tag{15}
\]
must converge to its specified target weighted Campbell values. In particular this is necessary and sufficient for full weak Sine₂ along the original literal tower. It has no additional graph orientation, independent label randomness, or moment premise. The ordered products in (15) may be noncommuting but differ from the actual commuting positive tests by the proved small error. Nothing here proves their target limits. The only extra algebraic input over a general unitary is the exact coincidence stationary transversality; the actual small-error input is the true position entry cap.

## 4. Primitive raw exterior rank stability, even with no control of inverse conditioning

Compare another raw exterior $\widetilde C$ on the same physical Q with $\operatorname{rank}(C-\widetilde C)=b$. Assume it is a compatible model for (12)–(13): in particular both A and tilde A, and their Hermitian sums, are invertible, and both recovered compressions (13) are positive contractions (as they necessarily are for a compatible genuine unitary with exactly the same-dimensional stationary sector transverse to P). This is not a requirement of small norm or a common numeric condition number. The algebraic inverse-difference identity used in 9d857dfd gives
\[
 \operatorname{rank}(H-\widetilde H)\le4b,\qquad
 \operatorname{rank}(T-\widetilde T)\le2b,\qquad
 \operatorname{rank}(T^{-1}-\widetilde T^{-1})\le2b .                               \tag{16}
\]
For fixed u, the rational denominator of $f_{u,N}(T^{-1})$ is a scalar linear combination of $I_Q,T,T^{-1}$; its rank difference from the other model is ≤4b. It is invertible since T^{-1} is similar to a unitary (or as required by compatibility). Thus the rank difference of the two f matrices is ≤4b. The last algebraic expression in (13) now gives
\[
             \operatorname{rank}(B^Q_{u,N}-\widetilde B^Q_{u,N})\le 8b .             \tag{17}
\]
Both are positive contractions, so their difference has operator norm at most one, and its trace norm is ≤8b. Zero extension and unnormalized partial trace do not increase trace norm (duality with $X\otimes I$, whose norm is ||X||), and the reciprocal resolvent identity yields $\|R^Q_{u,N}-\widetilde R^Q_{u,N}\|_1\le8ab$. Finally every fixed mixed test (15) changes by at most
\[
                      8a(1+\sum_i k_i)b/N .                                       \tag{18}
\]
This acts on the primitive single raw exterior BEFORE metric recovery; no comparison of independently recovered eigenvectors, false boundedness of raw nonnormal ratios, or actual inverse condition-number estimates enter. A sequence of compatible rank-o(N) raw exterior approximants consequently preserves the complete positive weak-law criterion for the true native map, if its own (15) limits can be evaluated. Only the original actual model needs the small aperture erasure (1)–(11) for this inference; if a comparison's own full weak law is also to be inferred from its raw exterior, that model must itself meet a corresponding erasure estimate. This is not an arbitrary noncompatible rank perturbation theorem and does not allow simply replacing the critical true detector by an uncontrolled ensemble.

The key new physical smallness is **positive post-calculus microscopic contact weight**, with a certified supercritical soft mask scale $o(N\log N)$ on the first-shore reduced operator. It does not erase the actual signed W6 contact interactions or estimate the unmeasured complete scalar form factor. The exact single raw exterior transport supplies complete stable bounded law observables, rather than only pair marginals; their asymptotic evaluation in the literal map, and $J_2=-4/3$, remain open.
