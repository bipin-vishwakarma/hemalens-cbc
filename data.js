/**
 * Clinical Reference Database & Demo Presets for CBC Analysis
 * Educational use only — not a medical diagnostic system.
 */

const CBC_PARAMETERS = [
  // === RED BLOOD CELL (RBC) PANEL ===
  {
    id: "hb",
    name: "Hemoglobin (Hb)",
    short: "Hb",
    panel: "RBC",
    unit: "g/dL",
    step: 0.1,
    ranges: {
      male: { min: 13.5, max: 17.5, critLow: 7.0, critHigh: 20.0 },
      female: { min: 12.0, max: 15.5, critLow: 7.0, critHigh: 20.0 },
      pediatric: { min: 11.5, max: 15.5, critLow: 7.0, critHigh: 20.0 }
    },
    notes: {
      low: "Reduced oxygen-carrying capacity of blood; commonly associated with anemia, iron/vitamin deficiency, or blood loss.",
      normal: "Hemoglobin concentration is within the expected physiological range for oxygen transport.",
      high: "Elevated hemoglobin may be seen in dehydration, high-altitude adaptation, smoking, or polycythemia."
    }
  },
  {
    id: "rbc",
    name: "Red Blood Cell Count",
    short: "RBC",
    panel: "RBC",
    unit: "×10⁶/µL",
    step: 0.01,
    ranges: {
      male: { min: 4.5, max: 5.9, critLow: 2.5, critHigh: 7.5 },
      female: { min: 4.1, max: 5.1, critLow: 2.5, critHigh: 7.5 },
      pediatric: { min: 4.0, max: 5.2, critLow: 2.5, critHigh: 7.5 }
    },
    notes: {
      low: "Lower red cell count (erythropenia) reduces tissue oxygen delivery; often correlates with low hemoglobin.",
      normal: "Erythrocyte count is balanced for normal systemic oxygen delivery.",
      high: "Elevated RBC count (erythrocytosis) can occur with hemoconcentration/dehydration or chronic hypoxia."
    }
  },
  {
    id: "hct",
    name: "Hematocrit (PCV)",
    short: "HCT",
    panel: "RBC",
    unit: "%",
    step: 0.1,
    ranges: {
      male: { min: 41.0, max: 50.0, critLow: 21.0, critHigh: 60.0 },
      female: { min: 36.0, max: 44.0, critLow: 21.0, critHigh: 60.0 },
      pediatric: { min: 35.0, max: 45.0, critLow: 21.0, critHigh: 60.0 }
    },
    notes: {
      low: "Lower packed cell volume indicates reduced proportion of red cells relative to plasma.",
      normal: "Packed cell volume is within the expected physiological ratio.",
      high: "Elevated hematocrit increases blood viscosity; often associated with dehydration or erythrocytosis."
    }
  },
  {
    id: "mcv",
    name: "Mean Corpuscular Volume",
    short: "MCV",
    panel: "RBC",
    unit: "fL",
    step: 0.1,
    ranges: {
      male: { min: 80.0, max: 100.0, critLow: 60.0, critHigh: 120.0 },
      female: { min: 80.0, max: 100.0, critLow: 60.0, critHigh: 120.0 },
      pediatric: { min: 76.0, max: 96.0, critLow: 60.0, critHigh: 120.0 }
    },
    notes: {
      low: "Microcytic red blood cells (smaller than normal); classically seen in iron deficiency or thalassemia trait.",
      normal: "Normocytic red blood cell volume.",
      high: "Macrocytic red blood cells (larger than normal); often linked to Vitamin B12 or folate deficiency."
    }
  },
  {
    id: "mch",
    name: "Mean Corpuscular Hb",
    short: "MCH",
    panel: "RBC",
    unit: "pg",
    step: 0.1,
    ranges: {
      male: { min: 27.0, max: 33.0, critLow: 18.0, critHigh: 40.0 },
      female: { min: 27.0, max: 33.0, critLow: 18.0, critHigh: 40.0 },
      pediatric: { min: 25.0, max: 32.0, critLow: 18.0, critHigh: 40.0 }
    },
    notes: {
      low: "Lower average hemoglobin mass per red cell; typically parallels microcytosis.",
      normal: "Normal average hemoglobin content per erythrocyte.",
      high: "Higher hemoglobin mass per red cell; commonly accompanies macrocytic cells."
    }
  },
  {
    id: "mchc",
    name: "Mean Corpuscular Hb Conc.",
    short: "MCHC",
    panel: "RBC",
    unit: "g/dL",
    step: 0.1,
    ranges: {
      male: { min: 32.0, max: 36.0, critLow: 26.0, critHigh: 39.0 },
      female: { min: 32.0, max: 36.0, critLow: 26.0, critHigh: 39.0 },
      pediatric: { min: 32.0, max: 36.0, critLow: 26.0, critHigh: 39.0 }
    },
    notes: {
      low: "Hypochromic pattern: reduced hemoglobin concentration inside each red blood cell.",
      normal: "Normochromic red blood cell hemoglobin concentration.",
      high: "Hyperchromic tendency; may be seen in hereditary spherocytosis or severe dehydration."
    }
  },
  {
    id: "rdw",
    name: "Red Cell Dist. Width",
    short: "RDW",
    panel: "RBC",
    unit: "%",
    step: 0.1,
    ranges: {
      male: { min: 11.5, max: 14.5, critLow: 9.0, critHigh: 22.0 },
      female: { min: 11.5, max: 14.5, critLow: 9.0, critHigh: 22.0 },
      pediatric: { min: 11.5, max: 14.5, critLow: 9.0, critHigh: 22.0 }
    },
    notes: {
      low: "Minimal variation in red blood cell size (uniform population).",
      normal: "Normal variation in erythrocyte size (isocytosis).",
      high: "Anisocytosis (high size variation among red cells); common in early nutritional anemias."
    }
  },

  // === WHITE BLOOD CELL (WBC) & DIFFERENTIAL PANEL ===
  {
    id: "wbc",
    name: "Total WBC Count",
    short: "WBC",
    panel: "WBC",
    unit: "×10³/µL",
    step: 0.1,
    ranges: {
      male: { min: 4.0, max: 11.0, critLow: 2.0, critHigh: 30.0 },
      female: { min: 4.0, max: 11.0, critLow: 2.0, critHigh: 30.0 },
      pediatric: { min: 5.0, max: 14.5, critLow: 2.0, critHigh: 30.0 }
    },
    notes: {
      low: "Leukopenia (reduced white cell count); can occur in viral infections, bone marrow suppression, or certain medications.",
      normal: "Total leukocyte count is within the normal immune surveillance range.",
      high: "Leukocytosis (elevated white cell count); commonly reflects infection, inflammation, or physiological stress."
    }
  },
  {
    id: "neut",
    name: "Neutrophils",
    short: "NEUT",
    panel: "WBC",
    unit: "%",
    step: 0.5,
    ranges: {
      male: { min: 40.0, max: 70.0, critLow: 15.0, critHigh: 90.0 },
      female: { min: 40.0, max: 70.0, critLow: 15.0, critHigh: 90.0 },
      pediatric: { min: 30.0, max: 60.0, critLow: 15.0, critHigh: 90.0 }
    },
    notes: {
      low: "Neutropenia: reduced first-line bacterial defense cells.",
      normal: "Neutrophil proportion is balanced.",
      high: "Neutrophilia: commonly seen in acute bacterial infections, tissue inflammation, or physical stress."
    }
  },
  {
    id: "lymph",
    name: "Lymphocytes",
    short: "LYMPH",
    panel: "WBC",
    unit: "%",
    step: 0.5,
    ranges: {
      male: { min: 20.0, max: 40.0, critLow: 8.0, critHigh: 75.0 },
      female: { min: 20.0, max: 40.0, critLow: 8.0, critHigh: 75.0 },
      pediatric: { min: 30.0, max: 55.0, critLow: 10.0, critHigh: 80.0 }
    },
    notes: {
      low: "Lymphopenia: reduced lymphocyte fraction.",
      normal: "Lymphocyte proportion is within normal limits.",
      high: "Lymphocytosis: frequently associated with viral infections or adaptive immune activation."
    }
  },
  {
    id: "mono",
    name: "Monocytes",
    short: "MONO",
    panel: "WBC",
    unit: "%",
    step: 0.5,
    ranges: {
      male: { min: 2.0, max: 8.0, critLow: 0.0, critHigh: 20.0 },
      female: { min: 2.0, max: 8.0, critLow: 0.0, critHigh: 20.0 },
      pediatric: { min: 2.0, max: 8.0, critLow: 0.0, critHigh: 20.0 }
    },
    notes: {
      low: "Low monocyte percentage (rarely clinically significant in isolation).",
      normal: "Monocyte proportion is normal.",
      high: "Monocytosis: may appear during recovery from acute infection or chronic inflammatory states."
    }
  },
  {
    id: "eos",
    name: "Eosinophils",
    short: "EOS",
    panel: "WBC",
    unit: "%",
    step: 0.5,
    ranges: {
      male: { min: 1.0, max: 4.0, critLow: 0.0, critHigh: 15.0 },
      female: { min: 1.0, max: 4.0, critLow: 0.0, critHigh: 15.0 },
      pediatric: { min: 1.0, max: 4.0, critLow: 0.0, critHigh: 15.0 }
    },
    notes: {
      low: "Low eosinophil percentage is generally non-specific.",
      normal: "Eosinophil proportion is within normal limits.",
      high: "Eosinophilia: commonly associated with allergic reactions, asthma, or parasitic infections."
    }
  },
  {
    id: "baso",
    name: "Basophils",
    short: "BASO",
    panel: "WBC",
    unit: "%",
    step: 0.1,
    ranges: {
      male: { min: 0.0, max: 1.0, critLow: 0.0, critHigh: 5.0 },
      female: { min: 0.0, max: 1.0, critLow: 0.0, critHigh: 5.0 },
      pediatric: { min: 0.0, max: 1.0, critLow: 0.0, critHigh: 5.0 }
    },
    notes: {
      low: "Basophils are normally scarce (0–1%).",
      normal: "Basophil proportion is within the expected range.",
      high: "Basophilia: uncommon; may be seen in hypersensitivity reactions or myeloproliferative states."
    }
  },

  // === PLATELET PANEL ===
  {
    id: "plt",
    name: "Platelet Count",
    short: "PLT",
    panel: "PLT",
    unit: "×10³/µL",
    step: 1,
    ranges: {
      male: { min: 150, max: 450, critLow: 50, critHigh: 900 },
      female: { min: 150, max: 450, critLow: 50, critHigh: 900 },
      pediatric: { min: 150, max: 450, critLow: 50, critHigh: 900 }
    },
    notes: {
      low: "Thrombocytopenia (low platelets): increases bruising/bleeding risk; seen in viral fevers (e.g., dengue) or marrow suppression.",
      normal: "Platelet count is adequate for normal blood clotting and hemostasis.",
      high: "Thrombocytosis (elevated platelets): may be reactive to inflammation/iron deficiency or primary marrow activity."
    }
  },
  {
    id: "mpv",
    name: "Mean Platelet Volume",
    short: "MPV",
    panel: "PLT",
    unit: "fL",
    step: 0.1,
    ranges: {
      male: { min: 7.5, max: 11.5, critLow: 5.5, critHigh: 15.0 },
      female: { min: 7.5, max: 11.5, critLow: 5.5, critHigh: 15.0 },
      pediatric: { min: 7.5, max: 11.5, critLow: 5.5, critHigh: 15.0 }
    },
    notes: {
      low: "Smaller average platelet size.",
      normal: "Normal average platelet volume.",
      high: "Larger platelets (often younger, newly released platelets from bone marrow)."
    }
  }
];

