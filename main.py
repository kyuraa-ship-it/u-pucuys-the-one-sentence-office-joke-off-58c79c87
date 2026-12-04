#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Holds six candidate one-liners, scores each against the published judge
criteria (office-life fit first, then laugh turn, originality, clarity,
brevity), and writes the winner to /output/entry.txt.
"""
import os

CANDIDATES = [
    # stand-up screen-share betrayal
    "I said 'no blockers' at stand-up, forgetting my shared screen "
    "showed my search for 'how to tell your manager the deadline was "
    "fictional.'",
    # password rotation
    "IT made us change passwords every 30 days, so the whole office now "
    "uses the same password with the month stapled to it, and the month "
    "is doing all the security.",
    # all-hands Q&A
    "The all-hands Q&A ran long because someone asked a question that "
    "was actually four questions wearing a trench coat.",
    # CC thread escalation
    "I got CC'd on an email thread so old that the original sender has "
    "retired, changed careers, and now sells candles named after the "
    "project.",
    # corner office
    "I finally got the corner office: it's the corner of the open-plan "
    "floor where the air conditioning drips, so technically I also got "
    "a water feature.",
    # desk lunch
    "I ate lunch at my desk again, which my calendar calls 'focus time' "
    "and my keyboard calls 'seasoning.'",
]

# Judge criteria in published priority order, weighted to match:
# 1 office-life fit, 2 laugh turn, 3 originality, 4 clarity, 5 brevity.
OFFICE_WORDS = ("stand-up", "manager", "meeting", "email", "inbox",
                "coworker", "calendar", "desk", "office", "all-hands",
                "IT ", "screen", "CC'd")
CLICHES = ("could have been an email", "reply-all", "per my last email",
           "circle back", "synergy", "case of the mondays", "coffee",
           "printer", "final_v", "meetings about meetings", "trench coat")


def score(text):
    s = 0
    low = text.lower()
    # 1. plainly about office life
    s += 5 * sum(1 for w in OFFICE_WORDS if w.lower() in low)
    # 2. laugh turn: a quoted tell or a late pivot phrase
    if "'" in text:
        s += 4
    if any(p in low for p in ("forgetting", "technically", "actually",
                              "so technically", "which")):
        s += 3
    # 3. originality: penalize stock office gags
    s -= 6 * sum(1 for c in CLICHES if c in low)
    # 4. clarity: one sentence, moderate length
    if text.count(".") == 1 and text.endswith("."):
        s += 4
    # 5. brevity: shorter and sharper wins ties
    s += max(0, (199 - len(text)) // 40)
    return s


def main():
    ranked = sorted(CANDIDATES, key=lambda t: (-score(t), len(t)))
    line = ranked[0]
    assert 1 <= len(line) <= 199, len(line)
    assert line.strip(), "blank entry"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
