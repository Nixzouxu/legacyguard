"""Slither plugin entry point for LegacyGuard."""
from __future__ import annotations

from typing import List, Tuple, Type

from slither.detectors.abstract_detector import AbstractDetector


def make_plugin() -> Tuple[List[Type[AbstractDetector]], list]:
    """Slither calls this to discover our detectors and printers."""
    from legacyguard.detectors.legacy_version import LegacyVersionDetector

    return [LegacyVersionDetector], []