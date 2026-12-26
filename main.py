#!/usr/bin/env python3
"""One Image Prompt That Always Works: two lines, 140 chars total."""
import os

LIMIT = 140
CANDIDATES = [
    "[subject] in use, window light, worn edges, dust motes, shallow depth, no text, no logos\nForced detail: a chipped corner catching light",
    "[subject], three-quarter view, overcast window light, scuffed surface, muted colors, no text\nForced detail: a thin scratch catching light",
    "[subject] mid-task, hands nearby, side light, worn texture, shallow depth, no logos\nForced detail: dust along the nearest edge",
    "[subject] close up, window light, fingerprints, soft shadow, muted background, no text\nForced detail: one smudged corner",
    "[subject] in a real room, daylight from one side, creased fabric nearby, no text\nForced detail: a frayed edge in focus",
]
SPECIFIC = ["in use", "window light", "worn", "dust", "chipped", "scuffed", "scratch", "fingerprints", "frayed", "no text"]


def score(text):
    """Reward concrete detail, a late twist, and dense wording."""
    if len(text) > LIMIT or "\n" not in text:
        return -10**9
    low = text.lower()
    detail = sum(3 for word in SPECIFIC if word in low)
    tail = text[len(text) * 2 // 3:]
    twist = 6 if "forced detail:" in tail.lower() else 0
    reusable = 6 if text.startswith("[subject]") and "in use" in low else 0
    generic = -8 * sum(w in low for w in ("stunning", "beautiful", "realistic", "8k"))
    density = len(set(low.replace("\n", " ").split())) / max(len(text), 1) * 12
    return detail + twist + reusable + generic + density


def main():
    winner = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
