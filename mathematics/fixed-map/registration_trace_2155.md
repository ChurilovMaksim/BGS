# BGS-TRACE-2155: Actual coherent charge Schmidt budget, flat Fourier masks and all-superposition pieces

Near-full structural charge resolution with prescribed localized cells, quantitative uniform Schmidt bounds for every vector inside retained pieces, not across unrelated cells.

## Proof and dependencies

The actual coherent sector comes from TRACE2150 and its quantitative localization from TRACE2154. The Fourier-mask construction is explicit. For simultaneous control on selected pieces, the proof invokes only the spherical Lipschitz concentration about the mean in Hayden–Leung–Winter (2006), Lemma III.1(1). The support choices, threadwise budget, and transfer back to the physical blocks are separate steps.

- [native_coherent_charge_schmidt_budget.md](native_coherent_charge_schmidt_budget.md) (SHA256 50164b27d436b27da671fce77e302e6ffb74428f78b4d93da85367f9702cec0b)
- [native_coherent_charge_explicit_flat_fourier_masks.md](native_coherent_charge_explicit_flat_fourier_masks.md) (SHA256 b5199c35202d536d5f73f02e4aeaa787dd8737a4c040aea79b58d06c6bfdfdba)
- [native_coherent_charge_all_superposition_subspaces.md](native_coherent_charge_all_superposition_subspaces.md) (SHA256 07408e1e353986291a769ac857ab63fb76dbfcb6c40dfc7e487d4a8f6417e87a)

Finite checks do not formalize the analytical proof or imply full BGS.
