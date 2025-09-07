from unittest import TestCase
from src.agents.analytics_agent import AnalyticsAgent

class TestAnalyticsAgent(TestCase):
    def setUp(self):
        self.agent = AnalyticsAgent()

    def test_process_prompt(self):
        prompt = "Analyze the sales data for the last quarter."
        response = self.agent.process_prompt(prompt)
        self.assertIsNotNone(response)
        self.assertIn("insights", response)

    def test_generate_chart(self):
        data = {"sales": [100, 200, 300]}
        chart = self.agent.generate_chart(data)
        self.assertIsNotNone(chart)
        self.assertEqual(chart['type'], 'bar')

    def test_handle_empty_prompt(self):
        prompt = ""
        response = self.agent.process_prompt(prompt)
        self.assertIsNone(response)

    def test_invalid_prompt(self):
        prompt = "Invalid prompt that should fail."
        response = self.agent.process_prompt(prompt)
        self.assertIsNone(response)