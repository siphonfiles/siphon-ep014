"""English captions (SRT) for ep. 013 (Madoff): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep013.py -> episodes/publish/013-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep013_full.timeline.json")))
MAXC = 80

SHOW = [("one point seven billion dollars", "$1.7 billion"), ("the first of December, 2008", "1 December 2008"), ("forty-eight hundred", "4,800"),
        ("sixty-four point eight billion dollars", "$64.8 billion"), ("sixty-five billion dollars", "$65 billion"),
        ("sixty-five billion", "$65 billion"), ("a hundred dollars", "$100"), ("a hundred and ten", "$110"),
        ("next person's hundred", "next person's $100"), ("seventeen billion dollars", "$17 billion"),
        ("seven billion dollars", "$7 billion"), ("the tenth of December", "10 December"),
        ("one hundred and fifty years", "150 years"), ("seventeen to twenty billion dollars", "$17–20 billion"),
        ("seven point two billion dollars", "$7.2 billion"), ("one point seven billion dollars", "$1.7 billion"),
        ("five hundred and forty-three million", "$543 million"), ("fifteen point four billion dollars", "$15.4 billion"),
        ("one point eight million dollars", "$1.8 million"), ("seventy-three per cent", "73%"),
        ("five hundred thousand dollars", "$500,000"), ("sixteen thousand", "16,000"),
        ("four point three billion dollars", "$4.3 billion"), ("forty thousand nine hundred and thirty", "40,930"),
        ("a hundred and twenty-seven", "127"), ("half a million dollars", "$500,000"),
        ("two point two billion", "$2.2 billion"), ("nineteen billion dollars", "$19 billion"),
        ("ninety-four per cent", "94%"), ("eighty-two", "82"), ("six substantive", "six substantive")]

def chunks(text):
    for a, b in SHOW:
        text = text.replace(a, b)
    text = text.replace("J.P. ", "J.P.\u00a0")
    out = []
    for s in re.split(r"(?<=[.?!])\s+", text.strip()):
        while len(s) > MAXC:
            cut = [m.end() for m in re.finditer(r",\s", s) if 20 < m.end() < len(s) - 10]
            if not cut:
                break
            k = min(cut, key=lambda c: abs(c - len(s) / 2))
            out.append(s[:k].strip()); s = s[k:].strip()
        out.append(s)
    out = [c.replace("\u00a0", ". ") for c in out if c]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= 48:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged

cues = []
for b in tl["beats"]:
    if b["kind"] == "vo":
        cs = chunks(b["text"]); tot = sum(len(c) for c in cs); t0 = b["start"]; span = b["end"] - b["start"]
        for c in cs:
            dt = span * len(c) / tot; cues.append((t0, t0 + dt, c)); t0 += dt

def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

with open(os.path.join(ROOT, "episodes/publish/013-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
