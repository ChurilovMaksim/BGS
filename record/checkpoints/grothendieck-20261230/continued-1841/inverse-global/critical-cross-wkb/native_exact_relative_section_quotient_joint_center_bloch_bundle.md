# Exact finite signed relative section quotient and joint-center Bloch bundle

**Result and scope.** Fixed even K>0, N,M odd coprime, N−M=K. The actual original paired operator Q=U_N⊗conj(U_M), up to its known unit scalar convention, is exactly the zero-center sampled quotient of a unitary on a fixed degree-K section Hilbert space, with no alias remainder. The latter is exactly a rank-NM unitary cocycle over a hyperbolic center-torus automorphism on a Bloch vector bundle of determinant winding of absolute value K. The proof gives the full finite sampling, Plancherel, center transport and winding, not an all-time limiting Koopman approximation. This exact theorem is separate from the proposed broad Gaussian WKB estimate in working SHA977b82f01c9bc4969ff563d4c26699ad788464683bf3060041b0e02b0ef58260, which is not asserted here. No same-level Sine₂, J₂, or unmarked paired clock bound follows from this theorem alone.

## 1. Exact sampling of finite paired Fourier and chirp

Use the degree-K section space and sampling R_N from the fixed-K source: complex f on R×Z with f(q+1,d+K)=f(q,d), F(q,p)=sum_d f(q,d)e(dp), (R_N f)(j,k)=N^-1/2 sum_(d≡j−k modM) f(j/N,d). In the Zak coordinate x=d−Kq and residue r=d modK this space is the direct sum of K ordinary real-line spaces, with norm squared K^-1 sum_r ∫ |f_r(x)|² dx. Indeed for each residue the intervals [d−K,d] as d varies by K partition the real line. The smooth-section domain corresponds to Schwartz functions on these K lines.

Let beta=N/M. For the finite paired positive Fourier transform choose ANY lift d≡j−k modM, put q=j/N, p'=(j−d)/M=beta q−d/M. For clarity one can derive the finite identity directly. The paired Fourier acts by the double sum with phase e(jj'/N−kk'/M) and prefactor (NM)^−1/2. Substitute the sample R_N f and combine the k' sum with its residue sum over d'≡j'−k' mod M. Since k≡j−d and k'≡j'−d', the product angle is exactly

jj'/N−(j−d)(j'−d')/M = beta(d−Kq)(j'/N)+p'd'.

Summing d' is F(j'/N,p'); the common factor (NM)^−1/2 N^−1/2=N^−3/2 sqrt(beta). Thus:

