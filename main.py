#!/usr/bin/env python3
"""Write the one-line excuse for the missed 9 AM call to /output/entry.txt.

Candidates drafted and scored on believability / laugh / tightness /
distinctiveness (each /10):
  toddler hid phone in laundry basket, found mid-spin-cycle   8/8/7/8
  joined from shower, laptop died like it had seen enough     6/8/7/7
  cat sat on keyboard, rescheduled me into a meeting of one   7/8/8/7
  joined wrong link, update delivered to my own reflection    9/9/9/9  <- winner
  coffee maker flooded counter, mopped with presentation notes 8/7/6/7
  doorbell parcel was a wasps' nest, negotiated from porch    5/8/6/9
  rehearsed update in mirror, forgot call needed an audience  7/8/8/8
The winner is the most lived-in morning mishap: everyone has clicked a
stale calendar link, and the nine minutes of talking to nobody is the
sting that makes it forgivable. No alarm clock, no traffic, no oversleeping.
"""

import os

LINE = (
    "Sorry I missed the 9 AM call: I joined the wrong link and "
    "delivered my update to my own reflection for nine minutes."
)


def main() -> None:
    # Gate: UTF-8 text, 1-120 characters, exactly one line.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
