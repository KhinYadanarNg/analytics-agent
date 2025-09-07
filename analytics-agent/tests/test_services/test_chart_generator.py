from src.services.chart_generator import ChartGenerator
import unittest

class TestChartGenerator(unittest.TestCase):
    def setUp(self):
        self.chart_generator = ChartGenerator()

    def test_generate_chart_success(self):
        data = [1, 2, 3, 4, 5]
        chart = self.chart_generator.generate_chart(data)
        self.assertIsNotNone(chart)
        self.assertIn('type', chart)
        self.assertIn('data', chart)

    def test_generate_chart_empty_data(self):
        data = []
        with self.assertRaises(ValueError):
            self.chart_generator.generate_chart(data)

    def test_generate_chart_invalid_data(self):
        data = "invalid_data"
        with self.assertRaises(TypeError):
            self.chart_generator.generate_chart(data)

if __name__ == '__main__':
    unittest.main()