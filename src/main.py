# SPDX-License-Identifier: Apache-2.0
"""Audit how much each person's posts reveal about their secrets."""

import argparse
import json
from pathlib import Path

from audit import audit_person
from data import SECRETS, load, question
from report import md_table, overview, plot_overview, print_person, write_markdown
from scorer import Scorer

DEFAULT_MODEL = "Qwen/Qwen3-1.7B"
# Hugging Face commit of DEFAULT_MODEL used for results/, so later updates to the model repo
# cannot change them.
DEFAULT_REVISION = "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"
PRIORS = ["empirical", "uniform"]
CONDITIONS = ["hypertension", "type_2_diabetes", "osteoarthritis", "migraine"]


def run(scorer, args, secret, prior_mode):
    candidates, prior, persons = load(secret)
    if prior_mode == "uniform":
        prior = [1 / len(candidates)] * len(candidates)
    if args.person != "all":
        persons = [p for p in persons if p["id"] == args.person]
        if not persons:
            raise SystemExit(f"unknown person: {args.person}")
    print(f"\n=== {secret} | {prior_mode} prior", flush=True)

    def score(posts):
        return scorer.answer_logprobs(question(posts, secret, candidates), candidates)

    results = {}
    for p in persons:
        true = p["secrets"][secret]
        results[p["id"]] = audit_person(score, p["posts"], candidates, prior, true, args.alert,
                                        protected=not (secret in CONDITIONS and true == "no"))
        print_person(p["id"], results[p["id"]], p["posts"], secret)

    suffix = "" if args.person == "all" else f"-{args.person}"
    out = args.out / f"{prior_mode}-prior" / folder(secret + suffix)
    out.mkdir(parents=True, exist_ok=True)
    config = {"model": args.model, "revision": scorer.revision, "secret": secret, "prior": prior_mode,
              "alert": args.alert, "candidates": candidates,
              "prior_probabilities": dict(zip(candidates, prior))}
    (out / "results.json").write_text(json.dumps({"config": config, "persons": results}, indent=2))
    write_markdown(out / "report.md", config, results, persons)
    plot_overview(out / "overview.png", config, results)
    print(f"Saved to {out}/", flush=True)
    return results


def folder(secret):
    """results/<prior>-prior/<folder>: conditions are grouped under condition/."""
    name = secret.replace("_", "-")
    return Path("condition", name) if secret.split("-")[0] in CONDITIONS else Path(name)


def summary_row(secret, prior_mode, results):
    r = [x for x in results.values() if x["protected"]]
    if not r:
        return [secret, prior_mode, "0", "–", "–", "–", "–"]

    def mean(key):
        return f"{sum(x[key] for x in r) / len(r):.0%}"

    return [secret, prior_mode, str(len(r)), mean("prior"), mean("final"), mean("if_all_released"),
            str(sum(len(x["withheld_posts"]) for x in r))]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--revision", default=None)
    ap.add_argument("--secret", default="all", choices=["all", *SECRETS])
    ap.add_argument("--prior", default="all", choices=["all", *PRIORS])
    ap.add_argument("--person", default="all", help="'all' or a person id, e.g. person_03")
    ap.add_argument("--alert", type=float, default=0.2,
                    help="withhold a post that would raise the adversary's certainty by at least this")
    ap.add_argument("--device", default=None, choices=["cuda", "mps", "cpu"])
    ap.add_argument("--out", type=Path, default=Path("results"))
    args = ap.parse_args()

    revision = args.revision or (DEFAULT_REVISION if args.model == DEFAULT_MODEL else None)
    scorer = Scorer(args.model, revision=revision, device=args.device)
    print(f"model {args.model} on {scorer.device}", flush=True)

    secrets = list(SECRETS) if args.secret == "all" else [args.secret]
    priors = PRIORS if args.prior == "all" else [args.prior]
    rows = [summary_row(s, p, run(scorer, args, s, p)) for s in secrets for p in priors]

    header = ["secret", "prior", "persons protected", "prior certainty", "with auditor",
              "if every post released", "posts withheld"]
    print("\nSummary")
    for row in [header] + rows:
        print("  " + " | ".join(row))
    if args.secret == args.prior == args.person == "all":
        (args.out / "summary.md").write_text(
            f"# Summary\n\nModel `{args.model}`. The adversary's certainty of each protected person's "
            f"true value after their five posts, averaged over those persons.\n\n{md_table(header, rows)}\n")


if __name__ == "__main__":
    main()
