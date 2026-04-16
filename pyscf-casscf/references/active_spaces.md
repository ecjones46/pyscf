# Common Active Space Patterns

## Organic pi-systems (Polyenes, Aromatics)

Include all pi and pi* orbitals.
- **Butadiene**: (4,4) - 4 pi-electrons in 4 pi-orbitals.
- **Benzene**: (6,6) - 6 pi-electrons in 6 pi-orbitals.
- **Hexamethylbenzene**: (6,6) is usually sufficient if only the aromatic core is of interest.

## Bond Breaking (Diatomics)

Include all valence orbitals involved in the bond.
- **N2**: (6,6) - Including the 3 bonding and 3 anti-bonding sigma and pi orbitals.
- **F2**: (2,2) - The sigma and sigma* orbitals.

## Transition Metals (First Row)

Critical to include the 3d shell. Often requires the "Double d-shell" (3d + 4d) for high accuracy, though this can be expensive.
- **Fe(II) / Fe(III)**: Start with (5,5) for high-spin systems, or use AVAS with `ao_labels = ['Fe 3d']`.
- **Heme/Iron-Sulfur Clusters**: (10,10) or larger often needed. Consider `dmrgscf` (another module) if the space exceeds (14,14).

## Identifying Bad Active Spaces

Run `mc.analyze()` and inspect Natural Orbital occupancies (n):
- If $n \approx 2.0$ or $n \approx 0.0$ for several orbitals: These orbitals are not contributing much to the multi-reference character and could potentially be moved to the inactive/virtual space.
- If several states have almost identical energies (near-degeneracy) but some are missing from your `state_average`, the solver may be unstable.
