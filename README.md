# news-image-20261125 — b33 heroalt

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b33-heroalt/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b33-heroalt/reward.svg)](https://make.fun/bounty/news-image-20261125)

One-page front page summing up world news on **Wednesday 25 November 2026**:
50 stories across 10 regions.

## Hero trio

1. **Trump tariffs** — new duties on 14 trading partners, China at 20%.
2. **AI chip selloff** — Kospi crashes 6.16% to 4,697.51; Samsung −9.87%,
   SK Hynix −11.05%.
3. **Shenzhou-24** — first foreign astronaut aboard China's Tiangong station:
   Muhammad Zeeshan Ali of Pakistan.

Plus 47 more stories: Gaza, the Cairo tanker fire (31 dead), 76 hostages freed
in Cartagena, the Australia–Solomon Islands treaty, the Iowa explosives blast,
Abrego Garcia's arrival in Madrid, the 100th Macy's parade postponed, US GDP
+4.3%, and the Bogor gold mine flood (9 dead, 17 trapped).

## Files

- `entry.png` — the front page, 1024x640, under 1 MiB.
- `gen.py` — build-time renderer (Pillow). Run `python3 gen.py`.
- `main.py` — stdlib-only runner; copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Verification

Render with `python3 gen.py`, then run the stdlib-only simulation:
a venv without Pillow, a different working directory, a read-only copy of
the repo, an empty output dir, `MAKEFUN_OUTPUT_DIR` set. It must exit 0
and the output must be byte-identical to `entry.png`.

Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.
