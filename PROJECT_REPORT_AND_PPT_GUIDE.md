# B.Tech Final-Year Project Guide: Report & PPT Content
**Project Title:** Development of a Web-Based Complete Blood Count (CBC) Report Analysis and Interpretation System  
**Domain:** Biomedical Engineering (100% Software-Based, Zero-Cost Educational & Clinical-Decision Support Tool)  
**Technology Stack:** HTML5, CSS3, Vanilla JavaScript (ES6+), Native Responsive SVG Visualizations, Print-to-PDF Engine (`@media print`)

---

## 1. Possible Project Outcomes (For Abstract, Conclusion & Viva)
1. **Zero-Cost, Multi-Page Offline-Capable Clinical-Education Web Application**: Runs completely client-side in any standard web browser without server, hosting, or third-party paid API dependencies.
2. **Automated Demographic-Aware Reference Comparison**: Automatically compares 15 Complete Blood Count parameters (RBC panel, WBC 5-part differential, Platelet panel) against Adult Male, Adult Female, and Pediatric reference intervals.
3. **Multi-Tier Abnormality Classification & Color-Blind Accessible Status Badges**: Classifies values into `Normal`, `Low`, `High`, `Critical Low`, and `Critical High` with exact percentage deviation and accessible directional glyphs (`✓`, `↓`, `↑`, `⚠`).
4. **Cross-Parameter Biomedical Interpretation Engine**: Synthesizes multi-parameter relationships to automatically detect complex clinical patterns (e.g., *Microcytic Hypochromic Anemia*, *Leukocytosis with Acute Neutrophilia*, *Critical Thrombocytopenia Bleeding Risk*, and *WBC Differential Sum Validation*).
5. **Interactive Visual Interpretability**: Translates complex numerical tables into a **Normalized Reference-Range Profile (SVG Bullet Chart)** mapping all 15 parameters onto a unified 0.0–1.0 physiological normal scale, alongside a **WBC Differential Breakdown (SVG Donut Chart)** with live absolute cell counts.
6. **Standardized Hospital-Grade Printable Patient Report**: Generates an A4 PDF-ready lab report with automated timestamping, verification blocks, and structured JSON export for record keeping.

---

## 2. Technical Architecture & File Structure

### 2.1 Multi-Page Architecture
The application is structured into 5 dedicated, high-usability pages:
- **`index.html` (Landing & Live Showcase)**: Asymmetric hero with dynamic multi-case interactive preview stage, 4-step workflow, 15-parameter panel breakdown, and quick-launch sample clinical cards.
- **`enter.html` (Patient & CBC Entry Form)**: Patient demographics and 15 parameter inputs with live in-line status feedback, real-time demographic hints, differential progress meter, and 4 one-click demo presets.
- **`analysis.html` (Analysis Dashboard & Visualizations)**: KPI summary strip, SVG Normalized Range Chart, WBC Differential Donut, pattern synthesis cards, and an interactive parameter comparison table with quick filters (`All`, `Abnormal Only`, `RBC`, `WBC`, `Platelets`) and 1-click clipboard summary copy.
- **`report.html` (Printable A4 Laboratory Report)**: Hospital-grade layout optimized for A4 paper and PDF export via `window.print()`, formatted text copying, and structured JSON download.
- **`reference.html` (Reference Atlas & Methodology)**: Complete reference intervals across Male, Female, and Pediatric cohorts with real-time parameter search, clinical notes, and mathematical analysis equations.

### 2.2 Shared Engine & Styling
- **`styles.css`**: Light clinical design system with modern typography (`Plus Jakarta Sans` and `JetBrains Mono`), glassmorphic top navigation bar, accessible focus rings, and high-fidelity print stylesheets.
- **`data.js`**: Structured clinical hematology database (`CBC_PARAMETERS`) storing units, demographic intervals, critical alert thresholds (`critLow`, `critHigh`), educational notes, and 4 verified clinical presets (`DEMO_PRESETS`).
- **`engine.js`**: Shared client-side computation module providing `CBCEngine.analyzePayload()`, `saveState()`, `loadStateOrDefault()`, `renderNormalizedRangeChart()`, `renderWbcDonutChart()`, `showToast()`, and `exportReportJson()`.

