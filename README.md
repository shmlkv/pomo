# Pomo Badge

Pomodoro timer for LED Name Badge (LS32).

## Hardware

- LED Name Badge 11x44 (USB HID, vendorID 0x0416, productID 0x5020)

## Setup

```bash
# Clone
git clone --recursive https://github.com/YOUR_USERNAME/pomo-badge.git
cd pomo-badge

# Install dependencies (macOS)
brew install hidapi
pip install -r requirements.txt

# macOS: create symlink for hidapi
sudo ln -sf /opt/homebrew/lib/libhidapi.dylib /usr/local/lib/libhidapi.dylib
```

## Usage

```bash
# Start pomodoro (25 min work / 5 min rest)
python pomodoro.py

# Just clock
python clock.py
```

## How it works

- 25 min work countdown: `25:00 → 24:50 → ... → 00:00`
- Shows `REST`
- 5 min rest countdown: `05:00 → 04:50 → ... → 00:00`
- Shows `WORK`
- Repeat

Display updates every 10 seconds.

## Config

Edit `pomodoro.py`:

```python
WORK_MIN = 25        # work duration
BREAK_MIN = 5        # rest duration
UPDATE_INTERVAL = 10 # display refresh (seconds)
```

## Known issues

- `M1-8` briefly flashes on each display update — this is a firmware limitation, not fixable via software ([issue #13](https://github.com/jnweiger/led-name-badge-ls32/issues/13))
- Badge sleeps after ~10 sec without updates
- Requires USB connection to computer

## Credits

- [led-name-badge-ls32](https://github.com/jnweiger/led-name-badge-ls32) — badge communication library
