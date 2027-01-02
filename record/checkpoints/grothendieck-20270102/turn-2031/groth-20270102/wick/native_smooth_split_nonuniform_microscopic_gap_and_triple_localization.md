# Actual smooth-clock split current localizes to microscopic polylogarithmic gaps

Companion to 62d64659. The original zero split-index scalar is kept, with general two-clock weight w_M(m), not a smoothed split Fourier sample. The improvement applies to fixed smooth proportional-duration split weights and variable dyadic duration cutoffs. The original full sharp split with nonvanishing endpoints is treated only by an exact decomposition, not by an unjustified application of smoothness.

## 1. Exact weighted split Ward and high-order vanishing moments

For general bounded finite-supported w_M(m) (extend by zero on all integer m), define

    A_M[f,w]=Σ_(i,j) f(θ_i−θ_j) Σ_m w_M(m) e^(imθ_i+i(M−m)θ_j).

For periodic f with absolutely summable Fourier series the exact identity is

    A_M[f,w]=Σ_(j∈Z) p_j p_(M−j) Σ_k fhat_k w_M(j−k).                (1)

In particular no boundary terms are lost when the actual weight has sharp corners. Suppose w_M(m)=W(M/N,m/N), with M in a fixed proportional corridor and W C∞ in the second coordinate, uniformly compactly supported there (away from both split endpoints). The same proof applies to arbitrary bounded M-dependent weights with uniform derivatives C_r N^-r in m and compact support O(N).

Choose a real even C∞ bump χ supported in [-2,2], equal 1 on [-1,1], and define χδ(θ)=χ(θ/δ) in principal torus angle, δ<1. Set fδ=1−χδ. All Fourier moments Σ_k k^r fhatδ_k vanish, including r=0, because fδ identically zero near gap zero. For each fixed r≥1 its nonzero-mode coefficients satisfy |fhat_k|≤C_L δ(1+δ|k|)^−L, hence Σ_k |fhat_k||k|^r≤C_r δ^-r. Taylor with cancellation through order r−1 (or integrate the discrete summation shift against exact derivatives) shows

    Σ_j |Σ_k fhat_k W(M/N,(j−k)/N)| ≤ C_r N^(1−r) δ^-r.             (2)

For rigor in this ℓ¹ estimate, use the integral Taylor remainder of translated W at j/N; at every interpolation point t k/N the support of its r-th derivative contains at most CN grid j, so sum the pointwise derivative bound rather than assigning a fixed support to the noncompact convolution. Inserting |p_j|≤N, |t_M|≤CN on the proportional corridor, summing O(N) clocks, and normalizing N^-3 yields the exact complex bound

    |N^-3 Σ_M A_M[fδ,w] overline(t_M)| ≤ C_r N²(Nδ)^−r.              (3)

Thus any δ=N^-γ with fixed γ<1 gives o(1) by choosing r>2/(1−γ). It applies to the actual exact target t_M even when not equal to p_M; clock weights depending only on M may also be bounded arbitrary. No dynamical input is needed for this part. The important distinction from 62d6 is the flat-top gap profile and true smooth split extension, which annihilate high-order moments rather than relying on short physical traces at the split endpoints.

## 2. Stronger Gevrey duration localization and variable gaps

Let w_M(m)=W_M((m−m0)/L) with C∞ support in a fixed compact interval, amplitude and uniform Gevrey-s derivative bounds |W_M^(r)|≤C A^r(r!)^s, s>1 fixed, L≥1. Center m0 arbitrary real; no assumption on dependence in M. The elementary discrete Poisson summation identity gives

    |Σ_m w_M(m) e^(imΔ)| ≤ C L exp(−c(L dist(Δ,2πZ))^(1/s)).        (4)

