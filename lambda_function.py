import json
from datetime import datetime, timezone

def lambda_handler(event, context):
    query_params = event.get("queryStringParameters") or {}
    user_name = query_params.get("name", "Sujal Pandey")

    response_body = {
        "status": "success",
        "module": "Module 05: AWS Lambda & Serverless",
        "intern": user_name,
        "intern_id": "CDS/INT/2026/26110569",
        "organization": "Codomax Digital Solutions",
        "message": f"Hello, {user_name}! Your serverless API powered by AWS Lambda & API Gateway is live.",
        "timestamp_utc": datetime.now(timezone.utc).isoformat()
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(response_body, indent=2)
    }
