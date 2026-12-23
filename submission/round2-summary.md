# CodeUnited India 2026 — Round 2 Submission

## Project

**BriefReady** — turn a vague project or client request into an editable project brief.

**Team:** BriefReady  
**Member:** Sebin Mathew (solo entry; each participant files their own entry)  
## Seven requested items

1. **Working product:** <https://sebin-gg.github.io/briefready-codeunited-2026/>
2. **Public source repository:** <https://github.com/sebin-gg/briefready-codeunited-2026>
3. **Updated PDF:** `round2-briefready.pdf` in this folder.
4. **Completed features:** no-login product; paste/sample request; local keyword extraction; explicit request sentences shown with extracted requirement labels; open decisions and client questions; verbatim original request; editable sections; deliverables checklist; plain-text copy; print-to-PDF; browser-local save; responsive layout.
5. **Tech details:** one static HTML page using semantic HTML, CSS, and vanilla JavaScript. No backend, database, framework, package dependencies, or external AI service. Browser `localStorage` holds the draft on the current device.
6. **Changes from Round 1:** Round 1 proposed Ollama, span validation, three-way labels, contradiction detection, risk-ranked questions, typed fields, SQLite sessions, and audit history. The delivered build narrows this to a deterministic browser-side keyword organizer. It keeps no-login access and local request handling but does not implement those planned mechanisms. No interview or benchmark results are claimed.
7. **Three substantial Round 3 improvements:** request versioning with sentence and requirement diffs; risk-ranked questions and an editable client-ready sheet; optional Ollama-backed extraction compared with a hand-labelled benchmark while retaining code-level source validation. These follow the Round 1 roadmap and are planned, not completed.

## Known bugs and limitations

- The English keyword organizer can miss implied needs, misclassify wording, or ask about details already supplied. Source quotes identify a matching sentence but do not prove that each generated label is fully entailed by it.
- Users must review requirements and questions; output is not validated against client intent.
- Drafts stay in one browser profile. Clearing site data removes them; no sync or recovery exists.
- Print-to-PDF appearance depends on browser print settings.
- Google Fonts need network access, with system fallbacks when offline.
- Contradiction detection, risk estimates, span-level validation, model extraction, audit history, user interviews, and a measured evaluation set are not implemented or claimed.
- Codex assisted with the implementation. Each participant must describe their own review and contribution in their own words.

## Individual contribution fields

Every participant must file their own entry. Add each person's own role and description; do not claim work for another member.

- **Member:** Sebin Mathew — **Role:** AI / ML, Backend, Frontend — **Work built:** [PARTICIPANT: replace with your accurate account of the work you personally reviewed, changed, or built]

## Evidence and disclosure

The repository was created for this submission from an empty project directory and is published under MIT. It uses no pre-existing application template, package dependency, or external AI API. The page implementation was generated with Codex assistance; the participant should accurately describe their own review and changes. Google Fonts are loaded from Google Fonts when online.
