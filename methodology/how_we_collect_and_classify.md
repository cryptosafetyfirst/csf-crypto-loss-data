# How the data is produced

Short public version of https://cryptosafetyfirst.com/crypto-web3-safety-intelligence-publishing/ and https://cryptosafetyfirst.com/how-we-classify-crypto-incidents/.

1. **Collection.** Each week the editor collects public reports of crypto losses, attempts and warnings from public forum posts, social media posts and news.
2. **Classification.** Every report is classified on its own (one report per isolated AI session) against the published taxonomy (`reference/taxonomy_v3.csv`) and the CSF rules (`reference/csf_rules_v2.csv`). Facts come only from the report text; unknown stays unknown.
3. **Human review.** The editor reviews every classification before it enters the database; changes are logged. Accuracy is checked against a fixed test set and versioned.
4. **Release.** Each month a clean release is built with approved fields only and an automatic scrub check (links, handles, e-mail addresses, wallet addresses, phone numbers). This repository publishes **only counts** made from that release.

## Limits – read before using the numbers
- These are **reports CSF found**, not a measure of how often each loss happens. People who post about a loss are not a random sample.
- Mostly English-language sources.
- The source mix changes the picture: forum reports are mostly scams and user mistakes, social-media reports mostly hacks, and social-media collection grew from October 2026. Compare like with like (`source_kind`).
- January–February 2026 used a different collection method and is not published.
- Duplicates of the same event are merged where they are recognised; some may remain.
