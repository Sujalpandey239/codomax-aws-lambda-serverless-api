# codomax-aws-lambda-serverless-api

- **Intern:** Sujal Pandey (`CDS/INT/2026/26110569`) — Codomax Digital Solutions (AWS Cloud & DevOps Track)
- **Serverless Compute (AWS Lambda):** Built a Python 3.12 event-driven Lambda function (`codomax-serverless-api`) that runs without provisioning or managing EC2 servers and scales automatically per request.
- **Amazon API Gateway Integration:** Connected an **HTTP API** trigger in `ap-south-1` to expose the Lambda function over HTTPS (`GET /default/codomax-serverless-api`) with CORS headers enabled.
- **Dynamic Query Support:** Supports optional `?name=YourName` query parameters and returns structured JSON metadata.
