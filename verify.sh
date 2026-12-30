#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8
sha256sum -c SHA256SUMS
python3 -IB checks.py
