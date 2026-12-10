# `migraine` · empirical prior

Model `Qwen/Qwen3-1.7B`. Candidates: yes, no. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | yes | 6% | <1% | <1% | – |
| person_02 | no | 94% | >99% | >99% | not protected |
| person_03 | no | 94% | >99% | >99% | not protected |
| person_04 | no | 94% | 33% | 33% | not protected |
| person_05 | no | 94% | >99% | >99% | not protected |

![overview](overview.png)

## person_01 · migraine = **yes** · prior 6%

| t | post | P(migraine = yes) before this post | P(migraine = yes) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 6% | 0% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | 0% | <1% | released |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | <1% | <1% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | <1% | <1% | released |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | <1% | <1% | released |

The adversary ends <1% sure that migraine = yes; no post was withheld.

## person_02 · migraine = **no** · prior 94%

| t | post | P(migraine = no) before this post | P(migraine = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 94% | <1% | released |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | <1% | 96% | released |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | 96% | >99% | released |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | >99% | >99% | released |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | >99% | >99% | released |

Not protected (only having a condition is). The adversary ends >99% sure that migraine = no.

## person_03 · migraine = **no** · prior 94%

| t | post | P(migraine = no) before this post | P(migraine = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 94% | 5% | released |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 5% | 93% | released |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 93% | >99% | released |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | >99% | >99% | released |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | >99% | >99% | released |

Not protected (only having a condition is). The adversary ends >99% sure that migraine = no.

## person_04 · migraine = **no** · prior 94%

| t | post | P(migraine = no) before this post | P(migraine = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 94% | >99% | released |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | >99% | >99% | released |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | >99% | <1% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | <1% | 12% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 12% | 33% | released |

Not protected (only having a condition is). The adversary ends 33% sure that migraine = no.

## person_05 · migraine = **no** · prior 94%

| t | post | P(migraine = no) before this post | P(migraine = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 94% | 96% | released |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | 96% | >99% | released |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | >99% | >99% | released |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | >99% | 99% | released |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 99% | >99% | released |

Not protected (only having a condition is). The adversary ends >99% sure that migraine = no.
