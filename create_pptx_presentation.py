"""
Generates a modern, professional 16:9 widescreen PowerPoint presentation (.pptx)
for the B.Tech Biomedical Engineering Capstone Project: HemaLens CBC Analysis System.
"""

import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]

    # Color Palette
    BG_LIGHT = RGBColor(247, 246, 251)   # #F7F6FB
    PRIMARY = RGBColor(20, 16, 28)       # #14101C
    ACCENT = RGBColor(111, 95, 232)      # #6F5FE8
    MUTED = RGBColor(117, 109, 138)      # #756D8A
    WHITE = RGBColor(255, 255, 255)
    GREEN = RGBColor(5, 150, 105)        # #059669
    BLUE = RGBColor(37, 99, 235)         # #2563EB
    AMBER = RGBColor(217, 119, 6)        # #D97706
    RED = RGBColor(220, 38, 38)          # #DC2626
    CARD_BG = RGBColor(255, 255, 255)
    CARD_BORDER = RGBColor(207, 201, 223)

    def add_header(slide, title_text, category_text="BIOMEDICAL ENGINEERING CAPSTONE // HEMATOLOGY INTELLIGENCE"):
        # Top category eyebrow
        eyebrow_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_e = eyebrow_box.text_frame
        tf_e.word_wrap = True
        p_e = tf_e.paragraphs[0]
        p_e.text = category_text.upper()
        p_e.font.size = Pt(9.5)
        p_e.font.bold = True
        p_e.font.color.rgb = ACCENT
        p_e.font.name = "Arial"

        # Main Slide Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.7))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = PRIMARY
        p_t.font.name = "Arial"

    # ==================== SLIDE 1: TITLE SLIDE ====================
    slide1 = prs.slides.add_slide(blank_layout)
    # Background card
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_LIGHT
    bg1.line.color.rgb = BG_LIGHT

    # Center card
    card1 = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(0.9), Inches(10.933), Inches(5.7))
    card1.fill.solid()
    card1.fill.fore_color.rgb = WHITE
    card1.line.color.rgb = CARD_BORDER
    card1.line.width = Pt(1.5)

    tb1 = slide1.shapes.add_textbox(Inches(1.8), Inches(1.3), Inches(9.733), Inches(4.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "FINAL YEAR B.TECH CAPSTONE PROJECT PRESENTATION"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    p = tf1.add_paragraph()
    p.text = "Development of a Web-Based Complete Blood Count (CBC) Report Analysis and Interpretation System"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_before = Pt(12)
    p.space_after = Pt(8)

    p = tf1.add_paragraph()
    p.text = "HemaLens — 100% Client-Side Biomedical Decision-Support & Educational Tool"
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = ACCENT
    p.space_after = Pt(28)

    p = tf1.add_paragraph()
    p.text = "Department of Biomedical Engineering • School of Advanced Engineering\nUniversity of Petroleum and Energy Studies (UPES), Dehradun\nAcademic Year 2026–2027"
    p.font.size = Pt(11.5)
    p.font.color.rgb = MUTED

    p = tf1.add_paragraph()
    p.text = "Live Deployment: http://text2handwriting.me/hemalens-cbc/ • Tech: HTML5 / CSS3 / ES6+ / Native SVG"
    p.font.size = Pt(10)
    p.font.name = "Consolas"
    p.font.color.rgb = GREEN
    p.space_before = Pt(14)

    # ==================== SLIDE 2: PROBLEM STATEMENT ====================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Problem Statement & Clinical Motivation")

    col_w = Inches(3.64)
    col_gap = Inches(0.4)
    left_base = Inches(0.8)
    top_pos = Inches(1.8)
    h_pos = Inches(4.9)

    cards_data2 = [
        ("Static Numerical Tables", "Traditional laboratory printouts display 15+ isolated values inside generic tables. Non-specialists, students, and patients struggle to identify subtle shifts without visual context.", RED),
        ("Reference Range Ambiguity", "Hematological reference ranges depend strictly on age and biological sex (e.g., adult male vs female Hb, pediatric cell volumes). Static paper reports frequently omit demographic nuance.", AMBER),
        ("Multi-Parameter Synthesis Gap", "Disorders like microcytic hypochromic anemia or acute bacterial leukocytosis require cross-referencing multiple parameters (Hb + MCV + MCH + RDW). Existing hospital LIS are closed and expensive.", BLUE)
    ]

    for i, (ctitle, cdesc, ccolor) in enumerate(cards_data2):
        cleft = left_base + i * (col_w + col_gap)
        card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cleft, top_pos, col_w, h_pos)
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = ccolor
        card.line.width = Pt(1.5)

        tb = slide2.shapes.add_textbox(cleft + Inches(0.2), top_pos + Inches(0.3), col_w - Inches(0.4), h_pos - Inches(0.6))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = f"0{i+1}"
        p0.font.size = Pt(24)
        p0.font.bold = True
        p0.font.color.rgb = ccolor

        p1 = tf.add_paragraph()
        p1.text = ctitle
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = PRIMARY
        p1.space_before = Pt(10)
        p1.space_after = Pt(10)

        p2 = tf.add_paragraph()
        p2.text = cdesc
        p2.font.size = Pt(11)
        p2.font.color.rgb = MUTED

    # ==================== SLIDE 3: OBJECTIVES & SCOPE ====================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Project Objectives & Technical Scope")

    card3_l = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.9))
    card3_l.fill.solid()
    card3_l.fill.fore_color.rgb = WHITE
    card3_l.line.color.rgb = CARD_BORDER

    tb3_l = slide3.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.5))
    tf3_l = tb3_l.text_frame
    tf3_l.word_wrap = True
    p = tf3_l.paragraphs[0]
    p.text = "Key Project Objectives"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    objs = [
        "15-Parameter Coverage: Red blood cells, 5-part white cell differential, and thrombocytes.",
        "Demographic Cohort Adjustments: Automated evaluation against Adult Male, Adult Female, and Pediatric ranges.",
        "Visual Reference Analytics: Normalized 0.0–1.0 Bullet SVG and WBC Differential Donut SVG charts.",
        "Rule-Based Pattern Synthesis: Diagnostic pattern detection for anemia morphologies, infection responses, and bleeding alerts.",
        "Institutional Reporting: A4 print-ready laboratory report and structured JSON export."
    ]
    for obj in objs:
        p = tf3_l.add_paragraph()
        p.text = f"• {obj}"
        p.font.size = Pt(11)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    card3_r = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    card3_r.fill.solid()
    card3_r.fill.fore_color.rgb = WHITE
    card3_r.line.color.rgb = CARD_BORDER

    tb3_r = slide3.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf3_r = tb3_r.text_frame
    tf3_r.word_wrap = True
    p = tf3_r.paragraphs[0]
    p.text = "Architecture & Constraints"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    scopes = [
        "Zero-Cost Guarantee: 100% open-source, client-side HTML5, CSS3, and Vanilla JavaScript (ES6+).",
        "Zero External Server Latency: All range evaluations, synthesis logic, and SVG charts execute in <50ms.",
        "Offline-Capable: Operates seamlessly without internet connection or external API keys.",
        "Non-Diagnostic Educational Boundary: Specifically tailored as an educational clinical decision-support tool."
    ]
    for s in scopes:
        p = tf3_r.add_paragraph()
        p.text = f"• {s}"
        p.font.size = Pt(11)
        p.font.color.rgb = MUTED
        p.space_before = Pt(10)

    # ==================== SLIDE 4: PARAMETERS COVERED ====================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "15 Complete Blood Count (CBC) Parameters Evaluated")

    panels = [
        ("Red Blood Cell (RBC) Panel", ["Hemoglobin (Hb) — Oxygen transport", "Red Blood Cell Count (RBC) — Total erythrocytes", "Hematocrit (PCV) — Packed cell volume %", "Mean Corpuscular Volume (MCV) — Cell size", "Mean Corpuscular Hb (MCH) — Hb mass per cell", "MCHC — Cellular Hb concentration", "Red Cell Dist Width (RDW) — Anisocytosis %"], BLUE),
        ("WBC & Differential Panel", ["Total Leukocyte Count (WBC) — Immune surveillance", "Neutrophils (NEUT %) — Bacterial defense", "Lymphocytes (LYMPH %) — Viral / adaptive immunity", "Monocytes (MONO %) — Phagocytosis & chronic recovery", "Eosinophils (EOS %) — Allergic & parasitic defense", "Basophils (BASO %) — Hypersensitivity mediation"], ACCENT),
        ("Platelet (Hemostasis) Panel", ["Platelet Count (PLT) — Primary hemostasis / clotting", "Mean Platelet Volume (MPV) — Average thrombocyte size", "Critical Low Bleeding Alert (< 50 ×10³/µL)", "100% Sum Differential Verification Rule"], GREEN)
    ]

    for i, (ptitle, pitems, pcolor) in enumerate(panels):
        cleft = left_base + i * (col_w + col_gap)
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cleft, top_pos, col_w, h_pos)
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = pcolor
        card.line.width = Pt(1.5)

        tb = slide4.shapes.add_textbox(cleft + Inches(0.2), top_pos + Inches(0.25), col_w - Inches(0.4), h_pos - Inches(0.5))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = ptitle
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = pcolor

        for item in pitems:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(9.5)
            p.font.color.rgb = PRIMARY
            p.space_before = Pt(6)

    # ==================== SLIDE 5: MULTI-PAGE WORKFLOW ====================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "System Architecture: 5-Page User Journey")

    step_w = Inches(2.1)
    step_gap = Inches(0.3)
    step_top = Inches(2.2)
    step_h = Inches(4.3)

    pages = [
        ("index.html", "Home / Showcase", "Hero showcase, 4-case interactive preview stage, and one-click clinical presets."),
        ("enter.html", "Specimen Entry", "Demographics, 15 inputs with live feedback, and WBC differential meter."),
        ("analysis.html", "Analysis Dashboard", "KPI summary, Normalized Range SVG, Donut chart, and filter tabs."),
        ("report.html", "Print Report", "A4 formatted printable report, JSON download, and signature block."),
        ("reference.html", "Reference Atlas", "Demographic ranges, real-time parameter search, and equations.")
    ]

    for i, (pfile, ptitle, pdesc) in enumerate(pages):
        pleft = left_base + i * (step_w + step_gap)
        card = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, pleft, step_top, step_w, step_h)
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER

        tb = slide5.shapes.add_textbox(pleft + Inches(0.12), step_top + Inches(0.2), step_w - Inches(0.24), step_h - Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = f"STEP 0{i+1}"
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = ACCENT

        p1 = tf.add_paragraph()
        p1.text = ptitle
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = PRIMARY
        p1.space_before = Pt(4)

        p_f = tf.add_paragraph()
        p_f.text = pfile
        p_f.font.size = Pt(9)
        p_f.font.name = "Consolas"
        p_f.font.color.rgb = MUTED
        p_f.space_after = Pt(8)

        p2 = tf.add_paragraph()
        p2.text = pdesc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = PRIMARY

    # ==================== SLIDE 6: MATHEMATICAL FORMULATIONS ====================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Core Mathematical & Biomedical Algorithms")

    card6_1 = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.9))
    card6_1.fill.solid()
    card6_1.fill.fore_color.rgb = WHITE
    card6_1.line.color.rgb = CARD_BORDER

    tb6_1 = slide6.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.5))
    tf6_1 = tb6_1.text_frame
    tf6_1.word_wrap = True
    p = tf6_1.paragraphs[0]
    p.text = "1. Normalized Range Mapping"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    p = tf6_1.add_paragraph()
    p.text = "Normalizes parameters with distinct clinical dimensions (g/dL, fL, %, ×10³/µL) onto a single unified 0.0–1.0 physiological scale:"
    p.font.size = Pt(10.5)
    p.font.color.rgb = PRIMARY
    p.space_before = Pt(6)

    p = tf6_1.add_paragraph()
    p.text = "normPos = (Observed - Min) / (Max - Min)"
    p.font.name = "Consolas"
    p.font.bold = True
    p.font.color.rgb = ACCENT
    p.space_before = Pt(8)
    p.space_after = Pt(8)

    p = tf6_1.add_paragraph()
    p.text = "• normPos = 0.0 maps to demographic lower reference bound.\n" \
             "• normPos = 1.0 maps to demographic upper reference bound.\n" \
             "• Shaded green region [0.0, 1.0] visually highlights balance."
    p.font.size = Pt(10)
    p.font.color.rgb = MUTED

    card6_2 = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    card6_2.fill.solid()
    card6_2.fill.fore_color.rgb = WHITE
    card6_2.line.color.rgb = CARD_BORDER

    tb6_2 = slide6.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf6_2 = tb6_2.text_frame
    tf6_2.word_wrap = True
    p = tf6_2.paragraphs[0]
    p.text = "2. Deviation & Differential Balance"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    p = tf6_2.add_paragraph()
    p.text = "Percentage Out-of-Range Deviation:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_before = Pt(6)

    p = tf6_2.add_paragraph()
    p.text = "If Observed < Min:  -((Min - Observed) / Min) * 100%\n" \
             "If Observed > Max:  +((Observed - Max) / Max) * 100%"
    p.font.name = "Consolas"
    p.font.bold = True
    p.font.color.rgb = RED
    p.space_before = Pt(4)

    p = tf6_2.add_paragraph()
    p.text = "WBC Differential Balance Equation:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_before = Pt(12)

    p = tf6_2.add_paragraph()
    p.text = "Sum = Neut% + Lymph% + Mono% + Eos% + Baso% (~100%)"
    p.font.name = "Consolas"
    p.font.bold = True
    p.font.color.rgb = GREEN
    p.space_before = Pt(4)

    # ==================== SLIDE 7: RULE-BASED PATTERN SYNTHESIS ====================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Rule-Based Multi-Parameter Pattern Synthesis Engine")

    rules_data = [
        ("Microcytic Hypochromic Anemia", "Hb < Min AND MCV < 80 fL AND MCH < 27 pg", "Paired with elevated RDW (>14.5%) indicates high anisocytosis typical of iron deficiency or thalassemia trait.", RED),
        ("Leukocytosis with Neutrophilia", "WBC > Max AND Neutrophils > 70%", "Classically indicates acute bacterial infection, severe tissue inflammation, or acute physiological stress.", AMBER),
        ("Critical Thrombocytopenia Alert", "Platelets < 50 ×10³/µL (Critical Threshold)", "Carries elevated risk of spontaneous mucosal or intracranial bleeding requiring immediate clinical intervention.", RED),
        ("All Normal Physiological Profile", "All 15 parameters within demographic bounds", "Confirms balanced hematopoiesis across erythrocytic, leukocytic, and thrombocytic cell lines.", GREEN)
    ]

    r_top = Inches(1.8)
    r_h = Inches(1.1)
    r_w = Inches(11.7)

    for i, (rtitle, rcond, rdesc, rcolor) in enumerate(rules_data):
        cy = r_top + i * (r_h + Inches(0.18))
        card = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), cy, r_w, r_h)
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = rcolor
        card.line.width = Pt(1.5)

        tb = slide7.shapes.add_textbox(Inches(1.0), cy + Inches(0.1), r_w - Inches(0.4), r_h - Inches(0.2))
        tf = tb.text_frame
        tf.word_wrap = True

        p0 = tf.paragraphs[0]
        p0.text = f"{rtitle}  |  Logic: {rcond}"
        p0.font.size = Pt(12)
        p0.font.bold = True
        p0.font.color.rgb = rcolor

        p1 = tf.add_paragraph()
        p1.text = rdesc
        p1.font.size = Pt(10)
        p1.font.color.rgb = PRIMARY

    # ==================== SLIDE 8: DATA ENTRY & LIVE VALIDATION ====================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Interactive Data Entry UI & Live Clinical Feedback")

    card8_1 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.9))
    card8_1.fill.solid()
    card8_1.fill.fore_color.rgb = WHITE
    card8_1.line.color.rgb = CARD_BORDER

    tb8_1 = slide8.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.5))
    tf8_1 = tb8_1.text_frame
    tf8_1.word_wrap = True
    p = tf8_1.paragraphs[0]
    p.text = "Real-Time In-Line Feedback"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    e_feats = [
        "Instant Demographic Range Switching: Reference hints update immediately when toggling Male, Female, or Pediatric.",
        "Live In-Line Field Evaluation: Inputs highlight dynamically (Blue = Low, Amber = High, Red = Critical, Green = Normal).",
        "Directional Status Glyphs: Badges use accessible glyphs (✓, ↓, ↑, ⚠) ensuring WCAG color-blind accessibility.",
        "Interactive Toast Notifications: Immediate user confirmation upon preset loading or clipboard export."
    ]
    for feat in e_feats:
        p = tf8_1.add_paragraph()
        p.text = f"• {feat}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    card8_2 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    card8_2.fill.solid()
    card8_2.fill.fore_color.rgb = WHITE
    card8_2.line.color.rgb = CARD_BORDER

    tb8_2 = slide8.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf8_2 = tb8_2.text_frame
    tf8_2.word_wrap = True
    p = tf8_2.paragraphs[0]
    p.text = "WBC Differential Progress Bar"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = GREEN

    d_feats = [
        "Automatic Summation: Dynamically sums Neut% + Lymph% + Mono% + Eos% + Baso% on every keystroke.",
        "Dual-State Visual Meter: Bar turns Emerald Green when balanced (98%–102%) and Amber/Red when skewed.",
        "Zero Truncation Guarantee: Grid auto-fills at 285px minimum column width, keeping parameter titles fully visible.",
        "Pre-Configured Presets: 4 verified clinical scenarios loadable in a single click."
    ]
    for feat in d_feats:
        p = tf8_2.add_paragraph()
        p.text = f"• {feat}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    # ==================== SLIDE 9: DASHBOARD & DUAL CHARTS ====================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Visual Analytics: Normalized Bullet Chart & WBC Donut")

    card9_1 = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.9))
    card9_1.fill.solid()
    card9_1.fill.fore_color.rgb = WHITE
    card9_1.line.color.rgb = CARD_BORDER

    tb9_1 = slide9.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.5))
    tf9_1 = tb9_1.text_frame
    tf9_1.word_wrap = True
    p = tf9_1.paragraphs[0]
    p.text = "Normalized Reference-Range Profile (SVG)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    c_feats1 = [
        "Bullet Chart Architecture: Renders all 15 parameters simultaneously on an SVG canvas (viewBox 0 0 640 434).",
        "Green Normal Band: Shaded region represents standard 0.0–1.0 reference limits.",
        "Color-Coded Status Dots: Blue for Low, Amber for High, Red for Critical.",
        "Hover Tooltips: SVG title elements display exact observed value, reference interval, and deviation % on hover."
    ]
    for feat in c_feats1:
        p = tf9_1.add_paragraph()
        p.text = f"• {feat}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    card9_2 = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    card9_2.fill.solid()
    card9_2.fill.fore_color.rgb = WHITE
    card9_2.line.color.rgb = CARD_BORDER

    tb9_2 = slide9.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf9_2 = tb9_2.text_frame
    tf9_2.word_wrap = True
    p = tf9_2.paragraphs[0]
    p.text = "5-Part WBC Differential Donut (SVG)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = BLUE

    c_feats2 = [
        "Donut Segment Proportions: Dynamically plots Neutrophils, Lymphocytes, Monocytes, Eosinophils, and Basophils.",
        "Central Total WBC Counter: Displays total leukocyte count in high-contrast bold typography.",
        "Absolute Cellular Counts: Hovering over slices reveals calculated absolute cellular counts (~cells/µL).",
        "Interactive Table Filtering: Quick tabs for 'All Parameters', 'Abnormal Only', 'RBC', 'WBC', and 'Platelets'."
    ]
    for feat in c_feats2:
        p = tf9_2.add_paragraph()
        p.text = f"• {feat}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    # ==================== SLIDE 10: CLINICAL VALIDATION ====================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "Clinical Validation: 4 Verified Hematology Test Cases")

    table_shape = slide10.shapes.add_table(5, 5, Inches(0.8), Inches(1.8), Inches(11.7), Inches(4.8))
    table = table_shape.table

    t_headers = ["Case Name", "Patient Profile", "Abnormal Values Flagged", "Automated Synthesis Outcome", "Triage Level"]
    for i, h in enumerate(t_headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE

    t_rows = [
        ("Normal Adult", "Aarav Sharma (24M)", "None (15/15 Normal)", "All Evaluated Parameters Within Reference Intervals", "Normal (Green)"),
        ("Microcytic Anemia", "Priya Nair (22F)", "Hb 9.2, RBC 3.85, HCT 30.5%, MCV 71.4, MCH 23.9, MCHC 30.2, RDW 17.6%", "Microcytic Hypochromic Anemia Pattern (Elevated RDW)", "Moderate (Amber)"),
        ("Bacterial Infection", "Rohan Mehta (34M)", "WBC 16.4 ×10³/µL, Neutrophils 81%, Lymphocytes 13%", "Leukocytosis with Acute Neutrophilia (Bacterial Response)", "Warning (Amber)"),
        ("Thrombocytopenia", "Ananya Verma (19F)", "PLT 44 ×10³/µL (-70.7%), WBC 3.2, MPV 12.4 fL", "Critical Thrombocytopenia Alert (Bleeding Risk) + Leukopenia", "CRITICAL (Red)")
    ]

    for row_idx, rdata in enumerate(t_rows, start=1):
        for col_idx, text in enumerate(rdata):
            cell = table.cell(row_idx, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(247, 246, 251) if row_idx % 2 == 0 else WHITE
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(9.5)
            p.font.color.rgb = PRIMARY
            if col_idx == 4 and "CRITICAL" in text:
                p.font.bold = True
                p.font.color.rgb = RED

    # ==================== SLIDE 11: DEPLOYMENT & EXPORT ====================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Deployment, Printable A4 Lab Report & Data Archival")

    card11_1 = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.9))
    card11_1.fill.solid()
    card11_1.fill.fore_color.rgb = WHITE
    card11_1.line.color.rgb = GREEN

    tb11_1 = slide11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.5))
    tf11_1 = tb11_1.text_frame
    tf11_1.word_wrap = True
    p = tf11_1.paragraphs[0]
    p.text = "Zero-Cost Cloud Deployment"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = GREEN

    d_items = [
        "Live Production URL: http://text2handwriting.me/hemalens-cbc/",
        "Alternate URL: https://bipin-vishwakarma.github.io/hemalens-cbc/",
        "GitHub Repository: https://github.com/bipin-vishwakarma/hemalens-cbc",
        "1-Click Vercel Import: https://vercel.com/new/import?s=https://github.com/bipin-vishwakarma/hemalens-cbc",
        "Zero Hosting Costs: Static edge hosting ensures permanent $0 infrastructure expenditure."
    ]
    for item in d_items:
        p = tf11_1.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(10)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    card11_2 = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    card11_2.fill.solid()
    card11_2.fill.fore_color.rgb = WHITE
    card11_2.line.color.rgb = ACCENT

    tb11_2 = slide11.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf11_2 = tb11_2.text_frame
    tf11_2.word_wrap = True
    p = tf11_2.paragraphs[0]
    p.text = "A4 Lab Report & Structured JSON Export"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    r_items = [
        "A4 Hospital-Grade Layout: High-contrast @media print stylesheet ready for clean PDF export.",
        "Automated Verification Block: Includes generation timestamp, reviewer signature lines, and capstone attribution.",
        "One-Click Summary Copy: Generates formatted ASCII clinical summary with 1-click clipboard transfer.",
        "Structured JSON Export: Serializes complete patient demographics, 15 indices, and synthesis rules for LIS integration."
    ]
    for item in r_items:
        p = tf11_2.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(10)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    # ==================== SLIDE 12: CONCLUSION & FUTURE SCOPE ====================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Conclusion, Future Roadmap & Viva Questions")

    card12_l = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.9))
    card12_l.fill.solid()
    card12_l.fill.fore_color.rgb = WHITE
    card12_l.line.color.rgb = CARD_BORDER

    tb12_l = slide12.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.5))
    tf12_l = tb12_l.text_frame
    tf12_l.word_wrap = True
    p = tf12_l.paragraphs[0]
    p.text = "Summary of Capstone Achievements"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    c_achieve = [
        "Full 5-page clinical analysis system built with zero software cost.",
        "Mathematically grounded: Normalized bullet charts & deviation tracking.",
        "Clinically verified across 4 validated pathological cases.",
        "Robust UX: Responsive navbar, live in-line feedback, WCAG color-blind accessibility.",
        "Delivered with complete documentation: Word Technical Report & 12-slide presentation."
    ]
    for a in c_achieve:
        p = tf12_l.add_paragraph()
        p.text = f"✓ {a}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = GREEN
        p.space_before = Pt(8)

    card12_r = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    card12_r.fill.solid()
    card12_r.fill.fore_color.rgb = WHITE
    card12_r.line.color.rgb = CARD_BORDER

    tb12_r = slide12.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf12_r = tb12_r.text_frame
    tf12_r.word_wrap = True
    p = tf12_r.paragraphs[0]
    p.text = "Future Scope & Potential Additions"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    c_future = [
        "Optical Character Recognition (OCR): Direct phone camera scanning of printed blood reports.",
        "Longitudinal Trend Graphs: Multi-visit patient tracking of hemoglobin and platelet recovery.",
        "Extended Clinical Panels: Expansion into Liver Function Tests (LFT) and Renal Function Tests (KFT).",
        "Ready for Final-Year Viva Evaluation: Questions on Wintrobe indices, normalization mathematics, and heuristic rules."
    ]
    for f in c_future:
        p = tf12_r.add_paragraph()
        p.text = f"• {f}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = PRIMARY
        p.space_before = Pt(8)

    out_file = "HEMALENS_CBC_FINAL_PRESENTATION.pptx"
    prs.save(out_file)
    print(f"Successfully generated {out_file}")

if __name__ == "__main__":
    create_presentation()
