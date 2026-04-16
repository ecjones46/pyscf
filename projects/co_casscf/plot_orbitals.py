import numpy as np
import matplotlib.pyplot as plt
from pyscf import gto, scf, mcscf, lib

# 1. Setup and Run (using small basis for speed)
mol = gto.M(atom='C 0 0 0; O 0 0 1.128', basis='6-31g', verbose=0)
mf = scf.RHF(mol).run()
mc = mcscf.CASSCF(mf, 8, 10)
mc.natorb = True
mc.kernel()

mo_occ = mc.mo_occ
mo_coeff = mc.mo_coeff
ncore = mc.ncore
ncas = mc.ncas

# 2. Define a 2D grid in the YZ plane (X=0)
# Molecule is along Z axis.
y = np.linspace(-3, 3, 100)
z = np.linspace(-3, 4, 100)
Y, Z = np.meshgrid(y, z)
X = np.zeros_like(Y)

# Flatten for eval_gto
coords = np.vstack([X.ravel(), Y.ravel(), Z.ravel()]).T

# 3. Evaluate AOs on the grid
ao_values = mol.eval_gto('GTOval', coords)

# 4. Plot Natural Orbitals in the Active Space
active_indices = range(ncore, ncore + ncas)

for i in active_indices:
    # Transform AO to MO on grid
    mo_values = ao_values @ mo_coeff[:, i]
    mo_values = mo_values.reshape(Y.shape)
    
    plt.figure(figsize=(6, 8))
    # Filled contour plot
    cp = plt.contourf(Y, Z, mo_values, levels=20, cmap='RdBu_r')
    plt.colorbar(cp)
    
    # Plot atoms
    plt.scatter([0, 0], [0, 1.128], color='black')
    plt.text(0.1, 0, 'C', color='black', fontsize=12, fontweight='bold')
    plt.text(0.1, 1.128, 'O', color='black', fontsize=12, fontweight='bold')
    
    plt.title(f"CO Natural Orbital {i}\nOccupancy: {mo_occ[i]:.4f}")
    plt.xlabel("Y (Angstrom)")
    plt.ylabel("Z (Angstrom)")
    plt.axis('equal')
    
    plt.savefig(f"co_natorb_{i}.png")
    plt.close()
    print(f"Generated co_natorb_{i}.png")

