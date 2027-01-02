# Actual native induced return channels: exact occupation cross Gram and classical delay law

**Native scope, source caf44741 aperture and d297cef6 weak-law bridge.** This gives actual additional induced dynamics: exact quantum first-return delay probability law converges in total variation to the classical shrinking-ball first-return delay law; normalized Hilbert--Schmidt return channels become pairwise orthogonal in both domain and range in total squared sum. It also gives an exact signed interference identity for ALL induced Fourier cross moments through physical quantum aperture occupation coefficients. It does NOT evaluate those complex moments or prove the local law. Delay probabilities and channel orthogonality are phase-free information, deliberately distinguished from signed induced spectral interference.

## 1. Exact finite return decomposition, quantum Kac, and phase cross Gram
For any unitary U with orthogonal P rank r, Q=I−P, A_o=QUQ restricted Q, assume spectral radius A_o<1. Use block matrices D=PUP, C=PUQ, B=QUP. The same colligation return of d297cef6 is

 V(z)=zD+z² C(I−zA_o)^−1 B=Σ_{j≥1} z^j R_j,
 R_j=P U(Q U)^{j−1} P restricted P.

It is genuinely unitary for |z|=1; finite rational analytic on a neighborhood of closed disk. Parseval of V*V=VV*=I gives Σ R_j^*R_j=Σ R_j R_j^*=I_P. Define p_j=r^-1Tr R_j^*R_j. Then p_j≥0, Σp_j=1. The survival probability after n≥1 steps is exactly

 Σ_{j>n} p_j= r^-1 Tr A_o^{n−1} B B^* (A_o^*)^{n−1}.

Indeed A_o^*A_o+C^*C=I_Q; telescope squared survival loss at each successive possible exit C. Since B B^*=I_Q−A_o A_o^* from unitary block row, summing over n≥1 telescopes Tr A_o^{n−1}(A_o^*)^{n−1}−Tr A_o^n(A_o^*)^n. Including n=0 survivor prob 1 gives exact Kac Σ j p_j=N/r (no classical approximation). In particular Σ_{j>T}p_j≤1/(aT), a=r/N.

The exact Schur complement for an auxiliary scalar w is

 det(I−z(Q+wP)U)=det(I−z A_o) det(I−w V(z)).

Use the actual convergent log germs at small z,w, both sides equal 1 at z=0. Put C_{m,k}=[w^k]Tr(((Q+wP)U)^m). Comparing log determinant series, for k≥1,

  [z^m]Tr V(z)^k=(k/m) C_{m,k} (m≥k); zero for m<k.

Each C_{m,k} is the exact sum of chronological quantum projector words with k P insertions and m−k Q insertions, no soft root-category interpretation. Analyticity of the finite return matrix across unit circle gives ordinary Fourier Parseval, hence for k,l≥1, the exact same-origin induced cross Gram

  ∫ Tr V(e^{-iΘ})^k · overline{Tr V(e^{-iΘ})^l} dΘ/(2π)
     =Σ_{m≥max(k,l)} (kl/m²) C_{m,k} overline{C_{m,l}}.                 (1)

For fixed-target-zero local statistics one needs cross k,l, not only diagonal k=l (there is no independent uniform target angle for V). Equation (1) is a physical occupation-to-induced signed interference bridge, not a phase-averaged random model. Note (Q+e^{iφ}P)U is exactly unitary: the existing soft overlapping-categorical contour damping cannot be inserted into these true orthogonal occupation coefficients. This is the real missing signed estimate.

## 2. Short-time classical return channel comparison with thin orthogonal aperture
For the native aperture of caf44741, choose the fixed boundary exponent B0 in η=(logN)^−B0 larger than 40 if needed; all that source's trace and relative QE arguments remain valid (they compare to a coarse radius-R^4 bump). Denote by f=f_η the actual smooth f∈[0,1] with unit inner physical ball G of radius R=cδ and zero beyond R+η. Let P obtained by thresholding positive AW(f) at t_N=log^-4, and A=AW(f) for this paragraph only. Its bound is

 e_N=||P−A||_{2,N}=O((t_N^-1(Rη+h log^C N))^{1/2}).

Choose T=⌊(logN)^1/2⌋. Then T^4 e_N/a→0 (B0 sufficiently large fixed). For j≤T define smooth filtered-return operator

 S_j=A U ((I−A)U)^{j−1} A.

All factors A,I−A,P,Q are contractions; exact finite telescope gives ||R_j−S_j||_{2,N}≤(j+1)e_N. Products with U unitary are unchanged in normalized HS. Define the real classical arrival symbol

 s_j(x)= f(x) f(F^{−j}x) ∏_{t=1}^{j−1}(1−f(F^{−t}x)).

For all j≤T, standard actual logarithmic Egorov (same fixed finite-order symbol estimates used in TRACE1096 and caf44741) gives

 ||S_j U^{-j} − Op_N(s_j)|| = N^{-1+o(1)}.

