# Entire-phase-residue spin echo and finite literal returns

[BGS-TRACE-820 proof](../../../mathematics/fixed-map/physical_native_41_full_residue_spin_echo.md) · [exact replay receipt](receipt.json)

The eight selected original two-spatial-port flat components extend to full nonzero phase residues, including all earlier prefix crossings inside those components and all onsite insertions. An exact two-port Zak spin echo gives explicit signed second and fourth Taylor coefficients and a uniform weak-angle bound. At fixed literal tau for even n from 2 through 32 and 1 <= k <= 16, both native amplitude classes have real return strictly below their bare value. At n=32, k=13, the selected union normalized deficit lies in a rigorously bounded complex disk of radius below 3.2040e-13 centered approximately 4.2635419376106586e-8. At odd k the entire-residue echo has order at least 41^2 at perfect swap in the stay amplitude. No infinite fixed-angle recurrence, complete trace, form factor, or BGS limit is proved.

Five independent replay fixtures check the Zak maps and closures, exact finite Hadamard overlaps, signed quartic, 512 rational disks and the perfect-swap angular-order guard. The finite verifiers ran in ordinary Python and with -OO; paired stdout was byte-identical. The asymptotic signed estimates are analytic, not fitted to finite data.
