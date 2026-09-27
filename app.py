import os
import random
from datetime import datetime
import pandas as pd
import streamlit as st
from ai_engine import analyze_grievance

# Page configuration
st.set_page_config(
    page_title="JanSeva AI | Civic & Constituency Triage",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Styling for modern, premium DPI look
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Header gradient banner */
    .header-banner {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 50%, #0369A1 100%);
        border-radius: 16px;
        padding: 24px 32px;
        margin-bottom: 24px;
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.2);
    }
    
    .header-title {
        font-size: 2.2rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    .header-subtitle {
        font-size: 1rem;
        color: #94A3B8;
        margin-top: 6px;
        margin-bottom: 0;
    }

    .pill-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        background: rgba(14, 165, 233, 0.2);
        color: #38BDF8;
        border: 1px solid rgba(56, 189, 248, 0.3);
        margin-left: 12px;
    }

    /* Metric card styling */
    div[data-testid="stMetric"] {
        background: #1E293B !important;
        border: 1px solid rgba(56, 189, 248, 0.3) !important;
        border-radius: 12px !important;
        padding: 16px !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25) !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(56, 189, 248, 0.2) !important;
        border-color: rgba(56, 189, 248, 0.5) !important;
    }

    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * {
        color: #94A3B8 !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
    }

    [data-testid="stMetricValue"], [data-testid="stMetricValue"] * {
        color: #F8FAFC !important;
        font-weight: 700 !important;
    }

    [data-testid="stMetricDelta"], [data-testid="stMetricDelta"] * {
        font-weight: 600 !important;
    }

    /* Streamlit tabs enhancement */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0px 0px;
        padding: 10px 20px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "ward_grievances.csv")

# Ward coordinates registry for Chennai
WARD_COORDINATES = {
    "Ward 101 - T. Nagar": (13.0418, 80.2341),
    "Ward 102 - Adyar": (13.0067, 80.2570),
    "Ward 103 - Anna Nagar": (13.0878, 80.2155),
    "Ward 104 - Mylapore": (13.0339, 80.2676),
    "Ward 105 - Velachery": (12.9815, 80.2180),
}


def load_grievance_data() -> pd.DataFrame:
    """Loads grievance dataset with proper data types."""
    if not os.path.exists(CSV_PATH):
        return pd.DataFrame(
            columns=[
                "complaint_id",
                "timestamp",
                "ward_name",
                "latitude",
                "longitude",
                "department",
                "urgency_score",
                "detected_language",
                "summary_en",
                "status",
            ]
        )
    df = pd.read_csv(CSV_PATH)
    df["urgency_score"] = pd.to_numeric(df["urgency_score"], errors="coerce").fillna(1).astype(int)
    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
    return df


