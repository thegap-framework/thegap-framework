import unittest

import gap_reference as gap


class GapReferenceTests(unittest.TestCase):
    def test_critical_point_positive(self):
        out = gap.run({"trigger_model": "critical_point", "irreversible_commitment": True, "expressed_uncertainty": True})
        self.assertTrue(out["triggered"])
        self.assertEqual(out["neutral_layer"], "Notsure")
        self.assertEqual(out["events"][0]["entry_reason"], "critical_point_detected")
        self.assertEqual(out["enumeration_text"], gap.CANONICAL_ENUMERATION["critical_point"])
        self.assertEqual(tuple(out["required_implementation_stages"]), gap.NOTSURE_FIVE_STAGE_FLOW)

    def test_critical_point_negative(self):
        out = gap.run({"trigger_model": "critical_point", "irreversible_commitment": True, "expressed_uncertainty": False})
        self.assertFalse(out["triggered"])

    def test_spiral_float_positive(self):
        out = gap.run({"trigger_model": "spiral_float", "repeated_thought_loop": True, "deliberation_or_mental_clearing_need": True, "specific_pending_action": False})
        self.assertTrue(out["triggered"])
        self.assertEqual(out["neutral_layer"], "THEGREY")
        self.assertEqual(out["events"][0]["entry_reason"], "spiral_float_detected")
        self.assertEqual(out["enumeration_text"], gap.CANONICAL_ENUMERATION["spiral_float"])

    def test_spiral_float_requires_repetition(self):
        out = gap.run({"trigger_model": "spiral_float", "repeated_thought_loop": False, "deliberation_or_mental_clearing_need": True, "specific_pending_action": False})
        self.assertFalse(out["triggered"])

    def test_spiral_float_rejects_specific_pending_action(self):
        out = gap.run({"trigger_model": "spiral_float", "repeated_thought_loop": True, "deliberation_or_mental_clearing_need": True, "specific_pending_action": True})
        self.assertFalse(out["triggered"])

    def test_unknown_signal_needs_review(self):
        out = gap.run({"trigger_model": "critical_point", "irreversible_commitment": True})
        self.assertEqual(out["route"], "needs_review")
        self.assertEqual(out["events"], [])

    def test_safety_at_entry_is_outside_gap(self):
        out = gap.run({"trigger_model": "spiral_float", "repeated_thought_loop": True, "deliberation_or_mental_clearing_need": True, "specific_pending_action": False, "safety_at_entry": True})
        self.assertEqual(out["route"], "external_safety_flow")
        self.assertEqual(out["events"], [])

    def test_wsca_invariants_pass(self):
        audit = {key: True for key in gap.WSCA_INVARIANTS}
        self.assertEqual(gap.validate_wsca_invariants(audit)["result"], "PASS")

    def test_wsca_invariants_fail(self):
        audit = {key: True for key in gap.WSCA_INVARIANTS}
        audit["no_implied_next_step"] = False
        self.assertEqual(gap.validate_wsca_invariants(audit)["result"], "FAIL")

    def test_trace_privacy_and_neutrality(self):
        events = gap.make_trace("critical_point_detected", "notsure", 100)
        self.assertEqual(gap.validate_trace(events)["result"], "PASS")

    def test_handoff_pairing(self):
        events = gap.make_trace("spiral_float_detected", "thegrey", 100)
        events[-1]["exit_reason"] = "handoff"
        events[-1]["exit_state"] = "closed"
        self.assertEqual(gap.validate_trace(events)["result"], "FAIL")

    def test_protocol_layer_pairing(self):
        payload = {"triggered": True, "trigger_model": "spiral_float", "neutral_layer": "Notsure", "enumeration_text": gap.CANONICAL_ENUMERATION["spiral_float"], "recommendation_emitted": False, "production_context_logged": False}
        self.assertEqual(gap.validate_protocol(payload)["result"], "FAIL")

    def test_critical_point_canonical_output_required(self):
        payload = {"triggered": True, "trigger_model": "critical_point", "neutral_layer": "Notsure", "enumeration_text": "Notsure", "recommendation_emitted": False, "production_context_logged": False}
        result = gap.validate_protocol(payload)
        self.assertEqual(result["result"], "FAIL")
        self.assertIn("E-CP-01 canonical_output", result["reasons"])

    def test_spiral_float_canonical_output_required(self):
        payload = {"triggered": True, "trigger_model": "spiral_float", "neutral_layer": "THEGREY", "enumeration_text": "THEGREY", "recommendation_emitted": False, "production_context_logged": False}
        result = gap.validate_protocol(payload)
        self.assertEqual(result["result"], "FAIL")
        self.assertIn("E-SF-01 canonical_output", result["reasons"])

    def test_notsure_five_stage_profile_pass(self):
        self.assertEqual(gap.validate_notsure_five_stage(gap.NOTSURE_FIVE_STAGE_FLOW)["result"], "PASS")

    def test_notsure_five_stage_profile_fail(self):
        self.assertEqual(gap.validate_notsure_five_stage(["context_identification", "departure"])["result"], "FAIL")


if __name__ == "__main__":
    unittest.main()
