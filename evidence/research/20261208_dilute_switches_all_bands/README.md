# Dilute switch count across macroscopic clock bands

The [maintained proof](../../../mathematics/fixed-map/physical_dilute_switches_all_bands_20261208.md) builds a signed exponential split in one common no-shadow class, even before the Heisenberg time. The proof does not evaluate the net signed exterior or the microscopic pair law.

Run from repository root:

    python3 computations/verification/physical_dilute_switches_all_bands_replay.py

The exact finite replay verifies 8, 640, and 280 distinct orders in three test layouts and 2,128 cut-and-join steps, also checking equal gap placement by names and the incoming edge obstruction. Independent larger enumerations additionally checked 318,948 insertion choices. These finite checks are not a spectral proof or a Lean certificate.
