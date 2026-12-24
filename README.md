
# Retail Financial Intelligence Platform (RFIP)

## Project Overview

The Retail Financial Intelligence Platform (RFIP) is a personal
portfolio project designed to analyze the financial performance
of retail companies using public financial data.

The project focuses on Dollar Tree (DLTR) and uses Dollar General
(DG) as a benchmark company.

## Project Objectives

- Extract financial data from the SEC EDGAR API.
- Build an automated ETL pipeline.
- Store and manage financial data in PostgreSQL.
- Calculate financial ratios and performance indicators.
- Compare financial performance between retail companies.
- Build interactive financial dashboards.
- Apply machine learning for financial forecasting.
- Generate AI-powered financial insights.
- Deploy the platform using AWS and Docker.

## Data Source

All financial data will come from public SEC EDGAR filings.

https://www.sec.gov/edgar

No confidential or internal company data will be used.

## Technology Stack

| Category | Technologies |
| --- | --- |
| Programming | Python, SQL |
| Data Processing | pandas |
| Database | Supabase, PostgreSQL |
| Testing | pytest |
| Dashboard | Streamlit |
| Artificial Intelligence | AI, Machine Learning |
| Cloud | AWS |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Project Management | Jira, Scrum |
| Version Control | Git, GitHub |

## Development Methodology

The project follows Agile Scrum methodology using:

- Two-week development sprints
- Jira tickets and story points
- MoSCoW prioritization
- Feature branches
- Pull requests and code reviews
- Automated testing
- Continuous documentation

## Project Timeline

- Start: December 2026
- Target completion: April 2027

## Project Status

In development - Sprint 0

## Disclaimer

This is an independent educational and portfolio project.
It is not affiliated with or endorsed by Dollar Tree,
Dollar General, or the SEC.

The financial analysis is for educational purposes only
and does not constitute investment advice.
qq
## Local Development Setup

### Prerequisites

- Python 3.12
- Git
- VS Code (recommended)

### 1. Cloning the repository

```bash
git clone https://github.com/JarirTech/retail-financial-intelligence-platform.git
cd retail-financial-intelligence-platform
```

### 2. Creating a virtual environment

```bash
python -m venv .venv
```

### 3. Activating the virtual environment

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Installing dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Configuring environment variables

```bash
cp .env.example .env
```

Add the required credentials to the `.env` file when needed.

Never commit sensitive information to GitHub.

### 6. Running automated tests

```bash
python -m pytest
```

The initial smoke tests verify:

- Python version compatibility.
- Required package imports.
- Required configuration files.

### 7. Checking dependency compatibility

```bash
python -m pip check
```

Expected result:

```text
No broken requirements found.
```
## Continuous Integration (CI)

This project uses GitHub Actions to automatically validate code changes and maintain code quality.

### Workflow Triggers

The CI workflow runs when:

- Changes are pushed to the main branch.
- A pull request targeting the main branch is opened, reopened, or updated.

### Quality Gates

The workflow performs the following steps:

1. Checking out the repository.
2. Setting up Python 3.12.
3. Installing project dependencies.
4. Checking dependency compatibility.
5. Running automated tests with pytest.

If any of these steps fail, the workflow reports a failure.

### Workflow Configuration

The workflow is defined in:

`.github/workflows/ci.yml`

Workflow results can be viewed in the Actions tab of the GitHub repository.
## Author


**Bouchaib Jarir**

Founder | Nexora Consulting

- Website: [Nexora Consulting](https://nexoraconsulting.ma)
- GitHub: [JarirTech](https://github.com/JarirTech)

## License

MIT License
