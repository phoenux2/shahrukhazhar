#!/usr/bin/env python3
"""Generate ATS-friendly DOCX + PDF for IPinfo Product Owner application."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "resumes"
PUBLIC = ROOT / "public"

CONTACT = (
    "Dubai, UAE · Lahore, Pakistan  |  +92 324 4135852  |  "
    "shahrukh@phoenux.design  |  linkedin.com/in/shahrukhazhar1  |  "
    "shahrukhazhar.com"
)

SUMMARY = (
    "Product owner–minded builder with 12+ years shipping B2B SaaS and developer "
    "tools from discovery through launch and adoption. Currently Product Lead at "
    "Marketat and Whizpay, and builder of AdVu (ad analytics Q&A). Strong at customer "
    "interviews that go past feature requests, connecting API and data capabilities to "
    "real use cases, and making evidence-backed calls on what to pursue, test, defer, "
    "or stop. Led product experience for Unlayer’s embeddable builder SDK (developer "
    "tools / delivery formats) and Sendoso’s B2B platform during scale; founded "
    "Phoenux.Design to embed with founders, PMs, sales, and engineering on "
    "prioritization and GTM. Technically fluent across data products, APIs, "
    "integrations, and commercial packaging. Comfortable influencing without heavy process."
)

COMPETENCIES = (
    "Customer Discovery · User Interviews · Product Ownership · Prioritization & "
    "Tradeoffs · Evidence-backed Recommendations · Feedback Loops · Roadmap Judgment · "
    "API & Data Products · Developer Tools · B2B SaaS · Technical Constraints · "
    "Cross-functional Collaboration · Sales & Solutions Feedback Triage · Positioning · "
    "Packaging · Pricing Experiments · Go-to-Market · Stakeholder Influence · Agile Delivery"
)

EXPERIENCE = [
    {
        "header": "Marketat — Remote (via Phoenux.Design)",
        "role": "Product Lead  |  Present",
        "bullets": [
            "Lead product for an AI drafting workflow where a person still reviews and the client still approves — human-in-the-loop by design, not automation theater.",
            "Shape discovery, prioritization, and delivery with the Phoenux team so the product ships usable decisions, not just generated text.",
        ],
    },
    {
        "header": "Whizpay — Remote (via Phoenux.Design)",
        "role": "Product Lead  |  Present",
        "bullets": [
            "Lead product for cross-border payments: dollars in via ACH, Fedwire, or SWIFT, held and paid out locally; cards still on the roadmap.",
            "Connect technical rails and compliance constraints to clear customer outcomes for founders and operators moving money across borders.",
        ],
    },
    {
        "header": "AdVu — Remote",
        "role": "Builder / Product Owner  |  Present",
        "bullets": [
            "Built AdVu so teams can connect ad accounts and ask what happened — answers grounded in those numbers, not generic chat.",
            "Own problem framing, data/API surface choices, and the path from question to trustworthy analytics response.",
        ],
    },
    {
        "header": "Phoenux.Design — Dubai, UAE / Remote",
        "role": "Founder & Principal Product Designer (product ownership across client engagements)  |  Sep 2019 – Present",
        "bullets": [
            "Own idea-to-impact for client products: discovery, problem framing, prioritization with founders/PMs, definition, launch readiness, and post-launch refinement.",
            "Run customer and stakeholder interviews to separate root problems from feature requests; translate findings into clear pursue / test / defer / stop recommendations.",
            "Build lightweight feedback loops across sales, solutions, support, and engineering so market signals and support patterns shape the next bets.",
            "Partner with commercial stakeholders on positioning and packaging; keep process pragmatic—enough structure to ship and learn, not bureaucracy.",
            "Embed designers inside product orgs (Foodics, STC, Dealpath, Listen Labs, and enterprise/ServiceNow work) while staying accountable for adoption and delivery quality.",
            "Studio vehicle for current product leadership on Marketat and Whizpay, plus building AdVu.",
        ],
    },
    {
        "header": "Unlayer (YC W22) — Dubai, UAE",
        "role": "Lead Product Designer  |  Aug 2022 – Jan 2026",
        "bullets": [
            "Led product experience for a widely adopted embeddable email/page builder SDK used by enterprises (e.g. Netflix, Bank of America, Fidelity)—developer tools with API-style integration and delivery-format constraints.",
            "Connected technical capabilities (editor depth, templates, console, generative image workflows) to customer value for both developers embedding the SDK and end users editing content.",
            "Partnered with product, engineering, and leadership on roadmap tradeoffs; clarified complex workflows while protecting power-user depth.",
            "Drove monetization and packaging surfaces inside the product (upsells, plan gates, collaboration tiers) tied to usage and commercial outcomes—not vanity features.",
            "Reduced support friction on high-volume workflows (e.g. image editing/resizing) by redesigning based on real failure patterns; improved discoverability and cut user errors.",
            "Managed the template design function as a content/delivery surface with quality standards and throughput.",
        ],
    },
    {
        "header": "Sendoso — Phoenix, AZ",
        "role": "Senior Product Designer  |  Oct 2019 – Jul 2022",
        "bullets": [
            "Joined during Sendoso’s $100M raise; owned design across send flows, marketplace, tracking, Salesforce campaign linking, Teams & Users, and recipient experiences.",
            "Conducted discovery with marketers and senders; mapped journey friction; reframed Touches from feature pile-ups into a guided creation system tied to CRM campaigns.",
            "Raised monthly active users ~30% by unifying Touch creation, marketplace paths, and shared send visibility (tracker + notifications)—adoption as the success metric.",
            "Triaged product and operational feedback with product, sales, and CX (e.g. seat limits, Active Admin workarounds) into prioritized in-product fixes and upgrade nudges.",
            "Co-created Cameo integration for personalized video-with-gift; strong product marketing signal; stayed honest about mixed commercial outcomes and learning.",
            "Designed Salesforce-managed-app and integration surfaces—bridging platform data, delivery formats, and seller workflows.",
        ],
    },
    {
        "header": "Tintash — Lahore, Pakistan",
        "role": "Senior UI/UX Designer  |  Feb 2019 – Oct 2019",
        "bullets": [
            "Designed web/mobile products for international clients; ran POC work that helped pre-sales validate demand and land engagements.",
        ],
    },
    {
        "header": "Kwanso — Lahore, Pakistan",
        "role": "Senior UX Designer  |  May 2017 – Jan 2019",
        "bullets": [
            "Sole designer among 40+ engineers; reasoned daily about technical constraints while shipping retail, ecommerce, edtech, healthtech, and Whirlpool Bluetooth product experiences.",
            "Helped startup clients present investable products; several raised $20M+ pre-seed with product clarity as a differentiator.",
        ],
    },
    {
        "header": "TkXel — Lahore, Pakistan",
        "role": "UI/UX Designer  |  Feb 2014 – Sep 2016",
        "bullets": [
            "Grew design from a two-person function into a department; discovery through delivery for TCS Pakistan, Ford, Barclays, NBCUniversal, and other brands.",
        ],
    },
    {
        "header": "PopCorn — Lahore, Pakistan",
        "role": "Co-Founder  |  Jan 2015 – Jan 2016",
        "bullets": [
            "Co-founded a design and digital media agency; shipped web and brand work for consumer clients including Royal Balm and Fatburger.",
        ],
    },
]

IMPACT = [
    "Marketat / Whizpay / AdVu: current product leadership and ownership across AI drafting, cross-border payments, and ad-account analytics.",
    "Unlayer: enterprise-grade SDK/editor product direction; packaging and upsell surfaces aligned to revenue; lower support load on critical editing flows.",
    "Sendoso: ~30% MAU lift; Salesforce-linked campaign/send system; marketplace and admin improvements for global expansion readiness.",
    "Phoenux: multi-region studio embedding product discovery and delivery with founders and cross-functional teams.",
]


def set_run_font(run, name: str = "Calibri", size: int = 10, bold: bool = False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)


def add_heading_para(doc: Document, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text.upper())
    set_run_font(run, size=11, bold=True)
    return p


def add_body(doc: Document, text: str, *, bold: bool = False, size: int = 10, space_after: int = 4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return p


def add_bullet(doc: Document, text: str):
    p = doc.add_paragraph(style="List Bullet")
    p.clear()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(0.25)
    run = p.add_run(text)
    set_run_font(run, size=10)
    return p


def build_docx(path: Path):
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.55)
        section.bottom_margin = Inches(0.55)
        section.left_margin = Inches(0.65)
        section.right_margin = Inches(0.65)

    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name.paragraph_format.space_after = Pt(2)
    r = name.add_run("SHAHRUKH AZHAR")
    set_run_font(r, size=16, bold=True)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_after = Pt(2)
    r = contact.add_run(CONTACT)
    set_run_font(r, size=9)

    target = doc.add_paragraph()
    target.alignment = WD_ALIGN_PARAGRAPH.CENTER
    target.paragraph_format.space_after = Pt(6)
    r = target.add_run(
        "Product Owner  |  B2B Data, APIs & Developer Products"
    )
    set_run_font(r, size=10, bold=True)

    add_heading_para(doc, "Professional Summary")
    add_body(doc, SUMMARY, space_after=6)

    add_heading_para(doc, "Core Competencies")
    add_body(doc, COMPETENCIES, space_after=6)

    add_heading_para(doc, "Professional Experience")
    for job in EXPERIENCE:
        add_body(doc, job["header"], bold=True, space_after=0)
        add_body(doc, job["role"], space_after=2)
        for b in job["bullets"]:
            add_bullet(doc, b)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    add_heading_para(doc, "Selected Impact")
    for line in IMPACT:
        add_bullet(doc, line)

    add_heading_para(doc, "Education")
    add_body(
        doc,
        "Bahria University — Lahore, Pakistan",
        bold=True,
        space_after=0,
    )
    add_body(
        doc,
        "Bachelor of Science in Information Technology (Project Management focus)  |  2014 – 2018",
        space_after=6,
    )

    add_heading_para(doc, "Tools")
    add_body(
        doc,
        "Figma · FigJam · Miro · Jira · Confluence · Notion · Analytics (GA / product analytics) · Prototyping & validation tooling",
        space_after=0,
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def build_pdf(path: Path):
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Name",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=16,
            alignment=1,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Center",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=8.5,
            alignment=1,
            spaceAfter=2,
            leading=11,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Target",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            alignment=1,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="H",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10.5,
            spaceBefore=8,
            spaceAfter=3,
            textColor="black",
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="JobHead",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9.5,
            leading=12,
            spaceBefore=4,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            name="JobRole",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=11,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ResumeBullet",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=11.5,
            leftIndent=12,
            bulletIndent=0,
            spaceAfter=1.5,
        )
    )

    story = [
        Paragraph("SHAHRUKH AZHAR", styles["Name"]),
        Paragraph(CONTACT.replace(" | ", " · "), styles["Center"]),
        Paragraph(
            "Product Owner  |  B2B Data, APIs &amp; Developer Products",
            styles["Target"],
        ),
        Paragraph("PROFESSIONAL SUMMARY", styles["H"]),
        Paragraph(SUMMARY.replace("–", "-").replace("—", "-"), styles["Body"]),
        Paragraph("CORE COMPETENCIES", styles["H"]),
        Paragraph(COMPETENCIES.replace("·", "·"), styles["Body"]),
        Paragraph("PROFESSIONAL EXPERIENCE", styles["H"]),
    ]

    for job in EXPERIENCE:
        story.append(Paragraph(job["header"].replace("&", "&amp;"), styles["JobHead"]))
        story.append(Paragraph(job["role"].replace("&", "&amp;"), styles["JobRole"]))
        for b in job["bullets"]:
            clean = (
                b.replace("&", "&amp;")
                .replace("–", "-")
                .replace("—", "-")
                .replace("’", "'")
            )
            story.append(Paragraph(f"• {clean}", styles["ResumeBullet"]))
        story.append(Spacer(1, 4))

    story.append(Paragraph("SELECTED IMPACT", styles["H"]))
    for line in IMPACT:
        story.append(
            Paragraph(
                f"• {line.replace('–', '-').replace('—', '-').replace('&', '&amp;')}",
                styles["ResumeBullet"],
            )
        )

    story.append(Paragraph("EDUCATION", styles["H"]))
    story.append(
        Paragraph(
            "<b>Bahria University</b> - Lahore, Pakistan",
            styles["Body"],
        )
    )
    story.append(
        Paragraph(
            "Bachelor of Science in Information Technology (Project Management focus)  |  2014 - 2018",
            styles["Body"],
        )
    )
    story.append(Paragraph("TOOLS", styles["H"]))
    story.append(
        Paragraph(
            "Figma · FigJam · Miro · Jira · Confluence · Notion · Analytics (GA / product analytics) · Prototyping &amp; validation tooling",
            styles["Body"],
        )
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.6 * inch,
        rightMargin=0.6 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch,
        title="Shahrukh Azhar — Product Owner Resume (IPinfo)",
        author="Shahrukh Azhar",
    )
    doc.build(story)


def main():
    docx_path = OUT_DIR / "Shahrukh-Azhar-IPinfo-Product-Owner.docx"
    pdf_path = OUT_DIR / "Shahrukh-Azhar-IPinfo-Product-Owner.pdf"
    build_docx(docx_path)
    build_pdf(pdf_path)

    # Mirror into public + root ATS filename for site download consistency
    public_docx = PUBLIC / "Shahrukh-Azhar-Resume-IPinfo-Product-Owner.docx"
    public_pdf = PUBLIC / "Shahrukh-Azhar-Resume-IPinfo-Product-Owner.pdf"
    public_docx.write_bytes(docx_path.read_bytes())
    public_pdf.write_bytes(pdf_path.read_bytes())

    print(f"Wrote {docx_path}")
    print(f"Wrote {pdf_path}")
    print(f"Mirrored to {public_docx.name} and {public_pdf.name}")


if __name__ == "__main__":
    main()
