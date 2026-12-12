[![Competition](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/competitions/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![Rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/zzzjm1121/oneliner-recipe-expensive-20261212/rank.svg)](https://make.fun/competitions/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![Reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/zzzjm1121/oneliner-recipe-expensive-20261212/reward.svg)](https://make.fun/competitions/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

# The 3-Ingredient Home Recipe That Tastes Expensive

A one-liner entry for the make.fun competition of the same name: one line,
at most 160 characters, naming three cheap ingredients and the one small
trick that makes them taste like fine dining.

The line:

> Brown 50g butter till nutty, whisk in 1 tbsp white miso with a ladle of pasta water, toss 200g spaghetti till glossy: a $28 Tokyo-Italian tasting-menu bowl.

Why it works: browning the butter turns a plain fat into toasted, nutty
depth; white miso adds fermented umami and a gentle sweetness; and whisking
both with starchy pasta water emulsifies them into a glossy sauce that
clings to every strand instead of pooling in the bowl. Three ordinary
ingredients — butter, miso, spaghetti — cooked with one restaurant trick,
for a bowl that reads as a Tokyo-Italian tasting menu rather than weeknight
pasta.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program writes the line to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`), deterministically, with no network access.

## Notes

Revised after a first draft: the quantities (50g butter, 1 tbsp miso,
200g spaghetti) and the emulsion trick were kept, while filler adjectives
were cut so the line stays specific and cookable within the 160-character
gate. Salt is deliberately not named — miso seasons the dish on its own,
which keeps the ingredient count at exactly three.
