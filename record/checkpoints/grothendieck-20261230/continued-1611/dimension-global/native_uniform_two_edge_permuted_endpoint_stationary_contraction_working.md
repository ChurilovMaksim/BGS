# Uniform actual two-edge contraction at arbitrary endpoint assignments (working proof)

2026-12-30. **Native literal scope.** Let U=U_N=e^{iNτ A_N}M_N, τ=10^-80, for every sufficiently large odd N, in the original physical position basis. For every function π: Z/N→Z/N, not necessarily injective, define

 B^π_{i,v}=U_{i,v}U_{v,π(i)}.

There exist fixed constants C,c>0, depending on the literal map but independent of N,π, such that

                  sup_π ||B^π||_{2→2} ≤ C N^{-c}.                 (1)

The same holds for any submatrix (orthogonal row/column compression). This is an unconjugated two-edge product, and does not assert an analogous bound with conjugation of one edge: the latter would be false with certain identical path choices. In particular (1) strengthens the reviewed single matching π(i)=i (U○U^t) contraction to arbitrary chosen endpoint assignments, and is a one-step stationary cancellation, not a phase-averaged or marked dynamical spectrum. It supplies no value for the complete two-hole sector or J2.

## 1. Exact phase geometry and uniform separation, including all deck aliases

Use `mathematics/fixed-map/four_branch_parametrix.md`, SHA c696ebd39a52ca83205800a41fc30a9d570ebd3ed5dc96069f212948275600d7, §§1–5. Its eventual actual matrix expansion has U_N(x,y) equal to N^-1/2 times four oscillatory branches e(NS_r(x,y)) times uniformly smooth bounded amplitudes and a common unit scalar, with entrywise error O(N^-3/2). Here e(u)=exp(2πiu), r∈{0,1,2,3},

 S_r^0(x,y)=−(3x²−2x(y+r)+3(y+r)²)/8,
 S_r=S_r^0+G_r,
 G_r=τ g(x,(y+r−3x)/4)/(2π)+R_r,  ||R_r||_{C²}≤(10^50/2)τ².

The ordinary physical symbol g is that of `fixed_map_path_model.md`, SHA d5365063f0967dabcac741a93c6f411d6402c913074944e1f9e383b2b5149b08; its p-dependent part is a(x)cos(2πp−α), a(x)=r(x+1/2)/100, with coefficient a_8=−1/400. No shift is lost. For higher derivatives and real analyticity the fixed-strip phase construction is independently available in `exact_amplitude.md`, SHA 491b18729aca4a2d36fd26463fe8c573d67883abcc515e70a3ddb057f7cd6db8, §2, time parameter τ/(2π). The phase perturbations on compact charts have analyticity in z on a common nonzero strip, with uniform spatial derivatives of all fixed orders. No analyticity in a complex Planck parameter is used.

For the product of two matrix entries on a row with x=i/N,y=π(i)/N, branch pair r,s, internal variable z=v/N, put

 Φ_{r,s}(x,y;z)=S_r(x,z)+S_s(z,y).

Its bare z-dependent polynomial is exactly −3z²/4+(x+y+s−3r)z/4. Put X=x−3r mod4, Y=y+s mod4. The phase perturbation becomes G_1(X,z)+G_2(Y,z), smooth analytic on both real 4-tori. Here is why the branch seams glue: S_r(x+1,y)−S_{r−3}(x,y)=−2r−2y+3 and S_{r+4}−S_r=x−3y−3r−6, both the original bare affine differences, so the perturbations coincide there. Also S_r(x,y+1)=S_{r+1}(x,y) exactly. Thus the x=1 edge in the first factor switches r to r−3 and preserves X mod4; the y=1 edge of the second factor switches s to s+1 and preserves Y. Both perturbations are 4-periodic in internal z (iterate these identities), including derivatives. Changing a lift of X or Y by 4 changes the z-linear bare coefficient by an integer, immaterial on the finite N-grid. Constants independent of z are also immaterial to row-Gram absolute estimates. The quantity that remains is a real analytic function in internal z with periodic perturbation and a known affine bare slope.

Let H(X,Y) be the Fourier coefficient at frequency ν=35/4 of ∂_z(G_1+G_2) over a period of length 4, with negative Fourier exponent. The first branch derivative at τ=0 has only frequencies 0, ±1/4 before z differentiation. The second branch τ-linear source g(z,(Y−3z)/4)/(2π) has the unique +35/4 frequency from k=8 in a(z) times the negative p exponential. Since a_8=−1/400, differentiating gives

 H(X,Y)=τ h_0 e(−Y/4)+E(X,Y),   h_0=−i(35/4)e^{iα}/800,
                       ||E||_{C¹}≤10^51 τ².                     (2)

