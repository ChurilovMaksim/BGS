# Uniform scattering factorization of every periodic center return into the actual physical deformed Weyl insertion

**Native scope.** Use the exact scalar-free translated kick and deformed Weyl family of SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a. At ANY periodic center of the linear base L, the full long cocycle return can be factored exactly into the physical center-zero evolution, endpoint leaf transports, and a compact midpoint rectangle. For a balanced integer representative of every periodic center root, the endpoint defect is exponentially small in the period and the midpoint rectangle tends uniformly to the identity at a positive power of n. This yields a uniform polynomially accurate normalized TRACE identity between every true periodic center return and the original physical U_n^m with one exact deformed Weyl insertion at the corresponding homoclinic winding. The period can be linear or arbitrarily long; no long-time semiclassical propagation is assumed. The center periodic roots in this theorem are not identified with the nonlinear physical primitive trajectories, and a normalized average over center roots is not an unmarked physical trace. No J₂ or Sine₂ conclusion is claimed.

## 1. Exact relative leaf transports at arbitrary base centers

Keep U_n(x)=exp(i n tau A_n(Lx)) M_n, U0=U_n(0), L=[[3,-4],[-2,3]], lambda=3+2 sqrt(2). From the finite Fourier symbol and unitary Duhamel we have the exact global bound
||U_n(x)-U_n(y)||≤C tau |x-y|
for ANY real lifts x,y, uniformly n (replace A(x)-A(0) by A(x)-A(y) in the parent proof). The exact ordinary integer deck covariance of that source remains valid. Define P_p(x)=U^(p)(x)=U(L^(p-1)x)...U(x) and Q_p(x)=U^(−p)(x)=U^(p)(L^(−p)x)*.

For x−y∈E^s define
 S_n(x,y)=lim_(p→∞) P_p(y)*P_p(x),
and for x−y∈E^u define
 T_n(x,y)=lim_(p→∞) Q_p(y)*Q_p(x).
Each is a unitary, mapping the input real lift to the second in the common scalar-free matrix gauge. Differences between successive finite products are bounded by C tau |L^p(x-y)| in the stable case, C tau |L^(-p-1)(x-y)| in the unstable case, by left/right unitary multiplication and the global Lipschitz bound. Thus convergence in norm, with tail after p steps ≤C tau lambda^-p |x-y| uniformly the base centers (even when huge). It follows also that ||S_n(x,y)-I||, ||T_n(x,y)-I|| ≤C tau |x-y| on their respective leaf pairs. Composition on a single leaf is exact by canceling the finite middle propagators and taking the limit. Reindexing gives both exact covariances
 S_n(Lx,Ly)U_n(x)=U_n(y)S_n(x,y),
 T_n(Lx,Ly)U_n(x)=U_n(y)T_n(x,y).                       (1)
These hold along ANY integer number of dates by iteration. At second base 0 these reduce to the stable/unstable holonomies S_n(s), T_n(u) of the parent. In particular S_n(s,0),T_n(u,0) are Lipschitz along their real lines, with constant C tau by exact composition and the same small-difference bound; no compact restriction.

## 2. Exact full periodic-center scattering factorization

Let m≥1 and choose any integer z with periodic center real lift x=(L^m−I)^-1 z. Thus L^m x=x+z. Decompose z=s−u, s∈E^s and u∈E^u, and x=x_s+x_u into its two projections, so
 x_s=−s/(1−lambda^-m),
 L^m x_u=−u/(1−lambda^-m),
 |x_u|+|L^m x_s|+|x_s+s|+|L^m x_u+u|≤C lambda^-m |z|.              (2)
These identities follow by solving the two scalar equations with eigenvalues lambda^-1 and lambda, with fixed adapted norm constants. Choose J=floor(m/2); put a=L^J x_s, b=L^J x_u, c=a+b=L^J x, and e=L^m x, e_u=L^m x_u. The exact leaf covariances (1) on the first J dates give
 U^(J)(x)=T_n(c,a)* S_n(a,0)* U0^J S_n(x_s,0) T_n(x,x_s).
On the next m−J dates they give
 U^(m-J)(c)=S_n(e,e_u)* T_n(e_u,0)* U0^(m-J) T_n(b,0) S_n(c,b).
Thus the entire return product is EXACTLY
 U^(m)(x)=S_n(e,e_u)* T_n(e_u,0)* U0^(m-J) W_n(a,b) U0^J S_n(x_s,0) T_n(x,x_s),      (3)
where the compact (when a,b bounded) midpoint rectangle is the unitary
 W_n(a,b)=T_n(b,0) S_n(a+b,b) T_n(a+b,a)* S_n(a,0)*.       (4)
All matrices concern the same exact shifted physical symbol. Equation (3) needs no approximation and is valid for arbitrary winding z, even far from compactness. In particular it retains all four exact line-direction quantum transports, rather than replacing them by an ordinary flat rectangle.

Let V_(n,m)(x)=G_(-z) U^(m)(x), the actual return to the original real lift after the known ordinary deck. In (3) use the Lipschitz leaf bounds and (2) to replace S_n(e,e_u), T_n(x,x_s) by I, S_n(x_s,0) by S_n(-s,0), and T_n(e_u,0) by T_n(-u,0), at total operator norm error ≤C tau lambda^-m |z|. This telescopes products of unitary matrices; the midpoint is left unchanged. Now normalized cyclic trace gives
 tr_n V_(n,m)(x)=tr_n(U0^(m-J) W_n(a,b) U0^J H_n(-z))+O(tau lambda^-m |z|),       (5)
where H_n(-z)=S_n(-s,0) G_(-z) T_n(-u,0)* is exactly the original deformed Weyl operator. This is a true physical long trace insertion bridge, with explicit midpoint rectangle if desired.

