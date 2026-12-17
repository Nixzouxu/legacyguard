"""Seed detector: flags contracts compiled with Solidity < 0.8.0.

This is intentionally trivial. It validates plugin registration and gives the
version-awareness hook that later phases build on.
"""
from __future__ import annotations

from packaging.version import Version
from slither.detectors.abstract_detector import AbstractDetector, DetectorClassification


class LegacyVersionDetector(AbstractDetector):
    ARGUMENT = "lg-legacy-version"
    HELP = "Contract compiled with Solidity < 0.8.0 (no default overflow checks)"
    IMPACT = DetectorClassification.INFORMATIONAL
    CONFIDENCE = DetectorClassification.HIGH

    WIKI = "https://github.com/Nixzouxu/legacyguard"
    WIKI_TITLE = "Legacy Solidity version"
    WIKI_DESCRIPTION = "Arithmetic is unchecked by default before Solidity 0.8.0."
    WIKI_EXPLOIT_SCENARIO = "See project documentation."
    WIKI_RECOMMENDATION = (
        "Use Solidity >= 0.8.0 or SafeMath for arithmetic on user-controlled values."
    )

    def _detect(self):
        results = []
        version_str = self.compilation_unit.solc_version  # API may differ across Slither versions
        if not version_str:
            return results
        if Version(version_str) < Version("0.8.0"):
            for contract in self.compilation_unit.contracts_derived:
                info = [contract, f" is compiled with Solidity {version_str} (< 0.8.0)\n"]
                results.append(self.generate_result(info))
        return results
