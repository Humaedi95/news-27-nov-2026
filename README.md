# The World in One Day: Friday 27 November 2026

A newspaper-style front page summing up 27 November 2026's world news in one image.

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/Humaedi95/news-27-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/Humaedi95/news-27-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261127)

## How it works

`main.py` draws a deterministic 1024x1024 PNG with PIL: a masthead dated
"FRIDAY, 27 NOVEMBER 2026" and six story panels (Gaza, Kuwait, USA,
Black Friday, Ukraine, DR Congo), each with a region kicker, a headline,
a one-line summary, and a simple shape pictogram. No randomness, no clock,
no network. If PIL is unavailable at run time, it falls back to copying
the pre-rendered `entry.png` shipped in this repo, so both paths produce
identical bytes.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
