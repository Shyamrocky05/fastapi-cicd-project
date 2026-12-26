# FastAPI CI/CD Learning Project

A small Student Management API for learning Python testing and GitHub Actions Continuous Integration (CI).

## Requirements

- Python 3.10 or newer (the GitHub workflow uses Python 3.12)
- Git
- VS Code (recommended)
- A GitHub account

## 1. Create and activate a virtual environment

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Run the API locally

```bash
python -m uvicorn app.main:app --reload
```

Open:
- http://127.0.0.1:8000/
- http://127.0.0.1:8000/students
- http://127.0.0.1:8000/docs

Stop the server with Ctrl+C.

## 4. Run automated tests locally

```bash
python -m pytest -v
```

Expected result: 4 tests passed.

## 5. Push the project to GitHub

Create an empty repository on GitHub named `fastapi-cicd-project`.
Do not initialize it with a README, .gitignore, or license because these files are already in this project.

Run these commands from this project folder:

```bash
git init
git add .
git commit -m "Initial FastAPI project with tests and CI workflow"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/fastapi-cicd-project.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use the repository URL GitHub gives you.

## 6. Check the GitHub Actions workflow

1. Open your repository on GitHub.
2. Select the Actions tab.
3. Open the run named `FastAPI CI Pipeline`.
4. Select the `Build and Test FastAPI` job.
5. Expand the steps and inspect their logs.

The workflow runs when code is pushed to `main` and when a pull request targets `main`.

## What the workflow does

1. Checks out the repository onto a GitHub-hosted Ubuntu runner.
2. Sets up Python 3.12.
3. Installs the dependencies from `requirements.txt`.
4. Runs the four tests with pytest.

A green check means the workflow completed successfully. A red cross means a step failed; open that step's logs to find the error.

## Project structure

```text
fastapi-cicd-project/
├── app/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_main.py
├── .github/
│   └── workflows/
│       └── python-ci.yml
├── .gitignore
├── requirements.txt
└── README.md
```
