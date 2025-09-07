from flask import Blueprint, request, jsonify
from src.agents.analytics_agent import AnalyticsAgent
from src.database.dynamodb_client import DynamoDBClient
from src.database.mysql_client import MySQLClient

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/api/analytics', methods=['POST'])
def process_prompt():
    data = request.json
    prompt = data.get('prompt')

    if not prompt:
        return jsonify({'error': 'Prompt is required'}), 400

    # Initialize the analytics agent
    analytics_agent = AnalyticsAgent()

    # Process the prompt and retrieve insights
    insights = analytics_agent.process_prompt(prompt)

    # Generate chart data based on insights
    chart_data = analytics_agent.generate_chart(insights)

    # Save data status in DynamoDB
    dynamo_client = DynamoDBClient()
    dynamo_client.save_data_status(chart_data)

    # Save successful data in MySQL
    mysql_client = MySQLClient()
    mysql_client.save_success_data(chart_data)

    return jsonify({'insights': insights, 'chart_data': chart_data}), 200