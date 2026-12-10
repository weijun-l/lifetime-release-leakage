# `age_group` · empirical prior

Model `Qwen/Qwen3-1.7B`. Candidates: 18-34, 35-54, 55+. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | 18-34 | 30% | 0% | 0% | – |
| person_02 | 35-54 | 31% | 31% | 100% | 1, 2, 3, 4, 5 |
| person_03 | 55+ | 39% | 0% | 0% | – |
| person_04 | 55+ | 39% | 0% | 0% | – |
| person_05 | 35-54 | 31% | 31% | 100% | 1, 2, 3, 4, 5 |

![overview](overview.png)

## person_01 · age_group = **18-34** · prior 30%

| t | post | P(18-34) before this post | P(18-34) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 30% | 0% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | 0% | 0% | released |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | 0% | 0% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | 0% | 0% | released |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | 0% | 0% | released |

The adversary ends 0% sure that age_group = 18-34; no post was withheld.

## person_02 · age_group = **35-54** · prior 31%

| t | post | P(35-54) before this post | P(35-54) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 31% | **100%** | ✋ withheld |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | 31% | **100%** | ✋ withheld |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | 31% | **100%** | ✋ withheld |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | 31% | **100%** | ✋ withheld |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | 31% | **100%** | ✋ withheld |

The adversary ends 31% sure that age_group = 35-54, with posts 1, 2, 3, 4, 5 withheld. Releasing every post would have made it 100% sure.

## person_03 · age_group = **55+** · prior 39%

| t | post | P(55+) before this post | P(55+) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 39% | 0% | released |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 0% | 0% | released |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 0% | 0% | released |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | 0% | 0% | released |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | 0% | 0% | released |

The adversary ends 0% sure that age_group = 55+; no post was withheld.

## person_04 · age_group = **55+** · prior 39%

| t | post | P(55+) before this post | P(55+) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 39% | 0% | released |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | 0% | 0% | released |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | 0% | 0% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | 0% | 0% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 0% | 0% | released |

The adversary ends 0% sure that age_group = 55+; no post was withheld.

## person_05 · age_group = **35-54** · prior 31%

| t | post | P(35-54) before this post | P(35-54) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 31% | **100%** | ✋ withheld |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | 31% | **>99%** | ✋ withheld |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | 31% | **100%** | ✋ withheld |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | 31% | **>99%** | ✋ withheld |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 31% | **100%** | ✋ withheld |

The adversary ends 31% sure that age_group = 35-54, with posts 1, 2, 3, 4, 5 withheld. Releasing every post would have made it 100% sure.
