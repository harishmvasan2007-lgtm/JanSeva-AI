# 🏛️ JanSeva AI

**Autonomous Multimodal Civic Grievance Triage & Constituency Operations Platform**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40%2B-FF4B4B.svg?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google GenAI](https://img.shields.io/badge/Google%20GenAI-v1.0%2B-4285F4.svg?logo=google&logoColor=white)](https://ai.google.dev/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2.0%2B-E92063.svg)](https://docs.pydantic.dev/)

JanSeva AI is an AI-powered civic-tech and Digital Public Infrastructure (DPI) application that bridges citizens and local governance. Citizens can submit infrastructure complaints via voice, photos, or text in their native language, while municipal Ward Officers and constituency teams receive structured, urgency-ranked work orders and live geospatial telemetry.

---

## 📌 Problem Statement

Local governance and constituency offices face a persistent **citizen-to-action latency gap**:

- **Citizen Friction:** Residents encountering urgent civic hazards (broken water mains, exposed live wires, road craters, sewage overflow) often face language, literacy, and bureaucratic barriers when filing formal reports.
- **Administrative Overload:** Ward Officers and Member of Parliament (MP) constituency offices receive unstructured, multilingual, and frequently duplicated complaints across fragmented channels—without automated severity scoring, departmental routing, or ward-level hotspot visibility.

**JanSeva AI** eliminates this gap by turning raw multimodal citizen inputs into structured, deduplicated, and prioritized operational intelligence in real time.

---

## 🔄 Multilingual Civic & Constituency Triage Workflow

```mermaid
flowchart TD
    subgraph Ingestion["1. Citizen Ingestion Portal (app.py)"]
        A["Voice Recording (st.audio_input)"] --> D["Multimodal Payload"]
        B["Photo Evidence (JPG / PNG)"] --> D
        C["Text Description (Multilingual)"] --> D
    end

    subgraph Triage["2. AI Triage Engine (ai_engine.py)"]
        D --> E{"Gemini API Available?"}
        E -- Yes --> F["Model Cascade (Flash / Flash-Lite)"]
        E -- "503 / 429 Congestion" --> G["Retry + Dynamic Model Discovery"]
        G -- Unavailable --> H["Smart Heuristic Fallback"]
        F --> I["Structured TriageResult (Pydantic)"]
        H --> I
    end

    subgraph Operations["3. Telemetry & Operations Dashboard"]
        I --> J[("data/ward_grievances.csv")]
        I --> K["Citizen Receipt in Native Language"]
        J --> L["MP / Ward Officer Dashboard"]
        L --> M["Geospatial Hotspot Map (st.map)"]
        L --> N["Departmental Caseload Analytics"]
        L --> O["Urgency-Sorted Action Queue"]
    end
```

### End-to-End Flow
1. **Multimodal Capture:** Citizens select their municipal ward and submit a voice recording, hazard photo, text description, or any combination in **Tamil, Hindi, English, Telugu, or Portuguese**.
2. **Structured AI Analysis (`analyze_grievance`):**
   - Detects the citizen's language automatically.
   - Routes the issue to one of five municipal departments: **Sanitation**, **Roads & PWD**, **Water Supply**, **Electricity**, or **Public Health**.
   - Assigns an **Urgency Score (`1–5`)** based on public safety risk.
   - Checks recent open complaints in the same ward (`existing_ward_summary`) to flag potential **duplicate clusters**.
   - Generates a concise English summary, an empathetic acknowledgment in the citizen's **exact language**, and a step-by-step **official action plan** for field engineers.
3. **Zero-Crash Resilience:** If cloud inference encounters rate limits (`429`), service congestion (`503`), or missing credentials, `ai_engine.py` cycles through prioritized Gemini Flash/Flash-Lite models, performs dynamic model discovery via `client.models.list()`, and seamlessly falls back to `generate_smart_fallback`—a deterministic multilingual keyword and context engine.
4. **Live Constituency Telemetry:** Every triaged submission is assigned a sequential ticket ID (`CMP-XXXX`), geocoded within the ward's coordinates, persisted to `data/ward_grievances.csv`, and immediately reflected in the **MP / Ward Officer Dashboard**.

---

## ✨ Key Features

### 📝 Citizen Grievance Portal
- **Voice-First & Multimodal Reporting:** Native browser audio capture (`st.audio_input`), image evidence upload (`jpg`, `jpeg`, `png`), and multilingual text input.
- **Native-Language Receipts:** Instant confirmation displaying ticket ID, assigned department, urgency score, duplicate cluster status, and localized citizen guidance.
- **BRICS & Regional Jurisdiction Support:** Configurable administrative framing for India (Wards & Constituencies), Brazil (Municipalities), and South Africa (Districts).

### 📊 MP / Ward Officer Operations Dashboard
- **Real-Time KPI Telemetry:** Live counts for Total Grievances, Critical Issues (Urgency ≥ 4), Open Backlog, and Supported Languages.
- **Geospatial Hotspot Mapping:** Interactive map (`st.map`) plotting ward complaint coordinates with ward and department multiselect filters.
- **Departmental Caseload Breakdown:** Live bar chart (`st.bar_chart`) exposing bottlenecks across municipal departments.
- **Prioritized Action Queue:** Urgency-sorted table (`st.dataframe`) with inline progress indicators and status tracking (`Open`, `In Progress`, `Resolved`).

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Language** | Python 3.10+ (tested on 3.13) | Core application logic and data processing |
| **Frontend / UI** | Streamlit (`>=1.40.0`) | Dual-tab portal, audio capture, maps, charts, custom CSS |
| **AI / Multimodal** | Google GenAI SDK (`google-genai>=1.0.0`) | Multimodal voice/image/text understanding & model discovery |
| **Data Validation** | Pydantic (`>=2.0.0`) | Strict JSON schema enforcement via `TriageResult` |
| **Data & Analytics** | Pandas (`>=2.0.0`) | CSV persistence, filtering, sorting, and KPI aggregation |
| **Configuration** | `python-dotenv` (`>=1.0.0`) | Local `.env` management with `st.secrets` fallback |

---

## 📁 Project Structure

```text
janseva-ai/
├── .gitignore                 # Excludes virtual envs, caches, .env, secrets, and OS/editor files
├── README.md                  # Project overview, architecture, and setup guide
├── requirements.txt           # Python package dependencies
├── app.py                     # Streamlit UI (Citizen Portal + MP / Ward Officer Dashboard)
├── ai_engine.py               # Multimodal Gemini triage engine, Pydantic schema & fallback mesh
└── data/
    └── ward_grievances.csv    # Baseline municipal grievance dataset (5 Chennai wards, 37 records)
```

---

## ⚙️ Local Setup Instructions

### Prerequisites
- Python 3.10 or higher
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/) *(optional for local testing—the heuristic fallback runs without an API key)*

### 1. Clone the Repository
```bash
git clone https://github.com/harishmvasan2007-lgtm/JanSeva-AI.git
cd JanSeva-AI
```

### 2. Create and Activate a Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root (never commit this file):
```env
GEMINI_API_KEY="your-gemini-api-key-here"
```
*(Alternatively, for Streamlit Cloud deployments, set `GEMINI_API_KEY` inside `.streamlit/secrets.toml`, which is also excluded by `.gitignore`.)*

### 5. Run the Application
```bash
streamlit run app.py
```
Open **[http://localhost:8501](http://localhost:8501)** in your browser.
