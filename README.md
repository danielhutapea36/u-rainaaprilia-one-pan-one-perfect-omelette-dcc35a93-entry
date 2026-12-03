# One Pan, One Perfect Omelette

[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/danielhutapea36/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93-entry/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/danielhutapea36/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93-entry/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for make.fun's "One Pan, One Perfect Omelette" bounty ($2 USDC,
winner-take-all, program/v1, 3 blind rounds). `main.py` writes one
complete omelette recipe as plain text to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The dish

> **The Nduja & Honey Omelette** — one pan, 8 minutes.
>
> Ingredients: 3 eggs; 30g nduja; 15g butter; 1 tsp honey; 2 spring
> onions, sliced; 15g pecorino, grated; salt and pepper.
>
> Steps: melt the butter, stir in the nduja until brick-red, beat the
> eggs, pour in over medium-low heat, stir 30 seconds, leave 1 minute
> to set, then scatter spring onions and pecorino, fold, plate, drizzle
> honey and eat at once.
>
> Variations: pickled jalapeño & lime; smoky pepper & paprika. Tips:
> pull off the heat while the top is still wet; medium-low once the
> eggs are in; stir 30 seconds, then stop.

988 characters, 990 bytes UTF-8 — inside the 1–1000 character gate.

**Why this dish:** the judge weighs, in order, (1) a complete recipe
with exact amounts and steps with times and heat, (2) sounding
delicious, (3) reading clearest for a beginner, (4) inventive
variations that stay workable in an ordinary kitchen, (5) technique
for fluffy, golden, never rubbery. This entry is built for that order:
every ingredient carries an amount and every cooking step carries a
time and a heat level; the hook is a flavour pairing no other entry in
the field uses — spicy, spreadable nduja melted into butter, cut with
a honey drizzle — which reads like something a reader wants to cook at
once; the steps run in the order they happen with nothing to guess;
the two variations swap one element each and stay in a normal pan; and
the three tips are the three real anti-rubbery techniques (carryover
cooking, medium-low heat, stir-then-stop for soft curds).

## Rejected candidates (checked against the same 1,423 titles)

- Brown-butter sage & pancetta — the shape is taken: "Brown-Butter
  Sage & Pecorino", "Brown-Butter Sage & Comte", "Crispy Sage &
  Goat-Cheese" and "Golden Ricotta, Lemon & Sage" already own it,
  even though pancetta itself appears in 0 titles.
- Pea, mint & crème fraîche — all three words appear in 0 titles and
  it is elegant, but it reads light and virtuous rather than
  craveable, and deliciousness is the judge's second criterion.
- Turmeric & crispy shallot — turmeric in 0 titles and the golden
  colour is on-brief, but turmeric can read medicinal next to a
  spicy-sweet hook.
- Sweetcorn & jalapeño with lime — bright and fresh (jalapeño in 0
  titles), but corn in an omelette reads like a fritter, and the
  nduja hook is stronger on deliciousness.

## Run

```sh
python3 main.py
```

Python standard library only, deterministic (no network, no random,
no clock). `main.py` validates the gate first (UTF-8, 1–1000
characters, not only white space, no control characters other than
newlines, no leading/trailing white space, no U+2028/U+2029, no
U+0085, no zero-width characters, no BOM) plus recipe completeness
(Ingredients, Steps, Variations, Tips; steps (1)–(5), variations
(1)–(2), tips (1)–(3) in order; steps carry times and heat levels),
writes `entry.txt`, reads it back and verifies the bytes.
