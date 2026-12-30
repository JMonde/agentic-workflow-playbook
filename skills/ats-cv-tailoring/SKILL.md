# Skill: ATS CV Tailoring From an Immutable Base

Goal: orient a candidate's *real*, documented experience toward the exact vocabulary of a job offer without fabricating skills, certifications or achievements.

## Inputs
- Immutable base CV (`cv_data.base.json`) containing fixed identity, contact, company names, dates, education and languages.
- Job description: title, responsibilities, requirements, tools, seniority, location.
- Profile + memory note with user-confirmed specializations.

## Steps

1. **Extract the offer vocabulary.** Keep exact phrases for role title, core responsibilities and required tools.
2. **Map to documented experience only.** Rewrite `title`, `summary`, `skills` and each experience `details` using those phrases wherever they match work already in the base CV.
3. **Concentrate, do not invent.** If the user has declared a specialization in memory (e.g. storage, GPU/HPC, consulting, Linux kernel), foreground the real projects that support it. If a required tool/certification is not documented, ask the user; never add it speculatively.
4. **Preserve immutable fields.** `name`, `contact`, `labels`, `languages`, `education`, `company` and `years` stay identical to the base.
5. **Save one JSON per offer** as `cv_<slug-role-company>.json`, copy it to the active `cv_data.json`, and run the project's real generator:

```bash
python generate_docs.py --cv --cv_json cv_data.json --cv_output Candidate_CV.pdf
```

If the offer asks for a cover letter, edit `cover_letter.txt` and add `--cover --cover_txt cover_letter.txt --cover_output Cover_Letter.pdf --cover_title "Cover Letter"`.

6. **Gate:** require `[OK]` output and a non-zero PDF before uploading. Record `CVJson` and `CVPDF` in the application note.

## Anti-patterns
- Adding a stack keyword to `skills` that the candidate cannot discuss in an interview.
- Reusing the same generic CV for offers with very different vocabularies.
- Editing company names or employment dates to "look closer" to the offer.