## 3. Balanced representatives for EVERY periodic center, and uniform small midpoint

The set of periodic centers of L of period dividing m corresponds exactly to cosets z modulo the lattice (L^m−I)Z², by x=(L^m−I)^-1 z mod Z². Its size is D_m=|det(L^m−I)|. Since L is an integral determinant-one automorphism, the columns of (L^m−I)L^-J are another integer basis of this same lattice. On the stable/unstable eigenlines its multipliers are (lambda^-m−1)lambda^J and (lambda^m−1)lambda^-J, both O(lambda^(m/2)), with constants also for odd m. Choose the integer coset representatives in the half-open fundamental parallelogram of that basis, retaining their exact coordinates. Every coset has one such representative and |z|≤C lambda^(m/2). By (2) and the definition of J both midpoint components a,b then lie in a fixed bounded real ball independently m; endpoints in (5) cost ≤C tau lambda^-m/2, exponentially small on any Heisenberg-clock band. This is a balanced-representative theorem for all periodic centers, not just fixed small z.

For completeness the rectangle (4) tends uniformly to identity over compact a,b with a positive power of n. We prove it by a fixed small logarithmic cutoff in the leaf transports; it is NOT an approximation of the physical m clocks. For any bounded real x, the finite products S_(n,p)(x)=U0^-p P_p(x) and T_(n,p)(x)=U0^p Q_p(x) admit the same principal-symbol estimates as source §3 (8),(9), now without restricting x to a contracting line. Their scalar leading phases are respectively
 s_p(x;y)=exp(i sum_(j=1)^p kappa(L^j x;h^-j y)),
 t_p(x;y)=exp(-i sum_(j=0)^(p-1) kappa(L^-j x;h^j y)),
where kappa(v;y) from that source is real, smooth fixed-order bounded by C|v| and exactly linear in v. The earlier product proof applies to these FINITE p formulas unchanged except for increasing the fixed exponential derivative constant: on bounded x, |L^j x|≤C lambda^|j|, and every fixed-order derivative of the finite sums/phases grows at most exp(C_r p). One-step shifted kick estimate and adjoint Egorov (8),(7) of the source then apply at each step with this bound; product residuals are summed telescopically multiplying the old error by a unitary as in proof of (9). Thus for bounded x,
 ||S_(n,p)(x)-Op_n(s_p(x;·))|| + ||T_(n,p)(x)-Op_n(t_p(x;·))|| ≤ C n^-1 exp(Cp).       (6)
No infinite noncontracting finite-to-symbol limit is assumed. The coefficient C depends only on the chosen bound for x and fixed derivative order.

For bounded x,y with x−y stable, the finite pair holonomy P_p(y)*P_p(x) equals S_(n,p)(y)* S_(n,p)(x) EXACTLY. Its scalar principal symbol is conj(s_p(y))s_p(x)=s_p(x-y) by linearity of the summed real exponent. Thus product estimate (6) in the parent, with derivative growth exp(Cp), and the present (6) give
 ||P_p(y)*P_p(x)−S_(n,p)(x-y)||≤C n^-1 exp(Cp).
Apply the uniform actual stable tail on both sides to obtain
 ||S_n(x,y)-S_n(x-y,0)||≤C[n^-1 exp(Cp)+lambda^-p].        (7)
The unstable finite pair is T_(n,p)(y)*T_(n,p)(x); its scalar t_p has the same linearity, giving the identical estimate for T_n(x,y) relative to T_n(x-y,0) when x−y unstable. These are bounded-base comparisons, not global base independence of quantum holonomies. For the rectangle (4) replace S_n(a+b,b) and T_n(a+b,a) by S_n(a,0), T_n(b,0) using (7). The resulting group commutator T_n(b,0) S_n(a,0) T_n(b,0)* S_n(a,0)* is within the same order of the scalar symbol commutator: truncate both holonomies at p, with exponential tails, and apply (6) plus ordinary smooth product calculus; the unit scalar symbols commute, even before taking the limit. Choosing p=floor(c log n) for a fixed sufficiently small c>0 proves
 ||W_n(a,b)-I||≤C n^-nu,  nu>0,                         (8)
uniform fixed compact a,b. This estimate is only on the auxiliary midpoint box of balanced center roots and is independent of their arbitrarily long period m.

Combining (5),(8) gives the promised **uniform all-periodic-center trace bridge** with balanced representatives:
 sup_(x∈Fix(L^m)) |tr_n V_(n,m)(x)−tr_n(U0^m H_n(-z_x))| ≤ C[n^-nu+tau lambda^-m/2].    (9)
Here each x is specifically represented by the real lift associated with the selected balanced integer z_x, and V includes its ordinary return deck G_(-z_x). Other integer lifts have the explicit projective deck transition phases; no trace-lift scalar is silently discarded. Equation (3) is the corresponding exact matrix formula before using any norm or trace approximation. For two comparable odd levels n,n' with the same center representatives, normalized products of their traced returns obey the same additive bound (both modulus≤1), and normalizing an average over all D_m centers preserves it, even when D_m is exponentially large. It does NOT control the unnormalized sum without this averaging or any independent signed weights with large total variation.

**Actual limitation.** These roots are periodic points of the exact *linear center torus base of the shifted matrix cocycle*, not automatically the actual nonlinear phase-space primitive periodic roots of W6. A full center average is not the fixed center zero value. No relation equating every corrected primitive orbit coefficient or canonical unmatched pair with these returns is proved here. The exact midpoint scattering and full periodic-center trace bridge may inform a later global coherent transport argument, but do not by themselves resolve the same-level unmarked signed Heisenberg-clock J₂.
