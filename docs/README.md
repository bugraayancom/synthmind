# synthmind documentation — language directory

This folder holds parallel translations of the `synthmind`
documentation. The English version is the canonical one and the
single source for any API change. All other languages translate
*narrative only* — code blocks remain in English so the API contract
stays uniform.

| Language | Path | Status |
| --- | --- | --- |
| English (canonical) | [`en/`](./en/) | full |
| Türkçe | [`tr/`](./tr/) | full |
| Español | [`es/`](./es/) | full |
| Français | [`fr/`](./fr/) | full |
| Deutsch | [`de/`](./de/) | full |
| Português | [`pt/`](./pt/) | full |
| Italiano | [`it/`](./it/) | full |
| 中文 | [`zh/`](./zh/) | full |
| 日本語 | [`ja/`](./ja/) | full |

## Contributing

To improve a translation, open a pull request that edits **only** the
narrative in `<lang>/`. Do not edit code blocks — they intentionally
match the English source.

To add a new language, copy `en/` to a new ISO-639 directory, then
translate Markdown narrative leaving code blocks intact.
