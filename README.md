# CSF Crypto Loss Data

Monthly counts of how people lose crypto – scams, hacks and costly mistakes – from public loss reports collected and classified by [CryptoSafetyFirst](https://cryptosafetyfirst.com).

**Latest release: v2026.11** · 2026-03 to 2026-11 · 1,447 cases · same base as the figures on the CSF guide pages and the [Crypto Loss Data page](https://cryptosafetyfirst.com/crypto-loss-data/) (re-checked cases, complete months).

## What is here
| Path | Content |
| --- | --- |
| `data/aggregates/csf_loss_cases_monthly.csv` | Counts per month × type × pattern × source kind × lure × outcome |
| `data/aggregates/csf_loss_cases_by_month_and_type.csv` | Monthly totals per type |
| `data/data_dictionary.md` | Every field and its allowed values |
| `reference/taxonomy_v3.csv` | Types and patterns with definitions |
| `reference/csf_rules_v2.csv` / `.json` | The 32 CSF safety rules |
| `methodology/` | How the data is produced, its limits, and what is never published |
| `guides/README.md` | The free guides with SHA-256 checksums |
| `releases.json` | Every release: date, scope, case count, checksums |

## How the data is produced
Public reports (forums, social media, news) → each report classified on its own against the published taxonomy and rules → every classification reviewed by the editor → monthly clean release with a privacy scrub → **only counts** are published here. Details and limits: `methodology/how_we_collect_and_classify.md`.

**Counts only.** No case rows, no links to posts, no usernames, no amounts. Every release must pass `scripts/privacy_gate.py`; checks run automatically on every push.

**Read the limits before you quote a number:** these are reports CSF found, not a measure of how common each loss is, and the source mix changes over time.

## History
Weekly incident analysis started in January 2026. The earlier repository is no longer public because it contained links to source posts; this repository publishes CSF's own structured data only.

## Updates
One release per month, after the first weekly ingest of the following month. See `CHANGELOG.md`.

## Licence and citation
Data, taxonomy, rules and methodology: [CC BY 4.0](LICENSE) – reuse freely, credit "CryptoSafetyFirst (cryptosafetyfirst.com)". Scripts: MIT (`scripts/LICENSE`). Guides: CC BY-ND 4.0. How to cite: `CITATION.cff`.

Corrections: if you find an error, open an issue; corrections are listed in the changelog.
