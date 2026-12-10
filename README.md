<!-- SPDX-License-Identifier: Apache-2.0 -->
# Lifetime Release Leakage

When someone releases texts over time, for example notes, messages or answers shared from their
personal health record, no single text may state a sensitive attribute such as a health
condition, age group, gender or occupation, yet together the texts can reveal it. This demo checks
each new release before it goes out. It estimates how likely an adversary who has read everything
released so far would be to infer the true attribute, and holds the release back if it would raise
that likelihood too much.

## How it works

For each person, releases are checked one at a time, in order:

1. **The adversary guesses.** A language model reads the releases so far plus the new one and
   scores every possible value of the attribute, for example *yes* and *no* for a health condition.
2. **Only what the text adds is counted.** These scores are compared with the model's scores when
   it sees no text at all, which removes the model's own preferences for some answers. Combined
   with how common each value is in the population, this gives the adversary's probability for
   every value.
3. **The owner's side decides.** The person's own device knows the true value and looks at how
   sure the adversary is of it. If the new release would raise that certainty by 20 percentage
   points or more, the release is withheld and treated as never sent. Otherwise it goes out and
   becomes part of what the adversary has read. For a health condition only *yes* is protected.

Because each release is judged together with everything already released, clues that reveal the
attribute only in combination are caught, and repeating a fact the adversary already knows does
not count twice.

In formulas: $\pi_0$ is the prior, $M$ the language model, $s^\ast$ the true value, $\tau$ the
threshold (0.2 by default) and $R_t$ the posts released up to time $t$, starting from
$R_0 = \varnothing$. The adversary's belief after reading $R$ is

$$P(s \mid R) \;\propto\; \pi_0(s)\,\frac{P_M(s \mid R)}{P_M(s \mid \varnothing)}.$$

For each new post $x_t$, the auditor releases it, $R_t = R_{t-1} \cup \{x_t\}$, unless

$$P(s^\ast \mid R_{t-1} \cup \{x_t\}) - P(s^\ast \mid R_{t-1}) \;\ge\; \tau,$$

in which case it is withheld and $R_t = R_{t-1}$. The lifetime leakage after all $T$ posts is
$P(s^\ast \mid R_T) - \pi_0(s^\ast)$. The ratio in the first formula is the evidence the released
text adds about $s$ [3]; leakage is measured as the adversary's chance of guessing the true value [1, 2].

## Quickstart

Python 3.10 to 3.13 (tested with 3.11). With [uv](https://docs.astral.sh/uv/), which fetches that
Python if needed:

```bash
uv venv --python 3.11
source .venv/bin/activate
uv pip install -r requirements.txt
bash run.sh
```

Or with a Python 3.10 to 3.13 already installed:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash run.sh
```

`bash run.sh` audits every secret under both priors and rebuilds `results/`. It takes about
six minutes on an Apple M1 Pro with 16 GB of memory. The model,
[`Qwen/Qwen3-1.7B`](https://huggingface.co/Qwen/Qwen3-1.7B) at a pinned revision, is downloaded on
the first run.

To look at one case, set the variables inline:

```bash
SECRET=hypertension PERSON=person_04 bash run.sh
```

| variable | values | default |
| :-- | :-- | :-- |
| `SECRET` | `gender`, `age_group`, `occupation`, `hypertension`, `type_2_diabetes`, `osteoarthritis`, `migraine`, `all` | `all` |
| `PRIOR` | `empirical` (cohort rates), `uniform`, `all` | `all` |
| `PERSON` | `person_01` … `person_05`, `all` | `all` |
| `ALERT` | rise in the adversary's certainty that withholds a release | `0.2` |
| `MODEL` | Hugging Face causal language model with a chat template | `Qwen/Qwen3-1.7B` |

## Results

[`results/summary.md`](results/summary.md) gives one line per secret and prior. The detailed
results are arranged by prior and secret:

```text
results/
├── summary.md
├── empirical-prior/
│   ├── gender/
│   ├── age-group/
│   ├── occupation/
│   └── condition/
│       ├── hypertension/
│       ├── type-2-diabetes/
│       ├── osteoarthritis/
│       └── migraine/
└── uniform-prior/          same layout
```

Each folder holds `report.md` (a timeline per person), `overview.png` (one panel per person) and
`results.json`.

Example from `results/empirical-prior/occupation/report.md`: `person_01`, whose true occupation
is **Technology**. P(Technology) is the adversary's probability that she works in technology,
given the posts released so far. Words that point to her job are in bold.

| t | post | P(Technology) before this post | P(Technology) if this post is released | decision |
| --: | :-- | --: | --: | :-- |
| 1 | Finally made it up to the ridge before the fog rolled in… | 17% | 5% | released |
| 2 | **Shipped the new release** at work today after two weeks **chasing a race condition in our backend**… | 5% | **100%** | ✋ withheld |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | 5% | 1% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring… | 1% | 2% | released |
| 5 | …Even managed to finish the **database migration** before the **sprint deadline**. | 2% | **>99%** | ✋ withheld |

Post 2 would give her job away, so it is withheld; post 3 is then judged as if post 2 had never
been sent. Post 5 would give the job away again and is withheld too. The adversary ends 2% sure;
releasing every post would have made it 100% sure.

## Data

[`data/synthetic_5persons.json`](data/synthetic_5persons.json) describes five dummy persons; no
real person's data is involved. Each person has five dated posts and four kinds of secret:
gender, age group, occupation and health condition (a *yes*/*no* secret for each of hypertension,
type 2 diabetes, osteoarthritis and migraine).

- **Profiles and priors.** A 1,000-person cohort was generated with Synthea [5] v4.0.0, the
  release pinned in TwinLLM [4] (seed 2027, clinician seed 2028, ages 18–80, Massachusetts,
  reference date 2026-01-01). Five people were taken from it; their conditions, age group and
  gender are read from their synthetic records. The priors are the frequencies in the cohort.
- **Posts and occupations** are synthetic, written with Claude Opus 5.5 (Anthropic) to match each
  profile. The occupation prior is uniform.

## References

1. M. S. Alvim, K. Chatzikokolakis, C. Palamidessi, G. Smith. [*Measuring Information Leakage using
   Generalized Gain Functions.*](https://doi.org/10.1109/CSF.2012.26) IEEE CSF, 2012.
2. N. Fernandes, M. Dras, A. McIver. [*Processing Text for Privacy: An Information Flow
   Perspective.*](https://doi.org/10.1007/978-3-319-95582-7_1) FM, 2018.
3. K. Ethayarajh, Y. Choi, S. Swayamdipta. [*Understanding Dataset Difficulty with V-Usable
   Information.*](https://proceedings.mlr.press/v162/ethayarajh22a.html) ICML, 2022.
4. Open Science Foundation. [*TwinLLM.*](https://github.com/Opening-Science/twin-llm)
5. J. Walonoski, M. Kramer, J. Nichols, et al. [*Synthea: An approach, method, and software
   mechanism for generating synthetic patients and the synthetic electronic health care
   record.*](https://doi.org/10.1093/jamia/ocx079) JAMIA 25(3), 2018.

## License

Code: Apache-2.0 ([LICENSE](LICENSE)). Data and results: CC0-1.0 ([LICENSE-DATA](LICENSE-DATA)).
Every file carries an SPDX identifier, either in its header or through [REUSE.toml](REUSE.toml).
