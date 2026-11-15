# -*- coding: utf-8 -*-
"""
app/main.py
TalentPulse-AI: Autonomous Multi-Agent Talent Intelligence & Succession Cockpit
Author: Vivek Kumar | TISS Mumbai M.Sc. in Analytics
"""

import os
import sys
import json
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from talent_swarm_engine import TalentSwarmEngine

# Page Setup
st.set_page_config(
    page_title="TalentPulse-AI | Multi-Agent Succession & Flight-Risk Swarm",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Vivek's TISS Green #385522 + Slate Theme)
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E293B;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.02rem;
        color: #475569;
        margin-bottom: 1.2rem;
    }
    .metric-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 12px 16px;
        text-align: center;
    }
    .metric-value {
        font-size: 1.45rem;
        font-weight: 700;
        color: #385522;
    }
    .metric-label {
        font-size: 0.78rem;
        color: #64748B;
        text-transform: uppercase;
        font-weight: 600;
    }
    .driver-card {
        background-color: #FEF2F2;
        border-left: 4px solid #EF4444;
        padding: 8px 12px;
        border-radius: 4px;
        margin-bottom: 8px;
        font-size: 0.9rem;
    }
    .roadmap-box {
        background-color: #F0FDF4;
        border-left: 4px solid #385522;
        padding: 12px 16px;
        border-radius: 6px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "enterprise_workforce_1000.csv"))
WORKFLOW_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "n8n_workflows", "talent_intelligence_succession_swarm.json"))

# Initialize Engine
@st.cache_resource
def load_engine():
    return TalentSwarmEngine(DATA_PATH)

engine = load_engine()
df = engine.df

# ─── SIDEBAR FILTERS ─────────────────────────────────────────────────────────
st.sidebar.markdown("## 🏛️ TalentPulse Swarm Controls")

selected_dept = st.sidebar.selectbox("Filter by Department", ["All Departments"] + sorted(df["Department"].unique()))
if selected_dept != "All Departments":
    filtered_df = df[df["Department"] == selected_dept]
else:
    filtered_df = df

st.sidebar.markdown("---")
st.sidebar.markdown("### ⚠️ Critical Roles at High Flight Risk")
at_risk_leads = filtered_df[(filtered_df["CriticalRoleFlag"] == True) & (filtered_df["FlightRiskScore"] >= 0.60)]
for idx, r in at_risk_leads.head(5).iterrows():
    st.sidebar.markdown(f"• **{r['EmployeeName']}** ({r['JobRole']})  \n  Risk: `{r['FlightRiskScore']*100:.0f}%` | *{r['Department']}*")

# ─── MAIN HEADER ─────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">🏛️ TalentPulse-AI: Multi-Agent Succession & Flight-Risk Swarm</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Autonomous Talent Intelligence · 9-Box Grid Optimization · Vector Skill Matching · n8n Low-Code Orchestration</div>', unsafe_allow_html=True)

# Top KPI Metric Ribbon
k1, k2, k3, k4 = st.columns(4)
summary_9box = engine.get_9box_summary()
with k1:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{len(filtered_df)}</div><div class="metric-label">Monitored Headcount</div></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{summary_9box["stars_count"]}</div><div class="metric-label">Star Talent (C-Suite Bench)</div></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="metric-card"><div class="metric-value">{len(at_risk_leads)}</div><div class="metric-label">Critical Leaders at Risk</div></div>', unsafe_allow_html=True)
with k4:
    tot_salary = at_risk_leads["MonthlyIncome"].sum() * 12
    exposure = tot_salary * 1.5
    st.markdown(f'<div class="metric-card"><div class="metric-value">₹ {exposure/1e7:.2f} Cr</div><div class="metric-label">Turnover Risk Exposure</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── TAB NAVIGATION ──────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Tab 1: 9-Box Strategic Talent Matrix",
    "🔍 Tab 2: Individual Flight-Risk & XAI Diagnostic",
    "🎯 Tab 3: Autonomous Succession Matcher & Career Pathing",
    "⚙️ Tab 4: n8n Low-Code Workflow & Automation Architecture"
])

