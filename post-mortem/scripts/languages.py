"""The words the post-mortem checks look for, merged from every file in the skill's `languages/` folder.

Each `<code>.json` there gives, per slot, a case-insensitive regular expression in its language (a stem such as
`refus\\w*` is allowed, which is why a translation can be more than a word list). `en.json` is required; any other
file adds its words to every slot. To add a language, copy `en.json` and translate the values; to drop one,
delete its file. No code changes either way.
"""
import glob
import io
import json
import os

DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "languages")
SLOTS = ("finding", "no_action", "gate", "no_proof", "after_reading", "no_destination", "zero", "open_ends")
MAPS = ("fields", "states", "recurrence_levels")


def load(folder=None):
    """{slot: 'a|b', fields: {name: 'a|b'}, states: {...}, recurrence_levels: {...}, codes: [...]}."""
    folder = folder or DIR
    paths = sorted(glob.glob(os.path.join(folder, "*.json")))
    codes = [os.path.basename(p)[:-5] for p in paths]
    if "en" not in codes:
        raise SystemExit("post-mortem languages: %s has no en.json, which is required" % folder)
    paths.sort(key=lambda p: os.path.basename(p) != "en.json")   # English first, so its words match first
    merged = {s: [] for s in SLOTS}
    merged.update({m: {} for m in MAPS})
    for path in paths:
        data = json.load(io.open(path, encoding="utf-8"))
        for s in SLOTS:
            if data.get(s):
                merged[s].append(data[s])
        for m in MAPS:
            for k, v in (data.get(m) or {}).items():
                merged[m].setdefault(k, []).append(v)
    missing = [k for k in ("what happened", "root cause", "action", "proof", "recurrence", "still open", "state")
               if k not in merged["fields"]]
    if missing:
        raise SystemExit("post-mortem languages: en.json lacks field(s) %s" % ", ".join(missing))
    out = {s: "|".join(v) for s, v in merged.items() if s in SLOTS}
    for m in MAPS:
        out[m] = {k: "|".join(v) for k, v in merged[m].items()}
    out["codes"] = sorted(codes)
    return out
