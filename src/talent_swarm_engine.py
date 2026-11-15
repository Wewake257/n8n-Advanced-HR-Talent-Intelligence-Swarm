# -*- coding: utf-8 -*-
"""
src/talent_swarm_engine.py
Multi-Agent Talent Intelligence, Succession Matching & Flight Risk Engine
Author: Vivek Kumar | TISS Mumbai M.Sc. in Analytics
"""

import math
from typing import Dict, Any, List, Tuple
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier


class TalentSwarmEngine:
    """
    Orchestrates 5 autonomous analytical agents:
    1. Flight Risk Diagnostic Agent
    2. 9-Box Talent Segmentation Agent
    3. Succession Matching & Vector Skill Adjacency Agent
    4. 90-Day Upskilling Pathway Agent
    5. Retention ROI & Cost-of-Vacancy Calculator
    """

    def __init__(self, data_path: str):
        self.df = pd.read_csv(data_path)
        self.model = None
        self._train_flight_risk_model()

    def _train_flight_risk_model(self):
        """Trains baseline Random Forest classifier on workforce attributes."""
        features = ["Age", "YearsAtCompany", "YearsInCurrentRole", "YearsSinceLastPromotion",
                    "PerformanceRating", "PotentialRating", "CompaRatio", "JobSatisfaction", "WorkLifeBalance"]
        X = self.df[features].copy()
        X["OverTime_Numeric"] = (self.df["OverTime"] == "Yes").astype(int)
        y = (self.df["FlightRiskScore"] >= 0.55).astype(int)

        self.model = RandomForestClassifier(n_estimators=50, max_depth=5, random_state=42)
        self.model.fit(X, y)
        self.feature_names = list(X.columns)
        self.feature_importances = dict(zip(self.feature_names, self.model.feature_importances_))

    def get_employee_profile(self, emp_id: str) -> Dict[str, Any]:
        """Retrieves employee record by ID."""
        rec = self.df[self.df["EmployeeID"] == emp_id]
        if rec.empty:
            return {}
        return rec.iloc[0].to_dict()

    # ─── AGENT 1: FLIGHT RISK & DIAGNOSTIC REASONING ────────────────────────
    def diagnose_flight_risk(self, emp_id: str) -> Dict[str, Any]:
        """Analyzes flight risk drivers and returns SHAP-style breakdown."""
        emp = self.get_employee_profile(emp_id)
        if not emp:
            return {"error": "Employee not found"}

        score = emp["FlightRiskScore"]
        drivers = []

        if emp["OverTime"] == "Yes":
            drivers.append({"factor": "Sustained OverTime Burden", "impact": "+24%", "severity": "High"})
        if emp["CompaRatio"] < 0.90:
            drivers.append({"factor": f"Compensation Lag ({emp['CompaRatio']*100:.0f}% of market median)", "impact": "+22%", "severity": "High"})
        if emp["YearsSinceLastPromotion"] >= 3:
            drivers.append({"factor": f"Promotion Stagnation ({emp['YearsSinceLastPromotion']} years without progression)", "impact": "+18%", "severity": "Medium"})
        if emp["JobSatisfaction"] <= 2:
            drivers.append({"factor": f"Low Job Satisfaction Score ({emp['JobSatisfaction']}/4)", "impact": "+15%", "severity": "Medium"})
        if emp["WorkLifeBalance"] <= 2:
            drivers.append({"factor": f"Work-Life Balance Friction ({emp['WorkLifeBalance']}/4)", "impact": "+12%", "severity": "Medium"})

        if not drivers:
            drivers.append({"factor": "Stable Tenure & Competitive Compensation", "impact": "Baseline", "severity": "Low"})

        risk_category = "CRITICAL (Immediate Action Required)" if score >= 0.70 else (
            "ELEVATED (Monitoring Required)" if score >= 0.45 else "LOW (Stable)"
        )

        return {
            "employee_id": emp_id,
            "employee_name": emp["EmployeeName"],
            "role": emp["JobRole"],
            "flight_risk_score": score,
            "risk_category": risk_category,
            "primary_drivers": drivers
        }

    # ─── AGENT 2: 9-BOX GRID MATRIX & TALENT POOL STATS ─────────────────────
    def get_9box_summary(self) -> Dict[str, Any]:
        """Aggregates headcount across the 9-Box talent matrix."""
        box_counts = self.df["NineBoxCategory"].value_counts().to_dict()
        critical_at_risk = self.df[(self.df["CriticalRoleFlag"] == True) & (self.df["FlightRiskScore"] >= 0.60)]
        
        return {
            "total_headcount": len(self.df),
            "distribution": box_counts,
            "stars_count": box_counts.get("Star (Future C-Suite)", 0),
            "critical_roles_at_risk_count": len(critical_at_risk),
            "critical_roles_at_risk_list": critical_at_risk[["EmployeeID", "EmployeeName", "JobRole", "FlightRiskScore", "NineBoxCategory"]].to_dict(orient="records")
        }

    # ─── AGENT 3: SUCCESSION MATCHING VIA VECTOR SKILL COSINE SIMILARITY ────
    def match_successors(self, target_emp_id: str, top_n: int = 3) -> Dict[str, Any]:
        """
        Identifies top internal candidates to succeed target employee
        using Skill Overlap Cosine Similarity and 9-Box Readiness.
        """
        target = self.get_employee_profile(target_emp_id)
        if not target:
            return {"error": "Target employee not found"}

        target_skills = set([s.strip().lower() for s in target["PrimarySkills"].split(",")])
        
        # Candidate pool: other employees in the company
        pool = self.df[self.df["EmployeeID"] != target_emp_id].copy()

        candidates = []
        for idx, row in pool.iterrows():
            cand_skills = set([s.strip().lower() for s in row["PrimarySkills"].split(",")])
            
            # Vector Cosine Similarity on Skill Tokens
            intersection = len(target_skills.intersection(cand_skills))
            norm = math.sqrt(len(target_skills)) * math.sqrt(len(cand_skills))
            skill_sim = round((intersection / norm) * 100, 1) if norm > 0 else 0.0

            # Missing skills to bridge
            missing = [s.title() for s in target_skills.difference(cand_skills)]

            # Readiness Score: 50% Skill Sim + 25% Perf + 25% Pot
            perf_norm = (row["PerformanceRating"] / 5.0) * 100
            pot_norm = (row["PotentialRating"] / 5.0) * 100
            readiness_score = round(0.50 * skill_sim + 0.25 * perf_norm + 0.25 * pot_norm, 1)

            # Horizon
            if readiness_score >= 80:
                horizon = "Ready Now (< 3 Months)"
            elif readiness_score >= 65:
                horizon = "Ready in 6–12 Months"
            else:
                horizon = "Long-Term Pipeline (1–2 Years)"

            candidates.append({
                "successor_id": row["EmployeeID"],
                "successor_name": row["EmployeeName"],
                "current_role": row["JobRole"],
                "department": row["Department"],
                "readiness_score": readiness_score,
                "skill_match_pct": skill_sim,
                "performance_rating": row["PerformanceRating"],
                "potential_rating": row["PotentialRating"],
                "readiness_horizon": horizon,
                "nine_box_category": row["NineBoxCategory"],
                "missing_skills": missing[:3]
            })

        # Sort by readiness
        candidates.sort(key=lambda x: x["readiness_score"], reverse=True)
        top_candidates = candidates[:top_n]

        return {
            "target_role": target["JobRole"],
            "target_name": target["EmployeeName"],
            "target_department": target["Department"],
            "target_skills": [s.title() for s in target_skills],
            "top_successors": top_candidates
        }

    # ─── AGENT 4: PERSONALIZED 90-DAY UPSKILLING ROADMAP ────────────────────
    def generate_upskilling_roadmap(self, successor_dict: Dict[str, Any], target_role: str) -> Dict[str, Any]:
        """Generates structured 3-phase 90-day learning curriculum to bridge gaps."""
        name = successor_dict["successor_name"]
        gaps = successor_dict["missing_skills"]
        gap_str = ", ".join(gaps) if gaps else "Executive Stakeholder Governance"

        return {
            "successor_name": name,
            "target_role": target_role,
            "skill_gaps_addressed": gaps,
            "phases": [
                {
                    "phase": "Phase 1: Technical & Knowledge Bridging (Days 1–30)",
                    "milestones": [
                        f"Complete accelerated micro-credential in {gap_str}.",
                        "Review current institutional SOPs and system architectures with outgoing lead.",
                        "Audit trailing 6 months of department P&L statements and operational deliverables."
                    ]
                },
                {
                    "phase": "Phase 2: High-Visibility Stretch Ownership (Days 31–60)",
                    "milestones": [
                        "Co-lead bi-weekly stakeholder and client steering committee reviews.",
                        f"Implement a pilot project leveraging {gaps[0] if gaps else 'advanced analytics'}.",
                        "Establish peer collaboration bridges across Finance and Operations teams."
                    ]
                },
                {
                    "phase": "Phase 3: Autonomous Handoff & Readiness Sign-Off (Days 61–90)",
                    "milestones": [
                        "Sole ownership of monthly executive review decks and KPI reporting.",
                        "Direct reporting line transition and 360-degree leadership review.",
                        "Formal promotion sign-off by Department Head and HRBP."
                    ]
                }
            ]
        }

    # ─── AGENT 5: RETENTION INTERVENTION ROI CALCULATOR ─────────────────────
    def calculate_retention_roi(self, target_emp_id: str) -> Dict[str, Any]:
        """Calculates Turnover Replacement Cost vs Targeted Retention Intervention."""
        emp = self.get_employee_profile(target_emp_id)
        annual_salary = emp["MonthlyIncome"] * 12
        
        # Replacement cost heuristic: 1.5x annual salary for leadership/specialist roles
        # (Recruiting agency fees, onboarding lag, lost operational productivity, project ramp-up)
        turnover_cost = round(annual_salary * 1.5, 0)

        # Proposed intervention: 10% market correction + 15% retention stock/bonus incentive
        interv_salary_adjustment = round(annual_salary * 0.10, 0)
        interv_retention_bonus = round(annual_salary * 0.12, 0)
        total_intervention_cost = interv_salary_adjustment + interv_retention_bonus

        net_retained_value = turnover_cost - total_intervention_cost
        roi_pct = round((net_retained_value / total_intervention_cost) * 100, 1)

        return {
            "employee_id": target_emp_id,
            "employee_name": emp["EmployeeName"],
            "role": emp["JobRole"],
            "annual_ctc": annual_salary,
            "projected_cost_of_turnover": turnover_cost,
            "proposed_retention_package": total_intervention_cost,
            "net_retained_value": net_retained_value,
            "retention_roi_pct": roi_pct
        }
