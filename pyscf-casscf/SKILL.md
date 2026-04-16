---
name: pyscf-casscf
description: Specialized guidance for Multi-Configurational Self-Consistent Field (MCSCF/CASSCF) calculations in PySCF. Use this when setting up active spaces, handling state-averaging, selecting initial guesses (AVAS/sort_mo), or troubleshooting CASSCF convergence.
---

# PySCF CASSCF (Complete Active Space SCF)

CASSCF is a multi-determinant method used for systems where a single Slater determinant (like HF) is insufficient (e.g., bond breaking, transition metals, excited states).

## Core Workflow

A CASSCF calculation always starts from a Mean-Field (HF/DFT) object.

```python
from pyscf import gto, scf, mcscf
mol = gto.M(atom='N 0 0 0; N 0 0 1.1', basis='ccpvdz', spin=0)
mf = scf.RHF(mol).run()

# CASSCF(mean_field_obj, norb, nelecas)
# example: 6 orbitals, 6 electrons
mc = mcscf.CASSCF(mf, 6, 6)
mc.kernel()
```

## Active Space Selection (The Critical Step)

The success of CASSCF depends entirely on the choice of active orbitals.

### 1. Manual Selection (`sort_mo`)
If you know the indices of the orbitals you want in the active space (1-based indices):
```python
# Select orbitals 5, 6, 8, 9 for a (4,4) space
mo = mc.sort_mo([5, 6, 8, 9])
mc.kernel(mo)
```

### 2. Automated Selection (AVAS)
Atomic Valence Active Space (AVAS) is highly recommended for transition metals.
```python
from pyscf.mcscf import avas
ao_labels = ['Fe 3d', 'O 2p']
norb, ne_act, orbs = avas.avas(mf, ao_labels)
mc = mcscf.CASSCF(mf, norb, ne_act)
mc.kernel(orbs)
```

## Excited States (State-Averaging)

To target excited states or ensure balanced description of multiple states:
```python
# Average over 4 states with equal weights
mc = mcscf.CASSCF(mf, 6, 6).state_average_([0.25, 0.25, 0.25, 0.25])
mc.kernel()
```

## Convergence & Troubleshooting

CASSCF often struggles to converge if the initial guess is poor.

- **Check occupancy**: Use `mc.analyze()` after the run to see natural orbital occupancies. If occupancies are 2.0 or 0.0, those orbitals might not belong in the active space.
- **Increase Cycles**: `mc.max_cycle_macro = 100`
- **Second-Order Solver**: PySCF CASSCF uses a second-order solver by default, which is generally robust.
- **Symmetry**: If the system has symmetry, ensure `mol.symmetry = True` to help the solver stay in the correct state.

## Restarts

Always use a chkfile for long runs:
```python
mc.chkfile = 'my_calc.chk'
# To restart:
mc.update_from_chk('my_calc.chk')
mc.kernel()
```

For detailed patterns on specific chemical systems, see [references/active_spaces.md](references/active_spaces.md).
