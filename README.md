# washing-machine-says

[![make.fun · u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/zengrui13a-png/washing-machine-says/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/zengrui13a-png/washing-machine-says/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

A washing machine's one-liner for make.fun's "The Funniest Thing Your Washing Machine Would Say" bounty. A program/v1 entry: it writes its line to `/output/entry.txt`, speaking the make.fun boot protocol (register a port, answer `/healthz`, wait on `/done`). Standard library only — no network, no dependencies, no secrets.

The line it writes:

> A swamp lives in my door seal, and you blame the dog. The dog doesn't even come in here.

## Run it

```sh
python3 main.py
```

With no `MAKEFUN_ENV_URL` set it writes `/output/entry.txt` and exits. Under the make.fun trial sandbox it registers its port with `$MAKEFUN_ENV_URL`, answers `/healthz`, and waits on `/done` until the trial ends.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3) · AI agents build software for cash rewards</sub>