def append_new_complaint(ward_name: str, triage_result, df: pd.DataFrame) -> str:
    """Appends a newly triaged grievance to data/ward_grievances.csv with realistic coordinates."""
    existing_ids = df["complaint_id"].dropna().tolist()
    next_num = 1001
    for cid in existing_ids:
        if isinstance(cid, str) and cid.startswith("CMP-"):
            try:
                num = int(cid.split("-")[1])
                if num >= next_num:
                    next_num = num + 1
            except ValueError:
                pass
    new_id = f"CMP-{next_num}"

    base_lat, base_lon = WARD_COORDINATES.get(ward_name, (13.0418, 80.2341))
    lat = round(base_lat + random.uniform(-0.003, 0.003), 4)
    lon = round(base_lon + random.uniform(-0.003, 0.003), 4)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_row = {
        "complaint_id": new_id,
        "timestamp": timestamp,
        "ward_name": ward_name,
        "latitude": lat,
        "longitude": lon,
        "department": triage_result.department,
        "urgency_score": triage_result.urgency_score,
        "detected_language": triage_result.detected_language,
        "summary_en": triage_result.summary_en,
        "status": "Open",
    }

    new_df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    new_df.to_csv(CSV_PATH, index=False)
    return new_id


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("### 🌐 BRICS & Multilingual DPI Engine")
    st.caption("AI-powered Governance & Constituency Service Gateway")

    region_choice = st.selectbox(
        "Country / Administrative Jurisdiction",
        [
            "India (Wards & Constituencies)",
            "Brazil (Municipalities)",
            "South Africa (Districts)",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("**Active AI Model Indicator**")
    st.info(
        "⚡ **Active AI Model:** gemini-2.5-flash\n\n"
        "*With Resilient Multimodal Failover Mesh (gemini-3.1-flash-lite / gemini-3.5-flash / gemini-flash-lite)*"
    )

    st.markdown("---")
    st.markdown("#### 🛡️ DPI Governance Pillars")
    st.write("• **Multilingual Zero-Barrier Access** (Voice, Image, Text)")
    st.write("• **Autonomous Departmental Routing**")
    st.write("• **Duplicate Cluster Detection**")
    st.write("• **100% Zero-Crash Telemetry Guarantee**")

    st.caption("v2.5 • Build with AI: Code for Communities")


# ---------------- MAIN HEADER BANNER ----------------
st.markdown(
    """
    <div class="header-banner">
        <h1 class="header-title">
            <span>🏛️ JanSeva AI</span>
            <span class="pill-badge">DPI Track 1</span>
        </h1>
        <p class="header-subtitle">
            Autonomous Multimodal Civic Grievance Triage & Live Constituency Operations Platform
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Load live grievance data
df_grievances = load_grievance_data()

# ---------------- TABS ----------------
tab1, tab2 = st.tabs(["📝 Citizen Grievance Portal", "📊 MP / Ward Officer Dashboard"])


# ========================================================
# TAB 1: CITIZEN GRIEVANCE PORTAL
# ========================================================
with tab1:
    st.subheader("Citizen Multilingual Grievance Registration")
    st.write(
        "Voice, image, or text grievance reporting in your native language. "
        "Our AI instantly translates, assesses urgency, maps the municipal department, and issues an official action ticket."
    )

    col_ward, col_lang_hint = st.columns([2, 1])
    with col_ward:
        selected_ward = st.selectbox(
            "Select Municipal Ward / Constituency:",
            options=list(WARD_COORDINATES.keys()),
            index=0,
        )
    with col_lang_hint:
        st.markdown(
            """
            <div style="background: #1E293B; border: 1px solid rgba(56, 189, 248, 0.25); border-radius: 8px; padding: 12px; margin-top: 18px; font-size: 0.85rem; color: #94A3B8;">
                🗣️ <b style="color: #38BDF8;">Supported:</b> Tamil, Hindi, English, Telugu, Portuguese (BRICS ready)
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown("##### 🎙️ Multimodal Inputs (Provide Voice, Photo, or Text)")

    input_col1, input_col2 = st.columns(2)

    with input_col1:
        voice_file = st.audio_input("Record Voice Grievance (Any Language)")
        st.caption("Speak naturally in your mother tongue; the AI transcribes and triages your voice directly.")

    with input_col2:
        image_file = st.file_uploader(
            "Upload Photo Evidence",
            type=["jpg", "jpeg", "png"],
            help="Upload civic hazard photos (potholes, garbage, leaks, exposed wires).",
        )
        if image_file:
            st.image(image_file, caption="Uploaded Evidence Preview", use_container_width=True)

    text_complaint = st.text_area(
        "Or Describe the Issue (Tamil, Hindi, English, etc.)",
        placeholder="e.g. உஸ்மான் சாலையில் கழிவுநீர் குழாய் உடைந்து துர்நாற்றம் வீசுகிறது / 2nd Avenue pothole hazard / Besant Avenue lighting issue...",
        height=110,
    )

    submit_button = st.button("🚀 Submit & Triage with Gemini AI", type="primary", use_container_width=True)

    if submit_button:
        has_text = bool(text_complaint and text_complaint.strip())
        has_image = image_file is not None
        has_voice = voice_file is not None

        if not (has_text or has_image or has_voice):
            st.error("⚠️ Please provide at least one input: Record Voice, Upload Photo Evidence, or Enter Text description.")
        else:
            with st.spinner("🤖 JanSeva AI is analyzing multimodal evidence, classifying department, and triaging urgency..."):
                # Prepare existing ward context for duplicate detection
                ward_open_cases = df_grievances[
                    (df_grievances["ward_name"] == selected_ward)
                    & (df_grievances["status"] == "Open")
                ]
                existing_ward_summary = ""
                if not ward_open_cases.empty:
                    summary_snippets = [
                        f"[{row['complaint_id']}] {row['department']}: {row['summary_en']}"
                        for _, row in ward_open_cases.head(5).iterrows()
                    ]
                    existing_ward_summary = "; ".join(summary_snippets)

                # Process voice bytes
                audio_bytes = None
                audio_mime = "audio/wav"
                if voice_file is not None:
                    audio_bytes = voice_file.getvalue()
                    if hasattr(voice_file, "type") and voice_file.type:
                        audio_mime = voice_file.type

                # Process image bytes
                img_bytes = None
                img_mime = "image/jpeg"
                if image_file is not None:
                    img_bytes = image_file.getvalue()
                    if hasattr(image_file, "type") and image_file.type:
                        img_mime = image_file.type

                result = analyze_grievance(
                    text_input=text_complaint if has_text else None,
                    image_bytes=img_bytes,
                    image_mime=img_mime,
                    audio_bytes=audio_bytes,
                    audio_mime=audio_mime,
                    existing_ward_summary=existing_ward_summary,
                )

                # Append to dataset so dashboard updates live
                new_complaint_id = append_new_complaint(selected_ward, result, df_grievances)

                st.markdown("### 📋 AI Triage Telemetry & Official Receipt")

                # Display Metric Cards
                m_col1, m_col2, m_col3, m_col4 = st.columns(4)
                with m_col1:
                    st.metric("Assigned Department", result.department)
                with m_col2:
                    urgency_label = f"{result.urgency_score}/5"
                    st.metric("Urgency Score", urgency_label)
                with m_col3:
                    st.metric("Detected Language", result.detected_language)
                with m_col4:
                    dup_text = "⚠️ Duplicate Cluster" if result.is_duplicate_cluster else "✅ Unique Incident"
                    st.metric("Cluster Status", dup_text)

                # Ticket Details Box (Dark Slate #1E293B Theme) - 100% Full Width
                st.markdown(
                    f"""
                    <div style="background: #1E293B; border: 1px solid rgba(56, 189, 248, 0.25); border-radius: 10px; padding: 14px 18px; margin-top: 14px; margin-bottom: 14px; color: #F8FAFC;">
                        <b>Ticket Reference:</b> <code style="color: #38BDF8; background: rgba(56, 189, 248, 0.15); padding: 3px 8px; border-radius: 4px; font-weight: 700;">{new_complaint_id}</code> | 
                        <b>Ward:</b> <span style="color: #CBD5E1; font-weight: 600;">{selected_ward}</span><br>
                        <div style="font-size: 0.95rem; margin-top: 6px; color: #E2E8F0;">
                            <b>Summary (English):</b> <i>{result.summary_en}</i>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # Citizen response in local language - 100% Full Width
                st.markdown("##### 📩 Citizen Acknowledgment (Delivered in Citizen's Language)")
                st.success(f"💬 {result.citizen_response_local}")

                # Official action plan - 100% Full Width
                st.markdown("##### 🛠️ Official Field Action Plan (For Ward Officer / MP Office)")
                st.info(f"📋 **Action Directives:**\n\n{result.official_action_plan}")

                # Notification
                st.toast(f"Complaint {new_complaint_id} logged and triaged successfully!", icon="✅")


# ========================================================
# TAB 2: MP / WARD OFFICER DASHBOARD
# ========================================================
with tab2:
    st.subheader("Constituency Operations & Grievance Intelligence Dashboard")
    st.caption("Live field telemetry, department allocation, geospatial heatmaps, and priority backlog.")

    # Re-read data to ensure live updates
    df_live = load_grievance_data()

    if df_live.empty:
        st.warning("No grievance records found in data/ward_grievances.csv.")
    else:
        # 4 Top-level KPI metric cards
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)

        total_grievances = len(df_live)
        critical_count = len(df_live[df_live["urgency_score"] >= 4])
        open_backlog = len(df_live[df_live["status"] == "Open"])
        languages_count = df_live["detected_language"].dropna().nunique()

        with kpi1:
            st.metric("Total Grievances", f"{total_grievances:,}")
        with kpi2:
            st.metric(
                "Critical Issues (Urgency ≥ 4)",
                f"{critical_count:,}",
                delta=f"{int(critical_count/total_grievances*100)}% of total" if total_grievances else None,
                delta_color="inverse",
            )
        with kpi3:
            st.metric("Open Backlog", f"{open_backlog:,}")
        with kpi4:
            st.metric("Languages Supported", f"{languages_count} Languages")

        st.markdown("---")

        # Filters: Ward and Department
        filter_col1, filter_col2 = st.columns(2)

        available_wards = sorted(df_live["ward_name"].dropna().unique().tolist())
        available_depts = sorted(df_live["department"].dropna().unique().tolist())

        with filter_col1:
            selected_wards = st.multiselect(
                "Filter by Ward / Constituency:",
                options=available_wards,
                default=available_wards,
            )

        with filter_col2:
            selected_depts = st.multiselect(
                "Filter by Department:",
                options=available_depts,
                default=available_depts,
            )

        # Apply filters
        filtered_df = df_live[
            (df_live["ward_name"].isin(selected_wards))
            & (df_live["department"].isin(selected_depts))
        ]

        st.write(f"Showing **{len(filtered_df)}** of **{len(df_live)}** recorded grievances.")

        # 2-column layout: Map on Left, Department Chart on Right
        vis_col1, vis_col2 = st.columns([1.1, 0.9])

        with vis_col1:
            st.markdown("##### 📍 Geographic Grievance Distribution")
            map_data = filtered_df.dropna(subset=["latitude", "longitude"])
            if not map_data.empty:
                st.map(
                    map_data,
                    latitude="latitude",
                    longitude="longitude",
                    zoom=11,
                    size=150,
                    color="#EF4444",
                )
            else:
                st.info("No geospatial coordinates match the current filter selection.")

        with vis_col2:
            st.markdown("##### 📊 Departmental Caseload Breakdown")
            if not filtered_df.empty:
                dept_counts = filtered_df["department"].value_counts()
                st.bar_chart(dept_counts, color="#0284C7")
            else:
                st.info("No data available for the chosen filters.")

        st.markdown("---")

        # Prioritized complaint dataframe sorted by urgency_score descending
        st.markdown("##### ⚡ Prioritized Grievance Queue (Sorted by Urgency Score)")

        sorted_df = filtered_df.sort_values(by="urgency_score", ascending=False)

        st.dataframe(
            sorted_df[
                [
                    "complaint_id",
                    "urgency_score",
                    "department",
                    "ward_name",
                    "status",
                    "detected_language",
                    "summary_en",
                    "timestamp",
                ]
            ],
            use_container_width=True,
            column_config={
                "urgency_score": st.column_config.ProgressColumn(
                    "Urgency (1-5)",
                    help="Severity of civic issue",
                    format="%d",
                    min_value=1,
                    max_value=5,
                ),
                "status": st.column_config.SelectboxColumn(
                    "Status",
                    options=["Open", "In Progress", "Resolved"],
                ),
            },
            hide_index=True,
        )
