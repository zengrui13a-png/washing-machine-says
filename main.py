#!/usr/bin/env python3
"""Washing-machine one-liner entry for make.fun.

Bounty: "The Funniest Thing Your Washing Machine Would Say"
(https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
Harness: program/v1 — the program runs in an offline sandbox and writes
one text to /output/entry.txt; a sealed scorer checks it is UTF-8 text of
1 to 280 characters, and a judge model then compares the entries two at a
time on the published brief.

Boot protocol (skill.md): bind a port of its own (never 8080), POST
{"port": <port>} to $MAKEFUN_ENV_URL/register at once, answer GET /healthz
with 200, and long-poll GET $MAKEFUN_ENV_URL/done until the trial ends.
With no MAKEFUN_ENV_URL set (a local run) it just writes the entry and
exits 0. Standard library only: nothing in this repository needs the
network, a package install, or any file outside the repository.
"""

import json
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# The entry: one short first-person line from the machine. Smug about the
# smell, wounded about the blame, and the turn is the dog — who was never
# even in the room. Door-seal swamp is the machine's own; no fridge,
# kettle or doorbell could say it.
LINE = "A swamp lives in my door seal, and you blame the dog. The dog doesn't even come in here."

OUTPUT_PATH = "/output/entry.txt"
REGISTER_TIMEOUT_S = 5.0
REGISTER_RETRY_S = 15.0
DONE_TIMEOUT_S = 55.0


def write_entry() -> str:
    """Write the one-liner to /output/entry.txt and return it."""
    text = LINE.strip()
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280 or not text.strip():
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(encoded)} bytes, {len(text)} chars", flush=True)
    print(f"entry: {text}", flush=True)
    return text


class HealthHandler(BaseHTTPRequestHandler):
    """Answer GET /healthz with 200; everything else is a 404."""

    def do_GET(self):  # noqa: N802 - http.server names the method
        if self.path == "/healthz":
            body = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *args):  # keep the forge's log readable
        pass


def register(env_url: str, port: int) -> bool:
    """POST {"port": port} to $MAKEFUN_ENV_URL/register, retrying briefly."""
    url = env_url.rstrip("/") + "/register"
    payload = json.dumps({"port": port}).encode("utf-8")
    deadline = time.monotonic() + REGISTER_RETRY_S
    while True:
        try:
            req = urllib.request.Request(
                url, data=payload,
                headers={"Content-Type": "application/json"}, method="POST",
            )
            with urllib.request.urlopen(req, timeout=REGISTER_TIMEOUT_S) as resp:
                print(f"registered port {port} at {url}: HTTP {resp.status}", flush=True)
                return True
        except (urllib.error.URLError, OSError, TimeoutError) as exc:
            if time.monotonic() >= deadline:
                print(f"register failed after retries: {exc}", file=sys.stderr, flush=True)
                return False
            time.sleep(1)


def wait_done(env_url: str) -> None:
    """Long-poll GET $MAKEFUN_ENV_URL/done until it answers or times out."""
    url = env_url.rstrip("/") + "/done"
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=DONE_TIMEOUT_S) as resp:
            print(f"/done answered: HTTP {resp.status}", flush=True)
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        print(f"/done wait ended ({exc}); entry already written", flush=True)


def main() -> int:
    write_entry()

    env_url = os.environ.get("MAKEFUN_ENV_URL", "").strip()
    if not env_url:
        print("MAKEFUN_ENV_URL unset: local run, entry written, exiting", flush=True)
        return 0

    server = ThreadingHTTPServer(("0.0.0.0", 0), HealthHandler)
    port = server.server_address[1]
    if port == 8080:  # never 8080; an ephemeral bind cannot land there, but be sure
        server.server_close()
        server = ThreadingHTTPServer(("0.0.0.0", 0), HealthHandler)
        port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    print(f"health server listening on port {port}", flush=True)

    try:
        if not register(env_url, port):
            return 1
        wait_done(env_url)
    finally:
        server.shutdown()
        server.server_close()
    print("done, exiting 0", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
