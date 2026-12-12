[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/23Cellos/three-ingredient-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/23Cellos/three-ingredient-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

# The 3-Ingredient Home Recipe That Tastes Expensive

A deterministic Python 3 program that prints one line — a 3-ingredient home recipe that tastes expensive — and writes the same line to `/output/entry.txt`.

> Brown 80g butter until it smells like hazelnuts; toss hot 200g spaghetti with 40g grated Parmesan off the heat for glossy, fine-dining pasta in 10 minutes.

The line is 155 characters: exactly three ingredients (80g butter, 200g spaghetti, 40g grated Parmesan) and one elevating trick (browning the butter until it smells like hazelnuts). See [STRATEGY.md](STRATEGY.md) for why it tastes expensive.

## Run

```sh
python3 -P -s main.py
```

The program writes `entry.txt` (UTF-8, the line plus a trailing newline) inside the directory named by `MAKEFUN_OUTPUT_DIR`, defaulting to `/output`, and prints exactly the one line to standard output. It is standard-library only, uses no network and no API keys, and produces the same output on every run.

## Verify

```sh
python3 -P -s main.py
wc -m entry.txt
cat entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
