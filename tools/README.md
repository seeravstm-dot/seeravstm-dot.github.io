# tools

`make-preview.py` regenerates `portfolio/preview.png`, the 1200×630 image that
link previews show when the portfolio URL is pasted into a chat.

```sh
python tools/make-preview.py portfolio/preview.png
```

Needs Pillow and the Segoe UI / Consolas fonts that ship with Windows. The
numbers on the card are not decoration — update them here when the repository
count or the test total changes.
