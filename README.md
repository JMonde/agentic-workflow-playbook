# Agentic Workflow Playbook

A working repository of agent skills, rules, hooks and scripts shaped by real production sessions: researching, triaging, tailoring ATS documents, filling forms, and verifying every submission before it leaves the machine.

This is not a theoretical prompt collection. Every file here comes from an actual loop that was run, corrected, and repeated until the result was verifiable.

## Operating principles (the "personal touch")

1. **Never invent data.** If a fact is not in the profile, ask and record the answer in a persistent memory note before using it. Pending questions stay visible and resolved answers are reused on every run.
2. **Verify before you submit.** Upload the CV first (many ATS parse it and autofill the form), then re-check every required field and the attachment right before clicking Submit.
3. **Dedupe by canonical identity.** Strip tracking query params and normalize company + role, because job boards repost the same offer with different URLs.
4. **No forced bypasses.** Captcha, 2FA, video verification or login walls go to a human handoff. Never use force clicks or synthetic events to skirt a blocker.
5. **Confirmation beats intention.** An application is only "Applied" when a confirmation page or email exists; then register the confirmation URL and mark the source tracker.
6. **Regenerate until the tool says [OK].** Failing generators are fixed at the data layer, not worked around.
7. **Observe, act, observe.** Snapshot before acting, read logs after acting, never chain blind clicks.

## Layout

- `config/agent-rules.yaml` — non-negotiable constraints and escalation policy.
- `skills/*/SKILL.md` — reusable skills distilled from real runs.
- `scripts/` — de-identified helper scripts (no personal data included).
- `hooks/` — pre-submit and post-confirmation gate templates.
- `docs/session-metrics.md` — real numbers from one end-to-end session.
- `examples/` — de-identified JSON spec example.

## Measured outcome of one session

78 new job-board URLs triaged in a 7-day window, 14 role-specific ATS CVs generated, 12 applications confirmed end-to-end, zero duplicate submissions, zero invented profile facts. See `docs/session-metrics.md`.

## Safety note

No personal contact details, CV content, credentials or private vault paths are published here. Replace placeholders in `config/` and `scripts/` with your own paths before running.
