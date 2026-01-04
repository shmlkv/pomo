#!/usr/bin/env python3
"""
Pomodoro Timer - Round numbers, updates every 10 sec
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "led-name-badge-ls32"))
import lednamebadge

WORK_MIN = 25
BREAK_MIN = 5
UPDATE_INTERVAL = 10

def send(text):
    try:
        creator = lednamebadge.SimpleTextAndIcons()
        buf, cols = creator.bitmap(text)
        header = lednamebadge.LedNameBadge.header([cols], [1], [4], [0], [0])
        lednamebadge.LedNameBadge.write(header + list(buf))
        return True
    except:
        return False

def countdown(minutes, label):
    total = minutes * 60
    print(f"{label}: {minutes} min")

    while total > 0:
        mins = total // 60
        secs = total % 60
        # :: = escaped colon
        text = f"{mins:02d}::{secs:02d}"
        send(text)
        print(f"  {mins:02d}:{secs:02d}")

        wait = min(UPDATE_INTERVAL, total)
        time.sleep(wait)
        total -= wait

def pomodoro():
    cycle = 1
    while True:
        print(f"\n=== Cycle {cycle} ===")

        # Work phase
        countdown(WORK_MIN, "WORK")
        send("REST")
        print("REST!")
        time.sleep(3)

        # Rest phase
        countdown(BREAK_MIN, "REST")
        send("WORK")
        print("WORK!")
        time.sleep(3)

        cycle += 1

if __name__ == "__main__":
    try:
        print(f"Pomodoro: {WORK_MIN}min work / {BREAK_MIN}min break")
        pomodoro()
    except KeyboardInterrupt:
        print("\nStopped")
        send("BYE")
