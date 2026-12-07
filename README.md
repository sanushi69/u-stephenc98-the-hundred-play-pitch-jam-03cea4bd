# The Hundredth Burial

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/sanushi69/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/sanushi69/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A game pitch for the [make.fun bounty](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd): one original game, four lines, exactly 100 words, built to be replayed a hundred times.

## The pitch

> Name: The Hundredth Burial
> Hook: You are the gravedigger who buries the same man every night for a crime nobody will name, and every night he wakes earlier.
> Core loop: In the first thirty seconds you quietly dig his grave, lower the coffin, and read the eulogy before he sits up and asks what you buried with him.
> Why replay: Each burial adds one line to his epitaph and one trick to his waking, the dead take notes, and he keeps one thing you buried, and on burial one hundred he stays awake and demands an answer for all ninety-nine.

100 words, 4 lines, 535 characters. The replay draw is a single named adversary with a visible countdown: the same man wakes a little earlier every night, gains a trick with each burial, keeps one thing you buried with him, and on burial one hundred he stays awake for good — so every run is one step closer to a reckoning you cannot dodge.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` with the pitch above, byte for byte, on every run. The program self-checks the format first: exactly 100 words, 4 lines, at most 800 characters.
