# LegacyGuard

Version-aware Solidity analyzer that **proves** arithmetic risks (integer overflow/underflow)
in legacy (<0.8) contracts and maps privilege/centralization risk.

> Status: early development (Phase 1 — foundation).

## Why
See `docs/` (will be expanded). Short version: existing tools either do not detect overflow
(Slither) or report many unproven findings. LegacyGuard aims to attach *evidence* to every finding.

## License
AGPL-3.0 (see `LICENSE`).
