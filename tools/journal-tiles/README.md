# Journal tiles

The small covers beside each publication are original artwork, drawn by `make_tiles.py`. They are not the journals' real covers or logos.

## Add a tile for a new paper

1. In `make_tiles.py`, add a line to `TILES`: file name, journal, year, background, text color, drawing. Reuse a drawing or write a new one.
2. For a journal that isn't in `FONT` yet, add a Google Font in a similar style. Otherwise it uses Source Serif 4.
3. Draw it: `python3 tools/journal-tiles/make_tiles.py newpaper2028`
4. In `_bibliography/papers.bib`, add `preview = {newpaper2028.png}` to the paper's entry. The tile links to the entry's `doi`.

One-time setup: `pip install playwright`, then `playwright install chromium`. Drawing needs an internet connection for the fonts.

## Style rules

- **Size:** 330 x 440 pixels, shown at 110 pixels wide. Keep drawings bold; fine detail disappears.
- **Colors:** teal `#0b6e75`, dark teal `#083f45`, light teal `#8cc7c3`, cream `#f3e9d2`, with burnt orange `#c9744a` or peach `#f0b48f` as the accent.
- **Contrast:** cream text on teal or dark teal; dark teal text on cream or light teal.
- **Journal name:** never split a word across lines. The script shrinks the text to fit.
- **Drawing:** one simple symbol for the paper's main idea, using two or three colors. The script centers it between the name and the date.
- **Neighbors:** avoid giving two tiles in a row the same background.
- **Fonts:** similar to the journal's style, never a copy of its logo.

## Drawings available

| Function   | Shows                                                   | Used for                     |
| ---------- | ------------------------------------------------------- | ---------------------------- |
| `clusters` | Groups of cells, like a single-cell plot                | Single-cell and spatial work |
| `plaque`   | Cells gathered around a plaque; set the number of cells | APOE Christchurch, Abi3      |
| `virus`    | Virus particle                                          | Viral encephalitis           |
| `replace`  | Grid of cells, some replaced                            | Microglial replacement       |
| `net`      | Neuron inside a net                                     | Aggrecan                     |
| `layers`   | Cells moving between membranes                          | Velum interpositum           |
| `fronds`   | Branching fronds                                        | Choroid plexus               |
| `lox`      | Gene segment between two loxP sites                     | Cre mouse line               |
| `skin`     | Skin with microwounds                                   | Skin healing                 |
