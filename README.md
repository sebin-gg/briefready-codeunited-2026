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
- `localStorage` keeps the request and editable brief on the current browser profile.
- Google Fonts are an optional visual enhancement; system font fallbacks are defined.

## What changed from the Round 1 plan

The Round 1 plan described a paste-to-brief workflow with editable, copyable sections. This build delivers that core workflow as a usable static product. It adds a client-side deterministic organizer rather than a hosted AI service, which keeps the demo usable without sign-in or credentials and avoids sending client text off-device. Follow-up prompts are generated from missing details and simple keyword checks. This makes the product reliable to open but less capable than a language model on nuanced requests.

## Round 3 improvements

1. **Requirement traceability and approval states:** link every brief item to its exact source sentence, record who confirmed it, and show unresolved decisions before export. This makes review evidence and scope changes inspectable.
2. **Reusable project workspaces and revision history:** save multiple briefs, compare versions, and restore earlier edits. This changes BriefReady from a one-request utility into a repeatable project handoff tool.
3. **Domain-aware brief generation:** add selectable project templates and richer parsers for web, event, and service requests, with explicit confidence and evidence for each extracted item. Users can correct the source instead of trusting unsupported assumptions.

These are planned Round 3 improvements. They are not claimed as completed features in this build.

## Known bugs and limitations

- Extraction uses lightweight English keyword rules. It can miss implied requirements, misclassify wording, or suggest a question the request already answers.
- Generated output needs human review. The app does not verify feasibility, dates, budgets, or client intent.
- Local browser storage is tied to one browser profile and device. Clearing site data removes saved work; there is no sync or recovery.
- Export uses the browser print dialog. Layout depends on browser and print settings.
- Google Fonts need network access; the app falls back to local fonts if unavailable.

## Submission

See [`submission/round2-summary.md`](submission/round2-summary.md) and [`submission/round2-briefready.pdf`](submission/round2-briefready.pdf) for the submission pack. Team and per-member details must be completed by participants before filing.
