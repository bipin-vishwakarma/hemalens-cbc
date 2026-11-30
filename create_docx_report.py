"""
Generates a comprehensive, professional B.Tech Biomedical Engineering Capstone
Technical Report (.docx) for HemaLens CBC Analysis System.
"""

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def create_report():
    doc = Document()

    # Set page margins (1 inch)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Styles & Colors
    PRIMARY = RGBColor(20, 16, 28)      # #14101C Deep Charcoal
    ACCENT = RGBColor(111, 95, 232)    # #6F5FE8 Lavender Indigo
    MUTED = RGBColor(117, 109, 138)    # #756D8A Slate Purple
    DARK = RGBColor(40, 40, 50)

    # ==================== COVER / TITLE PAGE ====================
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(80)
    title_p.paragraph_format.space_after = Pt(8)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = title_p.add_run("B.TECH CAPSTONE PROJECT TECHNICAL REPORT\n")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(11)
    run_sub.font.bold = True
    run_sub.font.color.rgb = ACCENT

    run_title = title_p.add_run("Development of a Web-Based Complete Blood Count (CBC) Report Analysis and Interpretation System")
    run_title.font.name = "Arial"
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = PRIMARY

    p_app = doc.add_paragraph()
    p_app.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_app.paragraph_format.space_after = Pt(40)
    r_app = p_app.add_run("Project Code Name: HemaLens CBC Intelligence Engine")
    r_app.font.name = "Georgia"
    r_app.font.italic = True
    r_app.font.size = Pt(13)
    r_app.font.color.rgb = ACCENT

    # Divider line
    div_p = doc.add_paragraph()
    div_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    div_p.paragraph_format.space_after = Pt(60)
    div_r = div_p.add_run("____________________________________________________")
    div_r.font.color.rgb = ACCENT

    # Metadata Block
    meta_p = doc.add_paragraph()
    meta_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta_p.paragraph_format.space_after = Pt(6)
    r_meta1 = meta_p.add_run("Department of Biomedical Engineering\n")
    r_meta1.font.bold = True
    r_meta1.font.size = Pt(13)
    r_meta1.font.color.rgb = PRIMARY
    r_meta2 = meta_p.add_run("School of Advanced Engineering\nUniversity of Petroleum and Energy Studies (UPES), Dehradun\nAcademic Year 2026–2027")
    r_meta2.font.size = Pt(11)
    r_meta2.font.color.rgb = MUTED

    meta_cand = doc.add_paragraph()
    meta_cand.paragraph_format.space_before = Pt(50)
    meta_cand.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cand = meta_cand.add_run("Bachelor of Technology in Biomedical Engineering\nSemester VII / VIII Capstone Submission\n100% Software-Based Clinical Decision Support & Educational System")
    r_cand.font.size = Pt(10)
    r_cand.font.italic = True
    r_cand.font.color.rgb = MUTED

    doc.add_page_break()

    # ==================== EXECUTIVE SUMMARY ====================
    h1 = doc.add_heading("Executive Summary", level=1)
    h1.runs[0].font.color.rgb = PRIMARY

    p = doc.add_paragraph(
        "Complete Blood Count (CBC) is one of the most frequently ordered laboratory tests in modern medicine, "
        "providing crucial diagnostic insights into oxygen transport, immune defense, and primary hemostasis. "
        "However, raw laboratory printouts typically present isolated numerical values within generic reference ranges. "
        "For patients, healthcare students, and junior biomedical engineering researchers, interpreting the clinical significance "
        "of subtle cross-parameter shifts—such as microcytic anemia, acute bacterial infection, or thrombocytopenia—remains challenging."
    )
    p.paragraph_format.space_after = Pt(10)

    p = doc.add_paragraph(
        "This project develops HemaLens, a zero-cost, 100% client-side web application designed to automate CBC report analysis. "
        "The system evaluates 15 Complete Blood Count parameters across Red Blood Cell (RBC), White Blood Cell (WBC) differential, "
        "and Platelet panels against demographic intervals (Adult Male, Adult Female, and Pediatric). "
        "The application features a Normalized Reference-Range bullet chart that maps all parameters onto a unified 0.0–1.0 physiological scale, "
        "a 5-part WBC differential donut chart, rule-based cross-parameter pattern synthesis, live specimen data entry with real-time feedback, "
        "an interactive reference atlas with instant search, and an institutional A4 printable laboratory report ready for PDF export."
    )
    p.paragraph_format.space_after = Pt(16)

    # Key outcomes callout box
    box_p = doc.add_paragraph()
    box_p.paragraph_format.space_before = Pt(8)
    box_p.paragraph_format.space_after = Pt(16)
    box_run = box_p.add_run("Key Deliverables & Deployment Status:\n"
                            "• Live Web Application URL: http://text2handwriting.me/hemalens-cbc/\n"
                            "• GitHub Repository: https://github.com/bipin-vishwakarma/hemalens-cbc\n"
                            "• 1-Click Vercel Deployment: https://vercel.com/new/import?s=https://github.com/bipin-vishwakarma/hemalens-cbc\n"
                            "• Zero-Cost Stack: Pure HTML5, CSS3, Vanilla ES6+, Native SVG (Zero Server Overhead)")
    box_run.font.name = "Consolas"
    box_run.font.size = Pt(9.5)
    box_run.font.color.rgb = ACCENT

    # ==================== CHAPTER 1: INTRODUCTION ====================
    doc.add_heading("1. Introduction & Project Scope", level=1)
    
    doc.add_heading("1.1 Background & Clinical Motivation", level=2)
    doc.add_paragraph(
        "In healthcare diagnostics, automated hematology analyzers (such as Beckman Coulter, Sysmex, or Mindray systems) "
        "enumerate cellular elements using impedance counting, optical light scattering, and spectrophotometry. "
        "While modern analyzers generate highly accurate numerical outputs, laboratory reports are delivered as static tabular lists. "
        "Patients frequently misinterpret borderline abnormal numbers, causing unwarranted anxiety. "
        "Furthermore, biomedical engineering students require intuitive educational systems that elucidate the physiological equations, "
        "cellular volume metrics (Wintrobe indices), and multi-parameter relationships behind diagnostic flags."
    )

    doc.add_heading("1.2 Project Objectives", level=2)
    obj_list = [
        "Develop an accessible, zero-cost, multi-page web application requiring zero software installation or subscription.",
        "Incorporate 15 clinical parameters covering Erythrocyte, Leukocyte differential, and Thrombocyte panels.",
        "Implement demographic reference interval comparisons tailored for Adult Male, Adult Female, and Pediatric cohorts.",
        "Design visual analytics: a unified Normalized Reference-Range Profile and a 5-part WBC Differential Donut visualization.",
        "Formulate a rule-based inference engine that performs cross-parameter pattern synthesis (e.g., Anemia morphology, Leukocytosis, Thrombocytopenia).",
        "Enable hospital-grade A4 printable patient reports and structured JSON exports for laboratory archival.",
        "Enforce strict ethical design as an educational clinical-decision support system rather than a diagnostic replacement."
    ]
    for obj in obj_list:
        doc.add_paragraph(obj, style="List Bullet")

    # ==================== CHAPTER 2: HEMATOLOGICAL PARAMETERS ====================
    doc.add_heading("2. Hematological Coverage & Reference Intervals", level=1)
    doc.add_paragraph(
        "HemaLens comprehensively assesses 15 standard Complete Blood Count parameters grouped into three physiological panels. "
        "Table 2.1 summarizes each index, measurement units, biological role, and demographic ranges."
    )

    table = doc.add_table(rows=1, cols=6)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    headers = ["Panel", "Parameter", "Unit", "Male Range", "Female Range", "Pediatric Range"]
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "14101C")
        p = hdr_cells[i].paragraphs[0]
        p.runs[0].font.bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(9)

    params_data = [
        ("RBC", "Hemoglobin (Hb)", "g/dL", "13.5–17.5", "12.0–15.5", "11.5–15.5"),
        ("RBC", "Red Blood Cell (RBC)", "×10⁶/µL", "4.5–5.9", "4.1–5.1", "4.0–5.2"),
        ("RBC", "Hematocrit (PCV)", "%", "41.0–50.0", "36.0–44.0", "35.0–45.0"),
        ("RBC", "Mean Corpuscular Vol (MCV)", "fL", "80.0–100.0", "80.0–100.0", "76.0–96.0"),
        ("RBC", "Mean Corpuscular Hb (MCH)", "pg", "27.0–33.0", "27.0–33.0", "25.0–32.0"),
        ("RBC", "MCHC (Hb Conc.)", "g/dL", "32.0–36.0", "32.0–36.0", "32.0–36.0"),
        ("RBC", "Red Cell Dist Width (RDW)", "%", "11.5–14.5", "11.5–14.5", "11.5–14.5"),
        ("WBC", "Total WBC Count", "×10³/µL", "4.0–11.0", "4.0–11.0", "5.0–14.5"),
        ("WBC", "Neutrophils (NEUT)", "%", "40.0–70.0", "40.0–70.0", "30.0–60.0"),
        ("WBC", "Lymphocytes (LYMPH)", "%", "20.0–40.0", "20.0–40.0", "30.0–55.0"),
        ("WBC", "Monocytes (MONO)", "%", "2.0–8.0", "2.0–8.0", "2.0–8.0"),
        ("WBC", "Eosinophils (EOS)", "%", "1.0–4.0", "1.0–4.0", "1.0–4.0"),
        ("WBC", "Basophils (BASO)", "%", "0.0–1.0", "0.0–1.0", "0.0–1.0"),
        ("PLT", "Platelet Count (PLT)", "×10³/µL", "150–450", "150–450", "150–450"),
        ("PLT", "Mean Platelet Vol (MPV)", "fL", "7.5–11.5", "7.5–11.5", "7.5–11.5")
    ]

    for row_idx, item in enumerate(params_data):
        row = table.add_row()
        bg = "F7F6FB" if row_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_background(cell, bg)
            set_cell_margins(cell, 80, 80, 100, 100)
            p = cell.paragraphs[0]
            p.runs[0].font.size = Pt(8.5)
            p.runs[0].font.name = "Arial"

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # ==================== CHAPTER 3: MATHEMATICAL ALGORITHMS ====================
    doc.add_heading("3. Mathematical Logic & Algorithmic Design", level=1)
    
    doc.add_heading("3.1 Normalized Range Mapping Formula", level=2)
    doc.add_paragraph(
        "A major challenge in visualizing complete blood reports is dimensional disparity: Hemoglobin is measured in g/dL (12–17), "
        "MCV in femtoliters (80–100), Platelets in thousands per microliter (150–450), and Differential in percentages (0–100). "
        "To plot all parameters concurrently without skewing axes, HemaLens applies a non-dimensional mapping equation:"
    )

    p_eq1 = doc.add_paragraph()
    p_eq1.paragraph_format.left_indent = Inches(0.5)
    r_eq1 = p_eq1.add_run("normPos = (X_observed - Lower_Limit) / (Upper_Limit - Lower_Limit)")
    r_eq1.font.name = "Consolas"
    r_eq1.font.bold = True
    r_eq1.font.color.rgb = ACCENT

    doc.add_paragraph(
        "Under this transformation, the lower demographic limit maps precisely to 0.0, and the upper limit maps to 1.0. "
        "The range [0.0, 1.0] constitutes the physiological green normal band. Observed values below 0.0 reflect deficit states (Low), "
        "while values exceeding 1.0 denote elevation (High)."
    )

    doc.add_heading("3.2 Percentage Deviation Equation", level=2)
    doc.add_paragraph("For values lying outside standard reference bounds, the percentage deviation is calculated as follows:")

    p_eq2 = doc.add_paragraph()
    p_eq2.paragraph_format.left_indent = Inches(0.5)
    r_eq2 = p_eq2.add_run(
        "If X_observed < Min:  Deviation = -((Min - X_observed) / Min) * 100%\n"
        "If X_observed > Max:  Deviation = +((X_observed - Max) / Max) * 100%"
    )
    r_eq2.font.name = "Consolas"
    r_eq2.font.bold = True
    r_eq2.font.color.rgb = ACCENT

    doc.add_heading("3.3 Rule-Based Multi-Parameter Pattern Synthesis", level=2)
    doc.add_paragraph(
        "Rather than treating parameters in isolation, the inference engine synthesizes multi-parameter relationships using clinical hematology heuristics:"
    )

    synth_rules = [
        ("Microcytic Hypochromic Anemia", "Hb < Lower_Limit AND MCV < 80 fL AND MCH < 27 pg", "Indicates iron deficiency anemia, thalassemia trait, or chronic microcytic anemia. If RDW is elevated (>14.5%), anisocytosis is confirmed."),
        ("Macrocytic Anemia", "Hb < Lower_Limit AND MCV > 100 fL", "Suggestive of megaloblastic anemia secondary to Vitamin B12 or folate deficiency, or reticulocytosis."),
        ("Normocytic Normochromic Anemia", "Hb < Lower_Limit AND 80 <= MCV <= 100 fL", "Associated with acute hemorrhage, anemia of chronic disease, or hemolysis."),
        ("Acute Bacterial / Inflammatory Response", "WBC > Upper_Limit AND Neutrophils > 70%", "Classically signals acute bacterial infection, pyogenic inflammation, or physiological stress leukocytosis."),
        ("Viral / Adaptive Immune Activation", "WBC > Upper_Limit AND Lymphocytes > 40%", "Associated with acute viral infections (e.g., infectious mononucleosis) or reactive lymphocytosis."),
        ("Critical Thrombocytopenia Alert", "Platelet Count < 50 ×10³/µL (Critical Threshold)", "Denotes severe bleeding hazard requiring urgent clinical intervention and hematology consultation.")
    ]

    for title, condition, desc in synth_rules:
        p = doc.add_paragraph()
        r1 = p.add_run(f"• Pattern: {title}\n")
        r1.font.bold = True
        r1.font.color.rgb = PRIMARY
        r2 = p.add_run(f"  Logic Rule: {condition}\n")
        r2.font.name = "Consolas"
        r2.font.size = Pt(9)
        r2.font.color.rgb = ACCENT
        r3 = p.add_run(f"  Clinical Relevance: {desc}")
        r3.font.size = Pt(9.5)
        p.paragraph_format.space_after = Pt(6)

    # ==================== CHAPTER 4: SOFTWARE ARCHITECTURE ====================
    doc.add_heading("4. Software Architecture & Implementation", level=1)
    
    doc.add_heading("4.1 5-Page Multi-Page Web Architecture", level=2)
    doc.add_paragraph(
        "The application follows a clean modular multi-page architecture designed for intuitive usability and rapid navigation:"
    )

    pages_info = [
        ("index.html (Landing Page)", "Hero showcase, interactive illuminated 4-case preview stage with animated scene switcher, 4-step workflow, 15-parameter panel breakdown, and one-click clinical scenario launcher."),
        ("enter.html (Specimen Entry Form)", "Demographic selector (Adult Male, Female, Pediatric), real-time parameter feedback, live WBC differential progress meter, and 4 one-click pre-configured clinical presets."),
        ("analysis.html (Analysis Dashboard)", "KPI summary strip, SVG Normalized Range bullet chart, 5-part WBC differential donut chart, cross-parameter pattern synthesis cards, table filters ('Abnormal Only'), and 1-click clipboard summary copy."),
        ("report.html (Printable Laboratory Report)", "Hospital-style A4 report with automated verification timestamp, capstone metadata, signature row, Print-to-PDF engine, structured JSON download, and formatted text copying."),
        ("reference.html (Reference Atlas & Methodology)", "Demographic reference ranges across all cohorts, real-time parameter search filter, and mathematical analysis equations.")
    ]
    for page, desc in pages_info:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(f"{page}: ")
        r.font.bold = True
        p.add_run(desc)

    doc.add_heading("4.2 State Management & Client-Side Persistence", level=2)
    doc.add_paragraph(
        "To maintain zero server dependency, HemaLens uses the browser's localStorage API (key: 'hemalab_cbc_state_v1'). "
        "When a user modifies specimen parameters on enter.html or selects a clinical preset, the payload is persisted. "
        "Upon navigating to analysis.html or report.html, the shared evaluation engine seamlessly loads the state, "
        "executing all statistical analyses, classifications, and chart SVG calculations in real-time."
    )

    # ==================== CHAPTER 5: VERIFICATION RESULTS ====================
    doc.add_heading("5. Verification, Clinical Test Cases & Results", level=1)
    doc.add_paragraph(
        "The system was rigorously validated against 4 distinct hematological test cases representing normal physiology "
        "and major blood pathologies. Table 5.1 outlines the verified outcomes."
    )

    table2 = doc.add_table(rows=1, cols=5)
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER
    table2.autofit = False

    h2_cells = table2.rows[0].cells
    for i, t in enumerate(["Clinical Profile", "Patient", "Demographic", "Abnormal Findings", "Generated Pattern Synthesis"]):
        h2_cells[i].text = t
        set_cell_background(h2_cells[i], "14101C")
        p = h2_cells[i].paragraphs[0]
        p.runs[0].font.bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)
        p.runs[0].font.size = Pt(8.5)

    cases_test = [
        ("Normal Adult", "Aarav Sharma", "24M", "None (15/15 Normal)", "All Evaluated CBC Parameters Within Reference Intervals"),
        ("Microcytic Anemia", "Priya Nair", "22F", "Low Hb (9.2), Low RBC (3.85), Low HCT (30.5%), Low MCV (71.4), Low MCH (23.9), Low MCHC (30.2), High RDW (17.6%)", "Microcytic Hypochromic Anemia Pattern Detected with elevated RDW (anisocytosis)"),
        ("Bacterial Infection", "Rohan Mehta", "34M", "High WBC (16.4 ×10³/µL), High Neutrophils (81%), Low Lymphocytes (13%)", "Leukocytosis with Neutrophilia (Acute bacterial / inflammatory response)"),
        ("Thrombocytopenia", "Ananya Verma", "19F", "Critical Low PLT (44 ×10³/µL, -70.7%), Low WBC (3.2), Low Neutrophils (38%), High Lymphocytes (51%), High MPV (12.4)", "Critical Thrombocytopenia Alert (Bleeding Risk) & Leukopenia")
    ]

    for row_idx, item in enumerate(cases_test):
        row = table2.add_row()
        bg = "F7F6FB" if row_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            cell.text = val
            set_cell_background(cell, bg)
            set_cell_margins(cell, 80, 80, 100, 100)
            p = cell.paragraphs[0]
            p.runs[0].font.size = Pt(8)
            p.runs[0].font.name = "Arial"

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # ==================== CHAPTER 6: DEPLOYMENT & HOSTING ====================
    doc.add_heading("6. Deployment, Hosting & Zero-Cost Architecture", level=1)
    doc.add_paragraph(
        "HemaLens achieves 100% free, production-grade cloud deployment utilizing static web hosting architectures. "
        "The project has been deployed to GitHub Pages and configured with vercel.json for direct 1-click Vercel hosting:"
    )

    dep_bullets = [
        "Live Production Link (GitHub Pages): http://text2handwriting.me/hemalens-cbc/ (or https://bipin-vishwakarma.github.io/hemalens-cbc/)",
        "Open-Source GitHub Repository: https://github.com/bipin-vishwakarma/hemalens-cbc",
        "1-Click Vercel Import Link: https://vercel.com/new/import?s=https://github.com/bipin-vishwakarma/hemalens-cbc",
        "Vercel Clean URL Configuration: Managed via vercel.json for routing and asset compression.",
        "Zero API / Server Costs: Because all computation, SVG generation, and state persistence execute in client JavaScript, server operating cost is precisely $0.00."
    ]
    for b in dep_bullets:
        p = doc.add_paragraph(b, style="List Bullet")
        p.runs[0].font.size = Pt(9.5)

    # ==================== CHAPTER 7: CONCLUSION & FUTURE SCOPE ====================
    doc.add_heading("7. Conclusion & Future Roadmap", level=1)
    
    doc.add_heading("7.1 Summary of Deliverables", level=2)
    doc.add_paragraph(
        "The HemaLens Complete Blood Count Analysis System successfully demonstrates how modern, zero-cost web engineering "
        "can bridge the gap between raw medical laboratory telemetry and clinical comprehensibility. "
        "By pairing rigorous Wintrobe indices and demographic intervals with modern visual charts and multi-parameter rule heuristics, "
        "the application delivers an exceptional academic and decision-support tool for biomedical engineering education."
    )

    doc.add_heading("7.2 Future Scope & Potential Enhancements", level=2)
    future_items = [
        "Optical Character Recognition (OCR): Integration of Tesseract.js to allow users to photograph a paper blood test report and automatically parse the numerical indices into the form.",
        "Longitudinal Patient Tracking: Extension of the localStorage schema to support multi-visit time-series graphs tracking hemoglobin recovery or platelet rebound.",
        "Expansion to Biochemical Profiles: Extending the modular architecture to support Liver Function Tests (LFT), Kidney Function Tests (KFT), and Arterial Blood Gas (ABG) panels."
    ]
    for item in future_items:
        doc.add_paragraph(item, style="List Bullet")

    # Save document
    filename = "HEMALENS_CBC_TECHNICAL_REPORT.docx"
    doc.save(filename)
    print(f"Successfully generated {filename}")

if __name__ == "__main__":
    create_report()
