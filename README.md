# 🏛️ TalentPulse-AI: Autonomous Multi-Agent Succession & Flight-Risk Swarm
**Predictive Attrition Diagnostics · 9-Box Grid Optimization · Vector Skill Matching · n8n Low-Code Orchestration**  
**Author:** Vivek Kumar | M.Sc. in Analytics, Tata Institute of Social Sciences (TISS), Mumbai  
**GitHub Repository:** [https://github.com/Wewake257/n8n-Advanced-HR-Talent-Intelligence-Swarm](https://github.com/Wewake257/n8n-Advanced-HR-Talent-Intelligence-Swarm)  

---

## 1. Executive Summary & Problem Statement
In enterprise consulting and technology organizations, the unplanned departure of critical leaders costs **1.5x to 2.0x annual CTC** in replacement friction and project delays. Furthermore, companies spend millions on external recruiting because they lack real-time visibility into internal bench strength and career adjacencies.

**TalentPulse-AI** is a production-grade multi-agent decision system combining:
1. **Predictive Flight-Risk Diagnostics:** Random Forest classification model trained on 1,000 workforce records (IBM HR Analytics schema), decomposing attrition risk into explainable drivers (*OverTime, Compa-Ratio, Promotion Stagnation*).
2. **Dynamic 9-Box Grid Talent Matrix:** Maps talent across Performance vs. Potential quadrants.
3. **Autonomous Succession Matching:** Vector Cosine Similarity matching identifying the **Top-3 Internal Successors** for any vacancy (*Ready Now, Ready in 6–12 Months, Ready in 1–2 Years*).
4. **Personalized 90-Day Upskilling Roadmap:** Generates an actionable 3-phase curriculum bridging successor skill gaps.
5. **Retention ROI Calculator & n8n Low-Code Dispatcher:** Calculates Cost-of-Turnover vs. Retention Packages and triggers encrypted n8n webhook alerts to the CHRO.

---

## 2. Multi-Agent System Architecture

```mermaid
flowchart TD
    Data[1,000 Employee Workforce Records<br/>35 Telemetry Variables] --> Agent1[Agent 1: Flight-Risk Diagnostic<br/>Random Forest ML + XAI Drivers]
    Data --> Agent2[Agent 2: 9-Box Strategic Grid<br/>Performance vs. Potential Segmentation]
    
    Agent1 --> Trigger{Flight Risk &gt;= 60% in Critical Role?}
    Trigger -- Yes --> Agent3[Agent 3: Succession Matcher<br/>Vector Skill Cosine Similarity]
    Agent3 --> Agent4[Agent 4: Upskilling Pathway Agent<br/>90-Day Tailored Curriculum]
    Agent1 --> Agent5[Agent 5: Retention ROI Calculator<br/>1.5x Turnover Cost vs. Package]
    
    Agent5 --> n8n[n8n Low-Code Orchestrator<br/>Webhook Trigger + CHRO Email Alert]
    Agent4 --> UI[Executive Streamlit Cockpit]
    Agent3 --> UI
    Agent2 --> UI
```

---

## 3. Five Autonomous Analytical Agents

| Agent | Analytical Paradigm | Output Artifact |
| :--- | :--- | :--- |
| **Agent 1: Flight-Risk Diagnostic** | Supervised Random Forest Classifier + Feature Attribution | Risk Probability (0–100%) & SHAP-style Risk Lift Factors |
| **Agent 2: 9-Box Grid Classifier** | 2D Performance vs. Potential Matrix | 9 Strategic Talent Segments (*Stars, High Performers, Enigmas, Risks*) |
| **Agent 3: Succession Matcher** | Vector Cosine Similarity on Skill Ontologies | Top-3 Ranked Internal Successors with Readiness Horizons |
| **Agent 4: Upskilling Planner** | Gap Analysis & Curriculum Formulation | Structured 3-Phase 90-Day Micro-Learning Roadmap |
| **Agent 5: Retention ROI Calculator** | Human Capital Replacement Valuation | Documented Net Retained Value (₹ Lakhs) & Retention ROI (%) |

---

## 4. Benchmark Performance & Test Results

```
Ran 5 tests in 1.419s
OK
 [PASS] 9-Box talent matrix verified: 83 Stars, 17 Critical At-Risk Leaders.
 [PASS] Flight-risk diagnostic verified: Score = 43% (LOW (Stable)).
 [PASS] Retention ROI verified: Net Savings = ₹ 1,808,087.0 (581.8% ROI).
 [PASS] Succession matcher verified: #1 successor Sunil Nair (80.6% match).
 [PASS] 90-day upskilling roadmap generated: 3 strategic phases.
```

---

## 5. Quickstart & Installation (100% Free Stack)

```bash
# Clone the repository
git clone https://github.com/Wewake257/n8n-Advanced-HR-Talent-Intelligence-Swarm.git
cd n8n-Advanced-HR-Talent-Intelligence-Swarm

# Run automated test suite
& "D:\Resume\projects\.venv\Scripts\python.exe" tests/test_talent_swarm.py

# Launch interactive Streamlit executive cockpit
& "D:\Resume\projects\.venv\Scripts\python.exe" -m streamlit run app/main.py
```

---

## 6. Author & Academic Coordinates
- **Author:** Vivek Kumar
- **Institution:** School of Management & Labour Studies, Tata Institute of Social Sciences (TISS), Mumbai
- **Degree:** M.Sc. in Analytics (2025–2027)
- **Email:** `m2025anl036@stud.tiss.ac.in` | `vivek.kumar2025@tiss.edu`
