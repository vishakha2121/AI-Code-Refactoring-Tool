# 🤖 AI Code Refactoring Tool

Convert legacy code to modern architecture using AI.

## Features
- 📤 Upload legacy code files
- 🔄 AI-powered refactoring to Clean/MVC/Layered architecture
- 🧪 Automatic test case generation
- 🔒 Security vulnerability scanning
- 🚀 CI/CD pipeline generation

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your Gemini API key
uvicorn app.main:app --reload