---

## 3. Key Biomedical Engineering Algorithms & Formulas

### 3.1 Percentage Deviation Calculation
Quantifies how far an abnormal value diverges beyond the upper or lower demographic boundary:
- If observed value $X < \text{Min}$:  
  $$\text{Deviation} = -\left(\frac{\text{Min} - X}{\text{Min}}\right) \times 100\%$$
- If observed value $X > \text{Max}$:  
  $$\text{Deviation} = +\left(\frac{X - \text{Max}}{\text{Max}}\right) \times 100\%$$

### 3.2 Normalized Reference-Range Mapping (Unified Bullet Chart)
Normalizes parameters with completely different units (`g/dL`, `fL`, `%`, `×10³/µL`) onto a unified non-dimensional scale:
$$\text{normPos} = \frac{X - \text{Min}}{\text{Max} - \text{Min}}$$
- $\text{normPos} = 0.0$ represents the lower normal reference bound.
- $\text{normPos} = 1.0$ represents the upper normal reference bound.
- The shaded green band $[0.0, 1.0]$ immediately clarifies physiological balance for clinicians and students.

### 3.3 Rule-Based Multi-Parameter Pattern Synthesis
1. **Anemia Morphologic Classification**:
   - $\text{IF } \text{Hb} < \text{Min}$:
     - If $\text{MCV} < 80\text{ fL} \implies$ **Microcytic** (commonly iron deficiency or thalassemia trait).
     - If $80 \le \text{MCV} \le 100\text{ fL} \implies$ **Normocytic** (commonly acute blood loss, hemolysis, or chronic disease).
     - If $\text{MCV} > 100\text{ fL} \implies$ **Macrocytic** (commonly Vitamin B12 or folate deficiency).
   - Paired with $\text{MCH} < 27\text{ pg} \implies$ **Hypochromic**.
   - Paired with elevated $\text{RDW} > 14.5\% \implies$ **Anisocytosis** (high red cell size variation).
2. **Leukocyte Differential Correlation**:
   - $\text{WBC} > 11.0 \times 10^3/\mu\text{L} + \text{Neutrophils} > 70\% \implies$ **Acute Bacterial Infection / Inflammation Pattern**.
   - $\text{WBC} > 11.0 \times 10^3/\mu\text{L} + \text{Lymphocytes} > 40\% \implies$ **Viral / Adaptive Immune Activation**.
3. **Hemostasis & Bleeding Risk**:
   - $\text{Platelets} < 50 \times 10^3/\mu\text{L} \implies$ **Critical Thrombocytopenia Alert** (spontaneous bleeding hazard).
4. **Differential Sum Integrity**:
   - $\sum (\text{Neut} + \text{Lymph} + \text{Mono} + \text{Eos} + \text{Baso}) = 100\% \pm 2\%$. Warns user if entered percentages do not balance.

---

## 4. Actual Verified Test Case Outputs

| Case Name & Patient | Normal | Low | High | Critical | Key Flagged Values & Automated Synthesis |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Normal Healthy Adult**<br>(Aarav Sharma, 24M) | 15 / 15 | 0 | 0 | 0 | **All Evaluated Parameters Within Reference Intervals** |
| **Microcytic Anemia**<br>(Priya Nair, 22F) | 8 / 15 | 6 | 1 | 0 | Low Hb (`9.2 g/dL`), Low RBC (`3.85`), Low HCT (`30.5%`), Low MCV (`71.4 fL`), Low MCH (`23.9 pg`), Low MCHC (`30.2 g/dL`), High RDW (`17.6%`)<br>$\rightarrow$ **Microcytic Hypochromic Anemia Pattern Detected with elevated RDW (anisocytosis)** |
| **Acute Bacterial Infection**<br>(Rohan Mehta, 34M) | 13 / 15 | 0 | 2 | 0 | High WBC (`16.4 ×10³/µL`), High Neutrophils (`81%`)<br>$\rightarrow$ **Leukocytosis with Neutrophilia (Acute bacterial / inflammatory response)** |
| **Critical Thrombocytopenia**<br>(Ananya Verma, 19F) | 10 / 15 | 2 | 2 | 1 | Critical Low Platelets (`44 ×10³/µL`, -70.7% below normal), Low WBC (`3.2`), Low Neutrophils (`38%`), High Lymphocytes (`51%`), High MPV (`12.4 fL`)<br>$\rightarrow$ **Leukopenia** &amp; **Critical Thrombocytopenia Alert** |

