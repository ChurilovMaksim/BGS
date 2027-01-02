# Fixed-origin high-rank two-port logdet response detecting mixed local cubic before any angular cutoff

This exact identity strengthens 2d00cb6a and Wick5053821b/62d6 by eliminating Fourier clock balance from the detector. It can be applied pointwise at the common origin, then multiplied by any BH good-event cutoff, without an invalid re-use of full-origin Fourier identities. It does not supply the actual signed response bound.

Let U be the fixed literal unitary, |z|,|w|<1. Set B_z=zU(I−zU)^−1, p_z=Tr B_z, p_w=Tr B_w. For positive pulse Q and t=−ε+iφ define the branch analytic at t=0 of

    L_Q(z;t)=−log det(I−z e^{tQ}U).

Passivity for ε≥0 is physical, but only the local analytic derivatives are needed. Jacobi's determinant identity and resolvent differentiation give

    L'_Q(z;0)=Tr(Q B_z),
    L''_Q(z;0)=Tr(Q² B_z)+Tr(Q B_z Q B_z).                 (1)

Indeed with R_t=(I−z e^{tQ}U)^−1, derivative of z e^{tQ}U is Q z e^{tQ}U; differentiate the log determinant twice, then at t=0 use cyclicity and the commutation of U with its resolvent. For the real mixed response target fixed independently of Q, define

    D_{z,w}(Q)=∂ε∂φ [2 Re(L_Q(z;−ε+iφ) overline(p_w))]_(0,0)
               = 2 Im(L''_Q(z;0) overline(p_w)).          (2)

This is exact at every angular origin; no common-origin averaging or spectral simplicity occurs in (1)–(2).

## Exact two-port contrast and subtraction

Use the physical high-rank aperture P=VV*, actual independent Weyl translates V_c,V_d and the four phases α as in2d00cb6a, with Q_α=(V_c+e^{iα}V_d)(V_c+e^{iα}V_d)*. Write r1=TrP and r2=Tr(P²)>0. Their exact tensor contrast is 2/N²(r1² I+r2 Swap). Pair with (B_z⊗B_z)Swap for the second term of (1) and (I⊗B_z)Swap for the first term. Thus

    E[D_{z,w}(Q_α)−D_{z,w}(P_c)−D_{z,w}(P_d)]
      = (4/N²) Im{[r2 p_z² + r1² Tr(B_z²) + (r1²+N r2)p_z] overline(p_w)}.  (3)

For fixed actual normalized Herglotz coordinate m_z=N^-1 p_z, subtract the explicitly recorded single-cycle terms in (3) and divide by 4N r2. The result is EXACTLY Im(m_z² overline(m_w)). The corresponding real mixed cubic is obtained by the same pulse derivative of 2 Im(L_Q overline(p_w)), with the appropriate minus sign from −i. Distinct input heights in the two positive factors can be obtained by polarization of (1) as an analytic resolvent product difference quotient, or by separate operator probe functions; no such cross-height identity is asserted unless authenticated. At equal input height, arbitrary independent opposite target height w is already exact.

In particular choose z=e^{-s/N}e^{-iΘ}, w=e^{-t/N}e^{-iΘ} (or any actual prescribed local heights and common origin). Formula (3) holds pointwise Θ on the actual deterministic spectrum. Multiply by ANY bounded measurable common-origin good-event indicator/function before integration. Unlike the balanced split coefficient representation, this is a finite-dimensional trace derivative identity at the chosen origin, so the cutoff does not invalidate it or impose false Fourier orthogonality. This directly detects the appropriate mixed local field, subject to the centering/scaling convention of the maintained BH criterion. If the criterion uses a shifted Herglotz field, the explicit lower-degree polynomial corrections can be expanded exactly; no silent centering is used.

## Limitation of positivity and aperture QE

If Q is broad, time-averaged aperture QE controls diagonal positive parts but the scalar detector specifically arises from the coherent cross X=V_cV_d*. Its expected squared matrix elements are of order r2/N², exactly the scale of the signal; replacing it by its mean or estimating its norm as a scalar loses the desired orientation. At a compact good event, ||B_z||HS=O(N) and |p_w|=O(N), so an ordinary small op-norm bound on Q or a simple Cauchy estimate controls an unsigned quadratic insertion only at the much larger scale unless additional microscopic signed correlations are used. Thus this exact fixed-origin criterion does not itself follow from an HS or commuting positive-frame bound. The actual signed loss–phase response after the prescribed self-cycle subtraction and cutoff remains the new necessary dynamical estimate. No exceptional scalar or BGS universality is claimed.
