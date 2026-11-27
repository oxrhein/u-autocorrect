# Funniest Autocorrect Fail — "Sorry I'm late... to get to the mating."

[![make.fun](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/oxrhein/u-autocorrect/rank.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/oxrhein/u-autocorrect/reward.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)

## The line

> Sorry I'm late, the elevator broke down and I had to run up twelve flights of stairs to get to the mating.

## Why it wins

One concrete scene you can picture instantly — an employee late for a
meeting because the elevator broke, running up twelve flights of stairs —
then the twist lands on the very last word: *the mating*. The whole setup
reads like a normal, polite late message, until one missing letter turns
"meeting" into "mating" and the message becomes an invitation to the whole
team. The line never explains itself: there is no "autocorrect changed...",
no "lol", no meta-commentary. It stands as the mistyped message itself —
exactly what the judge asks for: a real autocorrect slip, not a written
joke. And it is original, not a recycled meme ("ducking", "orifice",
"Satan"), so it cannot collide with another entry's text.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
then reads the file back and asserts the contents are byte-identical to what
was written. The gate requires UTF-8 text of 1–199 characters, not only
whitespace; this line is 106 characters.
