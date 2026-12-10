#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Audit every secret under both priors and rebuild results/.
# Override any setting inline, e.g.  SECRET=hypertension PERSON=person_04 bash run.sh
set -euo pipefail
cd "$(dirname "$0")"

MODEL="${MODEL:-Qwen/Qwen3-1.7B}"  # Hugging Face causal LM with a chat template
SECRET="${SECRET:-all}"            # all | gender | age_group | occupation
                                   #     | hypertension | type_2_diabetes | osteoarthritis | migraine
PRIOR="${PRIOR:-all}"              # all | empirical | uniform
PERSON="${PERSON:-all}"            # all | person_01 ... person_05
ALERT="${ALERT:-0.2}"              # withhold a post that would raise the adversary's certainty
                                   # of the true value by at least this much

python -c 'import sys; v = sys.version_info[:2]
sys.exit(0 if (3, 10) <= v <= (3, 13) else f"Python 3.10 to 3.13 is required, found {v[0]}.{v[1]}.")'

python src/main.py --model "$MODEL" --secret "$SECRET" --prior "$PRIOR" --person "$PERSON" \
  --alert "$ALERT"
