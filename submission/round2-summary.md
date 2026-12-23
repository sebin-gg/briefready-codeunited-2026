# CodeUnited India 2026 — Round 2 Submission

## Project

**BriefReady** — turn a vague project or client request into an editable project brief.

**Team:** [TEAM NAME]  
**Members:** [ADD EACH MEMBER; EACH PERSON FILES THEIR OWN ENTRY]  
**Round deadline:** 10:00 AM IST, 23 December 2026 (as supplied by the team)

## Seven requested items

1. **Working product:** [DEPLOYMENT URL — add after deployment]
2. **Public source repository:** [PUBLIC REPOSITORY URL — add after publishing]
3. **Updated PDF:** `round2-briefready.pdf` in this folder.
4. **Completed features:** no-login product; paste/sample request; local extraction; confirmed requirements; open decisions and client questions; verbatim original request; editable sections; deliverables checklist; plain-text copy; print-to-PDF; browser-local save; responsive layout.
5. **Tech details:** one static HTML page using semantic HTML, CSS, and vanilla JavaScript. No backend, database, framework, package dependencies, or external AI service. Browser `localStorage` holds the draft on the current device.
6. **Changes from Round 1:** the planned paste-to-brief flow now runs end to end. A deterministic browser-side rules engine replaces a hosted model for this build. This supports no-login access and keeps request text on-device, but handles nuance less well and needs human review.
7. **Three substantial Round 3 improvements:** requirement-to-source traceability and approvals; multi-project workspaces with revision history; domain-aware templates and evidence-backed confidence for extraction. These are planned, not completed.

## Known bugs and limitations

- The English keyword organizer can miss implied needs, misclassify wording, or ask about details already supplied.
- Users must review requirements and questions; output is not validated against client intent.
- Drafts stay in one browser profile. Clearing site data removes them; no sync or recovery exists.
- Print-to-PDF appearance depends on browser print settings.
- Google Fonts need network access, with system fallbacks when offline.

## Individual contribution fields

Every participant must file their own entry. Add each person's own role and description; do not claim work for another member.

- **Member:** [NAME] — **Role:** [Frontend / Design / Product / other listed organiser role] — **Work built:** [PERSONAL CONTRIBUTION]
- **Member:** [NAME] — **Role:** [ROLE] — **Work built:** [PERSONAL CONTRIBUTION]

## Evidence and disclosure

The repository was created for this submission from an empty project directory. The product uses no pre-existing application template and no external AI API. Reusable dependencies: none. Google Fonts are loaded from Google Fonts when online.
