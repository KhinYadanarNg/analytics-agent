class ChartGenerator:
    def __init__(self):
        pass

    def generate_chart(self, data, chart_type='line'):
        if chart_type == 'line':
            return self._generate_line_chart(data)
        elif chart_type == 'bar':
            return self._generate_bar_chart(data)
        elif chart_type == 'pie':
            return self._generate_pie_chart(data)
        else:
            raise ValueError("Unsupported chart type: {}".format(chart_type))

    def _generate_line_chart(self, data):
        # Implementation for generating a line chart
        pass

    def _generate_bar_chart(self, data):
        # Implementation for generating a bar chart
        pass

    def _generate_pie_chart(self, data):
        # Implementation for generating a pie chart
        pass