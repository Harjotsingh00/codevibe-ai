CodeVibe AI — AWS Lambda Ready 🚀

Built with Python, FastAPI, Google Gemini and a serverless-first deployment architecture.



### Make the edit directly on GitHub


Open your repository:


:contentReference[oaicite:0]{index=0}


Then:


1. Open **`README.md`**
2. Click the **pencil ✏️ Edit this file** button
3. Press **Ctrl+A**
4. Paste the README above
5. Click **Commit changes**
6. Select **Commit directly to the `main` branch**
7. Commit message:
   ```text
   Update project README
Click Commit changes

After that, refresh the repository and GitHub will render the README professionally.

One important point: don't add your actual AWS URL yet. Once AWS is genuinely deployed, we'll add the live “🚀 Live Demo” section at the top. This keeps the README factually accurate.

keep in one file, one block
# ⚡ CodeVibe AI


### AI-Powered Coding Assistant


CodeVibe AI is an AI-powered coding assistant built to help developers and learners with programming questions, code generation, debugging, explanations, and technical problem-solving.


The project combines a browser-based interface with a Python FastAPI backend and Google's Gemini API. The backend is also prepared for serverless deployment using AWS Lambda and Mangum.


---


## 🚀 Project Overview


CodeVibe AI provides a simple conversational interface where users can interact with an AI coding assistant.


### Architecture


```text
┌─────────────────────┐
│     User Browser    │
│  HTML / CSS / JS    │
└──────────┬──────────┘
           │
           │ HTTP Request
           ▼
┌─────────────────────┐
│     FastAPI API     │
│    Python Backend   │
└──────────┬──────────┘
           │
           │ Google GenAI SDK
           ▼
┌─────────────────────┐
│    Gemini 2.5 Flash │
│    Generative AI    │
└──────────┬──────────┘
           │
           │ Generated Response
           ▼
┌─────────────────────┐
│     User Browser    │
└─────────────────────┘
Planned AWS Architecture
User
 │
 ▼
AWS Lambda Function URL
 │
 ▼
Mangum
 │
 ▼
FastAPI
 │
 ▼
Google Gemini API
✨ Features
🤖 AI-powered coding assistance
💬 Conversational programming interface
🧠 Gemini-powered responses
⚡ Streaming AI responses
🌐 Browser-based frontend
🐍 FastAPI Python backend
🔐 Environment-variable based API-key management
☁️ AWS Lambda-compatible architecture
🔌 Mangum ASGI-to-Lambda adapter
🧪 Local Lambda-handler validation
📦 Clean AWS deployment package preparation
🛠️ Technology Stack
Category	Technology
Frontend	HTML, CSS, JavaScript
Backend	Python
API Framework	FastAPI
Development Server	Uvicorn
AI SDK	Google GenAI (google-genai)
AI Model	Gemini 2.5 Flash
Serverless Adapter	Mangum
Configuration	Environment Variables / python-dotenv
Cloud Target	AWS Lambda
Version Control	Git & GitHub
📁 Project Structure
codevibe-ai/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── lambda_handler.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── .dockerignore
├── .gitignore
├── Dockerfile
└── README.md
Important Files
File	Purpose
backend/main.py	FastAPI application and Gemini integration
backend/lambda_handler.py	Mangum adapter for AWS Lambda
backend/requirements.txt	Python dependencies
frontend/index.html	CodeVibe AI frontend
.gitignore	Prevents secrets and unnecessary files from being committed
Dockerfile	Containerization configuration
README.md	Project documentation
⚙️ How It Works
The user opens the CodeVibe AI interface.
The user enters a programming-related prompt.
The frontend sends the request to the FastAPI backend.
FastAPI processes the request.
The Google GenAI SDK sends the prompt to Gemini.
Gemini 2.5 Flash generates the response.
The backend streams the generated content.
The frontend displays the AI response.
💻 Local Installation
Prerequisites
Python 3.12+
Git
Gemini API key
Modern web browser
1. Clone the Repository
git clone https://github.com/Harjotsingh00/codevibe-ai.git
cd codevibe-ai
2. Create a Virtual Environment
Windows
python -m venv .venv
.venv\Scripts\activate
3. Install Dependencies
pip install -r backend\requirements.txt
🔑 API Key Configuration

Create:

backend/.env

Add:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Replace YOUR_GEMINI_API_KEY with your actual Gemini API key.

⚠️ Never commit your .env file or actual API key to GitHub.

The repository's .gitignore is configured to exclude environment files.

▶️ Run Locally

Navigate into the backend:

cd backend

Start the FastAPI server:

uvicorn main:app --reload

Open:

http://127.0.0.1:8000
🔌 API Endpoints
GET /

Serves the CodeVibe AI frontend.

POST /api/chat

Accepts a user message and generates an AI response through Gemini.

