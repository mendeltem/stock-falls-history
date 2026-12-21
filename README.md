# Stock falls of 50 % or more

**➜ [Open the page](https://mendeltem.github.io/stock-falls-history/)**

One page, six large US tech stocks (NVIDIA, Microsoft, Alphabet, Apple, Meta, Amazon). For each, the price history
from the first trading day, with every fall of 50 % or more from an all-time high shaded, and two tables:

- **Every fall of 50 % or more:** peak, low, size of the fall, how long it lasted, when the old high was reached
  again, and the longest stretch below the 200-day average.
- **Valuation in the same falls:** P/E at the peak, the low and the new high, and whether earnings rose or fell
  after the low.

A switch shows instead every fall of 30, 40 or 50 % from any earlier peak, also those that started below an old
high (a fall ends once the price has climbed the same percentage back up from its low).

Click a company, then a fall or a table row to zoom in. The chart also zooms and moves freely, as on a stock
chart:

- **Zoom:** mouse wheel or pinch around the pointer, the + and − buttons, or a period button (1M, 3M, 6M, YTD,
  1Y, 2Y, 5Y, 10Y, Max).
- **Move:** drag the chart, or scroll sideways.
- **Strip below the chart:** the whole history at a glance; drag the window to move it, drag its edges to resize
  it, or drag across the strip to pick a period.
- **Keys** (chart focused): ← → move, + − zoom, 0 or Esc for the whole history. Double-click the chart for the
  whole history too.
- Zoomed in close, every trading day is a dot; hovering or tapping shows the exact close, the day's change, the
  distance below the high so far and from the 200-day average. Nothing is thinned out: every stored close is drawn.

## How it is measured

- Prices: Yahoo Finance daily closes, split-adjusted (not dividend-adjusted). Data up to the date shown on the page.
- A fall starts at an all-time closing high; a new fall can only start after a new all-time high.
- Months are calendar months, rounded.
- P/E = closing price ÷ diluted earnings per share of the last four quarters already filed at the SEC on that day
  (SEC EDGAR XBRL). The machine-readable SEC data starts around 2009; earlier P/E values are marked n/a, except
  NVIDIA's, which come from the quarterly tables of its 10-K reports (marked †).

What the data shows, not a forecast. Not investment advice.

## Files

- `index.html` – the whole page, data included; works offline (download and double-click).
- `page_template.html`, `build_page.py` – the page is built from the template and the data tables:
  `python build_page.py <data_folder>`.

© 2026 Uchralt Temuulen. Page and code: CC BY-NC 4.0 (non-commercial use with attribution).
Price data © its providers, shown here for non-commercial information only.
