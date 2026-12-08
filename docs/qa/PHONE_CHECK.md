# Checking on a phone: what to open and what to look at

[Русский](PHONE_CHECK.ru.md)

The automated check draws pages in a browser at 390 px width. It does not replace a real phone or the GitHub app. This page is a short list for a person with a phone in hand. It takes about 15 minutes.

## Where to look

Check both ways; they show pages differently:

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. The root `README.md` — the longest page with figures.
2. `docs/ECOSYSTEM.md` — diagrams.
3. `docs/FUNDING.md` — former wide tables, now lists.
4. `docs/MARKET_ANALYSIS.md` — the market overview, many figures in a row.
5. `docs/market/markets/cognitive_wearables_crystals.md` — the longest market page, folded lists.
6. Any of them in Russian, for comparison.

## What to look at

- **Figures.** The portrait variant opens, not a shrunken desktop one. Small text reads without zooming. Nothing is cut off at the edges.
- **Tables.** None runs off the right edge of the screen.
- **Folded blocks.** The "Remaining N figures" and "Figure description" lines open on a tap, and the content inside looks like a normal list.
- **Links.** The contents list at the top and "back to top" at the end of sections lead where they should.
- **Themes.** On the light theme the dark figures look tidy; on the dark theme they do not merge with the page.
- **Speed.** A page with figures opens in reasonable time on a mobile network.

## Known in advance

- `docs/VALUATION.md` is not adapted for phones: wide tables and desktop figures. It is another author's page and we do not change it.
- Some figures in the README and on the valuation page are animated (twinkling, moving lines) and do not stop.
- Text on portrait figures is smaller than 12 px in about 90% of cases; the automated check's threshold is 9 px.
- Find-in-page does not find text inside a folded list until the list is opened.

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme. That is enough to reproduce it.

Automated report: [mobile_audit.md](mobile_audit.md).
