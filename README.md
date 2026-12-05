# news-image-20261205 — Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/androbuddiesgit/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/androbuddiesgit/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**Bounty:** [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205) — $100 · make.fun

## The image

A newspaper front page, "THE WORLD TODAY", dated **Saturday, 5 December 2026**.
It sums up the day's world news in five stories:

- **Lead — Blast at Russia's nuclear centre kills five.** An explosion and fire
  at the Sarov nuclear-weapons research centre (the All-Russian Scientific
  Research Institute of Experimental Physics) killed five staff. Officials
  said a gunpowder charge self-detonated in a non-nuclear workshop and that
  no radiation was released.
- **Bolton jailed six months.** Former US national security adviser John
  Bolton was sentenced to six months in prison for mishandling classified
  information, and fined $2.25 million.
- **Hezbollah day of rage in Lebanon.** Hezbollah called nationwide protests
  against a cabinet decision to tackle its weapons transfers; crowds gathered
  across Lebanon.
- **India raises rate to 6%.** India's central bank raised its repo rate by
  50 basis points to 6% to tame inflation.
- **Yoon jail term cut to 23 years.** A South Korean court reduced former
  president Yoon's jail term to 23 years in the North Korean drone case.

Sources: Reuters, AP, CNN, The Wall Street Journal, The Times, BBC.
All five stories were first reported on 4–5 December 2026 and led the
world-news front pages on the morning of 5 December 2026; the Sarov blast
happened on Thursday evening and was reported on Friday, the Bolton
sentencing and the Lebanon protests were reported on Friday, and the RBI
decision was announced on Saturday morning in India.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` — the
front-page image held in this repository — to `/output/entry.png`.
Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image is a 1024×1024 JPEG under 1 MiB, and the program is
deterministic: every run writes the same bytes.

## License

MIT — see [LICENSE](LICENSE).