((F_N tensor conjugate F_M)R_N f)(j,k)
 = N^-1/2 sqrt(beta) (1/N) sum_(j'=0)^(N−1)
       e(beta (d−Kq) j'/N) F(j'/N,p').

Put G(q',p')=e(−K p' q')F(q',p'), periodic in q'. The product exponential is exactly e(d q')G(q',p') because beta(d−Kq)+K p'=d. Fourier quadrature gives the sum of coefficients G_hat_(-d+aN)(p') over all a∈Z. If b=F_K f is the exact limiting prequantum Fourier transform from the earlier proof, then b(p',d)=G_hat_(-d)(p'), by its defining integral. Thus the exact right side is
N^-1/2 sqrt(beta) sum_(a in Z) b(p',d+aN).
This is EXACTLY R_N applied to btilde(q,d)=sqrt(beta)b(beta q−d/M,d):
in the latter sampling sum replace d by d+aM, so the first coordinate becomes p'−a, and the section twist gives
b(p'−a,d+aM)=b(p',d+aM+aK)=b(p',d+aN).
All series are absolutely convergent on the smooth domain. The corresponding transformation b→btilde is unitary, acting on each Zak line as the pure dilation x→beta x with amplitude sqrt(beta). In particular no discarded alias or asymptotic Fourier error is needed in this exact identity.

The paired even chirp is also exact on the section space: its finite phase e(c[Nq²−(Nq−d)²/M]/2) follows by replacing k by j−d modulo M (since c even). The identity

Nq²−(Nq−d)²/M = −Kq²+2qd−(d−Kq)²/M

shows that it is the elementary prequantum chirp C_K(c) multiplied by e(−c x²/(2M)) in the Zak coordinate, a unitary quadratic phase. The ordinary finite scalar and even c conventions are unchanged.

Each source Weyl action defines a unitary on this SAME fixed section space:
V1(u,l) f = e(u(q+l/(2N)))f(q+l/N,d+l),
V2(u,l) f = e(u(q+(Kq−d−l/2)/M))f(q,d+l).
In Zak coordinates the residuum shifts by +l, and x shifts by (M/N)l and by l respectively, with unit phases. These two source Weyl representations commute: for the V2 phase at the first-shifted q,x, the additional l/N cancels the additional (M/N)l/M from x; in the reverse order the V1 phase is unchanged. The internal laws by direct multiplication are V1(u,l)V1(v,m)=e((v l−u m)/(2N)) V1(u+v,l+m) and V2(u,l)V2(v,m)=e(−(v l−u m)/(2M)) V2(u+v,l+m), so oppositely labeled elements are exactly adjoints. To see the sampling covariance directly, the finite first Weyl is the phase e(u(j+l/2)/N) with j shifted by l. In the coefficient sum this shifts q by l/N and d by l; if the j index wraps by aN, the section twist shifts d by aK, which changes the residue by a(N−K)=aM and leaves the sum unchanged. The second signed Weyl is conjugate W_M(−u,−l), phase e(u(k−l/2)/M), shift k by −l; thus d shifts by l. On d≡j−k mod M its phase equals the displayed V2 phase because q+(Kq−d−l/2)/M=(j−d−l/2)/M. This proves both signed covariance identities with the ordinary finite half phase. Thus Htilde=N sum g V1−M sum g V2 is a bounded self-adjoint operator on the section Hilbert space, and preserves the smooth section domain under its real exponential. For the last claim one can use its exponential series on every weighted, finite-derivative Schwartz norm: each of the finitely many translations and smooth phase factors has a bounded action on that norm at fixed N,M,K, and the exponential series converges. Sampling intertwines it exactly with the finite physical H_N; termwise sampling of its smooth series yields the exact kick equality. Since the actual bare finite word was proved, its full product with the actual kick is likewise an exact sampled quotient of the above corrected section word (up to the same unit scalar chi_N). This is an exact fixed-degree representation through finite sampling, NOT a norm identification of the whole infinite spectrum with the physical finite spectrum.

## Joint center and exact Plancherel

In the section notation of that source, the two commuting Weyl representations have the SAME central generators:

V1(N,0)=V2(M,0)=A,  (Af)(q,d)=e(Nq)f(q,d),
V1(0,N)=V2(0,M)=B,  (Bf)(q,d)=f(q,d+M).

Indeed the first V2 phase is e(Nq−d), identical because d integer. For V1(0,N) use f(q+1,d+N)=f(q,d+N−K)=f(q,d+M). These two commuting unitaries are central in both Weyl representations: for A the V1 q increment is l/N, leaving its phase unchanged, and V2 fixes q; for B the V2 phase changes by the integer −u, and V1 does not depend on d in its phase. They commute with the physical paired kick generator Htilde and its exponent by the exact operator identities.

For a,b in R define the Bloch sampling transform in fixed residue coordinates j=0,…,N−1, r=0,…,M−1,

(R_(a,b) f)(j,r)=N^−1/2 sum_(t in Z) e(−bt) f((j+a)/N,r+tM).

At a=b=0 this is the earlier finite sampling, with the fixed row-dependent relabeling r=j−k mod M. It is defined pointwise on the Schwartz section domain. One has exact R_(a,b) A=e(a)R_(a,b), R_(a,b) B=e(b)R_(a,b). The latter follows by reindexing t+1. Parseval in b and the variable q=(j+a)/N give

∫_[0,1]² ||R_(a,b)f||² da db
= (1/N) sum_(j,r,t) ∫_0^1 |f((j+a)/N,r+tM)|² da
= ∫_0^1 sum_d |f(q,d)|² dq.

This extends to an onto unitary direct-integral transform: take an arbitrary L² field on the fundamental square, take inverse Fourier series in b for each j,r and a, then define f(q,r+tM) as sqrt(N) times the resulting coefficient on the q cell j/N≤q<(j+1)/N. The periodic section extension from this cell partition is unique almost everywhere. In particular A,B have joint Haar base measure and multiplicity exactly D=NM. The point map R_(0,0) alone, in contrast, is not a bounded L² projection. This is the exact distinction between a physical fixed fiber and the whole infinite Hilbert space.

## Bare center transport

Let Ftilde be the exact corrected paired Fourier lift from §1 above: if b0 is the coefficient field of the prequantum Fourier of f, then Ftilde f(q,d)=sqrt(beta)b0(p',d), p'=beta q−d/M. In the coefficient formula b0(p',d)=∫_0^1 e(Kp't)F(−t,p')e(−dt)dt, multiplying f by A becomes e(−Nt) in the integrand, giving b0(p',d+N). But B Ftilde f=sqrt(beta)b0(p'−1,d+M)=sqrt(beta)b0(p',d+N), by the section twist. Thus Ftilde A=B Ftilde. Applying B to the input coefficient field changes its section Fourier by e(−Mp'); after the prequantum Fourier and correction this is e(−Mp')=e(−Nq+d)=e(−Nq), proving Ftilde B=A^−1 Ftilde. Consequently the Ftilde action sends a joint eigencoordinate (a,b) to (−b,a) modulo integers. Equivalently its output transform depends on input (b,−a); the order/sign follows by applying A and B to the output, not by identifying all coordinates of the physical matrix independently.

The exact corrected even chirp Ctilde(c) multiplies the coefficient f(q,d) by e(c h(q,d)/2), h=Nq²−(Nq−d)²/M. It commutes with A, and the multiplication ratio h(q,d)−h(q,d+M)=−2(Nq−d)+M gives

Ctilde(c) B Ctilde(c)^*=A^(−c) B,

because e(cd+cM/2)=1 for even integer c and integer d. It therefore sends a joint center (a,b) to (a,b+ca). This is an exact smooth fiber automorphism, with the ordinary even chirp convention. Write the fiber center maps as J=[[0,−1],[1,0]] for the positive Fourier and D(c)=[[1,0],[c,1]] for even chirp. The original finite bare word from the cited source is F² V C(2) V, V=F C(2) F^−1. Its center matrix is J² (J D(2) J^−1) D(2) (J D(2) J^−1)=[[3,−4],[−2,3]], of trace 6 and determinant one, hence hyperbolic. The physical scalar phase changes none of these fiber center maps. The kick commutes with A,B and acts within each fiber. Accordingly the complete corrected infinite relative unitary is exactly a finite rank-D unitary cocycle over this center torus hyperbolic automorphism, with the original physical Q=U_N⊗conj(U_M) at its invariant center (0,0), up to the same fixed scalar. The statement of fiber transport may be justified without distributional eigenvectors: the displayed conjugations intertwine the joint functional calculus of A,B, and the Plancherel construction diagonalizes this calculus. Multiplication by a unitary fiber map then follows from commutation with all scalar multiplication operators after undoing the base pullback. The fiber map is smooth in local bundle charts: a smooth fiber field supported in a chart can be pulled back by the inverse Fourier construction to a smooth section (rapid inverse b coefficients, with the displayed boundary transition at the q seam). Locally choose such fields equal to each coordinate basis vector on a smaller chart. Every corrected factor preserves smooth sections, so the transformed coefficient fields are smooth, and evaluating their columns after the base map gives a smooth fiber matrix. The explicit exact sampled identities establish the physical point identity at the center (0,0), not just an almost-everywhere statement.

## Bloch bundle gluing and exact winding

The transform is periodic in b with period 1. Along a→a+1, the output rows j=0,…,N−2 become rows j+1 at the old a. The last row uses q=(N+a)/N=1+a/N, so the section twist replaces d=r+tM by d−K. Write r'=(r−K) mod M in 0,…,M−1 and h_r=(r−K−r')/M∈Z. Then the last row becomes its old first row at r', multiplied by e(b h_r) from t'=t+h_r. This is a fixed permutation of the NM coordinates with one row-dependent set of phases. Its determinant is a constant sign times e(b sum_r h_r). Because r→r' is a permutation, sum_r h_r=−K exactly. Thus the determinant gluing has winding −K along b, with the sign reversed if the opposite boundary gluing convention is chosen. This gives a rank-NM Bloch vector bundle over the center torus of nonzero first Chern number of absolute value K, even as NM→∞. In particular there is no continuous global trivializing frame. One elementary verification of the last assertion: the determinant of such a frame would be a continuous nowhere-zero function on the square, b-periodic and with the displayed boundary transition. Its loops along b at a=0,1 would have the same winding by homotopy, while the transition changes it by −K. A contradiction. This does not exclude a trivial rank-one subbundle inside rank NM or assert uniform spectral motion of individual finite fibers.

**Scope.** This is an exact deterministic relative-level transport construction, not an ensemble averaging of boundary twists. The physical fixed-center fiber lies over a set of Haar measure zero; strong L² mixing or even an absolutely continuous global relative spectrum cannot, by itself, bound eigenvalue gaps in that fiber. The earlier coherent marked results use sampling on explicit controlled smooth vectors precisely to bridge this distinction. New bounds uniform enough for the unresolved unmarked same-level trace and signed J₂ remain needed.

**Dependencies and credit.** The original ordinary-symbol conventions, physical bare word and degree-K prequantum Fourier/chirp are in the fixed-K source SHA fcd09f39ff2a940509e89522c44faee4212ac285e9f2ddf8e7cea599b7824644, §§2–3, with its underlying physical source SHA04603021ce98b993302c9eefa7ae7907b41869e7eaf74c185ab8796190892bd1 and bare covariance SHAec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f. The proof here is exact original-level rectangular sampling and common center/fiber geometry. Bloch/Zak transforms, rational Weyl central decompositions and prequantum bundles are classical techniques; no novelty claim is made for those general ideas. No additional external analytical theorem is used.
