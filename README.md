# Deny Everything: The Cat on the Keyboard

[![make.fun](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rinu2347-max/cat-keyboard-deny-2/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rinu2347-max/cat-keyboard-deny-2/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A chubby orange tabby sits squarely on a laptop keyboard with both front paws raised in surrender, staring at the camera with the most innocent face imaginable — while the document behind it is a scribbled disaster, the coffee is spilled, the mouse is upside down, and sticky notes are flying. A single-frame, text-free flat illustration drawn entirely in code with PIL (supersampled at 2048×2048, downscaled to 1024×1024).

## Run

```bash
python3 main.py            # copies entry.png to $MAKEFUN_OUTPUT_DIR or /output/entry.png
python3 draw.py            # optional: regenerate entry.png from scratch (requires Pillow)
```

## Verification

- `entry.png` is a **1024×1024** RGB PNG (supersampled at 2048×2048 in
  `draw.py`, downscaled with Lanczos) and must stay **≤ 1 MiB**
  (1,048,576 bytes). Current build: 540,370 bytes.
- Quick check after regenerating:

  ```bash
  python3 draw.py   # prints "wrote .../entry.png: 1024x1024, <N> bytes"
  ls -l entry.png   # confirm <N> <= 1048576
  ```

- `main.py` is stdlib-only: it validates the PNG signature, then copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (creating the directory if
  needed), falling back to `/output/entry.png` when the variable is unset.
  Test it without touching the real output path:

  ```bash
  MAKEFUN_OUTPUT_DIR=/tmp/cat-test python3 main.py
  cmp entry.png /tmp/cat-test/entry.png && echo identical
  ```

## Troubleshooting

- **`ModuleNotFoundError: No module named 'PIL'`** — only `draw.py` needs
  Pillow (`pip install Pillow`); `main.py` runs on the stdlib alone, so the
  pre-rendered `entry.png` still copies fine without it.
- **`error: ... is not a valid PNG`** — `entry.png` is missing/corrupt or was
  replaced with a non-PNG file; regenerate it with `python3 draw.py`.
- **Output landed in `/output` instead of the expected folder** —
  `MAKEFUN_OUTPUT_DIR` was not set in that shell; export it first
  (`export MAKEFUN_OUTPUT_DIR=/path/to/output`) and re-run `python3 main.py`.
- **File grew past 1 MiB after editing `draw.py`** — keep the final resize at
  1024×1024 with `optimize=True`; heavy noise/gradients inflate PNG size, so
  prefer flat fills and soft (blurred) shadows.
