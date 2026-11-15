# -*- coding: utf-8 -*-
"""
src/test_trigger.py
Simulates the live execution of the n8n TalentPulse Swarm:
1. Triggers flight-risk alert for critical leadership roles
2. Runs Agent 1 (Diagnostics), Agent 2 (9-Box), Agent 3 (Succession Matcher),
   Agent 4 (Upskilling Roadmap), and Agent 5 (Retention ROI)
3. Outputs the exact CHRO executive brief payload
"""

import os
import sys
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from talent_swarm_engine import TalentSwarmEngine

DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "enterprise_workforce_1000.csv"))


def run_pipeline(emp_id: str = "EMP-0012"):
    print(f"\n{'='*75}")
    print(f"🚀 INITIATING TALENTPULSE MULTI-AGENT SWARM: {emp_id}")
    print(f"{'='*75}\n")

    engine = TalentSwarmEngine(DATA_PATH)
    emp = engine.get_employee_profile(emp_id)

    if not emp:
        print(f"❌ Employee {emp_id} not found in database.")
        return

    print(f"📌 Employee Profile:")
    print(f"   Name: {emp['EmployeeName']} | Role: {emp['JobRole']}")
    print(f"   Department: {emp['Department']} | Tenure: {emp['YearsAtCompany']} Yrs")
    print(f"   Monthly Income: ₹ {emp['MonthlyIncome']:,} (Compa-Ratio: {emp['CompaRatio']})")
    print(f"   9-Box Quadrant: {emp['NineBoxCategory']}\n")

    # 1. Flight Risk Diagnostic (Agent 1)
    diag = engine.diagnose_flight_risk(emp_id)
    print(f"⚠️ AGENT 1: FLIGHT-RISK DIAGNOSTIC")
    print(f"   Flight-Risk Probability: {diag['flight_risk_score']*100:.1f}% ({diag['risk_category']})")
    print(f"   Primary Risk Drivers:")
    for d in diag["primary_drivers"]:
        print(f"   • {d['factor']} ({d['impact']}) - Severity: {d['severity']}")
    print()

    # 2. Succession Matcher (Agent 3)
    succ_res = engine.match_successors(emp_id, top_n=3)
    print(f"🎯 AGENT 3: AUTONOMOUS SUCCESSION MATCHER (Vector Skill Cosine Similarity)")
    print(f"   Target Role: {succ_res['target_role']} | Skills: {', '.join(succ_res['target_skills'][:4])}...")
    print(f"   Top-3 Internal Successors:")
    for idx, s in enumerate(succ_res["top_successors"], 1):
        print(f"   #{idx}: {s['successor_name']} ({s['current_role']})")
        print(f"       Readiness Score: {s['readiness_score']}% | Horizon: {s['readiness_horizon']}")
        print(f"       Skill Match: {s['skill_match_pct']}% | Gaps: {', '.join(s['missing_skills']) if s['missing_skills'] else 'None'}")
    print()

    # 3. 90-Day Upskilling Plan (Agent 4)
    top_succ = succ_res["top_successors"][0]
    roadmap = engine.generate_upskilling_roadmap(top_succ, succ_res["target_role"])
    print(f"🚀 AGENT 4: 90-DAY UPSKILLING ROADMAP for #{1} Successor ({top_succ['successor_name']})")
    for p in roadmap["phases"]:
        print(f"   • {p['phase']}")
        for m in p["milestones"][:2]:
            print(f"     - {m}")
    print()

    # 4. Retention ROI (Agent 5)
    roi = engine.calculate_retention_roi(emp_id)
    print(f"💰 AGENT 5: RETENTION FINANCIAL ROI & VACANCY EXPOSURE")
    print(f"   Cost of Leadership Turnover (1.5x CTC):  ₹ {roi['projected_cost_of_turnover']:,}")
    print(f"   Proposed Targeted Retention Package:     ₹ {roi['proposed_retention_package']:,}")
    print(f"   Net Retained Economic Value:             ₹ {roi['net_retained_value']:,}")
    print(f"   Intervention Return on Investment:       {roi['retention_roi_pct']}% ROI\n")

    # 5. Simulated CHRO Brief
    print(f"📡 DISPATCHING ENCRYPTED CHRO EXECUTIVE ALERT (Simulated n8n Webhook Output):")
    alert = {
        "event": "CRITICAL_TALENT_FLIGHT_RISK_ALERT",
        "employee_id": emp_id,
        "target_name": emp["EmployeeName"],
        "target_role": emp["JobRole"],
        "flight_risk_pct": f"{diag['flight_risk_score']*100:.0f}%",
        "turnover_exposure": f"₹ {roi['projected_cost_of_turnover']:,}",
        "net_retention_savings": f"₹ {roi['net_retained_value']:,}",
        "top_internal_successor": f"{top_succ['successor_name']} ({top_succ['readiness_score']}% Ready)",
        "action_required": "Approve Retention Package or Initiate Succession Bench"
    }
    print(json.dumps(alert, indent=2))
    print(f"\n{'='*75}")
    print("✅ MULTI-AGENT SWARM PIPELINE COMPLETED SUCCESSFULLY!")
    print(f"{'='*75}\n")


if __name__ == "__main__":
    emp_to_test = sys.argv[1] if len(sys.argv) > 1 else "EMP-0012"
    run_pipeline(emp_to_test)
