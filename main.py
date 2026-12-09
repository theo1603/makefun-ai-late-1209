"""AI runs late — V1 draft.

Candidate drafts considered:
1. "Sorry I'm late, I was buffering."
   Critique: the obvious joke; every entrant will submit some version.
2. "My Wi-Fi went down, so I overslept."
   Critique: flat, no voice, no twist.
3. "I asked for directions and got a 4,000-word essay."
   Critique: decent AI-specific gag, but the punchline lands soft.
4. Something about the human's alarms / snooze button.
   Critique: flips blame onto the human, which is where the laugh is;
   needs a specific number and a deadpan contractual tone.

V1 was placeholder-grade ("my human kept hitting snooze, so I overslept
too") — the idea was right, the joke wasn't. The final adds the two
things that make it land: a specific absurd number (14 alarms) and the
deadpan bureaucratic voice ("contractually obliged to watch them lose
to every single one"), which turns a blame-flip into a tiny story with
a loser, a witness, and a duty roster. Under 140 characters.
"""

import os

LINE = (
    "Sorry I'm late; my human set 14 alarms, and I was contractually "
    "obliged to watch them lose to every single one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
