# General semiclassical orbit spectral law for positive compressed Koopman returns

**Abstract theorem extending the mechanism in 2f799d37 beyond BGS and beyond dimension two.** On the flat torus X=T^d with normalized volume, let F be any C∞ volume-preserving diffeomorphism. Suppose Fix(F^j) has volume zero for every nonzero integer j. Write T f=f∘F, and the cotangent lift G(x,ξ)=(Fx,DF(x)^−T ξ). Fix a real or complex smooth compactly ξ-supported symbol χ(x,ξ), w=|χ|², and use left torus quantization
```
 A_h f(x)=Σ_{k∈Z^d} χ(x,hk) fhat(k)e^{2π i k·x}, h→0.
 J_L(T)=(L+1)^−1 (Σ_{j=0}^L T^j)^*(Σ_{j=0}^L T^j),
 D_{h,L}=A_h^* J_L(T) A_h≥0.
```
Assume S_w(x,ξ)=Σ_{j∈Z}w(G^j(x,ξ))<∞ almost everywhere on {w>0}. For every bounded Lipschitz g:[0,∞)→C with g(0)=0,
```
 lim_{L→∞} lim_{h→0} h^d Tr g(D_{h,L})
   = ∫_(T^d×R^d) [w(x,ξ)/S_w(x,ξ)] g(S_w(x,ξ)) dx dξ.   (1)
```
As usual ratio zero where w=0. One deterministic L_h→∞ sufficiently slowly works simultaneously for every such g. In particular if F is a smooth volume-preserving Anosov diffeomorphism and χ is supported in a fixed cotangent annulus 0<a≤|ξ|≤b, then S_w is uniformly bounded off a null set. For **any** integer L_h→∞ with L_h=o(log(1/h)), (1) holds without an iterated limit and also
```
 h^d Tr D_{h,L_h}^p → ∫ w S_w^{p−1} dx dξ              (2)
```
for every fixed integer p≥1. For an arbitrary signed rank-one update R_h=v_h v_h*−D_{h,L_h} on the finite mark space, the negative spectral magnitudes have the identical limiting law and moments; no bound on v_h is required. The theorem is a classical compressed transport spectral law, not quantum BGS eigenphase universality and not a control of Heisenberg-time quantum returns. It uses standard Fourier/Egorov and trace ideas but derives the orbit symbol, fiber rank-one limit and all asserted normalizations below. No global priority claim about Szegő or FIO calculus is made.

## 1. Fixed-lag principal calculus with explicit torus normalization

For a smooth compact-frequency symbol a write Op_h(a) for the left quantization above. Its kernel is the periodization
```
 K_h^a(x,y)=h^−d Σ_{n∈Z^d} check a(x,(x−y+n)/h),
 check a(x,z)=∫ a(x,ξ)e^{2πi z·ξ}dξ.
```
All fixed Fourier moments in z are uniformly absolutely integrable including one x derivative, by smooth compact support and integration by parts. The exact translation integral representation and moving a translation through a multiplication give
```
 Op_h(a) Op_h(b)=Op_h(ab)+O_op(h),
 Op_h(a)^*=Op_h(conj a)+O_op(h).
```
Indeed the translation lengths are h z and their first absolute Fourier moments are finite, so the summed commutator is at most h times the product of those weighted coefficient norms. The rank of Op_h(a) is O(h^−d) because only finitely many input Fourier modes occur, even for an x-dependent symbol. These rank statements apply to its adjoint and products as well.

For fixed integer t, conjugation T^t Op_h(a) T^−t has kernel K_h^a(F^t x,F^t y) since F preserves volume. In a neighborhood of the diagonal choose torus lifts and linearize F^t y about x. The leading kernel is that of Op_h(a∘G^t), by changing the Fourier integration variable with DF^t and determinant of modulus one. Taylor's estimate gives an error O(h) in Schur norm: for |x−y| small write z=(x−y)/h, the changed argument has error O_t(h|z|²); using rapid kernel decay and the local diffeomorphism's lower Lipschitz bound, integrate a fixed polynomial times a rapidly decaying z function. Outside a small neighborhood the kernels decay arbitrarily in h by the fixed inverse Lipschitz distance. A finite lift partition gives the same conclusion globally. Thus
```
 T^t Op_h(a) T^−t = Op_h(a∘G^t)+O_op(h).
```
For a finite trace word the error in replacing by the principal product of compact-frequency symbols is O(h) times a rank O(h^−d) bound. All symbols remain compact in ξ at fixed t; constants may depend on their fixed finite derivative norms. Thus after h^d normalization this error tends to zero.

