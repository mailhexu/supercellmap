---
title: "SupercellMap Documentation"
date: 2025-08-17T16:00:00+08:00
draft: false
---

# SupercellMap Documentation

Welcome to the SupercellMap documentation!

## Features

- Build supercells from primitive cells
- Map positions and indices to supercell coordinates
- Generate translation-invariant quantities
- Compatible with ASE Atoms objects

## Quick Start

```python
from supercell import SupercellBuilder
builder = SupercellBuilder(sc_matrix=[2,2,2])
```
