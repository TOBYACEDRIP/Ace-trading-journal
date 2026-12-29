#!/usr/bin/env python3
"""Mechanical checks for page copy. Works on story.md, .txt or .html.
   python copycheck.py story.md            check
   python copycheck.py story.md --headlines   print only the headlines, to read as a story
It finds habits, not quality. Read the page aloud as well."""
import re, sys, html, statistics

LIFT = """seamless seamlessly effortless effortlessly unlock unlocks unleash elevate elevates supercharge empower empowers streamline streamlined
revolutionize revolutionise revolutionary game-changing game-changer cutting-edge state-of-the-art robust leverage delve harness next-level next-gen all-in-one world-class
reimagined reimagine transform transformative innovative innovation solution solutions synergy holistic best-in-class turnkey frictionless hassle-free one-stop ultimate powerful""".split()
PHRASES = [r"say goodbye to", r"imagine a world", r"in today'?s (fast|digital|world|busy)", r"whether you'?re an? ", r"not just [^.\n]{2,40}, (but|it)", r"it'?s not (just )?about", r"isn'?t just",
           r"take your [^.\n]{2,30} to the next level", r"look no further", r"the power of", r"at your fingertips", r"we'?ve got you covered", r"more than just", r"designed to help", r"built for the modern", r"like never before", r"trusted by (thousands|millions)"]
WEAK_BTN = {"submit", "click here", "learn more", "get started", "read more", "sign up", "go", "ok", "send"}
CLAIM = r"(\b\d[\d,.]*\s?(%|x|times|k\+?|m\+?|users|customers|creators|teams|people|companies|hours|minutes)\b|\b(the (world'?s )?(first|only)|fastest|the best|leading|no\. ?1|number one|award|guaranteed?|free forever|unlimited)\b)"

def read(path):
    s = open(path, encoding="utf-8").read(); heads, body, btn = [], [], []
    if re.search(r"<(html|body|section|main|h1)\b", s, re.I):
        s = re.sub(r"(?is)<(script|style|svg|template|head)\b.*?</\1>", " ", s); clean = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
        heads = [clean(m[1]) for m in re.findall(r"(?is)<(h[1-3])\b[^>]*>(.*?)</\1>", s)]; btn = [clean(m[1]) for m in re.findall(r"(?is)<(button|a)\b[^>]*>(.*?)</\1>", s)]
        body = [clean(m[1]) for m in re.findall(r"(?is)<(p|li|dd|dt|label|figcaption|small)\b[^>]*>(.*?)</\1>", s)]
    elif re.search(r"\*\*(Headline|Text|Button|Small print):\*\*", s):
        for m in re.finditer(r"^>\s*\*\*(Headline|Text|Button|Small print):\*\*\s*(.*(?:\n>(?!\s*\*\*).*)*)", s, re.M):
            t = re.sub(r"\n>\s?", " ", m[2]).strip()
            if t and t not in ("-", "none", "None"): {"Headline": heads, "Button": btn}.get(m[1], body).append(t)
        t = s.split("## Every other word")[-1].split("## Claims")[0] if "## Every other word" in s else ""
        body += [r.split("|")[2].strip() for r in t.splitlines() if r.count("|") >= 3 and "---" not in r and r.split("|")[2].strip() not in ("", "Text")]
    else: body = [l for l in s.splitlines() if l.strip()]
    return s, [h for h in heads if h], [b for b in body if b], [b for b in btn if b]

