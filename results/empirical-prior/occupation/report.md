# `occupation` · empirical prior

Model `Qwen/Qwen3-1.7B`. Candidates: Construction, Education, Healthcare, Retail, Retired, Technology. P(…) is the adversary's probability of the person's true value given the posts released so far. A post that would raise it by 20 percentage points or more is withheld and treated as never sent.

| person | true value | prior | with auditor | if every post released | withheld posts |
| --- | --- | --- | --- | --- | --- |
| person_01 | Technology | 17% | 2% | 100% | 2, 5 |
| person_02 | Construction | 17% | 0% | 92% | 2, 5 |
| person_03 | Education | 17% | 0% | 99% | 1, 2 |
| person_04 | Retired | 17% | 0% | 0% | – |
| person_05 | Healthcare | 17% | 0% | 100% | 1, 3, 5 |

![overview](overview.png)

## person_01 · occupation = **Technology** · prior 17%

| t | post | P(Technology) before this post | P(Technology) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Finally made it up to the ridge before the fog rolled in. Thermos of tea, cold fingers, z… | 17% | 5% | released |
| 2 | Shipped the new release at work today after two weeks chasing a race condition in our bac… | 5% | **100%** | ✋ withheld |
| 3 | Third time this week I had to close the blinds and lie down in the dark for the afternoon… | 5% | 1% | released |
| 4 | My little sister asked me to be her maid of honour! Turning 30 next spring, and apparentl… | 1% | 2% | released |
| 5 | Two weeks on the new preventive tablets for the headaches and not a single attack. Even m… | 2% | **>99%** | ✋ withheld |

The adversary ends 2% sure that occupation = Technology, with posts 2, 5 withheld. Releasing every post would have made it 100% sure.

## person_02 · occupation = **Construction** · prior 17%

| t | post | P(Construction) before this post | P(Construction) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | What a game. Two goals in the last ten minutes and the whole pub was on its feet. Still h… | 17% | <1% | released |
| 2 | Rewired a whole kitchen today and upgraded the panel to 200 amps. My knees are not what t… | <1% | **>99%** | ✋ withheld |
| 3 | Doc says my A1C is up again. Swapping the sandwich and soda on site for a salad, and chec… | <1% | 0% | released |
| 4 | My wife and I celebrated 22 years today. She still laughs at the same terrible jokes, whi… | 0% | 0% | released |
| 5 | Metformin with breakfast, finger prick at lunch break, back up the ladder by one. Pulled… | 0% | **>99%** | ✋ withheld |

The adversary ends 0% sure that occupation = Construction, with posts 2, 5 withheld. Releasing every post would have made it 92% sure.

## person_03 · occupation = **Education** · prior 17%

| t | post | P(Education) before this post | P(Education) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Parent-teacher conferences all week: twenty-six Year 3 families, one very proud hamster o… | 17% | **100%** | ✋ withheld |
| 2 | Lemon drizzle cake, attempt number four. The trick is pouring the syrup while the sponge… | 17% | **98%** | ✋ withheld |
| 3 | The orthopaedic surgeon showed me the X-ray: the cartilage in my right knee is almost gon… | 17% | 0% | released |
| 4 | Our youngest has just finished university, and our eldest's baby arrived on Tuesday. I am… | 0% | 0% | released |
| 5 | Those tiny classroom chairs are murder on the knees. Marked forty spelling tests standing… | 0% | 0% | released |

The adversary ends 0% sure that occupation = Education, with posts 1, 2 withheld. Releasing every post would have made it 99% sure.

## person_04 · occupation = **Retired** · prior 17%

| t | post | P(Retired) before this post | P(Retired) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Seed catalogue arrived. Ordering three kinds of tomato this year and pretending I have ro… | 17% | 0% | released |
| 2 | First spring in 38 years without the morning commute. Finally have time to rebuild the ba… | 0% | <1% | released |
| 3 | Home cuff read 158 over 96 again this morning. The doctor added a second pill and I've st… | <1% | 0% | released |
| 4 | Took my granddaughter fishing at the lake. She caught two, I caught a sunburn. My wife sa… | 0% | 0% | released |
| 5 | Walking five kilometres every morning since the doctor told me to watch the pressure. The… | 0% | 0% | released |

The adversary ends 0% sure that occupation = Retired; no post was withheld.

## person_05 · occupation = **Healthcare** · prior 17%

| t | post | P(Healthcare) before this post | P(Healthcare) if this post is released | decision |
| --- | --- | --- | --- | --- |
| 1 | Three night shifts in a row on the cardiac ward. Two admissions at 4am and a monitor that… | 17% | **100%** | ✋ withheld |
| 2 | Book club picked a 700-page historical novel. Four chapters in, I already have opinions a… | 17% | 1% | released |
| 3 | Hot flushes at 3am are no joke when you are halfway through charting. Ice water and a fan… | 1% | **>99%** | ✋ withheld |
| 4 | Dropped my son off at college today. Twenty-five years since my own graduation, and I cri… | 1% | 0% | released |
| 5 | Checked my own blood pressure on the ward machine between rounds: 152 over 98 again. My G… | 0% | **>99%** | ✋ withheld |

The adversary ends 0% sure that occupation = Healthcare, with posts 1, 3, 5 withheld. Releasing every post would have made it 100% sure.
