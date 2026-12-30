# Skill: Triage and Dedupe

## Canonical URL
Strip tracking parameters (`utm_*`, `feed`, `ref`, `trk`) and resolve board redirects to the canonical job URL before comparing. Secondary key: normalized `company + role` to catch reposts with different URLs.

Check the tracker **before opening a job page**; never spend an action on a known URL.

## Triage order (hard gates only)

1. **Location:** can the work be performed from Spain? Remote Spain / EMEA / Europe / anywhere including Europe, or contractor work executed from Spain. Reject on-site abroad or country-locked listings.
2. **Sponsorship:** reject if the employer requires sponsorship or a work permit the candidate does not have.
3. **Salary:** published salary must exceed the gross floor; if absent, search the web for company + role + salary and estimate with a cited range. Reject if there is no reliable signal.
4. **Everything else:** do **not** reject for years of experience or stack specialization. Mark such requirements as *stretch* in the note and reorient the CV honestly.

## Status flow
`New` → `In review` → `Applied` | `Skipped` | `Blocked`.
Every `Skipped` and `Blocked` note carries a concrete `Motivo:` line; no silent drops.
