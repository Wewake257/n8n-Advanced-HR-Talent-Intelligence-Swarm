# -*- coding: utf-8 -*-
"""
tests/test_talent_swarm.py
Automated verification suite for TalentSwarmEngine
"""

import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from talent_swarm_engine import TalentSwarmEngine

DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "enterprise_workforce_1000.csv"))


class TestTalentSwarm(unittest.TestCase):

    def setUp(self):
        self.engine = TalentSwarmEngine(DATA_PATH)

    def test_9box_summary(self):
        summary = self.engine.get_9box_summary()
        self.assertEqual(summary["total_headcount"], 1000)
        self.assertGreater(summary["stars_count"], 0)
        self.assertGreater(summary["critical_roles_at_risk_count"], 0)
        print(f" [PASS] 9-Box talent matrix verified: {summary['stars_count']} Stars, {summary['critical_roles_at_risk_count']} Critical At-Risk Leaders.")

    def test_flight_risk_diagnostic(self):
        diag = self.engine.diagnose_flight_risk("EMP-0012")
        self.assertIn("flight_risk_score", diag)
        self.assertGreater(len(diag["primary_drivers"]), 0)
        print(f" [PASS] Flight-risk diagnostic verified: Score = {diag['flight_risk_score']*100:.0f}% ({diag['risk_category']}).")

    def test_succession_matching(self):
        res = self.engine.match_successors("EMP-0012", top_n=3)
        self.assertEqual(len(res["top_successors"]), 3)
        top1 = res["top_successors"][0]
        self.assertGreater(top1["readiness_score"], 40.0)
        self.assertIn("readiness_horizon", top1)
        print(f" [PASS] Succession matcher verified: #{1} successor {top1['successor_name']} ({top1['readiness_score']}% match).")

    def test_upskilling_roadmap(self):
        res = self.engine.match_successors("EMP-0012", top_n=1)
        roadmap = self.engine.generate_upskilling_roadmap(res["top_successors"][0], res["target_role"])
        self.assertEqual(len(roadmap["phases"]), 3)
        print(f" [PASS] 90-day upskilling roadmap generated: {len(roadmap['phases'])} strategic phases.")

    def test_retention_roi_math(self):
        roi = self.engine.calculate_retention_roi("EMP-0012")
        self.assertGreater(roi["projected_cost_of_turnover"], roi["proposed_retention_package"])
        self.assertGreater(roi["retention_roi_pct"], 100.0)
        print(f" [PASS] Retention ROI verified: Net Savings = ₹ {roi['net_retained_value']:,} ({roi['retention_roi_pct']}% ROI).")


if __name__ == "__main__":
    unittest.main()
