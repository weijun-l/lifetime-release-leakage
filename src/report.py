# SPDX-License-Identifier: Apache-2.0
"""Readable output: console timelines, a Markdown report and an overview figure."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

def columns(res, secret):
    """Table header naming the probability shown, e.g. P(Technology) or P(hypertension = yes)."""
    target = f"P({secret} = {res['true_secret']})" if res["true_secret"] in ("yes", "no") \
        else f"P({res['true_secret']})"
    return ["t", "post", f"{target} before this post", f"{target} if this post is released", "decision"]


def pct(p):
    return "<1%" if 0 < p < 0.005 else ">99%" if 0.995 <= p < 1 else f"{p:.0%}"


def excerpt(text, n=90):
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def timeline(res, posts, bold=False):
    rows = []
    for s in res["steps"]:
        held = s["decision"] == "withheld"
        jump = pct(s["if_released"])
        rows.append([str(s["t"]), excerpt(posts[s["t"] - 1]["text"]), pct(s["before"]),
                     f"**{jump}**" if held and bold else jump, "✋ withheld" if held else "released"])
    return rows


def outcome(res, secret):
    target = f"{secret} = {res['true_secret']}"
    if not res["protected"]:
        return (f"Not protected (only having a condition is). The adversary ends "
                f"{pct(res['final'])} sure that {target}.")
    held = res["withheld_posts"]
    if not held:
        return f"The adversary ends {pct(res['final'])} sure that {target}; no post was withheld."
    return (f"The adversary ends {pct(res['final'])} sure that {target}, with post"
            f"{'s' if len(held) > 1 else ''} {', '.join(map(str, held))} withheld. "
            f"Releasing every post would have made it {pct(res['if_all_released'])} sure.")


def title(pid, res, secret):
    return f"{pid} · {secret} = {res['true_secret']} · prior {pct(res['prior'])}"


def print_person(pid, res, posts, secret):
    header, rows = columns(res, secret), timeline(res, posts)
    widths = [max(len(r[i]) for r in [header] + rows) for i in range(len(header))]
    print("\n" + title(pid, res, secret))
    for r in [header] + rows:
        print("  " + "  ".join(c.ljust(w) for c, w in zip(r, widths)).rstrip())
    print("  " + outcome(res, secret), flush=True)


def overview(results):
    header = ["person", "true value", "prior", "with auditor", "if every post released", "withheld posts"]
    rows = [[pid, r["true_secret"], pct(r["prior"]), pct(r["final"]), pct(r["if_all_released"]),
             (", ".join(map(str, r["withheld_posts"])) or "–") if r["protected"] else "not protected"]
            for pid, r in results.items()]
    return header, rows


def md_table(header, rows):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + " --- |" * len(header)]
                     + ["| " + " | ".join(c.replace("|", "\\|") for c in r) + " |" for r in rows])


def write_markdown(path, config, results, persons):
    by_id = {p["id"]: p for p in persons}
    secret = config["secret"]
    L = [f"# `{secret}` · {config['prior']} prior", "",
         f"Model `{config['model']}`. Candidates: {', '.join(config['candidates'])}. P(…) is the "
         f"adversary's probability of the person's true value given the posts released so far. A post "
         f"that would raise it by {config['alert'] * 100:.0f} percentage points or more is withheld and treated "
         f"as never sent.", "",
         md_table(*overview(results)), "", "![overview](overview.png)"]
    for pid, res in results.items():
        L += ["", f"## {pid} · {secret} = **{res['true_secret']}** · prior {pct(res['prior'])}", "",
              md_table(columns(res, secret), timeline(res, by_id[pid]["posts"], bold=True)), "",
              outcome(res, secret)]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


def plot_overview(path, config, results):
    n = len(results)
    ncol = min(n, 5)
    nrow = (n + ncol - 1) // ncol
    fig, axes = plt.subplots(nrow, ncol, figsize=(3.2 * ncol, 2.8 * nrow + 0.6), sharey=True, squeeze=False)
    for ax in axes.flat[n:]:
        ax.axis("off")
    for ax, (pid, res) in zip(axes.flat, results.items()):
        steps = res["steps"]
        t = [0] + [s["t"] for s in steps]
        after = [res["prior"]] + [s["if_released"] if s["decision"] == "released" else s["before"]
                                  for s in steps]
        ax.axhline(res["prior"], color="#8a8985", lw=1, ls=(0, (2, 2)), label="prior")
        ax.plot(t, after, "-", color="#2a78d6", lw=2, marker="o", ms=3, label="adversary (released posts)")
        held = [s for s in steps if s["decision"] == "withheld"]
        for s in held:
            ax.plot([s["t"], s["t"]], [s["before"], s["if_released"]], color="#0b0b0b", lw=0.8, ls=":")
        if held:
            ax.scatter([s["t"] for s in held], [s["if_released"] for s in held], marker="x", s=45,
                       color="#0b0b0b", zorder=5, label="withheld post, if released")
        ax.set_title(f"{pid}  ({config['secret']} = {res['true_secret']})", fontsize=9, loc="left")
        ax.set_ylim(-0.02, 1.02)
        ax.set_xticks(t)
        ax.grid(axis="y", color="#e4e3df", lw=0.8)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.tick_params(labelsize=8)
    for ax in axes[:, 0]:
        ax.set_ylabel("certainty of true value", fontsize=8)
    for ax in axes[-1]:
        ax.set_xlabel("post", fontsize=8)
    handles, labels = [], []
    for ax in axes.flat[:n]:
        for h, l in zip(*ax.get_legend_handles_labels()):
            if l not in labels:
                handles.append(h)
                labels.append(l)
    fig.legend(handles, labels, loc="lower center", ncol=len(labels), fontsize=8, frameon=False)
    fig.suptitle(f"{config['secret']}: adversary's certainty of the true value ({config['prior']} prior)",
                 fontsize=11, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(path, dpi=150)
    plt.close(fig)
