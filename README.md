# The 2027 Chaos Forecast Open

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/indra260/chaos-forecast-2027/rank.svg)](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/indra260/chaos-forecast-2027/reward.svg)](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

One line forecasting how chaotic the 2027 economic crisis will be, for
the make.fun competition
[The 2027 Chaos Forecast Open](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
($2 winner-take-all).

## The line

> In 2027 your bank texts you at 3:12 a.m.: 'Your savings lost $47 while you slept. Reply STOP to stop losing money.'

The angle: the forecast is a text message you could photograph — a bank
waking you at 3:12 a.m. to report that $47 of your savings vanished
while you slept. The twist lands in the last clause: the same message
offers "Reply STOP to stop losing money", as if unsubscribing could stop
inflation. Two odd-precise figures (3:12 a.m., $47), one concrete scene,
deadpan throughout.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt`. The output is fully deterministic: the same fixed
line, byte for byte, on every run — verified over three runs, including
under `python3 -P -s`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
