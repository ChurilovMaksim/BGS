# The full physical two-sided switch is one holonomy kernel times its adjoint on a dilation trace

**Exact actual geometric identity, all scalar orders retained; not a claim of unitary quantization of arbitrary foliations.** Work with the actual physical branch, normalized true product coordinates around a rooted d-periodic point X, and original D_d of bd53b09d (4), verified exact source
record/checkpoints/neumann-20270101/turn-0046/gram-author/native_hard_half_jacobian_exchange_and_short_return_gram.md.
For each Hölder real scalar f, its actual switch defect can be expressed in terms of a single d-independent-local corner holonomy function (depending on centered root and its foliation chart, but not separately on the short duration or calendar date). This identifies the nonlinear terminal primitive of cd46/4d36 as an exact scalar kernel product along a dilation, after factoring the short *actual* ground phase, rather than a principal classical trace with unexplained first-order imaginary errors. Proving sufficiently accurate unitarity (with hard apertures and rough true foliation) would solve this local normalization problem, not the remaining unweighted short trace bound automatically.

Define U_f(x,y)=Σ_{j<0}[f(F^j y)−f(F^j x)] along a true common unstable plaque, S_f(x,y)=Σ_{j≥0}[f(F^j y)−f(F^j x)] along a true common stable plaque. Both converge absolutely by genuine contraction (finite lifted chart can be arbitrarily large, with corresponding constants; no global roughness assumption). They are additive along their genuine leaves. Write P_d f(x)=Σ_{j=0}^{d−1}f(F^j x). Reindexing exactly, for same-leaf pairs,
U_f(F^d x,F^d y)=U_f(x,y)+P_df(y)−P_df(x),
S_f(F^d x,F^d y)=S_f(x,y)−P_df(y)+P_df(x).
The same formulas hold modulo the fixed deck because f is a torus function.

At the fixed root X=(0,0), a=(u,0), b=(0,v), z=(u,v). Define the corner function
C_f(u,v)=U_f(b,z)+S_f(a,z)−S_f(X,b)−U_f(X,a).
It vanishes on either axis. By the signed covariance above it is invariant on transported product corners with the proper translated base: shift every point one time step, the four finite differences of f cancel exactly. It is also explicitly the convergent sum over every integer j of f(F^j z)−f(F^j a)−f(F^j b)+f(F^j X); in the past use unstable contraction, in the future stable contraction.

For the literal switch at root period d, write r=R_d(X), p=(u/r,v), q=(u,v/r), F^d p=q in the calibrated fixed lift, a'=(u/r,0), b'=(0,v/r). The actual definition (4) of bd53 is exactly
D_d f(p)=U_f(p,z)+S_f(q,z)−P_df(p).
Apply the unstable covariance along X→a' and the stable covariance along a'→p. Adding yields
P_df(p)−P_df(X)=U_f(X,a)−U_f(X,a')+S_f(a',p)−S_f(a,q).
Use U_f(p,z)=U_f(b,z)−U_f(b,p) and S_f(q,z)=S_f(a,z)−S_f(a,q). All finite short-word differences cancel, proving the exact identity
\[
  D_d f(p)=-P_df(X)+C_f(u,v)-C_f(u/r,v). 	ag{1}
\]
Alternatively use stable X→b and unstable b→p to get the same expression with C_f(u,v/r) instead of C_f(u/r,v); these two corner values agree by exact covariance. For a coboundary f=g−g∘F, both C_f and P_df(X) vanish, independently confirming the exact known D_d coboundary annihilation (past/future order and signs cannot be exchanged).

## Direct physical rotor and dilation kernel

Let ρ be the actual normalized chart density and S_geom(u,v)=∫₀ᵘ∫₀ᵛρ(w,s)ds dw. The actual rectangle phase in cd46 (after y=Nv) is
Φ(u,v)=∫₀ᵘ∫_{v/r}ᵛρ(w,s)ds dw=S_geom(u,v)−S_geom(u/r,v),
by the genuine relation ρ(w,s/r)=ρ(w/r,s). Its amplitude is exactly A(u,v)=√(ρ(u,v)ρ(u/r,v)).

Put f=v_h=Im(logγ_h−logγ_0) with the actual normalization of bd53, ε the fixed physical phase orientation and define the local kernel for genuine real leaf coordinates
K_h(u,v)=√(Nρ(u,v)) exp(i[2πεN S_geom(u,v)+C_{v_h}(u,v)]).
Using (1), the ENTIRE terminal primitive's integrand, including exact all-orders imaginary scalar, satisfies the identity
N A(u,v)e(εNΦ(u,v)) exp(iD_d v_h(p))
= exp(−i P_d v_h(X)) K_h(u,v) conjugate(K_h(u/r,v)).
No correction, separate phase, independent pin or high-order approximation has been discarded. The aperture and branch action prefactor are exactly those of cd46.

Thus after integrating the true y-strip v-domain and full u-interval U, one obtains the kernel of K_h restricted to the true v-domain times its adjoint, evaluated at (u,u/r) and integrated in u, multiplied by the physical short ground scalar phase. This is a fixed-graph (dilation) trace, with the appropriate bounded chart restrictions, not a proof of a globally unitary K_h. The short factor is exactly the first-imaginary part of the unheated quantum ground contribution; the real modulus/vertical residual and tilted equilibrium comparison remain separate.

In an unrestricted model where the full kernel K is an exact unitary transform, formally K K* has kernel δ(u−u'). Its restriction along u'=u/r is a legitimate transverse pullback and the trace over any interval containing 0 is 1/(1−1/r). In the actual bounded CD46 domains no such unitarity was proved: smooth canonical FIO principal amplitude alone does not ensure exact unitarity, and the actual foliation has limited regularity. It is nevertheless the precise identity one would need. A useful finite expression in the *unmarked* kernel (C_f=0) is to straighten p=[S_geom(u,v)−S_geom(u',v)]/(u−u'), with Jacobian the average of ρ over the interval [u',u]. The new amplitude is the geometric mean of the two endpoint densities divided by this average. It equals 1 at u'=u and is invariant under exchanging u,u'; if ρ is C² in u the linear defect in u−u' cancels exactly, giving quadratic order. For actual Zygmund product density the symmetric defect only gains linear order unless further structural cancellation is proved, so a smooth FIO calculus may not be imposed without proof.

The identity suggests deriving an actual unitary holonomy transform or a controlled normalization defect transport by exact Weyl covariance. In any such extension one must retain the true hard faces, real ground/tilted weights, and the actual original root sum. The exact local kernel representation alone establishes neither |Tr U_N^d| bound at d≈2L nor full signed J2/Half/Sine2.
