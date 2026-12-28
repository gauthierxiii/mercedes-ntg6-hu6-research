# Backup Analyzer v0.3

[Open the analyzer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#backup). Use **Try sample archives**, then **Load A** on the first result and **Load B** on the second. The example uses fabricated INI data. On a 1920 × 720 panel the two rectangles cover 65.6% and 100% of the area. A larger rectangle does not establish that more content is visible.

## Inspect an existing backup

1. Use only archives you are authorized to inspect. Select all relevant parts of the same backup together. Use a current browser with the Compression Streams API.
2. Check the displayed paths. The expected runtime file is under `var/opt/remoteui/configuration/CarPlay/`. The renderer is normally reported under `opt/remoteui/bin/`. A separate component archive may omit the runtime settings. Duplicate basenames or a symlink can be misleading.
3. For a comparison, load the same INI from two known sessions, one on each side. Check the local source labels, platform, full head unit build, display, section names and skipped fields. Record unknowns. Review the numeric Markdown report before sharing a redacted result in [issue #13](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/13).

## Scope

The page runs locally in the browser. It lists matching names and sizes, reads selected types of INI into memory, and never executes or writes archive contents to disk. The browser streams through TAR entries, including binary regions. Binary matches are inventory only. To run offline, save `configuration-explorer.html`, `backup-analyzer.js`, `home.css`, `style.css` and `main.js` from `_site/` in the same folder and open the HTML file.

The parser accepts regular TAR, TAR.GZ/TGZ and single-volume ZIP with stored or deflated INI entries. It skips nested archives, ignores unsafe paths, and does not follow links. It checks TAR header checksums and CRCs of loaded ZIP settings. It cannot certify integrity of the entire backup or prove which files the vehicle uses. Unsupported formats include sparse TAR, ZIP64 and encrypted settings. A failed scan is inconclusive.

Limits per file include 8 GiB input, 8 GiB streamed TAR, 250,000 TAR headers, 32 MiB ZIP directory, 200 matches, 1 MiB per INI and 4 MiB total retained INI bytes. The browser accepts at most 12 archives per selection. Never upload an entire backup. Use **Clear all** to reset the page.

Run `python3 -m unittest discover -s tests` with Python 3 and Node.js 22+ for offline regression tests. Archive fixtures are synthetic and generated at test time.

Edit `site/templates/explorer.template.html` and run `python3 tools/gen_i18n.py` to rebuild the English page with the shared site navigation and theme.
