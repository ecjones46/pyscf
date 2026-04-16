# PySCF: Python-based Simulations of Chemistry Framework

PySCF is an open-source library for quantum chemistry simulations, written primarily in Python with performance-critical sections implemented in C. It provides a platform for quantum chemistry method development and application.

## Project Overview

- **Purpose**: A comprehensive framework for simulations of chemistry, including Mean-Field (HF, DFT), Post-HF (MP2, CC, CI, MCSCF), and Periodic Boundary Condition (PBC) methods.
- **Core Technologies**:
  - **Python**: Main interface and high-level logic.
  - **C/C++**: Used for performance-critical integral evaluations and numerical routines (located in `pyscf/lib`).
  - **CMake**: Build system for the C extensions.
  - **NumPy/SciPy/h5py**: Fundamental numerical and data storage dependencies.
- **Architecture**:
  - `pyscf/gto`: Gaussian Type Orbitals, molecule and crystal geometry/basis definitions.
  - `pyscf/scf`: Hartree-Fock and general mean-field methods.
  - `pyscf/dft`: Density Functional Theory.
  - `pyscf/mcscf`: Multi-configurational self-consistent field methods.
  - `pyscf/cc`: Coupled cluster methods.
  - `pyscf/fci`: Full configuration interaction.
  - `pyscf/tdscf`: Time-dependent HF and DFT.
  - `pyscf/mp`: Møller-Plesset perturbation theory.
  - `pyscf/pbc`: Periodic boundary condition calculations for crystals.
  - `pyscf/ao2mo`: Integral transformations.
  - `pyscf/lib`: C extensions and low-level numerical libraries.

## Specialized Agents & Skills

PySCF includes specialized skills to assist with complex tasks:
- **`pyscf-casscf`**: Specialized guidance for MCSCF/CASSCF calculations, active space selection, and convergence troubleshooting.

## Building and Running

### Installation

- **From Source**:
  Building requires a C compiler and CMake.
  ```bash
  pip install .
  ```
  Or to build C extensions manually:
  ```bash
  cd pyscf/lib
  mkdir build
  cd build
  cmake ..
  make
  ```

- **Extensions**:
  PySCF uses a plugin system. Extensions like `pyscf-forge` or `pyscf-properties` can be installed via pip:
  ```bash
  pip install pyscf[all]
  ```

### Running Tests

PySCF uses `pytest` for testing.
- **Run all tests**:
  ```bash
  pytest pyscf/
  ```
- **Recommended settings for development** (from `.github/workflows/run_tests.sh`):
  ```bash
  export OMP_NUM_THREADS=4
  export PYTHONPATH=$(pwd):$PYTHONPATH
  ulimit -s 20000
  pytest pyscf/ -s -c pytest.ini
  ```

## Reference Material & Documentation

- **Examples**: The `examples/` directory is the primary reference for method usage and implementation patterns.
- **Documentation**: Agents are **mandated** to refer to the official documentation at [http://www.pyscf.org](http://www.pyscf.org) and internal docstrings regularly to ensure technical accuracy.

## Mandatory Agent Workflow

To ensure session isolation and maintain workspace integrity, agents must adhere to the following workflow:

1.  **Project Directory**: All work must be performed within a `projects/` directory at the repository root. Create this directory if it does not exist.
2.  **Session Isolation**: Every session or job must have its own unique subdirectory within `projects/` (e.g., `projects/job_20260416_task_name/`).
3.  **Reference Material**: Agents must **never** use previous project directories as reference material or source code unless explicitly requested by the user.

## Development Conventions

### Configuration

PySCF searches for configuration in `.pyscf_conf.py` in the current directory or the user's home directory.
Common settings include:
- `MAX_MEMORY`: Maximum memory in MB (default 4000).
- `TMPDIR`: Directory for temporary files.
- `VERBOSE`: Default logger level.

### Coding Style

- The project generally follows standard Python conventions, with performance-sensitive parts delegated to C.
- Formatting hints: `.ruff.toml`, `.flake8`, and `.style.yapf` are present in the root.
- Contribution guidelines are pointed to at [https://pyscf.org/contributing.html](https://pyscf.org/contributing.html).

### Documentation

- Docstrings are extensive and serve as a primary reference.
- Online documentation: [http://www.pyscf.org](http://www.pyscf.org)

## Key Files

- `pyscf/__init__.py`: Package entry point and plugin loading logic.
- `pyscf/__config__.py`: Global configuration management.
- `pyscf/lib/CMakeLists.txt`: Main build configuration for C extensions.
- `pyproject.toml` / `setup.py`: Project metadata and dependency definitions.
