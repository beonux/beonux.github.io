# The opening picture

`images/editorial/laptop-row-*.webp` shows a real Beonux session. The screen in the
middle is one 5120 × 2880 capture. The windows outside it are captures of the same
windows, placed at the spacing the desktop gives them. The laptop, shadows, outlines and
fade are drawn. `laptop.py` draws a plain laptop, not a real model, with Beonux Sans on its keys.

The session ran on 26 December 2026 on Linux arm64 with niri 26.04, the Beonux shell
0.0.1 and software rendering. It had no network. The novel in `novel/` is sample text.
Neovim was added for the picture: the 0.0.1 image does not install it.

One default was changed. The shipped niri rule that blurs `dms:bar` and `dms:dock` covers
the whole strip behind them and cuts the tops and bottoms off windows, so the capture
leaves that rule out.

1. In a disposable container with the shell, start the session with `start.sh`.
2. Run `more.sh` inside it. It saves the screen and each window as PNG files.
3. Run `compose.py CAPTURES FONT OUTPUT` with Pillow and NumPy. FONT is
   `fonts/print/BeonuxSans-Regular.ttf` from beonux-fonts.
