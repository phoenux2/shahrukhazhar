#!/usr/bin/env python3
"""Generate the IPinfo Product Owner resume as Markdown, DOCX, and PDF from one source."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "resumes"
BASENAME = "Shahrukh-Azhar-IPinfo-Product-Owner"

# Liberation Sans is metric-compatible with Arial; embedding a real TTF keeps
# text extraction clean (no ligature glyphs or unmapped bullets) for ATS parsers.
FONT_DIR = Path("/usr/share/fonts/truetype/liberation")

NAME = "SHAHRUKH AZHAR"
CONTACT = (
    "Dubai, UAE | +92 324 4135852 | shahrukh@phoenux.design | "
    "linkedin.com/in/shahrukhazhar1 | shahrukhazhar.com"
)
HEADLINE = "Product Owner | Customer Discovery | B2B Data, APIs & Developer Tools"

SUMMARY = (
    "Product leader with 12+ years in B2B SaaS and developer tools, taking products from "
    "customer discovery through launch and adoption. Currently Product Lead at Whizpay and "
    "building Marketat AI as my own initiative. Recently fractional Design & Product Owner "
    "at AdVu (Apr-Aug 2026). Previously led product experience for Unlayer's embeddable "
    "SDK (YC W22) and Sendoso's B2B platform through its $100M raise. Comfortable with "
    "agentic workflows and AI product surfaces. Known for interviews that get past feature "
    "requests, connecting API and data capabilities to real use cases, and evidence-backed "
    "calls on what to pursue, test, or stop."
)

SKILLS = [
    (
        "Product",
        "Product Ownership, Product Discovery, Customer Interviews, Prioritization & Tradeoffs, "
        "Roadmapping, Idea-to-Launch Delivery, Feedback Loops, Evidence-based Recommendations",
    ),
    (
        "Technical",
        "APIs & SDKs, Data Products, Developer Tools, Salesforce Integrations, "
        "Payment Rails (ACH, Fedwire, SWIFT), AI/LLM Products, Agentic Workflows, "
        "Technical Constraints",
    ),
    (
        "Commercial",
        "Go-to-Market, Positioning, Packaging & Monetization, Adoption Metrics, "
        "Cross-functional Collaboration, Stakeholder Management",
    ),
]

EXPERIENCE = [
    {
        "company": "Whizpay",
        "location": "Remote",
        "title": "Product Lead",
        "dates": "Sep 2026 – Present",
        "bullets": [
            "Own product for a cross-border payments platform: USD inflows via ACH, Fedwire, and SWIFT, balance holding, and local payouts.",
            "Translate partner-bank rails and compliance constraints into clear product scope, and sequence the roadmap including upcoming card issuing.",
        ],
    },
    {
        "company": "Marketat AI",
        "location": "Remote",
        "title": "Founder & Product Lead",
        "dates": "Nov 2026 – Present",
        "bullets": [
            "Own initiative: an AI drafting platform with agentic workflows, built around human review and client approval before anything is sent.",
            "Run discovery, prioritization, and delivery; define where automation stops and human judgment takes over.",
        ],
    },
    {
        "company": "AdVu",
        "location": "Remote",
        "title": "Fractional Design & Product Owner",
        "dates": "Apr 2026 – Aug 2026",
        "bullets": [
            "Fractional design and product ownership for an analytics assistant that connected to ad accounts and answered performance questions from account data.",
            "Owned problem framing, ad-platform data integration choices, and answer accuracy through the engagement.",
        ],
    },
    {
        "company": "Ferd.AI",
        "location": "Remote",
        "title": "Founder",
        "dates": "Oct 2024 – Present (paused)",
        "bullets": [
            "Built an AI agent for design ops and front-end handoff using agentic workflows; paused it once foundation-model tooling overtook the approach rather than keep funding a weakening bet.",
        ],
    },
    {
        "company": "Phoenux.Design",
        "location": "Dubai, UAE",
        "title": "Founder & Principal Product Designer",
        "dates": "Sep 2019 – Present",
        "bullets": [
            "Founded a product design studio that embeds with client product teams, including Foodics, STC, Dealpath, Listen Labs, and ServiceNow-based enterprise work.",
            "Lead discovery workshops and stakeholder alignment with founders, executives, and product leaders; turn findings into scoped, prioritized recommendations.",
            "Hire and place designers inside client teams; accountable for delivery quality across concurrent engagements.",
        ],
    },
    {
        "company": "Unlayer (YC W22)",
        "location": "Dubai, UAE",
        "title": "Lead Product Designer",
        "dates": "Aug 2022 – Jan 2026",
        "bullets": [
            "Led product experience for an embeddable email and page builder SDK used by enterprises including Netflix, Bank of America, and Fidelity; grew from product designer to leading design across the platform.",
            "Helped clarify product direction with stakeholders as evidence showed revenue concentrated in Embed (B2B SDK) while Studio (B2C) needed heavy marketing spend for limited conversion.",
            "Worked with product and engineering on roadmap tradeoffs across editor, console, and templates, balancing developer integration constraints with end-user usability.",
            "Shaped in-product packaging and monetization: premium templates, custom domains, collaboration tiers, and plan-gated features as upgrade triggers.",
            "Turned generative image AI into a structured prompt workflow; reduced support tickets on image editing and resizing; managed the template design team.",
        ],
    },
    {
        "company": "Sendoso",
        "location": "Phoenix, AZ",
        "title": "Senior Product Designer",
        "dates": "Oct 2019 – Jul 2022",
        "bullets": [
            "Joined during the $100M raise; owned design across send flows, marketplace, tracking, admin, and Salesforce integrations.",
            "Interviewed marketers and senders, mapped the journey, and rebuilt Touch creation into one guided flow linked to Salesforce campaigns; monthly active users rose ~30%.",
            "Used churn analysis and CX feedback (seat-limit overages, admin workarounds) to prioritize Teams & Users fixes and in-product upgrade prompts.",
            "Led Marketplace design for local vendors ahead of EU expansion, when Sendoso Direct was handling 500K+ gifts a month.",
            "Co-created the Cameo integration, pairing personalized celebrity video messages with gifts.",
        ],
    },
    {
        "company": "Tintash",
        "location": "Lahore, Pakistan",
        "title": "Senior UI/UX Designer",
        "dates": "Feb 2019 – Oct 2019",
        "bullets": [
            "Built proofs of concept that helped pre-sales win new client engagements.",
        ],
    },
    {
        "company": "Kwanso",
        "location": "Lahore, Pakistan",
        "title": "Senior UX Designer",
        "dates": "May 2017 – Jan 2019",
        "bullets": [
            "Sole designer among 40+ engineers across retail, ecommerce, edtech, and healthtech; several startup clients raised $20M+ pre-seed; designed Whirlpool Bluetooth product experiences.",
        ],
    },
    {
        "company": "TkXel",
        "location": "Lahore, Pakistan",
        "title": "UI/UX Designer",
        "dates": "Feb 2014 – Sep 2016",
        "bullets": [
            "Second member of the design team and helped grow it into a department; work for Ford, Barclays, NBCUniversal, and TCS Pakistan.",
        ],
    },
]

EDUCATION = (
    "Bahria University, Lahore, Pakistan",
    "Bachelor of Science in Information Technology (Project Management focus) | 2014 – 2018",
)

TOOLS = "Jira, Confluence, Notion, Google Analytics, Hotjar, Maze, Miro, Figma"


def job_header(job: dict) -> str:
    return f"{job['title']} | {job['company']} | {job['location']} | {job['dates']}"


def build_markdown(path: Path):
    lines = [
        f"# {NAME}",
        CONTACT,
        "",
        f"**{HEADLINE}**",
        "",
        "## PROFESSIONAL SUMMARY",
        SUMMARY,
        "",
        "## SKILLS",
    ]
    lines += [f"- **{label}:** {items}" for label, items in SKILLS]
    lines += ["", "## PROFESSIONAL EXPERIENCE"]
    for job in EXPERIENCE:
        lines += ["", f"### {job_header(job)}"]
        lines += [f"- {b}" for b in job["bullets"]]
    lines += [
        "",
        "## EDUCATION",
        f"**{EDUCATION[0]}**  ",
        EDUCATION[1],
        "",
        "## TOOLS",
        TOOLS,
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def set_run_font(run, size: float = 10, bold: bool = False):
    run.font.name = "Arial"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Arial")
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)


def docx_para(doc, text, *, size=10, bold=False, center=False, before=0, after=3, style=None):
    p = doc.add_paragraph(style=style)
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    set_run_font(p.add_run(text), size=size, bold=bold)
    return p


def build_docx(path: Path):
    doc = Document()
    for section in doc.sections:
        section.top_margin = section.bottom_margin = Inches(0.55)
        section.left_margin = section.right_margin = Inches(0.7)

    docx_para(doc, NAME, size=16, bold=True, center=True, after=2)
    docx_para(doc, CONTACT, size=9, center=True, after=2)
    docx_para(doc, HEADLINE, size=10, bold=True, center=True, after=6)

    def heading(text):
        docx_para(doc, text, size=11, bold=True, before=8, after=3)

    heading("PROFESSIONAL SUMMARY")
    docx_para(doc, SUMMARY, after=4)

    heading("SKILLS")
    for label, items in SKILLS:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        set_run_font(p.add_run(f"{label}: "), bold=True)
        set_run_font(p.add_run(items))

    heading("PROFESSIONAL EXPERIENCE")
    for job in EXPERIENCE:
        docx_para(doc, job_header(job), bold=True, before=4, after=2)
        for b in job["bullets"]:
            docx_para(doc, b, style="List Bullet", after=1)

    heading("EDUCATION")
    docx_para(doc, EDUCATION[0], bold=True, after=0)
    docx_para(doc, EDUCATION[1], after=4)

    heading("TOOLS")
    docx_para(doc, TOOLS, after=0)

    doc.save(path)


def build_pdf(path: Path):
    pdfmetrics.registerFont(TTFont("Body", str(FONT_DIR / "LiberationSans-Regular.ttf")))
    pdfmetrics.registerFont(TTFont("Body-Bold", str(FONT_DIR / "LiberationSans-Bold.ttf")))
    pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold")

    def style(name, **kw):
        base = dict(fontName="Body", fontSize=9.3, leading=12, spaceAfter=0)
        base.update(kw)
        return ParagraphStyle(name, **base)

    s_name = style("Name", fontName="Body-Bold", fontSize=16, leading=19, alignment=1, spaceAfter=2)
    s_center = style("Center", fontSize=8.8, alignment=1, spaceAfter=2)
    s_headline = style("Headline", fontName="Body-Bold", fontSize=10, alignment=1, spaceAfter=6)
    s_h = style("H", fontName="Body-Bold", fontSize=10.5, spaceBefore=8, spaceAfter=3)
    s_body = style("Body", spaceAfter=3)
    s_job = style("Job", fontName="Body-Bold", spaceBefore=5, spaceAfter=1.5)
    s_bullet = style(
        "ResumeBullet", leftIndent=11, bulletIndent=1, bulletFontName="Body", spaceAfter=1.2
    )

    def p(text, st, **kw):
        return Paragraph(escape(text), st, **kw)

    story = [
        p(NAME, s_name),
        p(CONTACT, s_center),
        p(HEADLINE, s_headline),
        p("PROFESSIONAL SUMMARY", s_h),
        p(SUMMARY, s_body),
        p("SKILLS", s_h),
    ]
    for label, items in SKILLS:
        story.append(Paragraph(f"<b>{escape(label)}:</b> {escape(items)}", s_body))

    story.append(p("PROFESSIONAL EXPERIENCE", s_h))
    for job in EXPERIENCE:
        story.append(p(job_header(job), s_job))
        for b in job["bullets"]:
            story.append(p(b, s_bullet, bulletText="•"))

    story += [
        p("EDUCATION", s_h),
        Paragraph(f"<b>{escape(EDUCATION[0])}</b>", s_body),
        p(EDUCATION[1], s_body),
        p("TOOLS", s_h),
        p(TOOLS, s_body),
        Spacer(1, 0),
    ]

    SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.65 * inch,
        rightMargin=0.65 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch,
        title="Shahrukh Azhar - Product Owner Resume",
        author="Shahrukh Azhar",
    ).build(story)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_markdown(OUT_DIR / f"{BASENAME}.md")
    build_docx(OUT_DIR / f"{BASENAME}.docx")
    build_pdf(OUT_DIR / f"{BASENAME}.pdf")
    print(f"Wrote {BASENAME}.md/.docx/.pdf to {OUT_DIR}")


if __name__ == "__main__":
    main()
