
from datetime import date, timedelta

TODAY = date(2026, 3, 1)

REPORTS = [
    ("R1", date(2026, 1, 5), 90, 0, date(2026, 2, 20)),
    ("R2", date(2026, 1, 20), 45, 14, None),
    ("R3", date(2025, 11, 10), 90, 0, None),
    # R4 was received on 1 January but acknowledged 20 days later.
    ("R4", date(2026, 1, 1), 90, 0, None),
]

def deadline(reported, policy_days, extension_days):
    return reported + timedelta(days=policy_days + extension_days)

def status(reported, policy_days, extension_days, patched):
    due = deadline(reported, policy_days, extension_days)

    if patched is not None:
        if patched <= due:
            return "PATCHED on time"
        else:
            late = (patched - due).days
            return f"PATCHED late by {late} days"

    left = (due - TODAY).days
    return f"OPEN, {left} days left" if left >= 0 else f"OVERDUE by {-left} days - publish"

for rid, rep, pol, ext, pat in REPORTS:
    print(f"{rid} due {deadline(rep, pol, ext)}  {status(rep, pol, ext, pat)}")

print("\nR4 acknowledgement test:")
received = date(2026, 1, 1)
acknowledged = date(2026, 1, 21)
print("Deadline from receipt:", deadline(received, 90, 0))
print("Deadline from acknowledgement:", deadline(acknowledged, 90, 0))
