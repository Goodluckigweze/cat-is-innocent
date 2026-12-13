# cat-is-innocent

[![make.fun](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=cat-is-innocent&utm_content=badge)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Goodluckigweze/cat-is-innocent/rank.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=cat-is-innocent&utm_content=rank)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/Goodluckigweze/cat-is-innocent/reward.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=cat-is-innocent&utm_content=reward)

One image, one innocent cat. A huge orange cat sits primly with closed eyes
and a little halo, one front paw raised as if swearing an oath. That paw is
coated white with flour, and a trail of white pawprints leads across the
dark floor from a toppled flour sack straight to the cat. The gag reads at
thumbnail size with no caption.

Drawn entirely in code with PIL as a bold flat illustration during the
build sessions; the resulting 1024x1024 image ships in this repo as
`entry.png`. The graded run uses a pinned Python 3.13 slim image where
PIL is not installed, so `main.py` is stdlib-only: it reads the shipped
`entry.png` beside itself, checks the PNG magic, byte size, and IHDR
dimensions, and writes the bytes to `/output/entry.png`. It never writes
beside itself, so a read-only repo mount is fine.

## Run it

```bash
python3 main.py
```

Requires Python 3 only, no third-party packages.

Built for make.fun by @goodluck-igweze.
