#!/usr/bin/env bash

set -euo pipefail

echo "[1/3] Installing solc version via solc-select..."
solc-select install 0.4.26 0.5.17 0.6.12 0.7.6 0.8.20
solc-select use 0.8.20

echo "[2/3] Pulling Mythril docker image..."
docker pull mythril/myth

echo "[3/3] Versions:"
slither --version
solc --version
docker run --rm mythril/myth version
python -c "import z3; print('z3', z3.get_version_string())"

echo "[extra] Foundry:"
forge --version || echo "Foundry not installed: run 'curl -L https://foundry.paradigm.xyz | bash && foundryup'"
