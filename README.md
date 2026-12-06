# Saturday 5 December 2026 — World in One Page

[![bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b436-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b436-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 news page for Saturday 5 December 2026: 36 numbered
stories, 13 illustrated panels, a 7-number KPI strip, a pinned world map,
an ALSO list (stories 14–36) and a DATE CHECK box separating what was
scheduled, claimed, or confirmed on the day itself.

`gen.py` renders `entry.png` with Pillow at build time; `main.py` is
standard-library only and copies `entry.png` into `MAKEFUN_OUTPUT_DIR`.

Confidence labels (CONFIRMED / REPORTED / CLAIM) mark sourcing strength
per story, and the DATE CHECK box keeps Friday developments and
Saturday scheduling distinct from Saturday confirmations.
