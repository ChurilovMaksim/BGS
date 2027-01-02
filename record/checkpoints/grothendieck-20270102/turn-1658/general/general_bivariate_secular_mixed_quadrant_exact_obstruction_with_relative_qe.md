# Bivariate hard-aperture secular reflection: an exact mixed-quadrant obstruction with relative QE and central occupation

**General exact algebra and counterexample.** The bivariate determinant reflection is valid, but simultaneous physical and aperture-count ceilings do not algebraically remove the mixed quadrant, even if the full physical spectrum is the exact N-clock (all early traces vanish), exact hard occupation is centered to O(1), relative time-average QE holds, and the open compression is nilpotent. In fact one complete mixed-quadrant raw aggregate is exponentially large and nonzero although the full central occupation coefficient is exactly zero. This demonstrates that genuine native signed cancellation across sectors must be proved; no claim about the literal BGS map is made by this abstract comparator.

## 1. Exact reciprocal coefficients and the mixed quadrant
Let U be any N-unitary, P orthogonal rank r and Q=I−P. Put

 D(z,w)=det(I−z(Q+wP)U)=Σ_{a,i} c_{a,i} z^a w^i,
 1/D(z,w)=Σ_{p,q} h_{p,q} z^p w^q

in its analytic germ. Choose a P,Q basis: each determinant monomial selects a rows, i of them P, hence 0≤i≤min(a,r) and 0≤a−i≤N−r. On |w|=1 the twisted matrix is unitary, top coefficient c_{N,r}=(-1)^N det U, |c_{N,r}|=1, so ordinary self-inversion in z and Fourier coefficient extraction in w give

 c_{a,i}=c_{N,r} overline{c_{N−a,r−i}}.

Also h_{p,q}=0 unless 0≤q≤p by the formal power series support. Put C_{m,k}=[w^k]Tr(((Q+wP)U)^m); log derivative in w gives

 (k/m) C_{m,k}=−Σ_{a,i} i c_{a,i} h_{m−a,k−i}.

The raw squared coefficient sum has entries i j c_{a,i} bar c_{b,j} h_{m−a,k−i} bar h_{m−b,k−j}. Simultaneous reflection of the base product (without i j) is exactly the bijection

 (m,k,a,b,i,j)↦(m+N−a−b,k+r−i−j,N−b,N−a,r−j,r−i).

It preserves the two denominator indices and base complex value, exchanging the two c factors and their conjugates as in the usual scalar reflection. The multiplier becomes (r−j)(r−i), and an arbitrary weight changes to the reflected clocks. The two sign conditions a+b≤N and i+j≤r BOTH reverse under this operation. Therefore a strict mixed quadrant (a+b<N but i+j>r, or conversely) cannot be moved into the lower/lower rectangle by this single exact involution. This is not a mere boundary at a+b=N or i+j=r. Reflection of only one coordinate is not supplied by unitary determinant self-inversion: it generally does not preserve determinant coefficient support or complex products.

The following example proves that even the entire mixed subtotal need not cancel at a fixed centrally localized clock, not just individual raw terms.

## 2. Macro-exact rigid clock with a relatively equidistributed genuine projection
Take N=bd=41^n with b=41^ℓ a growing polylog and d the remaining power of 41. On d disjoint scalar cycles of length b, let U shift cyclically with closing phase u_l=e^{2πi l/d}, l=0,...,d−1. Its spectrum is exactly all Nth roots of unity, simple. In particular every p_m=Tr U^m vanishes for 1≤m<N. Split cycles into H of h consecutive phases and L its complement (e.g. h odd/even as needed below, tending infinity with h=o(d)); choose p→∞ with p+1<b and p=o(h), and parity h−p odd. Mark p sites in each L cycle and p+1 sites in each H cycle, and let the genuine orthogonal P project onto these marked scalar coordinates. Rank r=pd+h, aperture fraction α=r/N. The exact b-step time average of P is p/b times identity on L and (p+1)/b on H. Hence its relative normalized HS deviation from αI is ≤1/p→0; choose b polylog and p/b slowly shrinking as in the native scale if desired (p can grow as a suitable large polylog), so T=b gives T/(Nα²)→0 and also σ²/α→0 if needed. The hard open compression is nilpotent within b dates because every cycle enters its marked subset. Thus the abstract induction assumptions hold. No native physical map or physical aperture symbol is asserted.

Define

 D_H(X)=∏_{l∈H}(1−u_l X), D_L(X)=∏_{l∈L}(1−u_l X),
 D_H(X)D_L(X)=1−X^d.

Direct determinant on each weighted cycle gives

 D(z,w)=D_L(z^b w^p) D_H(z^b w^{p+1}).                          (1)

Write c_A^L,c_B^H and h_A^L,h_B^H for scalar polynomial/inverse coefficients in these two factors. A raw numerator degree is uniquely represented by A,B≥0 with

 a=b(A+B), i=p(A+B)+B,
 c_{a,i}=c_A^L c_B^H,

because a fixes A+B and i then fixes B. Similar for denominator inverse (no upper bounds on A,B there). This uniqueness avoids any hidden sum over factor decompositions.

For m=b t, the physical occupation coefficient trace is exactly

 Tr(((Q+wP)U)^m)=b[Σ_{l∈L}u_l^t] w^{pt}+b[Σ_{l∈H}u_l^t] w^{(p+1)t}.       (2)

Choose the following integer logical clocks. Since d odd and h−p odd,

 t_L=(3d+h−p−2)/2

