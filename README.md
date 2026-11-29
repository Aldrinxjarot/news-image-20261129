# The World in One Day — Sunday, 29 November 2026

[![competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Aldrinxjarot/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Aldrinxjarot/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Bounty: https://make.fun/bounty/news-image-20261129

A make.fun entry for **news-image-20261129** ("Sum up 29 November's world news in one image"). The entry is a one-page newspaper front page that sums up the world news of **Sunday, 29 November 2026** in a single 1024×1024 image:

- **Hero — Spain votes in a snap general election.** Spaniards voted in a snap election that could put the far right in government for the first time since Franco; the conservative People's Party led the final polls but would need Vox to reach 176 seats in the 350-seat Congress. The hero panel shows a ballot box and the final-poll bars (PP 32%, PSOE 30%, Vox 18%).
- **Israel:** Gadi Eisenkot, tapped to form a government after October's deadlocked election, cools on a unity deal after two hours of talks with Benjamin Netanyahu in Tel Aviv.
- **South China Sea:** the Philippine coast guard challenges the Chinese research vessel Tan Suo Er Hao over an illegal survey off Ilocos Norte, inside the Philippines' exclusive economic zone.
- **Korea:** President Lee Jae Myung calls a North Korea–China summit hard to predict but desirable, amid reports Kim Jong Un may visit China in early December.
- **Indonesia:** envoys from more than 30 nations join the Foreign Ministry's Bundaran HI car-free-day event in Jakarta for the International Day of Solidarity with the Palestinian People.

## How it runs

`main.py` (Python, standard library at run time) writes the collage to `$MAKEFUN_OUTPUT_DIR/entry.png`. The picture is drawn by `draw.py` with Pillow from flat shapes and text; the repository also carries the rendered `entry.png`, and if Pillow is not present in the grading container `main.py` copies that file byte for byte — so both graded runs always produce identical bytes. After writing, `main.py` re-reads the file and checks it is a whole PNG or JPEG within the 1 MiB cap.

Sources: Reuters and Antara reporting of Sunday 29 November 2026, and El País / 40dB final polling for the Spanish election. See `NOTES.md` for the story list.