This deliberately enlarged constant follows from the uniform C² Taylor remainder and normalized Fourier averaging (one z derivative, at most one endpoint derivative), on the glued charts. In particular |h_0|=35/3200, and fixed τ makes the error Lipschitz constant far smaller than τ|h_0|. No other term has this frequency: the q-only terms have integer frequencies, and the other p-exponential would require Fourier label 9.5 instead of 8. This isolates an independent endpoint phase from the known linear slope.

For two row parameters θ=(X,Y),θ'=(X',Y') on (R/4Z)^2 write δ_X,δ_Y for circular distances of lengths in [0,2], δ=δ_X+δ_Y, and d for the circular distance of X+Y and X'+Y'. Choose shortest endpoint difference lifts ΔX,ΔY. After removing an irrelevant constant and integer-linear sampling alias, their phase difference is

 f(z)=(ΔX+ΔY)z/4 + [G_1(X,z)−G_1(X',z)] + [G_2(Y,z)−G_2(Y',z)].

The mean of f' over period 4 is (ΔX+ΔY)/4. For every integer ℓ, the absolute mean of f'−ℓ is at least d/4. If d≥δ/4 this gives δ/16. Otherwise δ_Y≥(δ−d)/2>3δ/8 by the triangle inequality. The coefficient (2) differs by leading magnitude at least τ|h_0|δ_Y (since 2|sin(π δ_Y/4)|≥δ_Y), minus 10^51τ²δ. Subtraction of integer ℓ from derivative affects only frequency zero. Hence for all δ>0 and all integer ℓ,

                 ||f'−ℓ||_{L∞(0,4)} ≥ c_τ δ.                  (3)

This is strictly positive and quantitative in the endpoint separation; both bare aliases and nonlinear compensation are included. In particular it excludes exact nonconstant-phase collisions between different physical x, regardless of y,y', r,r',s,s'. Note δ≥dist_T(x,x'), since X≡x modulo ordinary integer periods.

## 2. Uniform finite type and lattice row-Gram bound

For relevant aliases |ℓ|≤δ/2, divide f(z)−ℓ z by δ. Modulo its constant term, these functions and all fixed z derivatives form a compact analytic family on a common z-neighborhood of [0,4]. For δ bounded below this is direct compactness of the endpoint tori and finite integer aliases. As δ→0, such an alias is zero, and along a subsequence the normalized shortest differences converge in direction (|ΔX|+|ΔY|)/δ=1; the normalized phase differences converge to the corresponding linear endpoint derivative of the same analytic perturbations plus the linear bare slope. Uniform mixed derivatives and integration along short geodesics justify this in every fixed derivative order, and in a common smaller holomorphic strip in z. By (3), every limit has derivative nonzero somewhere on [0,4]. Therefore its derivative cannot vanish to infinite order at any z by the analytic identity theorem. Compactness in this family times [0,1] gives a fixed finite K and c>0 such that at every z, some derivative of order 1,...,K of every normalized phase has magnitude ≥c. Uniform derivative bounds one order higher let us choose a fixed fine mesh of intervals on which the derivative chosen at the midpoint stays ≥c/2 with its sign. This yields a uniformly bounded number of intervals, without a parameter-dependent count. If |ℓ|>δ/2, the bare slope bound |ΔX+ΔY|/4≤δ/4 and the tiny perturbative derivative O(τδ) instead give directly |f'−ℓ|≥|ℓ|/3, and second derivative O(δ). This latter estimate also treats the infinitely many Poisson aliases.

Expand a row of B^π into its sixteen branches. For each pair of branches of two rows, the row-Gram entry is N^-2 times a scalar phase and a sum over z=v/N of a uniformly smooth bounded amplitude times e(N f(z)). Take a smooth cutoff at the two ends of [0,1], equal one away from widths O(N^-ε), with fixed ε∈(0,1/4); the removed terms cost O(N^-1−ε). The cutoff amplitude has bounded sup and first-derivative L¹, and second-derivative L¹ ≤C N^{2ε}. By Poisson summation of its smooth compactly supported extension,

 Σ_{v=0}^{N−1} a(v/N)χ_N(v/N)e(N f(v/N))
  = N Σ_{ℓ∈Z} ∫ a(z)χ_N(z)e(N[f(z)−ℓ z]) dz.