is integral. Choose s nearest h t_L/(d−h), and put t=t_L+s, m=b t, k=p t+s. Then m/N=t/d→3/2, and

 k−α m=s−(h/d)t=O(1).

Also s≈(3/2)h, so 0<s<t, and hence k lies strictly between pt and (p+1)t. By (2) C_{m,k}=0 EXACTLY. This is the most central possible occupation clock (no reliance on vague off-mean localization).

## 3. Complete mixed subtotal collapses to a nonzero same-sign sum
For a pair of raw numerator terms write A,B and A',B' for L,H degrees. The denominator coefficient corresponding to first term is exactly h^L_{t_L−A} h^H_{s−B}; second one conjugated similarly. Since

 1/D_L(X)=D_H(X)/(1−X^d)

and t_L∈(d+h,2d) for large d, with A≤d−h, any nonzero h^L_{t_L−A} must have t_L−A=d+ℓ for ℓ∈[0,h] OR t_L−A∈[0,h]. The latter is impossible: t_L−A≥t_L−(d−h)≈d/2≫h. Thus A=t_L−d−ℓ and h^L_{t_L−A}=c^H_ℓ, and likewise A',ℓ'. Also A,A'<d, so c_A^L=h_A^H by D_L=(1−X^d)/D_H. These are exact scalar identities, including phases.

Put u=B+B' and ν=A+A'+u; total physical numerator degree is bν, total marked numerator degree pν+u. By the fixed t_L,

 ν=2(t_L−d)−(ℓ+ℓ')+u=d+h−p−2−(ℓ+ℓ')+u.

The strict lower-physical / upper-aperture mixed quadrant is ν<d and pν+u>pd+h. With deficit D=d−ν≥1, the latter means u≥h+pD+1. Therefore

 ℓ+ℓ'=h−p−2+u+D ≥ 2h+(p+1)(D−1).

But ℓ,ℓ'≤h. Thus the mixed constraints force EXACTLY

 D=1, u=h+p+1, ℓ=ℓ'=h, A=A'=t_L−d−h=(d−h−p−2)/2.

Conversely all B+B'=h+p+1 with 0≤B,B'≤h and valid nonnegative denominator indices s−B,s−B' satisfy these mixed constraints. Since s≈1.5h and p=o(h), such pairs exist, away from endpoints. The complete raw lower-physical / upper-aperture aggregate at this m,k is therefore the single sum

 |h_A^H c_h^H|² Σ_{B+B'=h+p+1} (p(A+B)+B)(p(A+B')+B')
               c_B^H overline{c_{B'}^H} h_{s−B}^H overline{h_{s−B'}^H}.     (3)

Every summand in (3) has the SAME nonzero sign. To see the exact phase, let q=e^{2πi/d}, and H consecutive u_l=q^{l_0},...,q^{l_0+h−1}; let η=2π(l_0+(h−1)/2)/d be center phase. The Gaussian-binomial elementary and complete symmetric coefficient identities give

 c_B^H=(-1)^B e^{iη B} E_B,
 h_j^H=e^{iη j} H_j,
 E_B,H_j>0

for the used indices with h+j−1<d. Explicitly E_B=∏_{v=1}^B sin(π(h−B+v)/d)/sin(πv/d), and H_j=∏_{v=1}^{h−1} sin(π(j+v)/d)/sin(πv/d). These identities follow from the finite q-binomial generating polynomial and reciprocal series (or their elementary recurrence), using 1−e^{2πi n/d}=−2i e^{πi n/d} sin(π n/d). All sine factors are positive in the displayed degree corridor. Thus c_B h_{s−B} has phase (-1)^B e^{iη s} times positive modulus, and the paired product has sign (-1)^{B+B'}=(-1)^{h+p+1}. All i j factors are positive. Since |c_h^H|=1 and h_A^H≠0, (3) cannot vanish.

Moreover |h_A^H|≥(c d/h)^{h−1}, since A≈d/2 and for each denominator sin(πv/d)≤π h/d while numerator uniformly positive. Choose B,B' centered around h/2. Their E's grow at least e^{c h} for h/d→0 (sin ratio differs from binomial factors by exp(O(h(h/d)^2))=exp(o(h))), and their H coefficients at j≈h also have such lower bounds by the same real sine ratios. Therefore absolute mixed aggregate (3) is at least exp(c h log(d/h)) for large d. Yet by (2) the complete raw squared coefficient equals (k/m)^2 |C_{m,k}|²=0. Other quadrants cancel this mixed subtotal exactly; it cannot be discarded separately based on the central output, unitary self-inversion, or relative aperture QE.

## 4. Consequence for the proposed bivariate seam route
The example has central k−αm=O(1) and perfect physical short traces, exact relative QE at polylog T and maximally open nilpotence. Its mixed aggregate need not vanish even if the entire signed central occupation coefficient is exactly zero. Thus algebraic reflection plus physical and rank ceilings cannot yield independent removal of the mixed-sector subtotal; an additional bound using literal native return phases or a method comparing all raw sectors jointly is necessary. A pressure off-mean estimate for the *combined log-derivative coefficients C_{m,k}* cannot control their individual raw sectors, as demonstrated by the exact-zero central example. This does not exclude useful joint native projection or a cancellation that couples mixed sectors in the actual map; it only blocks the unjustified universal elimination. Neither actual native mixed subtotal nor J₂ is evaluated here.
