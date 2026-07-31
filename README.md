# AI Resume Builder

Create an ATS-friendly resume, ATS report, improvement plan, and tailored cover letter from a student profile and job description. The project uses FastAPI, CrewAI with Groq, and a React/Vite dashboard.

## Requirements

- **Python 3.11 is recommended.** `crewai==0.121.1` does not support Python 3.13 or 3.14. Python 3.11 avoids compiling the native Chroma dependency on Windows.
- Node.js 18 or newer.
- A Groq API key.

Check that Python 3.11 is available:

```powershell
py -3.11 --version
```

If this fails, install Python 3.11 from [python.org](https://www.python.org/downloads/release/python-3110/) and make sure the Python launcher is selected during installation.

## Run locally

Open PowerShell in the project folder and run these exact commands:

```powershell
cd C:\Users\GURU\OneDrive\Desktop\ai_resume_builder
```

If you previously created `venv` with another Python version, delete that `venv` folder first. It cannot be reused with Python 3.11. Then run:

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and add your Groq key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Create the document template and start the backend:

```powershell
python create_template.py
uvicorn main:app --reload
```

Leave that terminal open. The backend is ready when `http://localhost:8000/docs` opens in your browser.

Open a **second** PowerShell window for the frontend:

```powershell
cd C:\Users\GURU\OneDrive\Desktop\ai_resume_builder\resume-builder-ui
npm install
npm run dev
```

Open the URL printed by Vite, normally `http://localhost:5173`.

If PowerShell blocks environment activation, run this once in the same terminal and then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Verify the app

1. Open `inputs/student_profile.txt` and paste it into **Student profile**.
2. Open `inputs/job_description.txt` and paste it into **Job description**.
3. Select **Generate Resume**. Confirm the preview and DOCX download appear.
4. Select **Check ATS Score**. Confirm score, keywords, and improvement plan appear.
5. Select **Generate Cover Letter** and test **Copy to Clipboard**.

PDF download is optional: it appears only when LibreOffice or the Windows-compatible `docx2pdf` conversion succeeds. DOCX download always remains available.

## Project structure

```text
main.py                  FastAPI endpoints
agents.py, tasks.py      CrewAI roles and instructions
crew.py                  AI workflows
services/                Groq client and document export
inputs/                  Demo profile and job description
templates/               Generated DOCX resume template
output/                  Generated documents
resume-builder-ui/       React and Vite frontend
```

## API endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| POST | `/generate-resume` | Generate a resume plus document links |
| POST | `/ats-report` | Compare a resume to a job description |
| POST | `/improvement-plan` | Create a skills and certification roadmap |
| POST | `/cover-letter` | Generate a tailored cover letter |
| GET | `/download/{filename}` | Download an output file |
