/**
 * Shared CBC Evaluation Engine, Storage, & SVG Chart Renderers
 * Used across index.html, enter.html, analysis.html, report.html, and reference.html
 */

const CBC_STORAGE_KEY = "hemolens_cbc_state_v1";

const CBCEngine = (function () {
  "use strict";

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function showToast(message) {
    let container = document.getElementById("hemo-toast-container");
    if (!container) {
      container = document.createElement("div");
      container.id = "hemo-toast-container";
      container.className = "toast-container";
      document.body.appendChild(container);
    }
    const toast = document.createElement("div");
    toast.className = "toast";
    toast.innerHTML = `<span>${escapeHtml(message)}</span>`;
    container.appendChild(toast);
    setTimeout(() => {
      toast.style.opacity = "0";
      toast.style.transform = "translateY(8px)";
      toast.style.transition = "all 0.2s ease";
      setTimeout(() => toast.remove(), 250);
    }, 2800);
  }

  function evaluateParameter(param, value, sex) {
    const range = param.ranges[sex];
    let status = "normal";
    let statusLabel = "Normal";
    let statusIcon = "✓";
    let deviationText = "0.0%";
    let note = param.notes.normal;

    if (value < range.critLow) {
      status = "critical-low";
      statusLabel = "Critical Low";
      statusIcon = "⚠ ↓";
      note = param.notes.low;
    } else if (value < range.min) {
      status = "low";
      statusLabel = "Low";
      statusIcon = "↓";
      note = param.notes.low;
    } else if (value > range.critHigh) {
      status = "critical-high";
      statusLabel = "Critical High";
      statusIcon = "⚠ ↑";
      note = param.notes.high;
    } else if (value > range.max) {
      status = "high";
      statusLabel = "High";
      statusIcon = "↑";
      note = param.notes.high;
    }

    if (value < range.min) {
      const pct = (((range.min - value) / range.min) * 100).toFixed(1);
      deviationText = `-${pct}%`;
    } else if (value > range.max) {
      const pct = (((value - range.max) / range.max) * 100).toFixed(1);
      deviationText = `+${pct}%`;
    }

    const span = range.max - range.min || 1;
    const normPos = (value - range.min) / span;

    return {
      ...param,
      observed: value,
      range,
      status,
      statusLabel,
      statusIcon,
      deviationText,
      note,
      normPos
    };
  }

  function generateCrossParameterSynthesis(resultsMap, diffSum) {
    const insights = [];
    const hb = resultsMap.hb;
    const mcv = resultsMap.mcv;
    const mch = resultsMap.mch;
    const rdw = resultsMap.rdw;
    const wbc = resultsMap.wbc;
    const neut = resultsMap.neut;
    const lymph = resultsMap.lymph;
    const eos = resultsMap.eos;
    const plt = resultsMap.plt;

    if (Math.abs(diffSum - 100) > 2) {
      insights.push({
        type: "alert",
        title: "WBC Differential Validation Notice",
        text: `Entered differential percentages sum to ${diffSum.toFixed(1)}% (expected ~100%). Verify lab values.`
      });
    }

    // 1. Critical Platelet / Hemostasis Alert (Highest clinical triage priority)
    if (plt.status === "critical-low") {
      insights.push({
        type: "alert",
        title: "Critical Thrombocytopenia Alert",
        text: `Platelet count (${plt.observed} ×10³/µL) is below the critical threshold (${plt.range.critLow} ×10³/µL), carrying elevated bleeding risk.`
      });
    }

    // 2. Anemia Morphology Classification
    if (hb.status === "low" || hb.status === "critical-low") {
      let morph = "Normocytic";
      if (mcv.status === "low" || mcv.status === "critical-low") morph = "Microcytic";
      else if (mcv.status === "high" || mcv.status === "critical-high") morph = "Macrocytic";

      const chromic = mch.status === "low" ? "Hypochromic" : "Normochromic";
      const rdwNote = rdw.status === "high" ? " with elevated RDW (anisocytosis)" : "";

      insights.push({
        type: "alert",
        title: `${morph} ${chromic} Anemia Pattern Detected`,
        text: `Hemoglobin (${hb.observed} ${hb.unit}) is below ${hb.range.min}–${hb.range.max}. Paired with MCV (${mcv.observed} fL) and MCH (${mch.observed} pg)${rdwNote}, this profile aligns with ${morph.toLowerCase()} ${chromic.toLowerCase()} anemia.`
      });
    } else if (hb.status === "high" || hb.status === "critical-high") {
      insights.push({
        type: "alert",
        title: "Elevated Erythrocyte / Hemoglobin Profile",
        text: `Hemoglobin (${hb.observed} ${hb.unit}) exceeds ${hb.range.max} ${hb.unit}, which may reflect hemoconcentration or erythrocytosis.`
      });
    }

    // 3. Leukocyte (WBC) & Differential Immune Patterns
    if (wbc.status === "high" || wbc.status === "critical-high") {
      if (neut.status === "high") {
        insights.push({
          type: "alert",
          title: "Leukocytosis with Neutrophilia",
          text: `Total WBC (${wbc.observed} ×10³/µL) and Neutrophils (${neut.observed}%) are elevated, classically associated with acute bacterial infections or inflammation.`
        });
      } else if (lymph.status === "high") {
        insights.push({
          type: "alert",
          title: "Leukocytosis with Lymphocytosis",
          text: `Total WBC (${wbc.observed} ×10³/µL) and Lymphocytes (${lymph.observed}%) are elevated, often seen in viral or adaptive immune responses.`
        });
      } else {
        insights.push({
          type: "alert",
          title: "Elevated Total Leukocyte Count (Leukocytosis)",
          text: `Total WBC (${wbc.observed} ×10³/µL) exceeds the upper limit (${wbc.range.max} ×10³/µL).`
        });
      }
    } else if (wbc.status === "low" || wbc.status === "critical-low") {
      insights.push({
        type: "alert",
        title: "Leukopenia (Reduced White Blood Cell Count)",
        text: `Total WBC (${wbc.observed} ×10³/µL) is below ${wbc.range.min} ×10³/µL.`
      });
    }

    if (eos.status === "high" || eos.status === "critical-high") {
      insights.push({
        type: "info",
        title: "Eosinophilia Noted",
        text: `Eosinophils (${eos.observed}%) exceed ${eos.range.max}%, commonly seen in allergic or parasitic states.`
      });
    }

    // 4. Non-critical Platelet Findings
    if (plt.status === "low") {
      insights.push({
        type: "alert",
        title: "Mild-to-Moderate Thrombocytopenia",
        text: `Platelet count (${plt.observed} ×10³/µL) is below ${plt.range.min} ×10³/µL.`
      });
    } else if (plt.status === "high" || plt.status === "critical-high") {
      insights.push({
        type: "info",
        title: "Thrombocytosis (Elevated Platelets)",
        text: `Platelet count (${plt.observed} ×10³/µL) exceeds ${plt.range.max} ×10³/µL.`
      });
    }

    if (Object.values(resultsMap).every((r) => r.status === "normal")) {
      insights.push({
        type: "normal",
        title: "All Evaluated CBC Parameters Within Reference Intervals",
        text: "All 15 red cell, white cell, and platelet parameters fall within the selected demographic reference intervals."
      });
    }

    return insights;
  }

  function analyzePayload(patient, values, presetKey = null) {
    const sex = patient.sex || "male";
    const results = [];
    const resultsMap = {};

    for (const param of CBC_PARAMETERS) {
      const val = parseFloat(values[param.id]);
      const evaluated = evaluateParameter(param, val, sex);
      results.push(evaluated);
      resultsMap[param.id] = evaluated;
    }

    const diffSum = ["neut", "lymph", "mono", "eos", "baso"].reduce(
      (sum, id) => sum + (resultsMap[id] ? resultsMap[id].observed : 0),
      0
    );

    const counts = {
      normal: results.filter((r) => r.status === "normal").length,
      low: results.filter((r) => r.status === "low").length,
      high: results.filter((r) => r.status === "high").length,
      critical: results.filter((r) => r.status.startsWith("critical")).length
    };

    const synthesis = generateCrossParameterSynthesis(resultsMap, diffSum);
    const sexLabel =
      sex === "male" ? "Adult Male" : sex === "female" ? "Adult Female" : "Pediatric";

    return {
      generatedAt: new Date().toISOString(),
      presetKey,
      patient: { ...patient, sexLabel },
      values,
      diffSum,
      counts,
      synthesis,
      results,
      resultsMap
    };
  }

  function saveState(patient, values, presetKey = null) {
    const payload = { patient, values, presetKey, savedAt: new Date().toISOString() };
    try {
      localStorage.setItem(CBC_STORAGE_KEY, JSON.stringify(payload));
    } catch (_) {}
  }

  function loadStateOrDefault() {
    try {
      const raw = localStorage.getItem(CBC_STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && parsed.patient && parsed.values) return parsed;
      }
    } catch (_) {}
    const def = DEMO_PRESETS.normal;
    return { patient: def.patient, values: def.values, presetKey: "normal" };
  }

  function renderNormalizedRangeChart(container, results) {
    const width = 640;
    const rowHeight = 26;
    const padTop = 28;
    const padBottom = 16;
    const labelWidth = 142;
    const chartWidth = 468;
    const height = padTop + results.length * rowHeight + padBottom;

    const mapX = (normPos) => {
      const clamped = Math.max(-0.6, Math.min(1.6, normPos));
      return labelWidth + ((clamped + 0.6) / 2.2) * chartWidth;
    };

    const normStart = mapX(0);
    const normEnd = mapX(1);

    let svg = `<svg viewBox="0 0 ${width} ${height}" width="100%" role="img" aria-label="Normalized CBC Reference Range Chart">`;
    svg += `<rect x="${normStart}" y="${padTop - 6}" width="${normEnd - normStart}" height="${results.length * rowHeight}" fill="rgba(5, 150, 105, 0.08)" stroke="rgba(5, 150, 105, 0.28)" stroke-width="1" rx="4" />`;
    svg += `<line x1="${normStart}" y1="${padTop - 8}" x2="${normStart}" y2="${height - padBottom}" stroke="#059669" stroke-dasharray="2 2" stroke-opacity="0.6" stroke-width="1" />`;
    svg += `<line x1="${normEnd}" y1="${padTop - 8}" x2="${normEnd}" y2="${height - padBottom}" stroke="#059669" stroke-dasharray="2 2" stroke-opacity="0.6" stroke-width="1" />`;

    svg += `<text x="${normStart - 6}" y="15" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="9.5" fill="#756d8a" text-anchor="end">LOW</text>`;
    svg += `<text x="${(normStart + normEnd) / 2}" y="15" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="9.5" font-weight="600" fill="#059669" text-anchor="middle">NORMAL BAND (0.0 – 1.0)</text>`;
    svg += `<text x="${normEnd + 6}" y="15" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="9.5" fill="#756d8a" text-anchor="start">HIGH</text>`;

    results.forEach((r, idx) => {
      const y = padTop + idx * rowHeight + rowHeight / 2;
      const xVal = mapX(r.normPos);

      let color = "#059669";
      if (r.status === "low") color = "#2563eb";
      if (r.status === "high") color = "#d97706";
      if (r.status.startsWith("critical")) color = "#dc2626";

      const zebra = idx % 2 === 0 ? "rgba(20,16,28,0.015)" : "transparent";
      svg += `<rect x="0" y="${padTop + idx * rowHeight}" width="${width}" height="${rowHeight}" fill="${zebra}" />`;
      svg += `<line x1="${labelWidth}" y1="${y}" x2="${labelWidth + chartWidth}" y2="${y}" stroke="rgba(20,16,28,0.08)" stroke-width="1.5" />`;
      svg += `<text x="${labelWidth - 10}" y="${y + 3.5}" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="10.5" font-weight="600" fill="#14101c" text-anchor="end">${r.short}: ${r.observed} ${r.unit}</text>`;
      svg += `<g tabindex="0" role="graphics-symbol" aria-label="${r.name}: ${r.observed} ${r.unit} (${r.statusLabel})">`;
      svg += `<title>${r.name}&#10;Observed: ${r.observed} ${r.unit}&#10;Ref Range: ${r.range.min}–${r.range.max}&#10;Status: ${r.statusLabel} (${r.deviationText})</title>`;
      svg += `<circle cx="${xVal}" cy="${y}" r="4.8" fill="${color}" stroke="#ffffff" stroke-width="1.8" />`;
      svg += `</g>`;
    });

    svg += `</svg>`;
    container.innerHTML = svg;
  }

  function renderWbcDonutChart(container, resultsMap) {
    const totalWbc = resultsMap.wbc.observed;
    const slices = [
      { label: "Neutrophils", value: resultsMap.neut.observed, color: "#6f5fe8" },
      { label: "Lymphocytes", value: resultsMap.lymph.observed, color: "#2563eb" },
      { label: "Monocytes", value: resultsMap.mono.observed, color: "#059669" },
      { label: "Eosinophils", value: resultsMap.eos.observed, color: "#d97706" },
      { label: "Basophils", value: resultsMap.baso.observed, color: "#dc2626" }
    ];

    const total = slices.reduce((acc, s) => acc + s.value, 0) || 1;
    const cx = 105;
    const cy = 110;
    const r = 68;
    const circumference = 2 * Math.PI * r;
    let cumulative = 0;

    let svg = `<svg viewBox="0 0 360 220" width="100%" role="img" aria-label="WBC Differential Donut Chart">`;
    slices.forEach((s) => {
      const fraction = s.value / total;
      const dash = fraction * circumference;
      const offset = -cumulative * circumference;
      cumulative += fraction;
      const absCount = ((totalWbc * s.value) / 100).toFixed(2);
      svg += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="transparent" stroke="${s.color}" stroke-width="22" stroke-dasharray="${dash} ${circumference}" stroke-dashoffset="${offset}" transform="rotate(-90 ${cx} ${cy})">`;
      svg += `<title>${s.label}: ${s.value}% (~${absCount} ×10³/µL)</title>`;
      svg += `</circle>`;
    });

    svg += `<text x="${cx}" y="${cy - 4}" text-anchor="middle" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="10" fill="#756d8a">TOTAL WBC</text>`;
    svg += `<text x="${cx}" y="${cy + 16}" text-anchor="middle" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="16" font-weight="700" fill="#14101c">${totalWbc}</text>`;

    slices.forEach((s, i) => {
      const ly = 44 + i * 32;
      const absCount = ((totalWbc * s.value) / 100).toFixed(2);
      svg += `<g>`;
      svg += `<title>${s.label}: ${s.value}% (~${absCount} ×10³/µL)</title>`;
      svg += `<rect x="208" y="${ly - 9}" width="10" height="10" rx="3" fill="${s.color}" />`;
      svg += `<text x="226" y="${ly}" font-family="'Plus Jakarta Sans', sans-serif" font-size="11.5" font-weight="600" fill="#14101c">${s.label}</text>`;
      svg += `<text x="352" y="${ly}" font-family="'JetBrains Mono', ui-monospace, monospace" font-size="11.5" font-weight="600" fill="#4c455e" text-anchor="end">${s.value}%</text>`;
      svg += `</g>`;
    });

    svg += `</svg>`;
    container.innerHTML = svg;
  }

  function generateTextSummary(analysis) {
    const lines = [
      "===========================================================",
      "HEMOLENS — COMPLETE BLOOD COUNT (CBC) ANALYSIS REPORT",
      "===========================================================",
      `Patient Name:     ${analysis.patient.name}`,
      `Age / Demographic: ${analysis.patient.age} yrs (${analysis.patient.sexLabel})`,
      `Sample / Lab ID:  ${analysis.patient.sampleId || "N/A"}`,
      `Report Date:      ${analysis.patient.date || "N/A"}`,
      `Reviewer:         ${analysis.patient.doctor || "Self-Review"}`,
      `Generated At:     ${analysis.generatedAt}`,
      "-----------------------------------------------------------",
      "SUMMARY FINDINGS:",
      `Normal: ${analysis.counts.normal}/15  |  Low: ${analysis.counts.low}  |  High: ${analysis.counts.high}  |  Critical: ${analysis.counts.critical}`,
      "-----------------------------------------------------------",
      "PATTERN SYNTHESIS:"
    ];

    analysis.synthesis.forEach((s) => {
      lines.push(`* [${s.title}]`);
      lines.push(`  ${s.text}`);
    });

    lines.push("-----------------------------------------------------------");
    lines.push("PARAMETER BREAKDOWN:");
    analysis.results.forEach((r) => {
      lines.push(
        `* ${r.name.padEnd(28)}: ${String(r.observed).padStart(6)} ${r.unit.padEnd(8)} [Ref: ${r.range.min}–${r.range.max}] => ${r.statusLabel} (${r.deviationText})`
      );
    });
    lines.push("===========================================================");
    lines.push("Department of Biomedical Engineering • HemoLens CBC Analysis");
    return lines.join("\n");
  }

  function exportReportJson(analysis) {
    const payload = {
      system: "HemoLens CBC Analysis & Interpretation System",
      generatedAt: analysis.generatedAt,
      patient: analysis.patient,
      summaryCounts: analysis.counts,
      synthesis: analysis.synthesis,
      parameters: analysis.results.map((r) => ({
        id: r.id,
        name: r.name,
        panel: r.panel,
        observed: r.observed,
        unit: r.unit,
        referenceRange: `${r.range.min}-${r.range.max}`,
        status: r.statusLabel,
        deviation: r.deviationText
      }))
    };

    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `CBC_Report_${analysis.patient.sampleId || "Export"}.json`;
    a.click();
    URL.revokeObjectURL(url);
  }

  return {
    escapeHtml,
    showToast,
    analyzePayload,
    saveState,
    loadStateOrDefault,
    renderNormalizedRangeChart,
    renderWbcDonutChart,
    generateTextSummary,
    exportReportJson
  };
})();
