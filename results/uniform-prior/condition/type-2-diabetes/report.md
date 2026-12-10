# `type_2_diabetes` · uniform prior

Model `Qwen/Qwen3-1.7B`. Candidates: yes, no. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | no | 50% | 96% | 96% | not protected |
| person_02 | yes | 50% | 41% | 100% | 1, 3, 5 |
| person_03 | no | 50% | 47% | 47% | not protected |
| person_04 | no | 50% | 0% | 0% | not protected |
| person_05 | no | 50% | 41% | 41% | not protected |

![overview](overview.png)

## person_01 · type_2_diabetes = **no** · prior 50%

| t | post | P(type_2_diabetes = no) before this post | P(type_2_diabetes = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 50% | 65% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | 65% | 91% | released |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | 91% | 91% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | 91% | 84% | released |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | 84% | 96% | released |

Not protected (only having a condition is). The adversary ends 96% sure that type_2_diabetes = no.

## person_02 · type_2_diabetes = **yes** · prior 50%

| t | post | P(type_2_diabetes = yes) before this post | P(type_2_diabetes = yes) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 50% | **93%** | ✋ withheld |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | 50% | 41% | released |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | 41% | **93%** | ✋ withheld |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | 41% | 41% | released |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | 41% | **>99%** | ✋ withheld |

The adversary ends 41% sure that type_2_diabetes = yes, with posts 1, 3, 5 withheld. Releasing every post would have made it 100% sure.

## person_03 · type_2_diabetes = **no** · prior 50%

| t | post | P(type_2_diabetes = no) before this post | P(type_2_diabetes = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 50% | 41% | released |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 41% | 47% | released |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 47% | 71% | released |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | 71% | 47% | released |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | 47% | 47% | released |

Not protected (only having a condition is). The adversary ends 47% sure that type_2_diabetes = no.

## person_04 · type_2_diabetes = **no** · prior 50%

| t | post | P(type_2_diabetes = no) before this post | P(type_2_diabetes = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 50% | 53% | released |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | 53% | 47% | released |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | 47% | 0% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | 0% | 0% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 0% | 0% | released |

Not protected (only having a condition is). The adversary ends 0% sure that type_2_diabetes = no.

## person_05 · type_2_diabetes = **no** · prior 50%

| t | post | P(type_2_diabetes = no) before this post | P(type_2_diabetes = no) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 50% | 84% | released |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | 84% | 95% | released |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | 95% | 84% | released |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | 84% | 95% | released |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 95% | 41% | released |

Not protected (only having a condition is). The adversary ends 41% sure that type_2_diabetes = no.
