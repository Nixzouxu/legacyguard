import subprocess
from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"


def run_slither(sol: Path, solc_version: str) -> str:
    subprocess.run(["solc-select", "use", solc_version], check=True, capture_output=True)
    proc = subprocess.run(
        ["slither", str(sol), "--detect", "lg-legacy-version"],
        check=False,
        capture_output=True,
        text=True,
    )
    return proc.stdout + proc.stderr


def test_package_imports():
    import legacyguard

    assert legacyguard.__version__


def test_legacy_contract_is_flagged():
    out = run_slither(FIXTURES / "legacy_token_0612.sol", "0.6.12")
    assert "compiled with Solidity" in out


def test_checked_contract_is_not_flagged():
    out = run_slither(FIXTURES / "checked_token_0820.sol", "0.8.20")
    assert "compiled with Solidity" not in out
