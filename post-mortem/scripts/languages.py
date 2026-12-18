"""The words the post-mortem checks look for, merged from every file in the skill's `languages/` folder.

Each `<code>.json` there gives, per slot, a case-insensitive regular expression in its language (a stem such as
`refus\\w*` is allowed, which is why a translation can be more than a word list). `en.json` is required; any other
file adds its words to every slot. To add a language, copy `en.json` and translate the values; to drop one,
delete its file. No code changes either way.

Only the files directly in `languages/` are active. `languages/available/` holds the languages that ship with
the skill but are switched off; switch one on at first use:

    python scripts/languages.py list            active and available languages
    python scripts/languages.py enable nl       copy available/nl.json into languages/
    python scripts/languages.py disable nl      switch it off again; a file not yet in available/ moves there
                                                (en cannot be disabled)
"""
import glob
import io
import json
import os
import shutil
import sys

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


def codes_in(folder):
    return sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(folder, "*.json")))


def main(argv, folder=None):
    folder = folder or DIR
    available = os.path.join(folder, "available")
    if len(argv) < 2 or argv[1] not in ("list", "enable", "disable") or (argv[1] != "list" and len(argv) != 3):
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "list":
        print("active:    %s" % ", ".join(codes_in(folder)))
        print("available: %s" % (", ".join(c for c in codes_in(available) if c not in codes_in(folder)) or "none"))
        return 0
    code = argv[2]
    target = os.path.join(folder, code + ".json")
    if cmd == "enable":
        source = os.path.join(available, code + ".json")
        if not os.path.isfile(source):
            print("languages: no %s in %s; available: %s" % (code + ".json", available, ", ".join(codes_in(available)) or "none"))
            return 1
        shutil.copyfile(source, target)
        load(folder)
        print("languages: %s enabled; active: %s" % (code, ", ".join(codes_in(folder))))
        return 0
    if code == "en":
        print("languages: en is required and cannot be disabled")
        return 1
    if not os.path.isfile(target):
        print("languages: %s is not active" % code)
        return 1
    # A language of your own that is not in available/ yet moves there, so disabling never loses a file.
    keep = os.path.join(available, code + ".json")
    if os.path.isfile(keep):
        os.remove(target)
    else:
        os.makedirs(available, exist_ok=True)
        shutil.move(target, keep)
    print("languages: %s disabled; active: %s" % (code, ", ".join(codes_in(folder))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
