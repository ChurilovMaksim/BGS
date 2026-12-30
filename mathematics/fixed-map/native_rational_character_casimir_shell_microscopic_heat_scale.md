# Exact Casimir shells for the full lower signed character channel and its reference diffusion scale

Keep the original literal physical U_N, N=41^n, zero characteristic, fixed nonzero tau, exact canonical tent w. This companion to the exact lower rational mixed-hook channel applies to all deterministic finite unitary matrices U of dimension N. Define the centered canonical class function

  D_N(U)=N^-2 sum_m w(m/N)|Tr U^m|² - N^-1 sum_m w(m/N).

Its exact actual lower-channel expansion from `native_lower_secular_channel_exact_rational_characters_and_cue_hs_scale.md` is

  D_N(U)=N^-2 sum_{p>=1,L<=N-2} a_{p,L} c_{p,L}(U),
  a_{p,L}=w(p/N)-w(q/N),  q=p+N-1-L,
  c_{p,L}=(-1)^L sum_{r+s=L,0<=r,s<p} chi_[H(p,r),H(p,s)](U).

Here L>=0 and p,q are integers with q>p; both w terms vanish off a finite support. The following exact group Laplace shell structure gives a specific high-dimensional representation scale for the actual required directional estimate. No heat averaging of the physical fixed pin is performed or inferred.

## 1. Casimir eigenvalue has the exact product form 2 p q

Use the unnormalized Hilbert–Schmidt bi-invariant Riemannian metric on U(N), with inner product <X,Y>=-Tr(XY) on anti-Hermitian matrices and Laplace–Beltrami operator Delta=sum_a X_a² for an orthonormal left-invariant basis. Thus Delta is nonpositive on L²(Haar); heat generator is Delta/2. For a representation of highest weight nu_1>=...>=nu_N (integers, not necessarily nonnegative), define

  C2(nu)=sum_i nu_i(nu_i+N+1-2i).

The character satisfies Delta chi_nu=-C2(nu) chi_nu. Here the convention and value follow directly from the complexified Lie algebra: the negative of the sum of squares of an orthonormal anti-Hermitian basis is the quadratic element sum_{i,j} E_ij E_ji (use i E_ii, (E_ij-E_ji)/sqrt2, i(E_ij+E_ji)/sqrt2 for i<j). It is central since its commutators with each E_ab cancel by the matrix-unit commutator rule. On a highest-weight vector with E_ij annihilating for i<j, the off-diagonal terms E_ij E_ji + E_ji E_ij reduce to the commutator E_ii-E_jj. The scalar is consequently sum_i nu_i² + sum_{i<j}(nu_i-nu_j), exactly C2. Centrality and irreducibility give the eigenvalue on all vectors and then on matrix coefficients/trace. This checks metric normalization without importing a different Killing-form scale.

For H(p,r)=(p-r,1^r), the contribution from its positive coordinates to C2 is

  (p-r)(p-r+N-1) + sum_{i=2}^{r+1}(N+2-2i)
     =(p-r)(p-r+N-1)+r(N-r-1)=p(p+N-1-2r).

For a negative reversed hook H(p,s) in the final coordinates the identical formula with s follows by i -> N+1-i, nu -> -nu. There is no overlap because r+s=L<=N-2. Therefore every irreducible character in c_{p,L}, irrespective of r,s separately, has the same exact quadratic product Casimir

  C2=2p(p+N-1-r-s)=2pq,
  Delta c_{p,L}=-2pq c_{p,L}.                                         (1)

These representations have sum of highest weights zero (equal positive/negative p); the central U(1) generator annihilates their character. The same eigenvalue holds upon restriction to SU(N) with the inherited metric, if a projective viewpoint is used. Equation (1) is an exact deterministic eigenfunction identity on the entire finite unitary group, not a phase-averaged one.

## 2. Canonical support and reference heat scale

For a_{p,L} nonzero, at least one of p/N,q/N lies in the support (5/4,7/4), and 1<=q-p<=N-1. Thus p>N/4, q>5N/4, p<7N/4, q<11N/4. It follows for every nonzero shell

  (5/8)N² < 2pq < (77/8)N².                                           (2)

Accordingly the actual centered class function lies entirely in central Laplace eigenspaces of Casimir comparable to N², with no low-frequency or constant component. Its exact group heat smoothing at time s/N² (s>=0) is, purely as an identity of deterministic class functions,

  exp[(s/(2N²)) Delta] D_N(U)
    =N^-2 sum_{p,L} a_{p,L} exp[-s p q/N²] c_{p,L}(U).                 (3)

Evaluation at the original fixed U_N in (3) is not known to approach its unsmoothed value for fixed s, nor to be small. The identity only identifies the natural microscopic group diffusion scale and the precisely complementary clock product in its multiplier.

For the reference Haar U(N) law, distinct mixed-hook highest weights are orthogonal as in the actual character identity theorem, with n_{p,L} admissible (r,s) pairs per shell. Therefore its already evaluated variance has an exact Dirichlet-energy companion

  E_Haar |D_N|² = N^-4 sum_{p,L} a_{p,L}² n_{p,L},
  E_Haar ||grad D_N||² = N^-4 sum_{p,L} (2pq) a_{p,L}² n_{p,L},        (4)

by integration by parts on the compact group and (1). In the second equality disjoint highest weights are orthogonal also after applying Delta; no randomness properties of actual U_N are used. The first is (2008/105+o(1))/N by the preceding theorem. The second, using t=p/N, l=L/N and b(t,l)=max(0,min(l,t)-max(0,l-t)), gives

  (1/N) E_Haar ||grad D_N||² ->
       integral_{1/4}^{7/4} integral_0^1 2t(t+1-l)b(t,l)[w(t)-w(t+1-l)]² dl dt
       = 15517/180.                                                    (5)

The exact rational value is obtained by the same 12 nonzero polynomial subcells (split t at 1/4,1/2,3/4,1,5/4,3/2,7/4 and l at the active lines 0,1,t,2t,t-1/4,t-1/2,t-3/4) as the prior variance calculation, with an additional factor 2t(t+1-l). An exact polynomial-integration replay accompanies this note. Thus reference Dirichlet energy grows as N while the reference variance decays as 1/N. More generally (2),(3) and L² orthogonality give for all s>=0

  exp(-77s/16)||D_N||_{L²(Haar)} <= ||exp[(s/(2N²))Delta] D_N||_{L²(Haar)}
                                 <= exp(-5s/16)||D_N||_{L²(Haar)}.

The reference class-function diffusion scale N^-2 is both upper/lower in this sense even though the desired signed scalar is small; it is not an asserted stochastic evolution or perturbation of the deterministic map.

## 3. Precise deterministic limitation and target

The shell eigenvalue formula diagonalizes the group Laplacian on the entire exact lower signed channel, so heat filtering does not couple hidden numerator seams or other irreducible weights. This enables exact specified regularized directional objectives based on complementary clock product pq. However the sole physical model is U_N=exp(iN tau A_N)M_N at the distinguished algebraic coupling. Its curve in the unitary group is generated by one fixed Hamiltonian, not an isotropic heat process. The Casimir is a sum of second derivatives along a complete orthonormal Lie algebra, not the physical one-direction derivative; applying (3) to the heat-smoothed observable does not supply a bound for its value at U_N, and no heat averaging is authorized or assumed. In particular neither positivity of heat kernels, the shell eigenvalues, nor the reference Dirichlet scale upgrades to an actual deterministic bound on the signed weighted character sum. The target remains D_N(U_N)->0 (canonical scalar, not the entire BGS hierarchy).
