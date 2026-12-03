[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/indraHA01/makefun-news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/indraHA01/makefun-news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

# The World in One Day — Thursday 3 December 2026

A one-page broadsheet front page summing up the world's news of **Thursday 3 December 2026**, drawn entirely in code — no photos, no AI image model, every pixel rendered by `gen.py` with Pillow.

## The image

- **Lead — Kyiv under fire.** Russian drones hit the German embassy and the National Opera House — 17 killed across Ukraine, a day after shrapnel hit the British ambassador's home.
- **Kim in Beijing.** First state visit to China in 44 years; summit with Xi Jinping. He heads home on Thursday.
- **Iran 'used Starlink'.** Tehran used SpaceX satellites in strikes on US forces, the Washington Post reports.
- **UN: Israel war crimes.** UN report: reasonable grounds Israel committed war crimes in Lebanon.
- **Court weighs rifle bans.** US Supreme Court weighs bans on assault-style rifles.
- **EU boards shadow fleet.** EU force boards a suspected Russian shadow-fleet tanker in the Arabian Sea.
- **Also today:** Trump calls Israel's Eisenkot on Iran; Pentagon says China tested a space weapon; US stocks fall.

All stories as reported on 3 December 2026 (Reuters, BBC, NYT, Washington Post).

## How it works

- `gen.py` — renders `entry.png` (1024×1024, ~98 KB): masthead naming the day, one lead story with a drawn night scene over Kyiv, three pictogram story panels, two wide panels and a news ticker. Run it with `python3 gen.py`.
- `main.ts` — the entry program (Node 22, standard library only). It copies `entry.png` to `/output/entry.png`, deterministically — same bytes on every run — and warns on stderr if the image ever breaks the gate limits (1 MiB, 1024×1024).

## Check locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Entry for the [make.fun](https://make.fun/c/news-image-20261203) competition `news-image-20261203`.