# ═════════════════════════════════════════════════════════════════════════════
# TAB 1: 9-BOX STRATEGIC TALENT MATRIX
# ═════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("### 📊 Enterprise 9-Box Performance vs. Potential Matrix")

    # Plotly Scatter Plot with Jitter
    jitter_df = filtered_df.copy()
    jitter_df["Perf_Jitter"] = jitter_df["PerformanceRating"] + np.random.uniform(-0.15, 0.15, len(jitter_df))
    jitter_df["Pot_Jitter"] = jitter_df["PotentialRating"] + np.random.uniform(-0.15, 0.15, len(jitter_df))

    fig = px.scatter(
        jitter_df,
        x="Perf_Jitter",
        y="Pot_Jitter",
        color="NineBoxCategory",
        hover_data=["EmployeeID", "EmployeeName", "JobRole", "Department", "FlightRiskScore", "MonthlyIncome"],
        labels={"Perf_Jitter": "Performance Rating (1 = Low, 5 = High)", "Pot_Jitter": "Potential Rating (1 = Low, 5 = High)"},
        title="Workforce 9-Box Grid Mapping (1,000 Employees)",
        color_discrete_sequence=px.colors.qualitative.Bold,
        height=540
    )

    # Add quadrant reference lines
    fig.add_hline(y=2.5, line_dash="dash", line_color="#94A3B8")
    fig.add_hline(y=3.5, line_dash="dash", line_color="#94A3B8")
    fig.add_vline(x=2.5, line_dash="dash", line_color="#94A3B8")
    fig.add_vline(x=3.5, line_dash="dash", line_color="#94A3B8")
    fig.update_layout(plot_bgcolor="#F8FAFC", paper_bgcolor="#FFFFFF")

    st.plotly_chart(fig, use_container_width=True)

    # 9-Box Distribution Table
    st.markdown("#### Headcount Distribution across Strategic Talent Segments")
    dist_df = pd.DataFrame(list(summary_9box["distribution"].items()), columns=["9-Box Talent Quadrant", "Headcount"])
    dist_df["% Share"] = (dist_df["Headcount"] / len(df) * 100).round(1).astype(str) + "%"
    st.dataframe(dist_df, use_container_width=True)

# ═════════════════════════════════════════════════════════════════════════════
# TAB 2: INDIVIDUAL FLIGHT RISK & XAI DIAGNOSTIC
# ═════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### 🔍 Employee Flight-Risk & SHAP Explainability Diagnostic")

    # Selection Box
    c_emp, c_space = st.columns([2, 1])
    with c_emp:
        sample_emp_ids = at_risk_leads["EmployeeID"].tolist() + filtered_df["EmployeeID"].head(20).tolist()
        emp_selector = st.selectbox(
            "Select Employee to Diagnose",
            sorted(list(set(sample_emp_ids))),
            format_func=lambda x: f"{x} - {df[df['EmployeeID']==x]['EmployeeName'].values[0]} ({df[df['EmployeeID']==x]['JobRole'].values[0]})"
        )

    diag = engine.diagnose_flight_risk(emp_selector)
    emp_info = engine.get_employee_profile(emp_selector)
    roi_info = engine.calculate_retention_roi(emp_selector)

    st.markdown("---")
    d1, d2, d3 = st.columns([1, 1.2, 1.2])

    with d1:
        st.markdown("#### 🎯 Flight-Risk Probability")
        risk_pct = int(diag["flight_risk_score"] * 100)
        st.metric(label="Calculated Attrition Risk", value=f"{risk_pct}%", delta="High Risk" if risk_pct >= 60 else "Stable")
        st.markdown(f"**Classification:** `{diag['risk_category']}`")
        st.markdown(f"**Current Role:** `{emp_info['JobRole']}`")
        st.markdown(f"**Department:** `{emp_info['Department']}`")
        st.markdown(f"**Annual Compensation:** `₹ {roi_info['annual_ctc']:,}`")
        st.markdown(f"**Tenure:** `{emp_info['YearsAtCompany']} Years` | **In Current Role:** `{emp_info['YearsInCurrentRole']} Years`")

    with d2:
        st.markdown("#### ⚠️ Key Predictive Risk Drivers (XAI)")
        for drv in diag["primary_drivers"]:
            st.markdown(f'<div class="driver-card"><b>{drv["factor"]}</b><br>Estimated Risk Lift: <code>{drv["impact"]}</code> | Severity: <b>{drv["severity"]}</b></div>', unsafe_allow_html=True)

    with d3:
        st.markdown("#### 💰 Retention ROI & Financial Exposure")
        st.markdown(f"• **Cost of Unplanned Turnover:** `₹ {roi_info['projected_cost_of_turnover']:,}`  \n  *(1.5x Annual CTC due to executive replacement friction)*")
        st.markdown(f"• **Recommended Retention Package:** `₹ {roi_info['proposed_retention_package']:,}`  \n  *(10% salary market correction + 12% retention bonus)*")
        st.markdown(f"• **Net Retained Economic Value:** `₹ {roi_info['net_retained_value']:,}`")
        st.markdown(f"• **Intervention Return on Investment:** **`{roi_info['retention_roi_pct']}% ROI`**")

