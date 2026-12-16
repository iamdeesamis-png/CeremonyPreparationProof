#!/bin/sh
# Offline tests only. Does not execute or schedule a real ceremony.
set -eu
cd "$(dirname "$0")"
python3 -m compileall -q cpp tests
python3 -m unittest discover -s tests -v
python3 -m cpp initialize
python3 -m cpp go-no-go
python3 -m cpp live-evaluate
python3 -m cpp verify-audit
python3 -m cpp build-bundle
python3 -m cpp verify-bundle
