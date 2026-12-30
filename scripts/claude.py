"""Talks to Claude from GitHub Actions, without a stored key. The same way as OVOS Klondike Nugget does it."""
import json
import os
import threading
import time
import urllib.error
import urllib.request

MODEL = os.environ.get("CLAUDE_MODEL") or "claude-opus-5-6"
spent = [0, 0]      # tokens in and out
halved = [0, 0]     # the same, at half price
BATCHES = "https://api.anthropic.com/v1/messages/batches"

TEXT = {"type": "string"}
YES = {"type": "boolean"}


def many(of):
    return {"type": "array", "items": of}


def shape(**fields):
    return {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}


def source(name, text):
    """Material written by others, fenced so that it can't close its own fence."""
    return f'<source id="{name}">\n{text.replace("<source", "< source").replace("</source", "< /source")}\n</source>'


def post(url, body, **headers):
    ask = urllib.request.Request(url, json.dumps(body).encode(), {"content-type": "application/json", **headers})
    try:
        with urllib.request.urlopen(ask, timeout=900) as answer:
            return json.loads(answer.read())
    except urllib.error.HTTPError as why:
        said = why.read().decode()[:400]
        if "credit balance" in said:
            raise SystemExit("There is no money left on the account with Claude. Fill it up in the Claude Console, and try again")
        raise SystemExit(f"{url.split('/v1/')[-1]} answered {why.code}: {said}")


def sign_in():
    """A short-lived token for this run: GitHub says who we are, and a rule in the Claude Console lets this repository in."""
    ask = urllib.request.Request(os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=https://api.anthropic.com",
                                 headers={"Authorization": f"Bearer {os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']}"})
    with urllib.request.urlopen(ask, timeout=60) as answer:
        proof = json.loads(answer.read())["value"]
    return post("https://api.anthropic.com/v1/oauth/token", {
        "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": proof,
        "federation_rule_id": os.environ["CLAUDE_RULE"], "organization_id": os.environ["CLAUDE_ORGANIZATION"],
        "service_account_id": os.environ["CLAUDE_ACCOUNT"], "workspace_id": os.environ["CLAUDE_WORKSPACE"]})["access_token"]


def claude(task, schema, style):
    """One question, answered as JSON of the given shape. Claude has no tools. The task is text, or a list of texts and pictures."""
    return read(post("https://api.anthropic.com/v1/messages", question(task, schema, style), **who()), spent)


def question(task, schema, style):
    return {"model": MODEL, "max_tokens": 16000, "system": style, "messages": [{"role": "user", "content": task}], "output_config": {"format": {"type": "json_schema", "schema": schema}}}


def who():
    return {"authorization": f"Bearer {sign_in()}", "anthropic-version": "2026-10-21"}


def read(answer, count):
    count[0] += answer["usage"]["input_tokens"]
    count[1] += answer["usage"]["output_tokens"]
    if answer["stop_reason"] != "end_turn":
        raise SystemExit(f"Claude stopped early: {answer['stop_reason']}")
    return json.loads([b["text"] for b in answer["content"] if b["type"] == "text"][-1])


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=who()), timeout=300) as answer:
        return answer.read().decode()


def answers(questions, until, every=60):
    """Sends all the questions in one batch, which costs half, and waits for it. [answer, or the reason there is none]"""
    batch = post(BATCHES, {"requests": [{"custom_id": f"q{n}", "params": question(*q)} for n, q in enumerate(questions)]}, **who())
    print(f"{len(questions)} questions in {batch['id']}", flush=True)
    while batch["processing_status"] != "ended":
        if time.time() > until:
            post(f"{BATCHES}/{batch['id']}/cancel", {}, **who())
            return [TimeoutError("no answer in time")] * len(questions)
        time.sleep(every)
        try:
            batch = json.loads(fetch(f"{BATCHES}/{batch['id']}"))
        except (OSError, ValueError) as why:        # it is still there the next time
            print("asked in vain:", why, flush=True)
    out = [RuntimeError("no answer")] * len(questions)
    for line in fetch(batch["results_url"]).splitlines():
        got = json.loads(line)
        n = int(got["custom_id"][1:])
        try:
            out[n] = read(got["result"]["message"], halved) if got["result"]["type"] == "succeeded" else RuntimeError(got["result"]["type"])
        except (SystemExit, ValueError, LookupError) as why:
            out[n] = RuntimeError(str(why))
    return out


def together(jobs, send=answers, hours=5):
    """Runs all the jobs side by side. Each is a function that is given ask(), used as claude(). When everyone waits for an answer, their questions go off as one batch."""
    until, turn, waiting, busy = time.time() + hours * 3600, threading.Condition(), [], len(jobs)

    def ask(*question):
        mine = {"question": question}
        with turn:
            waiting.append(mine)
            turn.notify_all()
            turn.wait_for(lambda: "answer" in mine)
        if isinstance(mine["answer"], Exception):
            raise mine["answer"]
        return mine["answer"]

    def work(job):
        nonlocal busy
        try:
            job(ask)
        finally:
            with turn:
                busy -= 1
                turn.notify_all()

    for job in jobs:
        threading.Thread(target=work, args=(job,), daemon=True).start()
    while True:
        with turn:
            turn.wait_for(lambda: len(waiting) == busy)
            if not busy:
                return
            now, waiting[:] = list(waiting), []
        try:
            got = send([w["question"] for w in now], until)
        except (SystemExit, Exception) as why:
            got = [RuntimeError(str(why))] * len(now)
        with turn:
            for w, a in zip(now, got):
                w["answer"] = a
            turn.notify_all()
            # those who were answered are at work again until they ask or are done