---

## 5. Recommended B.Tech Project Report Structure (6 Chapters)
- **Chapter 1: Introduction** — Clinical background of hematology, problem statement (manual report misinterpretation, lab latency), project aim, and software scope.
- **Chapter 2: Literature Review** — State-of-the-art laboratory information systems (LIS), commercial hematology analyzers (Sysmex, Beckman Coulter), and the gap for open, zero-cost biomedical education tools.
- **Chapter 3: Hematological Theory & Biomedical Indices** — Detailed physiological overview of Erythrocytes (Hb, RBC, HCT, Wintrobe indices MCV/MCH/MCHC, RDW), Leukocytes & 5-part differential, and Thrombocytes.
- **Chapter 4: System Architecture & Algorithmic Design** — Multi-page web architecture, client-side data schema (`data.js`), normalized mapping mathematics, rule-based inference engine (`engine.js`), and accessible UI design.
- **Chapter 5: Implementation, Validation & Discussion** — Code walkthrough, UI screenshots, verification against clinical test cases (Normal, Anemia, Infection, Thrombocytopenia), and A4 print verification.
- **Chapter 6: Conclusion & Future Scope** — Project summary, ethical boundary statement, and future roadmap (OCR blood report scanning, multi-visit patient longitudinal tracking, biochemical panels like LFT/KFT).

---

## 6. Recommended 12-Slide Final-Year Presentation (PPT) Structure
1. **Slide 1 — Title**: Project Title, Student Name, Roll Number, Department of Biomedical Engineering, Guide Name, University (UPES).
2. **Slide 2 — Problem Statement**: The challenge of non-intuitive raw numerical blood report tables for patients and junior biomedical engineering students.
3. **Slide 3 — Project Objectives & Scope**: Zero-cost, 100% client-side web application covering 15 parameters with multi-tier demographic comparison.
4. **Slide 4 — Biomedical Coverage (15 Parameters)**: Breakdown across RBC indices, WBC differential, and Platelets with units and physiological functions.
5. **Slide 5 — System Architecture & Workflow**: Multi-page flow (Home $\rightarrow$ Enter $\rightarrow$ Analysis $\rightarrow$ Print $\rightarrow$ Reference) built on zero-cost HTML5/CSS3/ES6.
6. **Slide 6 — Core Computational Formulas**: Percentage deviation formula and Normalized Reference-Range scale ($0.0 \text{ to } 1.0$).
7. **Slide 7 — Rule-Based Pattern Synthesis Engine**: Decision logic for classifying anemia morphology (Microcytic/Normocytic/Macrocytic) and immune patterns.
8. **Slide 8 — UI Walkthrough: Data Entry & Live Feedback**: Screenshot of `enter.html` showcasing real-time parameter validation and differential sum meter.
9. **Slide 9 — UI Walkthrough: Analysis Dashboard & Dual Charts**: Screenshot of `analysis.html` displaying Normalized Range SVG chart, WBC Donut chart, and filter tabs.
10. **Slide 10 — Clinical Case Validation (Normal vs. Anemia vs. Thrombocytopenia)**: Table comparing verified outputs across clinical presets.
11. **Slide 11 — A4 Printable Patient Report**: Demonstrating clean print layout (`@media print`), structured JSON export, and verification blocks.
12. **Slide 12 — Conclusion, Academic Value & Future Scope**: Summary of deliverables, viva readiness, and roadmap for OCR integration.
