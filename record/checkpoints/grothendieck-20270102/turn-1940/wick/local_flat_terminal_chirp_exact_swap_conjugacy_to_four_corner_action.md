# Exact flat raw terminal-chirp conjugacy: quantum swap becomes the full four-corner physical action

**Structural local companion to 0cc3268a and Half 69c2c70e, pair local_half_action_gauge.** In the flat **integral** stable/unstable reference only, on every odd finite N, the actual ordinary terminal leading chirp with exact raw parity conversion conjugates the quantum left/right swap on two-copy midpoint symbols to a literal local rectangle phase times stable/unstable-coordinate exchange. Its half-action multiplication is then exactly the gauge conjugating this exchange to its positive permutation. This identifies a precise intertwining formula missing from the raw half-shear calculation: the correct full phase arises from conjugating a quantum swap by the terminal chirp, not from applying a swap blindly to the physical scalar mark. No global nonlinear/irrational chart transfer, selected history error, or scalar cubic orientation proof follows from the flat formula.

## 1. Exact relative symbol coordinates and ordinary-to-raw chirp sign

Use raw finite midpoint convention on Z_N, N odd,

    K_f(j,k)=N^-1 Σ_p f((j+k)/2,p) e_N((j−k)p),
    e_N(t)=exp(2πit/N).

All fractions in finite grid coordinates use modular inverses. On H⊗H implement the exact invertible position permutation

    q_c=(q1+q2)/2,  q_r=q2−q1,
    p_c=p1+p2,     p_r=(p2−p1)/2.

The dual momentum transformation follows directly from raw midpoint Fourier kernel after changing the position indices. This preserves the raw two-copy symbol exactly under the unitary position permutation. Quantum Swap interchanges q1,q2 and therefore is identity on center position and parity P on relative position (q_r→−q_r).

At the flat reference K0=[[0,−1/2],[-1/2,0]] the leading actual ordinary terminal multiplier exp(−π i k^T K0 k/N) of Half c089dbcc is exp(π i a b/N) using *integer representatives*. Raw/ordinary relation W_(a,b)=(−1)^{ab} T_(a,b) means the ordinary coefficient of a raw symbol mode is (−1)^{ab} times its raw Fourier coefficient. Thus the product in the terminal readout, with the torus character kept at the raw grid point, is exactly

    (−1)^{ab} exp(π i ab/N)=e_N(2^-1 ab).

This is the actual modular half multiplier, including the prescribed parity; it is not obtained by silently equating integer and modular midpoints. Exchange of the physical Fourier index ordering a,b does not change this product. In two copies the Fourier labels in center-relative variables satisfy

    a_c=a1+a2,   a_r=(a2−a1)/2,
    b_c=(b1+b2)/2, b_r=b2−b1,
    a1 b1+a2 b2=a_c b_c+a_r b_r.

Hence the product of the two flat terminal multipliers factors exactly into commuting center and relative chirp transforms, and only the relative one matters for conjugating Swap.

Let D on relative raw symbols have Fourier multiplier e_N(ab/2). Elementary finite orthogonality in a (or b) gives the exact kernel and inverse

    D f(q,p)=N^-1 Σ_(x,y) e_N(−2(q−x)(p−y)) f(x,y),
    D^-1 f(q,p)=N^-1 Σ_(x,y) e_N(+2(q−x)(p−y)) f(x,y).

D is unitary on the raw symbol ℓ² with normalized counting measure, since its Fourier eigenvalues have modulus one.

## 2. Raw parity right/left actions and exact intertwining

Right multiplication of matrix K_f by parity uses K_f(j,−k). Apply the inverse midpoint Fourier transform at fixed output symbol center q, take j=q+d/2,k=q−d/2, and set x=d/2. This gives on relative symbols

    R_R f(q,p)=N^-1 Σ_(x,y) e_N(2(q y−x p)) f(x,y).

