# BriefReady

BriefReady turns a vague project or client request into an editable working brief. Paste a request and get explicit requirements, unresolved decisions, a verbatim source quote, a deliverables checklist, and questions to send back.

## Try it

Open the deployed product: <https://sebin-gg.github.io/briefready-codeunited-2026/>.

Or open `index.html` in a current browser. No account, server, API key, or build step is needed. The sample request is loaded on first visit so the full flow is visible immediately.

## Product flow

1. Paste a request, or select **Try a sample**.
2. Select **Build my brief**.
3. Edit any generated line in place and check off deliverables.
4. Copy the brief as plain text or use **Export PDF** to print/save it.

Briefs and edits are stored in browser `localStorage`. The app sends no request text to a server. Its organizer uses transparent local pattern rules; it does not call an AI model. Therefore it can miss implied needs and should be reviewed by the user before sending to a client.

## Completed features

- No-login, judge-ready demo with a populated sample brief.
- Original request input with length counter and clear/sample actions.
- Local requirement extraction and follow-up question suggestions.
- Verbatim source request section.
- Editable requirements, questions, quote, and deliverables.
- Interactive deliverables checklist.
- Plain-text copy and print-to-PDF export.
- Browser-local persistence and responsive layout.

## Tech

- Semantic HTML, CSS, and vanilla JavaScript in one static page.
- No backend, database, framework, package dependency, or external AI service.
- MIT licensed; see [`LICENSE`](LICENSE).
- `localStorage` keeps the request and editable brief on the current browser profile.
- Google Fonts are an optional visual enhancement; system font fallbacks are defined.

## What changed from the Round 1 plan

The Round 1 plan proposed a local Ollama model, span validation, three-way labels, contradiction detection, risk-ranked questions, eight typed brief fields, SQLite sessions, and an audit log. This build narrows that architecture to a static, client-side keyword organizer. It keeps the no-login and local-text goals, while dropping model extraction, span-level evidence validation, contradiction detection, risk estimates, typed fields, database sessions, and audit history. Explicitly found requirements include a matching request sentence as a source quote. Follow-up prompts use missing-detail and keyword checks. The product is usable now but less capable than the planned system on nuance and conflicting statements. No interviews or quantitative evaluation results are claimed.

## Round 3 improvements

1. **Request versioning:** paste a revised client request and show a sentence and requirement level diff, surfacing what the client answered, what changed meaning, and what remains unanswered.
2. **Risk-ranked questions and a client-ready sheet:** score each open field by the other decisions that depend on it, then create an editable question sheet that quotes the client's wording and orders questions by the work they unblock.
3. **Measured local model path:** add optional Ollama-backed extraction and compare it against the rule-only baseline on a published, hand-labelled request set. Keep source validation in code and report measured quality and resource needs before choosing a default.

These are planned Round 3 improvements. They are not claimed as completed features in this build.

## Known bugs and limitations

- Extraction uses lightweight English keyword rules. It can miss implied requirements, misclassify wording, or suggest a question the request already answers. Source quotes identify a matching sentence but do not validate that each generated label is entailed by it.
- Generated output needs human review. The app does not verify feasibility, dates, budgets, or client intent.
- Local browser storage is tied to one browser profile and device. Clearing site data removes saved work; there is no sync or recovery.
- Export uses the browser print dialog. Layout depends on browser and print settings.
- Google Fonts need network access; the app falls back to local fonts if unavailable.
- Contradiction detection, risk estimates, span-level validation, audit history, model-backed extraction, user research, and a measured evaluation set are not implemented or claimed.
- Codex assisted with the implementation. Each participant must state their own review, changes, and contribution in their individual entry.

## Submission

See [`submission/round2-summary.md`](submission/round2-summary.md) and [`submission/round2-briefready.pdf`](submission/round2-briefready.pdf) for the submission pack. Complete the personal contribution statement in your own words before filing.