For t=0, h^d Tr Op_h(a)→∫ a(x,ξ) dx dξ by the Fourier-index Riemann sum. For t≠0 the diagonal kernel of Op_h(a)T^t is K_h^a(x,F^−t x). Its normalized absolute trace is bounded by the integral of a constant times (1+dist(x,F^−t x)/h)^−M (plus negligible period tails). This integrand tends to zero except on Fix(F^t), whose volume is zero. Dominated convergence gives zero. This argument needs no transversality of the fixed points at fixed t. All trace operations are legitimate on the finite-rank operators, whose kernels are smooth in both variables before/after composition. We have therefore proved the time-zero coefficient trace formula in this concrete crossed product of Fourier quantization and transport, without semiclassical input from a quantized chaotic map.

## 2. Positive orbit fiber and the exact fixed-L moment limit

Let c_L(j)=(1−|j|/(L+1))_+, where values zero at the outer endpoint may be included without effect. Then J_L=Σ_j c_L(j)T^j. Use cyclicity,
Tr D_{h,L}^p=Tr[(A_h A_h^* J_L)^p]. Expanding fixed L and applying §1 gives
```
 lim h^d Tr D_{h,L}^p
 =∫ Σ_{j_1+...+j_p=0} ∏_{r=1}^p c_L(j_r)
              ∏_{r=0}^{p−1} w(G^{j_1+...+j_r}(x,ξ)) dx dξ.   (3)
```
The support at prefix 0 lies in supp w. For p=1 the answer is ∫w exactly in the limit. The orientation G^t corresponds to the pullback T^t; replacing all times by their negatives would give the same symmetric law.

At a single (x,ξ), write w_i=w(G^i(x,ξ)) and define on ℓ²(Z)
```
 B_L(i,j)=√(w_i w_j) c_L(i−j).
```
The coefficients c_L are the Fourier coefficients of the nonnegative classical Fejér kernel; hence B_L≥0, either by finite matrices then closure or by its product of a bounded positive Laurent convolution and the bounded weight multipliers. Its trace is Σ w_i when finite. Expansion of the diagonal entry <e_0,B_L^p e_0> is exactly the integrand of (3); prefix paths have weight at each visited vertex, including one w_0. At fixed L, ||B_L||≤(L+1)||w||∞, and the same bound up to the uniformly bounded symbol synthesis constant holds for D_{h,L}. Since D_{h,L} has rank O(h^−d), approximate a continuous g on this compact spectral interval by polynomials vanishing at zero. The same approximation in <e_0,g(B_L)e_0> is integrated only over supp w, because e_0 lies in the kernel if w_0=0. Thus the fixed-L limit holds for g, with integrand <e_0,g(B_L)e_0>.

Now at every relevant point with S=Σ w_i finite, let v=(√w_i)_i∈ℓ². Since c_L(i−j)→1 and is bounded, B_L→vv* in Hilbert--Schmidt norm by dominated summation over i,j. Thus also in op, so continuous functional calculus on the pointwise bounded spectral interval gives
```
 <e_0,g(B_L)e_0>→(w_0/S)g(S).
```
For bounded Lipschitz g(0)=0, positivity and |g(s)|≤Lip(g)s imply
|<e_0,g(B_L)e_0>|≤Lip(g) <e_0,B_L e_0>=Lip(g)w_0,
an integrable bound independent of L. This proves (1). To choose a simultaneous slow diagonal L_h, use the fixed-L convergence on a countable dense family of compactly supported continuous tests vanishing at zero and the first moment, and let L_h increase by thresholds; total normalized nonzero rank is bounded and first moments along the chosen diagonal are bounded. Uniform approximation on compact spectral intervals plus the resulting tail mass bound extends the result to all the stated bounded Lipschitz tests. This establishes existence without claiming a rate for a general aperiodic F.

