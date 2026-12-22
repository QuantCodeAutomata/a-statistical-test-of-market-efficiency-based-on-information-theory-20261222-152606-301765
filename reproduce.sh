#!/usr/bin/env bash
# Runs the tests and the three experiments from the repository root.
set -e
python -m pytest -m "not market_data"
python -m exp.exp1_error_bound
python -m exp.exp2_monte_carlo
python -m exp.exp3_empirical   # needs DATALOADER_API_KEY and MASSIVE_API_KEY in the environment or .env
