"""Regression checks for ticket-delivery skill and 2026-12-29 VPS/global working rules."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class VpsTicketDeliveryRulesTests(unittest.TestCase):
    def test_vps_agents_includes_ticket_delivery_and_2026_12_29_rules(self) -> None:
        text = (ROOT / "VPS_AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Any ticket: follow the `ticket-delivery` skill.", text)
        self.assertIn(
            "Delegate only independent parallel slices, as many as the hosts hold",
            text,
        )
        self.assertIn(
            "edit a board beyond your own ticket without approval",
            text,
        )
        self.assertIn(
            "follow the stricter one unless this file records a newer dated owner decision",
            text,
        )

    def test_global_agents_includes_ticket_delivery_standing_rule(self) -> None:
        text = (ROOT / "GLOBAL_AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Any ticket work follows the `ticket-delivery` skill:", text)
        self.assertIn("updating your own ticket needs no extra approval", text)

    def test_shared_ticket_delivery_skill_is_portable_and_complete(self) -> None:
        skill = (
            ROOT / "skillsets/delivery-continuity/shared/ticket-delivery/SKILL.md"
        )
        self.assertTrue(skill.is_file())
        text = skill.read_text(encoding="utf-8")
        for heading in (
            "## 1. Listen to everything, without dropping the current task",
            "## 2. The ticket's priority field decides the order",
            "## 3. Investigate before starting and before calling it done",
            "## 4. Test the way a person uses it",
            "## 5. The ticket always shows the truth",
            "## 6. Promote what QA approved. Never merge naively",
            "## Done",
        ):
            self.assertIn(heading, text)
        for closed_scope in (r"\bPriorityCustomer\b", r"\bChris\b", r"\bPRI-\d+\b"):
            self.assertIsNone(
                re.search(closed_scope, text, re.IGNORECASE),
                f"closed-scope identifier matched: {closed_scope}",
            )


if __name__ == "__main__":
    unittest.main()
