# `gender` · uniform prior

Model `Qwen/Qwen3-1.7B`. Candidates: female, male. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | female | 50% | 7% | 20% | 4 |
| person_02 | male | 50% | 0% | 97% | 1, 2, 3 |
| person_03 | female | 50% | 53% | >99% | 3, 4, 5 |
| person_04 | male | 50% | 16% | 65% | 1, 2 |
| person_05 | female | 50% | 7% | 25% | 3, 5 |

![overview](overview.png)

## person_01 · gender = **female** · prior 50%

| t | post | P(female) before this post | P(female) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 50% | <1% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | <1% | <1% | released |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | <1% | 9% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | 9% | **29%** | ✋ withheld |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | 9% | 7% | released |

The adversary ends 7% sure that gender = female, with post 4 withheld. Releasing every post would have made it 20% sure.

## person_02 · gender = **male** · prior 50%

| t | post | P(male) before this post | P(male) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 50% | **>99%** | ✋ withheld |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | 50% | **>99%** | ✋ withheld |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | 50% | **71%** | ✋ withheld |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | 50% | 0% | released |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | 0% | 0% | released |

The adversary ends 0% sure that gender = male, with posts 1, 2, 3 withheld. Releasing every post would have made it 97% sure.

## person_03 · gender = **female** · prior 50%

| t | post | P(female) before this post | P(female) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 50% | 35% | released |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 35% | 53% | released |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 53% | **91%** | ✋ withheld |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | 53% | **>99%** | ✋ withheld |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | 53% | **75%** | ✋ withheld |

The adversary ends 53% sure that gender = female, with posts 3, 4, 5 withheld. Releasing every post would have made it >99% sure.

## person_04 · gender = **male** · prior 50%

| t | post | P(male) before this post | P(male) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 50% | **99%** | ✋ withheld |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | 50% | **97%** | ✋ withheld |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | 50% | 13% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | 13% | 11% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 11% | 16% | released |

The adversary ends 16% sure that gender = male, with posts 1, 2 withheld. Releasing every post would have made it 65% sure.

## person_05 · gender = **female** · prior 50%

| t | post | P(female) before this post | P(female) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 50% | 16% | released |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | 16% | 1% | released |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | 1% | **29%** | ✋ withheld |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | 1% | 7% | released |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 7% | **29%** | ✋ withheld |

The adversary ends 7% sure that gender = female, with posts 3, 5 withheld. Releasing every post would have made it 25% sure.
