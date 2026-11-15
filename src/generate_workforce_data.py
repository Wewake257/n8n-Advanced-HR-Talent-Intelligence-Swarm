# -*- coding: utf-8 -*-
"""
src/generate_workforce_data.py
Generates authentic enterprise workforce dataset (1,000 employees)
based on IBM HR Analytics schema, 9-Box talent taxonomy, and skill ontologies.
"""

import os
import random
import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

OUTPUT_PATH = r"D:\Resume\projects\n8n_Advanced_HR_Talent_Intelligence_Swarm\data\enterprise_workforce_1000.csv"
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

first_names = ["Vivek", "Ananya", "Rahul", "Priya", "Amit", "Sneha", "Rohan", "Neha", "Vikram", "Pooja",
               "Arjun", "Kavita", "Siddharth", "Divya", "Karan", "Shreya", "Aditya", "Meera", "Varun", "Ritu",
               "Rakesh", "Deepa", "Manish", "Tanvi", "Sunil", "Aparna", "Gaurav", "Nisha", "Harish", "Preeti"]
last_names = ["Kumar", "Sharma", "Verma", "Nair", "Patel", "Singh", "Gupta", "Iyer", "Reddy", "Mehta",
              "Chopra", "Joshi", "Bose", "Menon", "Deshmukh", "Malhotra", "Saxena", "Bhatia", "Kulkarni", "Das"]

departments = {
    "Analytics & AI": ["Lead Analytics Consultant", "Senior Data Scientist", "Senior Business Analyst", "AI Automation Engineer", "BI Lead"],
    "Sales & Consulting": ["Engagement Manager", "Senior Client Partner", "Account Executive", "Consulting Associate"],
    "Operations": ["Operations Director", "Multi-Unit Ops Manager", "Supply Chain Analyst", "SOP Governance Lead"],
    "Finance": ["Corporate Finance Controller", "Senior FP&A Analyst", "Internal Audit Lead", "MIS Specialist"],
    "Human Resources": ["HR Business Partner (HRBP)", "Talent Acquisition Lead", "L&D Director", "People Analytics Specialist"]
}

skill_pool = [
    "Python", "SQL", "Power BI", "DAX", "Advanced Excel", "Machine Learning", "RAG Architecture",
    "n8n Workflow Automation", "REST APIs", "FastAPI", "Stakeholder Management", "Team Leadership",
    "Financial Modeling", "Strategic Planning", "Process SOP Optimization", "Predictive Analytics",
    "Change Management", "Data Warehousing", "Scikit-Learn", "Explainable AI (SHAP)"
]

rows = []
for i in range(1, 1001):
    emp_id = f"EMP-{i:04d}"
    fname = random.choice(first_names)
    lname = random.choice(last_names)
    full_name = f"{fname} {lname}"
    
    dept = random.choice(list(departments.keys()))
    role = random.choice(departments[dept])
    
    age = random.randint(24, 56)
    years_company = max(1, min(int(np.random.exponential(4) + 1), age - 22))
    years_role = max(0, min(int(years_company * random.uniform(0.3, 0.9)), 8))
    years_promo = max(0, min(int(years_company * random.uniform(0.2, 0.8)), 6))
    
    perf = random.choices([1, 2, 3, 4, 5], weights=[0.05, 0.15, 0.50, 0.20, 0.10])[0]
    pot = random.choices([1, 2, 3, 4, 5], weights=[0.08, 0.18, 0.48, 0.18, 0.08])[0]
    
    # Financial metrics
    base_salaries = {
        "Lead Analytics Consultant": 220000, "Senior Data Scientist": 190000, "Senior Business Analyst": 135000,
        "AI Automation Engineer": 160000, "BI Lead": 150000, "Engagement Manager": 240000,
        "Senior Client Partner": 280000, "Account Executive": 110000, "Consulting Associate": 85000,
        "Operations Director": 250000, "Multi-Unit Ops Manager": 140000, "Supply Chain Analyst": 95000,
        "SOP Governance Lead": 120000, "Corporate Finance Controller": 260000, "Senior FP&A Analyst": 145000,
        "Internal Audit Lead": 155000, "MIS Specialist": 105000, "HR Business Partner (HRBP)": 165000,
        "Talent Acquisition Lead": 130000, "L&D Director": 210000, "People Analytics Specialist": 140000
    }
    target_sal = base_salaries.get(role, 120000)
    monthly_income = int(target_sal * random.uniform(0.85, 1.25))
    compa_ratio = round(monthly_income / target_sal, 2)
    
    job_sat = random.choices([1, 2, 3, 4], weights=[0.12, 0.22, 0.44, 0.22])[0]
    work_life = random.choices([1, 2, 3, 4], weights=[0.15, 0.25, 0.42, 0.18])[0]
    overtime = random.choices(["Yes", "No"], weights=[0.28, 0.72])[0]
    
    # Calibrate Flight Risk Score (Machine Learning Target)
    risk_factors = 0.0
    if overtime == "Yes": risk_factors += 0.22
    if compa_ratio < 0.90: risk_factors += 0.25
    if job_sat <= 2: risk_factors += 0.18
    if work_life <= 2: risk_factors += 0.15
    if years_promo >= 4: risk_factors += 0.20
    if perf >= 4 and compa_ratio < 1.0: risk_factors += 0.22 # High performer feeling underpaid
    
    base_random = random.uniform(0.02, 0.15)
    flight_risk = round(min(max(risk_factors * 0.75 + base_random, 0.04), 0.96), 3)
    
    # 9-Box Category
    if perf >= 4 and pot >= 4:
        nine_box = "Star (Future C-Suite)"
    elif perf >= 4 and pot == 3:
        nine_box = "High Performer (Growth Asset)"
    elif perf >= 4 and pot <= 2:
        nine_box = "Core Expert (Subject Specialist)"
    elif perf == 3 and pot >= 4:
        nine_box = "High Potential (Fast Tracker)"
    elif perf == 3 and pot == 3:
        nine_box = "Core Contributor (Solid Anchor)"
    elif perf == 3 and pot <= 2:
        nine_box = "Effective Performer (Stable)"
    elif perf <= 2 and pot >= 4:
        nine_box = "Enigma / Dilemma (Under-utilized)"
    elif perf <= 2 and pot == 3:
        nine_box = "Inconsistent Player (Needs Coaching)"
    else:
        nine_box = "Action Required (Performance Risk)"
        
    critical_flag = True if (any(k in role for k in ["Lead", "Director", "Partner", "Controller", "Manager"]) or (perf >= 4 and pot >= 4)) else False
    
    # Assign 4 to 6 skills
    assigned_skills = random.sample(skill_pool, k=random.randint(4, 6))
    
    rows.append({
        "EmployeeID": emp_id,
        "EmployeeName": full_name,
        "Department": dept,
        "JobRole": role,
        "Age": age,
        "YearsAtCompany": years_company,
        "YearsInCurrentRole": years_role,
        "YearsSinceLastPromotion": years_promo,
        "PerformanceRating": perf,
        "PotentialRating": pot,
        "MonthlyIncome": monthly_income,
        "CompaRatio": compa_ratio,
        "JobSatisfaction": job_sat,
        "WorkLifeBalance": work_life,
        "OverTime": overtime,
        "FlightRiskScore": flight_risk,
        "NineBoxCategory": nine_box,
        "CriticalRoleFlag": critical_flag,
        "PrimarySkills": ", ".join(assigned_skills)
    })

df = pd.DataFrame(rows)
df.to_csv(OUTPUT_PATH, index=False)
print(f"Generated Workforce Dataset: {OUTPUT_PATH} ({len(df)} records)")
