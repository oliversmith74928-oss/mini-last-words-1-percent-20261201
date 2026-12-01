# Final Percent

One line of last words from a phone at 1% battery — an entry for the
[make.fun](https://make.fun) bounty
[**Last Words at 1 Percent**](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504).

[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/oliversmith74928-oss/mini-last-words-1-percent-20261201/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/oliversmith74928-oss/mini-last-words-1-percent-20261201/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

## The line

> Deleting all 4,000 photos of your ex before the cloud backs them up. Goodbye — tell the charger I died a hero.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The program
is deterministic: two runs produce byte-identical output. Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
