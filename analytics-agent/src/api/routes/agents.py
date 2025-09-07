from flask import Blueprint, request, jsonify
from src.agents.analytics_agent import AnalyticsAgent
from src.database.dynamodb_client import DynamoDBClient
from src.database.mysql_client import MySQLClient

agents_bp = Blueprint('agents', __name__)

@agents_bp.route('/api/agents/analytics', methods=['POST'])
def analytics_agent_route():
    prompt = request.json.get('prompt')
    
    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400

    # Initialize the analytics agent
    analytics_agent = AnalyticsAgent()

    # Process the prompt and retrieve data
    response_data = analytics_agent.process_prompt(prompt)

    # Check data status in DynamoDB
    dynamo_client = DynamoDBClient()
    data_status = dynamo_client.check_data_status()

    # Check success data in MySQL
    mysql_client = MySQLClient()
    success_data = mysql_client.get_success_data()

    # Combine response data with status
    response = {
        "analytics_response": response_data,
        "data_status": data_status,
        "success_data": success_data
    }

    return jsonify(response), 200