The backend supports streaming generated content back to the frontend.

☁️ AWS Lambda Deployment

CodeVibe AI has been designed to support serverless deployment using AWS Lambda.

The project includes:

backend/lambda_handler.py

which uses Mangum to adapt the FastAPI ASGI application for AWS Lambda.

Intended AWS Configuration
Configuration	Value
Runtime	Python 3.12
Architecture	x86_64
Handler	backend.lambda_handler.handler
Trigger	Lambda Function URL
Environment Variable	GEMINI_API_KEY
AWS Deployment Architecture
                    ┌────────────────────┐
                    │      Browser       │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ AWS Lambda URL     │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │      Mangum        │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │      FastAPI       │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │  Google Gemini API │
                    └────────────────────┘
🧪 Deployment Validation

Before AWS deployment, the Lambda environment was validated locally.

The following checks were completed:

✅ FastAPI server started successfully
✅ Frontend served successfully
✅ Gemini integration tested successfully
✅ Gemini SDK migrated to google-genai
✅ Gemini 2.5 Flash integration tested
✅ Streaming response tested
✅ Mangum handler imported successfully
✅ Lambda handler simulated locally
✅ AWS deployment package prepared
✅ .env excluded from deployment package
✅ backend/lambda_handler.py verified inside deployment package
✅ frontend/index.html verified inside deployment package

The prepared deployment ZIP was approximately 13.22 MB compressed.

🔄 Gemini SDK Migration

During development, the project originally used:

google-generativeai

The integration was migrated to Google's current:

google-genai

SDK.

The project now uses the client-based GenAI interface and Gemini 2.5 Flash.

This migration removes dependence on the deprecated google-generativeai package.

🔐 Security

The Gemini API key is stored outside the source code during local development:

backend/.env

The .env file is excluded using .gitignore.

Deployment artifacts containing secrets are also excluded from version control.

Never commit:
.env
*.env
Verify the environment file is ignored
git check-ignore -v backend\.env

If an API key is accidentally exposed publicly, immediately revoke or rotate the key.

🐛 Troubleshooting
Frontend Returns 500 Internal Server Error

Check that:

frontend/index.html

exists.

Also verify that the frontend path configured in backend/main.py points to the correct project-level frontend directory.

Gemini API Key Error

If you see:

No API key was provided

verify that:

backend/.env

contains:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY
Mangum Import Error

If VS Code shows:

Import "mangum" could not be resolved

make sure the selected Python interpreter is the environment where Mangum is installed.

Install it with:

pip install mangum
📊 Current Project Status
Component	Status
Frontend	🟢 Working
FastAPI Backend	🟢 Working
Gemini Integration	🟢 Working
Gemini SDK	🟢 google-genai
Gemini Model	🟢 Gemini 2.5 Flash
Streaming	🟢 Working
Mangum	🟢 Configured
Lambda Handler	🟢 Locally Validated
Deployment Package	🟢 Prepared
Secret Exclusion	🟢 Verified
GitHub Repository	🟢 Published
AWS Live Deployment	🟡 Pending Account Activation
🚧 AWS Deployment Status

The project is currently prepared for AWS Lambda deployment.

The live AWS deployment is pending because the AWS account requires completion of account activation.

Therefore:

CodeVibe AI is currently locally tested and AWS Lambda-ready, but the live AWS endpoint is pending account activation.

Once AWS access is activated, the remaining process is:

AWS Account Activation
        ↓
Create Lambda Function
        ↓
Upload Deployment ZIP
        ↓
Configure GEMINI_API_KEY
        ↓
Set Handler
        ↓
Create Lambda Function URL
        ↓
Test Live Application
        ↓
Add Live URL to README
🔮 Future Enhancements
🔐 Authentication and authorization
🚦 Rate limiting
💾 Conversation history
🧪 Automated backend testing
🔄 GitHub Actions CI/CD
🎨 Improved UI/UX
📝 Better code syntax highlighting
📋 Code-copy functionality
♿ Accessibility improvements
☁️ Complete AWS serverless deployment
🌐 Custom domain
🎓 Internship Project

CodeVibe AI was developed as an internship project to demonstrate practical skills in:

Generative AI
Python
FastAPI
Google Gemini
API development
Frontend development
Environment-based configuration
Serverless architecture
AWS Lambda preparation
Git and GitHub
Secure API credential management
👨‍💻 Author

Harjot Singh

B.Tech AI & Data Science Student

GitHub:
https://github.com/Harjotsingh00

📄 Project Documentation

Detailed project documentation is available as part of the internship submission.

⭐ Acknowledgements
Google Gemini / Google GenAI
FastAPI
Mangum
AWS Lambda
Python
GitHub
🚀 CodeVibe AI

Built with Python, FastAPI, Google Gemini, and a serverless-ready architecture.
