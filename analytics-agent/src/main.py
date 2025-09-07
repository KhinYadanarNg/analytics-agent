from flask import Flask, request, jsonify
from src.agents.analytics_agent import AnalyticsAgent
from src.database.dynamodb_client import DynamoDBClient
from src.database.mysql_client import MySQLClient
from src.services.chart_generator import ChartGenerator

app = Flask(__name__)

# Initialize clients
dynamo_client = DynamoDBClient()
mysql_client = MySQLClient()
analytics_agent = AnalyticsAgent(dynamo_client, mysql_client)
chart_generator = ChartGenerator()

@app.route('/api/analytics', methods=['POST'])
def process_prompt():
    data = request.json
    prompt = data.get('prompt')

    if not prompt:
        return jsonify({'error': 'Prompt is required'}), 400

    # Process the prompt using the analytics agent
    insights = analytics_agent.process_prompt(prompt)

    # Generate a chart based on the insights
    chart = chart_generator.generate_chart(insights)

    return jsonify({'insights': insights, 'chart': chart}), 200

if __name__ == '__main__':
    app.run(debug=True)