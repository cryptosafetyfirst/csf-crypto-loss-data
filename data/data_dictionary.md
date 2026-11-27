# Data dictionary – `csf_loss_cases_monthly.csv`

One row = one combination of month, type, pattern, source kind, lure and outcome, with the number of cases. **Counts only – no case rows, no links, no amounts, no names.**

| Field | Meaning | Allowed values |
| --- | --- | --- |
| `month` | Month the case was observed by CSF (not the date of the loss) | YYYY-MM, 2026-03 … 2026-10 |
| `type` | Main category | `scam`, `hack`, `user_mistake` |
| `pattern` | Subtype within the type (definitions: `reference/taxonomy_v3.csv`) | `account_takeover`, `address_poisoning`, `blackmail_extortion`, `custodial_platform_issue`, `fake_app_or_wallet`, `fake_investment_platform`, `fake_service_or_merchant`, `giveaway_airdrop_scam`, `impersonation`, `insider_attack`, `job_task_scam`, `lost_access`, `malicious_contract`, `malware`, `phishing`, `physical_coercion`, `platform_breach`, `recovery_scam`, `romance_scam`, `seed_phrase_exposure`, `sim_swap`, `social_engineering`, `tax_recordkeeping`, `token_scam`, `transaction_error`, `unknown_vector_drain`, `wallet_software_exploit`, `wrong_address`, `wrong_network_or_asset` |
| `source_kind` | Kind of public source the report came from | `public_forum`, `social_media`, `news` |
| `lure` | How the victim was first reached or drawn in | `dating_relationship`, `impersonated_contact`, `investment_group`, `job_offer`, `leaked_personal_data`, `none_or_unknown`, `not_recorded`, `search_or_ad`, `social_media_influencer`, `unsolicited_message` |
| `outcome` | What the report says happened | `loss`, `no_loss_reported`, `stopped_attempt`, `unclear`, `warning` |
| `cases` | Number of cases in this combination | integer ≥ 1 |

`csf_loss_cases_by_month_and_type.csv` – the same data summed per month and type (one row per month).

**Scope of the published data:** cases observed from March 2026 (the collection method changed then; earlier months are not comparable), labels checked with the current rulebook, individual users only (platform-wide incidents are tracked separately and are not counted here), complete months only.
