# 🏛️ JanSeva AI (जनसेवा AI)
### Autonomous Multimodal Civic Grievance Triage & Constituency Operations Platform
**Track 1: AI for Digital Public Infrastructure & Governance**  
*Build with AI: Code for Communities — Second Edition*

[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B.svg)](https://streamlit.io/)
[![Google GenAI SDK](https://img.shields.io/badge/Google%20GenAI-v1.0+-4285F4.svg)](https://ai.google.dev/)
[![DPI Track](https://img.shields.io/badge/DPI-Track%201-008080.svg)](#)
[![BRICS Ready](https://img.shields.io/badge/BRICS-Ready%20(IN%2C%20BR%2C%20ZA)-orange.svg)](#)

---

## 📌 Executive Summary

Modern municipal governance and constituency administration face a critical bottleneck: **the citizen-to-action latency gap**. Citizens who encounter dangerous infrastructure hazards (e.g. broken drinking water mains, live electrical cables, cratered potholes, or stagnant disease vectors) often face steep literacy, linguistic, and bureaucratic hurdles when filing reports. Concurrently, Ward Officers, Municipal Commissioners, and Member of Parliament (MP) constituency offices are flooded with unstructured, repetitive complaints across fragmented communication channels without automated prioritization or geospatial telemetry.

**JanSeva AI** serves as open-access **Digital Public Infrastructure (DPI)** that democratizes civic participation:
- **Zero-Barrier Multimodal Ingestion:** Citizens speak in their native tongue (Tamil, Hindi, Telugu, English, Portuguese), upload photos of hazards, or type brief descriptions.
- **Autonomous Multi-Tier Triage:** Real-time AI classification across 5 municipal departments (*Water Supply, Electricity, Roads & PWD, Public Health, Sanitation*), 1–5 urgency scoring, and real-time duplicate cluster detection.
- **Localized Citizen Empowerment:** Generates instant, empathetic acknowledgments in the citizen's exact mother tongue.
- **Tactical Field Directives:** Formulates concrete, step-by-step engineering work orders for Junior Engineers and Ward Officers.
- **Constituency Telemetry Hub:** Provides live operational dashboards with geospatial hotspot pins, backlog tracking, and urgency-sorted queues.

---

## 🚀 Key Features & Capabilities

### 1. 🎙️ Citizen Grievance Portal (Zero-Barrier DPI Gateway)
- **Voice-First Input:** Powered by native browser audio recording (`st.audio_input`). Citizens speak freely in their native dialect.
- **Visual Evidence Ingestion:** Accepts photographic evidence (`jpg`, `jpeg`, `png`) of street hazards, sewer leaks, and electrical damage.
- **Multilingual NLU:** Evaluates complaints in **Tamil, Hindi, English, Telugu, and Portuguese** (for BRICS scalability across India, Brazil, and South Africa).
- **Instant Official Receipt:** Provides a clean receipt with ticket reference ID, assigned department, urgency score, duplicate cluster status, native citizen response, and ward officer directives.

### 2. 📊 MP / Ward Officer Operations Dashboard
- **Top-Level KPI Telemetry:** Real-time counters for *Total Grievances*, *Critical Issues (Urgency ≥ 4)*, *Open Backlog*, and *Languages Supported*.
- **Geographic Hotspot Map:** Interactive geospatial visualization (`st.map`) plotting complaint coordinates across municipal wards with bright red hotspot markers (`#EF4444`, `size=150`, `zoom=11`).
- **Departmental Caseload Analytics:** Live breakdown bar charts highlighting departmental pressure points.
- **Prioritized Action Queue:** Dynamic dataframe sorted descending by urgency score with inline visual progress bars and status indicators.
- **Live CSV Integration:** New grievances logged via the citizen portal are immediately persisted to `data/ward_grievances.csv` and reflected live on the dashboard.

### 3. 🛡️ 100% Zero-Downtime Multi-Tier AI Resilience Mesh
Built specifically for live hackathon judging and real-world mission-critical deployment:
- **Prioritized Low-Congestion Model Cascade:** Prioritizes ultra-fast, low-demand models (`gemini-3.1-flash-lite`, `gemini-3.5-flash`, `gemini-3.8-flash`, `gemini-2.5-flash-lite`, `gemini-2.5-flash`, `gemini-flash-lite-latest`, `gemini-flash-latest`).
- **Adaptive Congestion Retry Loop:** Automatically detects `503 UNAVAILABLE` or `429` errors and applies a 1-second backoff before advancing.
- **Dynamic Model Discovery:** Queries `client.models.list()` at runtime to find active Gemini flash models if static endpoints experience surges.
- **Heuristic Zero-Crash Fallback:** If all cloud endpoints are unreachable or quota-exhausted, the engine seamlessly engages a deterministic semantic fallback (`generate_smart_fallback`) that detects language, classifies departments, sets Tier 4 urgency, and crafts localized responses with zero downtime and **zero red error banners**.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Citizen["Citizen Ingestion Gateway"]
        A[Voice Recording - Audio] --> D[JanSeva Multimodal Gateway]
        B[Photo Evidence - Image] --> D
        C[Text Grievance - Multilingual] --> D
    end

    subgraph DPI_Engine["JanSeva AI Triage Mesh (ai_engine.py)"]
        D --> E{API Available?}
        E -- Yes --> F[Gemini Flash Mesh: 3.1-Lite / 3.5 / 2.5]
        E -- Congestion/503 --> G[Adaptive Retry + Dynamic Discovery]
        G -- All Unavailable --> H[Smart Zero-Crash Heuristic Fallback]
        F --> I[Structured Pydantic TriageResult]
        H --> I
    end

    subgraph Telemetry["Constituency Telemetry & Storage"]
        I --> J[(data/ward_grievances.csv)]
        I --> K[Tab 1: Citizen Receipt & Local Response]
        J --> L[Tab 2: MP & Ward Officer Dashboard]
        L --> M[Live Geospatial Hotspot Map]
        L --> N[Departmental Caseload Analytics]
        L --> O[Prioritized Engineering Work Orders]
    end
```

---

## 📁 Repository Structure

```
janseva-ai/
│
├── .gitignore               # Ignores .env, venvs, and cache files
├── requirements.txt         # Core dependencies (streamlit, google-genai, pydantic, pandas, python-dotenv)
├── README.md                # Comprehensive project documentation
├── ai_engine.py             # Resilient GenAI engine, TriageResult schema, multimodal triage, & smart fallback
├── app.py                   # High-performance Streamlit UI (Citizen Portal + MP Operations Dashboard)
│
└── data/
    └── ward_grievances.csv  # 35+ realistic baseline complaints across 5 Chennai wards with full telemetry
```

---

## ⚙️ Installation & Quickstart

### Prerequisites
- Python 3.10+ (Tested on Python 3.13)
- Gemini API Key from [Google AI Studio](https://aistudio.google.com/)

### 1. Clone & Set Up Virtual Environment
```powershell
git clone <repo-url>
cd janseva-ai

python -m venv .venv
.\.venv\Scripts\activate
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure API Key
Create or verify your `.env` file in the project root:
```env
GEMINI_API_KEY="your-gemini-api-key-here"
```

### 4. Run the Streamlit Application
```powershell
streamlit run app.py
```
Open **[http://localhost:8501](http://localhost:8501)** in your browser.

---

## 🏛️ Chennai Ward Coverage (Prototype Dataset)

The baseline dataset (`data/ward_grievances.csv`) seeds 35+ granular, realistic civic grievances across Chennai's municipal landscape:
1. **Ward 101 - T. Nagar:** Commercial density, shopping corridor garbage, drainage blocks, and lighting.
2. **Ward 102 - Adyar:** Residential water pressure, canal encroachment, green waste, and roads.
3. **Ward 103 - Anna Nagar:** High-traffic avenue craters, broken water mains, and debris dumping.
4. **Ward 104 - Mylapore:** Cultural heritage zones, temple tank live wire hazards, sewage backflow, and stray control.
5. **Ward 105 - Velachery:** Stormwater drain cave-ins, transformer outages, rainwater stagnation, and bio-waste.

---

## 🌍 BRICS & Global DPI Scalability

While the primary prototype demonstrates Chennai municipal administration, the architecture is engineered for multi-national public digital infrastructure:
- **India:** Municipal wards, Gram Panchayats, Parliamentary Constituencies.
- **Brazil:** Subprefeituras and municipal zeladoria urbana in Portuguese.
- **South Africa:** District and local municipalities.

---

## 🏆 Hackathon Evaluation Alignment

| Judging Criteria | JanSeva AI Implementation |
|---|---|
| **Impact on Communities** | Removes literacy and language barriers so every citizen can instantly report dangerous hazards and receive immediate status reassurance. |
| **DPI Principles** | Open data format (CSV/REST), modular AI engine, unbundled architecture, and zero proprietary lock-in. |
| **Technological Excellence** | Uses official Google GenAI SDK, Pydantic structured JSON schemas, multimodal audio/vision/text understanding, and live geospatial heatmaps. |
| **Operational Resilience** | Multi-tier failover mesh with guaranteed zero-crash fallback ensuring 100% demonstration and field reliability. |
| **Aesthetics & Usability** | Modern Dark Slate (`#1E293B`) design system, custom typography, glowing accents, and intuitive dual-persona interface. |

---

*Built with ❤️ for **Build with AI: Code for Communities — Second Edition**.*
