CodeVibe AI

An AI-powered coding assistant built with a browser frontend, FastAPI
backend, and Google's Gemini API.

Overview

CodeVibe AI is a lightweight AI coding assistant developed as an
internship project. Users can submit programming-related prompts through
a web interface and receive AI-generated responses.

Technology Stack

Frontend: HTML, CSS, JavaScript

Backend: Python + FastAPI

Local server: Uvicorn

AI SDK: Google GenAI (google-genai)

AI model: Gemini 2.5 Flash

Serverless adapter: Mangum

Configuration: Environment variables / python-dotenv

Target cloud: AWS Lambda + Lambda Function URL

Features

AI-powered coding assistance

Browser-based chat interface

FastAPI backend API

Streaming AI responses

System-level assistant instructions

Environment-variable based API-key management

AWS Lambda-compatible backend

Local Lambda-handler validation

Architecture

User Browser
     |
     v
Frontend (HTML/CSS/JS)
     |
     v
FastAPI /api/chat
     |
     v
Google GenAI SDK
     |
     v
Gemini 2.5 Flash
     |
     v
Streaming response
     |
     v
Browser UI

Planned cloud architecture:

Browser -> AWS Lambda Function URL -> Mangum -> FastAPI -> Gemini API

Project Structure

codevibe/
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── lambda_handler.py
│   ├── requirements.txt
│   └── .env                 # Local only - never commit
├── frontend/
│   └── index.html
├── lambda-deployment/       # Local AWS packaging workspace
├── codevibe-lambda.zip      # Generated deployment package
├── .gitignore
├── .dockerignore
└── Dockerfile

Local Setup

1. Clone

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd codevibe

2. Create a virtual environment

Windows:

python -m venv .venv
.venv\Scripts\activate

3. Install dependencies

pip install -r backend\requirements.txt

4. Configure Gemini

Create backend/.env:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Never commit the real key.

5. Run

cd backend
uvicorn main:app --reload

Open http://127.0.0.1:8000.

Environment Variables

Variable           Required   Description

GEMINI_API_KEY   Yes        Gemini API credential

For local development it is loaded from backend/.env. For AWS Lambda
it should be configured as a Lambda environment variable.

API

GET /

Serves the CodeVibe frontend.

POST /api/chat

Accepts a user message and returns an AI-generated response using
Gemini. The backend supports streaming generated content to the
frontend.

AWS Lambda Readiness

The project includes backend/lambda_handler.py using Mangum to expose
the FastAPI application to AWS Lambda.

Planned AWS configuration:

Runtime: Python 3.12

Architecture: x86_64

Handler: backend.lambda_handler.handler

Trigger: Lambda Function URL

Secret: GEMINI_API_KEY as a Lambda environment variable

Current deployment status

AWS deployment is pending account activation.

The project has been prepared and locally validated for AWS Lambda
deployment, but a live AWS endpoint has not yet been generated because
the AWS account currently requires completion of account
setup/activation.

Security

The Gemini API key must never be committed to GitHub.

Recommended .gitignore entries:

.env
venv/
.venv/
__pycache__/
*.pyc
lambda-deployment/
codevibe-lambda.zip

Before pushing:

git status
git check-ignore -v backend\.env

If an API key is ever accidentally committed, revoke/rotate it
immediately and remove the secret from Git history. Deleting it only
from the latest version is not sufficient.

Validation Completed

Frontend served successfully through FastAPI

FastAPI server started successfully

Gemini integration tested successfully

Migrated from deprecated google-generativeai to google-genai

Gemini streaming response tested successfully

Mangum Lambda handler imported successfully

Lambda handler simulated locally

Deployment package imported successfully

.env excluded from deployment ZIP

backend/lambda_handler.py verified inside ZIP

frontend/index.html verified inside ZIP

Deployment ZIP compressed size verified at approximately 13.22 MB

Troubleshooting

Frontend returns 500

Check that frontend/index.html exists and that the frontend path in
backend/main.py points to the project-level frontend directory.

Gemini model error

The project migrated to the current google-genai SDK and uses Gemini
2.5 Flash.

API key error

For local development, verify backend/.env contains GEMINI_API_KEY.
For AWS, verify the Lambda environment variable.

Mangum unresolved in VS Code

Select the Python interpreter where mangum is installed.

Future Improvements

Complete AWS Lambda deployment after account activation

Publish a live deployment URL

Add authentication and rate limiting for public use

Add automated tests

Add conversation persistence if required

Improve syntax highlighting and code-copy functionality

Add GitHub Actions CI/CD

Improve accessibility and responsive UX

Author

Harjot Singh
B.Tech AI & Data Science Student

Project Status

Development: Completed

Local AI functionality: Working

Lambda compatibility: Locally validated

AWS deployment: Pending account activation