Left parity multiplication uses K_f(−j,k) and gives the opposite kernel

    R_L f(q,p)=N^-1 Σ_(x,y) e_N(−2(q y−x p)) f(x,y).

Both are exact self-adjoint involutions as right/left multiplication by the Hermitian parity matrix. They act here only on relative variables, leaving center variables untouched.

The finite matrix product R_R D^-1 has kernel, from input (u,v) to output (q,p),

    N^-2 Σ_(x,y) e_N[2(qy−xp)+2(x−u)(y−v)]
      =N^-1 e_N(2qp+2qv−2up).

Indeed sum x to force y=p+v. Composing with D on the left gives

    (D R_R D^-1)((q,p),(u,v))
      =N^-2 Σ_(x,y) e_N[−2(q−x)(p−y)+2xy+2xv−2uy]
      =N^-2 Σ_(x,y) e_N[−2qp+2(q−u)y+2(p+v)x]
      =e_N(−2qp) 1_(u=q,v=−p).

Every step uses exact finite orthogonality and invertibility of 2; no prime or 3-invertibility assumption. Thus

    D R_R D^-1 f(q,p)=e_N(−2qp) f(q,−p).                       (1)

Likewise R_L D^-1 has kernel N^-1 e_N(2qp+2up−2qv); D on the left then forces u=−q,v=p, yielding

    D R_L D^-1 f(q,p)=e_N(−2qp) f(−q,p).                       (2)

The dual choice of chirp sign conjugates both phases with the corresponding exchange of relative orientation; (1),(2) fix the sign convention explicitly used here.

## 3. Exact half-action gauge matches the flat physical involution

In these relative canonical coordinates the flat oriented rectangle is 2 q_r p_r, in physical grid units corresponding to e_N(−2 q_r p_r) for the full inverse seam phase under the adopted orientation. Exchanging only the stable labels is (q_r,p_r)→(q_r,−p_r); exchanging only unstable labels is (q_r,p_r)→(−q_r,p_r). Both reverse the rectangle sign and have Jacobian modulus one. Thus (1),(2) are precisely the flat full-action four-corner involutions, not a phase-averaged replacement, after the correct leading terminal chirp transformation.

For χ(q,p)=e_N(−qp), let T_R,T_L be the respective plain relative-coordinate reflections. Since χ(q,p)/χ(q,−p)=χ(q,p)/χ(−q,p)=e_N(−2qp), identities (1),(2) equally read

    D R_R D^-1=M_χ T_R M_χ^-1,
    D R_L D^-1=M_χ T_L M_χ^-1.

This explains exactly why the half-action multiplier is the missing positive-frame gauge in the flat reference. Any T_R-commuting frame P0 transported by M_χ becomes R_R-conjugate-commuting under D; likewise left. Conversely omitting D would identify a nonlocal symplectic Fourier involution as a pointwise rectangle exchange, which is incorrect.

## 4. Correct scope and actual task remaining

The raw finite identity uses a **flat integral polarization**; the actual stable frame of the physical BGS map is generally irrational and variable, with actual area density ρ and nonlinear feedback. The physical terminal chirp has the true K(x) and finite corrections, and is known to obey exact cotangent covariance, but does not define the above raw modular multiplier in a variable frame without a local canonical Fourier integral transform and alias control. Even on Planck width one must retain actual corrected two-terminal ratio and proper chronological histories as in Half's two-cut factorization and Pair926c. At broad inverse-iterlog contact scale the phase gradients are of size Nr, and fixed Planck expansion cannot be applied globally. Further the complete framed cross law of 0cc3268a cannot be substituted for the original independent source-target scalar product: it inserts a complete Parseval contraction, not the scalar exceptional identity mark. The new exact bridge identifies the proper LOCAL operator conjugation (including the ordinary/raw parity sign), and supplies a target for a physical nonlinear chart FIO. No actual scalar K-multiplier recovery across the full native contact family, stationarity, J₂/Sine₂, or scalar skew cancellation is asserted here.
