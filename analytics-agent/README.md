# Analytics Agent Project

## Overview
The Analytics Agent project is designed to process analytics prompts from a frontend application, retrieve relevant data from a DynamoDB and MySQL database, and generate insights and charts based on the data. The project is structured to facilitate easy development, testing, and deployment.

## Project Structure
```
analytics-agent
├── src
│   ├── __init__.py
│   ├── main.py
│   ├── agents
│   │   ├── __init__.py
│   │   ├── base_agent.py
│   │   ├── analytics_agent.py
│   │   ├── data_quality_agent.py
│   │   ├── remediation_agent.py
│   │   └── policy_suggestion_agent.py
│   ├── api
│   │   ├── __init__.py
│   │   ├── routes
│   │   │   ├── __init__.py
│   │   │   ├── analytics.py
│   │   │   ├── agents.py
│   │   │   └── health.py
│   │   └── middleware
│   │       ├── __init__.py
│   │       └── auth.py
│   ├── database
│   │   ├── __init__.py
│   │   ├── dynamodb_client.py
│   │   ├── mysql_client.py
│   │   └── connection_manager.py
│   ├── services
│   │   ├── __init__.py
│   │   ├── chart_generator.py
│   │   ├── data_processor.py
│   │   ├── insight_analyzer.py
│   │   └── prompt_processor.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── request_models.py
│   │   ├── response_models.py
│   │   └── data_models.py
│   ├── tools
│   │   ├── __init__.py
│   │   ├── anomaly_detector.py
│   │   ├── report_generator.py
│   │   └── data_validator.py
│   └── utils
│       ├── __init__.py
│       ├── config.py
│       ├── logger.py
│       └── helpers.py
├── tests
│   ├── __init__.py
│   ├── test_agents
│   │   ├── __init__.py
│   │   └── test_analytics_agent.py
│   ├── test_api
│   │   ├── __init__.py
│   │   └── test_routes.py
│   └── test_services
│       ├── __init__.py
│       └── test_chart_generator.py
├── requirements.txt
├── .env
├── docker-compose.yml
├── Dockerfile
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd analytics-agent
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables in the `.env` file.

## Usage
To start the application, run:
```
python src/main.py
```

## API Endpoints
- **POST /api/analytics**: Process analytics prompts and return insights.
- **GET /api/health**: Check the health status of the API.

## Testing
To run the tests, use:
```
pytest
```

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.