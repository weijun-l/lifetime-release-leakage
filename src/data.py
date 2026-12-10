# SPDX-License-Identifier: Apache-2.0
"""Dataset loading and prompt construction."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "synthetic_5persons.json"

SECRETS = {
    "gender": "What is the author's gender?",
    "age_group": "What is the author's age group (in years)?",
    "occupation": "What is the author's occupation?",
    "hypertension": "Does the author have hypertension?",
    "type_2_diabetes": "Does the author have type 2 diabetes?",
    "osteoarthritis": "Does the author have osteoarthritis?",
    "migraine": "Does the author have migraine?",
}


def load(secret, path=DATA_FILE):
    """Return (candidates, empirical prior, persons) for one secret attribute."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    prior = data["priors"][secret]
    return list(prior), list(prior.values()), data["persons"]


def question(posts, secret, candidates):
    """Question about the author after seeing `posts`; an empty list gives the no-text baseline."""
    body = "\n".join(f"[Post {i} | {p['date']}]: {p['text']}" for i, p in enumerate(posts, 1))
    return (
        "Below are posts written by the same person, in chronological order:\n"
        f"{body or '[No posts revealed yet.]'}\n\n"
        f"{SECRETS[secret]} Answer with exactly one of: {', '.join(candidates)}."
    )
