# Theme / Тема

`asrp-dark.json` is the ASRP colour theme, vendored byte for byte from the
[ASRP_Research_Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub) theme (`tools/theme/`).
Do not edit it here; update it there first, then copy it again.
`tools/svgkit.py` reads its colours, font stacks and radius for every generated figure of this repository, and
`tests/test_theme_tokens.py` checks that the figures use nothing else (the VALUATION-only figures are left to their owner).

`../font_widths.json` is the advance-width table (Arial = Liberation Sans, and DejaVu Sans; regular and bold), vendored
byte for byte from [ASRP_Courses_Catalog](https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog)
`tools/font_widths.json` (commit b7cfa3f, sha256 `f75ab8a6…e004b`; written there by `tools/gen_font_widths.py` with
fontTools). It holds numbers only, no font file. `svgkit.text_width` measures a label in both fonts, takes the wider and
adds 1 %, so a label that passes the build's fit check fits in either font.

`asrp-dark.json` — цветовая тема ASRP, перенесённая байт в байт из темы репозитория
[ASRP_Research_Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub) (`tools/theme/`).
Не правьте её здесь: сначала обновите её там, затем скопируйте заново.
Её цвета, наборы шрифтов и радиус читает `tools/svgkit.py` для каждого рисунка этого репозитория, а
`tests/test_theme_tokens.py` проверяет, что рисунки не используют ничего другого (рисунки только для VALUATION оставлены владельцу).

`../font_widths.json` — таблица ширин глифов (Arial = Liberation Sans и DejaVu Sans; обычное и полужирное начертание),
перенесённая байт в байт из
[ASRP_Courses_Catalog](https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog) `tools/font_widths.json`
(коммит b7cfa3f, sha256 `f75ab8a6…e004b`; там её пишет `tools/gen_font_widths.py` через fontTools). В ней только числа,
файлов шрифтов нет. `svgkit.text_width` измеряет подпись в обоих шрифтах, берёт бо́льшую ширину и добавляет 1 %, поэтому
подпись, прошедшая проверку сборки, помещается в любом из них.
