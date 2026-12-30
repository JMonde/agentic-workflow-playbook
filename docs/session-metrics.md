# Real session metrics

End-to-end run across public and logged-in job sources, using the browser session of the user (no separate automation profile).

| Measure | Value |
| --- | --- |
| New job URLs discovered in 7-day feed window | 78 |
| Role-specific ATS CV JSONs generated | 14 |
| PDF regenerations checked for `[OK]` and size > 0 | 14+ |
| Applications confirmed (confirmation page or email) | 12 |
| Board tracker updates (`IN YOUR TRACKER / Applied`) | 12 |
| Offers discarded by published salary below floor | 10 |
| Offers discarded by unknown salary (no reliable signal) | 44 |
| Offers left `In review` for next run | 7 |
| Duplicate applications | 0 |
| Invented profile facts | 0 |
| Captchas / verification codes escalated cleanly | 2 hCaptcha handoffs + 1 Gmail email code |

## ATS coverage in this session
Greenhouse, Lever, Ashby, Teamtailor, Workable (screening), Remote ATS.

## Notable failure modes handled
- ATS autofilled the wrong city (IP-based): corrected to the real city before submit.
- Greenhouse 8-character email verification code: read the most recent email in the user's own Gmail and resubmitted.
- hCaptcha on Lever: prepared the full form with CV attached and handed off; user solved and submitted; confirmation verified by email.
- Extension disconnect after an error-storm tab: asked the user to click the extension icon, reconnected, avoided that site afterwards.
- Board save / mark-applied is not an application: only confirmation pages/emails counted toward the 12.
