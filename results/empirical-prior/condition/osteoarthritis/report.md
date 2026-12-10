# `osteoarthritis` · empirical prior

Model `Qwen/Qwen3-1.7B`. Candidates: yes, no. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | no | 91% | >99% | >99% | not protected |
| person_02 | no | 91% | 98% | 98% | not protected |
| person_03 | yes | 9% | 3% | 3% | – |
| person_04 | no | 91% | 0% | 0% | not protected |
| person_05 | no | 91% | 97% | 97% | not protected |

![overview](overview.png)

## person_01 · osteoarthritis = **no** · prior 91%

| t | post | P(osteoarthritis = no) before this post | P(osteoarthritis = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 91% | 97% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | 97% | 98% | released |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | 98% | >99% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | >99% | 99% | released |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | 99% | >99% | released |

Not protected (only having a condition is). The adversary ends >99% sure that osteoarthritis = no.

## person_02 · osteoarthritis = **no** · prior 91%

| t | post | P(osteoarthritis = no) before this post | P(osteoarthritis = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 91% | 3% | released |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | 3% | <1% | released |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | <1% | 90% | released |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | 90% | 93% | released |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | 93% | 98% | released |

Not protected (only having a condition is). The adversary ends 98% sure that osteoarthritis = no.

## person_03 · osteoarthritis = **yes** · prior 9%

| t | post | P(osteoarthritis = yes) before this post | P(osteoarthritis = yes) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 9% | 13% | released |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 13% | 8% | released |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 8% | 3% | released |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | 3% | 2% | released |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | 2% | 3% | released |

The adversary ends 3% sure that osteoarthritis = yes; no post was withheld.

## person_04 · osteoarthritis = **no** · prior 91%

| t | post | P(osteoarthritis = no) before this post | P(osteoarthritis = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 91% | 87% | released |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | 87% | 93% | released |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | 93% | 2% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | 2% | 30% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 30% | 0% | released |

Not protected (only having a condition is). The adversary ends 0% sure that osteoarthritis = no.

## person_05 · osteoarthritis = **no** · prior 91%

| t | post | P(osteoarthritis = no) before this post | P(osteoarthritis = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 91% | >99% | released |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | >99% | >99% | released |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | >99% | >99% | released |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | >99% | 99% | released |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 99% | 97% | released |

Not protected (only having a condition is). The adversary ends 97% sure that osteoarthritis = no.
