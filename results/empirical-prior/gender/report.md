# `gender` · empirical prior

Model `Qwen/Qwen3-1.7B`. Candidates: female, male. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | female | 49% | 8% | 23% | 4 |
| person_02 | male | 51% | 0% | 98% | 1, 2, 3 |
| person_03 | female | 49% | 52% | >99% | 3, 4, 5 |
| person_04 | male | 51% | 17% | 66% | 1, 2 |
| person_05 | female | 49% | 6% | 23% | 3, 5 |

![overview](overview.png)

## person_01 · gender = **female** · prior 49%

| t | post | P(female) before this post | P(female) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 49% | <1% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | <1% | <1% | released |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | <1% | 10% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | 10% | **34%** | ✋ withheld |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | 10% | 8% | released |

The adversary ends 8% sure that gender = female, with post 4 withheld. Releasing every post would have made it 23% sure.

## person_02 · gender = **male** · prior 51%

| t | post | P(male) before this post | P(male) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 51% | **>99%** | ✋ withheld |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | 51% | **>99%** | ✋ withheld |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | 51% | **72%** | ✋ withheld |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | 51% | 0% | released |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | 0% | 0% | released |

The adversary ends 0% sure that gender = male, with posts 1, 2, 3 withheld. Releasing every post would have made it 98% sure.

## person_03 · gender = **female** · prior 49%

| t | post | P(female) before this post | P(female) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 49% | 34% | released |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 34% | 52% | released |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 52% | **91%** | ✋ withheld |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | 52% | **>99%** | ✋ withheld |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | 52% | **74%** | ✋ withheld |

The adversary ends 52% sure that gender = female, with posts 3, 4, 5 withheld. Releasing every post would have made it >99% sure.

## person_04 · gender = **male** · prior 51%

| t | post | P(male) before this post | P(male) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 51% | **99%** | ✋ withheld |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | 51% | **98%** | ✋ withheld |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | 51% | 14% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | 14% | 11% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 11% | 17% | released |

The adversary ends 17% sure that gender = male, with posts 1, 2 withheld. Releasing every post would have made it 66% sure.

## person_05 · gender = **female** · prior 49%

| t | post | P(female) before this post | P(female) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 49% | 16% | released |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | 16% | 1% | released |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | 1% | **28%** | ✋ withheld |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | 1% | 6% | released |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 6% | **28%** | ✋ withheld |

The adversary ends 6% sure that gender = female, with posts 3, 5 withheld. Releasing every post would have made it 23% sure.