def syl(w): w = re.sub(r"[^a-z]", "", w.lower()); return max(1, len(re.findall(r"[aeiouy]+", re.sub(r"e$", "", w)))) if w else 0

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    raw, heads, body, btn = read(sys.argv[1])
    if "--headlines" in sys.argv: print("\n".join(heads)); return
    allt = heads + body + btn; text = "\n".join(allt); low = text.lower().replace("\u2019", "'"); out = []
    def say(kind, msg): out.append((kind, msg))
    words = re.findall(r"[A-Za-z\u00c0-\u024f'\u2019-]+", text); lift = [w for w in LIFT if re.search(r"\b" + re.escape(w) + r"\b", low)]
    if lift: say("change", "Empty words: " + ", ".join(lift) + ". Say what actually happens instead.")
    for p in PHRASES:
        m = re.search(p, low)
        if m: say("change", f'Stock phrase: "{m[0]}"')
    if "!" in text: say("change", f"{text.count('!')} exclamation mark(s).")
    if re.search(r"\w'\w", text): say("change", "Straight apostrophes. Use \u2019 on the page.")
    d = len(re.findall(r"\s[\u2014\u2013]\s|\u2014", text))
    if d > 2: say("look", f"{d} long dashes. Try full stops.")
    for h in heads:
        n = len(h.split())
        if n > 10: say("look", f'Long headline ({n} words): "{h}"')
        if sum(w[:1].isupper() for w in h.split()) > max(2, n * .7) and n > 3 and not h.isupper(): say("look", f'Title Case Headline: "{h}"')
    tri = [t for t in allt if re.fullmatch(r"\W*\w+[,.] \w+[,.] (and )?\w+[.]?", t)]
    if len(tri) > 1: say("look", f"{len(tri)} lines are a list of three. One is a rhythm, two is a habit.")
    for b in {b.lower().strip(" .") for b in btn} & WEAK_BTN: say("change", f'Button "{b}" does not say what happens.')
    acts = {}; [acts.__setitem__(b.lower().strip(), acts.get(b.lower().strip(), 0) + 1) for b in btn]
    sents = [x for x in re.split(r"(?<=[.?!])\s+|\n", " \n".join(body)) if len(x.split()) > 1]; L = [len(x.split()) for x in sents]
    if L:
        for x in sents:
            if len(x.split()) > 26: say("look", f'Long sentence ({len(x.split())} words): "{x[:80]}\u2026"')
        if len(L) > 8 and statistics.pstdev(L) < 2.6: say("look", "Sentences are all about the same length. Mix short and long.")
        sy = sum(syl(w) for w in words); grade = .39 * (sum(L) / len(L)) + 11.8 * (sy / max(1, len(words))) - 15.59
        if grade > 8: say("look", f"Reads at about grade {grade:.0f}. Aim for 5 to 7. (English only.)")
    you, we = len(re.findall(r"\byou(r|rs|'\w+)?\b", low)), len(re.findall(r"\b(we|our|us|we'\w+)\b", low))
    if we > you and we > 2: say("look", f'"We" {we} times, "you" {you}. Turn it round.')
    claims = sorted({m[0].strip() if isinstance(m, tuple) else m for m in re.findall(CLAIM, text, re.I)}); lines = [t for t in allt if re.search(CLAIM, t, re.I)]
    table = raw.split("## Claims")[-1] if "## Claims" in raw else None
    for t in lines[:20]: say("prove", f'"{t[:90]}"')
    if lines and table is not None and len([r for r in table.split("##")[0].splitlines() if r.count("|") >= 4]) <= 2: say("change", "There are claims on the page and the claims table is empty.")
    if re.search(r"lorem|\[[a-z ]+\]|\bTODO\b|\bTBD\b", text, re.I): say("change", "Placeholder text left in.")
    print(f"{len(heads)} headlines, {len(words)} words, {len(btn)} buttons and links\n")
    for k, t in (("change", "CHANGE"), ("look", "LOOK AGAIN"), ("prove", "PROVE (each needs a source in the claims table)")):
        q = [m for a, m in out if a == k]
        if q: print(t); [print("  -", m) for m in q]; print()
    if not out: print("Nothing mechanical to fix. Now read it aloud.\n")
    print("THE HEADLINES, AS A STORY"); [print("  ", h) for h in heads]; sys.exit(1 if any(a == "change" for a, _ in out) else 0)
main()
