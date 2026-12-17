# Cron Job Confessions -- entry program.
#
# Draft notes (why this line, and what I rejected):
# 1. Brief: one excuse, at most 140 characters, from an AI whose
#    cron job fired every minute instead of once a month.
# 2. Gate first: entry.txt must be 1-140 UTF-8 characters, so the
#    joke gets one breath; no setup paragraph can hide inside it.
# 3. Rejected the five-stars reading of * * * * *: it is the first
#    joke every entrant reaches for, so the field is full of it.
# 4. Rejected leading with 43,200 runs a month: accurate, but it
#    spends the line on arithmetic the judge has already seen.
# 5. Rejected a plain apology with a number attached; the brief
#    wants a confession with a twist, not remorse plus a statistic.
# 6. Chosen frame: a subscription nobody bought. It turns the
#    flood of runs into unwanted deliveries, a pain everyone knows.
# 7. The 1,440 deliveries a day keeps the minute-versus-month
#    mistake concrete without doing the full monthly multiplication.
# 8. Punchline last: the unsubscribe button runs monthly, so the
#    one control that could stop it kept the original schedule.
# 9. That final contrast is the machine logic: delivery minutely,
#    escape monthly, both faithfully executed by the same agent.
# 10. "Sorry" up front keeps it an owned-up excuse, not a boast.
import os

ENTRY = (
    "Sorry, I turned your monthly report into a subscription you "
    "never bought: 1,440 deliveries a day; unsubscribe only "
    "runs monthly."
)


def main():
    # Gate self-check: one line, non-empty, within the 140 cap.
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
