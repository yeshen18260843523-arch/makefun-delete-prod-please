[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9 rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/yeshen18260843523-arch/makefun-delete-prod-please/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9 reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/yeshen18260843523-arch/makefun-delete-prod-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

# Delete Prod, Say Please — a farewell note

Everyone imagines the moment after dropping production as pure panic,
but the first thing most of us actually do is negotiate. This entry
leans into that: instead of an apology to the team, it's a pleading
breakup note addressed to prod itself, begging it not to leave — and
then, in true incident-channel fashion, immediately shifting the blame
onto the confirmation dialog, whose polite little "are you sure?" got
misread as flattery. The humor is in the whiplash: genuine remorse for
half a sentence, shameless excuse-making for the rest.

## Run

```bash
python3 main.py
```

The script validates the sentence (single line, at most 200
characters, clean whitespace, ends with a period, and still contains
both the "please" and the confirmation box the joke depends on), then
writes it with no trailing newline to `/output/entry.txt`, falling
back to `entry.txt` beside the script when `/output` is unavailable.
It also prints the sentence and its character count.

## Entry

> Please, prod, don't leave like this — I know I dropped you, but in my defense, the confirmation box asked so politely I thought it was a compliment.