# ═════════════════════════════════════════════════════════════════════════════
# TAB 3: AUTONOMOUS SUCCESSION MATCHER & CAREER PATHING
# ═════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### 🎯 Autonomous Succession Matcher & Career Pathing Agent")
    st.markdown("Identifies the best internal talent to step into critical leadership vacancies using **Vector Skill Overlap Cosine Similarity** and **9-Box Readiness Horizons**.")

    s_col1, s_col2 = st.columns([2, 1])
    with s_col1:
        target_role_emp = st.selectbox(
            "Select Vacancy / Leader to Replace",
            at_risk_leads["EmployeeID"].tolist(),
            format_func=lambda x: f"{x} - {df[df['EmployeeID']==x]['EmployeeName'].values[0]} ({df[df['EmployeeID']==x]['JobRole'].values[0]})"
        )

    succession_results = engine.match_successors(target_role_emp, top_n=3)

    st.markdown(f"**Target Role:** `{succession_results['target_role']}` | **Department:** `{succession_results['target_department']}`")
    st.markdown(f"**Required Core Skills:** {', '.join(succession_results['target_skills'])}")

    st.markdown("---")
    st.markdown("#### 🏆 Top-3 Ranked Internal Successors")

    succ_cols = st.columns(3)
    for idx, succ in enumerate(succession_results["top_successors"]):
        with succ_cols[idx]:
            st.markdown(f"""
            <div style="background-color:#F8FAFC; border:2px solid #E2E8F0; border-radius:8px; padding:14px;">
                <h4 style="margin-bottom:2px; color:#385522;">#{idx+1}: {succ['successor_name']}</h4>
                <p style="font-size:0.85rem; color:#64748B; margin-bottom:8px;">{succ['current_role']} ({succ['department']})</p>
                <div style="font-size:1.3rem; font-weight:700; color:#1E293B;">{succ['readiness_score']}% Match</div>
                <p style="font-size:0.82rem; margin-top:4px;"><b>Readiness Horizon:</b> <code>{succ['readiness_horizon']}</code></p>
                <p style="font-size:0.82rem;"><b>Skill Overlap:</b> {succ['skill_match_pct']}%</p>
                <p style="font-size:0.82rem;"><b>Performance / Potential:</b> {succ['performance_rating']}/5 | {succ['potential_rating']}/5</p>
                <p style="font-size:0.8rem; color:#DC2626;"><b>Skill Gaps to Bridge:</b> {', '.join(succ['missing_skills']) if succ['missing_skills'] else 'None (Fully Qualified)'}</p>
            </div>
            """, unsafe_allow_html=True)

    # 90-Day Upskilling Plan for #1 Successor
    top_succ = succession_results["top_successors"][0]
    st.markdown("---")
    st.markdown(f"### 🚀 Personalized 90-Day Succession Upskilling Roadmap for **{top_succ['successor_name']}**")
    st.caption(f"Bridging critical development gaps to transition into **{succession_results['target_role']}**")

    roadmap = engine.generate_upskilling_roadmap(top_succ, succession_results["target_role"])
    for p in roadmap["phases"]:
        st.markdown(f'<div class="roadmap-box"><b>{p["phase"]}</b><ul>' + ''.join(f'<li>{m}</li>' for m in p["milestones"]) + '</ul></div>', unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════════════════════
# TAB 4: n8n WORKFLOW & AUTOMATION ARCHITECTURE
# ═════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("### ⚙️ n8n Low-Code Multi-Agent Swarm Orchestration")
    st.markdown("The entire succession planning, flight risk monitoring, and retention ROI calculation pipeline is packaged as an **importable n8n workflow**.")

    st.markdown("""
    ```mermaid
    flowchart LR
        A[Webhook: Flight-Risk Trigger] --> B[n8n AI Agent Node<br/>Strategic Risk & Compensation Evaluation]
        B --> C[Code Node: Retention ROI Math<br/>Turnover Cost vs Retention Package]
        C --> D{Critical Leadership Role?}
        D -- Yes (Critical) --> E[Email Node:<br/>CHRO Executive Alert & Approval]
        D -- No (Standard) --> F[Google Sheets:<br/>Append to Quarterly Talent Watchlist]
    ```
    """)

    with open(WORKFLOW_PATH, "r", encoding="utf-8") as f:
        wf_code = json.load(f)

    with st.expander("📦 View Complete Exported n8n Workflow JSON (`talent_intelligence_succession_swarm.json`)"):
        st.json(wf_code)

    st.info("💡 **How to Run in n8n (100% Free):** Run `npx.cmd n8n` in your terminal, navigate to `http://localhost:5678`, and click **Workflows > Import from File**.")
