# CareerPilot AI

CareerPilot AI is a student-focused Career & Internship Guidance Assistant built with LangChain, Groq and LangGraph.

## Features
- Career-path exploration and skill-development roadmaps
- Internship preparation and guidance
- Resume improvement suggestions
- Interview preparation
- Internship complaint detail extraction
- Student approval before complaint details are saved locally

## Files
- `app.py` — command-line application
- `graph.py` — LangGraph workflow and LangChain prompt chain
- `tools.py` — Groq model setup and local CSV storage
- `tests/` — manual test prompts
- `requirements.txt` — Python dependencies
- `.gitignore` — excludes local secrets and Python cache files

## Setup
Run these commands from this folder:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a local `.env` file in this folder:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never upload your `.env` file or share your API key.

## Run
```powershell
python app.py
```

## Example prompts
- Suggest career paths for an AIML student.
- Create a beginner Python learning roadmap.
- Help me prepare for internship interviews.
- Improve my resume summary.
- I completed an internship but have not received my certificate.

## Complaint handling
The agent extracts the organization, issue, date or period, and requested help. It asks for confirmation before saving details to `data/complaints.csv`. It does not send complaints to any college or company.

## Limitations
This is a learning-project prototype. It does not verify live vacancies, guarantee placements, or submit internship applications.