For |ℓ|≤δ/2 there are uniformly finitely many aliases. On the fixed finite-type intervals, ordinary van der Corput of order j≥2 gives C(Nδ)^−1/j (with bounded cutoff amplitude sup and variation). If j=1, use integration by parts with derivative lower bound cδ and second derivative O(δ), yielding C(Nδ)^−1. For Nδ≥1 the combined bound is C(Nδ)^−1/K. For |ℓ|>δ/2 use two integrations by parts: all denominators ≥|ℓ|/3, |ℓ|≥1, phase higher derivatives uniformly bounded (indeed O(δ)), giving integral ≤C N^-2+2ε/ℓ². Summing these convergent alias bounds produces O(N^-3+2ε) after multiplying by N and N^-2. This deals with the discrete sampling, not just continuous stationary phase.

Thus whenever physical row distance dist_T(x,x')≥N^-ε, the row-Gram entry of the branch-approximated B has magnitude at most

 C N^-1[(Nδ)^−1/K + N^-ε + N^-2+2ε]
 ≤ C N^-1−η,   η=min(ε,(1−ε)/K)>0.

For closer rows the flat entry bound gives C/N, and there are at most O(N^{1−ε}) such rows for each fixed x, independently of π because the first endpoint grid is distinct. Ordinary Schur on both rows and columns therefore bounds the positive row Gram operator by C(N^-ε+N^-η). The B matrix representation error from the four-branch U approximation is O(N^-2) entrywise (multiply O(N^-3/2) error by O(N^-1/2) flat entry), hence O(N^-1) in operator norm. Taking square roots and adding that error proves (1). All endpoint assignments and branch choices are uniform. No numerical eigenangle approximation, independence, or growing-time Egorov estimate is involved.

## 3. Injective many-vertex contraction and the gap to the full graph sum

An immediate actual signed application: let x_i be L distinct predecessor labels, y_i arbitrary successor labels, and J an available set of labels with |J|≥L. Then the sum over injective assignments of intermediate labels v_i∈J of ∏_{i=1}^L U_{x_i,v_i} U_{v_i,y_i} has modulus ≤C^L N^{-cL} sqrt(binom(|J|,L)). Indeed each selected set of L columns produces the permanent of the L×L submatrix of B; this is the exact matrix element of its L-th symmetric tensor power between the two normalized distinct-occupation vectors. Sum over column subsets into their orthonormal vector sum, whose norm is sqrt(binom(|J|,L)), and apply (1) to the rectangular compression. If |J|=L the square-root cost is one. This argument retains full complex phases and enforces injectivity, and is not an absolute permanent bound. It can apply after fixing the support of a physical edge component and the labels of all nonselected vertices (the completing principal compression then depends only on fixed support).

For a connected Eulerian graph on k vertices and m≤(2−η)k edges, let l be the number of degree-one vertices, where degree is outdegree (equal indegree). Then l≥2k−m≥ηk. If h=k−l is the number of other vertices, their total excess above degree two is m−k−h≤l−ηk. For fixed D large enough depending on η, the sum of degrees of vertices of degree>D is at most (1+2/(D−2))(l−ηk)≤l−ηk/2. Thus at least ηk/2 degree-one vertices have predecessors of degree≤D. Choose one per predecessor, then an independent subset in their degree-one path/cycle adjacency graph; greedy loss at most three. A positive fixed fraction c_η k of vertices can be selected with distinct predecessors and no mutual adjacency. Fixing other labels leaves precisely the injective sum above. The gain N^{-c L} on this signed partial amplitude is real and uniform, but the count of arbitrary labeled giant Eulerian graph types and their residual flat factors can exceed it. In particular no full giant-component or entire weighted two-hole sum estimate follows from this component contraction. Do not equate complete physical basis graph classes with W6 primitive-multiplicity classes.

**Prior and boundary.** TRACE027's unconjugated B=U○U^t decay is already known; arbitrary endpoint assignments require the additional two-endpoint phase separation (2)–(3), not its reversed-path estimate. Standard Poisson summation and van der Corput are used as explicit quantitative lattice tools. The proof of (1) is analytic and no finite simulation can resolve its literal enormous dimension startup. Only elementary finite coefficient/sign, alias and permanent identities are suitable for separate replay. Neither unmeasured BGS nor J2 is settled.
