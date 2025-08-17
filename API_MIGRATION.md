# API Migration Guide

This document outlines the changes between the previous and current versions of the Supercell API to help users update their code.

## Class Renaming

| Previous Version | Current Version |
|------------------|-----------------|
| `SupercellMaker` | `SupercellBuilder` |

## Method Renaming

| Previous Version | Current Version | Description |
|------------------|-----------------|-------------|
| `sc_cell()` | `build_supercell_lattice()` | Builds supercell lattice vectors |
| `sc_pos()` | `map_positions_to_supercell()` | Maps positions to supercell coordinates |
| `sc_trans_invariant()` | `replicate_invariant_quantities()` | Replicates translation-invariant quantities |
| `sc_trans_kvector()` | `apply_kpoint_phase()` | Applies k-point phase factors |
| `sc_index()` | `map_indices_to_supercell()` | Maps indices to supercell indices |
| `sc_ijR()` | `map_terms_to_supercell()` | Maps terms to supercell representation |
| `sc_atoms()` | `build_supercell_atoms()` | Builds supercell atomic structure |

## Example Migration

```python
# Old version
from supercell import SupercellMaker
sc = SupercellMaker(sc_matrix=[2,2,2])
sc.sc_pos(positions)
sc.sc_atoms(atoms)

# New version
from supercell import SupercellBuilder
sc = SupercellBuilder(sc_matrix=[2,2,2])
sc.map_positions_to_supercell(positions)
sc.build_supercell_atoms(atoms)
```

All functionality remains identical - only the names have changed for better clarity and consistency.