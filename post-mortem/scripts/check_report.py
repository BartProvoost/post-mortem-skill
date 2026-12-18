#!/usr/bin/env python3
"""Check a post-mortem report file against the finding format of Step 6, before it is delivered.

Why it exists: across 101 post-mortems on one machine, every report written while the findings were
being carried out without a go (26 of 26) dropped the per-finding fields, including the six written
after the Proof line had become required; and 9 reports numbered a finding that had no action or was
already closed. A rule in prose had already failed in that mode, so the format is checked instead.

    python check_report.py <report.md>

A finding is a block under a heading that names it, `### Finding 3: ...` (or the word in another language
with a file in `languages/`, such as `Bevinding 3`). Each block needs the seven field labels (What happened,
Root cause, Action, Proof, Recurrence, Still open, State; or their forms in any loaded language), each with text; State starts with proposed, executed (in <change>), rejected, parked or already closed.
The check refuses a block when:
  - a field is missing or empty;
  - the Proof line holds no command in backticks, no turn or entry reference (`#123`) and no plain
    statement that no proof can be named (the skill allows that statement, not silence);
  - the Still open line names no file it read and does not say *no destination: delivered as text*
    (the form for a setup with no project files);
  - the Action says none or already closed (those belong in the residue or the closed list);
  - the Action adds, loosens or changes a guard, gate, check, lint, hook or refusal and the block has no
    Class line naming CONTRACT, TIER or QUIRK (or n.a. with a reason).
It also refuses more than seven findings, and a file with no finding block and no zero-findings line.
And it refuses a report without an `## Open ends` section (or `## Open eindjes`) holding at least one
line, `none` included: Step 2 read 14 lists what the session left open, and a read
that only lives in prose gets skipped.

What stays judgement: whether the Proof was actually run, whether the cause is systemic, whether the
Class is right. Exit 0 when every block passes, 1 when one fails, 2 on a usage error.
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import languages  # noqa: E402

# The words come from `languages/*.json` (en.json required, any other language merged in), so a report in
# another language passes once its file is added, without a code change.
L = languages.load()
# `### Finding 3: ...`, or the bold line the skill's worked example uses (`> **Finding 1: ...**`)
HEAD = re.compile(r"(?im)^(?:#{2,4}\s+|>?\s*(?=\*\*))(?:\*\*)?(?:%s)\s*(\d+)\b.*$" % L["finding"])
# Still open: from a post-mortem of a long session, where a report proposed a log that an existing script
# already kept, because the step 4 still-open read was prose only. State: a state per finding, so findings
# can be grouped over all reports; before it, 24 of 302 reports on one machine had a state at all.
FIELDS = dict(L["fields"])
STATE_LABEL = FIELDS["state"]
STATE_OK = re.compile(r"(?i)^\W*(?:%s)\b" % "|".join(L["states"].values()))
NO_ACTION = re.compile(r"(?i)^\W*(?:n\.?a\.?|%s)\b" % L["no_action"])
GATE = re.compile(r"(?i)\b(?:%s)\b" % L["gate"])
CLASS = re.compile(r"(?i)\*{0,2}class\b[^\n]*?(?:\b(?:CONTRACT|TIER|QUIRK)\b|n\.?a\.?\W+\w+\s+\w+)")
PROOF_OK = re.compile(r"`[^`]+`|#\d+|(?i:\b(?:%s)\b)" % L["no_proof"])
# A path (with a slash or a file extension) in backticks, a plain *after reading <file>*, or the
# statement that the setup has no file to read (a chat without a project: the README promises the
# skill works there, and until 2026-11-17 this check refused every finding from one).
STILL_OPEN_OK = re.compile(r"`[^`]*(?:/|\.[a-z]{1,4})[^`]*`|(?i:%s)\s+\S+|(?i:\b(?:%s)\b)"
                           % (L["after_reading"], L["no_destination"]))
ZERO = re.compile(r"(?i)%s" % L["zero"])
OPEN_ENDS = re.compile(r"(?im)^#{2,4}\s+(?:%s)\b.*\n((?:(?!#{1,4}\s).*(?:\n|$))*)" % L["open_ends"])


def open_ends_problem(text):
    """One report problem when the Open ends section is missing or empty, else None."""
    m = OPEN_ENDS.search(text)
    if m is None:
        return "no ## Open ends section (Step 2 read 14; write none when nothing is open)"
    if not m.group(1).strip():
        return "the Open ends section is empty: list each item with its turn, or write none"
    return None


def field(block, name):
    """The text after a field label, up to the next label or the end of the line's paragraph; None if absent."""
    m = re.search(r"(?im)(?:^|\*\*|\s-\s|^\s*-\s*)\s*(?:\*\*)?(?:%s)(?:\*\*)?\s*[:.]\s*(?:\*\*)?(.*)" % FIELDS[name], block)
    return None if m is None else m.group(1).strip().strip("*").strip()


