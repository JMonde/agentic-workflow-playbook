# Skill: Observe, Act, Observe

Every browser interaction follows the same loop:

1. Open a fresh page in the user's session and navigate with `waitUntil: 'domcontentloaded'`.
2. **Observe:** print current URL, take an accessibility snapshot, read console logs since the last call.
3. **Check:** wait for real content (titles, salary, form fields), not fixed sleeps. Dismiss cookie/consent dialogs via their real buttons.
4. **Act:** one action at a time using locators from the latest snapshot.
5. **Observe again:** URL + snapshot + logs to verify the effect. If nothing changed, take a fresh snapshot to find the blocker instead of retrying with force flags.

## Batch rule
When a flow is known, batch it in one call, but visit production sites sequentially in a single tab. Bursts of parallel loads look automated and trigger account blocks.

## Recovery
- Page navigated during snapshot → snapshot again.
- Extension disconnected → ask the user to click the extension icon, then reconnect; do not close the browser.
- Stalled tab with error storms → stop opening new tabs on that site and recover the session before continuing.
