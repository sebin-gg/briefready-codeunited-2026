from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submission" / "round2-briefready.pdf"
FONT = Path("C:/Windows/Fonts/segoeui.ttf")
FONT_BOLD = Path("C:/Windows/Fonts/segoeuib.ttf")

pdfmetrics.registerFont(TTFont("Segoe", str(FONT)))
pdfmetrics.registerFont(TTFont("Segoe-Bold", str(FONT_BOLD)))

green = colors.HexColor("#2f694b")
ink = colors.HexColor("#202521")
muted = colors.HexColor("#667067")
line = colors.HexColor("#e2e7e1")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleX", fontName="Segoe-Bold", fontSize=25, leading=29, textColor=ink, spaceAfter=5))
styles.add(ParagraphStyle(name="SubX", fontName="Segoe", fontSize=10, leading=15, textColor=muted, spaceAfter=12))
styles.add(ParagraphStyle(name="HeadX", fontName="Segoe-Bold", fontSize=12, leading=16, textColor=green, spaceBefore=11, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="BodyX", fontName="Segoe", fontSize=9, leading=13.2, textColor=ink, spaceAfter=5))
styles.add(ParagraphStyle(name="SmallX", fontName="Segoe", fontSize=8, leading=11, textColor=muted))
styles.add(ParagraphStyle(name="LabelX", fontName="Segoe-Bold", fontSize=8, leading=11, textColor=green))
styles.add(ParagraphStyle(name="FootX", fontName="Segoe", fontSize=7.5, leading=10, textColor=muted, alignment=TA_CENTER))


def P(text, style="BodyX"):
    return Paragraph(text, styles[style])


def bullet(text):
    return P("• &nbsp; " + text)


story = [P("BriefReady", "TitleX"), P("CodeUnited India 2026 · Round 2 product submission", "SubX")]
meta = Table([
    [P("TEAM", "LabelX"), P("BriefReady", "BodyX"), P("MEMBER", "LabelX"), P("Sebin Mathew · solo entry", "BodyX")],
    [P("PRODUCT", "LabelX"), P("BriefReady", "BodyX"), P("ACCESS", "LabelX"), P("No sign-in required", "BodyX")],
], colWidths=[23*mm, 56*mm, 24*mm, 58*mm])
meta.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#f4f7f2")), ("BOX", (0,0), (-1,-1), .5, line), ("INNERGRID", (0,0), (-1,-1), .3, line), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 8), ("RIGHTPADDING", (0,0), (-1,-1), 7), ("TOPPADDING", (0,0), (-1,-1), 7), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story += [meta, Spacer(1, 4*mm), P("01 — Working product", "HeadX"), P('Product: <link href="https://sebin-gg.github.io/briefready-codeunited-2026/" color="#2f694b">https://sebin-gg.github.io/briefready-codeunited-2026/</link>. It opens directly to a populated sample brief, with no account or login wall.'), P("02 — Public source repository", "HeadX"), P('Source: <link href="https://github.com/sebin-gg/briefready-codeunited-2026" color="#2f694b">https://github.com/sebin-gg/briefready-codeunited-2026</link>. It includes the application source, README, submission summary, and PDF.'), P("03 — Updated PDF", "HeadX"), P("This document updates the Round 1 BriefReady concept with the delivered workflow, implementation details, changes, planned improvements, and limitations."), P("04 — Completed features", "HeadX")]
for item in [
    "Paste a client request or load an example; view a character count and clear the input.",
    "Organize explicit details with a matching source sentence, and identify missing decisions with suggested client questions.",
    "Preserve the original request verbatim in an editable section.",
    "Edit generated content in place and tick off deliverables.",
    "Copy the brief as plain text or export through the browser print-to-PDF flow.",
    "Save the request and edited brief in browser-local storage; adapt the workspace to mobile screens.",
]: story.append(bullet(item))

story += [PageBreak(), P("05 — Tech details", "HeadX"), P("One static page built with semantic HTML, CSS, and vanilla JavaScript. No framework, backend, database, package dependency, account, or external AI service. A local keyword-rule organizer suggests requirements and questions. Browser localStorage holds the current draft on this device. MIT license. Google Fonts are optional; system font fallbacks are set."), P("06 — What changed from Round 1", "HeadX"), P("Round 1 proposed a local Ollama model, span validation, Confirmed / Unclear / Missing labels, contradiction detection, risk-ranked questions, eight typed brief fields, SQLite sessions, and an audit log. This build narrows that plan to a deterministic, browser-side keyword organizer. It keeps no-login access and on-device request handling, but does not implement the planned model, span validator, contradiction checks, risk estimates, typed fields, database, or audit trail. It handles nuance less well and needs human review. No interviews or quantitative evaluation results are claimed."), P("07 — Three substantial Round 3 improvements", "HeadX")]
for item in [
    "Request versioning: paste a revised request and show sentence and requirement changes, what the client answered, and what remains unresolved.",
    "Risk-ranked questions and a client-ready sheet: score open decisions by dependencies, then create an editable sheet quoting the client's words and ordering questions by the work they unblock.",
    "Measured local model path: add optional Ollama-backed extraction and compare it with the rule-only baseline on a published, hand-labelled request set, with source validation retained in code.",
]: story.append(bullet(item))
story += [P("Known bugs and limitations", "HeadX"), P("The English keyword organizer can miss implied needs, misclassify wording, or ask about details already provided. A source quote identifies a matching sentence but does not prove the extracted label is fully entailed by it. It does not verify feasibility, dates, budget, or client intent. Users must review output. Drafts stay in one browser profile; clearing site data removes them, and there is no sync or recovery. Print appearance depends on browser settings. Google Fonts require network access, with local fallbacks when offline. Contradiction detection, risk estimates, span-level validation, model extraction, audit history, interviews, and a measured evaluation set are not implemented or claimed."), P("Contribution fields", "HeadX"), P("Sebin Mathew — AI / ML, Backend, Frontend. Participant: replace this with your own accurate account of work personally reviewed, changed, or built. Codex assisted with the implementation; disclose your review and changes in your individual entry.", "BodyX"), Spacer(1, 2*mm), P("Submission content describes the implemented product and known limits. Round 3 improvements above are planned work, not completed features.", "FootX")]

doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=19*mm, leftMargin=19*mm, topMargin=16*mm, bottomMargin=16*mm, title="BriefReady — CodeUnited India 2026 Round 2", author="BriefReady team")


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(line)
    canvas.line(19*mm, 12*mm, A4[0]-19*mm, 12*mm)
    canvas.setFont("Segoe", 7)
    canvas.setFillColor(muted)
    canvas.drawString(19*mm, 8*mm, "BRIEFREADY  ·  CODEUNITED INDIA 2026")
    canvas.drawRightString(A4[0]-19*mm, 8*mm, f"{doc.page}")
    canvas.restoreState()


doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