Indeed express S_j U^−j as product of A and U^t A U^−t factors (with complements where appropriate) for t=0,...,j. Fixed derivatives of f cost powers of logN, and of f∘F^±t at most e^{C t}polylog. The exact AW-to-ordinary comparison and Egorov errors at t≤T are N^-1+o1. Products have near-contractive norm 1+N^-1+o1, and any fixed derivative of the classical partial products has bound j^C e^{CT}polylog by Leibniz and real [0,1] bounds. Ordinary Weyl product errors for each step are N^-1+o1; summing j factors keeps that size. The same ordinary trace/HS alias bound gives ||S_j||²_{2,N}=∫ s_j² + N^-1+o1. More strongly

 S_j S_j^* = Op_N(s_j²)+O(N^-1+o1),
 S_j^* S_j = Op_N(s_j²∘F^j)+O(N^-1+o1)

by product law and short-time Egorov (the real symbol is near-identity positive product, not a claim of exact projector). Any occurrence of s_j and f as nonsmooth indicator in the next paragraph is in classical integration only, not operator quantization.

Let G_j={x∈G: F^j x∈G, F^t x∉G for 1≤t<j} be classical first-return domain and E_j=F^j G_j the arrival domain. The symmetric difference between f and 1_G lies in boundary annulus of area O(Rη); invariance of area and pointwise product telescoping give

 ||s_j²−1_{E_j}||_L1 + ||s_j²∘F^j−1_{G_j}||_L1≤C j Rη.

These domains are pairwise disjoint separately: G_j partition hitting time; E_j partition backward first hitting time (invertible area preserving F). The bound is uniform moving center and includes repeated trajectory visits.

## 3. Total variation delay law and total Hilbert--Schmidt channel orthogonality
For j≤T, telescope comparing squared HS norm of R_j,S_j using norm≤1 gives error ≤2(j+1)e_N; consequently

 |p_j−µ(G_j)/a|≤C a^-1(j e_N+N^-1+o1+j Rη).

Summing j≤T is o(1). Classical Kac for normalized area on G (ergodicity of actual mixing map) gives Σµ(G_j)=µ(G) and Σ j µ(G_j)=1. (Equivalently the first-return tower covers almost every point and its disjoint levels sum unit area.) Here a=µ(G)+o(a²) by caf44741, so changing normalization from a to µ(G) costs o1. The classical tail Σ_{j>T}µ(G_j)/µ(G)≤1/(T µ(G))=o1, and the quantum tail is o1 by §1. Thus the COMPLETE probability measures {p_j} and {µ(G_j)/µ(G)} have total variation difference o1. This holds for arbitrary moving center at the audited slow radius; no universal exponential small-ball hitting-time law is invoked.

For j≠k≤T, use the exact finite identity

 ||R_j^* R_k||²_{2,r}=r^-1 Tr(R_j R_j^* R_k R_k^*)

where normalized HS on P is equivalently a^-1 times squared normalized HS on the full N-space for operators supported on P. Replace each R by S in the product under normalized N-trace, with error O((j+k)e_N) by Schatten Cauchy--Schwarz and operator contractions. The preceding smooth symbol/product estimates then bound this trace by ∫s_j² s_k²+N^-1+o1. Since E_j,E_k are disjoint, this integral is ≤||s_j²−1_{E_j}||L1+||s_k²−1_{E_k}||L1≤C(j+k)Rη. Likewise ||R_j R_k^*||²_{2,r} uses G_j,G_k. Summing all j≠k≤T costs at most C a^-1(T³ e_N+T²N^-1+o1+T³Rη)=o1. The tail with one index>T is bounded by the exact Parseval identities: for example Σ_{j>T,k≥1}||R_j^*R_k||²_{2,r}=r^-1 Tr(Σ_{j>T}R_jR_j^* · Σ_k R_k R_k^*)=Σ_{j>T}p_j=o1. The opposite index and the other orientation have the same bound. Therefore

 Σ_{j≠k≥1} [||R_j^*R_k||²_{2,r}+||R_j R_k^*||²_{2,r}]→0.                (2)

In particular the exact return probability effects P_j=R_j^*R_j are a POVM with ΣP_j=I and total idempotence defect Σ tr_r(P_j−P_j²)=Σ_{j≠k}||R_j R_k^*||²_{2,r}→0; the arrival effects satisfy the same statement. This is actual native near-orthogonality of quantum first-return channels with their entire classical delay law, not merely an open survival estimate.

## 4. Honest limitation and next signed target
Even (2), a classical delay law with many possible times, and the weak local induction equivalence cannot identify a microscopic eigenvalue distribution from normalized HS channel geometry alone. The simple cyclic-block matrix comparator 2a56f255 is a single delay channel with exact orthogonality; more general direct sums of block cycles can realize arbitrary rational delay distributions with exact channel orthogonality while keeping rigid or clustered phases. The native extra information needed is signed cyclic return-channel words, precisely all cross moments (1) at k,l~r for the actual shared θ. Short-time Egorov used here stops at T=o(logN); it does not evaluate these Heisenberg-order words (many returns, total physical duration ~N). No claim that normalized HS approximation of induced return branches transfers the microscopic law or second moments is made.