## 3. Hyperbolic improvement to any sublogarithmic clock, and all moments

For Anosov F use its invariant cotangent expanding/contracting splitting, in any adapted continuous uniformly equivalent norm with factor λ_*>1 for one-step expansion and inverse expansion (or group a fixed number of steps to achieve this). If w_i≠0, both adapted components have norm ≤C b and at least one has norm ≥c a. As the expanding component grows forward and the contracting one grows backward, the number of dates with each component between these thresholds is bounded by C(1+log(b/a)), independently of the point. The union gives a uniform bound S_w≤C||w||∞. Pure invariant lines cause no exception in this finite-visit estimate away from zero. This is a geometric statement about cotangent trajectories, not about quantum wavepackets after logarithmic times.

For completeness the estimates of §1 are quantitative for a fixed moment p and varying |j_r|≤L. Smooth derivatives of F^t,F^−t of each fixed order have bounds C e^{C|t|} by the chain rule on the compact torus. Every compact-frequency symbol obtained from the finite product of p transported w factors and the corresponding derivatives/support bounds therefore has each fixed seminorm bounded e^{C_p L}; the number of modes for such a support is at most C h^−d e^{C_p L}. The fixed kernel/translation proofs in §1 then give normalized trace errors at most h e^{C_p L} for each principal replacement, after allowing rank factors in the exponential. The Riemann sum error for each time-zero symbol is likewise O(h e^{C_p L}) by the derivative and support bound.

For nonzero total time t with |t|≤pL use the ordinary Anosov closing lemma: there exist constants δ_0,C such that dist(x,F^t x)<δ_0 implies a point fixed by F^|t| within C dist(x,F^t x) of x (negative t reduce by inverse). Also #Fix(F^t)≤C e^{C|t|}: expansivity gives a fixed separation in one of t iterates for distinct t-periodic points; Lipschitz growth then gives original points separation ≥c e^−C|t|, and compact volume packing bounds their number. Hence the volume of dist(x,F^t x)≤h^{1/2} is ≤C e^{C_p L}h^{d/2}. In the complement the normalized kernel trace bound is O(e^{C_p L}h^{M/2}) for any fixed sufficiently large M. Combining these estimates, including the ≤(2L+1)^p words, gives total error o(1) if L=o(log(1/h)), for each fixed p. The same conclusion follows from standard hyperbolic shadowing and fixed-point trace bounds; no claim to a new closing lemma is made.

For fibers B_L the uniform bound S gives <e0,B_L^p e0>≤S^{p−1}w0; dominated convergence establishes (2) along every such L_h, and the finite-time trace error just proved allows the same conclusion for D_{h,L_h}. Each fixed p+1 bound gives uniform normalized p-th moment tails. The bounded-law conclusion follows by approximation, or by the moment convergence to a compactly supported limiting measure with normalization on tests vanishing at zero. A signed rank-one update has negative magnitudes interlaced with the eigenvalues of D_h; deleting or adding one direction changes bounded test traces by at most o(h^−d) after using truncation and rank-one eigenvalue interlacing, and moment tail bounds transfer termwise. Thus all asserted negative moments follow, even when the sole possible positive eigenvalue diverges. The theorem remains independent of the positive exceptional amplitude.

## 4. Position and scope

The standard background is the elementary torus pseudodifferential/Egorov calculus and the fixed-time trace idea of semiclassical Fourier integral operators (e.g. Guillemin--Sternberg, *Semi-Classical Analysis*, section 11.3, author's course text https://people.math.harvard.edu/~shlomo/docs/Semi_Classical_Analysis_Start.pdf). Our fixed symbol proof and trace reduction in §1 are included rather than assuming a clean-FIO formula. The explicit return-orbit distribution above follows from the positive Fejér fiber, not from an unverified assertion about a universal quantum spectrum. The native application in e3fa1560 additionally needs the true terminal mark, its invariant symplectic chirp and independent model-specific estimates. This abstract theorem alone has no quantized U_N, no original signed orbital phase, no Heisenberg-time trace, and no implication for J₂ or Sine₂.
