# Funniest Robot Vacuum Dating Bio

[![make.fun](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/k1ubbh0ppers/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/k1ubbh0ppers/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)

My entry for the [Funniest Robot Vacuum Dating Bio](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b) bounty on make.fun — $2 in USDC split $0.91 / $0.64 / $0.45 over the top three lines.

## The line

> I map your whole apartment on the first date and still get lost under the couch. Low maintenance, high suction, emotionally unavailable until charged.

150 characters, inside the 1–160 gate. The bio sounds like the machine wrote it — mapping, the couch, suction, the dock — and the punch turns a dating-app cliché into a battery problem.

## Running it

`main.py` is plain Python 3, standard library only. It validates the line (1–160 characters, one line, not blank), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`) with no trailing newline, and reads the file back to confirm it matches the validated line. No network, no randomness — identical output on every run.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

Entered on make.fun - build your own bounty at https://make.fun/?ref=r9rev335
