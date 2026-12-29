# Site generator

GitHub Actions builds the site in `_site/` and deploys only this artifact on main. Pull requests run the tests and site checks without deploying. The 15 tracked `docs/**/llms.txt` snapshots must match the generated files. When editing their content, copy the updated snapshots from `_site/` to the corresponding paths under `docs/`.

- `gen_i18n.py` — builds every page for all languages (homepage, Android Auto
  / CarPlay keyword pages, plain-language page, per-model pages, how-it-works,
  security research, status), plus
  `sitemap.xml`, `robots.txt` and `llms.txt`. Edit the templates and the
  translation dictionary `S` here, then run it.
- `extra_langs.py` — additional language packs merged in at run time
  (NL, PL, PT, TR, ZH, UK, CS, SV). Keys missing from a pack fall back to English.
- `plain_pack.py` — plain-language page, task list, measured data point and credits
  in all languages.

- `site/templates/explorer.template.html` — English-only Configuration Explorer and Backup Analyzer content. The generator adds the shared site frame. Keep the static analyzer script in `site/assets/backup-analyzer.js`.

Regenerate:

    python3 tools/gen_i18n.py
    python3 tools/check_pages.py

Output goes to the `_site/` folder of the same checkout. Every page loads
`site/assets/home.css` (shared cinematic theme: backdrop, pill header, menus, buttons,
focus styles); interior pages add `site/assets/style.css` for their content components.
`site/assets/main.js` drives the animated background, count-up stats, mobile menu and
language menu. Header, hero and closing markup come from the shared `header()`,
`inner_top()` and `page_end()` helpers; screen-reader labels are in `A11Y`.

## Paired map measurements

See [the worked example](../research/paired-projection.md). Run `python3 -m unittest discover -s tests` from the repository root to check the viewport and paired-view calculations.

## Archive review and offline kit

Edit the English inventory and findings in [archive-review.md](../research/archive-review.md). The Pages generator uses its headings and tables, the two FreshUp rows in the [compatibility matrix](../research/firmware-compatibility.md), and the [build form](../research/hu6-build-evidence.md). Keep the original archive outside the checkout.

The [offline kit](https://time4cs.github.io/mercedes-ntg6-hu6-research/hu6-offline-tools.zip) bundles the local comparison page, its assets, the blank form and two Python measurement tools. Open `configuration-explorer.html` to compare authorized backups. Use `python3 viewport.py --help` for panel coverage and `python3 compare_view.py --help` for paired map observations. Site links and external fonts require a connection.
