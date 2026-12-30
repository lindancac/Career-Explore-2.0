import unittest

from model import KEYS, model


class RecommendationRegressionTests(unittest.TestCase):
    """Verify the established Software Developer scores."""

    def software_developer_result(self, programming, problem_solving):
        values = dict.fromkeys(KEYS, 3)

        values.update({
            "programming": programming,
            "problem_solving": problem_solving,
            "teamwork": 3,
            "int_technology": 5,
        })

        results = model.recommend(
            values,
            "Postgraduate taught",
            "Computing and technology",
        )

        result = next(
            (
                career for career in results
                if career["career"] == "Software Developer"
            ),
            None,
        )

        self.assertIsNotNone(result)
        return result

    def test_scenario_a_baseline(self):
        result = self.software_developer_result(
            programming=3,
            problem_solving=3,
        )

        self.assertEqual(result["score"], 77.3)
        self.assertEqual(result["gap_factor"], 87.5)
        self.assertTrue(result["developing"])

        gaps = {gap["key"] for gap in result["gaps"]}

        self.assertEqual(
            gaps,
            {"programming", "problem_solving"},
        )

    def test_scenario_b_programming_improvement(self):
        result = self.software_developer_result(
            programming=4,
            problem_solving=3,
        )

        self.assertEqual(result["score"], 82.4)
        self.assertEqual(result["gap_factor"], 87.5)
        self.assertTrue(result["developing"])

        gaps = {gap["key"] for gap in result["gaps"]}

        self.assertEqual(gaps, {"problem_solving"})

    def test_scenario_c_all_skill_targets_met(self):
        result = self.software_developer_result(
            programming=4,
            problem_solving=4,
        )

        self.assertEqual(result["score"], 100.0)
        self.assertEqual(result["skill_score"], 100.0)
        self.assertEqual(result["gap_factor"], 100.0)
        self.assertFalse(result["developing"])
        self.assertEqual(result["gaps"], [])


if __name__ == "__main__":
    unittest.main()