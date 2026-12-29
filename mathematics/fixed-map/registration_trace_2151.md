# BGS-TRACE-2151: Actual entangled charge one-leg readout and arbitrary fixed-detector postmeasurement uncertainty

One-leg local readout and tracial mixed ensemble postmeasurement tasks, no claim of simultaneous Bell readout.

## Proof and dependencies

The arbitrary-POVM two-way floor used directly is the original e47738cc of TRACE2136 (from TRACE2135); TRACE2140 gives its volume comparison. The actual entangled source is the recovered structural block of TRACE2150. The independent fixed apparatus measures only one leg; a referee who learns the winding afterwards may decode using that classical information.

- [native_entangled_charge_local_readout.md](native_entangled_charge_local_readout.md) (SHA256 62a15125621bf740c6d21b4e4c674d952d0a1094e4d114dbffb6c16e0ce045ce)
- [native_postmeasurement_information_uncertainty.md](native_postmeasurement_information_uncertainty.md) (SHA256 deaa6b05a04f7e67aedb4c42426cc05e65a8b5c559d6f183f62a277619a1c1a5)
- [native_mixed_encodings_postmeasurement_transfer.md](native_mixed_encodings_postmeasurement_transfer.md) (SHA256 24fe0fb1ad1442984febd3c279631a103ef109a4db5ac6b86f53e7ac5f38747d)

Finite checks do not formalize the analytical proof or imply full BGS.