def blocks(text):
    heads = list(HEAD.finditer(text))
    out = []
    for k, h in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(text)
        body = text[h.end():end]
        cut = re.search(r"(?m)^#{1,3}\s+(?!.*(?:finding|bevinding)\s*\d)", body)   # a later section ends the block
        out.append((h.group(1), body[:cut.start()] if cut else body))
    return out


def problems(block):
    out = []
    got = {n: field(block, n) for n in FIELDS}
    for n, v in got.items():
        if v is None:
            out.append("no %s line" % n)
        elif not v:
            out.append("empty %s line" % n)
    if got["proof"] and not PROOF_OK.search(got["proof"]):
        out.append("Proof names no command in backticks, no #entry and no statement that it cannot be named")
    if got["still open"] and not STILL_OPEN_OK.search(got["still open"]):
        out.append("Still open names no file it read: quote a path with its line or heading, say "
                   "no existing mechanism after reading <file>, or, where the setup has no files, "
                   "no destination: delivered as text")
    if got["state"] and not STATE_OK.search(got["state"]):
        out.append("State starts with none of proposed, executed in <change>, rejected, parked or already closed")
    if got["action"] and NO_ACTION.search(got["action"]):
        out.append("Action is none or already closed: move it to the residue or the closed list")
    if got["action"] and GATE.search(got["action"]) and not CLASS.search(block):
        out.append("Action touches a check or gate and the block has no Class line (CONTRACT, TIER, QUIRK, or n.a. with a reason)")
    return out


NUMBERED = re.compile(r"(?m)^#{2,4}\s+\**\s*([^\W\d_][^\W\d_ ]*)\s+1\b")


def language_hint(text, folder=None):
    """A hint when the report numbers its findings with a word no active language knows (`### Befund 1`),
    naming the language in `languages/available/` that knows it, or how to add one; None otherwise."""
    words = sorted({w for w in NUMBERED.findall(text) if not HEAD.search("### %s 1" % w)})
    if not words:
        return None
    available = os.path.join(folder or languages.DIR, "available")
    hits = []
    for code in languages.codes_in(available):
        try:
            data = languages.json.load(io.open(os.path.join(available, code + ".json"), encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if any(re.fullmatch(r"(?i)(?:%s)" % data.get("finding", "^$"), w) for w in words):
            hits.append(code)
    if hits:
        return ("the findings are numbered as %s, a language that is available but not switched on: run "
                "`python scripts/languages.py enable %s`" % (", ".join(words), hits[0]))
    return ("the findings are numbered as %s, which no active language knows (active: %s): copy "
            "`languages/en.json` to `languages/<code>.json` and translate it, or write the labels in English"
            % (", ".join(words), ", ".join(L["codes"])))


def check(text):
    """(n_blocks, [(finding number, [problems])], [file-level problems])."""
    bl = blocks(text)
    per = [(num, problems(body)) for num, body in bl]
    top = []
    if not bl and not ZERO.search(text):
        top.append("no finding block (### Finding N) and no zero-findings line")
        hint = language_hint(text)
        if hint:
            top.append(hint)
    if len(bl) > 7:
        top.append("%d findings, the cap is seven" % len(bl))
    return len(bl), per, top


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        text = io.open(argv[1], encoding="utf-8").read()
    except OSError as e:
        print("check_report: %s" % e)
        return 2
    n, per, top = check(text)
    oe = open_ends_problem(text)
    if oe:
        top = top + [oe]
    bad = 0
    for num, probs in per:
        for p in probs:
            print("finding %s: %s" % (num, p))
        bad += bool(probs)
    for p in top:
        print("report: %s" % p)
    print("check_report: %d of %d findings pass%s" % (n - bad, n, "" if not top else ", %d report problem(s)" % len(top)))
    return 0 if not bad and not top else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
