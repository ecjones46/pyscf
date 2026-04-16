from pyscf import gto, scf, mcscf, tools
import numpy as np
import os

# 1. Setup and Run
mol = gto.M(atom='C 0 0 0; O 0 0 1.128', basis='6-31g', verbose=4)
mf = scf.RHF(mol).run()

# CASSCF(10, 8) - 10 electrons in 8 orbitals
mc = mcscf.CASSCF(mf, 8, 10)
mc.natorb = True  # This ensures mc.mo_coeff are natural orbitals after run
mc.kernel()

# 2. Get Natural Orbitals and Occupancies
mo_occ = mc.mo_occ
mo_coeff = mc.mo_coeff

print("\nNatural Orbital Occupancies (Active + Inactive):")
for i, occ in enumerate(mo_occ):
    print(f"Orbital {i}: {occ:.4f}")

# 3. Export to Cube files for visualization
# We'll export the orbitals in the active space (and some around it)
ncore = mc.ncore
ncas = mc.ncas
print(f"\nCore: {ncore}, Active: {ncas}")

# Active space indices in mo_coeff
active_indices = range(ncore, ncore + ncas)

for i in active_indices:
    filename = f'co_natorb_{i}.cube'
    print(f"Generating {filename} for active orbital {i} (occ={mo_occ[i]:.4f})")
    tools.cubegen.orbital(mol, filename, mo_coeff[:,i])

# Also export HOMO-1, HOMO, LUMO from the natural orbitals
# CO has 14 electrons. RHF HOMO is index 6 (7th orbital).
# In CASSCF(10,8), core is 2 orbitals (4 electrons), active is 8 orbitals (10 electrons).
# Total 14 electrons.
# Inactive (core) orbitals: 0, 1 (Occupancy 2.0)
# Active orbitals: 2, 3, 4, 5, 6, 7, 8, 9
# External orbitals: 10, ...