const DEMO_PRESETS = {
  normal: {
    label: "Normal Healthy Adult",
    patient: {
      name: "Aarav Sharma",
      age: 24,
      sex: "male",
      sampleId: "BME-2026-1042",
      date: "2026-11-30",
      doctor: "Dr. R. Verma (Academic Review)"
    },
    values: {
      hb: 15.2, rbc: 5.1, hct: 45.0, mcv: 88.2, mch: 29.8, mchc: 33.8, rdw: 12.8,
      wbc: 6.8, neut: 58, lymph: 32, mono: 6, eos: 3, baso: 1,
      plt: 265, mpv: 9.4
    }
  },
  anemia: {
    label: "Microcytic Anemia Pattern",
    patient: {
      name: "Priya Nair",
      age: 22,
      sex: "female",
      sampleId: "BME-2026-1087",
      date: "2026-11-30",
      doctor: "Dr. S. Kulkarni (Academic Review)"
    },
    values: {
      hb: 9.2, rbc: 3.85, hct: 30.5, mcv: 71.4, mch: 23.9, mchc: 30.2, rdw: 17.6,
      wbc: 7.2, neut: 56, lymph: 35, mono: 5, eos: 3, baso: 1,
      plt: 380, mpv: 9.1
    }
  },
  infection: {
    label: "Acute Bacterial Infection Pattern",
    patient: {
      name: "Rohan Mehta",
      age: 34,
      sex: "male",
      sampleId: "BME-2026-1109",
      date: "2026-11-30",
      doctor: "Dr. M. Iyer (Academic Review)"
    },
    values: {
      hb: 14.1, rbc: 4.8, hct: 42.2, mcv: 87.9, mch: 29.4, mchc: 33.4, rdw: 13.2,
      wbc: 16.4, neut: 81, lymph: 13, mono: 4, eos: 1.5, baso: 0.5,
      plt: 310, mpv: 9.8
    }
  },
  thrombocytopenia: {
    label: "Thrombocytopenia / Viral Pattern",
    patient: {
      name: "Ananya Verma",
      age: 19,
      sex: "female",
      sampleId: "BME-2026-1154",
      date: "2026-11-30",
      doctor: "Dr. K. Rao (Academic Review)"
    },
    values: {
      hb: 12.6, rbc: 4.4, hct: 38.0, mcv: 86.4, mch: 28.6, mchc: 33.2, rdw: 13.5,
      wbc: 3.2, neut: 38, lymph: 51, mono: 8, eos: 2.5, baso: 0.5,
      plt: 44, mpv: 12.4
    }
  }
};
