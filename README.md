# Campus Lost & Found – Intelligent AI Agent

A Python mini-project that helps campus users identify possible matches between lost and found item reports.

## Features
- Submit lost and found reports
- Store reports in SQLite
- Compare item descriptions using TF-IDF and cosine similarity
- Combine text, category and location scores
- Rank and explain possible matches
- Dashboard and report management

## Requirements
- Python 3.10 or newer
- Internet connection for the first-time package installation

## Run on Windows
1. Extract the ZIP file.
2. Open Command Prompt in the project folder.
3. Install packages:
   `py -m pip install -r requirements.txt`
4. Start the application:
   `py -m streamlit run app.py`
5. Open the local URL shown in Command Prompt (normally http://localhost:8501).

## Test the application
1. Open Dashboard.
2. Click **Load sample demo records**.
3. Open AI Match Finder.
4. Select the lost black wallet report.
5. Click **Run AI matching agent**.
6. Try the blue bottle example too.
7. Add your own lost/found reports and test again.

## Project structure
- `app.py` – Streamlit user interface
- `agent.py` – AI matching and decision logic
- `database.py` – SQLite database operations
- `requirements.txt` – Python dependencies
- `tests/test_agent.py` – basic tests for the matching logic
- `PROJECT_REPORT.md` – project report draft

## Important notes
The match score is a recommendation, not proof of ownership. Do not publish personal phone numbers or sensitive details in the demo. In a real campus deployment, a campus office should verify claims and coordinate item collection.

## Suggested GitHub steps
1. Sign in to GitHub and create a **Public** repository named `campus-lost-found-ai-agent`.
2. Upload the extracted project files (do not upload the generated database or virtual environment).
3. Add a short repository description: `Python AI agent for matching campus lost-and-found reports using NLP and SQLite.`
4. Copy your repository URL into your assignment submission.
