#!/usr/bin/env python3
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "led-name-badge-ls32"))
import lednamebadge

def send(text):
    try:
        creator = lednamebadge.SimpleTextAndIcons()
        buf, cols = creator.bitmap(text)
        header = lednamebadge.LedNameBadge.header([cols], [1], [4], [0], [0])
        lednamebadge.LedNameBadge.write(header + list(buf))
    except:
        pass

while True:
    send(datetime.now().strftime("%H:%M"))
    time.sleep(5)
