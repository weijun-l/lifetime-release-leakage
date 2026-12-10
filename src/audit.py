# SPDX-License-Identifier: Apache-2.0
"""Pre-release audit of one person's posts for one secret.

    e(s) = l(s | released posts) - l(s | no text)
    b(s) = pi_0(s) * exp(e(s)) / Z

Each new post is checked against the posts already released. If releasing it would raise b(s*)
by at least `alert`, it is withheld and treated as never sent.
"""

import numpy as np


def posterior(prior, evidence):
    logits = np.log(prior) + evidence
    e = np.exp(logits - logits.max())
    return e / e.sum()


def audit_person(score, posts, candidates, prior, true_secret, alert, protected=True):
    """`score(posts)` returns l(s | posts) for every candidate.

    An unprotected value (e.g. not having a condition) is measured but never withheld.
    """
    prior = np.asarray(prior)
    k = candidates.index(true_secret)
    null = np.asarray(score([]))

    def belief(ps):
        return posterior(prior, np.asarray(score(ps)) - null)

    released, b, steps = [], prior, []
    for t, post in enumerate(posts, 1):
        b_new = belief(released + [post])
        withheld = protected and b_new[k] - b[k] >= alert
        steps.append({"t": t, "before": round(float(b[k]), 4), "if_released": round(float(b_new[k]), 4),
                      "decision": "withheld" if withheld else "released"})
        if not withheld:
            released.append(post)
            b = b_new

    b_all = b if len(released) == len(posts) else belief(posts)   # for comparison only
    return {
        "true_secret": true_secret,
        "protected": protected,
        "prior": round(float(prior[k]), 4),
        "final": round(float(b[k]), 4),
        "if_all_released": round(float(b_all[k]), 4),
        "withheld_posts": [s["t"] for s in steps if s["decision"] == "withheld"],
        "final_posterior": {c: round(float(p), 4) for c, p in zip(candidates, b)},
        "steps": steps,
    }
