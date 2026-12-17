#!/usr/bin/env python3
"""Checks a built card against its transcripts: every quote stands in its own buyer's transcript character for character; every count equals the number of different buyers in its block of the list of evidence, and its total equals the number of buyers in the line under the header; every "said the opposite" equals the buyers so marked in that block, and none of them is counted; the insights of each ring stand in the order of their counts; the summary of each ring lists the same headlines in the same order with the same counts, and its use is worded as references/rings.md gives it; each insight shows one to three quotes, each from another buyer and each in its block of the list of evidence; a detail line stands only under an insight of two or more buyers and has at most 15 words; the introduction has three to five sentences and at most 80 words, with the line under it that says it is no quote; no quote of several sentences has more than 80 words; no headline has more than 12 words, and no headline, detail line or introduction holds quotation marks; every label is one of the three, and only "Buyer said it" carries a count; each ring holds at most four insights, or five where the fourth and the fifth have the same count, and fewer than two only beside a "Missing information" block; the top quote of each ring is the quote of its first insight; the card holds at most five top quotes and a note of at most 90 words; the credit line, the note, the line under the header and the list of evidence are there; outside quotes and their translations the card holds no "most", "typically" or percentage, and "buyers" only in a count, the line under the header and the note; and no word of references/banned-words.md appears outside a quote, except the words the user's style guide allows.

Run: python3 scripts/check_card.py <card.html> 1=<copy of Buyer 1> 2=<copy of Buyer 2> 4=<copy of Buyer 4> [--allow "<word>"]
One plain-text copy per buyer, with the buyer's number. A number whose buyer dropped out is left out. Two transcripts of one buyer are joined into one copy first. --allow names one word of references/banned-words.md that the user's style guide allows, and may be repeated.
Prints: one line per failure, with what failed and where, or "No failures."; before it, one line that starts with "LOOK:" for each top quote from a buyer who already has one while another buyer of its group has none, which is right only where that other quote was passed over; the same for each insight that shows fewer quotes than it could; and one line that asks to read each detail line and the introduction against the list of evidence, which a script cannot judge; when the list it reads holds no entries, "NOT CHECKED: references/banned-words.md is empty", never "No failures."
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

LABELS = {"Buyer said it", "Internal", "Missing information"}
CREDIT = "Built on the 5 Rings of Buying Insight™ by Adele Revella, Buyer Persona Institute."
NOTE = "What this card can't promise."
PATTERN_WORDS = ("most", "typically", "percent", "percentage")
QUOTE_MARKS = '"“”«»'
VOID = ("br", "meta", "link", "img", "hr", "input")
SKIP = ("style", "script", "title")
MAX_QUOTE, MAX_HEADLINE, MAX_NOTE, MAX_TOP, MAX_INSIGHTS = 80, 12, 90, 5, 4
MAX_SHOWN, MAX_DETAIL, MAX_INTRO = 3, 15, 80
INTRO_LINE = "A summary in our words of points on this card. Not a quote."
BASIS = re.compile(r"Based on (\d+) (?:interviews?|sales calls?)(?: and (\d+) sales calls?)? with (\d+) buyers?\.")
COUNT = re.compile(r"^(\d+) of (\d+) buyers$")
OPPOSITE = re.compile(r"^(\d+) said the opposite$")


def norm(text):
    text = text.replace("’", "'").replace("‘", "'")
    for mark in QUOTE_MARKS:
        text = text.replace(mark, '"')
    return re.sub(r"\s+", " ", text).strip()


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.classes = (self.attrs.get("class") or "").split()
        self.kids = []

    def text(self, without=()):
        if self.tag in SKIP or any(c in without for c in self.classes):
            return ""
        return " ".join(k if isinstance(k, str) else k.text(without) for k in self.kids)

    def all(self, cls):
        found = []
        for k in self.kids:
            if not isinstance(k, str):
                if cls in k.classes:
                    found.append(k)
                found += k.all(cls)
        return found

    def tags(self, tag):
        found = []
        for k in self.kids:
            if not isinstance(k, str):
                if k.tag == tag:
                    found.append(k)
                found += k.tags(tag)
        return found


class Tree(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root = Node("root", [], None)
        self.here = self.root

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        node = Node(tag, attrs, self.here)
        self.here.kids.append(node)
        self.here = node

    def handle_endtag(self, tag):
        node = self.here
        while node.parent and node.tag != tag:
            node = node.parent
        if node.parent:
            self.here = node.parent

    def handle_data(self, data):
        self.here.kids.append(data)


def banned_list(path):
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").split("\n## The list", 1)
    if len(lines) < 2:
        return []
    return [l.strip("-* \t") for l in lines[1].splitlines() if l.strip("-* \t")]


def has_word(word, text):
    return re.search(r"(?<!\w)" + re.escape(word.lower()) + r"(?!\w)", text)


def plain(node):
    return norm(node.text()).replace('"', "").strip()


def read_arguments(arguments):
    card, copies, allowed, rest = None, {}, set(), list(arguments)
    while rest:
        item = rest.pop(0)
        pair = re.match(r"(\d+)=(.+)$", item, re.S)
        if item == "--allow" and rest:
            allowed.add(rest.pop(0).strip().lower())
        elif pair:
            number = int(pair.group(1))
            if number in copies:
                sys.exit(f"Buyer {number} is given twice: join the transcripts of one buyer into one copy.")
            copies[number] = Path(pair.group(2))
        elif card is None:
            card = Path(item)
        else:
            sys.exit(f"Give each copy with its buyer's number, such as 3={item}")
    if card is None or not copies:
        sys.exit(__doc__)
    return card, copies, allowed


def read_copy(number, path):
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        text = None
    if text is None or text.startswith("%PDF"):
        sys.exit(f"Buyer {number}: {path.name} is not plain text. Make a plain-text copy of it first.")
    if re.search(r"\d\d:\d\d[.,]\d{3}\s+-->", text):
        sys.exit(f"Buyer {number}: {path.name} still holds the time lines of captions. Make a plain-text copy without them first.")
    return norm(text).replace('"', "")


def sentences_of(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text) if s]


def ring_uses(path):
    if not path.exists():
        return []
    return [norm(l[5:]) for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("Use: ")]


def main():
    card_path, copies, allowed = read_arguments(sys.argv[1:])
    tree = Tree()
    tree.feed(card_path.read_text(encoding="utf-8"))
    card = tree.root
    material = {number: read_copy(number, path) for number, path in copies.items()}
    failures = []

    basis_nodes = card.all("basis")
    basis = norm(basis_nodes[0].text()) if basis_nodes else ""
    match = BASIS.search(basis)
    total = int(match.group(3)) if match else 0
    if not match:
        failures.append("Missing or misworded: the line under the header, \"Based on ... with ... buyers.\"")
    else:
        if total != len(material):
            failures.append(f"The line under the header says {total} buyers, and {len(material)} copies were given: one copy per buyer who is counted.")
        if 1 < total < 10 and "Fewer than 10 buyers" not in basis:
            failures.append("Fewer than 10 buyers, and the line under the header does not say so.")
        if total < 2:
            failures.append("A card needs at least two buyers.")

    def check_quote(node, name):
        text = plain(node)
        number = node.attrs.get("data-buyer", "")
        if not number.isdigit() or int(number) not in material:
            failures.append(f"{name} without a valid buyer number (data-buyer): {text[:90]}")
        elif text and text not in material[int(number)]:
            failures.append(f"{name} not in the transcript of Buyer {number} word for word: {text[:90]}")
        if len(text.split()) > MAX_QUOTE and len(sentences_of(text)) > 1:
            failures.append(f"{name} over {MAX_QUOTE} words and more than one sentence: {text[:90]}")
        return number

    quotes = card.all("quote")
    if not quotes:
        failures.append("No quote found on the card: is the class 'quote' still in the template?")
    for q in quotes:
        check_quote(q, "Quote")

    evidence = card.all("evidence")
    blocks, opposites, listed = {}, {}, {}
    if not evidence:
        failures.append("Missing: the list of evidence.")
    else:
        for block in evidence[0].all("ev"):
            buyers, against = [], []
            for q in block.all("ev-quote"):
                number = check_quote(q, "Quote in the list of evidence")
                (against if q.attrs.get("data-opposite") else buyers).append(number)
                if not q.attrs.get("data-opposite"):
                    listed.setdefault(block.attrs.get("id", ""), {})[number] = plain(q)
            if set(buyers) & set(against):
                failures.append(f"A buyer is counted and said the opposite in the same block of the list of evidence: {block.attrs.get('id', '')}")
            blocks[block.attrs.get("id", "")] = buyers
            opposites[block.attrs.get("id", "")] = against

    counts = card.all("count")
    if not counts:
        failures.append("No count found on the card.")
    for c in counts:
        text = norm(c.text())
        m = COUNT.match(text)
        if not m:
            failures.append(f"Count not written as \"9 of 12 buyers\": {text}")
            continue
        n, of = int(m.group(1)), int(m.group(2))
        if total and of != total:
            failures.append(f"Count \"{text}\": the card is based on {total} buyers.")
        buyers = blocks.get(c.attrs.get("data-ev", ""))
        if buyers is None:
            failures.append(f"Count \"{text}\" has no block in the list of evidence (data-ev).")
        elif len(buyers) != len(set(buyers)):
            failures.append(f"Count \"{text}\": a buyer stands twice in its block of the list of evidence.")
        elif len(set(buyers)) != n:
            failures.append(f"Count \"{text}\": its block in the list of evidence holds {len(set(buyers))} buyers.")

    shown = set()
    for o in card.all("opposite"):
        text = norm(o.text())
        m = OPPOSITE.match(text)
        key = o.attrs.get("data-ev", "")
        shown.add(key)
        if not m:
            failures.append(f"Not written as \"1 said the opposite\": {text}")
        elif len(set(opposites.get(key, []))) != int(m.group(1)):
            failures.append(f"\"{text}\": its block in the list of evidence holds {len(set(opposites.get(key, [])))} such buyers.")
    for key, against in opposites.items():
        if against and key not in shown:
            failures.append(f"The list of evidence holds a buyer who said the opposite, and the card does not show it: {key}")

    for h in card.all("headline"):
        text = norm(h.text())
        if '"' in text:
            failures.append(f"Headline holds quotation marks: {text}")
        if len(text.split()) > MAX_HEADLINE:
            failures.append(f"Headline over {MAX_HEADLINE} words: {text}")

    labels = card.all("label")
    if not labels:
        failures.append("No label found on the card.")
    for l in labels:
        if norm(l.text()) not in LABELS:
            failures.append(f"Label is not one of the three: {norm(l.text())}")
    for box in card.all("box"):
        label = norm(" ".join(l.text() for l in box.all("label")))
        has_count = bool(box.all("count"))
        if label == "Buyer said it" and not has_count:
            failures.append(f"\"Buyer said it\" without a count: {norm(box.text())[:70]}")
        if label in ("Internal", "Missing information") and has_count:
            failures.append(f"\"{label}\" with a count: {norm(box.text())[:70]}")

    intros = card.all("intro")
    paragraphs = intros[0].tags("p") if intros else []
    if not paragraphs:
        failures.append("Missing: the introduction.")
    else:
        text = norm(" ".join(p.text() for p in paragraphs))
        if len(text.split()) > MAX_INTRO:
            failures.append(f"Introduction over {MAX_INTRO} words: it has {len(text.split())}.")
        if not 3 <= len(sentences_of(text)) <= 5:
            failures.append(f"The introduction has {len(sentences_of(text))} sentences, not three to five.")
        if '"' in text:
            failures.append("The introduction holds quotation marks.")
        if INTRO_LINE not in norm(" ".join(l.text() for l in intros[0].all("intro-line"))):
            failures.append(f"Missing under the introduction: \"{INTRO_LINE}\"")

    looks = []
    for box in card.all("box"):
        shown_here = box.all("quote")
        name = norm(" ".join(h.text() for h in box.all("headline")))
        tags = box.all("count")
        m = COUNT.match(norm(tags[0].text())) if tags else None
        details = [norm(d.text()) for d in box.all("detail")]
        for d in details:
            if not m or int(m.group(1)) < 2:
                failures.append(f"A detail line under an insight that fewer than two buyers made: {name}")
            if '"' in d:
                failures.append(f"Detail line holds quotation marks: {d}")
            if len(d.split()) > MAX_DETAIL:
                failures.append(f"Detail line over {MAX_DETAIL} words: {d}")
        if not name or not m:
            if shown_here:
                failures.append(f"A quote in a box without a headline and a count: {norm(box.text())[:70]}")
            continue
        own = listed.get(tags[0].attrs.get("data-ev", ""), {})
        numbers = [q.attrs.get("data-buyer", "") for q in shown_here]
        if not numbers:
            failures.append(f"An insight without a quote: {name}")
        if len(numbers) > MAX_SHOWN:
            failures.append(f"More than {MAX_SHOWN} quotes: {name}")
        if len(numbers) != len(set(numbers)):
            failures.append(f"Two quotes from one buyer: {name}")
        for q in shown_here:
            if own.get(q.attrs.get("data-buyer", "")) != plain(q):
                failures.append(f"A quote that is not in the block of its insight in the list of evidence: {plain(q)[:70]}")
        if len(numbers) < min(MAX_SHOWN, len(own)):
            why = "the others name someone or run over the limit" if len(own) > 2 and len(numbers) < 2 else "the others add nothing or were passed over"
            looks.append(f"LOOK: {len(numbers)} of {len(own)} quotes shown, right only where {why}: {name}")

    rings = [s for s in card.tags("section") if s.all("explain")]
    uses = ring_uses(Path(__file__).resolve().parent.parent / "references" / "rings.md")
    if len(rings) != 5:
        failures.append(f"The card holds {len(rings)} rings, not five.")
    for number, ring in enumerate(rings, 1):
        boxes = ring.all("box")
        insights = [b for b in boxes if "gap" not in b.classes]
        gaps = [b for b in boxes if "gap" in b.classes]
        if len(insights) < 2 and not gaps:
            failures.append(f"Ring {number} holds fewer than two insights and no \"Missing information\" block.")
        expected = []
        for b in insights:
            tags = b.all("count")
            m = COUNT.match(norm(tags[0].text())) if tags else None
            expected.append((norm(" ".join(h.text() for h in b.all("headline"))), f"{m.group(1)} of {m.group(2)}" if m else "Internal"))
        summary = []
        for points in ring.all("points"):
            for item in points.tags("li"):
                summary.append((norm(item.text(without=("n",))), norm(" ".join(n.text() for n in item.all("n")))))
        if summary != expected:
            wrong = [s for s in summary if s not in expected] or [e for e in expected if e not in summary] or ["another order"]
            failures.append(f"Ring {number}: its summary does not match its insights: {wrong[0]}")
        use = norm(" ".join(u.text() for u in ring.all("use")))
        if len(uses) == 5 and number <= 5 and use != uses[number - 1]:
            failures.append(f"Ring {number}: its use is not worded as references/rings.md gives it.")
        order = []
        for b in insights:
            for c in b.all("count"):
                m = COUNT.match(norm(c.text()))
                if m:
                    order.append(int(m.group(1)))
        tie = len(insights) == len(order) == MAX_INSIGHTS + 1 and order[-1] == order[-2] > 1
        if len(insights) > MAX_INSIGHTS and not tie:
            failures.append(f"Ring {number} holds {len(insights)} insights: at most {MAX_INSIGHTS}, or {MAX_INSIGHTS + 1} where the last two have the same count of two or more.")
        if order != sorted(order, reverse=True):
            failures.append(f"Ring {number}: the insights do not stand in the order of their counts: {order}.")
    top = sum(len(t.all("quote")) for t in card.all("top"))
    if top > MAX_TOP:
        failures.append(f"The card holds {top} top quotes: at most {MAX_TOP}.")

    notes = card.all("note")
    note = norm(notes[0].text()) if notes else ""
    rest = norm(card.text(without=("quote", "ev-quote", "note")))
    if norm(CREDIT) not in rest:
        failures.append("Missing: the credit line.")
    if norm(NOTE) not in note:
        failures.append("Missing: the note.")
    elif len(note.split()) > MAX_NOTE:
        failures.append(f"Note over {MAX_NOTE} words: it has {len(note.split())}.")

    outside = rest.lower()
    own_words = norm(card.text(without=("quote", "ev-quote", "note", "translation"))).lower()
    for word in PATTERN_WORDS:
        if has_word(word, own_words):
            failures.append(f"The card speaks of a pattern outside a count: \"{word}\" outside a quote.")
    if "%" in own_words:
        failures.append("A percentage outside a quote.")
    narrow = norm(card.text(without=("quote", "ev-quote", "note", "translation", "count", "basis", "ev-head"))).lower()
    if has_word("buyers", narrow):
        failures.append("\"buyers\" outside a count, the line under the header and the note.")

    banned_file = Path(__file__).resolve().parent.parent / "references" / "banned-words.md"
    banned = banned_list(banned_file)
    for word in banned:
        if word.lower() in allowed:
            continue
        if has_word(word, outside + " " + note.lower()):
            failures.append(f"Banned word outside a quote: {word}")

    top_quotes = [plain(q) for t in card.all("top") for q in t.all("quote")]
    first_quotes = []
    used = set()
    for ring in rings:
        first = next((b for b in ring.all("box") if b.all("count") and b.all("quote")), None)
        if first is None:
            continue
        first_quotes.append(plain(first.all("quote")[0]))
        buyer = first.all("quote")[0].attrs.get("data-buyer", "")
        free = [b for b in blocks.get(first.all("count")[0].attrs.get("data-ev", ""), []) if b not in used]
        if buyer in used and free:
            print(f"LOOK: Buyer {buyer} has more than one top quote, and Buyer {free[0]} has none: {norm(first.all('headline')[0].text())}")
        used.add(buyer)
    if top_quotes != first_quotes:
        failures.append("The top quotes are not, in order, the quotes of the first insight of each ring.")

    for line in looks:
        print(line)
    print("LOOK: read each detail line and each sentence of the introduction against the list of evidence. A script cannot judge them.")
    for f in failures:
        print(f)
    if not banned:
        print("NOT CHECKED: references/banned-words.md is empty")
    elif not failures:
        print("No failures.")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
