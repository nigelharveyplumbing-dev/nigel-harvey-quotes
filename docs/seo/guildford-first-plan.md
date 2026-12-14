# Guildford-first SEO restructuring

Approved direction, 2026-12-14. Development only; separate production approval required.

## Scope
Public website only. No changes to authenticated quoting, customer data, databases, analytics consent, enquiry handling or deployment configuration.

## Target hierarchy
- Homepage: primary plumber Guildford intent. H1: Your Local Plumber in Guildford.
- Retain Guildford emergency, bathroom, leak and toilet service pages; preserve useful content from equivalent Surrey pages before consolidation.
- Retarget general plumbing and radiator/heating plumbing to Guildford, with relevant redirects if URLs change.
- Review consolidation of /plumber-guildford into homepage, including inbound links and distinct content.
- Retain project and advice pages and quote functionality. Merrow and Burpham are Guildford neighbourhoods; assess distinct local content before deciding whether separate pages remain indexed.
- Preserve all other location content in source; proposed pause is reversible, with noindex and removal from sitemap and promotional links, not robots blocking. Do not redirect unrelated towns to Guildford.

## Baseline
GSC 2026-09-14 through 2026-12-11: 83 sitemap URLs, 82 with impressions; Guildford-containing queries 3436 impressions, 3 clicks, average position 40.92. Homepage 41 clicks, dedicated Guildford plumber page 1 click. Exact toilet repair Guildford query on dedicated page average position 9.87. OpenSEO domain backlink query returned no rows; not proof of no links. Obtain off-site agency target list before deactivation.

## Implementation gates
Reconcile live routes with sitemap (including blocked-drains Guildford seen in query data but absent from sitemap). Finalize exact URL manifest, review metadata and rendered content, preserve genuine project links and review widgets, implement central location policy, update public navigation/footer/schema/sitemap, verify redirects and canonical/noindex behavior, test all public routes and internal app regression tests with isolated test data, capture desktop/mobile previews. No merge or deploy before explicit approval. No indexing requests until production verification.