Indeed Gevrey integration by parts with r~(L|ξ|)^(1/s) bounds the continuous Fourier transform; periodized aliases at 2πL spacing obey the same bound after a change of constants, uniformly L≥1. The center phase has modulus one. For each proportional M, choose gap cutoff χδ_M with δ_M=min(1,(log N)^(s+ε)/L_M), ε>0. Where δ_M=1 one can simply retain all gaps (define χδ_M=1 there, not a local chart bump). For L_M≥(log N)^(s+ε), outside the retained flat top the exponential is ≤exp(−c log^(1+ε/s) N). Therefore by direct finite pair summation and |t_M|≤CN,

    N^-3 Σ_M [A_M[1,w]−A_M[χδ_M,w]] overline(t_M)=O(N^-B)           (5)

for every fixed B, uniformly in the centers and widths L_M≤CN. No soft window subtraction error: the support of 1−χ is away from the zero gap, and its amplitude is bounded. For proportional L_M~N, this is a genuine spectral gap localization at polylogarithmic microscopic resolution, δ=log^(s+ε)N/N. It preserves the exact complex scalar current and not only its imaginary component.

## 3. Exact treatment of sharp full split by adaptive partition

When the intended weight is the original unweighted split 1≤m≤M−1 times the canonical total clock weight W(M/N), do not assert that §1 applies to the zero extension. Choose K_N→∞ slowly with Σ_(k≤2K_N)ρ^k=o(log N) (e.g. K_N=o(loglog N)), for the true native short trace rate ρ>1. A fixed Gevrey dyadic partition of unity in m and M−m breaks the positive split range into short endpoint pieces (min(m,M−m)≤2K_N), dyadic pieces of widths L≈2^j K_N, and a proportional central piece. One construction uses nested smooth cutoffs equal 1 up to distance L and supported within 2L; take successive differences at each of the two ends until the distance is a fixed fraction of M; the leftover central piece is smooth on scale M. This gives O(log N) pieces, bounded overlap, amplitude and Gevrey constants uniform after scaling. The short endpoint terms are o(1) in the actual normalized complex scalar sum by the short trace and macro Fejér bound in 61fb0b/374f7e. Every remaining dyadic piece has exactly the adaptive localization (5), with all error bounds still superpolynomial after summing O(log N) pieces. If L<(log N)^(s+ε), the adaptive cutoff is identically 1; such intermediate endpoint widths need an independent signed estimate to remove them. Thus the original full sharp canonical total weight is retained as an explicit sum of nonuniform spectral gap windows, not replaced by a single smooth proportional split. The canonical squared tent need not be smooth in M for this statement; it is a bounded total-clock spectator. For truly proportional source clocks the corresponding original piece localizes to the common polylog-microscopic gap strip.

## 4. Exact two-dimensional triple localization for smooth two-clock weights

For a fixed W∈Gevrey_s,c((0,∞)^2), supported in proportional m,n corridors, the full quantum cubic with t_M=p_M is

    N^-3 Σ_(m,n) W(m/N,n/N) p_m p_n overline(p_(m+n))
      = N^-1 Σ_(i,j,l) K_N(N(θ_i−θ_l),N(θ_j−θ_l)),               (6)

where K_N(x,y)=Σ_(a,b) hat W(x+2πNa,y+2πNb) and hat W is the continuous Fourier transform with positive exponential convention and no prefactor. This is exact two-dimensional Poisson summation, not an expectation over spectra. For the two-dimensional Fourier transform, integrate by parts along whichever coordinate has larger modulus; optimize r using uniform Gevrey bounds. Thus K_N decays uniformly as C exp(−c(max(N dist(θ_i−θ_l),N dist(θ_j−θ_l)))^(1/s)). In (6) the contribution where either gap to l exceeds (log N)^(s+ε)/N is O(N^-B) for all B by N³ count and N^-1 prefactor. This localizes all three eigenphases, even for repeated eigenvalues, with the original signed cubic preserved. Actual cancellation within this near triple window does not follow. The literal canonical tent in total time has a nonsmooth center and is not assumed to be a fixed two-variable Gevrey weight in (6); §3 is the valid one-gap adaptive statement retaining that exact canonical weight.
