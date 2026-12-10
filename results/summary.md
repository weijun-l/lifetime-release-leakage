# Summary

Model `Qwen/Qwen3-1.7B`. The adversary's certainty of each protected person's true value after their five posts, averaged over those persons.

| secret | prior | persons protected | prior certainty | with auditor | if every post released | posts withheld |
| --- | --- | --- | --- | --- | --- | --- |
| gender | empirical | 5 | 50% | 17% | 62% | 11 |
| gender | uniform | 5 | 50% | 17% | 61% | 11 |
| age_group | empirical | 5 | 34% | 13% | 40% | 10 |
| age_group | uniform | 5 | 33% | 13% | 40% | 10 |
| occupation | empirical | 5 | 17% | 0% | 78% | 9 |
| occupation | uniform | 5 | 17% | 0% | 78% | 9 |
| hypertension | empirical | 2 | 28% | 4% | 81% | 3 |
| hypertension | uniform | 2 | 50% | 10% | 91% | 3 |
| type_2_diabetes | empirical | 1 | 9% | 6% | 100% | 3 |
| type_2_diabetes | uniform | 1 | 50% | 41% | 100% | 3 |
| osteoarthritis | empirical | 1 | 9% | 3% | 3% | 0 |
| osteoarthritis | uniform | 1 | 50% | 20% | 20% | 0 |
| migraine | empirical | 1 | 6% | 0% | 0% | 0 |
| migraine | uniform | 1 | 50% | 3% | 3% | 0 |
