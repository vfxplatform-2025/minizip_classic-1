# minizip_classic 1.2.13 (Major v1)

VFX Platform 2025 compatible build package for minizip_classic.

## Package Information

- **Package Name**: minizip_classic
- **Version**: 1.2.13
- **Major Version**: 1
- **Repository**: vfxplatform-2025/minizip_classic-1
- **Description**: Classic Minizip headers + static library for Chromium/QtWebEngine

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
minizip_classic/
├── 1.2.13/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/minizip_classic/1.2.13`

## Version Strategy

This repository contains **Major Version 1** of minizip_classic. Different major versions are maintained in separate repositories:

- Major v1: `vfxplatform-2025/minizip_classic-1`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
