# Skill: Form Filling and Verification

1. **Upload the CV first.** Many ATS parse the PDF and autofill name, email, phone, location, LinkedIn and even salary expectations. Always use an absolute path to the generated PDF.
2. **Correct autofilled geography.** Several ATS guess the wrong city from IP/locale; set the real city and country explicitly.
3. **Answer screening with profile facts.** "Are you an AI?" → No. Visa sponsorship → No when the candidate has EU citizenship. Never check optional marketing, diversity/self-ID or future-role consent boxes.
4. **Handle blockers cleanly:**
   - hCaptcha / video verification → `handoff()` and leave the prepared form open; never force clicks.
   - ATS email security code → read the most recent message in the candidate's own Gmail and enter it; codes expire quickly.
5. **Pre-submit snapshot.** Verify no required field is empty and the CV filename is attached. Only then click Submit.
6. **Confirm and register.** Require a confirmation page or email, save its URL, update the tracker note (`Status: Applied`, `Applied: YYYY-MM-DD`, `Confirmación: <URL>`) and mark the source board as Applied when it offers a tracker control.

Rule: saving or marking a job on a board is not an application. Only a confirmation page/email counts.
