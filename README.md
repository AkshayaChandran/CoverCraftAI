# CoverCraft Agent 🤖

**An AI-powered cover letter generator with agentic workflow automation**

Built for the **Google Gemini Blitz Hackathon** under the **Agentic Workflow & Automation** theme.

## 🚀 Features

### Core Features
- 📄 **PDF Resume Parsing**: Extract text from uploaded PDF resumes
- 🔍 **AI-Powered Analysis**: Gemini AI analyzes resume-job match
- ✍️ **Personalized Cover Letters**: Generate tailored cover letters in seconds
- 🤖 **Agentic Workflow**: Automates email sending and calendar reminders
- 🎯 **Smart Matching**: Identifies skills match, gaps, and suggests tone

### Gemini API Integration
1. **Analysis**: Extracts key skills and experience matches
2. **Generation**: Creates professional cover letters
3. **Planning**: Designs agentic workflow steps
4. **Mock Function Calling**: Demonstrates real API integrations

## 📦 Installation

### Prerequisites
- Python 3.8+
- Gemini API Key (free from [Google AI Studio](https://makersuite.google.com/app/apikey))

### Setup
```bash
# 1. Clone or download the project
# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create .env file with your API key
echo "GEMINI_API_KEY=your_key_here" > .env
# Or manually create .env file with the above line

# 6. Run the application
streamlit run app.py