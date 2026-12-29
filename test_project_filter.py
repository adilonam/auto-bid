import os
import unittest
from unittest.mock import Mock, patch

from freelancer import bid
from freelancer.project import get_project_skills
from freelancer.project_filter import classify_project, filter_enabled


def url(path: str) -> str:
    return f"https://www.freelancer.com/projects/{path}/details"


SKIP = [
    ("US LLC Managing Director Needed", "business-management/LLC-Managing-Director-Needed",
     "", ["Artificial Intelligence", "Business Management"]),
    ("Expert Assistance with Saudi Government Platforms",
     "compliance/Expert-Assistance-with-Saudi-Government", "", ["Compliance"]),
    ("Expert Assistance with Saudi Government Platforms",
     "compliance/Expert-Assistance-with-Saudi-Government-40216425", "", ["Compliance"]),
    ("Improve Website Business Content", "data-entry/Improve-Website-Business-Content",
     "", ["Data Entry", "Data Analytics"]),
    ("Athens E-Shop with Delivery - STRICTLY A LOCAL JOB",
     "web-development/Athens-Shop-with-Delivery-STRICTLY",
     "I need a complete e-commerce website.", ["Web Development", "Local Job"]),
    ("Ginox partnership", "video-production/Ginox-partnership", "", ["Content Creation"]),
]

ALLOW = [
    ("Social App Development", "full-stack-development/Social-App-Development",
     "", ["Full Stack Development", "Mobile App Development"]),
    ("Secure My Network from Hackers", "php/Secure-Network-from-Hackers",
     "", ["Computer Security", "Network Security", "Local Job"]),
    ("Django/Next.js web app", "django/Django-Next-js-web-app",
     "Build a web application with Django and Next.js.", ["Django", "Next.js"]),
    ("Python scraping script", "python/Python-scraping-script",
     "Extract public product listings into CSV.", ["Python"]),
]


class ProjectFilterTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, {}, clear=True)
        env.start()
        self.addCleanup(env.stop)

    def test_requested_examples(self):
        for expected, cases in ((False, SKIP), (True, ALLOW)):
            for title, path, description, skills in cases:
                with self.subTest(title=title, path=path):
                    d = classify_project(title, description, url(path), skills)
                    self.assertEqual(d.allowed, expected, d.reason)
                    print(f"{'ALLOW' if d.allowed else 'SKIP '} {title}: {d.reason}")

    def test_titles_alone(self):
        for expected, cases in ((False, SKIP), (True, ALLOW)):
            for title, *_ in cases:
                with self.subTest(title=title):
                    # A social app's title alone is ambiguous; its IT category makes it clear.
                    if title == "Social App Development":
                        d = classify_project(title, "", url("full-stack-development/project"))
                    else:
                        d = classify_project(title, "", "")
                    self.assertEqual(d.allowed, expected, d.reason)

    def test_misclassified_and_uncertain_projects(self):
        cases = [
            ("Owner of Indeed", "", [], ""),
            ("Company representative", "", [], ""),
            ("Help needed", "We need a nominee director for our company.", ["Python"], ""),
            ("Help needed", "Please help me.", [], ""),
            ("Help needed", "", ["Content Writing", "Copywriting", "Python"], ""),
            ("Secure storage", "", ["Logistics", "Delivery"], "security"),
        ]
        for title, description, skills, category in cases:
            path = f"{category or 'other'}/project"
            with self.subTest(title=title, description=description):
                self.assertFalse(classify_project(title, description, url(path), skills).allowed)

    def test_positive_signals(self):
        self.assertTrue(classify_project("New project", "", url("devops/new-project")).allowed)
        self.assertTrue(classify_project("New project", "", "", ["Python", "Django"]).allowed)
        self.assertTrue(classify_project(
            "New project", "Use Python and Docker to process files.", "").allowed)
        self.assertTrue(classify_project(
            "New project", "", "https://www.freelancer.com/projects/python/new-project?foo=bar").allowed)

    def test_configuration(self):
        self.assertTrue(filter_enabled())
        with patch.dict(os.environ, {"IT_ONLY_FILTER": "false"}):
            self.assertFalse(filter_enabled())
        with patch.dict(os.environ, {"IT_FILTER_EXTRA_DENIED_KEYWORDS": "custom task, another task"}):
            self.assertFalse(classify_project("Python custom task", "", "").allowed)
        with patch.dict(os.environ, {"IT_FILTER_EXTRA_ALLOWED_CATEGORIES": "power-apps"}):
            self.assertTrue(classify_project("New project", "", url("power-apps/new-project")).allowed)

    def test_skipped_bid_has_no_side_effects(self):
        driver = Mock()
        driver.current_url = url(SKIP[0][1])
        with patch.object(bid, "get_project_skills", return_value=[]),              patch.object(bid, "generate_bid") as generate,              patch.object(bid, "_place_question_if_needed") as question,              self.assertLogs(bid.logger, level="INFO") as logs:
            result = bid.fill_bid_and_submit(
                driver, SKIP[0][0], "", 1, ask_question=True)
        self.assertIsNone(result)
        generate.assert_not_called()
        question.assert_not_called()
        driver.find_element.assert_not_called()
        self.assertIn("Bid skipped: non-IT category=", "\n".join(logs.output))

    def test_allowed_project_continues_to_existing_flow(self):
        driver = Mock()
        driver.current_url = url(ALLOW[0][1])
        with patch.object(bid, "get_project_skills", return_value=[]),              patch.object(bid, "_get_project_bidders_count", return_value=21):
            self.assertEqual(
                bid.fill_bid_and_submit(driver, ALLOW[0][0], "", 1, max_bidders=20),
                "stop")

    def test_disabled_filter_uses_existing_flow(self):
        driver = Mock()
        driver.current_url = url(SKIP[0][1])
        with patch.dict(os.environ, {"IT_ONLY_FILTER": "false"}),              patch.object(bid, "_get_project_bidders_count", return_value=21):
            self.assertEqual(
                bid.fill_bid_and_submit(driver, SKIP[0][0], "", 1, max_bidders=20),
                "stop")

    def test_filter_error_skips_bid(self):
        driver = Mock()
        driver.current_url = url(ALLOW[0][1])
        with patch.object(bid, "get_project_skills", side_effect=RuntimeError("failed")),              patch.object(bid, "generate_bid") as generate:
            self.assertIsNone(bid.fill_bid_and_submit(driver, ALLOW[0][0], "", 1))
        generate.assert_not_called()

    def test_skill_extraction_and_proxy_fallback(self):
        driver = Mock()
        driver.current_url = url("python/example")
        element = Mock()
        element.text = "Python"
        driver.find_elements.return_value = [element, element]
        with patch("freelancer.project.requests.get") as get:
            self.assertEqual(get_project_skills(driver), ["Python"])
            get.assert_not_called()

        driver.find_elements.return_value = []
        with patch.dict(os.environ, {"PROXY": "http://127.0.0.1:8791"}),              patch("freelancer.project.requests.get") as get:
            get.return_value.json.return_value = {
                "result": {"projects": [{"jobs": [{"name": "Django"}]}]}
            }
            self.assertEqual(get_project_skills(driver), ["Django"])
            self.assertEqual(get.call_args.kwargs["params"]["seo_urls[]"], "python/example")
            self.assertEqual(
                get.call_args.kwargs["proxies"]["https"], "http://127.0.0.1:8791")


if __name__ == "__main__":
    unittest.main()
