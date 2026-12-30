"""Talks to Claude from GitHub Actions, without a stored key. The same way as OVOS Klondike Nugget does it."""
import json
import os
import urllib.error
import urllib.request

MODEL = os.environ.get("CLAUDE_MODEL") or "claude-opus-5-6"
spent = [0, 0]      # tokens in and out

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
        raise SystemExit(f"{url.split('/v1/')[-1]} answered {why.code}: {why.read().decode()[:400]}")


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
    answer = post("https://api.anthropic.com/v1/messages", {
        "model": MODEL, "max_tokens": 16000, "system": style, "messages": [{"role": "user", "content": task}],
        "output_config": {"format": {"type": "json_schema", "schema": schema}}},
        **{"authorization": f"Bearer {sign_in()}", "anthropic-version": "2026-10-21"})
    spent[0] += answer["usage"]["input_tokens"]
    spent[1] += answer["usage"]["output_tokens"]
    if answer["stop_reason"] != "end_turn":
        raise SystemExit(f"Claude stopped early: {answer['stop_reason']}")
    return json.loads([b["text"] for b in answer["content"] if b["type"] == "text"][-1])
