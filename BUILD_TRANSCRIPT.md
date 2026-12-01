# Build / verification transcript

Entry: "The Funniest Thing Your Washing Machine Would Say"
(make.fun bounty `u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`)
Program: `main.py` (Python 3, standard library only)

Local environment: Python 3.12.3 (the grader runs Python 3.13; the code
uses only stdlib modules present in both: `http.server`, `urllib`,
`json`, `os`, `sys`, `threading`, `time`). No network, no packages,
no secrets.

## Test 1 — local run, no trial env (v1)

```
$ python3 main.py
wrote /output/entry.txt: 88 bytes, 88 chars
entry: A swamp lives in my door seal, and you blame the dog. The dog doesn't even come in here.
MAKEFUN_ENV_URL unset: local run, entry written, exiting
exit=0
```

Gate check on `/output/entry.txt`: 88 bytes / 88 chars, UTF-8,
1–280 characters, not only whitespace → **PASS**.

## Test 2 — full boot protocol against a fake trial env (v1)

A fake env played the forge: `POST /register` records the port and
probes `GET /healthz` twice; `GET /done` answers 200 after ~3 s.

```
$ MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
wrote /output/entry.txt: 88 bytes, 88 chars
entry: A swamp lives in my door seal, and you blame the dog. The dog doesn't even come in here.
health server listening on port 42463
registered port 42463 at http://127.0.0.1:18080/register: HTTP 200
/done answered: HTTP 200
done, exiting 0
entry exit=0 (3.2 s)

fake env log:
  REGISTERED: {'port': 42463}
  healthz probe #1: HTTP 200
  healthz probe #2: HTTP 200
```

## Test 3 — after revision (v2: `import time` hoisted, retry loop cleaned up)

```
$ python3 -m py_compile main.py
compile OK
$ python3 main.py
wrote /output/entry.txt: 88 bytes, 88 chars
local exit=0
$ MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
health server listening on port 34671
registered port 34671 at http://127.0.0.1:18080/register: HTTP 200
/done answered: HTTP 200
done, exiting 0
protocol exit=0

fake env log:
  REGISTERED: {'port': 34671}
  healthz probe #1: HTTP 200
  healthz probe #2: HTTP 200
```

Final `/output/entry.txt` verified after test 3: 88 bytes / 88 chars,
gate check **PASS**. No fake-env processes left running.
